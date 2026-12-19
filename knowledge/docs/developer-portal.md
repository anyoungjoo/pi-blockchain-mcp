---
id: developer-portal
category: developers
title_ko: 개발자 포털과 개발자 웹 콘솔
title_en: Developer Portal and Developer Web Console
tags: developer portal, 개발자 포털, develop.pi, developer web console, 웹 콘솔, app url, 앱 등록, register app, mcp, ai agent, testnet, mainnet, 샌드박스, sandbox, domain validation key, 도메인 검증, api key, app wallet
official: yes
as_of: 2026-12
summary_ko: 개발자 포털은 파이 브라우저의 pi://develop.pi에서 앱을 등록하는 곳이고, 2026-12에 AI 에이전트와 MCP로 앱을 등록하는 웹 콘솔이 공개되었습니다.
summary_en: The Developer Portal (pi://develop.pi in Pi Browser) is where apps are registered; in December 2026 Pi announced a browser-based Developer Web Console that works with AI coding agents via MCP.
source: Pi platform docs - Developer Portal | https://github.com/pi-apps/pi-platform-docs/blob/master/developer_portal.md | 2026-12-19
source: Developer Web Console: Build Pi Apps with AI Agents | https://minepi.com/blog/developer-web-console/ | 2026-12-04
source: Developer Platform Updates | https://minepi.com/blog/developer-platform-updates/ | 2026-10-29
source: Pi SDK reference | https://github.com/pi-apps/pi-platform-docs/blob/master/SDK_reference.md | 2026-12-19
---

## 한국어
개발자 포털(Developer Portal)은 파이 앱을 등록하고 설정하는 곳입니다. 파이 브라우저에서 pi://develop.pi로 열고, New App으로 앱을 만듭니다. 필수 항목을 채울 때 앱이 연결될 네트워크(메인넷 또는 테스트넷)를 고르는데, 한 앱은 한 네트워크에만 연결되고 등록 후에는 바꿀 수 없습니다. 그래서 공식 문서는 테스트용과 실서비스용 앱을 따로 만들라고 안내합니다.

2026-10 개편으로 앱 설정 구역이 생겨 도메인, API 키, 앱 지갑, 개인정보 항목을 한곳에서 관리합니다. 파이 로그인, 생태계 리스팅, PiNet, 광고 네트워크 메뉴도 있습니다.

개발자 웹 콘솔은 2026-12-04에 소개된 브라우저 기반 도구입니다. 파이 계정으로 로그인하고, 호환되는 AI 코딩 에이전트를 MCP 서버로 연결해 앱 등록, URL 설정, 파이 인증과 결제 연동을 맡길 수 있습니다. 생태계 리스팅 신청도 여기서 합니다. 개발자가 검토와 테스트 책임을 집니다. Pi Next 해커톤 등록도 이 콘솔의 해커톤 탭에서 합니다.

SDK에는 sandbox 옵션이 있어, 개발용 URL을 포털에 설정해 두고 샌드박스 모드로 테스트할 수 있습니다. 앱 URL 검증용 도메인 검증 키 파일에 대해서는 이번에 확인한 공식 문서에서 상세 내용을 확인되지 않았습니다. 포털의 안내를 따르세요.

서버 API 키는 서버에만 보관하고, 패스프레이즈나 비밀키는 누구와도 공유하지 마세요.

## English
The Developer Portal is where Pi apps are registered and configured. Open it in Pi Browser at pi://develop.pi and tap New App. While filling in the required fields you pick the app's network, Mainnet or Testnet. An app connects to one network only and this cannot be changed after registration, so the official docs advise creating separate apps for testing and for production.

An October 2026 redesign added an App Configuration section for domains, API keys, app wallets and privacy details. The portal also links to Pi Sign-In, ecosystem listing, PiNet and the ad network.

The Developer Web Console was introduced on December 4, 2026. It is a browser-based tool: sign in with your Pi account and connect a compatible AI coding agent through an MCP server. The agent can help register the app, set URLs, and add Pi authentication and payments. Ecosystem listing applications are also made there. Developers remain responsible for reviewing and testing. Registration for the Pi Next hackathon is in the console's Hackathon tab.

The SDK has a sandbox option: set a development URL in the portal and run the SDK in sandbox mode to test. Details of the domain validation key file are not given in the official pages checked, so follow the portal's own instructions.

Keep server API keys on the server only, and never share your passphrase or secret key.
