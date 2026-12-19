---
id: testnet-vs-mainnet
category: technology
title_ko: 테스트넷 vs 메인넷
title_en: Testnet vs Mainnet
tags: testnet, 테스트넷, mainnet, 메인넷, test-pi, 테스트 파이, faucet, 파우셋, enclosed network, 폐쇄 네트워크, open network, 오픈 네트워크, testnet2, pi desktop
official: yes
as_of: 2026-12
summary_ko: 메인넷은 실제 파이가 기록되는 운영 네트워크, 테스트넷은 앱을 시험하는 연습용 네트워크이며 Test-Pi는 가치가 없습니다. 노드가 어느 네트워크를 쓰는지는 시기에 따라 달라 현재 상태는 앱에서 확인해야 합니다.
summary_en: Mainnet is the production network that records real Pi; Testnet is a practice network for testing, and Test-Pi has no value. Which network a node runs has changed over time, so check the app for the current state.
source: Mainnet vs Testnet (Pi developer docs) | https://developers.minepi.com/docs/concepts/MainVsTest | 2026-12-19
source: Pi Node page | https://minepi.com/pi-node/ | 2026-12-19
source: Pi Node Version 0.5.0: Preparing Nodes for Mainnet | https://minepi.com/blog/node-version-0-5-0/ | 2024-10-17
source: Pi Nodes - Open Network Preparation and Node Version Updates | https://minepi.com/blog/node-version-update/ | 2024-06-21
source: Pi Mainnet and Testnet Horizon APIs (queried live) | https://api.testnet.minepi.com/ | 2026-12-19
---

## 한국어
메인넷(Mainnet)은 실제 파이 잔액, 지갑 거래, 락업이 기록되는 운영 네트워크입니다. 테스트넷(Testnet)은 개발자가 앱의 연결, 성능, 보안을 위험 없이 시험하는 연습용 네트워크입니다. 개발자 문서는 테스트넷이 메인넷을 비슷하게 따라 하지만 복제본(포크)은 아니어서 시점에 따라 다를 수 있다고 설명합니다.

Test-Pi: 테스트넷에서만 쓰는 시험용 토큰으로, 공식 문서가 "진짜 파이가 아니다"라고 밝히며 가치가 없습니다. 파우셋에서 받을 수 있고, 테스트넷은 주기적으로 초기화되어 잔액이 지워질 수 있습니다. 누군가 Test-Pi를 사라고 하거나 메인넷 파이와 바꿔 준다고 하면 사기입니다.

연결 주소(공개 Horizon): 메인넷 api.mainnet.minepi.com, 테스트넷 api.testnet.minepi.com. 2026-12-19 조회 결과 두 네트워크는 서로 다른 이름과 프로토콜 버전을 보고했습니다.

노드는 어느 쪽인가:
- 초기 공식 설명에서는 커뮤니티 노드가 테스트넷에서 돌고, 메인넷 노드는 폐쇄 네트워크 기간 동안 방화벽 뒤에서 코어팀 노드 위주였습니다. 커뮤니티 노드의 메인넷 참여는 오픈 네트워크 기간으로 예고되었습니다.
- 2024년 10월 버전 0.5.0은 테스트넷과 메인넷 사이 전환을 연습하는 Testnet2로 노드를 옮겼습니다.
- 현재 노드 페이지는 모든 메인넷 노드가 프로토콜 v28로 업그레이드해야 한다고 안내합니다.
- 오늘 Pi Desktop 노드가 정확히 어느 네트워크에서 도는지는 공식 자료에서 확인되지 않았습니다. 앱 화면의 네트워크 표시를 확인하세요.

참고: 패스프레이즈로 테스트넷과 메인넷 지갑을 모두 열 수 있다고 오해하지 마세요. 어떤 사이트에도 패스프레이즈를 입력하면 안 됩니다.

## English
Mainnet is the production network where real Pi balances, wallet transfers and lockups are recorded. Testnet is a practice network where developers test connectivity, performance and security without risk. The developer docs say Testnet mirrors Mainnet but is not a fork, so the two can differ at any time.

Test-Pi: a test token used only on Testnet. The official docs say it is not real Pi and has no value. It comes from a faucet, and Testnet is reset periodically, so balances can disappear. Anyone offering to sell Test-Pi or swap it for Mainnet Pi is scamming you.

Public Horizon endpoints: Mainnet is api.mainnet.minepi.com and Testnet is api.testnet.minepi.com. On 2026-12-19 they reported different network names and protocol versions.

Which one do nodes run:
- Early official descriptions said community nodes run on Testnet, while Mainnet nodes were mainly Core Team nodes behind a firewall during the Enclosed Network period. Community nodes on Mainnet were planned for the Open Network period.
- Version 0.5.0 (October 2024) moved nodes to Testnet2, a rehearsal for switching between Testnet and Mainnet.
- The current node page says all Mainnet nodes must upgrade to protocol v28.
- Exactly which network a Pi Desktop node runs today could not be verified in the official material checked. Check the network indicator in the app.

Note: never type your passphrase into any website. Do not assume one site can open both Testnet and Mainnet wallets for you.
