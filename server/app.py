"""
Wallet AI Mate: a read-only MCP server and app for the Pi Network blockchain.

AI clients (Claude, Cursor, ...) use it to look up Pi wallets, balances,
lockups, payments, transactions and network status through Pi's public
Horizon API, and to search a small community knowledge base about Pi
(plain-language summaries with links to their sources). It never signs,
sends or stores anything, and it never asks for a wallet passphrase or
secret key.
"""

from __future__ import annotations

import asyncio
import base64
import html
import json
import os
import re
import time
from collections import OrderedDict
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any

import httpx
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.server.transport_security import TransportSecuritySettings
from mcp.types import ToolAnnotations
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse

VERSION = "0.2.0"

NETWORKS = {
    "mainnet": "https://api.mainnet.minepi.com",
    "testnet": "https://api.testnet.minepi.com",
}
STROOPS_PER_PI = Decimal(10_000_000)
SEVEN_PLACES = Decimal("0.0000001")


def _resolve_horizon() -> tuple[str, str, str | None]:
    """Pick the Horizon API from the environment. Returns (network, url, warning)."""
    choice = (os.environ.get("PI_NETWORK") or "mainnet").strip().lower()
    if choice == "custom":
        url = (os.environ.get("HORIZON_URL") or "").strip().rstrip("/")
        if re.match(r"^https?://[^\s/]+", url):
            return "custom", url, None
        return (
            "mainnet",
            NETWORKS["mainnet"],
            "Custom network chosen but the Horizon URL is empty or invalid, so mainnet is used.",
        )
    if choice not in NETWORKS:
        return "mainnet", NETWORKS["mainnet"], f"Unknown network '{choice}', so mainnet is used."
    return choice, NETWORKS[choice], None


def _https_url(value: str | None) -> str:
    """Return the value as a bare https://host[/path] URL, or "" if it is not one."""
    url = (value or "").strip().rstrip("/")
    return url if re.match(r"^https://[A-Za-z0-9.-]+(:\d+)?(/[A-Za-z0-9._~/-]*)?$", url) else ""


# HOSTED=1 (or PUBLIC_URL) is set only on the shared public server, for example on Cloud
# Run. It turns on hosted mode: Pi mainnet or testnet only, per-visitor request limits, and the AI
# connection screen shows this server's own address.
PUBLIC_URL = _https_url(os.environ.get("PUBLIC_URL"))
HOSTED = bool(PUBLIC_URL) or (os.environ.get("HOSTED") or "").strip().lower() in ("1", "true", "yes")
if HOSTED and (os.environ.get("PI_NETWORK") or "").strip().lower() == "custom":
    os.environ["PI_NETWORK"] = "mainnet"
# The shared public MCP address shown to node and Pi Browser users for the Claude app,
# which cannot reach a server on 127.0.0.1.
DEFAULT_HOSTED_MCP_URL = "https://wallet-mate-543512675558.us-central1.run.app/mcp"
if HOSTED:
    HOSTED_MCP_URL = (PUBLIC_URL + "/mcp") if PUBLIC_URL else ""  # the screen uses its own address
else:
    HOSTED_MCP_URL = _https_url(os.environ.get("HOSTED_MCP_URL") or DEFAULT_HOSTED_MCP_URL)
RATE_LIMIT_PER_MINUTE = int(re.sub(r"\D", "", os.environ.get("RATE_LIMIT_PER_MINUTE", "")) or (60 if HOSTED else 0))

NETWORK, HORIZON_URL, CONFIG_WARNING = _resolve_horizon()
PORT = int(os.environ.get("PORT", "8000"))
PUBLIC_PORT = re.sub(r"\D", "", os.environ.get("PUBLIC_PORT", "31415")) or "31415"

ACCOUNT_RE = re.compile(r"^G[A-Z2-7]{55}$")
SECRET_RE = re.compile(r"^S[A-Z2-7]{55}$")
TX_HASH_RE = re.compile(r"^[0-9a-fA-F]{64}$")
ASSET_CODE_RE = re.compile(r"^[A-Za-z0-9]{1,12}$")
CURSOR_RE = re.compile(r"^[0-9A-Za-z\-]{1,120}$")
BALANCE_ID_RE = re.compile(r"^[0-9a-fA-F]{72}$")
OPERATION_ID_RE = re.compile(r"^\d{11,20}$")
LEDGER_RE = re.compile(r"^\d{1,10}$")

NEVER_SHARE = (
    "Never share your 24-word passphrase or secret key (starts with 'S') "
    "with anyone, including AI assistants and apps."
)

_client = httpx.AsyncClient(
    base_url=HORIZON_URL,
    timeout=httpx.Timeout(15.0),
    headers={"User-Agent": f"pi-blockchain-mcp/{VERSION}", "Accept": "application/json"},
    follow_redirects=False,
)


# ---------------------------------------------------------------------------
# Horizon helpers
# ---------------------------------------------------------------------------


class NotFound(Exception):
    """Horizon answered 404."""


# A short cache in front of Horizon, so the same lookup from many people (or an AI that
# repeats a call) does not hit Pi's public API again within a few seconds.
_CACHE_SECONDS = 10.0
_CACHE_MAX = 2000
_cache: OrderedDict[str, tuple[float, dict[str, Any]]] = OrderedDict()


