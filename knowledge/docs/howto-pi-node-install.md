---
id: howto-pi-node-install
category: node
title_ko: 사용법: Pi Desktop을 설치하고 노드 켜 두기
title_en: How to: Install Pi Desktop and keep your node running
tags: 사용법, 방법, how to, pi desktop, 파이 데스크톱, pi node, 파이 노드, 노드 설치, install node, 노드 켜기, run a node, 다운로드, download, 윈도우, windows, 맥, mac, 리눅스, linux, 도커, docker, 포트, port, upnp, 포트 점검, port checker, 노드 보너스, node bonus, 업데이트, update, smartscreen, 가동 시간, uptime, 절전, sleep
official: yes
as_of: 2026-12
summary_ko: 공식 노드 페이지에서 Pi Desktop을 받아 설치하고, Pi 계정으로 로그인한 뒤 Pi Node 탭의 안내대로 필요한 구성 요소를 설치해 노드를 켭니다. 오래 켜 두고, 포트 점검 결과를 확인하고, 앱을 최신으로 유지하는 것이 핵심입니다.
summary_en: Download Pi Desktop from the official Node page, sign in with your Pi account, follow the Pi Node tab to install what it needs, and switch the node on. The keys are long uptime, an open port as shown by the port checker, and keeping the app up to date.
source: Pi Node page | https://minepi.com/pi-node/ | 2026-12-20
source: Node Version 0.5.4 (app renamed Pi Desktop, open port verification) | https://minepi.com/blog/pi-node-0-5-4/ | 2025-11-06
source: Pi Node 0.6.2 Release (UPnP and port checker) | https://minepi.com/blog/pi-node-0-6-2/ | 2026-08-14
source: SoloHost Updates & Pi Desktop 0.6.3 | https://minepi.com/blog/solohost-pi-desktop-0-6-3/ | 2026-09-09
source: Pi Desktop 0.6.4 | https://minepi.com/blog/solohost-pi-desktop-0-6-4/ | 2026-10-23
source: How do I mine more Pi coins? (FAQ) | https://minepi.com/faqs/how-do-i-mine-more-pi-coins/ | 2026-12-19
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
컴퓨터에 Pi Desktop을 설치해 파이 노드를 켜는 순서입니다. Pi Desktop은 예전 이름이 Pi Node였고(2025-11 공지), 0.6.3부터 버전도 Pi Desktop으로 부릅니다. 2026-12 기준이며, 메뉴 이름은 Windows용 Pi Desktop 0.6.3에서 확인했습니다.

### 어디서 여나
- 내려받기: 공식 노드 페이지(minepi.com/pi-node)의 Windows·Mac·Linux 링크
- 설치 뒤 왼쪽 메뉴: Pi App(휴대폰 앱과 비슷한 화면), App Studio, Pi Node
- 노드 상태와 설정: 왼쪽 메뉴 → Pi Node

### 따라 하기
1. 공식 노드 페이지에서 내 운영체제용 Pi Desktop을 받습니다. 다른 사이트나 메신저로 받은 설치 파일은 쓰지 마세요.
2. 설치합니다. Windows에서는 Microsoft Defender SmartScreen 경고가 뜰 수 있다고 공식 페이지가 설명합니다. 많은 사람이 한꺼번에 받는 새 앱이라 생기는 경고입니다. 파일을 공식 페이지에서 받았는지 한 번 더 확인하고 진행하세요.
3. Pi 앱 계정으로 로그인합니다. Pi App 메뉴에서는 휴대폰처럼 채굴, 채팅 등을 쓸 수 있습니다.
4. 왼쪽의 Pi Node를 열고 화면 안내대로 필요한 구성 요소를 설치합니다. 노드의 블록체인 부분은 도커 컨테이너로 돌아갑니다.
5. 노드를 켜고 컴퓨터를 켜 둡니다. 공식 페이지는 백그라운드로 편한 만큼 켜 두라고 하면서도, 선정 기준으로 가동 시간(24시간에 가까울수록), 빠르고 안정적인 인터넷, 포트 개방, 충분한 CPU·메모리를 꼽습니다.
6. 포트를 확인합니다. 0.6.2(2026-08)부터 맞는 공유기에서는 UPnP로 포트를 자동으로 열고, 포트 점검 기능도 들어 있습니다. 닫혀 있다고 나오면 공유기나 방화벽 설정을 확인하세요.
7. 앱을 최신으로 유지합니다. 새 버전은 공식 블로그에 공지되며, 2026-10의 0.6.4가 이 글을 쓸 때 확인한 최신 공지입니다.
8. 채굴 화면의 채굴 속도에서 노드 보너스가 붙는지 봅니다. 공식 FAQ는 노드를 돌리면 채굴 속도에 보너스가 붙는다고 설명합니다 → howto-mining-rate-screen

