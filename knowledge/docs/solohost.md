---
id: solohost
category: node
title_ko: SoloHost (노드 앱 스토어)
title_en: SoloHost (node app store)
tags: solohost, 솔로호스트, solo host, node apps, 노드 앱, docker, 도커, app store, 앱스토어, docker-compose, config_options, openclaw, hermes, ai agent, AI 에이전트
official: yes
as_of: 2026-12
summary_ko: SoloHost는 Pi Desktop 안에서 내 컴퓨터에 도커 컨테이너로 앱을 설치해 쓰는 앱 스토어입니다. 개발자는 docker-compose.yml과 config_options.yml 두 파일로 앱을 올립니다.
summary_en: SoloHost is an app store inside Pi Desktop that runs apps as Docker containers on your own computer. Developers publish with two files, docker-compose.yml and config_options.yml.
source: pi-node/solohost repository (README) | https://github.com/pi-node/solohost | 2026-10-27
source: Pi Updates: Developer Portal, SoloHost AI App Packaging, PiVerify | https://minepi.com/blog/developer-platform-updates/ | 2026-10-29
source: Release of Pi Node Version 0.6.2 and SoloHost updates | https://minepi.com/blog/pi-node-0-6-2/ | 2026-08-14
source: SoloHost updates in Pi Desktop 0.6.3 | https://minepi.com/blog/solohost-pi-desktop-0-6-3/ | 2026-09-09
source: Pi2Day 2026 announcement | https://minepi.com/blog/pi2day2026/ | 2026-06-28
---

## 한국어
SoloHost는 Pi Desktop 안에 있는 개방형 앱 프레임워크입니다. 2026년 Pi2Day에서 베타로 공개되었고, 개발자가 직접 만든 앱을 올리면 파이오니어가 자기 컴퓨터(노드 컴퓨터)에서 도커 컨테이너로 실행합니다. 처음에는 AI 에이전트처럼 로컬에서 도는 앱이 중심이었습니다. 공식 블로그는 OpenClaw, Hermes, mcp-atlassian 같은 앱을 소개했습니다.

사용자 쪽:
- Pi Desktop의 SoloHost 화면에서 앱을 고르면 개발자가 만든 설정 입력 양식이 나오고, 채워서 설치합니다.
- 인기 순위는 현재 실행 중인 사용자 수로 매겨집니다(0.6.3부터).
- 목록에 없는 비공개(unlisted) 앱도 본인 책임으로 실행할 수 있습니다.
- 사전 심사가 없는 개방형이므로 앱을 직접 판단하고 본인 책임으로 설치해야 합니다. 공식 글도 이 점을 밝힙니다.

개발자 쪽(공식 GitHub 저장소 기준):
- 공개 도커 이미지가 이미 있어야 합니다.
- docker-compose.yml은 실행할 이미지를 지정하고, config_options.yml은 설치자가 채울 설정 항목을 정의합니다.
- SoloHost에서 새 앱을 만들고 두 파일의 내용을 붙여 넣으면 됩니다. 폴더나 zip 업로드는 필요 없습니다.
- 앱 상태는 초안, 비공개, 공개로 정할 수 있습니다.
- 2026년 10월에는 AI 코딩 도우미가 두 파일을 만들고 검증해 주는 "SoloHost Package" 스킬이 저장소에 추가되었습니다.

안전: 앱은 설치 전과 실행 때마다 자기 파일과 네트워크만 접근하는지 검사받는다고 공식 글이 설명하지만, 위험이 0은 아닙니다. 앱이 패스프레이즈나 비밀키를 요구하면 설치하지 마세요.

## English
SoloHost is an open app framework inside Pi Desktop. It was released in beta at Pi2Day 2026. Developers list apps, and Pioneers run them as Docker containers on their own node computer. The early focus was locally run apps such as AI agents. Pi's blog has featured apps like OpenClaw, Hermes and mcp-atlassian.

For users:
- Pick an app in the SoloHost screen of Pi Desktop, fill in the settings form the developer defined, and install.
- App rankings are based on how many people are running an app right now (since 0.6.3).
- Unlisted apps can also be run at your own discretion.
- There is no pre-publication review, so you must judge each app yourself and install at your own risk. Pi's own posts say this.

For developers (per the official GitHub repository):
- You need an app that already exists as a public Docker image.
- docker-compose.yml points to the image to run, and config_options.yml defines the settings the installer fills in.
- Create a new app in SoloHost and paste the contents of both files. No folder or zip upload is needed.
- An app can be set to draft, unlisted or listed.
- In October 2026 a SoloHost Package skill was added to the repository so AI coding assistants can generate and validate the two files.

Safety: Pi says apps are checked before install and at every start so they can only reach their own files and network, but risk is not zero. Do not install an app that asks for your passphrase or secret key.
