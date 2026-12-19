---
id: mining-rate
category: mining
title_ko: 채굴 속도 계산
title_en: How the mining rate is calculated
tags: mining rate, 채굴 속도, 채굴률, base rate, 기본 채굴률, base mining rate, 기본 채굴 속도, boost, 부스트, lockup reward, 락업 보상, halving, 반감기, 월별 감소, 파이 채굴량, 시간당
official: yes
as_of: 2026-12
summary_ko: 총 채굴 속도는 시스템 전체 기본 속도(B)에 락업, 시큐리티 서클, 추천 팀, 노드, 앱 사용 보상이 더해져 정해집니다. 기본 속도는 매달 1일 공급 한도와 활동량을 바탕으로 다시 계산되며 대체로 낮아집니다.
summary_en: Your total rate is the systemwide base rate (B) plus lockup, Security Circle, referral, node and app-usage rewards. B is recalculated on the first of each month from a supply limit and network activity, and generally trends downward.
source: Pi Cryptocurrency White Paper | https://minepi.com/white-paper/ | 2026-12-19
source: Why was the mining rate higher in the past | https://minepi.com/faqs/why-was-the-mining-rate-higher-in-the-past/ | 2026-12-19
source: Mainnet migrations roadmap and tokenomics | https://minepi.com/blog/mainnet-migrations-roadmap-and-tokenomics/ | 2025-04-17
source: New Pi Wallet On-Chain Lockup | https://minepi.com/blog/on-chain-lockup/ | 2024-07-05
source: KYC Validator Rewards | https://minepi.com/blog/kyc-validator-rewards/ | 2026-04-03
---

## 한국어
공식 백서(2026-12 확인)에 따르면 메인넷 단계의 총 채굴 속도(M)는 다음을 모두 합친 값입니다.
- 개인 기본 속도(I): 시스템 전체 기본 속도(B)에 락업 보상과 시큐리티 서클 보상을 더한 값
- 시큐리티 서클 보상: 유효한 연결 1명당 B의 20%, 최대 5명
- 추천 팀 보상: 동시에 채굴 중인 팀원 1명당 개인 기본 속도의 25%
- 노드 보상: 노드 가동 시간, 열린 포트, CPU 기여도 등을 반영
- 앱 사용 보상: 파이 앱 사용 시간에 따라 늘지만 로그 형태라 증가폭이 점점 줄어듦
- 미래 보상(X): 아직 정의되지 않음

락업 보상은 락업 기간(예: 2주 0.1, 6개월 0.5, 1년 1, 3년 2)과 락업 비율(최대 200%)에 따라 커집니다.

기본 속도(B)는 더 이상 고정값이 아닙니다. 2022년 3월 1일 첫 보상 공식이 발표된 뒤, 남은 채굴 공급 한도와 지난달 활성 파이오니어의 활동량으로 매달 1일에 다시 계산됩니다. 그 이전에는 3.1415926 파이/시간으로 시작해 참여자가 10배 늘 때마다 절반이 되는 반감 방식이었고, 메인넷 전까지 5번 반감되었다고 공식 FAQ가 설명합니다.

정확한 현재 값은 공식 글에 숫자로 나와 있지 않습니다. 2026년 3월 공식 글은 검증 1회 보상이 "현재 기본 속도의 21배"라고만 적었습니다. 최신 값은 앱에서 직접 확인하세요. 이 공식은 첫 버전이라 바뀔 수 있다고 백서가 밝힙니다.

## English
According to the official whitepaper (checked 2026-12), the Mainnet-era total mining rate (M) adds up these parts:
- Individual base rate (I): the systemwide base rate (B) plus lockup and Security Circle rewards
- Security Circle reward: 20% of B per valid connection, up to 5
- Referral team reward: 25% of the individual base rate per concurrently mining team member
- Node reward: reflects uptime, open ports and CPU contribution
- App usage reward: grows with time spent in Pi apps, with diminishing returns
- Future rewards (X): not yet defined

The lockup reward grows with lockup length (for example 2 weeks 0.1, 6 months 0.5, 1 year 1, 3 years 2) and lockup percentage (up to 200%).

B is no longer fixed. After the first rewards formula was announced on March 1, 2022, B is recalculated on the first day of each month from the remaining mining supply limit and the previous month's activity of active Pioneers. Before that, it started at 3.1415926 Pi/hour and halved each time engaged Pioneers grew tenfold, which the FAQ says happened five times before Mainnet.

The current numeric value is not stated in official posts we found. A March 2026 official post only said a validation reward was 21 times the current base rate. Check the app for today's figure. The whitepaper calls this formula a first version that may change.
