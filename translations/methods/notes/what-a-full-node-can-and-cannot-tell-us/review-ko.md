# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `51791365bb8cafb585b8940e59409923bfd98d1edbb98112b6081605934cf962`; 6976 tokens in, 3604 out; about $0.02.

## Verdict

Only after the fixes below. Segment 5 should make clear that the node’s records are the basis for inference, and segment 17 should retain the English definition of the mempool.

## Findings

- **F1** (major, segment 5): “노드에서 추론만 할 수 있는 것” can read as what can only be inferred on the node. “Inferred from it” identifies the node’s records as evidence for the inference, not where the inference happens.  
  Proposed fix: 노드의 기록을 바탕으로 추론만 할 수 있는 것
- **F2** (major, segment 17): “자신의 멤풀에 있는 트랜잭션을 그 트랜잭션이 확인을 기다리는 동안에만” assumes readers already know what a mempool is. The English explicitly identifies the transactions waiting for confirmation as the node’s mempool.  
  Proposed fix: 노드는 확인을 기다리는 트랜잭션(즉, 자기 멤풀에 있는 트랜잭션)을 대기 중에만 볼 수 있으며, 그 이력은 보관하지 않습니다.

## Could not verify

- Segment 35: The English does not clearly identify whether “it” in “the machine it runs on” refers to the full node or the data extraction process. The Korean “그것이” leaves the same question open.
