"""Find new material on the official Pi channels listed in knowledge/sources.json.

Lists videos and repository changes that are newer than what the knowledge base has
already handled, and writes them to knowledge/inbox.json for the updater
(knowledge/UPDATING.md). Uses only the Python standard library.

    python tools/check_sources.py              # list new items, write knowledge/inbox.json
    python tools/check_sources.py --mark-seen  # after updating: record the inbox items as handled
    python tools/check_sources.py --baseline   # first run: treat everything there now as handled
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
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


READERS = {"youtube": youtube_items, "github_commits": github_items}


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
            seen = state["seen"].setdefault(item["source"], [])
            if item["id"] not in seen:
                seen.append(item["id"])
        save_state(state)
        INBOX.write_text(json.dumps({"checked": state["last_checked"], "items": []}, indent=1) + "\n", encoding="utf-8")
        print(f"marked {len(inbox.get('items', []))} items as handled; last_checked = {state['last_checked']}")
        return 0

    cited = cited_urls()
    new, failed = [], []
    for src in sources:
        reader = READERS.get(src["type"])
        if not reader:
            continue
        try:
            items = reader(src)
        except (urllib.error.URLError, ET.ParseError, ValueError, KeyError, TimeoutError) as exc:
            failed.append(f"{src['id']}: {exc}")
            continue
        seen = state["seen"].setdefault(src["id"], [])
        for item in items:
            if args.baseline:
                if item["id"] not in seen:
                    seen.append(item["id"])
            elif item["id"] not in seen and item["url"].rstrip("/") not in cited:
                new.append({"source": src["id"], "source_name": src["name"], **item})

    if args.baseline:
        save_state(state)
        print(f"baseline recorded; last_checked = {state['last_checked']}")
    else:
        new.sort(key=lambda i: i["date"], reverse=True)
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
