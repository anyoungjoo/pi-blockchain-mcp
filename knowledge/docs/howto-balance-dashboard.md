---
id: howto-balance-dashboard
category: kyc-mainnet
title_ko: 사용법: 잔액 대시보드 읽는 법
title_en: How to: Read the Balance Dashboard
tags: 사용법, 방법, how to, 잔액 대시보드, balance dashboard, 메인넷 잔액 미리보기, 미검증 잔액, unverified balance, 전송 가능 잔액, 이전 가능 잔액, transferable balance, 마이그레이션, migration, 팀 보기, 체크리스트 보기, 지갑 보기, 락업 비율 설정, configure lockup rate, 전송 가능 잔액 늘리기, 모바일 잔액, mobile balance, 잔액이 안 옮겨져요, 팀원 KYC, 메인넷 대시보드
official: yes
as_of: 2026-12
summary_ko: 채굴 앱의 잔액 대시보드는 내 Pi가 미검증, 전송 가능, 메인넷 이전 완료 중 어디에 있는지 나눠 보여 줍니다. 미검증 잔액은 대개 나나 팀원의 KYC가 끝나지 않아 아직 옮길 수 없는 몫이고, 전송 가능 잔액은 추정치입니다.
summary_en: The Balance Dashboard in the mining app splits your Pi into unverified, transferable and already migrated to Mainnet. Unverified Pi usually cannot move yet because you or your team members have not finished KYC, and the transferable figure is only an estimate.
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
source: Pi FAQs | https://minepi.com/faqs/ | 2026-12-20
source: Second Migrations | https://minepi.com/blog/second-migrations/ | 2026-03-26
source: Mainnet Migration Upgrade | https://minepi.com/blog/mainnet-migration-upgrade/ | 2024-05-17
source: Mainnet Migrations Roadmap & Tokenomics | https://minepi.com/blog/mainnet-migrations-roadmap-and-tokenomics/ | 2025-04-18
source: Two-Factor Authentication | https://minepi.com/blog/two-factor-authentication/ | 2025-03-19
---

## 한국어
잔액 대시보드는 채굴 앱에 쌓인 Pi가 지금 어느 단계에 있는지, 즉 아직 검증 전인지, 옮길 수 있는지, 이미 메인넷으로 갔는지를 나눠서 보여 주는 화면입니다.

### 어디서 여나
- 메뉴(≡) → Mining(채굴) 묶음 → 잔액 대시보드
- 화면 제목은 "메인넷 π 잔액 미리보기"입니다.
- 2026-12 기준 Pi Desktop 0.6.3에서 확인한 이름과 위치입니다. 휴대폰 앱은 조금 다르게 보일 수 있습니다.
- 2024-05 공지에서는 이 영역을 "메인넷 대시보드"라고 불렀습니다.

### 따라 하기
1. 화면을 열면 맨 위에 색 막대가 있고, 그 아래에 잔액이 세 줄로 나뉘어 있습니다.
2. 첫 줄 Unverified Balance(미검증 잔액)는 아직 메인넷으로 옮길 수 없는 몫입니다. 옆에 "팀 보기" 버튼이 있습니다.
3. 둘째 줄 Transferable Balance(전송 가능 잔액)는 검증을 거쳐 옮길 수 있게 된 몫입니다. 옆에 "체크리스트 보기" 버튼이 있는데, 이전하려면 메인넷 체크리스트를 먼저 끝내야 하기 때문입니다.
4. 셋째 줄 "메인넷으로 마이그레이션"은 이미 메인넷 지갑으로 옮겨진 몫입니다. 옆에 "지갑 보기" 버튼이 있고, 실제 이전 기록은 파이 지갑의 "마이그레이션" 탭에서 볼 수 있습니다.
5. 그 아래로 Mainnet Checklist, Configure Lockup Rate(락업 비율 설정), "전송 가능 잔액 늘리기", "새로운 백서 챕터"가 이어집니다.
6. 락업 비율 설정에서는 다음 이전 때 자동으로 적용될 락업 비율과 기간을 미리 고릅니다. 확정한 락업은 되돌릴 수 없으니 천천히 정하세요. 지갑의 "락업 생성"은 지갑에 이미 있는 Pi를 잠그는 별도 기능이라 이 설정을 바꾸지 않는다고 화면에 적혀 있습니다.
7. "전송 가능 잔액 늘리기"의 안쪽 화면은 이번 확인에서 열어 보지 않았습니다. 공식 FAQ에 따르면 전송 가능 잔액은 보안 서클 구성원이, 이후 단계에서는 추천 팀 구성원이 KYC를 통과할수록 늘어납니다.

### 화면 용어
- 미검증 잔액: 채굴은 했지만 아직 검증되지 않은 Pi입니다. 내 KYC가 끝나지 않았거나, 보너스를 만들어 준 팀원(보안 서클·추천 팀)이 KYC를 마치지 않았으면 그 몫이 여기에 남습니다.
- 전송 가능 잔액: 앱에 보이는 숫자는 계산 부담을 줄이려고 낮춰 잡은 추정치입니다. 실제 이전액은 지난 채굴 기록을 꼼꼼히 다시 계산해 정하므로 다를 수 있습니다(2025-04 공지).
- 두 번째 이전: 첫 이전을 마친 사람이 그 뒤 생긴 전송 가능 잔액을 옮기는 단계입니다. KYC를 모두 통과한 추천 팀원 몫의 보너스가 여기에 들어갑니다(2026-03 공지).

