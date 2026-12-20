---
id: howto-protect-account
category: safety
title_ko: 사용법: 계정과 지갑 보호하기
title_en: How to: Protect your account and wallet
tags: 사용법, 방법, how to, 계정 보호, 계정을 보호하세요, protect account, 계정 보안, account security, 신뢰 이메일, trusted email, 2단계 인증, 2FA, 전화번호 인증, phone verification, 비밀번호 재설정, reset password, 해킹, hacked, 개인 키, private key, 패스프레이즈, passphrase, 가짜 지갑, fake wallet, 피싱, phishing, 공식 채널, DM 사기
official: yes
as_of: 2026-12
summary_ko: 메인넷 체크리스트의 "계정을 보호하세요" 단계와 평소 보안 습관을 정리했습니다. 직접 쓰는 이메일과 전화번호를 앱 안내대로 등록·인증하고, 로그인 정보와 패스프레이즈·개인 키는 누구와도 공유하지 말며, 지갑은 wallet.pinet.com에서만 여세요.
summary_en: Covers the account protection step ("계정을 보호하세요") of the Mainnet Checklist and everyday safety habits. Register and verify an email and phone number you really use as the app asks, never share your login details, passphrase or private key, and open the wallet only at wallet.pinet.com.
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
source: Account Safety | https://minepi.com/blog/pi-account-safety/ | 2022-04-29
source: Account Settings (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/27066411 | 2022-04-03
source: Grace Period Extension February 28 | https://minepi.com/blog/grace-period-extension-feb-28/ | 2025-01-30
source: KYC Name Mismatch and Small Typo Phone Number Change | https://minepi.com/blog/kyc-name-mismatch-and-phone-number-typo/ | 2025-01-31
source: Two-Factor Authentication | https://minepi.com/blog/two-factor-authentication/ | 2025-03-19
source: Update On Mainnet Migration and Account Verification | https://minepi.com/blog/update-on-mainnet-migration-and-account-verification/ | 2025-03-28
source: Pi Wallet Safety | https://minepi.com/blog/pi-wallet-safety/ | 2025-06-05
source: Pi Safety Center | https://minepi.com/safety/ | 2026-12-20
---

## 한국어
메인넷 체크리스트의 "계정을 보호하세요" 단계를 어떻게 다루면 되는지, 그리고 평소 계정과 지갑을 지키는 기본 습관을 정리했습니다.

### 어디서 여나
- 체크리스트 단계: 메뉴(≡) → Mining(채굴) → 메인넷 체크리스트 → "계정을 보호하세요"
- 계정 정보: 메뉴(≡) 맨 위의 프로필
- 지갑 보안: 파이 지갑 오른쪽 위 톱니바퀴(지갑 설정)
- 2026-12 Pi Desktop 0.6.3 기준이며 휴대폰 앱은 다르게 보일 수 있습니다.

### 따라 하기
1. 체크리스트에서 "계정을 보호하세요"를 열고 앱이 요구하는 작업을 끝까지 마칩니다. 2025-01 공지도 체크리스트가 요구하는 대로 계정을 보호하라고 했습니다. 이 단계의 안쪽 화면은 이번에 확인하지 않았고, 계정마다 요구가 다를 수 있습니다.
2. 신뢰 이메일: 내가 직접 쓰고 언제든 열 수 있는 이메일을 등록합니다. 2025-03 공지에 따르면 등록할 때 라이브니스 확인을 거치고, 이 이메일은 지갑 2단계 인증(2FA)과 계정 복구에 쓰입니다. 가족과 함께 쓰거나 열 수 없는 주소를 넣으면 나중에 인증에 실패할 수 있습니다.
3. 전화번호: 2025-01 공지는 번호 인증이 KYC 완전 통과와 이전에 필요하다고 했습니다. 아직 인증하지 않은 번호의 작은 오타는, 대상자라면 프로필 설정에서 최대 2자리까지 고칠 수 있습니다. 2025-03 공지는 문자 인증이 지역마다 불안정해 이메일 기반 2FA로 옮겨 가는 중이고, 일부는 추가 문자 인증이나 라이브니스가 필요할 수 있다고 했습니다.
4. 로그인 수단 지키기: 비밀번호와 로그인에 쓰는 전화번호·이메일 계정을 남과 공유하지 마세요. 2022 공식 글은 노드 호스팅이나 VPN 같은 외부 서비스에 파이 로그인 정보를 주면 이름 변경 신청, Pi를 받을 지갑 주소 변경, 보안 서클 변경까지 당할 수 있다고 경고했습니다.
5. 이상한 일이 생기면: 2022 공식 글은 프로필 화면에서 수상한 활동을 신고하고, 등록된 전화번호로 비밀번호를 재설정하라고 했습니다. 재설정하면 다른 기기의 로그인도 풀립니다. 메뉴 이름은 그 뒤 바뀌었을 수 있습니다.
6. 패스프레이즈와 개인 키: 지갑 설정의 "내 개인 키 보기"는 나만 봐야 하는 정보입니다. 화면을 남에게 보여 주거나 찍어 보내지 마세요. 패스프레이즈는 파이 브라우저에서 연 공식 파이 지갑(wallet.pinet.com)의 잠금 해제 화면에만 입력합니다(2025-06). 보관 방법은 "패스프레이즈 보안" 항목을 보세요.

### 주의할 점
- 코어팀은 비밀번호, 패스프레이즈, 인증 코드를 절대 묻지 않고, 개인에게 전화하지도 않습니다(2025-06).
- 진짜 파이 지갑은 파이 브라우저 위쪽 바가 보라색이고, 코어팀 앱 표시가 붙은 파이 로고가 보입니다. 주소가 wallet.pinet.com과 글자 하나까지 같은지 확인하세요(2025-06).
- 2FA 이메일은 공식 도메인에서만 옵니다. 안전 센터에 적힌 도메인은 pi.email(이메일 인증), picoreteam.org, minepi.com(지원)입니다.
- 채굴한 Pi는 앱 안에서만 이전됩니다. 다른 사이트에서 Pi를 받아 가라고 하면 가짜입니다(2022).
- 커뮤니티 위키(모더레이터 작성, 공식 입장 아님, 2022)에 따르면 지원팀은 이메일 요청으로 이름·전화번호·비밀번호를 바꿔 주지 않습니다. 진짜 주인인지 확인할 수 없기 때문입니다. 대신 바꿔 주겠다는 사람은 의심하세요.
- SNS 광고, 가짜 사이트, 낯선 DM을 조심하세요. 안전 센터의 공식 채널 목록에 없으면 공식이 아닙니다. 관련 항목: "파이 공식 채널과 가짜 구별법", "파이 사기 유형과 예방".

### Wallet AI Mate로 확인하기
- Wallet AI Mate에서 지갑 주소로 입출금 기록이나 전체 활동을 조회하면 내가 하지 않은 전송이 있는지 살펴볼 수 있습니다.
- Wallet AI Mate는 공개된 블록체인 정보만 읽고 지갑 주소만 씁니다. 패스프레이즈나 개인 키를 묻는 화면이 나오면 가짜입니다.

## English
How to handle the account protection step of the Mainnet Checklist, plus basic habits that keep your account and wallet safe.

### Where to open it
- Checklist step: Menu (≡) → Mining → Mainnet Checklist → the account protection step ("계정을 보호하세요")
- Account details: your profile at the top of the menu (≡)
- Wallet security: the gear (wallet settings) at the top right of the Pi Wallet
- As of 2026-12. Names were seen on a Korean-language screen in Pi Desktop 0.6.3, so English labels and the phone app may differ.

### Step by step
1. Open the account protection step in the checklist and finish whatever the app asks. A 2025-01 post also said to secure your account as the checklist requires. The step's inner screens were not checked, and requirements may differ by account.
2. Trusted email: add an email you use and can always open. Per a 2025-03 post, adding it involves a liveness check, and it is used for wallet two-factor authentication (2FA) and account recovery. A shared or unreachable address can make later checks fail.
3. Phone number: a 2025-01 post said phone verification is needed to fully pass KYC and migrate. If eligible, you can fix a small typo of up to 2 digits in an unverified number in profile settings. A 2025-03 post said Pi is moving from unreliable SMS to email-based 2FA, and some people may need extra SMS or liveness checks.
4. Guard your sign-in: never share your password or the phone and email accounts you sign in with. A 2022 post warned that outside services, such as node hosting or VPNs, given your Pi login could request name changes, change the wallet that receives your Pi, or change your Security Circle.
5. If something looks wrong: the 2022 post said to report suspicious activity from your profile page and reset your password using your registered phone, which also signs out other devices. Menu names may have changed.
6. Passphrase and private key: the private-key option in wallet settings (내 개인 키 보기) is for your eyes only. Never show or screenshot it for anyone. Type your passphrase only on the official Pi Wallet unlock screen (wallet.pinet.com in Pi Browser, 2025-06). See "Passphrase security".

### Watch out
- The Core Team never asks for passwords, passphrases or verification codes, and never calls you (2025-06).
- The real Pi Wallet shows a purple bar in Pi Browser with a Pi logo marked as a Core Team app. Check the address is exactly wallet.pinet.com (2025-06).
- 2FA emails come only from official domains. The Safety Center lists pi.email (verification), picoreteam.org and minepi.com (support).
- Mined Pi moves only inside the app. A site telling you to claim Pi elsewhere is fake (2022).
- The Community Wiki (written by moderators, not an official statement, 2022) says support does not change names, phone numbers or passwords by email, as it cannot verify the owner. Distrust anyone offering to.
- Beware of ads, fake sites and DMs. If a channel is not on the Safety Center list, it is not official. See "Official Pi channels and spotting fakes" and "Common Pi scams and safety".

### Check it with Wallet AI Mate
- Look up your wallet address in Wallet AI Mate and check payments or account activity for transfers you did not make.
- Wallet AI Mate only reads public blockchain data and uses your address. Any screen asking for a passphrase or private key is fake.
