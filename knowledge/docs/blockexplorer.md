---
id: blockexplorer
category: technology
title_ko: 파이 블록 익스플로러
title_en: Pi BlockExplorer
tags: block explorer, blockexplorer, 블록 익스플로러, 블록탐색기, 익스플로러, 트랜잭션 조회, 거래 확인, transaction, txid, 지갑 주소, address, testnet, mainnet, pi://blockchain.pi
official: yes
as_of: 2026-12
summary_ko: 공식 블록 익스플로러에서는 메인넷과 테스트넷의 결제, 트랜잭션, 블록을 공개 데이터로 조회할 수 있습니다.
summary_en: The official Pi BlockExplorer lets you look up payments, transactions and blocks on Mainnet and Testnet from public data.
source: Pi Block Explorer guide | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/933822465/Pi+Block+Explorer | 2026-12-19
source: Developer Platform Updates | https://minepi.com/blog/developer-platform-updates/ | 2026-10-29
source: Pi BlockExplorer overview (secondary news) | https://www.coingabbar.com/en/pi-network-blockchain-explorer-explained-for-users | 2026-12-19
---

## 한국어
블록 익스플로러는 파이 블록체인에 기록된 과거 활동을 찾아보는 검색 도구입니다. 공식 주소로는 blockexplorer.minepi.com이 안내되며, 파이 브라우저 안에서는 pi://blockchain.pi로도 접근할 수 있다고 알려져 있습니다(2차 자료). 메인넷과 테스트넷 데이터는 서로 별개이니 맞는 네트워크를 고르세요.

조회할 수 있는 것
- 결제: 보낸 주소, 받는 주소, 금액, 트랜잭션 ID, 작업 종류, 시간
- 트랜잭션: ID, 출처, 포함된 블록, 작업 수, 시간, 수수료
- 블록: 블록 번호, 트랜잭션 수, 생성 시간, 해시, 이전 블록 해시, 기본 수수료

검색창에 주소나 트랜잭션 ID를 넣거나 목록을 둘러볼 수 있습니다. 주소는 G로 시작하는 긴 문자열이며 사용자명은 표시되지 않습니다. 그래서 내가 보낸 결제 내역이 상대에게 도착했는지, 금액과 수신자가 맞는지 확인하는 데 쓸 수 있습니다.

최근 변경: 2026-10-29 공식 블로그에 따르면 런치패드 테스트넷 토큰(예: SLICE)의 과거 가격 기록이 테스트 파이 기준으로 표시됩니다. 이는 테스트넷 전용이며 메인넷 토큰은 기능 출시 후에 반영될 예정이라고 했습니다.

노드 정보까지 조회되는지는 확인되지 않았습니다. 익스플로러는 읽기 전용이라 비밀 정보를 입력할 일이 없습니다. 패스프레이즈를 요구하는 가짜 익스플로러 사이트를 조심하세요.

## English
The block explorer is a search tool for past activity recorded on the Pi blockchain. The official address listed is blockexplorer.minepi.com, and it is reported to be reachable inside Pi Browser at pi://blockchain.pi (secondary source). Mainnet and Testnet data are separate, so pick the right network.

What you can look up
- Payments: sender, receiver, amount, transaction ID, operation type, time
- Transactions: ID, source, containing block, number of operations, time, fee
- Blocks: block number, transaction count, creation time, hash, previous block hash, base fee

Type an address or transaction ID into the search bar, or browse the lists. Addresses are long strings starting with G, and usernames are not shown. It is useful for checking that a payment reached its recipient and that the amount and address are correct.

Recent change: the official October 29, 2026 post says the explorer now shows historical prices for Launchpad Testnet tokens (for example SLICE) against Test-Pi. This is Testnet only; Mainnet tokens are to be tracked once that functionality launches.

It is not confirmed whether node data is shown. The explorer is read-only, so you never need to enter secrets. Beware of fake explorer sites that ask for your passphrase.
