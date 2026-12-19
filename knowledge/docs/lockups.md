---
id: lockups
category: wallet
title_ko: 락업
title_en: Lockups
tags: lockup, 락업, 잠금, lock up, claimable balance, 해제일, unlock, 락업 비율, 200% 락업, 채굴 속도, 채굴률 부스트, mining boost, 중도 해지, early unlock, 온체인 락업, on-chain lockup
official: yes
as_of: 2026-12
summary_ko: 락업은 Pi를 일정 기간 잠가 두는 대신 채굴 속도를 높이는 자발적 기능입니다. 확정하면 되돌릴 수 없습니다. 공식 백서의 보상 공식은 2주·6개월·1년·3년의 기간 계수를 쓰며, 앱에 표시되는 선택지는 달라질 수 있으니 앱 화면을 확인하세요.
summary_en: A lockup is a voluntary way to lock Pi for a set time in return for a higher mining rate. Once committed it cannot be reversed. The official whitepaper's reward formula uses durations of 2 weeks, 6 months, 1 year and 3 years, but the menu shown in the app can change, so check the app.
source: On-Chain Lockup | https://minepi.com/blog/on-chain-lockup/ | 2024-07-05
source: Pi Lockup Reminder | https://minepi.com/blog/pi-lockup/ | 2025-08-01
source: Mainnet Preparation (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/947617793/Mainnet+Preparation | 2022-04-03
source: Pi Cryptocurrency White Paper | https://minepi.com/white-paper/ | 2026-12-19
---

## 한국어
락업은 내 Pi 일부를 정해진 기간 동안 잠가 두고, 그 대가로 채굴 속도(채굴률)를 높이는 자발적 기능입니다. 락업은 선택 사항입니다.

두 종류
- 이전 전 락업: 채굴 앱 메뉴의 메인넷, "락업 비율 설정"에서 미리 정합니다. 마이그레이션할 때 이전되는 금액에 자동 적용됩니다.
- 이전 후 락업: 메인넷으로 이전을 마친 사람이 파이 지갑의 "락업" 버튼으로 만듭니다. 메인넷 지갑에 이미 있는 Pi를 잠글 수 있고, 이전한 금액의 최대 200%까지 락업하는 옵션이 있다고 공지되었습니다. 앱이나 상거래로 받은 Pi가 많은 사람을 위한 것입니다.

효과와 규칙
- 락업은 만든 다음 채굴 세션부터 개인 채굴 속도에 반영됩니다. 정확한 계산식은 2021년 백서의 보상 방식을 따릅니다.
- 이전 때 락업 비율을 낮추면 그만큼 부스트도 비례해서 줄어듭니다.
- 확정된 락업은 되돌릴 수 없고, 정한 기간이 끝날 때까지 유지됩니다. 공식 자료에서 중도 해지를 허용한다는 내용은 확인되지 않았습니다.

기간과 비율 선택지: 공식 백서(https://minepi.com/white-paper/)의 채굴 보상 공식은 락업 기간 계수로 2주 0.1, 6개월 0.5, 1년 1, 3년 2를 쓰며, 락업 비율은 최대 200%입니다. 다만 앱에 표시되는 정확한 선택지는 달라질 수 있으니 앱 화면의 현재 옵션을 따르세요.

기술 참고: 파이 메인넷은 스텔라 계열이며, 락업된 Pi는 체인에서 해제일이 정해진 "클레이머블 밸런스(claimable balance)"로 나타나는 것으로 알려져 있습니다. 이 부분은 공식 글에서 직접 확인되지 않았습니다.

보안 알림: 락업을 이유로 패스프레이즈를 요구하는 사람은 사기입니다.

## English
A lockup is a voluntary feature. You lock part of your Pi for a set period, and in return your mining rate goes up. It is optional.

Two types
- Pre-migration lockup: set in the mining app under Mainnet, "Configure Lockup Rate". It is applied automatically to the amount that moves at migration.
- Post-migration lockup: created in the Pi Wallet with the "Lockups" button after you have migrated. It locks Pi already on Mainnet, and a 200% option (up to 200% of your migrated amount) was announced, aimed at people who received Pi through apps or commerce.

Effect and rules
- A lockup affects your personal mining rate starting with the next mining session. The exact math follows the rewards mechanism in the 2021 whitepaper.
- If you choose a lower lockup percentage at later transfers, the boost drops proportionally.
- A confirmed lockup cannot be reversed and stays until its duration ends. No official statement says early unlock is allowed.

Duration and percentage menu: the official whitepaper (https://minepi.com/white-paper/) reward formula uses lockup-duration factors of 2 weeks 0.1, 6 months 0.5, 1 year 1 and 3 years 2, with a lockup percentage of up to 200%. The exact menu shown in the app can change, so follow the options shown in the app today.

Technical note: Pi Mainnet is Stellar-based, and locked Pi is understood to appear on chain as a "claimable balance" with an unlock date. This has not been confirmed directly in official posts.

Safety reminder: anyone asking for your passphrase in connection with lockups is a scammer.
