---
id: howto-wallet-mate
category: technology
title_ko: 사용법: Wallet AI Mate로 내 지갑 조회하고 Claude에 연결하기
title_en: How to: Look up your wallet with Wallet AI Mate and connect it to Claude
tags: 사용법, 방법, how to, wallet mate, wallet ai mate, 지갑 메이트, 지갑 AI 메이트, 월렛 메이트, 이 앱 쓰는 법, 지갑 조회, wallet lookup, 락업 해제일, unlock date, 결과 읽기, 필수 보유, reserve, 지금 받을 수 있음, claimable, 사용 가능, available, claude 연결, connect claude, 커스텀 커넥터, custom connector, 플러그인, 커넥터, claude code, cursor, 언어 바꾸기, language, soloHost 설치, 원격 접속
official: no
as_of: 2026-12
summary_ko: Wallet AI Mate에서 지갑 주소로 잔액과 락업 해제일을 조회하고, 결과 화면의 용어(사용 가능, 필수 보유, 지금 받을 수 있음)를 읽고, claude.ai·Claude 앱·Claude Code에 연결해 말로 물어보는 순서를 정리했습니다(2026-12, 0.2.0 기준).
summary_en: How to look up a balance and lockup dates by wallet address in Wallet AI Mate, read the result terms (available, reserve, claimable now), and connect it to claude.ai, the Claude apps or Claude Code to ask in plain words (as of 2026-12, version 0.2.0).
source: Wallet AI Mate project page | https://github.com/anyoungjoo/pi-blockchain-mcp | 2026-12-20
source: Pi public Horizon API (mainnet) | https://api.mainnet.minepi.com | 2026-12-20
source: Pi Wallet Safety | https://minepi.com/blog/pi-wallet-safety/ | 2025-06-05
source: SoloHost (Pi node app store) | https://github.com/pi-node/solohost | 2026-12-19
---

## 한국어
Wallet AI Mate는 Pi 블록체인에 공개된 정보를 쉽게 찾아보는 비공식 커뮤니티 앱입니다. 조회만 할 수 있고 Pi를 보내거나 바꿀 수는 없습니다. 앱 소개는 `about-this-app` 항목을 보세요.

### 어디서 여나
- 폰: Pi Browser에서 walletaimate4099.pinet.com 을 엽니다. 다른 브라우저에서는 walletaimate.github.io 로 열 수 있습니다.
- Pi 노드 컴퓨터: Pi Desktop → Discover SoloHost Apps → Wallet AI Mate → Install. 설치 뒤 Running apps에서 엽니다 → howto-solohost-apps
- AI: claude.ai, Claude 데스크톱·폰 앱, Claude Code, Cursor에 연결해서 말로 물어봅니다(아래 "Claude에 연결하기").

### 따라 하기
내 지갑 보기
1. 첫 화면에서 "내 지갑 보기"를 누르거나, 아래 입력창 왼쪽 + 버튼 → 지갑 잔액을 고릅니다.
2. 지갑 공개 주소(G로 시작하는 56자)를 붙여 넣습니다. Pi 지갑 홈 화면의 주소 복사 버튼으로 복사할 수 있습니다. Pi Browser에서는 Pi로 로그인해 주소를 자동으로 불러올 수도 있습니다.
3. 결과 아래의 다음 조회 버튼으로 락업 해제 일정, 입출금 내역, 잔액 변동을 이어서 봅니다.
4. 왼쪽 메뉴 아래쪽 🌐 버튼으로 21개 언어 중 하나를 고릅니다. 처음에는 폰의 언어로 시작합니다.
Pi 백과와 사용법
1. 메뉴의 "Pi 백과"에서 주제별 글을, "사용법"에서 Pi 앱 메뉴 지도와 단계별 안내를 봅니다.
2. 입력창에 "KYC 어떻게 해?"처럼 질문을 써도 맞는 글을 찾아 줍니다.
Claude에 연결하기
1. claude.ai 웹이나 Claude 데스크톱 앱에서 설정 → 플러그인 → 커넥터 → 추가 → 커스텀 커넥터를 누릅니다.
2. 이름은 Wallet AI Mate, URL에는 앱의 "AI 연결" 화면에 나오는 주소를 붙여 넣습니다.
3. 한 번 추가하면 같은 계정의 Claude 폰 앱에서도 씁니다. "G… 지갑 락업 언제 풀려?"처럼 물어보면 됩니다.
4. Claude Code는 "AI 연결" 화면의 명령 한 줄을 터미널에 붙여 넣어 연결합니다.

