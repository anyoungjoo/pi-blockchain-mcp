---
id: pi-wallet
category: wallet
title_ko: 파이 지갑
title_en: Pi Wallet
tags: Pi Wallet, 파이 지갑, wallet.pi, 지갑 주소, wallet address, G로 시작, 56자, 패스프레이즈, passphrase, 보내기, 받기, send, receive, 테스트넷, testnet, 메인넷 지갑, mainnet wallet, 비수탁, non-custodial
official: yes
as_of: 2026-12
summary_ko: 파이 지갑은 파이 브라우저의 wallet.pi에서 쓰는 비수탁(자기 보관) 지갑입니다. 주소는 G로 시작하는 56자이고, 24단어 패스프레이즈가 열쇠 역할을 합니다. 테스트넷과 메인넷 지갑은 별개입니다.
summary_en: The Pi Wallet is a non-custodial wallet used in the Pi Browser (wallet.pi). Its address starts with G and is 56 characters long, and the 24-word passphrase is the key. Testnet and Mainnet wallets are separate.
source: Pi Support and FAQ | https://minepi.com/support/ | 2026-12-19
source: How to Create a Pi Wallet (Community Wiki) | https://pinetwork.atlassian.net/wiki/spaces/WIKI/pages/591855647/How+to+Create+a+Pi+Wallet | 2021-04-01
source: Pi Mainnet Horizon API fee_stats | https://api.mainnet.minepi.com/fee_stats | 2026-12-19
source: Pi's Open Network Has Launched | https://minepi.com/blog/open-network/ | 2025-02-19
---

## 한국어
파이 지갑은 파이 브라우저 안의 "wallet.pi" 앱으로 사용하는 비수탁 지갑입니다. 비수탁이란 파이 서버가 아니라 사용자 본인이 열쇠를 가진다는 뜻입니다.

지갑 주소와 패스프레이즈
- 주소는 "G"로 시작하는 56자 문자열입니다. 은행 계좌번호처럼 다른 사람에게 알려줘도 안전합니다. 블록체인은 공개되어 있습니다.
- 지갑을 만들면 패스프레이즈(24단어)가 생성됩니다. 이것이 지갑의 개인키 역할을 하며 파이 서버에는 전송되지 않습니다.
- 잃어버리면 파이도 복구해 줄 수 없습니다.

보내기와 받기
- 받기: "받기" 화면에서 내 주소를 복사해 상대에게 줍니다.
- 보내기: "보내기"를 눌러 받는 주소, 금액, 수수료를 입력합니다. 전송은 되돌릴 수 없으니 주소를 꼭 다시 확인하세요.
- 메인넷의 기본 수수료는 0.01 Pi이고 최소 보유 잔액도 있습니다(별도 항목 참고).

테스트넷과 메인넷
- 테스트넷 지갑은 연습용입니다. 테스트 Pi는 실제 Pi가 아니고 가치가 없습니다.
- 메인넷 지갑은 KYC와 체크리스트를 마친 뒤 실제 Pi를 이전받는 지갑입니다. 지갑 화면 위쪽에서 지금 보고 있는 네트워크가 메인넷인지 확인하세요.
- 2025년 2월 기준 파이는 KYB를 통과한 업체만 개인용 비수탁 메인넷 지갑을 만들 수 있다고 밝혔습니다.

안전 알림: 패스프레이즈는 절대 누구에게도 알려주지 말고, 어떤 사이트나 메시지에도 입력하지 마세요. 파이 팀은 패스프레이즈를 요구하지 않습니다.

## English
The Pi Wallet is a non-custodial wallet used through the "wallet.pi" app in the Pi Browser. Non-custodial means you hold the key, not Pi's servers.

Address and passphrase
- The address is a 56-character string that starts with "G". It is safe to share, like a bank account number, because the blockchain is public.
- Creating a wallet generates a passphrase (24 words). It acts as your private key and is not sent to Pi's servers.
- If you lose it, even Pi cannot recover the wallet.

Sending and receiving
- Receive: open the Receive screen, copy your address and give it to the sender.
- Send: tap Send, then enter the recipient address, the amount and a fee. Transfers cannot be undone, so double-check the address.
- On Mainnet the base fee is 0.01 Pi, and a minimum balance applies (see the fees entry).

Testnet versus Mainnet
- A Testnet wallet is for practice. Test-Pi is not real Pi and has no value.
- A Mainnet wallet is where real Pi arrives after KYC and the checklist. Check the top of the wallet screen to see which network you are viewing.
- As of 2025-02, Pi said that only KYB-verified businesses may create individual non-custodial Mainnet wallets.

Safety reminder: never tell anyone your passphrase and never type it into any website or message. The Pi team does not ask for it.