async def horizon_get(path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
    key = path + "?" + json.dumps(params or {}, sort_keys=True, default=str)
    hit = _cache.get(key)
    if hit and time.monotonic() - hit[0] < _CACHE_SECONDS:
        _cache.move_to_end(key)
        return hit[1]
    data = await _horizon_fetch(path, params)
    _cache[key] = (time.monotonic(), data)
    _cache.move_to_end(key)
    while len(_cache) > _CACHE_MAX:
        _cache.popitem(last=False)
    return data


async def _horizon_fetch(path: str, params: dict[str, Any] | None) -> dict[str, Any]:
    try:
        resp = await _client.get(path, params=params)
    except httpx.HTTPError as exc:
        raise ToolError(
            f"Could not reach the Pi blockchain API at {HORIZON_URL} ({exc.__class__.__name__})."
        ) from exc
    if resp.status_code == 404:
        raise NotFound(path)
    if resp.status_code == 429:
        raise ToolError("The Pi blockchain API is rate limiting requests. Wait a moment and try again.")
    if resp.status_code >= 400:
        raise ToolError(f"The Pi blockchain API returned HTTP {resp.status_code} for {path}.")
    return resp.json()


def _records(page: dict[str, Any]) -> list[dict[str, Any]]:
    return page.get("_embedded", {}).get("records", [])


def _strip(obj: Any) -> Any:
    """Drop hypermedia links and raw XDR blobs that only waste an AI's context."""
    if isinstance(obj, dict):
        return {k: _strip(v) for k, v in obj.items() if k != "_links" and not k.endswith("_xdr")}
    if isinstance(obj, list):
        return [_strip(v) for v in obj]
    return obj


def _stroops_to_pi(value: Any) -> str:
    return str((Decimal(int(value)) / STROOPS_PER_PI).quantize(SEVEN_PLACES))


def _asset_label(record: dict[str, Any], prefix: str = "") -> str:
    kind = record.get(f"{prefix}asset_type")
    if kind == "native":
        return "Pi"
    code = record.get(f"{prefix}asset_code")
    issuer = record.get(f"{prefix}asset_issuer")
    return f"{code}:{issuer}" if code else (kind or "unknown")


def _parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _limit(value: int | None, default: int, maximum: int) -> int:
    if value is None:
        return default
    return max(1, min(int(value), maximum))


def _reject_secrets(raw: str) -> None:
    if len(raw.split()) >= 12:
        raise ToolError(
            "This looks like a wallet passphrase. Do not share it. " + NEVER_SHARE
            + " Use the public wallet address instead: it starts with 'G' and is 56 characters long."
        )
    if SECRET_RE.match(raw.upper()):
        raise ToolError(
            "This looks like a secret key. Do not share it. " + NEVER_SHARE
            + " Use the public wallet address instead: it starts with 'G'."
        )


def _check_account(account_id: str) -> str:
    raw = (account_id or "").strip()
    _reject_secrets(raw)
    candidate = raw.upper()
    if not ACCOUNT_RE.match(candidate):
        raise ToolError(
            "That is not a valid Pi wallet address. A public wallet address starts with 'G' "
            "and is 56 characters long."
        )
    return candidate


def _check_cursor(cursor: str | None) -> str | None:
    if cursor in (None, ""):
        return None
    if not CURSOR_RE.match(cursor):
        raise ToolError("Invalid cursor. Pass back the next_cursor value from a previous result.")
    return cursor


_ledger_cache: dict[str, Any] = {"at": 0.0, "record": None}


async def _latest_ledger(max_age: float = 30.0) -> dict[str, Any]:
    if _ledger_cache["record"] and time.monotonic() - _ledger_cache["at"] < max_age:
        return _ledger_cache["record"]
    page = await horizon_get("/ledgers", {"order": "desc", "limit": 1})
    records = _records(page)
    if not records:
        raise ToolError("The Pi blockchain API returned no ledgers.")
    _ledger_cache.update(at=time.monotonic(), record=records[0])
    return records[0]


# ---------------------------------------------------------------------------
# Claimable balances (this is how Pi lockups appear on chain)
# ---------------------------------------------------------------------------


def _describe_predicate(pred: dict[str, Any], now: datetime) -> tuple[str, bool | None, str | None]:
    """Explain a claim predicate. Returns (text, claimable_now, unlocks_at)."""
    if not pred or pred.get("unconditional"):
        return "claimable any time", True, None
    if "abs_before" in pred:
        when = pred["abs_before"]
        return f"claimable only before {when}", now < _parse_time(when), None
    if "rel_before" in pred:
        return f"claimable only within {pred['rel_before']} seconds of creation", None, None
    if "not" in pred:
        inner = pred["not"] or {}
        if "abs_before" in inner:
            when = inner["abs_before"]
            if now >= _parse_time(when):
                return f"unlocked on {when}, claimable now", True, when
            return f"locked until {when}", False, when
        if "rel_before" in inner:
            return f"locked for {inner['rel_before']} seconds after creation", None, None
        text, ok, _ = _describe_predicate(inner, now)
        return f"not ({text})", (None if ok is None else not ok), None
    if "and" in pred or "or" in pred:
        joiner = "and" if "and" in pred else "or"
        parts = [_describe_predicate(p, now) for p in pred[joiner]]
        text = f" {joiner} ".join(f"({p[0]})" for p in parts)
        states = [p[1] for p in parts]
        unlocks = [p[2] for p in parts if p[2]]
        if joiner == "and":
            ok = False if False in states else (None if None in states else True)
            unlock = max(unlocks) if unlocks else None
        else:
            ok = True if True in states else (None if None in states else False)
            unlock = min(unlocks) if unlocks else None
        return text, ok, unlock
    return json.dumps(pred), None, None


async def _claimable_for(account: str, limit: int) -> list[dict[str, Any]]:
    page = await horizon_get("/claimable_balances", {"claimant": account, "limit": limit, "order": "asc"})
    now = _now()
    items = []
    for rec in _records(page):
        mine = next((c for c in rec.get("claimants", []) if c.get("destination") == account), None)
        text, ok, unlock = _describe_predicate((mine or {}).get("predicate", {}), now)
        asset = rec.get("asset", "")
        items.append(
            {
                "id": rec.get("id"),
                "amount": rec.get("amount"),
                "asset": "Pi" if asset == "native" else asset,
                "condition": text,
                "claimable_now": ok,
                "unlocks_at": unlock,
                "sponsor": rec.get("sponsor"),
                "is_lockup": rec.get("sponsor") == account and unlock is not None,
                "last_modified_time": rec.get("last_modified_time"),
            }
        )
    items.sort(key=lambda i: (i["unlocks_at"] is None, i["unlocks_at"] or ""))
    return items


def _sum_pi(items: list[dict[str, Any]], *, claimable: bool) -> str:
    total = sum(
        (Decimal(i["amount"]) for i in items if i["asset"] == "Pi" and bool(i["claimable_now"]) is claimable),
        Decimal(0),
    )
    return str(total.quantize(SEVEN_PLACES))


# ---------------------------------------------------------------------------
# MCP server
# ---------------------------------------------------------------------------

mcp = MCPServer(
    name="wallet-mate",
    title="Wallet AI Mate",
    version=VERSION,
    instructions=(
        "Read-only tools for the Pi Network blockchain, served from Pi's public Horizon API "
        f"({NETWORK}). Amounts are in Pi; 1 Pi = 10,000,000 stroops. A public Pi wallet "
        "address starts with 'G' and has 56 characters. Pi lockups appear as claimable "
        "balances that unlock at a date. These tools cannot send Pi or change anything. "
        "Never ask the user for their 24-word passphrase or a secret key starting with 'S'. "
        "For questions about Pi itself (what it is, mining, KYC, Mainnet migration, lockups, "
        "nodes, SoloHost, developer tools, scams and so on), call search_pi_knowledge first and "
        "then get_pi_knowledge for the full entry. Those entries are unofficial community "
        "summaries: mention their date and link their sources, and prefer official Pi "
        "announcements when they disagree. Do not give price predictions or investment advice."
    ),
)

READ_ONLY = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=True)


