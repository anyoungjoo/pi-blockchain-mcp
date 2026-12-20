# Wallet AI Mate

**A Pi wallet helper for everyone, with an MCP server for AI assistants.**
Check balances and unlock dates, read your history, and get plain answers about Pi.

Wallet AI Mate is a read-only [MCP](https://modelcontextprotocol.io) server that lets AI clients
(claude.ai, the Claude apps, Claude Code, Cursor and others) read the **Pi Network
blockchain** and search a **Pi Guide** of plain-language articles about Pi itself. It
comes three ways: a **shared server** anyone can add to Claude on any phone or
computer, a **SoloHost app** for Pi Desktop, and a **Pi Browser app** for phones.

- **Shared MCP server (for claude.ai and any AI client):** `https://wallet-mate-543512675558.us-central1.run.app/mcp`
- **SoloHost app:** `anyoungjoo/pi-blockchain-mcp` in Pi Desktop → Discover SoloHost Apps
- **Pi Browser app:** https://anyoungjoo.github.io/pi-blockchain-mcp/
- **Docker image:** `docker.io/yj73/pi-blockchain-mcp` (linux/amd64 and linux/arm64)

Ask your AI things like:

- "How much Pi is in wallet G…, and how much of it can I spend?"
- "When does my locked Pi unlock?"
- "Show the last 5 payments this wallet received, with memos."
- "Explain transaction 3f2a… in plain words."
- "How is the Pi mainnet doing right now?"
- "How much Pi did this wallet receive from unlocked lockups last month?"
- "How does Pi KYC work?" / "Which companies has Pi Ventures invested in?"

Data comes from Pi's public Horizon API (`api.mainnet.minepi.com` or
`api.testnet.minepi.com`). No API key is needed. The Pi Guide is described below.

## Tools

| Tool | What it returns |
| --- | --- |
| `network_status` | Latest ledger, close time, transactions, base fee, reserve, fee levels, versions |
| `get_account` | Balance, spendable balance after the reserve, locked Pi and next unlock, tokens, signers |
| `get_claimable_balances` | Lockups and other claimable balances, with unlock dates and whether they can be claimed now |
| `get_payments` | Recent payments in and out, with direction, counterparty, memo and hash (paged) |
| `get_transactions` | Recent transactions with fee, operation count and memo (paged) |
| `get_transaction` | One transaction and every operation inside it |
| `get_ledger` | One ledger (block) by sequence number |
| `search_assets` | Tokens issued on Pi by code, with issuer and holder counts |
| `get_account_activity` | Every operation a wallet made: payments, lockups created and claimed, tokens added, settings (paged) |
| `get_balance_changes` | Each change to a wallet's balance, in or out, including lockup claims (paged) |
| `get_created_lockups` | Lockups a wallet set up, for itself or for others, with totals and unlock dates |
| `get_recent_ledgers` | The newest blocks (paged) |
| `get_ledger_transactions` | Transactions inside one block, failed ones included (paged) |
| `get_network_feed` | Payments or transactions happening across Pi right now (paged) |
| `lookup_by_id` | Works out what an ID is (wallet, transaction, block, operation or lockup) and returns it |
| `search_pi_knowledge` | Searches the Pi Guide in Korean or English; an empty query lists entries newest first |
| `get_pi_knowledge` | One Pi Guide article in full, with its sources and date |

Every tool (17) is marked read-only (`readOnlyHint`). Amounts are returned in Pi.

## Pi Guide (knowledge base)

People ask an AI everything from "what is Pi?" to whitepaper details, so the server
carries a guide of 110+ short articles: basics, mining, KYC and mainnet migration,
wallets, nodes and SoloHost, developers, ecosystem apps, partners and Pi Ventures
investments, roadmap and whitepapers, safety, technology, history, and official
announcements by year.

About 30 of them are **step-by-step how-to guides** for the Pi app and its official apps
(mining, Security Circle, KYC, the Mainnet Checklist, creating a wallet, sending,
lockups, stakes, Pi Browser, paying in apps, spotting a fake wallet, nodes, SoloHost and
Wallet AI Mate itself). The screen gathers them on a **How-to** page with a map of where
each feature sits in the Pi app, and seven of them come with a short self-drawn
animation (step captions in all 21 languages). Menu names were checked in Pi Desktop
0.6.3 (2026-12); no screenshots, copied app text or personal data are used.

- **Own words, with sources.** Each article is a summary written for this project in
  Korean and English, with links to the official pages, posts or videos it is based
  on and the date it describes. No original text is copied.
