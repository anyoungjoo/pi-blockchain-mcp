---
id: pi-consensus
category: technology
title_ko: 파이 합의 방식 (SCP)
title_en: Pi consensus (SCP)
tags: consensus, 합의, scp, stellar consensus protocol, 스텔라 합의 프로토콜, fba, federated byzantine agreement, quorum slice, 쿼럼 슬라이스, security circle, 시큐리티 서클, trust graph, 신뢰 그래프, proof of work, 작업증명
official: yes
as_of: 2026-12
summary_ko: 파이는 작업증명 대신 스텔라 합의 프로토콜(SCP) 기반의 연합 비잔틴 합의를 씁니다. 각 노드가 신뢰하는 노드 그룹을 고르며, 시큐리티 서클이 만든 신뢰 그래프가 이를 돕습니다.
summary_en: Pi uses a federated Byzantine agreement based on the Stellar Consensus Protocol instead of proof of work. Each node picks trusted nodes, and the trust graph from Security Circles helps with that choice.
source: Pi Cryptocurrency White Paper | https://minepi.com/white-paper/ | 2021-12-28
source: Pi Node page | https://minepi.com/pi-node/ | 2026-12-19
source: Stellar Consensus Protocol (Stellar docs) | https://developers.stellar.org/docs/learn/fundamentals/stellar-consensus-protocol | 2026-12-19
---

## 한국어
블록체인은 "다음 장부 페이지에 어떤 거래를 적을지"를 모두가 같은 결론으로 정해야 합니다. 이 과정을 합의라고 부릅니다. 비트코인은 연산 경쟁(작업증명)으로 정하지만, 파이는 그렇지 않습니다. 휴대폰 채굴 앱은 연산으로 블록을 만드는 것이 아닙니다.

파이는 스텔라 합의 프로토콜(SCP)을 바탕으로 한 연합 비잔틴 합의(FBA)를 사용한다고 백서와 노드 페이지가 설명합니다. 쉽게 말하면 이렇습니다.
- 각 노드는 "내가 믿는 노드 그룹"을 스스로 고릅니다. 이를 쿼럼 슬라이스라고 합니다.
- 서로의 슬라이스가 충분히 겹치는 큰 그룹(쿼럼)이 같은 결론에 도달하면 장부가 확정됩니다.
- 합의는 후보 거래 묶음을 제안하는 단계(지명)와, 하나로 확정하는 단계(투표)를 거칩니다.
- 스텔라 문서에 따르면 SCP는 서로 다른 장부가 생기지 않는 안전성을 우선하므로, 합의가 안 모이면 잠시 멈출 수 있습니다.

파이의 특징은 시큐리티 서클입니다. 사용자들이 서로 신뢰하는 관계로 만든 "신뢰 그래프"를 노드가 슬라이스를 고르는 참고 자료로 쓴다고 백서는 설명합니다. 그래서 파이 앱의 시큐리티 서클이 합의 설계와 연결되어 있습니다.

노드 종류에 따라 역할이 다릅니다. 일반 노드는 검증과 거래 제출을 하고, 합의에 참여하는 것은 슈퍼노드로 안내됩니다. 현재 실제 슈퍼노드 구성은 공식 자료에서 확인되지 않았습니다.

참고: 합의는 "노드를 돌리면 코인을 얻는다"는 이야기와는 다른 주제입니다. 패스프레이즈는 합의와 아무 관련이 없으니 누구에게도 알려 주지 마세요.

## English
A blockchain needs everyone to agree on which transactions go on the next page of the ledger. That step is called consensus. Bitcoin settles it through computing races (proof of work), but Pi does not. The phone mining app does not create blocks by computation.

Pi's whitepaper and node page say Pi uses a federated Byzantine agreement (FBA) built on the Stellar Consensus Protocol (SCP). In simple terms:
- Each node chooses for itself a group of nodes it trusts. This is called a quorum slice.
- When a larger group (a quorum) whose slices overlap enough reaches the same conclusion, the ledger is finalized.
- Agreement runs in two phases: proposing candidate sets of transactions (nomination), then locking in one result (ballot voting).
- According to Stellar's documentation, SCP favors safety, meaning no conflicting ledgers, so it may pause briefly if agreement cannot be reached.

What is specific to Pi is Security Circles. The whitepaper says the trust graph built from users' trust relationships helps nodes choose their slices, which links the Security Circle in the Pi app to the consensus design.

Roles differ by node type. Regular nodes verify and submit transactions, while consensus participation is described for supernodes. The current real supernode setup could not be verified in the official material checked.

Note: consensus is a different topic from "run a node and get coins". Your passphrase has nothing to do with consensus, so never share it.
