---
id: howto-solohost-apps
category: node
title_ko: 사용법: SoloHost 앱 설치하고 휴대폰에서 열기
title_en: How to: Install SoloHost apps and open them from your phone
tags: 사용법, 방법, how to, solohost, 솔로호스트, 앱 설치, install app, discover solohost apps, running apps, 실행 중인 앱, remote access, 원격 접속, reachable, reconnect, 앱 삭제, delete app, 앱 업데이트, update app, 설정 양식, settings form, unlisted, 비공개 앱, my apps, pi desktop, 노드 앱, node app, 도커, docker
official: yes
as_of: 2026-12
summary_ko: Pi Desktop의 Discover SoloHost Apps에서 앱을 고르고 Install을 눌러 설정 양식을 채우면, 앱이 내 컴퓨터에서 실행되고 Running apps에 나타납니다. Remote Access를 켜면 휴대폰의 Pi Browser에서도 열 수 있습니다. 앱은 다른 개발자가 만든 것이니 직접 판단하고 설치하세요.
summary_en: In Pi Desktop, pick an app in Discover SoloHost Apps, press Install and fill in its settings form; the app then runs on your computer and appears under Running apps. Turn on Remote Access to open it from Pi Browser on your phone. Apps are made by other developers, so judge each one before installing.
source: Pi Desktop 0.6.4 (easier remote access, app protections) | https://minepi.com/blog/solohost-pi-desktop-0-6-4/ | 2026-10-23
source: SoloHost Updates & Pi Desktop 0.6.3 (ranking, My Apps) | https://minepi.com/blog/solohost-pi-desktop-0-6-3/ | 2026-09-09
source: Pi Node 0.6.2 Release (unlisted apps, app states) | https://minepi.com/blog/pi-node-0-6-2/ | 2026-08-14
source: pi-node/solohost repository | https://github.com/pi-node/solohost | 2026-10-27
source: Pi Desktop 0.6.3 앱 화면 직접 확인(메뉴 이름·위치만) | https://minepi.com/pi-node/ | 2026-12-20
---

## 한국어
SoloHost는 Pi Desktop이 깔린 내 컴퓨터를 작은 서버처럼 써서 앱을 돌리는 기능입니다. 앱을 설치하고, 열고, 지우고, 휴대폰에서 여는 순서를 정리했습니다. 2026-12 기준이며, 메뉴 이름은 Windows용 Pi Desktop 0.6.3에서 확인했습니다.

### 어디서 여나
- 앱 찾기: Pi Desktop 왼쪽 메뉴 → SoloHost 아래 Discover SoloHost Apps
- 설치한 앱: 같은 메뉴의 Running apps
- 휴대폰 연결 설정: SoloHost 아래 Remote Access
- 휴대폰: Pi Browser에서 SoloHost를 열고 Pi 계정으로 로그인

### 따라 하기
1. Pi Desktop을 최신으로 업데이트합니다. 0.6.4(2026-10)부터는 휴대폰 연결에 공유기 설정이 필요 없습니다.
2. Discover SoloHost Apps에서 앱 카드를 고릅니다. 커뮤니티 앱은 지금 실행 중인 사람 수로 순위가 매겨집니다(0.6.3부터).
3. 앱 화면에서 설명, 만든 사람, 요구하는 설정을 읽고 Install을 누릅니다.
4. 짧은 설정 양식을 채웁니다. 항목은 앱마다 다르고, 비워 둬도 되는 칸도 있습니다. API 키 같은 값을 넣으면 그 값은 내 컴퓨터의 그 앱으로 들어갑니다.
5. 앱을 내려받아 실행할 때까지 기다립니다. 끝나면 Running apps에 나타나고, 누르면 앱 화면이 Pi Desktop 안에서 열립니다.
6. 휴대폰에서 쓰려면 Remote Access를 켭니다. 앱 옆에 Reachable이 보이면 휴대폰의 Pi Browser에서 SoloHost를 열어 같은 계정으로 로그인한 뒤 앱을 엽니다. 예전 방식으로 설정했던 사람은 Reconnect를 누르면 새 연결로 바뀝니다(0.6.4 공지).
7. 새 버전이 나왔을 때: 이번에 확인한 화면에는 따로 업데이트 버튼이 없어서, Running apps에서 Delete app으로 지운 뒤 다시 설치했습니다. 설정은 다시 넣어야 할 수 있습니다.
8. 더 쓰지 않는 앱은 Running apps에서 Delete app으로 지웁니다.

