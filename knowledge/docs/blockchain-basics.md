---
id: blockchain-basics
category: technology
title_ko: 블록체인 기초 용어 (원장, 트랜잭션, 스트룹, Horizon)
title_en: Blockchain basics (ledger, transaction, stroop, Horizon)
tags: blockchain basics, 블록체인 기초, ledger, 원장, 블록, transaction, 트랜잭션, 거래, operation, 오퍼레이션, account, 계정, public address, 공개 주소, secret key, 비밀키, stroop, 스트룹, horizon, 호리존, claimable balance, 클레이머블 밸런스, lockup, 락업, block explorer, 블록 익스플로러
official: yes
as_of: 2026-12
summary_ko: 파이 블록체인은 원장(ledger)에 거래가 쌓이며, 공개 주소는 G로 시작하는 56자, 비밀키는 S로 시작하며 절대 공유 금지입니다. 1 Pi는 10,000,000 스트룹이고 Horizon API로 누구나 조회할 수 있습니다.
summary_en: The Pi blockchain records transactions in ledgers. A public address starts with G and has 56 characters; a secret key starts with S and must never be shared. 1 Pi equals 10,000,000 stroops, and anyone can read the chain through the public Horizon API.
source: Pi Mainnet Horizon API (queried live) | https://api.mainnet.minepi.com/ | 2026-12-19
source: Pi Testnet Horizon API (queried live) | https://api.testnet.minepi.com/ | 2026-12-19
source: Pi Mainnet claimable balances endpoint (queried live) | https://api.mainnet.minepi.com/claimable_balances | 2026-12-19
source: New Pi Wallet On-Chain Lockup | https://minepi.com/blog/on-chain-lockup/ | 2024-07-05
source: Stellar claimable balances reference | https://developers.stellar.org/docs/data/apis/horizon/api-reference/resources/claimablebalances/object | 2026-12-19
---

## 한국어
파이 블록체인은 스텔라 기술을 바탕으로 합니다. 용어를 쉽게 정리하면 다음과 같습니다.
- 원장(ledger, 블록): 일정 시간마다 닫히는 거래 기록 묶음입니다. 번호가 계속 커지며, 2026-12-19 확인 시 메인넷 원장 번호는 약 3,034만이었습니다.
- 트랜잭션: 사용자가 보내는 요청 묶음입니다. 그 안에 하나 이상의 오퍼레이션(송금, 계정 생성 등 개별 동작)이 들어 있습니다.
- 계정과 공개 주소: 공개 주소는 G로 시작하는 56자 문자열입니다. 남에게 알려 줘도 받는 용도로 쓸 수 있습니다.
- 비밀키: S로 시작하는 문자열로, 계정을 움직이는 열쇠입니다. 지갑의 패스프레이즈와 마찬가지로 절대 누구에게도 보내지 마세요.
- 스트룹(stroop): 가장 작은 단위입니다. 1 Pi = 10,000,000 스트룹입니다. 2026-12 기준 기본 수수료는 100,000 스트룹(0.01 Pi)으로 조회되었습니다.

Horizon API: 파이는 누구나 읽을 수 있는 공개 API를 운영합니다. 메인넷은 api.mainnet.minepi.com, 테스트넷은 api.testnet.minepi.com 입니다. 2026-12-19 확인 시 메인넷 네트워크 이름은 "Pi Network", 프로토콜 버전은 28이었고, 테스트넷은 "Pi Testnet", 프로토콜 30이었습니다. 이 주소로 원장, 거래, 계정 잔액을 조회만 할 수 있습니다.

락업과 claimable balance: 지갑에서 만든 온체인 락업(2024년 7월 도입)은 블록체인에 직접 기록됩니다. Horizon 조회에서 파이 메인넷의 claimable balance는 기본 자산(Pi)이며, 수령 조건이 "지정 시각 이전이 아닐 때"로 걸려 있어 그 시각 이후에야 가져갈 수 있는 구조로 확인되었습니다. 락업이 전부 이런 형태인지는 공식 문서로 확인되지 않았습니다.

안전: 블록 탐색 사이트나 앱이 패스프레이즈나 비밀키를 요구하면 사기입니다.

## English
The Pi blockchain is built on Stellar technology. Key terms in plain language:
- Ledger (block): a bundle of transaction records that closes at regular intervals. Numbers keep rising; when checked on 2026-12-19 the Mainnet ledger number was about 30.34 million.
- Transaction: a request a user submits. It contains one or more operations, the individual actions such as a payment or creating an account.
- Account and public address: a public address is a 56-character string starting with G. It is safe to share for receiving.
- Secret key: a string starting with S that controls the account. Like your wallet passphrase, never send it to anyone.
- Stroop: the smallest unit. 1 Pi = 10,000,000 stroops. In 2026-12 the base fee read 100,000 stroops (0.01 Pi).

Horizon API: Pi runs a public read API. Mainnet is api.mainnet.minepi.com and Testnet is api.testnet.minepi.com. On 2026-12-19 Mainnet reported network name "Pi Network" and protocol 28, while Testnet reported "Pi Testnet" and protocol 30. You can only look things up there: ledgers, transactions, account balances.

Lockups and claimable balances: on-chain lockups created in the wallet (introduced July 2024) are recorded directly on the chain. In a live Horizon query, a Pi Mainnet claimable balance held native Pi with a condition of "not before a given time", so it can be claimed only after that time. It has not been confirmed from official documents that every lockup looks like this.

Safety: any block explorer or app that asks for your passphrase or secret key is a scam.