- **Public sources only.** Nothing from behind a login, no price talk, no rumours.
- **Keeps growing.** Articles live in `knowledge/docs/*.md` in this repository.
  `tools/check_sources.py` lists new posts from the official blog, YouTube channel,
  GitHub repos and Community Wiki since the last check, and notices when an official
  page (FAQ, KYC FAQ, Safety Center, whitepaper, roadmap and more) changes, and
  `tools/build_knowledge.py` rebuilds `knowledge/index.json`. A running server
  downloads that index from this repository when it starts and every 6 hours after,
  and the Pi Browser app reads it each time it opens, so a new article pushed here
  reaches every install without a new image. If GitHub cannot be reached, both use
  the copy they ship with. See `knowledge/UPDATING.md`.

## Safety

- **Read-only.** The server cannot send Pi, sign transactions or change anything.
- **No secrets.** It never asks for a passphrase or secret key. If someone pastes a
  24-word passphrase or a key starting with `S`, the tool refuses and warns them.
- **Node app stays local.** The SoloHost app publishes its endpoint on
  `127.0.0.1:31415`, so only the computer running the node can reach it.
- **Shared server is public but harmless.** It serves only public chain data and the Pi
  Guide, keeps no database, limits each address to 60 screen and 300 MCP requests a
  minute, caches identical Horizon reads for 10 seconds, and is fixed to Pi mainnet.

## Two ways to use it

| | Shared server (Cloud Run) | Node app (SoloHost) | Pi Browser app (phone) |
| --- | --- | --- | --- |
| Who | Anyone with Claude or another AI client | Pi node operators on Pi Desktop | Anyone with the Pi app |
| Lookups | All 15 over MCP, and on its own web page | All 15, answered by the node's own server | All 15, read straight from Pi's public API |
| Pi Guide | Yes | Yes | Yes |
| AI (MCP) | claude.ai (web), Claude desktop and phone apps, Claude Code, Cursor, on any device | Claude Code, Claude Desktop, Cursor on the node computer, plus the shared server | Shows how to add the shared server |
| Network | Pi mainnet | Mainnet, testnet or your own node | Mainnet |
| Pi sign-in | Not needed | Not needed | Optional: fills in your own wallet address |

Both are built from one page, `server/ui.html`. The node app fills it with a `node`
config so it asks its own server; `tools/build_pi_app.py` fills it with a `web` config
so it reads Pi's public Horizon API from the browser (Horizon allows cross-origin
reads). The browser code mirrors the server's rules, and the results match field for
field. The page works like an AI chat app: one input box that recognises wallet
addresses, transaction hashes, block numbers and IDs, and sends anything else to the
Pi Guide; answers stack up as cards with follow-up chips; a side menu lists every
lookup, the guide, the how-to page, AI setup and recent items. Wallet results have small
"?" buttons that explain terms such as reserve and claimable. It follows light and dark mode.

The screen comes in 21 languages, picked from the globe button in the side menu or
from the browser's language on first visit: Korean, English, Japanese, Simplified
Chinese, Vietnamese, Indonesian, Filipino, Thai, Malay, Khmer, Burmese, Mongolian, Hindi, Bengali, Urdu
and Arabic (both right-to-left), French, German, Italian, Spanish and Portuguese (Brazil). They
cover the countries with the most Pi users in Asia, English-speaking Africa, the Arab
world, Latin America and Brazil, plus the G7 languages. Korean and
English are built into the page; the others are files in `server/i18n/`, loaded only
when picked. Pi Guide articles are written in Korean and English; an AI connected over
MCP answers in whatever language you ask in.

## Use it from Claude on any phone or computer

Nothing to install. Add the shared server once:

- **claude.ai or the Claude desktop app:** Settings → Plugins → Connectors → Add → Custom connector.
  Name: `Wallet AI Mate`, URL: `https://wallet-mate-543512675558.us-central1.run.app/mcp`. Once added it also works in the Claude
  phone app on the same account. (Custom connectors may depend on your Claude plan.)
- **Claude Code:**

  ```bash
  claude mcp add --transport http wallet-mate https://wallet-mate-543512675558.us-central1.run.app/mcp
  ```

- **Cursor** (`~/.cursor/mcp.json`):

  ```json
  { "mcpServers": { "wallet-mate": { "url": "https://wallet-mate-543512675558.us-central1.run.app/mcp" } } }
  ```

## Install (Pi Desktop)

1. In Pi Desktop, open **Node Apps**, find **Wallet AI Mate** and install it.
2. Choose the network: Mainnet (default), Testnet, or a custom Horizon API.
3. Open the app tab and copy the connection settings for your AI client.

### Connect an AI client on the node computer

Endpoint: `http://127.0.0.1:31415/mcp` (streamable HTTP). The app's AI screen also
offers the shared server above for claude.ai and the Claude apps.

Claude Code:

```bash
claude mcp add --transport http wallet-mate http://127.0.0.1:31415/mcp
```

Claude Desktop (`claude_desktop_config.json`, needs Node.js for the bridge):

