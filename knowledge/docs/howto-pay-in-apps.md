---
id: howto-pay-in-apps
category: wallet
title_ko: 사용법: 파이 브라우저 앱에서 Pi로 결제하기
title_en: How to: Pay with Pi inside apps in Pi Browser
tags: 사용법, 방법, how to, 앱 결제, 결제하기, pay in app, payment, 결제 창, payment window, payment flow, 결제 확인, 제출, submit, 거절, reject, 취소, cancel, 금액, amount, 메모, memo, 환불, refund, 미완료 결제, incomplete payment, 결제 안 됨, 테스트넷 앱, testnet app, 메인넷 앱, mainnet app, Test-Pi, 구독, subscription, 권한 동의, consent, 결제 사기, payment scam
official: yes
as_of: 2026-12
summary_ko: 파이 브라우저 앱에서 결제하면 앱 위에 결제 창이 열리고, 금액과 메모를 확인한 뒤 내가 직접 제출하거나 거절합니다. 블록체인 결제는 되돌릴 수 없고 환불은 앱이 정하며, 테스트넷 앱은 가치 없는 Test-Pi를 씁니다. 결제 창의 실제 모양은 이번에 직접 확인하지 못했습니다.
summary_en: When you pay in a Pi Browser app, a payment window opens over the app; you check the amount and memo, then submit or reject it yourself. Blockchain payments cannot be undone, refunds are up to the app, and Testnet apps use valueless Test-Pi. The actual payment window was not checked for this entry.
source: Pi SDK reference (pi-apps/pi-platform-docs) | https://github.com/pi-apps/pi-platform-docs/blob/master/SDK_reference.md | 2026-12-20
source: Payments (pi-apps/pi-platform-docs) | https://github.com/pi-apps/pi-platform-docs/blob/master/payments.md | 2026-12-20
source: Pi Support and FAQ | https://minepi.com/support/ | 2026-12-20
source: Pi Safety Center | https://minepi.com/safety/ | 2026-12-20
source: Pi Wallet - Create your Wallet today! (Pi Core Team YouTube) | https://www.youtube.com/watch?v=q8R_-R8Wkls | 2022-08-05
source: Pi Staked Direct Messages (Pi Core Team YouTube) | https://www.youtube.com/watch?v=DGDcwG6NeVo | 2023-10-18
source: Mainnet Apps | https://minepi.com/blog/welcoming-mainnet-apps/ | 2024-12-27
source: Pi Wallet Safety | https://minepi.com/blog/pi-wallet-safety/ | 2025-06-05
source: App Studio Event, & Updates | https://minepi.com/blog/app-studio-event-payments-ads/ | 2026-01-21
source: Pi Day 2026 | https://minepi.com/blog/pi-day-2026/ | 2026-03-14
source: Subscription Smart Contract | https://minepi.com/blog/subscriptions-smart-contract/ | 2026-04-17
source: Pi Launchpad Second Token | https://minepi.com/blog/launchpad-update-flow/ | 2026-06-11
source: Ecosystem Summit Begins | https://minepi.com/blog/ecosystem-summit-begins/ | 2026-11-17
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
파이 브라우저 안의 앱에서 아이템이나 기능을 Pi로 살 때 사용자 쪽에서 거치는 순서와 확인할 점입니다. 2026-12 기준이며, 결제 창의 실제 화면은 이번에 직접 보지 못해 공식 개발 문서와 공지를 바탕으로 정리했습니다.

### 어디서 여나
- 따로 메뉴가 없습니다. 파이 브라우저에서 연 앱 안의 결제(구매) 버튼을 누르면 시작됩니다.
- 결제 창은 앱 화면 위에 열립니다(Pi SDK 문서).
- 결제 뒤 기록: 지갑 → 거래 내역 탭(Pi Desktop 0.6.3에서 본 이름이라 휴대폰은 다를 수 있음)

### 따라 하기
1. 앱을 처음 쓸 때 정보 사용 동의를 요청받을 수 있습니다. 개발 문서에 나오는 항목은 사용자 이름, 결제, 지갑 주소입니다. 무엇을 요청하는지 읽고 동의하세요.
2. 앱에서 결제 버튼을 누르면 결제 창이 열립니다. 앱 서버가 결제를 승인하기 전에는 창을 누를 수 없으니 잠시 기다립니다.
3. 금액과 메모를 확인합니다. 문서상 메모는 결제 확인 화면에 보이는 설명입니다. 앱 이름과 수수료가 어떻게 보이는지는 확인하지 못했습니다.
4. 맞으면 거래를 제출하고, 아니면 거절합니다. 거절하면 결제는 취소되며, 잔액이 모자랄 때도 취소됩니다.
5. 제출하면 앱 서버가 마무리할 때까지 창이 열려 있다가 닫히고, 앱이 만든 완료 화면으로 돌아갑니다.
6. 지갑 거래 내역에 "잔액을 전송하였습니다" 항목이 생겼는지 봅니다.
7. 중간에 멈췄다면 같은 결제를 바로 다시 하지 말고 앱을 다시 열어 봅니다. 이미 제출된 결제가 남아 있으면 앱이 그것부터 마무리해야 새 결제를 받을 수 있다고 문서가 설명합니다.
다른 예
- 2026-06 런치패드(테스트넷) 안내는 커밋 금액, 홀드, 합계를 먼저 보여 준 뒤 결제 흐름으로 확정한다고 했습니다.
- 2023 공식 영상의 스테이크 DM도 금액을 확인하고 파이 지갑으로 확정합니다.