### 화면 용어
- Discover SoloHost Apps: 설치할 수 있는 앱 목록입니다.
- Running apps: 이 컴퓨터에 설치된 앱입니다.
- Remote Access / Reachable: 휴대폰 연결 스위치와, 휴대폰에서 열 수 있는 상태라는 표시입니다.
- My Apps: 내가 올린 앱을 보는 곳으로, 개발자용입니다(0.6.3).
- 비공개(unlisted) 앱: 목록에 오르지 않은 앱으로, 주소를 아는 사람이 본인 판단으로 실행합니다(0.6.2).

### 주의할 점
- 앱은 코어팀이 아니라 다른 개발자가 만들고, 내 컴퓨터에서 돌아갑니다. 0.6.4부터 앱이 자기 파일과 네트워크만 쓰는지 설치 전과 실행할 때마다 검사하지만, 공식 글도 앱을 스스로 판단하고 본인 책임으로 설치하라고 합니다.
- 24단어 패스프레이즈나 비밀키를 요구하는 앱은 설치하지 마세요.
- 원격 접속은 원하는 사람만 켜는 선택 기능입니다. 컴퓨터가 꺼지거나 잠들면 휴대폰에서도 앱이 열리지 않습니다.
- 앱마다 CPU, 메모리, 디스크를 씁니다. 너무 많이 설치하면 노드가 느려질 수 있습니다.
- 개발자용 설명 → solohost 항목, 휴대폰 연결 원리 → solohost-remote 항목

### Wallet AI Mate로 확인하기
- Wallet AI Mate도 SoloHost 앱입니다. Discover SoloHost Apps에서 Wallet AI Mate를 설치하면 노드 컴퓨터에서 지갑 조회와 Pi 백과를 쓸 수 있고, Remote Access로 휴대폰에서도 열 수 있습니다.
- 노드 없이 쓰려면 휴대폰 Pi Browser 주소나 AI 연결을 이용하세요 → howto-wallet-mate

## English
SoloHost lets the computer running Pi Desktop act as a small server for apps. These are the steps to install apps, open them, delete them and reach them from your phone. This is as of 2026-12; menu names were checked in Pi Desktop 0.6.3 for Windows.

### Where to open it
- Find apps: Pi Desktop left menu → under SoloHost, Discover SoloHost Apps
- Installed apps: Running apps in the same menu
- Phone connection: Remote Access under SoloHost
- On the phone: open SoloHost in Pi Browser and sign in with your Pi account

### Step by step
1. Update Pi Desktop. Since 0.6.4 (2026-10), connecting from your phone no longer needs any router setup.
2. Pick an app card in Discover SoloHost Apps. Community apps are ranked by how many people are running them right now (since 0.6.3).
3. On the app's page, read the description, who made it and which settings it asks for, then press Install.
4. Fill in the short settings form. The fields differ by app, and some can be left empty. If you enter a value such as an API key, it goes to that app on your computer.
5. Wait while the app downloads and starts. It then appears under Running apps; select it and the app's screen opens inside Pi Desktop.
6. To use it from your phone, turn on Remote Access. When the app shows Reachable, open SoloHost in Pi Browser on your phone, sign in with the same account and open the app. If you set up remote access the old way, pressing Reconnect switches you to the new connection (0.6.4 announcement).
7. When a new version comes out: the screens checked for this entry had no separate update button, so the app was removed with Delete app under Running apps and installed again. You may need to fill in the settings again.
8. Remove an app you no longer use with Delete app under Running apps.

### Terms on the screen
- Discover SoloHost Apps: the list of apps you can install.
- Running apps: the apps installed on this computer.
- Remote Access / Reachable: the phone-connection switch, and the sign that an app can be opened from your phone.
- My Apps: where developers see the apps they published (0.6.3).
- Unlisted app: an app not shown in the list, which people who know its address can run at their own judgment (0.6.2).

### Watch out
- Apps are made by other developers, not the Core Team, and they run on your computer. Since 0.6.4, Pi Desktop checks before installing and at every start that an app can reach only its own files and network, but the official post still says to assess each app yourself and install at your own risk.
- Do not install an app that asks for your 24-word passphrase or a secret key.
- Remote access is optional; you turn it on only if you want it. If the computer is off or asleep, the app will not open on your phone either.
- Every app uses processor, memory and disk. Installing too many can slow your node down.
- For developers → solohost; how the phone connection works → solohost-remote

### Check it with Wallet AI Mate
- Wallet AI Mate is itself a SoloHost app. Install it from Discover SoloHost Apps to look up wallets and read the Pi Guide on your node computer, and open it from your phone with Remote Access.
- To use it without a node, open its Pi Browser address on your phone or connect it to an AI → howto-wallet-mate
