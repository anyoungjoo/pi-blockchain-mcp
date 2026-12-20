---
id: howto-wallet-stakes
category: wallet
title_ko: 사용법: 스테이킹과 지갑의 Stakes 화면 보기
title_en: How to: Use the Stakes screen in the Pi Wallet
tags: 사용법, 방법, how to, 스테이킹, staking, stake, Stakes, Active Stakes, 회수 가능한 스테이킹, 스테이킹 회수, 종료일, end date, 앱 스테이킹, 생태계 디렉터리, ecosystem directory, PiApps, 런치패드, Launchpad, Pi Power, fair-access hold, 공정 접근 홀드, 스테이킹 DM, staked DM, Pi 채팅, 스테이킹 보상, staking rewards
official: yes
as_of: 2026-12
summary_ko: 지갑의 Stakes 화면에서 진행 중인 스테이킹과 기간이 끝난 스테이킹을 확인하고, 끝난 것을 사용 가능한 잔액으로 옮기는 방법입니다. 앱 스테이킹, 런치패드(테스트넷), 스테이킹 DM이 어떤 구조인지도 정리했습니다. 앱 스테이킹에는 프로토콜 보상이 없습니다.
summary_en: How to use the wallet's Stakes screen to see running and finished stakes and move finished ones to your available balance, with a short look at app staking, the Launchpad (Testnet) and Staked DMs. App staking pays no protocol rewards.
source: Ecosystem Directory Staking | https://minepi.com/blog/ecosystem-directory-staking/ | 2026-06-18
source: Pi Launchpad | https://minepi.com/blog/pi-launchpad/ | 2026-03-19
source: Pi Launchpad Released on Testnet (Pi Core Team YouTube) | https://www.youtube.com/watch?v=Oi4qjFoFsl8 | 2026-03-20
source: Pi Launchpad Second Token | https://minepi.com/blog/launchpad-update-flow/ | 2026-06-11
source: Pi Staked DMs | https://minepi.com/blog/pi-staked-dms/ | 2023-10-17
source: Pi Staked Direct Messages (Pi Core Team YouTube) | https://www.youtube.com/watch?v=DGDcwG6NeVo | 2023-10-18
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
지갑의 Stakes 화면에서 스테이킹한 Pi를 확인하고, 기간이 끝난 스테이킹을 되찾는 방법입니다.

스테이킹은 앱 순위 올리기, 런치패드, 스테이킹 DM 같은 기능에서 생깁니다. 2026-12 기준, Pi Desktop 0.6.3 화면에서 확인한 이름입니다. 폰 앱은 모양이 다를 수 있습니다.

### 어디서 여나
- 지갑 홈 → Stakes 버튼
- 앱 스테이킹: Pi 앱 홈 피드의 앱 게시물(−/+ 버튼), Pi Browser의 PiApps 탭(생태계 디렉터리)
- 런치패드: 메뉴(≡) → 파이 유틸리티 → Launchpad (테스트넷)
- 스테이킹 DM: Pi 채팅 → My Chats

### 따라 하기
Stakes 화면 보기
1. Stakes 버튼을 누르면 "회수 가능한 스테이킹"과 "Active Stakes" 두 묶음이 나옵니다.
2. Active Stakes는 아직 기간이 남은 스테이킹입니다. 락업 목록과 비슷한 줄에 종료일 배지가 붙어 있습니다.
3. 종료일이 지나면 그 항목은 회수 가능한 스테이킹으로 넘어갑니다.
4. 회수 가능한 스테이킹은 사용 가능한 잔액으로 옮길 수 있고, 옮긴 뒤에야 보내거나 쓸 수 있습니다.

앱에 스테이킹하기(생태계 디렉터리)
1. 홈 피드의 앱 게시물에 있는 −/+ 버튼이 스테이킹용 버튼입니다.
2. 공식 글에 따르면 메인넷에서 Pi를 스테이킹하면 그 앱의 순위가 올라가 더 많은 사람에게 보입니다. 순위는 Pi Browser의 PiApps 탭에서 볼 수 있습니다.
3. 금액과 기간을 정하는 화면, 지갑 승인 단계는 이 글에서 직접 확인하지 않았습니다. 화면 안내를 따르세요.

런치패드(테스트넷)
1. 2026-03 첫 버전에서는 Test-Pi를 스테이킹해 "Pi Power"를 쌓았습니다. 많이 걸수록 받을 수 있는 최대 배정량이 커졌고, 기간이 끝나면 전액 돌아오는 구조였습니다.
2. 2026-06 업데이트부터는 커밋할 금액을 먼저 고르면 런치패드가 "공정 접근 홀드(fair-access hold)"를 자동으로 계산합니다. 예전의 스테이크·PiPower를 바꿔 부르는 이름이며, 홀드는 기간이 끝나면 돌려받습니다.
3. 커밋한 금액은 토큰을 받는 데 쓰이므로 돌아오는 돈이 아닙니다.
4. 2026-12 화면 기준 런치패드는 시험 중이며, 가치 없는 Test-Pi와 메인넷에 올라가지 않는 시험용 토큰만 다룹니다.

