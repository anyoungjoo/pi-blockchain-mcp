---
id: howto-wallet-lockup
category: wallet
title_ko: 사용법: 지갑에서 락업 확인하고 새로 만들기
title_en: How to: Check and create lockups in the Pi Wallet
tags: 사용법, 방법, how to, 락업, lockup, 락업 생성, create lockup, 새 락업, Active Lockups, Movable Lockups, 락업 해제, unlock date, 해제일, 사용 가능한 잔액으로 옮기기, 락업 기간, lockup duration, 2주, 6개월, 1년, 3년, 채굴률 부스트, mining boost, 허용되지 않는 금액, Configure Lockup Rate, 락업 비율 설정, 이전 후 락업, post-migration lockup
official: yes
as_of: 2026-12
summary_ko: 지갑의 락업 화면에서 진행 중인 락업과 기간이 끝난 락업을 확인하고, 끝난 락업을 사용 가능한 잔액으로 옮기고, 수량과 기간(2주·6개월·1년·3년)을 골라 새 락업을 만드는 방법입니다. 만든 락업은 되돌릴 수 없습니다.
summary_en: How to use the wallet's Lockup screen to see active and finished lockups, move finished ones to your available balance, and create a new lockup by choosing an amount and a duration (2 weeks, 6 months, 1 year or 3 years). A lockup cannot be undone once created.
source: On-Chain Lockup | https://minepi.com/blog/on-chain-lockup/ | 2024-07-05
source: Pi Lockup Reminder | https://minepi.com/blog/pi-lockup/ | 2025-08-01
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
지갑의 락업 화면에서 내 락업을 확인하고, 끝난 락업을 꺼내 쓰고, 새 락업을 만드는 방법입니다.

2026-12 기준, Pi Desktop 0.6.3 화면에서 확인한 이름입니다. 폰 앱은 모양이 다를 수 있습니다. 락업의 개념은 "락업" 항목을 함께 보세요.

### 어디서 여나
- 지갑 홈 → 락업(Lockup) 버튼
- 먼저 지갑 왼쪽 위가 "Pi 메인넷"인지 확인하세요. 공식 안내도 메인넷 지갑을 고른 뒤 락업 버튼을 누르라고 합니다.
- 새 락업: 락업 화면 오른쪽 위 "락업 생성"
- 이전 전 락업 설정은 다른 곳입니다. 2025-08 공지는 메뉴(≡) → 메인넷 → Configure Lockup Rate로 안내했고, Pi Desktop 0.6.3에서는 잔액 대시보드 아래쪽에 같은 이름의 항목이 보였습니다.

### 따라 하기
락업 목록 보기
1. 락업 버튼을 누르면 두 묶음이 나옵니다.
2. Active Lockups에는 아직 잠겨 있는 락업이 있습니다. 줄마다 "락업(Lockup) 생성됨", 보낸 쪽, 만든 날짜, 금액, 해제일 배지가 보입니다.
3. 해제일이 되면 그 락업은 Movable Lockups로 넘어갑니다.
4. Movable Lockups에 있는 락업은 사용 가능한 잔액으로 옮길 수 있습니다. 옮겨야 보내거나 쓸 수 있습니다.

새 락업 만들기
1. "락업 생성"을 누르면 짧은 안내와 함께 지금 사용 가능한 잔액이 나옵니다.
2. "1. 락업 수량"에서 슬라이더로 양을 고릅니다. 눈금은 사용 가능한 잔액을 기준으로 나뉘고, 옆에 부스트 비율이 표시됩니다.
3. "2. 락업 기간"에서 2주, 6개월, 1년, 3년 중 하나를 슬라이더로 고릅니다. 기간마다 부스트 비율이 달라집니다.
4. "예상 락업 채굴률 부스트"를 봅니다. 이미 진행 중인 락업까지 합친 값입니다.
5. 수량과 기간을 다시 확인한 뒤 "생성"을 누릅니다. 이 글을 쓰며 생성 버튼은 누르지 않았기 때문에, 그 뒤의 확인 화면은 직접 보지 못했습니다.
6. 공식 안내에 따르면 부스트는 락업을 만든 다음 채굴 세션부터 적용됩니다.

"허용되지 않는 금액" 창이 뜰 때
1. 고른 수량이 잠글 수 있는 한도보다 크면 이 창이 뜨고, 최대로 잠글 수 있는 금액을 알려 줍니다.
2. 슬라이더를 그 금액 이하로 내리면 됩니다.
3. 한도를 정하는 정확한 기준은 화면에 나오지 않았습니다. 공식 공지는 이전 후 락업으로 이전한 금액의 최대 200%까지 잠글 수 있다고 설명합니다.

### 화면 용어
- Active Lockups: 해제일 전이라 아직 잠긴 락업
- Movable Lockups: 기간이 끝나 사용 가능한 잔액으로 옮길 수 있는 락업
- 예상 락업 채굴률 부스트: 새 락업을 더했을 때 예상되는 채굴 속도 보너스

