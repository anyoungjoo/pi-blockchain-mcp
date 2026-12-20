---
id: howto-wallet-send-receive
category: wallet
title_ko: 사용법: 파이 지갑으로 Pi 보내고 받기
title_en: How to: Send and receive Pi in the Pi Wallet
tags: 사용법, 방법, how to, 보내기, 송금, 전송, send, pay, 받기, 입금, receive, 지갑 주소 복사, copy address, QR 코드, QR code, 스캔, scan, 연락처, contacts, 주소록에 추가, 내 연락처 공유, 메모, memo, 수수료, fee, 0.01 Pi, 최소 잔액, base reserve, 잘못 보냄, wrong address, 취소, 거래 해시
official: yes
as_of: 2026-12
summary_ko: 지갑 주소를 복사하거나 QR·연락처로 공유해 Pi를 받고, Pay에서 받는 사람·금액·메모를 넣어 Pi를 보내는 방법입니다. 전송은 공개되며 되돌릴 수 없으니 주소를 두 번 확인하고, 수수료와 최소 보유 잔액을 남겨 두세요.
summary_en: How to receive Pi by copying or sharing your address (QR or contact) and how to send Pi from Pay with a recipient, amount and optional memo. Transfers are public and cannot be undone, so check the address twice and leave enough for the fee and the minimum reserve.
source: Pi Wallet - Create your Wallet today! (Pi Core Team YouTube) | https://www.youtube.com/watch?v=q8R_-R8Wkls | 2022-08-05
source: QR Code | https://minepi.com/blog/qr-code/ | 2023-11-29
source: Pi Mainnet Horizon fee_stats | https://api.mainnet.minepi.com/fee_stats | 2026-12-19
source: Pi Mainnet Horizon latest ledger | https://api.mainnet.minepi.com/ledgers?order=desc&limit=1 | 2026-12-19
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
파이 지갑에서 Pi를 받고 보내는 기본 순서입니다.

2026-12 기준, Pi Desktop 0.6.3 화면에서 확인한 이름입니다. 폰 앱은 모양이 다를 수 있습니다.

### 어디서 여나
- 지갑 홈: 메뉴(≡) → 파이 생태계 → 지갑 (폰은 Pi Browser → 지갑)
- 보내기: 지갑 홈의 Pay 버튼, 또는 아래쪽 메뉴의 Pay
- 받기: 지갑 홈 잔액 아래에 줄여서 보이는 내 주소와 복사 버튼
- 연락처: Pay 화면의 연락처 칸

### 따라 하기
받을 때
1. 지갑 홈에서 주소 옆 복사 버튼을 누릅니다.
2. 보낼 사람에게 메시지로 붙여 넣어 줍니다. 주소는 공개 정보라 알려 줘도 괜찮습니다.
3. Pay 화면의 "내 연락처 공유"로 내 연락처를 건넬 수도 있습니다.
4. 마주 보고 주고받을 땐 QR 코드도 편합니다. 2023년 공식 글은 내 QR 코드가 바뀌지 않아 가게에 출력해 둘 수 있다고 소개했습니다.
5. 같은 글에 따르면 내 QR 코드에는 지갑 주소만 담기고 사용자 이름은 들어가지 않습니다.

보낼 때
1. Pay를 누릅니다.
2. 받는 사람을 고릅니다. 연락처에서 검색하거나, "QR 코드 스캔"을 누르거나, "지갑 주소 직접 입력으로 전송"을 고릅니다.
3. QR 코드를 스캔하면 바로 보내기, 상대에게 Pi 요청하기, 연락처로 저장하기 중에서 고를 수 있다고 2023년 공식 글이 설명합니다.
4. "전송" 화면에서 토큰이 Pi인지 확인하고 금액을 넣습니다.
5. 수수료를 확인합니다. 확인 당시 0.01 Pi로 표시되었습니다.
6. 필요하면 "메모(선택사항)"에 30자 이내로 적습니다.
7. 받는 주소를 앞뒤까지 한 번 더 대조한 뒤 Send를 누릅니다.

연락처 저장
1. 자주 보내는 상대는 Pay 화면 연락처 칸의 "주소록에 추가"로 저장해 둡니다.
2. 다음부터 목록에서 고르면 되니 주소를 잘못 칠 일이 줄어듭니다.

### 화면 용어
- 사용 가능한 잔액: 지금 보낼 수 있는 금액입니다. 락업처럼 묶인 Pi는 빠집니다.
- 메모(선택사항): 거래에 붙는 짧은 글입니다. 거래와 함께 공개되니 개인정보는 쓰지 마세요.
- 수수료: 거래를 처리하는 데 네트워크에 내는 작은 비용입니다.

