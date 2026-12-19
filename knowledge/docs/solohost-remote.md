---
id: solohost-remote
category: node
title_ko: SoloHost Remote (원격 접속)
title_en: SoloHost Remote
tags: solohost remote, 솔로호스트 원격, remote access, 원격 접속, pi browser, 파이 브라우저, tunnel, 터널, reconnect, 0.6.4, pi desktop, node apps, 노드 앱
official: yes
as_of: 2026-12
summary_ko: SoloHost Remote는 내 컴퓨터에서 돌아가는 노드 앱을 휴대폰의 파이 브라우저 SoloHost에서 쓰게 해 주는 선택 기능입니다. Pi Desktop 0.6.4부터 공유기 포트를 열지 않아도 연결됩니다.
summary_en: SoloHost Remote is an optional feature that lets you use apps running on your computer from SoloHost in Pi Browser on your phone. Since Pi Desktop 0.6.4 it works without opening router ports.
source: Pi Desktop Version 0.6.4: Easier Remote Access and Stronger SoloHost App Protections | https://minepi.com/blog/solohost-pi-desktop-0-6-4/ | 2026-10-22
source: Release of Pi Node Version 0.6.2 and SoloHost updates | https://minepi.com/blog/pi-node-0-6-2/ | 2026-08-14
source: SoloHost FAQ (pi-node/solohost repository) | https://github.com/pi-node/solohost | 2026-10-27
---

## 한국어
SoloHost Remote는 집이나 사무실 컴퓨터에서 실행 중인 SoloHost 앱(예: AI 에이전트)을 밖에서 휴대폰의 파이 브라우저 안 SoloHost 앱으로 쓰게 해 주는 기능입니다. 컴퓨터가 자기 서버 역할을 하고, Pi Desktop이 파이 브라우저의 모바일 SoloHost와 연결을 만들어 줍니다.

필요한 버전: 공식 글은 Pi Desktop 0.6.4(2026-10-22 공개)를 기준으로 설명합니다. 새 연결 방식은 이 버전부터라고 보시면 됩니다.

달라진 점:
- 예전(0.6.2 무렵)에는 공유기 설정을 바꾸거나 UPnP가 되는 환경이 필요했고, 일부 네트워크에서는 잘 안 됐습니다.
- 0.6.4부터는 홈 네트워크에 포트를 열지 않아도 연결됩니다.
- 이전에 원격 접속을 설정해 둔 사용자는 원격 접속 화면에서 "Reconnect"를 누르면 새 방식으로 바뀝니다.
- 원격 접속은 선택 사항입니다.

알아둘 점:
- 컴퓨터가 켜져 있고 Pi Desktop과 해당 앱이 실행 중이어야 접속할 수 있습니다.
- 공식 FAQ에 따르면 한 번에 기기 하나만 연결할 수 있고, 새 기기에서 일회용 코드를 입력하면 이전 기기는 연결이 끊깁니다.
- 공식 글은 연결의 내부 기술 방식(터널 등)을 자세히 설명하지 않았습니다.
- 앱은 설치 전과 실행 때마다 보안 검사를 받지만, 각 앱의 위험은 본인 책임입니다.
- 이 기능과 노드 자체의 포트 개방은 별개입니다.

안전: 일회용 연결 코드를 남에게 알려 주지 마세요. 패스프레이즈와 비밀키는 어떤 경우에도 공유하면 안 됩니다.

## English
SoloHost Remote lets you use SoloHost apps (for example an AI agent) that run on your home or office computer from the SoloHost app in Pi Browser on your phone, even when you are away. Your computer acts as its own server, and Pi Desktop sets up the connection to the mobile SoloHost in Pi Browser.

Version needed: Pi's official post describes this for Pi Desktop 0.6.4 (published 2026-10-22). Treat the new connection method as starting with that version.

What changed:
- Earlier (around 0.6.2) you needed router changes or UPnP, and it did not work on some networks.
- From 0.6.4 it connects without opening ports on your home network.
- Users who set up remote access earlier can select "Reconnect" in the remote access screen to switch to the new method.
- Remote access is optional.

Good to know:
- Your computer must be on, with Pi Desktop and the app running.
- Per the official FAQ, only one paired device is supported at a time. Entering the one-time code on a new device disconnects the old one.
- Pi's post does not explain the technical connection method (such as a tunnel) in detail.
- Apps are security-checked before install and at each start, but each app's risk is your own.
- This is separate from the node's own port setup.

Safety: do not share one-time pairing codes. Never share your passphrase or secret key.
