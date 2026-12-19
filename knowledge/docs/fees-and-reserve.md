---
id: fees-and-reserve
category: technology
title_ko: 수수료와 최소 보유 잔액 (베이스 리저브)
title_en: Fees and minimum balance (base reserve)
tags: 수수료, fee, 전송 수수료, 0.01 Pi, base fee, base reserve, 베이스 리저브, 0.49, 최소 잔액, minimum balance, stroops, Horizon, fee_stats, 잔액 부족, 보낼 수 없음
official: yes
as_of: 2026-12
summary_ko: 2026-12-19 메인넷 Horizon API 기준 기본 수수료는 거래 1건당 0.01 Pi, 베이스 리저브는 항목당 0.49 Pi입니다. 새 지갑이 유지해야 하는 최소 잔액은 계산상 0.98 Pi입니다.
summary_en: On the Pi Mainnet Horizon API as of 2026-12-19, the base fee is 0.01 Pi per operation and the base reserve is 0.49 Pi per entry. A basic account must therefore keep about 0.98 Pi.
source: Pi Mainnet Horizon fee_stats | https://api.mainnet.minepi.com/fee_stats | 2026-12-19
source: Pi Mainnet Horizon latest ledger | https://api.mainnet.minepi.com/ledgers?order=desc&limit=1 | 2026-12-19
source: How to Create a Pi Wallet (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/591855647/How+to+Create+a+Pi+Wallet | 2021-04-01
---

## 한국어
파이 메인넷에서 Pi를 보낼 때는 작은 수수료가 들고, 지갑은 일정 금액을 항상 남겨 두어야 합니다. 이 값은 공개된 Horizon API에서 직접 확인했습니다(2026-12-19 조회).

수수료
- 기본 수수료(base fee): 100,000 stroops. Pi는 1 Pi가 10,000,000 stroops이므로 0.01 Pi입니다.
- 조회한 수수료 통계에서 최소·중간·최댓값이 모두 같은 100,000이었고 혼잡도는 0이었습니다. 네트워크가 붐비면 달라질 수 있습니다.
- 수수료는 보통 "작업(operation)" 하나당 부과됩니다. 일반적인 송금 1건은 작업 1개입니다.

베이스 리저브(최소 보유 잔액)
- 최신 원장 기준 베이스 리저브는 4,900,000 stroops, 즉 항목당 0.49 Pi입니다(원장 번호 30341380, 프로토콜 28).
- 계정은 기본적으로 2개 항목으로 계산되어 최소 잔액이 0.98 Pi가 됩니다. 락업(클레이머블 밸런스)이나 신뢰선처럼 항목이 늘면 필요한 최소 잔액도 항목당 0.49 Pi씩 늘어납니다. 이 계산 방식은 스텔라와 같은 구조를 따른 것으로, 개별 지갑에서 직접 확인한 것은 아닙니다.
- 그래서 지갑에 있는 Pi를 전부 보낼 수는 없고, 이 최소 금액이 남아야 전송이 성공합니다.

테스트넷은 별개입니다. 오래된 커뮤니티 안내에 따르면 테스트넷 지갑은 20 Test-Pi 아래로 내려갈 수 없었는데, 이는 메인넷 규칙이 아닙니다.

수치는 네트워크 설정에 따라 바뀔 수 있습니다. 보내기 전에 앱에 표시된 수수료를 확인하세요.

## English
Sending Pi on the Pi Mainnet costs a small fee, and a wallet must always keep a minimum balance. These values were read from the public Horizon API on 2026-12-19.

Fee
- Base fee: 100,000 stroops. Since 1 Pi equals 10,000,000 stroops, this is 0.01 Pi.
- In the fee statistics fetched, min, median and max were all 100,000 and ledger usage was 0. This could change if the network gets busy.
- The fee is usually charged per operation. An ordinary payment is one operation.

Base reserve (minimum balance)
- On the latest ledger as read from the public Horizon API on 2026-12-19 (number 30341380, protocol 28), the base reserve was 4,900,000 stroops, which is 0.49 Pi per entry.
- A basic account counts as 2 entries, so the minimum balance is 0.98 Pi. Extra entries, such as lockups (claimable balances) or trustlines, add 0.49 Pi each to what you must keep. This calculation follows the Stellar model that Pi is based on; it has not been verified against an individual wallet.
- That is why you cannot send out your entire balance. The minimum has to stay behind for a transfer to succeed.

Testnet is separate. An old community guide said Testnet wallets could not drop below 20 Test-Pi, but that is not a Mainnet rule.

Values can be changed by network settings. Check the fee the app shows before you send.
