"""
End-to-end smoke test: connects to a running Wallet AI Mate server over
streamable HTTP, lists its tools and calls every one against live chain data.

Usage: python smoke_test.py [base_url]     (default http://127.0.0.1:31415)
Exit code 0 when every check passes.
"""

from __future__ import annotations

import asyncio
import json
import sys
import urllib.error
import urllib.request

from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:31415").rstrip("/")

EXPECTED_TOOLS = {
    "network_status",
    "get_account",
    "get_claimable_balances",
    "get_payments",
    "get_transactions",
    "get_transaction",
    "get_ledger",
    "search_assets",
    "get_account_activity",
    "get_balance_changes",
    "get_created_lockups",
    "get_recent_ledgers",
    "get_ledger_transactions",
    "get_network_feed",
    "lookup_by_id",
    "search_pi_knowledge",
    "get_pi_knowledge",
}

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}{(' - ' + detail) if detail else ''}")
    if not ok:
        failures.append(name)


def payload(result) -> dict:
    if getattr(result, "structured_content", None):
        data = result.structured_content
        # The SDK wraps non-object results as {"result": ...}; lookup_by_id has its own "result" key.
        return data["result"] if isinstance(data, dict) and list(data) == ["result"] else data
    text = "".join(getattr(c, "text", "") for c in result.content)
    try:
        return json.loads(text)
    except ValueError:
        return {"_text": text}