스테이킹 DM
1. Pi 채팅 → My Chats에서 새 대화를 열고 상대 사용자 이름과 짧은 메시지를 적습니다.
2. 스테이킹 금액을 확인한 뒤 파이 지갑으로 승인합니다.
3. 상대가 수락하면 스테이킹한 Pi가 돌아오고, 거절하면 그 Pi를 잃습니다.

### 화면 용어
- Active Stakes: 기간이 남아 아직 묶여 있는 스테이킹
- 회수 가능한 스테이킹: 기간이 끝나 사용 가능한 잔액으로 옮길 수 있는 스테이킹
- 공정 접근 홀드: 런치패드 참여 때 잠시 묶어 두는 Pi(현재 테스트넷)

### 주의할 점
- 스테이킹한 Pi는 계속 내 것이고 기간이 끝나면 돌아오지만, 그동안에는 보내거나 쓸 수 없습니다.
- 앱 스테이킹에는 프로토콜 차원의 Pi 보상이 없습니다. 혜택을 줄지는 각 앱 개발자가 정합니다. 이자나 수익을 약속하며 스테이킹을 권하면 의심하세요.
- 예외가 있습니다. 스테이킹 DM은 상대가 거절하면 Pi를 잃습니다.
- 기간 중간에 미리 꺼낼 수 있는지는 공식 자료에서 확인하지 못했습니다.
- 어떤 기능의 스테이킹이 이 화면에 모이는지 정리된 공식 목록은 찾지 못했습니다.
- 코어팀은 패스프레이즈를 묻지 않습니다. 스테이킹을 도와준다며 묻는 사람은 사기꾼입니다.

### Wallet AI Mate로 확인하기
- Wallet AI Mate는 공개된 블록체인 정보만 읽으며, 지갑 주소만 있으면 됩니다.
- 지갑 주소를 넣고 "락업(해제 일정)"을 조회하면 스테이킹도 종료일이 붙은 클레이머블 밸런스로 함께 나옵니다. 락업과 따로 구분되어 보이지 않을 수 있으니 금액과 날짜로 맞춰 보세요.
- Wallet AI Mate는 기본적으로 메인넷을 조회하므로 테스트넷의 런치패드 홀드는 보이지 않을 수 있습니다.

## English
This guide shows how to check staked Pi on the wallet's Stakes screen and get finished stakes back.

Stakes come from features such as app ranking, the Launchpad and Staked DMs. As of 2026-12. Names were checked on Pi Desktop 0.6.3 with a Korean-language screen, so English labels and the phone app may look different.

### Where to open it
- Wallet home → Stakes button
- App staking: the −/+ buttons on app posts in the Pi app home feed, and the PiApps tab in Pi Browser (Ecosystem Directory)
- Launchpad: menu (≡) → Pi Utilities → Launchpad (Testnet)
- Staked DMs: Pi Chat → My Chats

### Step by step
Viewing your stakes
1. Tap Stakes to see two groups: claimable stakes and Active Stakes.
2. Active Stakes still have time left. Each row looks like a lockup row with an end-date badge.
3. When the end date passes, the item moves to claimable stakes.
4. Claimable stakes can be moved to your available balance. Only then can you send or spend them.

Staking for an app (Ecosystem Directory)
1. The −/+ buttons on app posts in the home feed are for staking.
2. The official post says staking Pi on Mainnet raises the app's rank so more people see it. Rankings appear in the PiApps tab of Pi Browser.
3. The amount and period screens and the wallet approval step were not checked for this guide. Follow what the screen shows.

Launchpad (Testnet)
1. In the first version (2026-03) you staked Test-Pi to build "Pi Power". A larger stake meant a larger maximum allocation, and the stake came back in full after the period.
2. Since the 2026-06 update you choose the commitment first, and the Launchpad works out a "fair-access hold" for you. It is the new name for the stake or PiPower, and the hold is returned after its period.
3. The committed amount is used to acquire tokens, so it does not come back.
4. As shown on screen in 2026-12, the Launchpad is in testing and uses only valueless Test-Pi and test tokens that will never go to Mainnet.

Staked DMs
1. In Pi Chat → My Chats, start a new chat and enter the person's username and a short message.
2. Review the stake amount and approve it with your Pi Wallet.
3. If they accept, your stake comes back. If they reject, you lose it.

### Terms on the screen
- Active Stakes: stakes still locked with time left
- Claimable stakes: finished stakes you can move to your available balance
- Fair-access hold: Pi held for a while when joining a Launchpad launch (currently Testnet)

### Watch out
- Staked Pi stays yours and comes back after the period, but you cannot send or spend it until then.
- App staking has no protocol-level Pi rewards. Each app's developer decides whether to offer any benefits. Be wary of anyone promising interest or returns for staking.
- One exception: with Staked DMs, a rejected request means you lose the stake.
- Whether you can take a stake out early was not confirmed in official material.
- No official list was found of which features' stakes show up on this screen.
- The Core Team never asks for your passphrase. Anyone who asks, even to help with staking, is a scammer.

### Check it with Wallet AI Mate
- Wallet AI Mate only reads public blockchain data and needs just a wallet address.
- Look up lockups (unlock schedule) for your address. Stakes also appear there as claimable balances with an end date. They may not be labelled separately from lockups, so match them by amount and date.
- Wallet AI Mate looks up Mainnet by default, so Testnet Launchpad holds may not show.