async def account_summary(account_id: str) -> dict[str, Any]:
    account = _check_account(account_id)
    try:
        acc = await horizon_get(f"/accounts/{account}")
    except NotFound:
        raise ToolError(
            f"No Pi account {account} exists on {NETWORK}. The wallet may not be activated "
            "yet (for example, not migrated to Mainnet), or it may be on the other network."
        ) from None

    ledger = await _latest_ledger()
    reserve = Decimal(int(ledger["base_reserve_in_stroops"])) / STROOPS_PER_PI
    entries = 2 + int(acc.get("subentry_count", 0)) + int(acc.get("num_sponsoring", 0)) - int(acc.get("num_sponsored", 0))
    minimum = reserve * max(entries, 0)

    native = next((b for b in acc.get("balances", []) if b.get("asset_type") == "native"), {})
    balance = Decimal(native.get("balance", "0"))
    selling = Decimal(native.get("selling_liabilities", "0"))
    available = max(balance - minimum - selling, Decimal(0))

    tokens = [
        {"asset": _asset_label(b), "balance": b.get("balance"), "limit": b.get("limit")}
        for b in acc.get("balances", [])
        if b.get("asset_type") != "native"
    ]

    data = {}
    for key, value in (acc.get("data") or {}).items():
        try:
            data[key] = base64.b64decode(value).decode("utf-8", "replace")[:200]
        except (ValueError, TypeError):
            data[key] = value

    claimables = await _claimable_for(account, 200)
    locked = [c for c in claimables if not c["claimable_now"]]
    next_unlock = next((c for c in claimables if c["unlocks_at"] and not c["claimable_now"]), None)

    return {
        "network": NETWORK,
        "account": account,
        "balance_pi": str(balance.quantize(SEVEN_PLACES)),
        "available_pi": str(available.quantize(SEVEN_PLACES)),
        "reserved_pi": str(minimum.quantize(SEVEN_PLACES)),
        "reserve_explained": (
            f"{entries} base reserves of {reserve.normalize()} Pi stay locked in the account "
            "so it can exist on chain"
        ),
        "locked_pi": _sum_pi(claimables, claimable=False),
        "locked_count": len(locked),
        "claimable_now_pi": _sum_pi(claimables, claimable=True),
        "next_unlock": (
            {"amount": next_unlock["amount"], "unlocks_at": next_unlock["unlocks_at"]} if next_unlock else None
        ),
        "tokens": tokens,
        "home_domain": acc.get("home_domain"),
        "signers": [{"key": s.get("key"), "weight": s.get("weight")} for s in acc.get("signers", [])],
        "thresholds": acc.get("thresholds"),
        "data_entries": data,
        "last_modified_time": acc.get("last_modified_time"),
        "last_modified_ledger": acc.get("last_modified_ledger"),
    }


@mcp.tool(title="Pi network status", annotations=READ_ONLY)
async def network_status() -> dict[str, Any]:
    """Current state of the Pi blockchain: the latest ledger (block), when it closed, how
    many transactions it held, the base fee, the account reserve, fee levels, and the
    protocol and software versions."""
    root = await horizon_get("/")
    ledger = await _latest_ledger(max_age=0)
    fees = await horizon_get("/fee_stats")
    closed = _parse_time(ledger["closed_at"])
    charged = fees.get("fee_charged", {})
    return {
        "network": root.get("network_passphrase"),
        "horizon_url": HORIZON_URL,
        "latest_ledger": ledger.get("sequence"),
        "closed_at": ledger.get("closed_at"),
        "seconds_since_close": round((_now() - closed).total_seconds(), 1),
        "successful_transactions": ledger.get("successful_transaction_count"),
        "failed_transactions": ledger.get("failed_transaction_count"),
        "operations": ledger.get("operation_count"),
        "base_fee_pi": _stroops_to_pi(ledger.get("base_fee_in_stroops", 0)),
        "base_reserve_pi": _stroops_to_pi(ledger.get("base_reserve_in_stroops", 0)),
        "ledger_capacity_usage": fees.get("ledger_capacity_usage"),
        "fee_charged_pi": {
            k: _stroops_to_pi(charged[k]) for k in ("min", "p50", "p95", "max") if k in charged
        },
        "total_coins_in_ledger_header": ledger.get("total_coins"),
        "protocol_version": root.get("current_protocol_version"),
        "core_version": root.get("core_version"),
        "horizon_version": root.get("horizon_version"),
    }


@mcp.tool(title="Pi wallet overview", annotations=READ_ONLY)
async def get_account(account_id: str) -> dict[str, Any]:
    """Overview of a Pi wallet by its public address (starts with 'G'): total balance,
    spendable balance after the required reserve, locked Pi (lockups) and the next unlock,
    other tokens held, signers and account data entries."""
    return await account_summary(account_id)


@mcp.tool(title="Pi lockups and claimable balances", annotations=READ_ONLY)
async def get_claimable_balances(account_id: str, limit: int = 50) -> dict[str, Any]:
    """Claimable balances for a Pi wallet. Pi lockups show up here as balances that unlock
    at a set date. Each item says how much, which asset, when it unlocks, and whether it
    can be claimed now. limit: 1 to 200 (default 50)."""
    account = _check_account(account_id)
    items = await _claimable_for(account, _limit(limit, 50, 200))
    return {
        "network": NETWORK,
        "account": account,
        "count": len(items),
        "locked_pi": _sum_pi(items, claimable=False),
        "claimable_now_pi": _sum_pi(items, claimable=True),
        "items": items,
    }


