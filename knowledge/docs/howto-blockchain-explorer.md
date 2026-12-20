---
id: howto-blockchain-explorer
category: technology
title_ko: 사용법: 블록 익스플로러로 거래·지갑 확인하기
title_en: How to: Check a transaction or wallet on the Pi Block Explorer
tags: 사용법, 방법, how to, 블록 익스플로러, 블록탐색기, block explorer, blockexplorer, blockchain.pi, 블록체인, blockchain, 거래 확인, 트랜잭션 조회, check transaction, 거래 해시, transaction hash, txid, 지갑 주소 조회, wallet address, 블록 번호, block number, 수수료, fee, 입금 확인, 송금 확인, wallet mate, wallet ai mate, get_account, get_payments, get_transaction, get_ledger
official: no
as_of: 2026-12
summary_ko: Pi 블록 익스플로러(파이 유틸리티 → Blockchain 또는 웹)에서 지갑 주소, 거래 해시, 블록 번호로 기록을 찾고 화면 항목의 뜻을 읽는 방법, 그리고 Wallet AI Mate로 같은 내용을 확인하는 방법을 정리했습니다(2026-12 기준).
summary_en: How to look up a wallet address, transaction hash or block number on the Pi Block Explorer (Pi Utilities → Blockchain, or the web), what the fields mean, and how to do the same checks with Wallet AI Mate (as of 2026-12).
source: Pi Block Explorer (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/933822465 | 2021-10-13
source: Tech & Product Update - Oct 2021 | https://minepi.com/blog/tech-product-update-oct-2021/ | 2021-11-10
source: Pi Developer Tools and Product Updates | https://minepi.com/blog/developer-platform-updates/ | 2026-10-29
source: Pi Wallet – Create your Wallet today! (official YouTube) | https://www.youtube.com/watch?v=q8R_-R8Wkls | 2022-08-05
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
블록 익스플로러는 Pi 블록체인에 공개된 기록을 찾아보는 검색 도구입니다. 보낸 Pi가 상대 주소에 들어갔는지, 금액과 수수료가 맞는지 확인할 때 씁니다.

### 어디서 여나
- Pi 앱 메뉴(≡) → 파이 유틸리티 → Blockchain. Pi Desktop에서는 별도 창으로 열립니다.
- Pi 브라우저 홈의 blockchain.pi 타일(2021년 공식 글 안내, 지금 위치는 다를 수 있음)
- 웹 주소는 blockexplorer 항목에 정리된 blockexplorer.minepi.com입니다.
- 메인넷과 테스트넷 기록은 따로 있으니 맞는 네트워크를 고르세요.

### 따라 하기
1. 익스플로러를 열고 메인넷인지 테스트넷인지 먼저 확인합니다.
2. 내 지갑 주소가 필요하면 Pi 지갑 홈의 줄인 주소 옆 복사 버튼으로 복사합니다.
3. 검색창에 지갑 주소, 거래 해시, 블록 번호 중 하나를 붙여 넣습니다.
4. 결과에서 보낸 주소, 받는 주소, 금액, 시간이 맞는지 봅니다.
5. 목록의 링크를 누르면 계정, 거래, 블록 상세로 넘어갑니다.

### 무엇으로 찾나
- 지갑 주소: G로 시작하는 56자. 그 지갑의 결제와 거래 목록이 나옵니다.
- 거래 해시(트랜잭션 ID): 영문·숫자 64자. 거래 한 건의 상세가 나옵니다.
- 블록 번호: 그 블록에 담긴 거래 수와 시간 등이 나옵니다.

### 화면 용어
커뮤니티 위키(모더레이터 작성, 공식 입장 아님)의 2021년 설명이라 지금 화면과 다를 수 있습니다.
- 결제(Payments): 보낸 계정, 받는 계정과 금액, 거래 ID, 종류, 경과 시간
- 거래(Transactions): 거래 ID, 시작한 계정(source), 들어간 블록, 작업 수, 시간
- 작업(Operation): 거래 안에서 일어난 일. 예: 계정 생성, 결제
- 수수료(Fee): 거래를 처리하려고 낸 Pi. 2026-12 지갑 전송 화면에는 0.01 Pi로 표시됩니다.
- 블록(Blocks): 번호, 안에 든 거래 수, 만들어진 시간
- 해시 / 이전 해시: 블록의 고유값과 바로 앞 블록의 값. 이 연결로 블록이 사슬처럼 이어집니다.
- 기본 수수료(Base Fee): 거래 한 건에 드는 최소 수수료
- 주소는 앞 몇 글자로 줄여 보일 수 있고, 사용자명은 나오지 않습니다.

### 주의할 점
- 익스플로러는 보기 전용입니다. 패스프레이즈나 비밀키를 넣으라는 사이트는 가짜입니다. 코어 팀도 절대 묻지 않습니다.
- 지갑 주소는 공개 정보라 주소만 알면 누구나 기록을 볼 수 있습니다. 주소를 실명과 함께 퍼뜨리지 마세요.
- 주소를 잘못 넣고 보내면 다른 사람에게 갑니다. 보내기 전에 꼭 다시 확인하세요.
- 2026-10부터 테스트넷 런치패드 토큰의 Test-Pi 기준 과거 가격 기록도 보여 줍니다(테스트넷 전용).
- 메뉴는 2026-12 Pi Desktop 0.6.3 기준이며 폰 앱은 다를 수 있습니다.

### Wallet AI Mate로 확인하기
Wallet AI Mate도 같은 공개 데이터를 읽습니다. 주소나 해시만 있으면 되고, 패스프레이즈는 필요 없습니다.
- 지갑 조회(get_account): 주소를 넣으면 총잔액, 사용 가능 금액, 리저브, 락업과 다음 해제일을 봅니다.
- 입출금 기록(get_payments): 최근 결제를 보낸·받은 방향, 금액, 상대 주소, 메모, 거래 해시와 함께 보여 줍니다.
- 거래 상세(get_transaction): 64자 해시로 보낸 사람, 시간, 수수료, 메모, 안의 작업을 봅니다.
- 블록 조회(get_ledger): 블록 번호로 닫힌 시간, 거래·작업 수, 기본 수수료를 봅니다.
- 무엇인지 모르는 값은 'ID로 찾기'에 넣으면 주소인지 해시인지 구분해 줍니다.

## English
The block explorer is a search tool for the public records on the Pi blockchain. Use it to check that Pi you sent reached the other address, and that the amount and fee are right.

### Where to open it
- Pi app menu (≡) → Pi Utilities → Blockchain. On Pi Desktop it opens in a separate window.
- A blockchain.pi shortcut on the Pi Browser home screen (described in a 2021 official post; it may have moved)
- On the web, blockexplorer.minepi.com, as listed in the blockexplorer entry.
- Mainnet and Testnet records are separate, so pick the right network.

### Step by step
1. Open the explorer and check first whether you are on Mainnet or Testnet.
2. To get your own address, use the copy button next to the shortened address on the Pi Wallet home.
3. Paste a wallet address, a transaction hash or a block number into the search box.
4. Check that the sender, receiver, amount and time are what you expect.
5. Tap the links in a list to open account, transaction or block details.

### What you can search for
- Wallet address: 56 characters starting with G. Shows that wallet's payments and transactions.
- Transaction hash (transaction ID): 64 letters and digits. Shows the details of one transaction.
- Block number: shows how many transactions the block holds, when it was made, and more.

### Terms on the screen
These come from the Community Wiki (written by moderators, not an official statement) in 2021, so today's screens may differ.
- Payments: sending account, receiving account and amount, transaction ID, type, time since
- Transactions: transaction ID, the account that started it (source), its block, number of operations, time
- Operation: what happened inside a transaction, such as creating an account or a payment
- Fee: the Pi paid to process a transaction. The wallet's send screen showed 0.01 Pi in 2026-12.
- Blocks: number, how many transactions it holds, when it was made
- Hash / Prev Hash: the block's unique value and the one of the block before it. This link is what chains blocks together.
- Base Fee: the minimum fee per transaction
- Addresses may be shortened to a few characters, and usernames are never shown.

### Watch out
- The explorer is view-only. Any site asking for your passphrase or secret key is fake, and the Core Team never asks for them either.
- A wallet address is public, so anyone who has it can see its history. Avoid spreading it together with your real name.
- If you send to a mistyped address, the Pi goes to someone else. Double-check before sending.
- Since 2026-10 it also shows past prices of Testnet Launchpad tokens against Test-Pi (Testnet only).
- Menus are as of Pi Desktop 0.6.3 in 2026-12; the phone app may differ.

### Check it with Wallet AI Mate
Wallet AI Mate reads the same public data. All it needs is an address or a hash, never a passphrase.
- Account lookup (get_account): enter an address to see total balance, spendable amount, reserve, lockups and the next unlock.
- Payments (get_payments): recent payments with direction, amount, other address, memo and transaction hash.
- Transaction details (get_transaction): use the 64-character hash to see the sender, time, fee, memo and the operations inside.
- Block lookup (get_ledger): use a block number to see close time, transaction and operation counts and the base fee.
- If you are not sure what a value is, paste it into "look up by ID" and it will tell you whether it is an address or a hash.
