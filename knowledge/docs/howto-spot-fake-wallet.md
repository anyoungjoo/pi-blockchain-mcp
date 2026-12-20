---
id: howto-spot-fake-wallet
category: safety
title_ko: 사용법: 패스프레이즈 입력 전에 가짜 지갑 가려내기
title_en: How to: Spot a fake Pi Wallet before typing your passphrase
tags: 사용법, 방법, how to, 가짜 지갑, fake wallet, 가짜 사이트, fake site, 피싱, phishing, 패스프레이즈, passphrase, 24단어, 24 words, wallet.pinet.com, 공식 주소, official address, 보라색 막대, purple bar, 코어팀 앱 표시, Core Team app, 사칭, impersonation, 공식 이메일, official email, pi.email, 유출, leaked, 이미 입력했어요, already typed, 복구 사기, recovery scam, 신고, report, 지원 포털, support
official: yes
as_of: 2026-12
summary_ko: 패스프레이즈를 넣기 전에 파이 브라우저 안인지, 주소가 정확히 wallet.pinet.com인지, 보라색 막대와 코어팀 앱 로고가 있는지, 지갑 잠금 해제 말고 다른 이유로 묻지 않는지 차례로 확인하세요. 이미 다른 곳에 넣었다면 공식 지원 포털에 알리고, "복구해 주겠다"는 제안은 믿지 마세요.
summary_en: Before typing your passphrase, check that you are in Pi Browser, the address is exactly wallet.pinet.com, the purple bar and Core Team app logo are there, and it is asked only to unlock the wallet. If you already typed it elsewhere, tell the official support portal and ignore anyone offering "recovery".
source: Pi Safety Center | https://minepi.com/safety/ | 2026-12-20
source: Pi Support and FAQ | https://minepi.com/support/ | 2026-12-20
source: Pi Wallet Safety | https://minepi.com/blog/pi-wallet-safety/ | 2025-06-05
source: Pi Browser Update | https://minepi.com/blog/pi-browser-update/ | 2024-02-22
source: Account Safety | https://minepi.com/blog/pi-account-safety/ | 2022-04-29
source: Two-Factor Authentication | https://minepi.com/blog/two-factor-authentication/ | 2025-03-19
source: Beware of Scams (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/371326977 | 2022-04-03
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
24단어 패스프레이즈를 넣기 직전에 지금 화면이 진짜 파이 지갑인지 확인하는 순서입니다. 이미 다른 곳에 넣었을 때 할 일도 함께 적었습니다.

### 어디서 여나
- 진짜 지갑: 휴대폰은 파이 브라우저 → 지갑(wallet.pinet.com)
- Pi 앱·Pi Desktop: 메뉴(≡) → 파이 생태계 → 지갑, 또는 파이 유틸리티 → Wallet
- 공식 주소 목록: 파이 안전 센터(minepi.com/safety)
- 2026-12 기준, 메뉴 이름은 Pi Desktop 0.6.3에서 확인했습니다. 휴대폰은 다르게 보일 수 있습니다.

### 따라 하기
넣기 전 점검
1. 어떻게 들어왔는지 떠올립니다. 링크, 광고, DM, 이메일로 열린 화면이면 닫고 파이 브라우저에서 지갑을 직접 엽니다. 2025-06 공식 글은 SNS의 가짜 사이트, 광고, 이메일을 특히 조심하라고 했습니다.
2. 파이 브라우저 안인지 봅니다. 같은 글은 파이 브라우저에서 주소가 정확히 wallet.pinet.com일 때만 넣으라고 합니다. 크롬, 사파리, 메신저 안에 뜬 "파이 지갑"은 해당하지 않습니다.
3. 주소를 한 글자씩 읽습니다. 철자가 하나 다르거나, 앞뒤에 글자가 붙었거나, 끝이 다르면 가짜입니다.
4. 위쪽 막대가 보라색이고 코어팀 앱 표시가 붙은 파이 로고가 있는지 봅니다(2025-06). 이 부분은 브라우저가 그려서 가짜 사이트가 바꿀 수 없다고 2024-02 글이 설명합니다.
5. 왜 묻는지 봅니다. 진짜 지갑은 잠긴 지갑을 열 때("Unlock With Passphrase")만 묻습니다. 에어드롭, 지갑 인증, Pi 받기, 이전 문제 해결을 이유로 묻는 화면은 의심하세요. 2022 공식 글은 채굴한 Pi를 앱 밖에서 받으라는 사이트는 가짜라고 했습니다.
6. 하나라도 어긋나면 넣지 말고 닫습니다.
이미 다른 곳에 넣었다면
7. 공식 자료는 패스프레이즈가 넘어가면 되돌릴 수 없는 거래가 생길 수 있다고만 경고합니다. 이번에 읽은 공식 글에는 유출 뒤의 단계별 대처법이 없었습니다.
8. 바로 공식 지원 포털(minepi.com/support)에 알립니다. 커뮤니티 위키(모더레이터 작성, 공식 입장 아님, 2022)는 사기 신고 양식에 증거를 붙여 보내라고 안내합니다. 패스프레이즈 자체는 지원팀에도 보내지 마세요.
9. 로그인 비밀번호도 넣었다면, 2022 공식 글대로 등록된 전화번호로 비밀번호를 재설정합니다. 다른 기기의 로그인도 풀립니다.
10. 아직 메인넷 이전 전이라면, 2025-03 공지는 2FA 지갑 확인 화면에서 이전받을 지갑을 새로 만들어 바꿀 수도 있다고 했습니다. 내 경우에 맞는지는 지원팀에 물어보세요.
11. 새 지갑으로 Pi를 옮기는 것이 안전한 해결책인지는 공식 자료로 확인하지 못했습니다. 지원팀 안내를 따르세요.

### 화면 용어
- wallet.pinet.com: 안전 센터가 패스프레이즈를 넣어도 되는 유일한 앱으로 적은 공식 지갑 주소입니다.
- Unlock With Passphrase: 잠긴 지갑을 24단어로 여는 버튼입니다.
- 내 개인 키 보기: 지갑 설정 안의 비밀 정보입니다. 누구에게도 보여 주면 안 됩니다.

### 주의할 점
- "Pi를 되찾아 주겠다"는 복구 제안은 믿지 마세요. 블록체인 거래는 되돌릴 수 없고, 코어팀은 개인에게 전화하지 않으며, 안전 센터 목록에 없는 곳은 공식이 아닙니다.
- 코어팀은 비밀번호, 패스프레이즈, 인증 코드를 묻지 않습니다(2025-06). 공식 이메일 도메인은 pi.email, picoreteam.org, minepi.com입니다.
- 파이는 패스프레이즈 사본을 갖고 있지 않습니다(공식 FAQ, 2022 글). "확인해야 하니 알려 달라"는 말은 거짓입니다.
- Pi Desktop 지갑은 지문·얼굴 잠금 해제가 없어 24단어를 직접 넣습니다. 이때도 메뉴에서 연 지갑에만 넣으세요.
- 관련 항목: passphrase-security, scams, official-channels, howto-protect-account, howto-pi-browser

### Wallet AI Mate로 확인하기
- 지갑 주소로 '전체 활동'이나 '입출금 기록'을 조회하면 내가 하지 않은 전송이 있는지 볼 수 있습니다.
- Wallet AI Mate는 공개 블록체인 정보만 읽고 지갑 주소만 씁니다. 패스프레이즈를 묻는 Wallet AI Mate 화면은 가짜입니다.

## English
How to check that a screen is the real Pi Wallet before typing your 24-word passphrase, and what to do if you already typed it elsewhere.

### Where to open it
- Real wallet on a phone: Pi Browser → Wallet (wallet.pinet.com)
- Pi app or Pi Desktop: Menu (≡) → Pi Ecosystem → Wallet, or Pi Utilities → Wallet
- Official address list: the Pi Safety Center (minepi.com/safety)
- As of 2026-12. Menu names were checked in Pi Desktop 0.6.3; the phone app may look different.

### Step by step
Before you type
1. If a link, ad, DM or email opened this screen, close it and open the wallet yourself in Pi Browser. A 2025-06 official post warns about fake sites, ads and emails.
2. Make sure you are in Pi Browser. The same post says to type it only at exactly wallet.pinet.com in Pi Browser, not in a "Pi Wallet" inside Chrome, Safari or a messenger.
3. Read the address letter by letter. One changed letter, extra characters or a different ending means it is fake.
4. Look for the purple bar and the Pi logo marked as a Core Team app (2025-06). A 2024-02 post says fake sites cannot change this browser-drawn part.
5. Ask why it wants it. The real wallet asks only to unlock itself ("Unlock With Passphrase"). Distrust screens that ask for airdrops, "verification", claiming Pi or fixing migration. A 2022 official post said sites offering mined Pi outside the app are fake.
6. If anything is off, close the page without typing.
If you already typed it elsewhere
7. Official sources warn that a leaked passphrase can lead to irreversible transactions, but the posts read here give no after-leak plan.
8. Tell the official support portal (minepi.com/support). The Community Wiki (written by moderators, not an official statement, 2022) says to send evidence through the scam report form. Never send the passphrase itself, even to support.
9. If you also gave away your login password, reset it with your registered phone (2022 official post). This signs out other devices.
10. If you have not migrated yet, a 2025-03 post says the 2FA wallet confirmation screen lets you switch the migration wallet to a newly created one. Ask support if this fits your case.
11. Whether moving Pi to a new wallet is a safe fix was not confirmed in official sources. Follow support.

### Terms on the screen
- wallet.pinet.com: the official wallet address, which the Safety Center names as the only app for your passphrase.
- Unlock With Passphrase: the button that opens a locked wallet with your 24 words.
- Private key option (내 개인 키 보기): secret data in wallet settings. Never show it to anyone.

### Watch out
- Ignore "recovery" offers. Blockchain transactions cannot be undone, the Core Team does not phone people, and anything not on the Safety Center list is not official.
- The Core Team never asks for passwords, passphrases or verification codes (2025-06). Official email domains are pi.email, picoreteam.org and minepi.com.
- Pi keeps no copy of your passphrase (official FAQ, 2022 post), so "we need it to check" is a lie.
- Pi Desktop has no fingerprint or face unlock, so you type the 24 words there, but only in the wallet opened from its menu.
- Related: passphrase-security, scams, official-channels, howto-protect-account, howto-pi-browser

### Check it with Wallet AI Mate
- Look up "account activity" or "payments" for your address to spot transfers you did not make.
- Wallet AI Mate only reads public blockchain data and uses just your address. Any Wallet AI Mate screen asking for a passphrase is fake.