### 화면 용어
- 잔액: 지갑에 있는 Pi 전체. 락업으로 잠긴 Pi는 여기에 들어 있지 않고 따로 표시됩니다.
- 사용 가능: 지금 보낼 수 있는 몫. 잔액에서 필수 보유(그리고 토큰 교환 주문에 걸어 둔 몫)를 뺀 값입니다.
- 필수 보유: 지갑을 유지하려고 블록체인이 묶어 두는 최소 금액입니다. 락업 같은 항목이 늘면 같이 늘어납니다 → `fees-and-reserve`
- 락업 · 다음 해제: 아직 풀리지 않은 락업의 합계와, 그중 가장 먼저 풀리는 날짜
- 지금 받을 수 있음: 해제일이 지나 지갑으로 받아 올 수 있는 락업입니다. Wallet AI Mate는 받기만 안내하고, 실제로 받는 일은 공식 Pi 지갑에서 합니다.
- 락업 번호: 블록체인이 락업마다 붙인 번호로, "ID로 찾기"에 넣으면 그 락업을 다시 볼 수 있습니다.

### 주의할 점
- 지갑 주소만 쓰세요. 24단어 복구 문구나 S로 시작하는 비밀키를 입력창에 넣으면 앱이 바로 지우고 경고합니다. 이런 정보를 달라는 사람은 사기입니다.
- 지갑 주소는 공개 정보라서, 남의 주소를 넣으면 그 지갑의 공개 기록도 보입니다.
- 이전 전 채굴 앱의 잔액(미검증·전송 가능)은 블록체인에 없어서 조회되지 않습니다 → howto-balance-dashboard
- 기본은 메인넷 조회입니다. 테스트넷 Pi와 토큰은 나오지 않을 수 있습니다.
- Pi 백과는 비공식 요약입니다. 날짜와 출처를 보고, 공식 발표가 다르면 공식 발표를 따르세요.

### Wallet AI Mate로 확인하기
- 락업이 언제 풀리는지: 락업 해제 일정
- 보낸 Pi가 도착했는지: 입출금 내역 또는 거래 상세(거래 번호)
- 낯선 거래가 있는지: 전체 활동

## English
Wallet AI Mate is an unofficial community app for reading public data on the Pi blockchain. It only looks things up; it cannot send or change Pi. For an overview see `about-this-app`.

### Where to open it
- Phone: open walletaimate4099.pinet.com in Pi Browser, or walletaimate.github.io in any other browser.
- Your Pi node computer: Pi Desktop → Discover SoloHost Apps → Wallet AI Mate → Install, then open it from Running apps → howto-solohost-apps
- AI: connect it to claude.ai, the Claude desktop and phone apps, Claude Code or Cursor and ask in plain words (see "Connect it to Claude" below).

### Step by step
See your wallet
1. Tap "See my wallet" on the start screen, or the + button left of the input box → Wallet balance.
2. Paste your public wallet address (56 characters starting with G). The copy button on the Pi Wallet home screen copies it. In Pi Browser you can also sign in with Pi to fill in your address.
3. Use the follow-up buttons under the result to open the lockup schedule, payments and balance changes.
4. Pick one of 21 languages with the 🌐 button at the bottom of the side menu. The app starts in your phone's language.
Pi Guide and how-tos
1. "Pi Guide" in the menu has articles by topic; "How-to" has a map of the Pi app menus and step-by-step guides.
2. You can also type a question such as "How does KYC work?" and it finds the matching article.
Connect it to Claude
1. On claude.ai or in the Claude desktop app, open Settings → Plugins → Connectors → Add → Custom connector.
2. Name it Wallet AI Mate and paste the address shown on the app's "Connect AI" screen as the URL.
3. Once added, it also works in the Claude phone app on the same account. Ask things like "When do the lockups in wallet G… unlock?"
4. For Claude Code, paste the one-line command from the "Connect AI" screen into a terminal.

### Terms on the screen
- Balance: all the Pi in the wallet. Locked Pi from lockups is not part of it; it is shown separately.
- Available: what you can send now, the balance minus the reserve (and anything placed in token swap orders)
- Reserve: the minimum the blockchain keeps in every wallet; it grows when you add entries such as lockups → `fees-and-reserve`
- Lockups · Next unlock: the total still locked, and the earliest date one of them unlocks
- Claimable now: lockups past their unlock date that can be claimed into the wallet. Wallet AI Mate only shows them; you claim them in the official Pi Wallet.
- Lockup ID: the number the blockchain gives each lockup; put it in "Find by ID" to see that lockup again.

### Watch out
- Use only your wallet address. If you paste 24 words or a secret key starting with S, the app clears it at once and warns you. Anyone asking for these is a scammer.
- Wallet addresses are public, so entering someone else's address shows that wallet's public records too.
- Balances in the mining app before migration (unverified or transferable) are not on the blockchain and will not show → howto-balance-dashboard
- Lookups use Mainnet by default. Testnet Pi and tokens may not appear.
- The Pi Guide is an unofficial summary. Check the date and sources, and follow official announcements where they differ.

### Check it with Wallet AI Mate
- When lockups unlock: Lockup schedule
- Whether Pi you sent arrived: Payments, or Transaction details with the transaction hash
- Whether there is activity you don't recognise: All activity