def http_json(path: str) -> dict:
    with urllib.request.urlopen(BASE + path, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


async def main() -> int:
    print(f"Testing {BASE}\n\nHTTP routes")
    if ".run.app" in BASE:
        # Cloud Run's front end keeps /healthz for itself, so it never reaches the app.
        print("  [SKIP] /healthz (reserved on Cloud Run)")
    else:
        check("/healthz", http_json("/healthz").get("status") == "ok")
    status = http_json("/api/status")
    check("/api/status", status.get("ok") is True, f"ledger {status.get('latest_ledger')}")
    with urllib.request.urlopen(BASE + "/", timeout=20) as resp:
        page = resp.read().decode("utf-8")
    check("/ (UI page)", "Wallet AI Mate" in page and "__CONFIG_JSON__" not in page and '"mode": "node"' in page)
    kb = http_json("/api/knowledge")
    docs = kb.get("docs", [])
    check("/api/knowledge", len(docs) >= 50 and all(d.get("sources") for d in docs), f"{len(docs)} entries, generated {kb.get('generated_at')}")
    langs = ("ja", "zh", "vi", "id", "fil", "th", "ms", "hi", "bn", "ur", "fr", "de", "it", "es", "pt", "km", "my", "ar", "mn")
    loaded = [code for code in langs if isinstance(http_json("/api/i18n/" + code).get("kb"), dict)]
    check("/api/i18n", len(loaded) == len(langs), f"{len(loaded)} of {len(langs)} languages")
    try:
        http_json("/api/i18n/xx")
        check("/api/i18n unknown", False, "expected 404")
    except urllib.error.HTTPError as exc:
        check("/api/i18n unknown", exc.code == 404, "404 for an unknown language")
    for kind in ("feed", "ledgers"):
        data = http_json("/api/q/" + kind)
        check("/api/q/" + kind, bool(data.get("payments") or data.get("ledgers")), f"{len(data.get('payments') or data.get('ledgers') or [])} rows")
    q_status = http_json("/api/q/status")
    check("/api/q/status", isinstance(q_status.get("latest_ledger"), int), f"ledger {q_status.get('latest_ledger')}")
    try:
        urllib.request.urlopen(BASE + "/api/q/account?id=not-a-wallet", timeout=20)
        check("/api/q rejects a bad address", False, "expected HTTP 400")
    except urllib.error.HTTPError as exc:
        body = json.loads(exc.read().decode("utf-8"))
        check("/api/q rejects a bad address", exc.code == 400 and body.get("code") == "invalid")
    try:
        urllib.request.urlopen(BASE + "/api/q/account?id=" + "S" + "A" * 55, timeout=20)
        check("/api/q refuses a secret key", False, "expected HTTP 400")
    except urllib.error.HTTPError as exc:
        body = json.loads(exc.read().decode("utf-8"))
        check("/api/q refuses a secret key", exc.code == 400 and body.get("code") == "secret")

    print("\nMCP tools")
    async with streamable_http_client(BASE + "/mcp") as streams:
        read, write = streams[0], streams[1]
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            names = {t.name for t in tools.tools}
            check("list_tools", EXPECTED_TOOLS <= names, ", ".join(sorted(names)))
            def read_only(tool) -> bool:
                ann = tool.annotations
                return bool(ann and (getattr(ann, "read_only_hint", None) or getattr(ann, "readOnlyHint", None)))

            check("all tools read-only", all(read_only(t) for t in tools.tools))

            net = payload(await session.call_tool("network_status", {}))
            check("network_status", bool(net.get("latest_ledger")), f"network={net.get('network')} ledger={net.get('latest_ledger')}")

            # Find real accounts from the most recent payments on chain.
            led = await session.call_tool("get_ledger", {"sequence": int(net["latest_ledger"]) - 5})
            ledger = payload(led)
            check("get_ledger", ledger.get("sequence") == int(net["latest_ledger"]) - 5, f"closed {ledger.get('closed_at')}")

            with urllib.request.urlopen(
                net["horizon_url"] + "/claimable_balances?limit=1&order=desc", timeout=20
            ) as resp:
                cb = json.loads(resp.read().decode("utf-8"))["_embedded"]["records"][0]
            account = cb["claimants"][0]["destination"]

            acc = payload(await session.call_tool("get_account", {"account_id": account}))
            check(
                "get_account",
                "balance_pi" in acc and "available_pi" in acc,
                f"balance={acc.get('balance_pi')} available={acc.get('available_pi')} locked={acc.get('locked_pi')}",
            )

            claim = payload(await session.call_tool("get_claimable_balances", {"account_id": account, "limit": 5}))
            check(
                "get_claimable_balances",
                claim.get("count", 0) >= 1 and claim["items"][0].get("condition"),
                f"{claim.get('count')} items, first: {claim['items'][0].get('condition') if claim.get('items') else None}",
            )

            pays = payload(await session.call_tool("get_payments", {"account_id": account, "limit": 3}))
            check("get_payments", isinstance(pays.get("payments"), list), f"{len(pays.get('payments', []))} payments")

            txs = payload(await session.call_tool("get_transactions", {"account_id": account, "limit": 3}))
            check("get_transactions", bool(txs.get("transactions")), f"{len(txs.get('transactions', []))} transactions")

            tx_hash = txs["transactions"][0]["hash"]
            tx = payload(await session.call_tool("get_transaction", {"tx_hash": tx_hash}))
            check("get_transaction", tx.get("hash") == tx_hash and tx.get("operations"), f"{len(tx.get('operations', []))} operations")

            assets = payload(await session.call_tool("search_assets", {"asset_code": "USD", "limit": 3}))
            check("search_assets", isinstance(assets.get("assets"), list), f"{len(assets.get('assets', []))} found")

            act = payload(await session.call_tool("get_account_activity", {"account_id": account, "limit": 5}))
            check("get_account_activity", bool(act.get("activity")), f"{len(act.get('activity', []))} operations, first {act['activity'][0]['type'] if act.get('activity') else None}")

            chg = payload(await session.call_tool("get_balance_changes", {"account_id": account, "limit": 5}))
            check("get_balance_changes", bool(chg.get("changes")), f"{len(chg.get('changes', []))} changes")

            made = payload(await session.call_tool("get_created_lockups", {"account_id": account}))
            check("get_created_lockups", isinstance(made.get("items"), list) and "total_pi" in made, f"{made.get('count')} created, {made.get('total_pi')} Pi")

            recent = payload(await session.call_tool("get_recent_ledgers", {"limit": 3}))
            check("get_recent_ledgers", len(recent.get("ledgers", [])) == 3, f"newest #{recent['ledgers'][0]['sequence'] if recent.get('ledgers') else None}")

            # A busy block can hold more than one page (50) of transactions, so follow next_cursor.
            found_in_block, pages, cursor = False, 0, None
            while not found_in_block and pages < 10:
                args = {"sequence": tx["ledger"], "limit": 50}
                if cursor:
                    args["cursor"] = cursor
                in_block = payload(await session.call_tool("get_ledger_transactions", args))
                pages += 1
                found_in_block = any(t.get("hash") == tx_hash for t in in_block.get("transactions", []))
                cursor = in_block.get("next_cursor")
                if not cursor or not in_block.get("transactions"):
                    break
            check("get_ledger_transactions", found_in_block, f"block #{tx['ledger']}, found on page {pages}")

            feed = payload(await session.call_tool("get_network_feed", {"kind": "payments", "limit": 3}))
            check("get_network_feed", bool(feed.get("payments")), f"{len(feed.get('payments', []))} payments")

            found = [payload(await session.call_tool("lookup_by_id", {"item_id": v})).get("kind")
                     for v in (account, tx_hash, str(tx["ledger"]), cb["id"], str(act["activity"][0]["id"]))]
            check("lookup_by_id", found == ["account", "transaction", "ledger", "claimable_balance", "operation"], ", ".join(map(str, found)))

            hits = payload(await session.call_tool("search_pi_knowledge", {"query": "KYC는 어떻게 하나요?", "limit": 3}))
            top = (hits.get("results") or [{}])[0]
            check("search_pi_knowledge", "kyc" in top.get("id", ""), f"top: {top.get('id')}")
            latest = payload(await session.call_tool("search_pi_knowledge", {"query": "", "category": "news", "limit": 3}))
            dates = [e.get("as_of", "") for e in latest.get("entries", [])]
            check("search_pi_knowledge (news list)", len(dates) >= 3 and dates == sorted(dates, reverse=True), f"{len(dates)} news, newest {dates[0] if dates else None}")
            doc = payload(await session.call_tool("get_pi_knowledge", {"doc_id": top.get("id", "kyc")}))
            check("get_pi_knowledge", bool(doc.get("body_ko") and doc.get("sources")), f"{len(doc.get('sources', []))} sources")

            print("\nSafety guards")
            bad = await session.call_tool("get_account", {"account_id": "not-a-wallet"})
            check("rejects invalid address", bool(bad.is_error))
            phrase = " ".join(["word"] * 24)
            leak = await session.call_tool("get_account", {"account_id": phrase})
            leak_text = "".join(getattr(c, "text", "") for c in leak.content)
            check("warns on pasted passphrase", bool(leak.is_error) and "passphrase" in leak_text.lower())
            secret = await session.call_tool("get_account", {"account_id": "S" + "A" * 55})
            secret_text = "".join(getattr(c, "text", "") for c in secret.content)
            check("warns on pasted secret key", bool(secret.is_error) and "secret key" in secret_text.lower())

    print(f"\n{'ALL PASSED' if not failures else 'FAILED: ' + ', '.join(failures)}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
