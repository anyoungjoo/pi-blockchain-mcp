"""Collect the Pi knowledge entries into one searchable file.

Every entry is a Markdown file in knowledge/docs/ (format: knowledge/README.md). This
script checks each one and writes the combined list to:

    knowledge/index.json   the copy on GitHub that running servers pull updates from
    server/knowledge.json  the copy built into the Docker image
    pi-app/knowledge.json  the copy the Pi Browser app reads

    python tools/build_knowledge.py            # build, skipping broken entries
    python tools/build_knowledge.py --strict   # stop on the first broken entry
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "knowledge" / "docs"
CATEGORIES = ["basics", "mining", "kyc-mainnet", "wallet", "node", "developers", "ecosystem", "partners", "roadmap", "safety", "technology", "history", "news"]
REQUIRED = ["id", "category", "title_ko", "title_en", "summary_ko", "summary_en", "as_of"]
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,59}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


class EntryError(Exception):
    pass


def parse_entry(path: Path) -> dict:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n").lstrip("﻿")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise EntryError("missing the --- front matter block")
    meta: dict = {"sources": []}
    for line in m.group(1).split("\n"):
        if not line.strip():
            continue
        if ":" not in line:
            raise EntryError(f"front matter line without 'key:': {line[:60]}")
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key == "source":
            parts = [p.strip() for p in value.split("|")]
            if len(parts) < 2 or not parts[1].startswith("https://"):
                raise EntryError(f"source must be 'title | https://url | YYYY-MM-DD': {value[:80]}")
            meta["sources"].append({"title": parts[0], "url": parts[1], "date": parts[2] if len(parts) > 2 else ""})
        elif key == "tags":
            meta["tags"] = [t.strip() for t in value.split(",") if t.strip()]
        elif key == "official":
            meta["official"] = value.lower() in ("yes", "true", "1")
        else:
            meta[key] = value

    body = m.group(2)
    ko = re.search(r"^## 한국어\s*\n(.*?)(?=^## English\s*$|\Z)", body, re.S | re.M)
    en = re.search(r"^## English\s*\n(.*)$", body, re.S | re.M)
    meta["body_ko"] = ko.group(1).strip() if ko else ""
    meta["body_en"] = en.group(1).strip() if en else ""

    for key in REQUIRED:
        if not meta.get(key):
            raise EntryError(f"missing '{key}'")
    if meta["id"] != path.stem:
        raise EntryError(f"id '{meta['id']}' does not match the file name '{path.stem}'")
    if not ID_RE.match(meta["id"]):
        raise EntryError("id must be lowercase letters, digits and dashes")
    if meta["category"] not in CATEGORIES:
        raise EntryError(f"category '{meta['category']}' is not one of {', '.join(CATEGORIES)}")
    if not DATE_RE.match(meta["as_of"]):
        raise EntryError("as_of must look like 2026-12 or 2026-12-19")
    if not meta["sources"]:
        raise EntryError("needs at least one source line")
    if not meta["body_ko"] or not meta["body_en"]:
        raise EntryError("needs both a '## 한국어' and a '## English' section")
    meta.setdefault("tags", [])
    meta.setdefault("official", False)
    return {k: meta[k] for k in ["id", "category", "title_ko", "title_en", "tags", "official", "as_of",
                                 "summary_ko", "summary_en", "sources", "body_ko", "body_en"]}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--strict", action="store_true", help="fail on any broken entry")
    args = parser.parse_args()

    docs, problems = [], []
    for path in sorted(DOCS.glob("*.md")):
        try:
            docs.append(parse_entry(path))
        except EntryError as exc:
            problems.append(f"{path.name}: {exc}")
    for p in problems:
        print("skipped", p, file=sys.stderr)
    if problems and args.strict:
        return 1

    docs.sort(key=lambda d: d["id"])
    docs.sort(key=lambda d: d["as_of"] if d["category"] == "news" else "", reverse=True)  # news: newest first
    docs.sort(key=lambda d: CATEGORIES.index(d["category"]))
    index = {
        "name": "Pi knowledge base (unofficial community summaries)",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(docs),
        "docs": docs,
    }
    target = ROOT / "knowledge" / "index.json"
    target.write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for copy in (ROOT / "server" / "knowledge.json", ROOT / "pi-app" / "knowledge.json"):
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(target, copy)
    print(f"wrote {len(docs)} entries to knowledge/index.json, server/knowledge.json and pi-app/knowledge.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
