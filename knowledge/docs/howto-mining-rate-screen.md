---
id: howto-mining-rate-screen
category: mining
title_ko: 사용법: 채굴 속도 화면 읽고 속도 올리기
title_en: How to: Read the Mining Rate screen and raise your rate
tags: 사용법, 방법, how to, 채굴 속도, mining rate, 채굴률, 채굴 속도 올리기, 채굴 속도 높이기, increase mining rate, 부스트, boost, 부스터, booster, 보상, rewards, 기본 채굴 속도, base mining rate, 보안 서클, security circle, 락업, lockup, 추천 팀, referral team, 유틸리티 사용 보너스, utility usage bonus, 앱 사용 보상, 노드 보너스, node bonus, π/h, 시간당 채굴량, Increase
official: yes
as_of: 2026-12
summary_ko: 채굴 속도 화면은 총 속도(π/h)를 기본 채굴 속도 × 부스터 × 보상으로 나눠 보여 줍니다. 매일 채굴, 보안 서클 5명, 락업, 추천 팀 동시 채굴, 파이 앱 사용, 노드 운영이 속도를 올리는 방법입니다.
summary_en: The Mining Rate screen breaks your total rate (π/h) into base mining rate × boosters × rewards. Mining daily, a full Security Circle, lockups, Referral Team members mining with you, using Pi apps and running a node are the ways to raise it.
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
source: Pi Mining Page overview (official YouTube) | https://www.youtube.com/watch?v=94WbFeB0Hro | 2022-04-08
source: Pi FAQs | https://minepi.com/faqs/ | 2026-12-19
---

## 한국어
채굴 속도 화면은 내가 1시간에 얼마나 채굴하는지, 그 숫자가 어떻게 만들어지는지 보여 주는 곳입니다. 화면을 읽는 법과 속도를 올리는 실제 방법을 정리했습니다.

### 어디서 여나
- 메뉴(≡) → 채굴 → 채굴 속도
- 세션을 시작한 뒤 홈 화면의 번개 버튼을 다시 누르면 비슷한 구성의 채굴 화면이 열립니다(2022년 공식 영상 기준)
- 홈 화면 락업 부스트 띠의 "Increase" 버튼도 속도와 관련된 바로가기입니다

### 따라 하기
화면 읽기
1. 맨 위의 총 속도(π/h)를 봅니다. 지금 세션에서 1시간에 쌓이는 양입니다.
2. 총 속도는 기본 채굴 속도 × 부스터 × 보상으로 나뉘어 표시됩니다.
3. 부스터 칸에서 파이오니어(100%), 보안 서클, 락업 보상이 각각 몇 %인지 봅니다.
4. 보상 칸에서 파이오니어(1.00), 추천 팀, 유틸리티 사용 보너스, 노드 보너스를 봅니다.
5. 부스터와 보상 칸에는 각각 "Increase" 버튼이 있습니다. 눌렀을 때 어떤 화면이 열리는지는 이번에 확인하지 않았습니다.
속도 올리기
1. 매일 빠짐없이 세션을 시작합니다. 세션이 꺼져 있으면 모든 보너스가 멈춥니다 → howto-daily-mining
2. 실제로 아는 믿을 만한 사람으로 보안 서클 5명을 채웁니다 → howto-security-circle-add
3. 락업을 설정하거나 늘립니다. 이전 전에는 잔액 대시보드의 Configure Lockup Rate(락업 비율 설정), 이전 후에는 지갑의 락업 버튼을 씁니다 → howto-wallet-lockup
4. 추천 팀원에게 알림(핑)을 보내 나와 같은 시간에 채굴하도록 합니다 → howto-referral-team
5. 파이 브라우저에서 앱을 실제로 사용합니다.
6. 컴퓨터가 있다면 Pi Desktop으로 노드를 안정적으로 켜 둡니다 → pi-node, node-rewards 항목

### 화면 용어
- 총 속도(π/h): 아래 세 부분을 곱한 결과로, 세션이 켜져 있을 때만 쌓입니다.
- 기본 채굴 속도: 모두에게 같은 네트워크 전체 값입니다. 2022-03-01부터 공급 한도 공식에 따라 매달 조정되며 대체로 내려갑니다.
- 파이오니어 100%: 매일 직접 세션을 시작해서 받는 기본 부스터입니다.
- 보안 서클: 활동 중인 구성원 1명당 20%씩, 5명이면 100%입니다.
- 락업 보상: 락업 비율이 높고 기간이 길수록 커집니다.
- 파이오니어 1.00: 채굴 중인 사람에게 붙는 기본 보상 배수입니다.
- 추천 팀: 나와 같은 시간에 채굴 중인 팀원 1명당 25%가 붙습니다(공식 FAQ).
- 유틸리티 사용 보너스: 파이 브라우저의 앱을 쓴 만큼 붙습니다.
- 노드 보너스: 내 노드가 얼마나 안정적이고 잘 연결되는지 등에 따라 정해집니다.