@mcp.tool(title="Pi wallet payments", annotations=READ_ONLY)
async def get_payments(account_id: str, limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """Most recent payments into and out of a Pi wallet, newest first: direction, amount,
    asset, counterparty, memo and transaction hash. Covers payments, account creation,
    path payments and account merges. limit: 1 to 50 (default 10). Pass next_cursor
    from a previous result to page further back."""
    account = _check_account(account_id)
    params: dict[str, Any] = {"order": "desc", "limit": _limit(limit, 10, 50), "join": "transactions"}
    if (c := _check_cursor(cursor)) is not None:
        params["cursor"] = c
    try:
        page = await horizon_get(f"/accounts/{account}/payments", params)
    except NotFound:
        raise ToolError(f"No Pi account {account} exists on {NETWORK}.") from None

    records = _records(page)
    return {
        "network": NETWORK,
        "account": account,
        "payments": [_format_payment(rec, account) for rec in records],
        "next_cursor": _next_cursor(records),
    }


def _next_cursor(records: list[dict[str, Any]]) -> str | None:
    return records[-1].get("paging_token") if records else None


def _paging(limit: int | None, cursor: str | None, *, default: int = 10, maximum: int = 50) -> dict[str, Any]:
    params: dict[str, Any] = {"order": "desc", "limit": _limit(limit, default, maximum)}
    if (c := _check_cursor(cursor)) is not None:
        params["cursor"] = c
    return params


def _direction(item: dict[str, Any], account: str | None) -> str | None:
    if not account:
        return None
    return "in" if item.get("to") == account else ("out" if item.get("from") == account else "other")


def _money_fields(rec: dict[str, Any]) -> dict[str, Any]:
    """from / to / amount / asset for the operation types that move Pi."""
    kind = rec.get("type") or ""
    if kind == "create_account":
        return {"from": rec.get("funder"), "to": rec.get("account"), "amount": rec.get("starting_balance"), "asset": "Pi"}
    if kind == "account_merge":
        return {"from": rec.get("account"), "to": rec.get("into"), "amount": None, "asset": "Pi"}
    if kind == "payment" or kind.startswith("path_payment"):
        out = {"from": rec.get("from"), "to": rec.get("to"), "amount": rec.get("amount"), "asset": _asset_label(rec)}
        if kind.startswith("path_payment"):
            out.update(source_amount=rec.get("source_amount"), source_asset=_asset_label(rec, "source_"))
        return out
    return {}


def _format_payment(rec: dict[str, Any], account: str | None = None) -> dict[str, Any]:
    tx = rec.get("transaction") or {}
    item: dict[str, Any] = {"type": rec.get("type"), "created_at": rec.get("created_at")}
    item.update(_money_fields(rec))
    item["direction"] = _direction(item, account)
    item.update(
        memo=tx.get("memo"),
        memo_type=tx.get("memo_type"),
        fee_charged_pi=_stroops_to_pi(tx["fee_charged"]) if tx.get("fee_charged") else None,
        successful=rec.get("transaction_successful"),
        transaction_hash=rec.get("transaction_hash"),
    )
    return item


def _format_tx(r: dict[str, Any]) -> dict[str, Any]:
    return {
        "hash": r.get("hash"),
        "created_at": r.get("created_at"),
        "ledger": r.get("ledger"),
        "successful": r.get("successful"),
        "source_account": r.get("source_account"),
        "fee_charged_pi": _stroops_to_pi(r.get("fee_charged", 0)),
        "operation_count": r.get("operation_count"),
        "memo": r.get("memo"),
        "memo_type": r.get("memo_type"),
    }


@mcp.tool(title="Pi wallet transactions", annotations=READ_ONLY)
async def get_transactions(account_id: str, limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """Most recent transactions involving a Pi wallet, newest first: hash, time, success,
    fee, number of operations and memo. limit: 1 to 50 (default 10). Pass next_cursor
    from a previous result to page further back."""
    account = _check_account(account_id)
    params: dict[str, Any] = {"order": "desc", "limit": _limit(limit, 10, 50)}
    if (c := _check_cursor(cursor)) is not None:
        params["cursor"] = c
    try:
        page = await horizon_get(f"/accounts/{account}/transactions", params)
    except NotFound:
        raise ToolError(f"No Pi account {account} exists on {NETWORK}.") from None
    records = _records(page)
    return {
        "network": NETWORK,
        "account": account,
        "transactions": [_format_tx(r) for r in records],
        "next_cursor": _next_cursor(records),
    }


@mcp.tool(title="Pi transaction details", annotations=READ_ONLY)
async def get_transaction(tx_hash: str) -> dict[str, Any]:
    """Full details of one Pi transaction by its 64-character hash: who sent it, when,
    the fee, the memo, and every operation inside it (payments, account creation,
    lockup claims and so on)."""
    h = (tx_hash or "").strip().lower()
    if not TX_HASH_RE.match(h):
        raise ToolError("A transaction hash is 64 hexadecimal characters.")
    try:
        tx = await horizon_get(f"/transactions/{h}")
    except NotFound:
        raise ToolError(f"No transaction {h} exists on {NETWORK}.") from None
    ops = await horizon_get(f"/transactions/{h}/operations", {"limit": 100})
    operations = []
    for op in _records(ops):
        clean = _strip(op)
        for key in ("id", "paging_token", "transaction_hash", "type_i", "transaction_successful"):
            clean.pop(key, None)
        operations.append(clean)
    return {
        "network": NETWORK,
        "hash": tx.get("hash"),
        "successful": tx.get("successful"),
        "ledger": tx.get("ledger"),
        "created_at": tx.get("created_at"),
        "source_account": tx.get("source_account"),
        "fee_charged_pi": _stroops_to_pi(tx.get("fee_charged", 0)),
        "max_fee_pi": _stroops_to_pi(tx.get("max_fee", 0)),
        "memo": tx.get("memo"),
        "memo_type": tx.get("memo_type"),
        "operation_count": tx.get("operation_count"),
        "operations": operations,
    }


@mcp.tool(title="Pi ledger (block) details", annotations=READ_ONLY)
async def get_ledger(sequence: int) -> dict[str, Any]:
    """Details of one Pi ledger (block) by its sequence number: close time, transaction
    and operation counts, base fee, reserve and protocol version."""
    if int(sequence) < 1:
        raise ToolError("A ledger sequence is a positive number.")
    try:
        led = await horizon_get(f"/ledgers/{int(sequence)}")
    except NotFound:
        raise ToolError(f"Ledger {sequence} does not exist on {NETWORK} (or is not stored by this API).") from None
    return {
        "network": NETWORK,
        "sequence": led.get("sequence"),
        "hash": led.get("hash"),
        "previous_hash": led.get("prev_hash"),
        "closed_at": led.get("closed_at"),
        "successful_transactions": led.get("successful_transaction_count"),
        "failed_transactions": led.get("failed_transaction_count"),
        "operations": led.get("operation_count"),
        "base_fee_pi": _stroops_to_pi(led.get("base_fee_in_stroops", 0)),
        "base_reserve_pi": _stroops_to_pi(led.get("base_reserve_in_stroops", 0)),
        "fee_pool": led.get("fee_pool"),
        "total_coins_in_ledger_header": led.get("total_coins"),
        "protocol_version": led.get("protocol_version"),
    }


@mcp.tool(title="Find Pi tokens", annotations=READ_ONLY)
async def search_assets(asset_code: str, limit: int = 10) -> dict[str, Any]:
    """Find tokens issued on the Pi blockchain by their code (for example 'USD'). Shows
    each issuer, how many wallets hold it, and the amount held. Anyone can issue a token
    with any code, so always check the issuer. limit: 1 to 50 (default 10)."""
    code = (asset_code or "").strip()
    if not ASSET_CODE_RE.match(code):
        raise ToolError("A token code is 1 to 12 letters or digits.")
    page = await horizon_get("/assets", {"asset_code": code, "limit": _limit(limit, 10, 50)})
    return {
        "network": NETWORK,
        "asset_code": code,
        "warning": "Anyone can create a token with any code. Check the issuer before trusting it.",
        "assets": [
            {
                "asset": f"{r.get('asset_code')}:{r.get('asset_issuer')}",
                "issuer": r.get("asset_issuer"),
                "holders": (r.get("accounts") or {}).get("authorized"),
                "amount_held": (r.get("balances") or {}).get("authorized"),
                "claimable_balances_amount": r.get("claimable_balances_amount"),
                "flags": r.get("flags"),
            }
            for r in _records(page)
        ],
    }


# ---------------------------------------------------------------------------
# More lookups: full activity, balance changes, lockups a wallet created,
# recent blocks, transactions in a block, the live network feed, and any ID
# ---------------------------------------------------------------------------

_OP_NOISE = {"_links", "paging_token", "type_i", "transaction_successful", "transaction_hash", "id", "created_at", "source_account", "type"}


def _decode_data(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    try:
        return base64.b64decode(value).decode("utf-8", "replace")[:200]
    except (ValueError, TypeError):
        return value


def _format_operation(op: dict[str, Any], account: str | None = None) -> dict[str, Any]:
    kind = op.get("type") or ""
    item: dict[str, Any] = {
        "id": op.get("id"),
        "type": kind,
        "created_at": op.get("created_at"),
        "source_account": op.get("source_account"),
        "successful": op.get("transaction_successful"),
        "transaction_hash": op.get("transaction_hash"),
    }
    money = _money_fields(op)
    if money:
        item.update(money)
        item["direction"] = _direction(item, account)
    elif kind == "create_claimable_balance":
        asset = op.get("asset", "")
        item.update(
            amount=op.get("amount"),
            asset="Pi" if asset == "native" else asset,
            claimants=[c.get("destination") for c in op.get("claimants", [])],
        )
    elif kind == "claim_claimable_balance":
        item.update(balance_id=op.get("balance_id"), claimant=op.get("claimant"))
    elif kind == "change_trust":
        item.update(asset=_asset_label(op), limit=op.get("limit"))
    elif kind == "manage_data":
        item.update(name=op.get("name"), value=_decode_data(op.get("value")))
    else:
        details = {k: v for k, v in _strip(op).items() if k not in _OP_NOISE}
        if details:
            item["details"] = details
    return item


@mcp.tool(title="Pi wallet activity (every operation)", annotations=READ_ONLY)
async def get_account_activity(account_id: str, limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """Everything a Pi wallet did or was part of, newest first: payments, account creation,
    lockups created and claimed, tokens added, data and settings changes. Each item has its
    type, time, amount where there is one, and the transaction hash. Shows more than
    get_payments, which only lists Pi moving in or out. limit: 1 to 50 (default 10). Pass
    next_cursor from a previous result to page further back."""
    account = _check_account(account_id)
    try:
        page = await horizon_get(f"/accounts/{account}/operations", _paging(limit, cursor))
    except NotFound:
        raise ToolError(f"No Pi account {account} exists on {NETWORK}.") from None
    records = _records(page)
    return {
        "network": NETWORK,
        "account": account,
        "activity": [_format_operation(r, account) for r in records],
        "next_cursor": _next_cursor(records),
    }


_EFFECT_SIGN = {"account_credited": "in", "account_created": "in", "account_debited": "out"}


@mcp.tool(title="Pi wallet balance changes", annotations=READ_ONLY)
async def get_balance_changes(account_id: str, limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """Every change recorded on a Pi wallet, newest first: Pi credited and debited (change
    'in' or 'out'), lockups created, lockups claimed, signers and tokens added. Useful for
    questions like 'how much did I receive from unlocked lockups last month'. limit: 1 to 50
    (default 10). Pass next_cursor from a previous result to page further back."""
    account = _check_account(account_id)
    try:
        page = await horizon_get(f"/accounts/{account}/effects", _paging(limit, cursor))
    except NotFound:
        raise ToolError(f"No Pi account {account} exists on {NETWORK}.") from None
    records = _records(page)
    out = []
    for e in records:
        kind = e.get("type")
        amount = e.get("amount", e.get("starting_balance"))
        if e.get("asset_type"):
            asset = _asset_label(e)
        elif e.get("asset"):
            asset = "Pi" if e["asset"] == "native" else e["asset"]
        else:
            asset = "Pi" if amount is not None else None
        out.append(
            {
                "type": kind,
                "created_at": e.get("created_at"),
                "change": _EFFECT_SIGN.get(kind),
                "amount": amount,
                "asset": asset,
                "balance_id": e.get("balance_id"),
                "operation_id": str(int(str(e.get("id", "0")).split("-")[0] or 0)),
            }
        )
    return {"network": NETWORK, "account": account, "changes": out, "next_cursor": _next_cursor(records)}


def _format_balance(rec: dict[str, Any], now: datetime) -> dict[str, Any]:
    recipients = []
    for c in rec.get("claimants", []):
        text, ok, unlock = _describe_predicate(c.get("predicate", {}), now)
        recipients.append(
            {"destination": c.get("destination"), "condition": text, "claimable_now": ok, "unlocks_at": unlock}
        )
    asset = rec.get("asset", "")
    return {
        "id": rec.get("id"),
        "amount": rec.get("amount"),
        "asset": "Pi" if asset == "native" else asset,
        "sponsor": rec.get("sponsor"),
        "recipients": recipients,
        "last_modified_time": rec.get("last_modified_time"),
    }


@mcp.tool(title="Pi lockups a wallet created", annotations=READ_ONLY)
async def get_created_lockups(account_id: str, limit: int = 50) -> dict[str, Any]:
    """Lockups and other claimable balances that a Pi wallet created (it is the sponsor),
    whether for itself or for someone else, with who can claim each one and when. Lockups a
    wallet received from others are in get_claimable_balances instead. limit: 1 to 200
    (default 50)."""
    account = _check_account(account_id)
    page = await horizon_get("/claimable_balances", {"sponsor": account, "limit": _limit(limit, 50, 200), "order": "asc"})
    now = _now()
    items = [_format_balance(r, now) for r in _records(page)]
    for i in items:
        i["for_self"] = all(r["destination"] == account for r in i["recipients"])
    total = sum((Decimal(i["amount"]) for i in items if i["asset"] == "Pi"), Decimal(0))
    return {
        "network": NETWORK,
        "account": account,
        "count": len(items),
        "total_pi": str(total.quantize(SEVEN_PLACES)),
        "for_self_count": sum(1 for i in items if i["for_self"]),
        "for_others_count": sum(1 for i in items if not i["for_self"]),
        "items": items,
    }


def _format_ledger_row(led: dict[str, Any]) -> dict[str, Any]:
    return {
        "sequence": led.get("sequence"),
        "closed_at": led.get("closed_at"),
        "successful_transactions": led.get("successful_transaction_count"),
        "failed_transactions": led.get("failed_transaction_count"),
        "operations": led.get("operation_count"),
    }


@mcp.tool(title="Recent Pi blocks", annotations=READ_ONLY)
async def get_recent_ledgers(limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """The newest Pi ledgers (blocks), newest first, with close time and how many
    transactions and operations each held. limit: 1 to 50 (default 10). Pass next_cursor
    from a previous result to page further back."""
    page = await horizon_get("/ledgers", _paging(limit, cursor))
    records = _records(page)
    return {"network": NETWORK, "ledgers": [_format_ledger_row(r) for r in records], "next_cursor": _next_cursor(records)}


@mcp.tool(title="Transactions in a Pi block", annotations=READ_ONLY)
async def get_ledger_transactions(sequence: int, limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """The transactions inside one Pi ledger (block), including failed ones: hash, sender,
    fee, number of operations and memo. limit: 1 to 50 (default 10). Pass next_cursor from
    a previous result to page further."""
    if int(sequence) < 1:
        raise ToolError("A ledger sequence is a positive number.")
    params = _paging(limit, cursor)
    params["include_failed"] = "true"
    try:
        page = await horizon_get(f"/ledgers/{int(sequence)}/transactions", params)
    except NotFound:
        raise ToolError(f"Ledger {sequence} does not exist on {NETWORK} (or is not stored by this API).") from None
    records = _records(page)
    return {
        "network": NETWORK,
        "sequence": int(sequence),
        "transactions": [_format_tx(r) for r in records],
        "next_cursor": _next_cursor(records),
    }


@mcp.tool(title="Live Pi network feed", annotations=READ_ONLY)
async def get_network_feed(kind: str = "payments", limit: int = 10, cursor: str | None = None) -> dict[str, Any]:
    """What is happening on the whole Pi blockchain right now, newest first. kind:
    'payments' (Pi moving between any wallets, with memo) or 'transactions' (every
    transaction). limit: 1 to 50 (default 10). Pass next_cursor from a previous result to
    page further back."""
    kind = (kind or "payments").strip().lower()
    if kind not in ("payments", "transactions"):
        raise ToolError("kind must be 'payments' or 'transactions'.")
    params = _paging(limit, cursor)
    if kind == "payments":
        params["join"] = "transactions"
        records = _records(await horizon_get("/payments", params))
        return {"network": NETWORK, "kind": kind, "payments": [_format_payment(r) for r in records], "next_cursor": _next_cursor(records)}
    records = _records(await horizon_get("/transactions", params))
    return {"network": NETWORK, "kind": kind, "transactions": [_format_tx(r) for r in records], "next_cursor": _next_cursor(records)}


@mcp.tool(title="Look up anything on Pi by its ID", annotations=READ_ONLY)
async def lookup_by_id(item_id: str) -> dict[str, Any]:
    """Look up any item on the Pi blockchain from its identifier and say what it is: a
    wallet address (G..., 56 characters), a transaction hash (64 hex characters), a block
    number, an operation ID (a long number, as shown in activity results), or a lockup /
    claimable balance ID (72 hex characters). Returns {kind, result}."""
    raw = (item_id or "").strip().replace(",", "")
    _reject_secrets(raw)
    if ACCOUNT_RE.match(raw.upper()):
        return {"kind": "account", "result": await account_summary(raw)}
    if TX_HASH_RE.match(raw):
        return {"kind": "transaction", "result": await get_transaction(raw)}
    if BALANCE_ID_RE.match(raw):
        bid = raw.lower()
        try:
            rec = await horizon_get(f"/claimable_balances/{bid}")
        except NotFound:
            raise ToolError(
                f"Lockup {bid} does not exist on {NETWORK}. It may have been claimed already: "
                "claimed balances disappear from the chain, but the claim shows in the wallet's activity."
            ) from None
        return {"kind": "claimable_balance", "result": {"network": NETWORK, **_format_balance(rec, _now())}}
    if OPERATION_ID_RE.match(raw):
        try:
            op = await horizon_get(f"/operations/{raw}")
        except NotFound:
            raise ToolError(f"Operation {raw} does not exist on {NETWORK}.") from None
        return {"kind": "operation", "result": {"network": NETWORK, **_format_operation(op)}}
    if LEDGER_RE.match(raw.lstrip("#")):
        return {"kind": "ledger", "result": await get_ledger(int(raw.lstrip("#")))}
    raise ToolError(
        "Unrecognised ID. Use a wallet address (G...), a 64-character transaction hash, a block "
        "number, an operation ID, or a 72-character lockup ID."
    )


# ---------------------------------------------------------------------------
# Pi knowledge base: unofficial community summaries with links to sources.
# A copy ships inside the image. Newer entries are pulled from the project's GitHub
# repository every few hours, so a new article reaches every install without a new
# image. Set KNOWLEDGE_URL to another https address, or to "off" to use only the copy.
# ---------------------------------------------------------------------------

DEFAULT_KNOWLEDGE_URL = "https://raw.githubusercontent.com/anyoungjoo/pi-blockchain-mcp/main/knowledge/index.json"
KNOWLEDGE_URL = (os.environ.get("KNOWLEDGE_URL") or DEFAULT_KNOWLEDGE_URL).strip()
KNOWLEDGE_REFRESH_SECONDS = 6 * 3600
KNOWLEDGE_RETRY_SECONDS = 30 * 60  # after a failed fetch, try again sooner
KNOWLEDGE_MAX_BYTES = 5_000_000
_DOC_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,59}$")
_TEXT_FIELDS = ("title_ko", "title_en", "summary_ko", "summary_en", "body_ko", "body_en", "category", "as_of")
_HANGUL_RUN = re.compile(r"[가-힣]+")
_WORD = re.compile(r"[a-z0-9]+")
_FIELD_WEIGHTS = (("title", 6.0), ("tags", 5.0), ("summary", 3.0), ("body", 1.0))
# Question words that would otherwise match almost every entry.
_STOP_TERMS = {
    "pi", "what", "how", "why", "when", "who", "is", "are", "the", "a", "an", "to", "of", "do", "does", "can", "i", "my", "me", "about", "and", "or", "in", "on", "for", "it",
    "어떻", "떻게", "하나", "나요", "알려", "려줘", "뭐야", "무엇", "엇인", "인가", "가요", "있나", "해요", "해줘", "주세", "세요", "되나", "는지", "인지", "파이",
}


def _terms(text: str) -> set[str]:
    """Search terms: English words, plus Korean two-letter pieces so that word endings
    (조사) do not stop a match."""
    text = (text or "").lower()
    out = set(_WORD.findall(text))
    for run in _HANGUL_RUN.findall(text):
        if len(run) == 1:
            out.add(run)
        out.update(run[i : i + 2] for i in range(len(run) - 1))
    return out


def _clean_doc(d: Any) -> dict[str, Any] | None:
    if not isinstance(d, dict) or not _DOC_ID_RE.match(str(d.get("id", ""))):
        return None
    doc: dict[str, Any] = {"id": d["id"]}
    for key in _TEXT_FIELDS:
        value = d.get(key, "")
        doc[key] = value[:40000] if isinstance(value, str) else ""
    doc["official"] = bool(d.get("official"))
    doc["tags"] = [t[:60] for t in d.get("tags", []) if isinstance(t, str)][:40]
    doc["sources"] = [
        {"title": str(s.get("title", ""))[:200], "url": s["url"], "date": str(s.get("date", ""))[:10]}
        for s in d.get("sources", [])
        if isinstance(s, dict) and isinstance(s.get("url"), str) and s["url"].startswith("https://")
    ][:80]
    doc["_t"] = {
        "title": _terms(doc["title_ko"] + " " + doc["title_en"] + " " + doc["id"].replace("-", " ")),
        "tags": _terms(" ".join(doc["tags"])),
        "summary": _terms(doc["summary_ko"] + " " + doc["summary_en"]),
        "body": _terms(doc["body_ko"] + " " + doc["body_en"]),
    }
    return doc


def _parse_knowledge(data: Any) -> dict[str, Any] | None:
    if not isinstance(data, dict) or not isinstance(data.get("docs"), list):
        return None
    docs = [d for d in (_clean_doc(x) for x in data["docs"]) if d]
    if not docs:
        return None
    return {"docs": docs, "generated_at": str(data.get("generated_at", ""))[:40]}


def _load_bundled_knowledge() -> dict[str, Any]:
    path = Path(__file__).with_name("knowledge.json")
    try:
        parsed = _parse_knowledge(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        parsed = None
    # "checked" far in the past, so the first request starts a fetch.
    return {**(parsed or {"docs": [], "generated_at": ""}), "source": "bundled", "checked": float("-inf")}


_knowledge = _load_bundled_knowledge()
_knowledge_lock = asyncio.Lock()


async def _refresh_knowledge() -> None:
    """Fetch the knowledge file from KNOWLEDGE_URL and keep it if it is valid and not older."""
    global _knowledge
    async with _knowledge_lock:
        if time.monotonic() - _knowledge["checked"] <= KNOWLEDGE_REFRESH_SECONDS:
            return
        ok = False
        try:
            async with httpx.AsyncClient(timeout=10.0, follow_redirects=False) as client:
                resp = await client.get(KNOWLEDGE_URL, headers={"User-Agent": f"pi-blockchain-mcp/{VERSION}"})
            if resp.status_code == 200 and len(resp.content) <= KNOWLEDGE_MAX_BYTES:
                parsed = _parse_knowledge(resp.json())
                if parsed:
                    ok = True
                    if parsed["generated_at"] >= _knowledge.get("generated_at", ""):
                        _knowledge = {**parsed, "source": "remote"}
        except (httpx.HTTPError, ValueError):
            pass  # keep the copy we have
        now = time.monotonic()
        _knowledge["checked"] = now if ok else now - KNOWLEDGE_REFRESH_SECONDS + KNOWLEDGE_RETRY_SECONDS


_refresh_task: asyncio.Task | None = None


async def _knowledge_docs(wait: bool = False) -> list[dict[str, Any]]:
    """The knowledge entries. When the copy is old, a refresh from KNOWLEDGE_URL runs in
    the background and this call answers from the copy at hand (wait=True waits for it)."""
    global _refresh_task
    if KNOWLEDGE_URL.startswith("https://") and time.monotonic() - _knowledge["checked"] > KNOWLEDGE_REFRESH_SECONDS:
        if _refresh_task is None or _refresh_task.done():
            _refresh_task = asyncio.create_task(_refresh_knowledge())
        if wait:
            await asyncio.shield(_refresh_task)
    return _knowledge["docs"]


def _public_doc(doc: dict[str, Any], *, full: bool) -> dict[str, Any]:
    keys = ("id", "category", "title_ko", "title_en", "official", "as_of", "summary_ko", "summary_en", "sources")
    out = {k: doc[k] for k in keys}
    if full:
        out.update(tags=doc["tags"], body_ko=doc["body_ko"], body_en=doc["body_en"])
    return out


def search_knowledge(docs: list[dict[str, Any]], query: str, limit: int, category: str | None = None) -> list[dict[str, Any]]:
    q = _terms(query) - _STOP_TERMS
    phrase = (query or "").strip().lower()
    scored = []
    for doc in docs:
        if category and doc["category"] != category:
            continue
        score = sum(w for field, w in _FIELD_WEIGHTS for t in q if t in doc["_t"][field])
        if phrase and (phrase in doc["title_ko"].lower() or phrase in doc["title_en"].lower()):
            score += 10
        if score > 0:
            scored.append((score, doc))
    scored.sort(key=lambda s: s[1]["id"])
    scored.sort(key=lambda s: s[1]["as_of"], reverse=True)  # equal scores: newer first
    scored.sort(key=lambda s: -s[0])
    return [{**_public_doc(d, full=False), "score": round(s, 1)} for s, d in scored[:limit]]


@mcp.tool(title="Search the Pi knowledge base", annotations=READ_ONLY)
async def search_pi_knowledge(query: str = "", limit: int = 5, category: str | None = None) -> dict[str, Any]:
    """Search plain-language entries about Pi Network itself: what Pi is, mining and the
    mining rate, security circle, KYC, Mainnet checklist and migration, Open Network,
    wallet and passphrase safety, lockups, fees, nodes, SoloHost, Pi Browser, App Studio,
    developer tools and SDK, partners and investments, the roadmap and whitepaper,
    key numbers, ecosystem events, and common scams. Korean or English
    queries both work. Returns titles, short summaries, dates and source links; call
    get_pi_knowledge with an id for the full entry. Leave query empty to list every
    entry, newest first (use category 'news' for recent announcements). category
    (optional): basics, mining, kyc-mainnet, wallet, node, developers, ecosystem,
    partners (partnerships, investments, research support), roadmap (roadmap and
    whitepaper), safety, technology, history, news. limit: 1 to 20 (default 5). New entries are
    added over time. These are unofficial community summaries: cite their sources and
    dates."""
    docs = await _knowledge_docs()
    cat = (category or "").strip().lower() or None
    if not (query or "").strip():
        listed = sorted((d for d in docs if not cat or d["category"] == cat), key=lambda d: d["as_of"], reverse=True)
        return {
            "count": len(listed),
            "updated": _knowledge.get("generated_at", ""),
            "entries": [
                {"id": d["id"], "category": d["category"], "as_of": d["as_of"], "title_ko": d["title_ko"], "title_en": d["title_en"]}
                for d in listed
            ],
        }
    results = search_knowledge(docs, query, _limit(limit, 5, 20), cat)
    return {
        "query": query,
        "results": results,
        "note": "Unofficial community summaries with sources. Call get_pi_knowledge(id) for the full text."
        if results
        else "Nothing matched. Try other words, or leave query empty to list all entries.",
    }


@mcp.tool(title="Read a Pi knowledge entry", annotations=READ_ONLY)
async def get_pi_knowledge(doc_id: str) -> dict[str, Any]:
    """The full text of one Pi knowledge entry (Korean and English), with its sources and
    the date it describes. Get ids from search_pi_knowledge."""
    key = (doc_id or "").strip().lower()
    for doc in await _knowledge_docs():
        if doc["id"] == key:
            return {**_public_doc(doc, full=True), "disclaimer": "Unofficial community summary. Check the linked sources for the latest official word."}
    raise ToolError(f"Knowledge entry '{key}' does not exist. Use search_pi_knowledge to find ids.")


# ---------------------------------------------------------------------------
# Web UI shown in the Pi Desktop tab
# ---------------------------------------------------------------------------

UI_TEMPLATE = (Path(__file__).with_name("ui.html")).read_text(encoding="utf-8")


def _render_ui() -> str:
    config = {
        "mode": "node",
        "network": NETWORK,
        "horizon": HORIZON_URL,
        "publicPort": PUBLIC_PORT,
        "version": VERSION,
        "warning": CONFIG_WARNING,
        "hosted": HOSTED,
        "hostedMcp": HOSTED_MCP_URL,
    }
    safe = json.dumps(config).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return UI_TEMPLATE.replace("__CONFIG_JSON__", safe).replace("__VERSION__", html.escape(VERSION))


@mcp.custom_route("/healthz", methods=["GET"], include_in_schema=False)
async def healthz(_: Request) -> JSONResponse:
    return JSONResponse({"status": "ok"})


@mcp.custom_route("/api/status", methods=["GET"], include_in_schema=False)
async def api_status(_: Request) -> JSONResponse:
    try:
        ledger = await _latest_ledger(max_age=10)
        return JSONResponse(
            {
                "ok": True,
                "network": NETWORK,
                "latest_ledger": ledger.get("sequence"),
                "closed_at": ledger.get("closed_at"),
                "warning": CONFIG_WARNING,
            }
        )
    except Exception as exc:  # the page only needs up/down
        return JSONResponse({"ok": False, "network": NETWORK, "error": str(exc)}, status_code=200)


@mcp.custom_route("/api/account", methods=["GET"], include_in_schema=False)
async def api_account(request: Request) -> JSONResponse:
    try:
        return JSONResponse(await account_summary(request.query_params.get("id", "")))
    except ToolError as exc:
        return JSONResponse({"error": str(exc)}, status_code=400)
    except Exception:
        return JSONResponse({"error": "Lookup failed. Try again in a moment."}, status_code=502)


def _ui_int(value: str | None, default: int) -> int:
    try:
        return int(value) if value not in (None, "") else default
    except ValueError:
        raise ToolError("Expected a number.") from None


# One read-only endpoint per lookup the page offers. Each one calls the same
# function the MCP tool uses, so the page and the AI always agree.
_UI_LOOKUPS = {
    "status": lambda q: network_status(),
    "account": lambda q: account_summary(q.get("id", "")),
    "lockups": lambda q: get_claimable_balances(q.get("id", ""), _ui_int(q.get("limit"), 50)),
    "payments": lambda q: get_payments(q.get("id", ""), _ui_int(q.get("limit"), 10), q.get("cursor")),
    "transactions": lambda q: get_transactions(q.get("id", ""), _ui_int(q.get("limit"), 10), q.get("cursor")),
    "tx": lambda q: get_transaction(q.get("id", "")),
    "ledger": lambda q: get_ledger(_ui_int(q.get("id"), 0)),
    "assets": lambda q: search_assets(q.get("id", ""), _ui_int(q.get("limit"), 10)),
    "activity": lambda q: get_account_activity(q.get("id", ""), _ui_int(q.get("limit"), 10), q.get("cursor")),
    "changes": lambda q: get_balance_changes(q.get("id", ""), _ui_int(q.get("limit"), 10), q.get("cursor")),
    "created": lambda q: get_created_lockups(q.get("id", ""), _ui_int(q.get("limit"), 50)),
    "ledgers": lambda q: get_recent_ledgers(_ui_int(q.get("limit"), 10), q.get("cursor")),
    "blocktx": lambda q: get_ledger_transactions(_ui_int(q.get("id"), 0), _ui_int(q.get("limit"), 10), q.get("cursor")),
    "feed": lambda q: get_network_feed(q.get("kind") or q.get("id") or "payments", _ui_int(q.get("limit"), 10), q.get("cursor")),
    "find": lambda q: lookup_by_id(q.get("id", "")),
}


@mcp.custom_route("/api/knowledge", methods=["GET"], include_in_schema=False)
async def api_knowledge(_: Request) -> JSONResponse:
    docs = await _knowledge_docs(wait=True)
    return JSONResponse(
        {"generated_at": _knowledge.get("generated_at", ""), "source": _knowledge.get("source", "bundled"),
         "docs": [_public_doc(d, full=True) for d in docs]},
        headers={"Cache-Control": "max-age=600"},
    )


# Screen text in other languages, one JSON file per language code, loaded when a user picks it.
I18N_DIR = Path(__file__).with_name("i18n")
_I18N_CODE_RE = re.compile(r"^[a-z]{2,3}$")


@mcp.custom_route("/api/i18n/{code}", methods=["GET"], include_in_schema=False)
async def api_i18n(request: Request) -> JSONResponse:
    code = request.path_params.get("code", "")
    path = I18N_DIR / f"{code}.json"
    if not _I18N_CODE_RE.match(code) or not path.is_file():
        return JSONResponse({"error": "Unknown language.", "code": "not_found"}, status_code=404)
    return JSONResponse(json.loads(path.read_text(encoding="utf-8")), headers={"Cache-Control": "max-age=3600"})


@mcp.custom_route("/api/q/{kind}", methods=["GET"], include_in_schema=False)
async def api_lookup(request: Request) -> JSONResponse:
    handler = _UI_LOOKUPS.get(request.path_params.get("kind", ""))
    if handler is None:
        return JSONResponse({"error": "Unknown lookup.", "code": "unknown"}, status_code=404)
    try:
        return JSONResponse(await handler(request.query_params))
    except ToolError as exc:
        msg = str(exc)
        code = "not_found" if ("does not exist" in msg or "exists on" in msg) else "invalid"
        if "passphrase" in msg or "secret key" in msg:
            code = "secret"
        return JSONResponse({"error": msg, "code": code}, status_code=400)
    except Exception:
        return JSONResponse({"error": "Lookup failed. Try again in a moment.", "code": "failed"}, status_code=502)


@mcp.custom_route("/", methods=["GET"], include_in_schema=False)
async def index(_: Request) -> HTMLResponse:
    return HTMLResponse(_render_ui(), headers={"Cache-Control": "no-store"})


class RateLimit:
    """Per-visitor request limits (a sliding one-minute window).

    /api/ (the app screen) gets the base limit. /mcp gets five times as much, because the
    Claude app reaches MCP servers from Anthropic's own servers, so many people can share
    one address there.
    """

    def __init__(self, app: Any, per_minute: int) -> None:
        self.app, self.per_minute = app, per_minute
        self.hits: dict[str, list[float]] = {}
        self.swept = time.monotonic()

    def _client(self, scope: dict[str, Any]) -> str:
        # Behind Cloud Run the visitor is the last address Google's front end appends.
        for name, value in scope.get("headers") or []:
            if name == b"x-forwarded-for":
                parts = [x.strip() for x in value.decode("latin-1").split(",") if x.strip()]
                if parts:
                    return parts[-1]
        client = scope.get("client")
        return client[0] if client else "?"

    async def __call__(self, scope: dict[str, Any], receive: Any, send: Any) -> None:
        path = scope.get("path", "")
        if scope.get("type") != "http" or not (path.startswith("/mcp") or path.startswith("/api/")):
            return await self.app(scope, receive, send)
        now = time.monotonic()
        if now - self.swept > 300:
            self.hits = {k: [t for t in v if now - t < 60] for k, v in self.hits.items()}
            self.hits = {k: v for k, v in self.hits.items() if v}
            self.swept = now
        mcp_path = path.startswith("/mcp")
        who = ("mcp:" if mcp_path else "api:") + self._client(scope)
        limit = self.per_minute * (5 if mcp_path else 1)
        recent = [t for t in self.hits.get(who, []) if now - t < 60]
        if len(recent) >= limit:
            response = JSONResponse(
                {"error": "Too many requests. Please wait a minute and try again.", "code": "rate_limited"},
                status_code=429, headers={"Retry-After": "30"},
            )
            return await response(scope, receive, send)
        recent.append(now)
        self.hits[who] = recent
        return await self.app(scope, receive, send)


def main() -> None:
    import uvicorn

    app: Any = mcp.streamable_http_app(
        stateless_http=True,
        json_response=True,
        host="0.0.0.0",
        # Pi Desktop and the SoloHost Remote gateway reach this server under host names
        # that cannot be known in advance, the public server sits behind Cloud Run's own
        # front end, and every tool only reads public chain data, so the Host-header
        # allowlist is switched off.
        transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
    )
    if RATE_LIMIT_PER_MINUTE > 0:
        app = RateLimit(app, RATE_LIMIT_PER_MINUTE)
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="info", proxy_headers=False)


if __name__ == "__main__":
    main()