### 화면 용어
- Pi Node: 노드를 켜고 끄고 상태를 보는 메뉴입니다.
- 포트(port): 다른 노드가 내 컴퓨터에 접속하는 통로입니다.
- UPnP: 공유기가 포트를 자동으로 열어 주는 기능입니다. 공유기마다 지원 여부가 다릅니다.
- 노드 보너스: 노드를 운영하면 채굴 속도에 더해지는 보상입니다. 정확한 계산식은 공개되지 않았습니다 → node-rewards 항목

### 주의할 점
- 노드 설치나 설정 어디에서도 24단어 패스프레이즈나 비밀키를 묻지 않습니다. 묻는다면 가짜입니다.
- 컴퓨터가 절전 모드로 들어가면 노드가 멈춥니다. 오래 켜 둘 컴퓨터라면 전원 설정을 확인하세요.
- 노트북은 발열과 전기 사용이 늘 수 있습니다. 회사나 공용 컴퓨터에는 설치하지 마세요.
- 공식 노드 페이지의 선정 단계 설명은 테스트넷 초기에 쓴 부분이 많아, 지금과 다를 수 있습니다.
- 자세한 요구 사항 → node-requirements 항목, 노드 소개 → pi-node 항목

### Wallet AI Mate로 확인하기
- '네트워크 상태'를 조회하면 메인넷의 최신 블록과 프로토콜 버전을 볼 수 있습니다. 내 노드 화면의 블록 번호가 크게 뒤처지는지 비교해 보세요.
- 노드가 있으면 Wallet AI Mate를 SoloHost 앱으로 설치해 쓸 수도 있습니다 → howto-solohost-apps

## English
These are the steps to run a Pi Node by installing Pi Desktop on a computer. Pi Desktop used to be called Pi Node (renamed in the 2025-11 announcement), and from 0.6.3 its releases are also numbered as Pi Desktop versions. This is as of 2026-12; menu names were checked in Pi Desktop 0.6.3 for Windows.

### Where to open it
- Download: the Windows, Mac and Linux links on the official Node page (minepi.com/pi-node)
- After installing, the left menu shows: Pi App (a screen similar to the phone app), App Studio and Pi Node
- Node status and settings: left menu → Pi Node

### Step by step
1. Download Pi Desktop for your operating system from the official Node page. Do not use installers from other sites or ones sent in chat.
2. Install it. The official page notes that on Windows, Microsoft Defender SmartScreen may show a warning, because a new app is suddenly being installed by very many people. Check once more that the file came from the official page, then continue.
3. Sign in with your Pi app account. The Pi App menu works much like the phone app, with mining, chat and more.
4. Open Pi Node in the left menu and install what it asks for, following the instructions on screen. The blockchain part of the node runs in Docker containers.
5. Switch the node on and leave the computer running. The official page says to keep it running in the background as much as you are comfortable with, but its selection criteria are uptime (the closer to 24/7 the better), a fast and stable internet connection, an open port, and enough processor and memory.
6. Check the port. Since 0.6.2 (2026-08), Pi Desktop opens the ports automatically with UPnP on routers that support it, and it includes a port checker. If it reports the port as closed, check your router or firewall settings.
7. Keep the app up to date. New versions are announced on the official blog; 0.6.4 (2026-10) was the latest announcement when this was written.
8. In the mining app, check whether a node bonus shows up in your mining rate. The official FAQ says running a node adds a bonus to your mining rate → howto-mining-rate-screen

### Terms on the screen
- Pi Node: the menu where you switch the node on or off and see its status.
- Port: the door other nodes use to connect to your computer.
- UPnP: a router feature that opens ports automatically. Not every router supports it.
- Node bonus: a reward added to your mining rate for running a node. The exact formula has not been published → node-rewards

### Watch out
- Nothing in node setup asks for your 24-word passphrase or a secret key. Anything that does is fake.
- If the computer goes to sleep, the node stops. Check the power settings on a computer you plan to leave running.
- Laptops may run warmer and use more power. Do not install it on a work or shared computer.
- Much of the selection-process text on the official Node page was written for the early Testnet and may no longer match how things work today.
- Detailed requirements → node-requirements; what a node is → pi-node

### Check it with Wallet AI Mate
- Look up "Network status" to see the latest Mainnet block and protocol version, and compare it with the block number your node shows to see whether it has fallen far behind.
- With a node you can also install Wallet AI Mate itself as a SoloHost app → howto-solohost-apps
