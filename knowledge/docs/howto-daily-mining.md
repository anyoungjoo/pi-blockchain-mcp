---
id: howto-daily-mining
category: mining
title_ko: 사용법: 매일 24시간 채굴 세션 시작하기
title_en: How to: Start your daily 24-hour mining session
tags: 사용법, 방법, how to, 채굴, mining, 채굴 시작, start mining, 채굴하는 법, how to mine, 번개 버튼, lightning button, 24시간, 24 hours, 채굴 세션, mining session, 채굴 알림, notification, reminder, 하루 놓침, 채굴 깜빡, missed day, 채굴 안 됨, 잔액 줄어듦, balance decreased, 라이트 모드, lite mode, 매일 채굴, daily mining, 출석
official: yes
as_of: 2026-12
summary_ko: 홈 화면의 번개 버튼을 누르면 24시간 채굴 세션이 시작되고, 끝나면 다시 눌러야 합니다. 세션이 꺼져 있는 동안은 채굴과 모든 보너스가 멈추므로 매일 알림을 맞춰 두는 것이 좋습니다.
summary_en: Tapping the lightning button on the home screen starts a 24-hour mining session, and you tap it again when it ends. While no session is running, mining and every bonus stop, so a daily reminder helps.
source: Pi FAQs | https://minepi.com/faqs/ | 2026-12-19
source: Pi Mining Page overview (official YouTube) | https://www.youtube.com/watch?v=94WbFeB0Hro | 2022-04-08
source: How do I mine Pi (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/36503583 | 2025-12-10
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
Pi 채굴은 하루에 한 번 번개 버튼을 눌러 24시간짜리 세션을 여는 방식입니다. 시작하는 법과 하루를 놓쳤을 때 어떻게 되는지를 정리했습니다.

### 어디서 여나
- 홈 화면 오른쪽 아이콘 줄의 번개(⚡) 버튼
- Pi Desktop: 왼쪽 사이드바 Pi App → 홈 화면의 같은 번개 버튼
- 진행 상황: 세션을 시작한 뒤 번개 버튼을 다시 누르면 채굴 화면이 열립니다(2022년 공식 영상)

### 따라 하기
1. Pi 앱을 열고 홈 화면의 번개 버튼을 누릅니다.
2. 세션이 시작되면 24시간 동안 채굴이 이어집니다. 공식 FAQ에 따르면 이 버튼을 누를 때 보안 서클 확인도 함께 이뤄집니다. 그동안 앱을 닫아 두어도 괜찮습니다.
3. 홈 화면 맨 위 잔액 숫자가 조금씩 늘어나면 채굴이 진행 중이라는 뜻입니다(위키).
4. 번개 버튼을 다시 누르면 세션이 얼마나 남았는지, 시간당 채굴 속도(π/h)가 얼마인지 볼 수 있습니다.
5. 24시간이 지나 세션이 끝나면 앱을 열어 번개 버튼을 다시 누릅니다.
6. 잊지 않도록 휴대폰 설정에서 Pi 앱 알림을 허용하거나, 매일 같은 시각에 알람을 맞춰 두세요. 공식 FAQ도 알림을 맞춰 두라고 권합니다.
7. 처음 며칠 채굴을 이어 가면 보안 서클 기능이 열립니다(공식 FAQ는 3회와 3일로 다르게 적음) → howto-security-circle-add

### 화면 용어
- 채굴 세션: 번개 버튼을 누른 때부터 24시간
- π/h: 1시간에 쌓이는 Pi 양입니다. 네트워크 전체 기본 속도가 매달 조정되면서 대체로 조금씩 내려갑니다(공식 FAQ) → 읽는 법은 howto-mining-rate-screen
- 파이오니어 100%: 매일 직접 세션을 시작해야 붙는 기본 부스터입니다(2022년 공식 영상).
- 번개 버튼 색: 위키는 채굴 중일 때 초록색이라고 설명하지만, 디자인은 바뀔 수 있습니다.
- 라이트 모드: 위키에 따르면 앱이 잠시 가벼운 모드로 작동할 때, 마지막으로 번개를 누른 시점의 잔액만 보여 주는 상태입니다.

### 주의할 점
- 하루를 놓치면: 세션이 끝난 뒤 다시 누르기 전까지는 채굴도 모든 보너스도 멈춥니다(공식 FAQ). 그 빈 시간만큼은 쌓이지 않습니다.
- 세션은 24시간 단위이므로 매일 비슷한 시각에 누르면 빈 시간을 짧게 줄일 수 있습니다. 출근 전이나 잠들기 전처럼 습관이 된 시간을 정해 두면 편합니다.
- 놓친 날 때문에 이미 모은 잔액이 깎인다는 공식 안내는 없습니다. 언제든 다시 누르면 새 세션이 시작됩니다.
- 추천 팀 보너스는 팀원과 같은 시간에 채굴할 때만 붙고, 보안 서클 보너스도 구성원이 활동 중이어야 합니다. 서로 매일 누르는 것이 함께 도움이 됩니다.
- 세션 도중 로그아웃하면 그 세션에서 쌓인 Pi를 잃을 수 있다고 위키는 설명합니다. 로그아웃은 세션이 끝난 뒤에 하세요.
- 잔액이 잠깐 줄어 보이면 라이트 모드일 수 있습니다. 정상 모드로 돌아오면 다시 맞춰진다고 위키는 설명합니다. 그래도 이상하면 지원 포털에 문의하세요.
- 로그인했더니 잔액이 0이라면 다른 방법으로 들어가 새 계정이 생긴 경우일 수 있습니다 → howto-sign-in-recovery
- 채굴한 Pi는 바로 지갑으로 가지 않습니다. KYC와 메인넷 이전을 거쳐야 합니다 → howto-balance-dashboard, howto-kyc-apply
- 한 사람당 계정 하나, 기기 하나로만 채굴할 수 있습니다(공식 FAQ).
- 공식 FAQ는 채굴이 휴대폰 배터리나 데이터를 일반 앱보다 더 쓰지 않는다고 설명합니다.
- 2026-12 기준이며 휴대폰 앱과 Pi Desktop 화면은 다를 수 있습니다. 공식 영상은 2022년 것이라 지금 화면과 차이가 있을 수 있습니다.
- 채굴 앱은 지갑 패스프레이즈를 묻지 않습니다. 채굴을 핑계로 요구하는 사람은 사기입니다.

## English
Pi mining means opening a 24-hour session by tapping the lightning button once a day. This entry shows how to start it and what happens if you miss a day.

### Where to open it
- The lightning (⚡) button in the icon column on the right of the home screen
- Pi Desktop: Pi App in the left sidebar → the same lightning button on the home screen
- Progress: after a session starts, tapping the lightning button again opens the mining page (official video, 2022)

### Step by step
1. Open the Pi app and tap the lightning button on the home screen.
2. The session runs for 24 hours. The official FAQ says this tap also confirms your Security Circle. You can close the app in the meantime.
3. If the balance at the top of the home screen slowly goes up, you are mining (wiki).
4. Tap the lightning button again to see how much time is left and your hourly rate (π/h).
5. When the 24 hours are up, open the app and tap the button again.
6. To avoid forgetting, allow notifications for the Pi app in your phone settings, or set a daily alarm. The official FAQ also suggests setting a reminder.
7. After your first few sessions the Security Circle unlocks (the FAQ says 3 sessions in one place and 3 days in another) → howto-security-circle-add

### Terms on the screen
- Mining session: the 24 hours after you tap the lightning button
- π/h: Pi added per hour. The network-wide base rate is adjusted monthly and generally drifts down (official FAQ) → see howto-mining-rate-screen
- Pioneer 100%: the basic booster you get only by starting a session yourself each day (official video, 2022).
- Lightning button colour: the wiki says it turns green while you are mining, but the design may change.
- Lite mode: per the wiki, a temporary lighter mode that only shows your balance as of your last tap.

### Watch out
- If you miss a day: from the end of a session until you tap again, mining and all bonuses stop (official FAQ). Nothing builds up during that gap.
- Sessions last 24 hours, so tapping at about the same time each day keeps gaps short. Tie it to a daily habit, such as before work or bed.
- No official note says a missed day cuts what you already mined. Tap again any time to start a new session.
- Referral Team bonuses need team members mining at the same time, and Security Circle bonuses need active members, so tapping daily helps everyone.
- The wiki says signing out mid-session can lose the Pi from that session. Sign out after a session ends.
- If your balance briefly looks lower, it may be lite mode; the wiki says it updates once the app is back to normal. If it does not, contact the Support Portal.
- If you sign in and see a 0 balance, you may have created a new account by using a different sign-in method → howto-sign-in-recovery
- Mined Pi does not go straight to your wallet; KYC and Mainnet migration come first → howto-balance-dashboard, howto-kyc-apply
- One account per person, and mining from one device only (official FAQ).
- The official FAQ says mining uses no more battery or data than ordinary apps.
- This is as of 2026-12. Phone and Pi Desktop screens can differ, and the official video is from 2022.
- The mining app never asks for your wallet passphrase. Anyone who asks for it in the name of mining is a scammer.