```json
{
  "mcpServers": {
    "wallet-mate": {
      "command": "npx",
      "args": ["-y", "mcp-remote@0.1.38", "http://127.0.0.1:31415/mcp", "--allow-http"]
    }
  }
}
```

Cursor (`~/.cursor/mcp.json`):

```json
{ "mcpServers": { "wallet-mate": { "url": "http://127.0.0.1:31415/mcp" } } }
```

## Configuration

| Variable | Values | Default |
| --- | --- | --- |
| `PI_NETWORK` | `mainnet`, `testnet`, `custom` | `mainnet` |
| `HORIZON_URL` | Horizon base URL, used only with `custom` (e.g. `http://host.docker.internal:31401` for the local Pi Node, which serves Pi Testnet data) | empty |
| `PORT` | Port inside the container | `8000` |
| `PUBLIC_PORT` | Host port shown in the UI's connection settings | `31415` |
| `KNOWLEDGE_URL` | Where to refresh the Pi Guide index from (an `https` address of a `knowledge/index.json`); `off` uses only the copy in the image | this repository's `knowledge/index.json` |
| `HOSTED` | `1` on the shared public server: mainnet or testnet only, per-visitor limits, the AI screen shows the server's own address | off |
| `PUBLIC_URL` | The shared server's `https` address (turns on `HOSTED` too) | empty |
| `RATE_LIMIT_PER_MINUTE` | Screen requests per visitor per minute (MCP gets five times as many); `0` turns limits off | `60` when hosted, else off |
| `HOSTED_MCP_URL` | On a node, the shared server's `/mcp` address to offer for claude.ai | the project's shared server |

## Project layout

```
server/      app.py (MCP server + web UI routes), ui.html, i18n/*.json (screen text in
             19 more languages), Dockerfile, requirements.txt
tools/       build_pi_app.py (Pi Browser app), build_knowledge.py (guide index),
             i18n.js (export the English screen text / check translations),
             check_sources.py (new official posts and videos since the last check)
knowledge/   docs/*.md (guide articles), index.json, sources.json, UPDATING.md
i18n/        en.json, the English screen text translations are made from
pi-app/      index.html + i18n/, the Pi Browser app (static files, host anywhere over HTTPS)
solohost/    docker-compose.yml + config_options.yml, the two files pasted into SoloHost
tests/       smoke_test.py, an end-to-end test against live chain data
```

## Develop

```bash
cd server
pip install -r requirements.txt
PORT=8765 PUBLIC_PORT=8765 python app.py      # UI at http://127.0.0.1:8765
python ../tests/smoke_test.py http://127.0.0.1:8765
```

## Build and publish the image

SoloHost pulls a public image, so publish one before submitting. Build for both
Intel/AMD and ARM machines:

```bash
docker buildx build --platform linux/amd64,linux/arm64 \
  -t docker.io/<your-dockerhub-name>/pi-blockchain-mcp:0.2.0 --push server/
```

Then put that image name in `solohost/docker-compose.yml` (replacing
`docker.io/yourname/...`), and paste both files from `solohost/` into SoloHost.

## Run the shared server on Google Cloud Run

The same image runs as the public server. Cloud Run can pull it straight from Docker Hub:

```bash
gcloud run deploy wallet-mate \
  --image docker.io/yj73/pi-blockchain-mcp:0.2.0 \
  --region asia-northeast3 --allow-unauthenticated \
  --set-env-vars HOSTED=1 \
  --cpu 1 --memory 512Mi --min-instances 0 --max-instances 3 --concurrency 80
```

Cloud Run gives the service an `https://…run.app` address; its MCP endpoint is that
address plus `/mcp`. Put it in `DEFAULT_HOSTED_MCP_URL` in `server/app.py` so node and
Pi Browser apps offer it.

## Build the Pi Browser app

```bash
python tools/build_pi_app.py                       # mainnet -> pi-app/index.html
python tools/build_pi_app.py --network testnet --sandbox   # for the Pi sandbox
```

Host the `pi-app/` folder on any HTTPS static host, register that URL in the Pi
Developer Portal, and add the portal's `validation-key.txt` to the same folder.
Pi sign-in asks only for the `username` and `wallet_address` scopes and is used only
to fill in the address on the page; nothing is sent to any server of ours.

---

Wallet AI Mate is an independent community project. It works on the Pi Network but is not
made by, endorsed by or affiliated with the Pi Core Team. Pi, Pi Network and the Pi logo
are trademarks of PI Community Company.

Privacy policy: https://anyoungjoo.github.io/pi-blockchain-mcp/privacy.html ·
Terms of use: https://anyoungjoo.github.io/pi-blockchain-mcp/terms.html

Licensed under the MIT License (see `LICENSE`).