### 주의할 점
- 블록체인 전송은 취소할 수 없습니다. 주소가 틀리면 Pi는 다른 사람에게 갑니다.
- 지갑 주소는 G로 시작하는 56자입니다. 앞 몇 글자만 보고 넘기지 말고 끝부분까지 맞춰 보세요. 메신저로 받은 주소는 복사 과정에서 잘리거나 바뀌지 않았는지도 확인하세요.
- 모든 거래는 Pi 블록체인에 공개됩니다. 전송 화면에도 이 안내가 나옵니다.
- 잔액을 전부 보낼 수는 없습니다. 수수료와 최소 보유 잔액(베이스 리저브)이 남아야 합니다.
- 2026-12-19 공개 API 기준 기본 계정의 최소 보유 잔액은 0.98 Pi이고, 락업 같은 항목이 있으면 항목당 0.49 Pi씩 더 필요합니다. "수수료와 최소 보유 잔액" 항목을 참고하세요.
- 2022년 공식 영상은 네트워크가 붐빌 때 수수료를 올릴 수 있다고 설명했습니다. 보내기 전에 화면의 수수료를 확인하세요.
- Pi를 받으려면 주소만 있으면 됩니다. 코어팀은 패스프레이즈나 개인 키를 묻지 않으며, 달라는 사람은 사기꾼입니다.
- Pi Desktop의 도움말(?)은 정확한 잔액을 폰에서 확인하라고 안내합니다.

### Wallet AI Mate로 확인하기
- Wallet AI Mate는 공개된 블록체인 정보만 읽고, 지갑 주소만 있으면 됩니다.
- 지갑 주소를 넣고 "입출금 내역"을 조회하면 주고받은 Pi를 시간순으로 볼 수 있습니다.
- 거래 해시를 넣으면 그 거래의 상세 내용과 성공 여부를 확인할 수 있습니다.
- 잔액 조회로 지금 쓸 수 있는 금액과 최소 보유 잔액을 함께 볼 수 있습니다.

## English
These are the basic steps for receiving and sending Pi in the Pi Wallet.

As of 2026-12. Names were checked on Pi Desktop 0.6.3 with a Korean-language screen, so English labels and the phone app may look different.

### Where to open it
- Wallet home: menu (≡) → Pi Ecosystem → Wallet (on a phone: Pi Browser → Wallet)
- Sending: the Pay button on the wallet home, or Pay in the bottom menu
- Receiving: your shortened address and its copy button under the balance on the wallet home
- Contacts: the contacts section of the Pay screen

### Step by step
To receive
1. On the wallet home, tap the copy button next to your address.
2. Paste it into a message to the sender. The address is public, so sharing it is fine.
3. You can also use "Share my contact" on the Pay screen.
4. QR codes are handy in person. A 2023 official post noted that your QR code stays the same, so a shop can print it and display it.
5. The same post says your QR code carries only your wallet address, not your username.

To send
1. Tap Pay.
2. Pick the recipient: search your contacts, tap "Scan QR code", or choose to send by typing a wallet address.
3. After scanning a QR code, the 2023 post says you can pay, request Pi from that person, or save them as a contact.
4. On the Send screen, check that the token is Pi and enter the amount.
5. Check the fee. It showed 0.01 Pi when this was checked.
6. If you like, add a memo of up to 30 characters (optional).
7. Compare the recipient address once more, start to end, then tap Send.

Saving a contact
1. For people you pay often, use "Add to address book" in the contacts section of the Pay screen.
2. Next time you just pick them from the list, which lowers the risk of a typo.

### Terms on the screen
- Available balance: what you can send right now. Locked Pi, such as lockups, is not included.
- Memo (optional): a short note attached to the transaction. It is public along with the transaction, so keep personal details out of it.
- Fee: a small cost paid to the network to process the transaction.

### Watch out
- Blockchain transfers cannot be cancelled. If the address is wrong, the Pi goes to someone else.
- A wallet address is 56 characters starting with G. Check the end as well as the start, and make sure an address copied from a chat was not cut off or changed.
- Every transaction is public on the Pi blockchain. The Send screen says so too.
- You cannot send your whole balance. The fee and the minimum balance (base reserve) must stay behind.
- From the public API on 2026-12-19, a basic account must keep 0.98 Pi, plus 0.49 Pi for each extra entry such as a lockup. See the "Fees and minimum balance" entry.
- A 2022 official video said the fee can be raised when the network is busy. Check the fee on screen before sending.
- To receive Pi, people only need your address. The Core Team never asks for your passphrase or private key, and anyone who does is a scammer.
- On Pi Desktop, the help (?) button says to check your exact balance on your phone.

### Check it with Wallet AI Mate
- Wallet AI Mate only reads public blockchain data, and all it needs is a wallet address.
- Enter your address and look up "payments" to see the Pi you sent and received, in time order.
- Enter a transaction hash to see that transaction's details and whether it succeeded.
- A balance lookup shows what you can spend and the minimum reserve together.