### 주의할 점
- 한번 만든 락업은 취소할 수 없고, 정한 기간이 끝날 때까지 풀리지 않습니다. 중도 해지를 허용한다는 공식 안내는 찾지 못했습니다.
- 새 락업은 지갑에 이미 있는 Pi를 잠급니다. 생성 화면 안내대로, 다음 마이그레이션에 쓰일 락업 설정은 바뀌지 않습니다.
- 이전 전 락업(Configure Lockup Rate)은 다음 마이그레이션 때 옮겨지는 Pi에 적용됩니다. 지갑의 락업은 확인하는 즉시 블록체인에서 Pi를 잠급니다. 두 방식 모두 보상 계산은 같고 되돌릴 수 없습니다.
- 생활비처럼 곧 써야 할 Pi는 잠그지 않는 편이 안전합니다. 최소 보유 잔액과 수수료도 남겨 두세요.
- 코어팀은 패스프레이즈를 묻지 않습니다. 락업을 도와준다며 묻는 사람은 사기꾼입니다.

### Wallet AI Mate로 확인하기
- Wallet AI Mate는 공개된 블록체인 정보만 읽으며, 지갑 주소만 있으면 됩니다.
- 지갑 주소를 넣고 "락업(해제 일정)"을 조회하면 락업별 금액과 해제일, 지금 받을 수 있는지를 볼 수 있습니다. Wallet AI Mate는 체인의 클레이머블 밸런스(해제일이 붙은 잔액) 기록을 읽어 이 정보를 보여 줍니다.
- "내가 만든 락업"을 조회하면 이 지갑이 만든 락업 목록을 볼 수 있습니다.

## English
This guide shows how to check your lockups on the wallet's Lockup screen, take out finished ones, and create a new lockup.

As of 2026-12. Names were checked on Pi Desktop 0.6.3 with a Korean-language screen, so English labels and the phone app may look different. For the idea behind lockups, see the "Lockups" entry.

### Where to open it
- Wallet home → Lockup button
- First check that the top left says Pi Mainnet, as official guidance also advises.
- New lockup: "Create lockup" at the top right of the Lockup screen
- The pre-migration setting lives elsewhere. A 2025-08 post pointed to menu (≡) → Mainnet → Configure Lockup Rate, and on Pi Desktop 0.6.3 an item with that name sits under the Balance Dashboard.

### Step by step
Viewing your lockups
1. Tap Lockup to see two groups.
2. Active Lockups are still locked. Each row shows "Lockup created", the sender, the creation date, the amount and an unlock-date badge.
3. When the unlock date arrives, the lockup moves to Movable Lockups.
4. Lockups under Movable Lockups can be moved to your available balance. Only then can you send or spend them.

Creating a new lockup
1. Tap "Create lockup". A short note and your current available balance appear.
2. Under "1. Lockup amount", pick the amount with the slider. The steps are based on your available balance, with a boost rate beside it.
3. Under "2. Lockup period", slide to 2 weeks, 6 months, 1 year or 3 years. Each period shows its own boost rate.
4. Look at the expected lockup mining boost. It includes the lockups you already have running.
5. Recheck the amount and period, then tap Create. The button was not pressed for this guide, so later screens were not checked.
6. Official posts say the boost starts from your next mining session after the lockup.

If a "not allowed amount" popup appears
1. It means the chosen amount is above what you can lock, and it tells you the maximum.
2. Move the slider down to that amount or less.
3. The screen did not say how the limit is set. Official posts say post-migration lockups can go up to 200% of your migrated amount.

### Terms on the screen
- Active Lockups: lockups still locked before their unlock date
- Movable Lockups: finished lockups you can move to your available balance
- Expected lockup mining boost: the mining-rate bonus you would have with the new lockup added

### Watch out
- A lockup cannot be cancelled and stays locked until its period ends. No official guidance allowing early unlock was found.
- A new lockup locks Pi already in your wallet. As the create screen notes, it does not change the lockup setting used for your next migration.
- The pre-migration setting (Configure Lockup Rate) applies to Pi moved at your next migration. A wallet lockup locks Pi on the blockchain as soon as you confirm. Both use the same reward math and are irreversible.
- It is safer not to lock Pi you will need soon. Also leave enough for the minimum reserve and fees.
- The Core Team never asks for your passphrase. Anyone who asks, even to help with a lockup, is a scammer.

### Check it with Wallet AI Mate
- Wallet AI Mate only reads public blockchain data and needs just a wallet address.
- Enter your address and look up lockups (unlock schedule) to see each amount, its unlock date and whether it can be claimed now. Wallet AI Mate reads this from the chain's claimable balance records (balances with an unlock date).
- Look up "lockups this wallet created" to list lockups the wallet set up.