### 주의할 점
- 화면은 곱셈 꼴로 보여 주지만 백서는 계산식을 다른 모양으로 적습니다. 자세한 계산은 mining-rate 항목을 보고, 현재 숫자는 앱 화면을 기준으로 하세요.
- 총 속도가 갑자기 줄었다면 추천 팀원이나 서클 구성원이 채굴을 쉬고 있거나, 매달 바뀌는 기본 속도가 내려갔을 수 있습니다. 부스터와 보상 칸을 하나씩 비교해 보세요.
- 보안 서클 보너스는 5명까지만 늘어납니다. 공식 FAQ는 서클 보너스가 추천 팀·노드·앱 사용 보상도 함께 키운다고 설명합니다.
- 락업은 확정하면 되돌릴 수 없고, 새 락업은 다음 채굴 세션부터 반영됩니다. 속도만 보고 꼭 필요한 Pi까지 잠그지 마세요. Wallet AI Mate는 락업을 할지 말지 권하지 않습니다.
- 노드 보너스의 메인넷 지급 규칙과 금액은 공식 글에서 아직 확인되지 않았습니다.
- 2026-12 기준이며 휴대폰 앱과 Pi Desktop 화면은 다를 수 있습니다. 공식 영상은 2022년 것입니다.
- 속도를 올려 주겠다며 Pi를 보내라거나 패스프레이즈를 요구하는 사람은 사기입니다.

## English
The Mining Rate screen shows how much you mine per hour and how that number is built. Here is how to read it, and the practical ways to raise it.

### Where to open it
- Menu (≡) → Mining → Mining Rate
- After starting a session, tapping the lightning button on the home screen again opens a mining page with a similar breakdown (official video, 2022)
- The "Increase" button on the home screen's lockup boost strip is also a rate-related shortcut

### Step by step
Reading the screen
1. The total rate (π/h) at the top is what you gain per hour in the current session.
2. It is broken down as base mining rate × boosters × rewards.
3. In the boosters part, check the % for Pioneer (100%), Security Circle and Lockup reward.
4. In the rewards part, check Pioneer (1.00), Referral Team, Utility usage bonus and Node bonus.
5. Both parts have an "Increase" button. Where it leads was not checked for this entry.
Raising your rate
1. Start a session every day. With no session running, all bonuses stop → howto-daily-mining
2. Fill your Security Circle with 5 people you actually know and trust → howto-security-circle-add
3. Set or raise a lockup: Configure Lockup Rate in the Balance Dashboard before migration, or the Lockup button in the wallet afterwards → howto-wallet-lockup
4. Ping your Referral Team so members mine at the same time as you → howto-referral-team
5. Actually use apps in the Pi Browser.
6. If you have a computer, keep a node running reliably with Pi Desktop → see pi-node, node-rewards

### Terms on the screen
- Total rate (π/h): the three parts below multiplied together; it only builds up while a session is running.
- Base mining rate: one network-wide value. Since 2022-03-01 it is adjusted monthly by a supply formula and generally goes down.
- Pioneer 100%: the basic booster for starting your session yourself each day.
- Security Circle: 20% per active member, 100% with five.
- Lockup reward: bigger with a higher lockup percentage and a longer period.
- Pioneer 1.00: the basic reward multiplier for someone who is mining.
- Referral Team: 25% for each member mining at the same time as you (official FAQ).
- Utility usage bonus: grows with your use of apps in the Pi Browser.
- Node bonus: based on how reliable and reachable your node is, among other things.

### Watch out
- The screen shows a product, but the whitepaper writes the formula in a different form. See mining-rate for the maths, and trust the app for current numbers.
- If your total rate suddenly drops, team or circle members may have stopped mining, or the monthly base rate may have gone down. Compare the boosters and rewards one by one.
- The Security Circle bonus stops growing at five members. The FAQ says it also lifts Referral Team, node and app-usage rewards.
- A confirmed lockup cannot be undone, and a new lockup counts from your next mining session. Don't lock Pi you may need just for a higher rate. Wallet AI Mate does not recommend whether to lock up.
- Mainnet payout rules and amounts for the node bonus are not confirmed in official posts yet.
- As of 2026-12; phone and Pi Desktop screens can differ, and the official video is from 2022.
- Anyone who asks you to send Pi or share your passphrase to boost your rate is a scammer.
