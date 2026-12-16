# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `68fc2593ca7670d1d9450e2dca5665c71134f04390f189303ea2dad705ae9a0c`; 6963 tokens in, 2999 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make the direction of the timestamp limit unambiguous and preserve the full scope of the limitation on mempool history.

## Findings

- **F1** (major, segment 16): “네트워크 시간보다 두 시간 넘게 앞서지 않음” can be read as a limit on how much earlier the timestamp may be. The English sets an upper bound of two hours after the network time.  
  Proposed fix: 네트워크 시간에 두 시간을 더한 시각을 넘지 않음
- **F2** (critical, segment 17): “그 대기 이력은 보관하지 않습니다” can suggest that the node discards only records of the transactions’ time in the queue. The English says it keeps no history of the unconfirmed transactions it saw in its mempool.  
  Proposed fix: 멤풀에서 본 미확인 트랜잭션의 이력은 보관하지 않습니다.

## Could not verify

- Segment 35: The English does not explicitly identify whether “it” in “the machine it runs on” refers to the full node or the data extraction process. The Korean leaves the referent unspecified as well.
