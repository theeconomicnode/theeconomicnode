# Translation review: /ko/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `618bf999d24c3333005dacb59210ca30c0e18d999d4d05bc7e77884ec6bbbaa9`; 8949 tokens in, 3339 out; about $0.03.

## Verdict

Only after the fixes below. The Korean needs to clarify where the two outputs go in the change example, what the dollar amount describes in the batching example, and what classifying transactions by shape can establish.

## Findings

- **F1** (major, segment 11): “수취인에게 가는 30,000과, 나머지에서 수수료를 뺀 뒤 자기 자신에게 돌아오는 출력” pairs an amount with an output and leaves “자기 자신” without a clear referent. The English specifies two outputs: one to the recipient and one carrying the remainder after the fee back to the sending wallet.  
  Proposed fix: 하나는 수취인에게 가는 30,000 sats짜리 출력이고, 다른 하나는 수수료를 뺀 나머지 금액을 원래 지갑으로 돌려보내는 출력입니다.
- **F2** (major, segment 24): “달러 기준 금액으로 일괄 처리된 출금” can be read as saying that the dollar amount was the basis for batching. The English describes the amounts of the withdrawals, not how they were grouped.  
  Proposed fix: 단지 달러 기준 금액으로 이루어진 출금 중 일괄 처리된 건수가 늘었다는 뜻일 수도 있습니다.
- **F3** (major, segment 26): “형태는 구성의 범위를 좁혀 줄 뿐” leaves unclear what mix is narrowed. The point is that grouping transactions by shape narrows the mix within each group without revealing the purpose of an individual transaction.  
  Proposed fix: 형태별로 분류하면 각 그룹에 섞이는 트랜잭션의 유형 범위는 좁아지지만, 개별 트랜잭션의 목적은 알 수 없습니다.

## Could not verify

- The table rows and Python script referenced in the note were not included in the supplied segments, so their translation could not be checked.
