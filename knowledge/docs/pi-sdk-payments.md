---
id: pi-sdk-payments
category: developers
title_ko: Pi SDK와 결제
title_en: Pi SDK and payments
tags: pi sdk, sdk, 결제, payment, authenticate, 로그인, pi sign-in, u2a, a2u, wallet_address, scopes, pi.init, createpayment, approve, complete, platform api, 서버 승인
official: yes
as_of: 2026-12
summary_ko: Pi SDK는 파이 브라우저 안의 웹앱이 로그인과 결제를 쓰게 해 주는 자바스크립트 라이브러리이며, 결제는 서버의 승인과 완료 단계를 거칩니다.
summary_en: The Pi SDK is a JavaScript library that lets web apps inside Pi Browser use login and payments; payments need a server-side approval and completion step.
source: Pi SDK reference | https://github.com/pi-apps/pi-platform-docs/blob/master/SDK_reference.md | 2026-12-19
source: Pi platform docs README | https://github.com/pi-apps/pi-platform-docs | 2026-12-19
source: Platform API | https://github.com/pi-apps/pi-platform-docs/blob/master/platform_API.md | 2026-12-19
source: Advanced payments | https://github.com/pi-apps/pi-platform-docs/blob/master/payments_advanced.md | 2026-12-19
---

## 한국어
Pi SDK는 파이 브라우저 안에서 열리는 웹페이지나 싱글 페이지 앱용 프런트엔드 자바스크립트 SDK입니다. 서버용 Node 앱을 위한 것이 아닙니다. pi-sdk.js를 불러온 뒤 Pi.init({ version: "2.0" })로 시작합니다. sandbox 옵션을 켜면 포털에 설정한 개발용 URL로 테스트할 수 있습니다.

로그인 (Pi.authenticate)에는 권한 범위(scopes)를 줍니다.
- username: 사용자의 파이 사용자명
- payments: 앱과 사용자 사이 결제
- wallet_address: 사용자가 동의한 지갑 주소
사용자는 처음에 동의해야 합니다. 클라이언트가 준 정보는 믿지 말고 서버에서 Platform API의 /me로 확인하라고 문서가 권합니다.

사용자가 앱에 내는 결제(U2A)는 Pi.createPayment로 금액, 메모, 메타데이터를 넘겨 시작합니다. 흐름은 이렇습니다.
- 준비되면 앱 서버로 결제 ID를 보내 서버 승인(approve)을 합니다.
- 사용자가 블록체인 거래를 보내면 거래 ID(txid)와 함께 서버 완료(complete)를 합니다.
- 취소와 오류 콜백도 있고, 미완료 결제는 다음 결제 전에 먼저 마무리해야 합니다.

앱이 사용자에게 주는 결제(A2U)는 서버에서 Platform API로 만듭니다. 서버 API 키는 Authorization 헤더에 쓰며 절대 클라이언트에 두면 안 됩니다. 이번에 확인한 문서에는 A2U가 테스트넷에서만 가능하다고 되어 있으나 오래된 문구일 수 있어 최신 문서를 확인하세요.

패스프레이즈나 비밀키는 SDK나 어떤 앱 코드에도 넣지 마세요.

## English
The Pi SDK is a frontend JavaScript SDK for web pages and single-page apps served inside Pi Browser. It is not meant for a server-side Node app. Load pi-sdk.js and start with Pi.init({ version: "2.0" }). A sandbox option lets you test against the development URL set in the portal.

Login (Pi.authenticate) takes scopes.
- username: the user's Pi username
- payments: payments between the app and the user
- wallet_address: the user's wallet address, with consent
The user must consent the first time. The docs advise treating client-side data as untrusted and verifying the user on your server through the Platform API /me endpoint.

A user-to-app (U2A) payment starts with Pi.createPayment, giving an amount, a memo and optional metadata. The flow:
- When ready, the SDK gives the app a payment ID, which your server uses for server-side approval.
- After the user submits the blockchain transaction, your server completes the payment with the transaction ID (txid).
- Cancel and error callbacks exist, and an incomplete payment must be finished before a new one.

An app-to-user (A2U) payment is created on your server through the Platform API. The server API key goes in the Authorization header and must never reach client code. The page checked says A2U was Testnet-only, which may be outdated, so check the latest docs.

Never put a passphrase or secret key into SDK or app code.