### 화면 용어
- 결제 창(payment flow): 앱 위에 열리는 Pi 결제 화면입니다.
- 승인·완료(approve·complete): 앱 서버가 하는 단계입니다. 사용자는 제출이나 거절만 합니다.
- Test-Pi: 테스트넷에서만 쓰는 가치 없는 시험용 Pi입니다.

### 주의할 점
- 앱이 내 허락 없이 Pi를 가져갈 수는 없습니다. 지갑 열쇠는 나만 갖고(공식 FAQ), 일반 결제는 내가 창에서 제출해야 이뤄집니다.
- 예외로 구독 스마트 계약(2026-11 기준 테스트넷)은 예산과 기간을 한 번 허락하면 매번 서명 없이 청구됩니다. 연장·취소할 수 있고 돈은 청구 전까지 지갑에 남습니다. 허락 전에 예산과 기간을 꼭 보세요.
- 블록체인 거래는 되돌릴 수 없습니다(안전 센터). 환불은 앱이 Pi를 새로 보내 줘야 하고, 할지 말지는 앱이 정합니다. 확인한 공식 문서에는 환불 규칙이 없었습니다.
- 테스트넷 앱인지 메인넷 앱인지 보세요. 메인넷 앱은 2024-12부터 브라우저에 올라왔고, 앱 스튜디오 결제는 2026-01 Test-Pi로 시작해 2026-03에 일부 앱만 메인넷으로 넘어갔습니다. 지갑 왼쪽 위의 네트워크 표시도 확인하세요.
- 결제도 내 지갑에서 나가는 거래라 수수료와 최소 보유 잔액이 필요합니다 → fees-and-reserve 항목
- 생태계 앱은 코어팀이 만든 것이 아니고, 파이는 이 앱들을 보증하지 않습니다(2024-12).
- 결제 중 앱 페이지가 패스프레이즈를 입력하라고 하면 가짜입니다. 패스프레이즈는 공식 지갑(wallet.pinet.com) 잠금 해제 화면에만 넣고, 코어팀은 절대 묻지 않습니다 → howto-spot-fake-wallet

### Wallet AI Mate로 확인하기
- 지갑 주소로 '입출금 기록'을 조회하면 앱으로 나간 Pi와 금액을 볼 수 있습니다. 거래 해시가 있으면 거래 상세로 성공 여부를 확인합니다.
- Wallet AI Mate는 공개 블록체인 정보만 읽고 기본은 메인넷입니다. 테스트넷 결제는 나오지 않을 수 있습니다.

## English
These are the steps and checks on your side when you buy an item or feature with Pi in an app inside Pi Browser. As of 2026-12. The actual payment window was not checked directly, so this follows the official developer docs and announcements.

### Where to open it
- There is no menu for it. It starts when you tap a pay (buy) button inside an app opened in Pi Browser.
- The payment window opens over the app (Pi SDK docs).
- Afterwards: Wallet → the history tab (names from Pi Desktop 0.6.3; the phone may differ)

### Step by step
1. The first time, an app may ask for consent to use your data. The docs list username, payments and wallet address. Read what it asks before agreeing.
2. Tap the app's pay button and the payment window opens. You cannot use it until the app's server approves the payment, so wait a moment.
3. Check the amount and the memo. The docs say the memo is a note shown on the confirmation screen. How the app name and fee appear was not checked.
4. If it is right, submit the transaction; if not, reject it. Rejecting cancels the payment, and so does a short balance.
5. After you submit, the window stays open until the app's server finishes the payment, then closes and returns you to the app's own done screen.
6. Check your wallet history for a new "sent" item.
7. If it stalls, do not pay again right away; reopen the app. The docs say a payment already submitted must be finished by the app before it can take a new one.
Other examples
- A 2026-06 Launchpad (Testnet) post says it shows the commitment, hold and total before you confirm through the payment flow.
- Staked DMs in a 2023 official video are also confirmed through the Pi Wallet after you check the amount.

### Terms on the screen
- Payment window (payment flow): the Pi payment screen that opens over the app.
- Approve and complete: steps done by the app's server. You only submit or reject.
- Test-Pi: valueless test Pi used only on Testnet.

### Watch out
- An app cannot take Pi without your say. Only you hold the wallet key (official FAQ), and a normal payment happens only when you submit it.
- The exception is the subscription smart contract (Testnet as of 2026-11): you approve a budget and period once and it charges without a new signature each time. You can extend or cancel, and the Pi stays in your wallet until charged. Check both before approving.
- Blockchain transactions cannot be undone (Safety Center). A refund means the app sends Pi back, and that is the app's choice. The official docs checked set no refund rule.
- Check whether an app is on Testnet or Mainnet. Mainnet apps came to the browser in 2024-12; App Studio payments started with Test-Pi in 2026-01 and some apps moved to Mainnet in 2026-03. Also look at the network shown at the wallet's top left.
- A payment is a transaction from your wallet, so it needs a fee and the minimum reserve → fees-and-reserve
- Ecosystem apps are not made by the Core Team, and Pi does not endorse them (2024-12).
- If an app page asks for your passphrase during payment, it is fake. Type it only on the official wallet unlock screen (wallet.pinet.com); the Core Team never asks → howto-spot-fake-wallet

### Check it with Wallet AI Mate
- Look up "payments" for your address to see the Pi that went to the app and how much. With a transaction hash, the transaction details show whether it succeeded.
- Wallet AI Mate reads only public blockchain data, on Mainnet by default, so Testnet payments may not appear.
