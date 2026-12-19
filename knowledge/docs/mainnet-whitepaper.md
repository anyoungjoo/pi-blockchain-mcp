---
id: mainnet-whitepaper
category: roadmap
title_ko: 2021년 12월 메인넷 백서 장
title_en: December 2021 Mainnet whitepaper chapters
tags: 메인넷 백서, mainnet whitepaper, 2021년 12월, 락업 공식, lockup formula, 노드 보상, node reward, 앱 사용 보상, app usage reward, 보안 서클, security circle, 레퍼럴 팀, referral team, KYC 유예기간, grace period, 6개월, 초당 200건, 포트 31400
official: yes
as_of: 2026-12
summary_ko: 2021년 12월 추가된 메인넷 장은 채굴 공식에 락업, 노드, 앱 사용 보상을 더하고, KYC 후 이전, 폐쇄형 및 오픈 네트워크 단계를 설명합니다.
summary_en: The December 2021 Mainnet chapters extend the mining formula with lockup, node and app-usage terms, and explain KYC-gated transfer and the Enclosed and Open Network phases.
source: Pi Cryptocurrency White Paper | https://minepi.com/white-paper/ | 2026-12-19
---

## 한국어
공식 백서 페이지의 두 번째 부분입니다. 2019 원본(whitepaper-overview)과 달라진 점이 중심입니다.

채굴 공식의 변화
- 메인넷 이전: 기본 속도 B에 보안 서클(최대 5명, 가득 채우면 기본 속도 2배)과 레퍼럴 팀(활동 중인 초대 1명당 25% 가산)을 더했습니다.
- 메인넷: 여기에 락업(L), 노드(N), 앱 사용(A), 미래 기여(X)가 추가됩니다. 단순화하면 B x (1 + 보안서클 + 락업) x (1 + 노드 + 레퍼럴 + 앱 + 미래)입니다.
- 락업: 기간 계수 2주 0.1, 6개월 0.5, 1년 1, 3년 2. 락업 비율은 25%에서 최대 200%까지이며 확정 후 되돌릴 수 없습니다. 자세히는 lockups 항목.
- 노드 보상: 가동 시간, 열린 포트(31400~31409), CPU를 최근 기간에 더 비중을 두어 평가합니다. 전날 하루 종일 꺼져 있으면 그날 보상이 없습니다. 네트워크 처리량은 초당 약 200건이며 혼잡하면 최대 2,000건까지 늘릴 수 있다고 합니다. 자세히는 node-rewards.
- 앱 사용 보상: 파이 앱 사용 시간의 최근 평균에 따라 가산하며 로그 함수로 상한을 둡니다. 직전 채굴 세션에도 앱을 썼어야 적용됩니다.

이전과 KYC
- KYC를 통과한 개척자만 잔액을 메인넷으로 옮길 수 있습니다. 새 계정은 30일이 지나야 KYC를 신청할 수 있습니다.
- 백서는 KYC 가능 시점 이후 6개월 롤링 유예기간을 두고, 기간 내 통과하지 못한 잔액은 채굴 보상으로 재배분된다고 설명합니다. 실제 유예 마감일은 별도 공지를 따랐습니다(mainnet-migration 참고).

단계: 2021년 12월 28일 폐쇄형 메인넷 시작, 2022년 3월 새 채굴 공식 적용. 공급 배분은 whitepaper-economics를 보세요.

## English
This is the second part of the official whitepaper page. It focuses on what changed from the 2019 original (see whitepaper-overview).

Mining formula changes
- Pre-Mainnet: base rate B plus a security-circle bonus (up to 5 people, a full circle doubles the base) and a referral-team bonus (25% per actively mining referral).
- Mainnet: adds lockup (L), node (N), app usage (A) and future contributions (X). Simplified: B x (1 + security circle + lockup) x (1 + node + referral + app + future).
- Lockup: duration factors 2 weeks 0.1, 6 months 0.5, 1 year 1, 3 years 2; percentage from 25% up to 200%; irreversible once confirmed. See lockups.
- Node reward: scored on uptime, open ports (31400-31409) and CPU, with recent periods weighted more. A node offline for the whole previous day earns nothing that session. Network throughput is stated as about 200 transactions per second, with room to raise it to 2,000 if congested. See node-rewards.
- App usage reward: a boost based on a recent average of time spent in Pi apps, capped by logarithmic functions. It applies only if apps were also used in the last mining session.

Transfer and KYC
- Only KYC-passed Pioneers can move balances to Mainnet. New accounts must wait 30 days before applying for KYC.
- The paper describes a rolling six-month grace period once KYC is generally available; balances not verified in time are reallocated to mining rewards. Actual deadlines were set by separate announcements (see mainnet-migration).

Phases: Enclosed Mainnet began 28 December 2021 and the new mining formula applied in March 2022. For supply split see whitepaper-economics.
