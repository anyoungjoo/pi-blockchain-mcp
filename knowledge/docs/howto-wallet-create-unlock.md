---
id: howto-wallet-create-unlock
category: wallet
title_ko: 사용법: 파이 지갑 만들기와 잠금 해제
title_en: How to: Create and unlock your Pi Wallet
tags: 사용법, 방법, how to, 지갑 만들기, 지갑 생성, create wallet, generate wallet, 파이 지갑, Pi Wallet, 패스프레이즈, passphrase, 24단어, 24 words, 잠금 해제, unlock, unlock with passphrase, 지문, 얼굴 인식, 생체 인증, biometrics, Face ID, 패스프레이즈 분실, lost passphrase, 폰 변경, new phone, wallet.pinet.com, 지갑 활성화
official: yes
as_of: 2026-12
summary_ko: 파이 브라우저의 지갑 앱에서 지갑을 만들고, 24단어 패스프레이즈를 종이에 적어 오프라인으로 보관한 뒤, 패스프레이즈나 폰의 생체 인증으로 잠금을 푸는 방법입니다. 패스프레이즈를 잃으면 그 지갑은 누구도 복구해 줄 수 없습니다.
summary_en: How to create your Pi Wallet in the Pi Browser's Wallet app, keep the 24-word passphrase on paper and offline, and unlock the wallet with the passphrase or phone biometrics. If the passphrase is lost, nobody can recover that wallet.
source: Pi Wallet - Create your Wallet today! (Pi Core Team YouTube) | https://www.youtube.com/watch?v=q8R_-R8Wkls | 2022-08-05
source: Pi Mainnet Checklist (Pi Core Team YouTube) | https://www.youtube.com/watch?v=96PunN6cyHE | 2023-03-10
source: Pi Support and FAQ | https://minepi.com/support/ | 2026-12-19
source: Pi Wallet Safety | https://minepi.com/blog/pi-wallet-safety/ | 2025-06-05
source: Pi Safety Center | https://minepi.com/safety/ | 2026-12-19
source: Mainnet Wallet Activation | https://minepi.com/blog/wallet-activation/ | 2025-05-02
source: How to Create a Pi Wallet (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/591855647 | 2022-04-03
source: Pi Browser & Pi Wallet (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/582713345 | 2022-04-03
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
파이 지갑을 처음 만들고, 24단어 패스프레이즈를 안전하게 보관하고, 잠금을 푸는 방법입니다.

2026-12 기준, Pi Desktop 0.6.3 화면에서 확인한 이름입니다. 폰 앱은 모양이 다를 수 있습니다.

### 어디서 여나
- 폰: Pi Browser 앱 → 지갑(Wallet). 공식 지갑 주소는 wallet.pinet.com입니다.
- 채굴 앱·Pi Desktop: 메뉴(≡) → 파이 생태계 → 지갑
- 또는 메뉴(≡) → 파이 유틸리티 → Wallet
- 메인넷 체크리스트에도 "Pi 지갑 만들기"와 "Pi 지갑 소유권 확인" 단계가 있습니다.

### 따라 하기
1. Pi Browser를 설치하고 채굴 앱과 같은 계정으로 로그인합니다.
2. 지갑을 열고 지갑 생성 버튼을 누릅니다. 공식 영상에서는 "Generate Wallet"이었습니다.
3. 만드는 중에는 뒤로 가기를 누르지 말고 끝까지 기다립니다.
4. 24개 단어가 나오면 순서와 철자 그대로 종이에 적고, 한 번 더 대조합니다.
5. 폰에 지문이나 얼굴 인식이 있으면 편의 기능으로 켤 수 있습니다.
6. 처음에 생체 인증을 켜지 않았다면, 패스프레이즈로 한 번 연 뒤 설정할 수 있다고 커뮤니티 위키(모더레이터 작성, 공식 입장 아님)가 설명합니다.
7. 다음부터는 잠긴 화면에서 생체 인증이나 "Unlock With Passphrase"로 엽니다.
8. Pi Desktop에는 지문·얼굴 잠금 해제가 없어서 24단어를 직접 입력해 엽니다.

### 화면 용어
- 패스프레이즈: 24개 단어로 된 지갑 열쇠입니다. 개인 키와 같은 역할을 합니다.
- 지갑 주소: G로 시작하는 공개 주소입니다. Pi를 받을 때 알려 줘도 됩니다.
- Unlock With Passphrase: 24단어를 입력해 지갑을 여는 버튼입니다.
- Pi 메인넷 / Pi 테스트넷: 지갑 왼쪽 위에서 고르는 네트워크입니다.
- 비수탁 지갑: 파이 서버가 아니라 내가 열쇠를 쥐는 지갑입니다. 그래서 대신 찾아 줄 곳이 없습니다.

### 주의할 점
- 보관: 종이에 적어 다른 사람이 볼 수 없는 곳에 둡니다. 사진, 스크린샷, 클라우드 메모, 메신저, 이메일에는 남기지 마세요.
- 입력: 공식 파이 지갑의 잠금 해제 화면 말고는 어디에도 입력하지 마세요. Pi Browser에서 주소가 정확히 wallet.pinet.com인지 확인하세요.
- 2025-06 공식 글에 따르면 진짜 파이 지갑은 Pi Browser 위쪽 막대가 보라색이고 파이 로고가 보입니다. 가짜 사이트는 이 부분을 바꿀 수 없습니다.
- 코어팀은 패스프레이즈를 절대 묻지 않습니다. 묻는 사람은 사기꾼입니다.
- 생체 인증은 그 폰에서만 통하는 편의 기능이라 새 폰으로 따라오지 않습니다. 폰을 바꾸면 패스프레이즈가 있어야 다시 열 수 있습니다.
- 분실: 패스프레이즈는 폰에서 만들어지고 파이 서버로 가지 않습니다. 그래서 잃어버리면 그 지갑과 안에 든 Pi는 되찾을 수 없습니다.
- 마이그레이션 전이라면 2023년 공식 영상은 지갑 단계를 다시 밟아 새 지갑을 확인하는 방법을 안내했습니다. 지금 절차는 달라졌을 수 있으니 체크리스트 화면을 따르세요.
- 메인넷 사용: 2025-05 공지에 따르면 KYC를 통과한 사람(대부분의 임시 KYC 포함)은 지갑 앱에서 메인넷 지갑을 활성화할 수 있습니다.
- 위키 내용은 2022년 기준이라 화면 이름이 지금과 다를 수 있습니다.

### Wallet AI Mate로 확인하기
- Wallet AI Mate는 공개된 블록체인 정보만 읽습니다. 지갑 주소(G로 시작)만 넣고, 패스프레이즈는 절대 넣지 마세요.
- 지갑 주소를 넣고 잔액을 조회하면 메인넷에 지갑이 활성화되었는지, 잔액과 최소 보유 잔액이 얼마인지 볼 수 있습니다.
- 아직 활성화되지 않은 주소는 "계정이 없다"는 결과가 나올 수 있습니다.

## English
This guide covers creating your Pi Wallet, storing the 24-word passphrase safely, and unlocking the wallet.

As of 2026-12. Names were checked on Pi Desktop 0.6.3 with a Korean-language screen, so English labels and the phone app may look different.

### Where to open it
- Phone: Pi Browser app → Wallet. The official wallet address is wallet.pinet.com.
- Mining app or Pi Desktop: menu (≡) → Pi Ecosystem → Wallet
- Or menu (≡) → Pi Utilities → Wallet
- The Mainnet Checklist also has steps to create a Pi Wallet and confirm you own it.

### Step by step
1. Install Pi Browser and sign in with the same account you use for mining.
2. Open Wallet and tap the create button. In the official video it was "Generate Wallet".
3. Do not press Back while the wallet is being created. Wait until it finishes.
4. When the 24 words appear, write them on paper in the exact order and spelling, then check them once more.
5. If your phone has fingerprint or face unlock, you can turn it on for convenience.
6. If you skipped biometrics at the start, the Community Wiki (written by moderators, not an official statement) says you can open the wallet once with the passphrase and set it up then.
7. From then on, open the locked wallet with biometrics or "Unlock With Passphrase".
8. Pi Desktop has no fingerprint or face unlock, so you type the 24 words to open it there.

### Terms on the screen
- Passphrase: the 24 words that open your wallet. It works like a private key.
- Wallet address: the public address starting with G. It is safe to share for receiving Pi.
- Unlock With Passphrase: the button for opening the wallet by typing the 24 words.
- Pi Mainnet / Pi Testnet: the network picker at the top left of the wallet.
- Non-custodial wallet: you hold the key, not Pi's servers, so there is nobody who can look it up for you.

### Watch out
- Storage: write it on paper and keep it where nobody else can see it. Never keep it in photos, screenshots, cloud notes, chats or email.
- Typing it: only ever type it into the unlock screen of the official Pi Wallet. In Pi Browser, check that the address is exactly wallet.pinet.com.
- A 2025-06 official post says the real Pi Wallet shows a purple bar with the Pi logo at the top of Pi Browser. A fake site cannot change that part.
- The Core Team never asks for your passphrase. Anyone who asks is a scammer.
- Biometrics only work on that one phone and do not move to a new phone. After switching phones you need the passphrase to get back in.
- If it is lost: the passphrase is made on your phone and never sent to Pi's servers. A lost passphrase means that wallet and the Pi in it cannot be recovered.
- Before migration, a 2023 official video explained that you could redo the wallet steps and confirm a new wallet. The process may have changed, so follow the checklist screen.
- Mainnet use: a 2025-05 announcement said KYC-verified Pioneers (including most with tentative KYC) can activate a Mainnet wallet in the Wallet app.
- The wiki pages date from 2022, so some screen names may be different now.

### Check it with Wallet AI Mate
- Wallet AI Mate only reads public blockchain data. Enter only your wallet address (starting with G), never your passphrase.
- Look up the balance for your address to see whether the wallet is active on Mainnet, and what the balance and minimum reserve are.
- An address that is not activated yet may come back as "no account found".
