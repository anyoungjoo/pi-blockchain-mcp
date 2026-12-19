---
id: node-rewards
category: node
title_ko: 노드 보상 (노드 보너스)
title_en: Node rewards (node bonus)
tags: node rewards, node bonus, 노드 보상, 노드 보너스, 노드 채굴, mining rate, 채굴 속도, uptime, 가동시간, open port, 열린 포트, 노드 수익
official: yes
as_of: 2026-12
summary_ko: 노드를 안정적으로 돌리면 채굴 속도에 노드 보너스가 붙는다고 공식 FAQ가 안내합니다. 백서는 가동 시간, 열린 포트, CPU 기여로 계산한다고 설명하지만, 메인넷에서의 정확한 금액과 현재 정책은 확인되지 않았습니다.
summary_en: Pi's FAQ says running a reliable node adds a node bonus to your mining rate. The whitepaper says it depends on uptime, open ports and CPU contribution. Exact Mainnet amounts and the current policy are not confirmed.
source: How do I mine more Pi coins? (FAQ) | https://minepi.com/faqs/how-do-i-mine-more-pi-coins/ | 2026-12-19
source: Pi Cryptocurrency White Paper (node reward formula) | https://minepi.com/white-paper/ | 2021-12-28
source: Node Version 0.5.4 | https://minepi.com/blog/pi-node-0-5-4/ | 2025-11-06
source: Pi Node 0.6.2 and SoloHost updates | https://minepi.com/blog/pi-node-0-6-2/ | 2026-08-14
---

## 한국어
공식 FAQ에 따르면 컴퓨터를 인터넷에 연결해 노드를 돌리는 파이오니어는 "노드 보너스"로 채굴 속도를 높일 수 있습니다. 보너스는 노드의 신뢰성과 접근성에 따라 계산됩니다.

공식 백서(2021년 12월 추가분 포함)는 보상 계산을 대략 이렇게 설명합니다.
- 노드 보상은 노드 요소, 조정 요소, 개인 기본 채굴률을 곱해 계산합니다.
- 노드 요소는 가동 시간, 열린 포트 비율, CPU 기여도를 장기간에 걸쳐 평가해 반영합니다. 최근 기간일수록 가중치가 큽니다.
- 직전 하루 동안 노드가 한 번도 켜져 있지 않았다면 해당 채굴 세션에서는 노드 보상이 없습니다.

공식 블로그의 최근 소식:
- 2025년 11월 버전 0.5.4에서 열린 포트 추적 방식이 개선되어 보너스를 더 안정적으로 계산하는 쪽으로 가고 있다고 밝혔습니다. 노드 채굴 보상 이전(마이그레이션)을 위한 단계라는 설명도 있습니다.
- 2026년 8월 글에서는 분산 컴퓨팅 테스트가 소개되었고, 일부 노드는 외부 고객으로부터 컴퓨팅 사용료를 파이로 받을 수 있다고 했습니다. 이것은 노드 보너스와는 별개의 계획입니다.

확인되지 않은 것: 메인넷에서 노드 보너스가 지금 어떤 금액과 규칙으로 지급되는지, 공식 계산 공식의 최신 값은 공식 페이지에서 확인되지 않았습니다. 커뮤니티에 도는 수치는 공식이 아니므로 앱 안의 표시를 기준으로 하세요.

주의: 노드 보상을 주겠다며 파이를 보내라거나 패스프레이즈를 요구하는 곳은 사기입니다.

## English
According to Pi's official FAQ, a Pioneer who runs a node on an internet-connected computer can raise their mining rate through a "node bonus". The bonus is based on how reliable and reachable the node is.

The official whitepaper (including its December 2021 addendum) describes the calculation roughly like this.
- Node reward is the node factor times a tuning factor times the individual base rate.
- The node factor reflects uptime, the share of time ports are open, and CPU contribution, judged over long periods. More recent periods weigh more.
- If a node was not running at all during the whole previous day, it gets no node reward in that mining session.

Recent news from the official blog:
- Version 0.5.4 (November 2025) improved open-port tracking so bonuses can be computed more reliably. The post called it a step toward migrating node mining rewards.
- An August 2026 post described a distributed computing test, saying some nodes may be paid in Pi by outside clients for computing work. This is separate from the node bonus.

Not confirmed: the amounts and current rules for node bonus on Mainnet, and the latest values of the official formula, could not be verified in the official pages checked. Community figures are unofficial, so rely on what the app shows.

Warning: anyone who asks you to send Pi or give your passphrase in exchange for node rewards is scamming you.
