---
id: about-this-app
category: technology
title_ko: Wallet AI Mate(지갑 AI 메이트) 앱 사용법
title_en: How to use the Wallet AI Mate app
tags: wallet mate, wallet ai mate, claude.ai, 커넥터, connector, 지갑 메이트, 지갑 AI 메이트, 월렛 메이트, pi blockchain mcp, 이 앱, 사용법, how to use, mcp, ai 연결, claude, cursor, 조회, lookup, 백과, knowledge, 파이 블록체인
official: no
as_of: 2026-12-20
summary_ko: Pi 블록체인을 읽기 전용으로 조회하고, Claude·Cursor 같은 AI가 같은 조회와 이 Pi 백과를 쓰게 해 주는 커뮤니티 앱입니다. 복구 문구나 비밀키는 절대 묻지 않습니다.
summary_en: A community app that looks up the Pi blockchain read-only and lets AI assistants such as Claude and Cursor use the same lookups and this Pi knowledge base. It never asks for a passphrase or secret key.
source: SoloHost (Pi node app store) | https://github.com/pi-node/solohost | 2026-12-19
source: Pi public Horizon API (mainnet) | https://api.mainnet.minepi.com | 2026-12-19
source: Wallet AI Mate project page | https://github.com/anyoungjoo/pi-blockchain-mcp | 2026-12-20
---

## 한국어
Wallet AI Mate(지갑 AI 메이트)는 Pi 블록체인에 공개된 정보를 쉽게 찾아보게 해 주는 커뮤니티 앱입니다. Pi Core Team이 만든 공식 앱이 아닙니다. 2026년 12월 20일에 이름을 Wallet Mate에서 Wallet AI Mate로 바꿨습니다(주소와 기능은 그대로입니다).

세 가지 방법으로 쓸 수 있습니다.
- AI 연결(누구나): claude.ai 웹이나 Claude 데스크톱 앱에서 설정 → 플러그인 → 커넥터 → 추가 → 커스텀 커넥터를 누르고 URL에 https://wallet-mate-543512675558.us-central1.run.app/mcp 를 넣으면, 같은 계정의 Claude 폰 앱에서도 말로 물어볼 수 있습니다. Claude Code와 Cursor도 같은 주소로 연결됩니다. 설치할 것은 없습니다.
- 노드 앱: Pi Desktop의 SoloHost에서 설치하면 노드 컴퓨터에서 돌아갑니다. 화면에서 바로 조회할 수 있고, 같은 컴퓨터의 Claude나 Cursor를 연결하면 말로 물어볼 수 있습니다.
- Pi 앱: 폰의 Pi Browser에서 열어 Pi의 공개 블록체인 API를 직접 조회합니다. Pi로 로그인하면 내 지갑 주소를 자동으로 불러옵니다.

조회할 수 있는 것은 다음과 같습니다.
- 지갑: 잔액과 지금 쓸 수 있는 금액, 락업 해제 일정, 입출금 내역, 거래 기록, 전체 활동 기록, 잔액 변동 기록, 내가 만든 락업
- 블록체인: 네트워크 상태, 실시간 결제 피드, 최근 블록, 블록 조회, 블록 안의 거래, 거래 상세, ID로 찾기, 토큰 찾기
- Pi 백과: Pi 채굴, KYC, 메인넷, 락업, 노드 같은 주제를 쉬운 말로 정리한 요약과 출처

안전하게 만들었습니다.
- 조회만 할 수 있고 Pi를 보내거나 서명할 수 없습니다.
- 지갑 공개 주소(G로 시작하는 56자리)만 있으면 됩니다.
- 24단어 복구 문구나 S로 시작하는 비밀키를 넣으면 바로 지우고 경고합니다. 누가 이런 정보를 달라고 하면 사기입니다.

Pi 백과 내용은 공식 발표를 바탕으로 한 비공식 요약입니다. 날짜와 출처를 함께 확인하고, 최신 공식 발표가 다르면 공식 발표를 따르세요.

## English
Wallet AI Mate is a community app that makes public Pi blockchain data easy to look up. It is not made by the Pi Core Team. On 20 December 2026 it was renamed from Wallet Mate to Wallet AI Mate (its addresses and features stay the same).

You can use it in three ways.
- AI connection (anyone): on claude.ai or in the Claude desktop app, open Settings → Plugins → Connectors → Add → Custom connector and use https://wallet-mate-543512675558.us-central1.run.app/mcp as the URL. It then also works in the Claude phone app on the same account. Claude Code and Cursor connect to the same address. Nothing to install.
- Node app: install it from SoloHost in Pi Desktop and it runs on your node computer. You can look things up on its screen, and connect Claude or Cursor on the same computer to ask in plain words.
- Pi app: open it in the Pi Browser on your phone. It reads Pi's public blockchain API directly, and signing in with Pi fills in your own wallet address.

What it can look up:
- Wallet: balance and what you can spend, lockup schedule, payments, transactions, all activity, balance changes, and lockups the wallet created
- Blockchain: network status, live payments feed, recent blocks, block lookup, transactions in a block, transaction details, look up by ID, and token search
- Pi knowledge base: plain-language summaries with sources on topics such as mining, KYC, Mainnet, lockups and nodes

It is built to be safe.
- It can only read; it cannot send Pi or sign anything.
- All it needs is a public wallet address (56 characters starting with G).
- If you paste a 24-word passphrase or a secret key starting with S, it clears it right away and warns you. Anyone asking for these is a scammer.

The knowledge entries are unofficial summaries based on official announcements. Check their dates and sources, and follow the latest official announcement when they differ.
