---
id: howto-wallet-settings
category: wallet
title_ko: 사용법: 지갑 네트워크 전환, 설정, 알림, 거래 내역 보기
title_en: How to: Switch networks and use wallet settings, notifications and history
tags: 사용법, 방법, how to, 지갑 설정, wallet settings, 네트워크 전환, switch network, Pi 메인넷, Pi 테스트넷, mainnet, testnet, Testnet Wallet, 테스트넷 지갑, 개인 키, private key, 내 개인 키 보기, show private key, 잔액 숨기기, hide balance, 지갑 알림, notifications, 거래 내역, history, 마이그레이션 기록, migration, 더 보기, 정확한 잔액, exact balance
official: yes
as_of: 2026-12
summary_ko: 지갑 왼쪽 위에서 메인넷과 테스트넷을 바꾸고, 톱니바퀴(지갑 설정)에서 테스트넷 지갑·내 개인 키 보기·잔액 숨기기를, 종 모양에서 알림을, 아래쪽 탭에서 거래 내역과 마이그레이션 기록을 보는 방법입니다. 개인 키는 절대 남에게 보여 주면 안 됩니다.
summary_en: How to switch between Mainnet and Testnet at the top left of the wallet, use the gear (wallet settings) for the Testnet wallet, private key and hide-balance options, check notifications under the bell, and read the history and migration tabs. Never show your private key to anyone.
source: Pi Wallet - Create your Wallet today! (Pi Core Team YouTube) | https://www.youtube.com/watch?v=q8R_-R8Wkls | 2022-08-05
source: Pi Safety Center | https://minepi.com/safety/ | 2026-12-19
source: Mainnet vs Testnet (Pi developer docs) | https://developers.minepi.com/docs/concepts/MainVsTest | 2026-12-19
source: How to Create a Pi Wallet (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/591855647 | 2022-04-03
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
지갑에서 네트워크를 바꾸고, 지갑 설정과 알림을 살펴보고, 거래 내역을 읽는 방법입니다.

2026-12 기준, Pi Desktop 0.6.3 화면에서 확인한 이름입니다. 폰 앱은 모양이 다를 수 있습니다.

### 어디서 여나
- 네트워크: 지갑 홈 왼쪽 위 드롭다운(Pi 메인넷 / Pi 테스트넷)
- 지갑 설정: 오른쪽 위 톱니바퀴
- 지갑 알림: 오른쪽 위 종 모양
- 기록: 지갑 홈 아래쪽의 거래 내역 / 마이그레이션 탭

### 따라 하기
네트워크 바꾸기
1. 왼쪽 위 네트워크 이름을 누르고 Pi 메인넷이나 Pi 테스트넷을 고릅니다.
2. 지갑 설정에는 "Testnet Wallet" 토글도 있습니다. 테스트넷 지갑 사용과 관련된 스위치이며, 켜고 끌 때의 정확한 동작은 화면 안내를 확인하세요.
3. 보내기나 락업 전에는 지금 보고 있는 네트워크가 맞는지 꼭 확인합니다.

지갑 설정 살펴보기
1. 톱니바퀴를 눌러 지갑 설정을 엽니다.
2. 내 개인 키 보기: Show 버튼을 누르면 지갑을 움직일 수 있는 비밀 정보가 화면에 나옵니다. 이 글을 쓰며 이 버튼은 누르지 않았습니다.
3. 2022년 커뮤니티 위키(모더레이터 작성, 공식 입장 아님)는 설정의 Show 버튼으로 패스프레이즈를 볼 수 있다고 설명했습니다.
4. 잔액 숨기기: 켜면 화면의 잔액을 가려 줍니다. 화면을 공유하거나 사람 많은 곳에서 쓸모 있습니다.
5. 위키에 따르면 폰 앱 설정에서 지문이나 얼굴 인식을 연결할 수 있습니다. Pi Desktop에는 이 기능이 없습니다.

알림과 기록 보기
1. 종 모양을 누르면 지갑 알림 목록이 나옵니다.
2. 거래 내역 탭에는 다음과 같은 항목이 쌓입니다.
- "잔액을 전송받았습니다": 다른 지갑에서 Pi를 받음
- "잔액을 전송하였습니다": 내가 Pi를 보냄
- "락업(Lockup) 생성됨": 락업이 만들어짐
3. 목록 아래 "더 보기"를 누르면 이전 기록을 더 불러옵니다.
4. 마이그레이션 탭에는 채굴 앱 잔액이 메인넷 지갑으로 옮겨진 기록이 나옵니다. 기록이 없으면 "보여줄 게 없어요!"라고 뜹니다.

### 화면 용어
- Testnet Wallet: 테스트넷 지갑과 관련된 설정 스위치
- 내 개인 키 보기: 지갑의 비밀 정보를 화면에 띄우는 버튼
- 잔액 숨기기: 내 화면에서만 잔액을 가리는 스위치

### 주의할 점
- 개인 키는 패스프레이즈만큼 중요합니다. 이것을 손에 넣은 사람은 누구나 지갑의 Pi를 모두 옮길 수 있습니다.
- 누가 보여 달라고 해도 보여 주지 말고, 캡처·복사·메신저 전송도 하지 마세요. 화면 공유나 녹화 중이거나 옆에 사람이 있으면 열지 마세요.
- 코어팀, 고객지원, Wallet AI Mate 누구도 개인 키나 패스프레이즈를 묻지 않습니다. 입력해도 되는 곳은 공식 파이 지갑(wallet.pinet.com)의 잠금 해제 화면뿐입니다.
- 잔액 숨기기는 내 화면만 가립니다. 블록체인은 공개라서 주소를 아는 사람은 잔액을 볼 수 있습니다.
- Test-Pi는 진짜 Pi가 아니어서 가치가 없고, 테스트넷은 초기화될 수 있습니다. 테스트넷 잔액을 메인넷 잔액으로 착각하지 마세요.
- Pi Desktop에서 도움말(?)을 누르면 정확한 잔액은 폰에서 확인하라는 안내가 나옵니다. 숫자가 다르게 보이면 폰 앱을 기준으로 보세요.

### Wallet AI Mate로 확인하기
- Wallet AI Mate는 공개된 블록체인 정보만 읽습니다.
- 지갑 주소로 잔액을 조회하면 메인넷 잔액, 지금 쓸 수 있는 금액, 최소 보유 잔액을 볼 수 있습니다.
- "입출금 내역", "전체 활동 기록", "잔액 변동 기록"을 조회해 거래 내역 탭과 맞춰 볼 수 있습니다.
- Wallet AI Mate에는 주소만 넣으세요. 24단어나 S로 시작하는 비밀 키를 넣으면 바로 지우고 경고합니다.

## English
This guide covers switching networks, looking through wallet settings and notifications, and reading your history.

As of 2026-12. Names were checked on Pi Desktop 0.6.3 with a Korean-language screen, so English labels and the phone app may look different.

### Where to open it
- Network: the dropdown at the top left of the wallet home (Pi Mainnet / Pi Testnet)
- Wallet settings: the gear at the top right
- Wallet notifications: the bell at the top right
- Records: the history and migration tabs at the bottom of the wallet home

### Step by step
Switching networks
1. Tap the network name at the top left and choose Pi Mainnet or Pi Testnet.
2. Wallet settings also has a "Testnet Wallet" toggle. It relates to using the Testnet wallet; check the on-screen note for exactly what it does.
3. Before sending or locking Pi, always confirm which network you are looking at.

Wallet settings
1. Tap the gear to open wallet settings.
2. Show my private key: the Show button puts the secret that controls your wallet on screen. It was not pressed while writing this guide.
3. A 2022 Community Wiki page (written by moderators, not an official statement) said the Show button in settings reveals your passphrase.
4. Hide balance: when on, it hides the balance on your screen. Handy when sharing your screen or in a crowded place.
5. The wiki says the phone app's settings let you link fingerprint or face unlock. Pi Desktop does not have this.

Notifications and history
1. Tap the bell to see the list of wallet notifications.
2. The history tab collects items like these:
- "Balance received": Pi came in from another wallet
- "Balance sent": you sent Pi
- "Lockup created": a lockup was made
3. Tap "More" at the bottom of the list to load older records.
4. The migration tab lists transfers of your mining-app balance to your Mainnet wallet. If there are none, it says there is nothing to show.

### Terms on the screen
- Testnet Wallet: a settings switch related to the Testnet wallet
- Show my private key: a button that displays your wallet's secret
- Hide balance: a switch that hides the balance on your own screen only

### Watch out
- Your private key matters as much as your passphrase. Anyone who gets it can move all the Pi in your wallet.
- Never show it to anyone who asks, and never screenshot, copy or message it. Do not open it while sharing or recording your screen, or with people nearby.
- The Core Team, support staff and Wallet AI Mate never ask for your private key or passphrase. The only place to type them is the unlock screen of the official Pi Wallet (wallet.pinet.com).
- Hide balance only covers your own screen. The blockchain is public, so anyone with your address can see the balance.
- Test-Pi is not real Pi and has no value, and Testnet can be reset. Do not mistake a Testnet balance for your Mainnet balance.
- On Pi Desktop the help (?) button says to check your exact balance on your phone. If the numbers look different, go by the phone app.

### Check it with Wallet AI Mate
- Wallet AI Mate only reads public blockchain data.
- A balance lookup for your address shows your Mainnet balance, what you can spend now and the minimum reserve.
- Look up payments, all activity and balance changes to compare with the history tab.
- Only enter your address in Wallet AI Mate. If you paste 24 words or a secret key starting with S, it clears it at once and warns you.
