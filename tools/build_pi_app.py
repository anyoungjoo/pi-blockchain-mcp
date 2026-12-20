"""Build the Pi Browser app from the same page the node app serves.

The node app (server/app.py) fills server/ui.html with a "node" config, so the page asks
its own server. This script fills the same file with a "web" config, so the page reads
Pi's public blockchain API itself and can be hosted as plain static files.

    python tools/build_pi_app.py                 # mainnet, writes pi-app/index.html
    python tools/build_pi_app.py --network testnet --sandbox
"""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HORIZON = {
    "mainnet": "https://api.mainnet.minepi.com",
    "testnet": "https://api.testnet.minepi.com",
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--network", choices=sorted(HORIZON), default="mainnet")
    parser.add_argument("--sandbox", action="store_true", help="run the Pi SDK in sandbox mode (development)")
    parser.add_argument("--out", default=str(ROOT / "pi-app"), help="output folder")
    args = parser.parse_args()

    app_py = (ROOT / "server" / "app.py").read_text(encoding="utf-8")
    version = re.search(r'^VERSION = "([^"]+)"', app_py, re.M).group(1)
    knowledge_url = re.search(r'^DEFAULT_KNOWLEDGE_URL = "([^"]*)"', app_py, re.M).group(1)
    hosted_mcp = re.search(r'^DEFAULT_HOSTED_MCP_URL = "([^"]*)"', app_py, re.M).group(1)
    config = {
        "mode": "web",
        "network": args.network,
        "horizon": HORIZON[args.network],
        "publicPort": "31415",
        "version": version,
        "warning": None,
        "sandbox": args.sandbox,
        "knowledgeUrl": knowledge_url,
        "hosted": False,
        "hostedMcp": hosted_mcp,
    }
    safe = json.dumps(config).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    page = (ROOT / "server" / "ui.html").read_text(encoding="utf-8")
    if "__CONFIG_JSON__" not in page:
        raise SystemExit("server/ui.html has no __CONFIG_JSON__ placeholder")
    page = page.replace("__CONFIG_JSON__", safe).replace("__VERSION__", version)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    # Screen text in other languages: the page loads i18n/<code>.json when someone picks one.
    src = ROOT / "server" / "i18n"
    dst = out / "i18n"
    dst.mkdir(exist_ok=True)
    for old in dst.glob("*.json"):
        old.unlink()
    langs = sorted(f.stem for f in src.glob("*.json")) if src.is_dir() else []
    for code in langs:
        (dst / f"{code}.json").write_bytes((src / f"{code}.json").read_bytes())
    # Privacy policy and terms, linked from the side menu.
    for page_file in sorted((ROOT / "legal").glob("*.html")):
        (out / page_file.name).write_bytes(page_file.read_bytes())
    print(f"wrote {out / 'index.html'} (v{version}, {args.network}{', sandbox' if args.sandbox else ''}) "
          f"and {len(langs)} language files")


if __name__ == "__main__":
    main()
