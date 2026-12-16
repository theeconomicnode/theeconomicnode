# Translation review: /ko/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `d21362722845f4a30734515a249e3e7b23b19ae2cafca541f2ef14f9195d2de6`; 8903 tokens in, 4396 out; about $0.03.

## Verdict

Only after the fixes below. Two passages need to state the limits of the data more precisely: what a transaction reveals about a change of ownership, and how long a node’s mempool view lasts.

## Findings

- **F1** (major, segment 27): “무엇이 한쪽에서 다른 쪽으로 넘어갔는지” can be read as what moved on-chain. “What changed hands” refers to what actually changed ownership, not merely what moved in the transaction.  
  Proposed fix: 누가, 왜, 어디에서 보냈는지, 또는 실제로 무엇의 소유권이 넘어갔는지는 기록하지 않습니다.
- **F2** (critical, segment 37): “그 노드가 현재 파악하고 있는 대기 트랜잭션만 보여 줄 뿐” conveys that the view is current and specific to the node, but does not explicitly retain the limitation that the view itself is temporary.  
  Proposed fix: 한 노드의 mempool은 그 노드에 보이는 대기 트랜잭션의 일시적인 목록일 뿐, 완전한 과거 기록은 아닙니다.

## Could not verify

Nothing listed.