### 주의할 점
- 미검증 잔액이 크다고 해서 사라진 것은 아닙니다. 팀원이 KYC를 마치면 옮길 수 있는 몫이 늘 수 있으니 팀원에게 KYC를 권해 보세요.
- 2026-03 공지 기준, 첫 번째든 두 번째든 이전 전에 체크리스트 3단계에서 지갑 2단계 인증(2FA)을 마쳐야 합니다.
- 2025-03 공지에 따르면 2FA를 하지 않아 이전이 채굴 앱으로 되돌아온 경우 그 Pi가 미검증 잔액으로 보일 수 있지만, 다음 이전 때 받을 양이 줄지는 않는다고 했습니다.
- 2024-05 공지는 체크리스트를 마친 사람에게 이전 상태를 확인해 보라고 했고, 꾸준히 채굴하면 대기열에서 더 빨리 처리될 수 있다고 했습니다.
- Pi Desktop의 지갑 도움말(?)에는 정확한 잔액은 휴대폰에서 확인하라는 안내가 나옵니다.
- 잔액이나 이전을 핑계로 패스프레이즈를 묻는 사람은 사기입니다. 코어팀은 절대 묻지 않습니다.

### Wallet AI Mate로 확인하기
- 이전이 끝난 뒤 Wallet AI Mate에서 지갑 주소를 넣고 계정을 조회하면 잔액과 사용 가능 금액을 볼 수 있습니다.
- '락업'을 조회하면 잠긴 Pi와 해제일, 지금 받을 수 있는 락업이 보입니다.
- 이전 전의 미검증·전송 가능 잔액은 채굴 앱 안의 숫자라서 블록체인 조회에는 나오지 않습니다.
- Wallet AI Mate는 공개된 블록체인 정보만 읽습니다. 지갑 주소만 있으면 되고 패스프레이즈는 필요 없습니다.

## English
The Balance Dashboard shows which stage your mined Pi is in: not yet verified, ready to move, or already on Mainnet.

### Where to open it
- Menu (≡) → Mining section → Balance Dashboard
- The screen is titled as a preview of your Mainnet Pi balance.
- As of 2026-12. Names were seen on a Korean-language screen in Pi Desktop 0.6.3, so English labels and the phone app may differ.
- A 2024-05 post called this area the "Mainnet dashboard".

### Step by step
1. At the top there is a coloured bar, and below it your balance is split into three rows.
2. Row 1, Unverified Balance, is Pi that cannot move to Mainnet yet. Its button is for viewing your team.
3. Row 2, Transferable Balance, is Pi that has been verified and can move. Its button points to the checklist, because you must finish the Mainnet Checklist before you can migrate.
4. Row 3, migrated to Mainnet, is Pi already in your Mainnet wallet. Its button points to the wallet, and the wallet's Migration tab lists the actual migration records.
5. Below come Mainnet Checklist, Configure Lockup Rate, an item for increasing your transferable balance, and a new whitepaper chapter.
6. Configure Lockup Rate pre-selects the lockup percentage and duration applied automatically at your next migration. A confirmed lockup cannot be reversed, so decide slowly. Creating a lockup in the wallet is a separate feature for Pi already in the wallet, and its screen says it does not change this setting.
7. That item's screen was not opened in this check. According to Pi's FAQ, more of your balance becomes transferable when people in your Security Circle complete KYC, and later also when your Referral Team members do.

### Terms on the screen
- Unverified Balance: mined but not yet verified. If you have not passed KYC, or the team members behind your bonuses (Security Circle, Referral Team) have not, that share stays here.
- Transferable Balance: the app figure is a cautious estimate made to save computing time. The real amount is worked out in detail from your mining history, so it can differ (2025-04 post).
- Second migration: for people who migrated once, it moves the balance that became transferable later, including bonuses from Referral Team members who fully passed KYC (2026-03 post).

### Watch out
- A large unverified balance is not lost. It can become transferable when team members finish KYC, so encourage them.
- As of 2026-03, both first and second migrations need wallet two-factor authentication (2FA) at Step 3 of the Mainnet Checklist.
- A 2025-03 post said that if a migration was returned to the app because 2FA was missing, the Pi could show as unverified, but the next migration would not be smaller.
- A 2024-05 post asked people who finished the checklist to check their migration status and said active miners may move faster in the queue.
- In Pi Desktop, the wallet help (?) says to check your exact balance on your phone.
- Anyone asking for your passphrase about balances or migration is a scammer. The Core Team never asks for it.

### Check it with Wallet AI Mate
- After migration, enter your wallet address in Wallet AI Mate and look up the account to see your balance and available amount.
- Look up lockups to see locked Pi, unlock dates and lockups you can claim now.
- Unverified and transferable balances before migration live inside the mining app, so they do not appear on the blockchain.
- Wallet AI Mate only reads public blockchain data. It needs your wallet address, never your passphrase.
