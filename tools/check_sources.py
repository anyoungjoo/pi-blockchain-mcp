"""Find new material on the official Pi channels listed in knowledge/sources.json.

Lists new videos, blog posts, repository changes and Community Wiki edits that are newer
than what the knowledge base has already handled, plus official minepi.com guide pages
whose text changed, and writes them to knowledge/inbox.json for the updater
(knowledge/UPDATING.md). For pages only a fingerprint (hash and length) of the visible
text is stored, never the text. Uses only the Python standard library.

    python tools/check_sources.py              # list new items, write knowledge/inbox.json
    python tools/check_sources.py --mark-seen  # after updating: record the inbox items as handled
    python tools/check_sources.py --baseline   # first run: treat everything there now as handled
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOW = ROOT / "knowledge"
STATE = KNOW / "state.json"
INBOX = KNOW / "inbox.json"
UA = "pi-blockchain-mcp knowledge checker"
KEEP_SEEN = 500
ATOM = "{http://www.w3.org/2005/Atom}"
YT = "{http://www.youtube.com/xml/schemas/2015}"
MEDIA = "{http://search.yahoo.com/mrss/}"


def fetch(url: str, accept: str = "*/*") -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read(5_000_000)


def youtube_items(src: dict) -> list[dict]:
    root = ET.fromstring(fetch(f"https://www.youtube.com/feeds/videos.xml?channel_id={src['channel_id']}"))
    items = []
    for e in root.findall(f"{ATOM}entry"):
        vid = e.findtext(f"{YT}videoId", "")
        desc = e.find(f"{MEDIA}group/{MEDIA}description")
        items.append(
            {
                "id": vid,
                "title": e.findtext(f"{ATOM}title", ""),
                "date": e.findtext(f"{ATOM}published", "")[:10],
                "url": f"https://www.youtube.com/watch?v={vid}",
                "detail": (desc.text or "")[:600] if desc is not None else "",
            }
        )
    return items


def github_items(src: dict) -> list[dict]:
    data = json.loads(fetch(f"https://api.github.com/repos/{src['repo']}/commits?per_page=30", "application/vnd.github+json"))
    items = []
    for c in data:
        message = c["commit"]["message"]
        if message.startswith("Merge "):
            continue
        items.append(
            {
                "id": c["sha"][:12],
                "title": message.splitlines()[0][:160],
                "date": c["commit"]["committer"]["date"][:10],
                "url": c["html_url"],
                "detail": message[:600],
            }
        )
    return items


def rss_items(src: dict) -> list[dict]:
    root = ET.fromstring(fetch(src["feed"], "application/rss+xml, application/xml"))
    items = []
    for it in root.iter("item"):
        link = (it.findtext("link") or "").strip()
        try:
            date = parsedate_to_datetime(it.findtext("pubDate") or "").strftime("%Y-%m-%d")
        except (TypeError, ValueError):
            date = ""
        desc = re.sub(r"<[^>]+>", " ", html.unescape(it.findtext("description") or ""))
        items.append(
            {
                "id": link.rstrip("/").rsplit("/", 1)[-1],
                "title": html.unescape(it.findtext("title") or ""),
                "date": date,
                "url": link,
                "detail": " ".join(desc.split())[:300],
            }
        )
    return items


def wiki_items(src: dict) -> list[dict]:
    """Community Wiki (Confluence) pages; a new version of a page is a new item."""
    base, items, start = src["api"].rstrip("/"), [], 0
    while start < 1000:
        data = json.loads(fetch(f"{base}/rest/api/content?spaceKey={src['space']}&type=page&limit=100&start={start}&expand=version", "application/json"))
        for r in data.get("results", []):
            v = r.get("version", {})
            items.append(
                {
                    "id": f"{r['id']}:v{v.get('number', 0)}",
                    "title": r.get("title", ""),
                    "date": (v.get("when") or "")[:10],
                    "url": base + r.get("_links", {}).get("webui", ""),
                    "detail": "Community Wiki page edited (written by moderators, not an official statement)",
                }
            )
        if not data.get("_links", {}).get("next"):
            break
        start += 100
    return items


READERS = {"youtube": youtube_items, "github_commits": github_items, "rss": rss_items, "wiki": wiki_items}


def page_text(raw: bytes) -> str:
    """Visible text of an HTML page (scripts, styles and tags removed)."""
    s = raw.decode("utf-8", "replace")
    s = re.sub(r"(?is)<(script|style|noscript|svg|template)\b.*?</\1>", " ", s)
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    return " ".join(html.unescape(s).split())


def changed_pages(src: dict, state: dict, baseline: bool, today: str) -> tuple[list[dict], list[str]]:
    """Official pages whose visible text changed since it was last recorded.

    Only a fingerprint (sha256 and length) is kept in state.json. A page seen for the
    first time is recorded without being reported."""
    known = state.setdefault("pages", {})
    items, failed = [], []
    for page in src["pages"]:
        url = page["url"]
        try:
            text = page_text(fetch(url, "text/html"))
        except (urllib.error.URLError, TimeoutError, ValueError) as exc:
            failed.append(f"{src['id']} {url}: {exc}")
            continue
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        prev = known.get(url)
        if baseline or prev is None:
            known[url] = {"hash": digest, "chars": len(text), "date": today}
        elif prev.get("hash") != digest:
            items.append(
                {
                    "id": f"{url}#{digest[:12]}",
                    "title": f"Official page changed: {page['name']}",
                    "date": today,
                    "url": url,
                    "detail": f"visible text {prev.get('chars', '?')} -> {len(text)} characters (last recorded {prev.get('date', '?')}); compare with the entries that cite this page",
                    "hash": digest,
                    "chars": len(text),
                }
            )
    return items, failed


def cited_urls() -> set[str]:
    urls = set()
    for path in (KNOW / "docs").glob("*.md"):
        for m in re.finditer(r"^source:.*?\|\s*(https://\S+)", path.read_text(encoding="utf-8"), re.M):
            urls.add(m.group(1).rstrip("/"))
    return urls


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"last_checked": "", "seen": {}}


def save_state(state: dict) -> None:
    state["last_checked"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for key in state["seen"]:
        state["seen"][key] = state["seen"][key][-KEEP_SEEN:]
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--mark-seen", action="store_true", help="record the items in knowledge/inbox.json as handled")
    group.add_argument("--baseline", action="store_true", help="record everything currently in the feeds as handled")
    args = parser.parse_args()

    sources = json.loads((KNOW / "sources.json").read_text(encoding="utf-8"))["sources"]
    state = load_state()

    if args.mark_seen:
        try:
            inbox = json.loads(INBOX.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            inbox = {"items": []}
        for item in inbox.get("items", []):
            if "hash" in item:
                state.setdefault("pages", {})[item["url"]] = {"hash": item["hash"], "chars": item["chars"], "date": item["date"]}
                continue
            seen = state["seen"].setdefault(item["source"], [])
            if item["id"] not in seen:
                seen.append(item["id"])
        save_state(state)
        INBOX.write_text(json.dumps({"checked": state["last_checked"], "items": []}, indent=1) + "\n", encoding="utf-8")
        print(f"marked {len(inbox.get('items', []))} items as handled; last_checked = {state['last_checked']}")
        return 0

    cited = cited_urls()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    new, failed, first = [], [], []
    for src in sources:
        if src["type"] == "pages":
            had = len(state.get("pages", {}))
            items, errs = changed_pages(src, state, args.baseline, today)
            failed += errs
            new += [{"source": src["id"], "source_name": src["name"], **i} for i in items]
            if len(state["pages"]) > had and not args.baseline:
                first.append(f"{src['id']}: recorded {len(state['pages']) - had} page fingerprint(s) for the first time")
            continue
        reader = READERS.get(src["type"])
        if not reader:
            continue
        try:
            items = reader(src)
        except (urllib.error.URLError, ET.ParseError, ValueError, KeyError, TimeoutError) as exc:
            failed.append(f"{src['id']}: {exc}")
            continue
        is_new_source = src["id"] not in state["seen"]
        seen = state["seen"].setdefault(src["id"], [])
        for item in items:
            if args.baseline or (is_new_source and item["date"] and item["date"] <= (state.get("last_checked") or "")):
                # a source watched for the first time: what predates the last update counts as handled
                if item["id"] not in seen:
                    seen.append(item["id"])
            elif item["id"] not in seen and item["url"].rstrip("/") not in cited:
                new.append({"source": src["id"], "source_name": src["name"], **item})
        if is_new_source and not args.baseline:
            first.append(f"{src['id']}: first check, {len(seen)} older item(s) recorded as handled")

    if args.baseline:
        save_state(state)
        print(f"baseline recorded; last_checked = {state['last_checked']}")
    else:
        new.sort(key=lambda i: i["date"], reverse=True)
        if first:
            # keep what was recorded for new sources without moving last_checked
            last = state.get("last_checked", "")
            save_state(state)
            state["last_checked"] = last
            STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            for f in first:
                print(f)
        INBOX.write_text(
            json.dumps({"checked": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "items": new}, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8",
        )
        print(f"{len(new)} new item(s) since the last update (written to knowledge/inbox.json):")
        for i in new:
            print(f"  {i['date']}  [{i['source']}]  {i['title']}  {i['url']}")
    web = [s for s in sources if s["type"] == "web"]
    if web:
        since = state.get("last_checked") or "the start"
        print(f"\nAlso check by hand (or with a web-fetch tool) for posts after {since}:")
        for s in web:
            print(f"  {s['name']}: {s['url']}")
    for f in failed:
        print("could not read", f, file=sys.stderr)
    return 1 if failed and not new else 0


if __name__ == "__main__":
    sys.exit(main())
