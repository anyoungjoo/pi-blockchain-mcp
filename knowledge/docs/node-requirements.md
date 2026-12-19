---
id: node-requirements
category: node
title_ko: 노드 요구사항과 포트
title_en: Node requirements and ports
tags: node requirements, 노드 요구사항, 노드 사양, 포트, port, 31400, 31409, docker, 도커, uptime, 업타임, port forwarding, 포트 포워딩, upnp, 방화벽, firewall, 노드 문제
official: yes
as_of: 2026-12
summary_ko: 노드는 항상 켜져 있고 인터넷이 안정적이며 포트가 열려 있을수록 유리합니다. 공식 백서는 TCP 31400-31409 포트를 언급하지만, 최신 버전은 자동 포트 설정과 점검 기능을 제공합니다.
summary_en: A node works best when it is always on, has a stable connection and reachable ports. The whitepaper names ports 31400-31409, and recent versions add automatic port setup and checks. Exact hardware minimums are not given in the official pages checked.
source: Pi Node page | https://minepi.com/pi-node/ | 2026-12-19
source: Pi Cryptocurrency White Paper (ports 31400-31409) | https://minepi.com/white-paper/ | 2021-12-28
source: Release of Pi Node Version 0.6.2 (UPnP, port checker) | https://minepi.com/blog/pi-node-0-6-2/ | 2026-08-14
source: Pi Desktop Version 0.6.4 | https://minepi.com/blog/solohost-pi-desktop-0-6-4/ | 2026-10-22
source: Node Version 0.5.4 (open port verification) | https://minepi.com/blog/pi-node-0-5-4/ | 2025-11-06
---

## 한국어
공식 노드 페이지가 말하는 선정 기준은 24시간에 가까운 가동 시간, 빠르고 안정적인 인터넷, 충분한 CPU와 메모리, 그리고 라우터 포트를 열 수 있는 능력입니다. 구체적인 최소 사양 숫자는 공식 페이지에서 확인되지 않았습니다. 페이지의 권장 사양 표는 이미지였습니다.

운영체제: 공식 페이지는 윈도우, 맥, 리눅스용 Pi Desktop을 안내합니다. 노드 블록체인은 도커(Docker) 컨테이너로 실행되므로 도커 환경이 필요한 것으로 알려져 있으며, 앱이 설치 단계에서 안내합니다.

포트: 공식 백서는 노드가 TCP 31400~31409 범위의 포트를 쓰며 다른 노드가 그 포트로 접속한다고 설명합니다. 이 범위는 2019년 백서 기준이므로 현재 앱의 포트 점검 화면이 안내하는 값을 우선 따르세요. 열려 있는 포트는 보상 계산에도 쓰이는 요소로 설명됩니다.

최근 변화:
- 버전 0.5.4(2025-11): 열린 포트 확인 방식이 개선되었습니다.
- 버전 0.6.2(2026-08): 호환되는 공유기에서는 UPnP로 포트를 자동으로 열고, 포트 확인용 컨테이너가 포함되었습니다.
- 버전 0.6.4(2026-10): SoloHost 원격 접속은 포트를 열지 않아도 되지만, 노드 자체의 포트 개방과는 별개입니다.

흔한 문제: 컴퓨터가 절전 모드로 들어가 가동 시간이 줄어드는 경우, 공유기 설정이나 방화벽 때문에 포트가 닫힌 경우, 도커가 꺼져 있는 경우가 대표적입니다. 앱을 최신 버전으로 유지하세요.

안전: 노드 설정 중 패스프레이즈나 비밀키를 요구하는 곳은 없습니다. 절대 공유하지 마세요.

## English
Pi's official node page lists these selection factors: uptime close to 24/7, a fast and stable connection, adequate CPU and memory, and the ability to open ports on your router. Exact minimum hardware numbers are not given in the official pages checked; the recommendation table on the page is an image.

Operating systems: the official page offers Pi Desktop for Windows, Mac and Linux. The node blockchain runs in Docker containers, so a working Docker setup is needed, and the app guides you through it at install time.

Ports: the official whitepaper says nodes use TCP ports 31400 to 31409 so other nodes can reach them. That is from the 2019 whitepaper, so follow the values shown by the current app's port check first. Open ports are described as one factor in the reward calculation.

Recent changes:
- Version 0.5.4 (2025-11): improved open-port verification.
- Version 0.6.2 (2026-08): on compatible routers the node can open ports automatically through UPnP, and a port checker container was added.
- Version 0.6.4 (2026-10): SoloHost remote access no longer needs open ports, which is separate from the node's own port setup.

Common problems: the computer sleeps and lowers uptime, ports are closed by router or firewall settings, or Docker is not running. Keep the app updated.

Safety: node setup never needs your passphrase or secret key. Never share them.
