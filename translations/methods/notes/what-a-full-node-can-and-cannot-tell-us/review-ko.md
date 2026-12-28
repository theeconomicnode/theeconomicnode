# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a3b630d450b814ec8d15f55c8951845cb224bd32aeb5fcd09cefa1b2d2121b07`; 8535 tokens in, 3864 out; about $0.03.

## Verdict

Only after the fix below. The translation adds a single-source restriction to how the studies label claims, which the English does not state.

## Findings

- **F1** (major, segment 26): “중 하나입니다” tells readers that each claim rests on exactly one of the listed evidence types. The English lists the types used to label claims without saying they are mutually exclusive.  
  Proposed fix: 우리 연구는 중요한 주장마다 그 근거를 표시합니다. 근거 유형은 <b>노드 데이터</b>, <b>대리 지표</b>, <b>외부 데이터셋</b>입니다(<a href="/methods/">우리 방법이 작동하는 방식</a>). 글은 대리 지표나 외부 결과를 직접 관찰한 것처럼 제시하지 않습니다.

## Could not verify

- Segment 35: In “the machine it runs on,” the English does not make clear whether “it” refers to the full node or the data extraction process. The Korean chooses the full node.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation should distinguish the fee amount from the type of fee, make clear that a transfer can be between wallets belonging to the same person, and preserve both what the cited study reconstructed and what it could not learn from the record.

- **F2** (major, segment 5): “어떤 수수료가 지불되었는지” asks what kind of fee was paid. The English refers to how much was paid.  
  Proposed fix: 비트코인의 공개 기록은 비트코인이 얼마나 옮겨졌는지, 수수료로 얼마가 지불되었는지, 대략 언제 옮겨졌는지를 알려 줍니다.
- **F3** (major, segment 6): “일정한 양” can imply a fixed quantity, which the English does not say. “어떤 수수료” again suggests a type of fee rather than the amount paid.  
  Proposed fix: <b>예시:</b> 기록은 어느 날 특정 금액의 비트코인이 옮겨졌다는 사실과 그때 수수료로 얼마가 지불되었는지를 보여 줍니다.
- **F4** (major, segment 8): “우리의 연구가 아니며” can be read as denying that the work is the authors’ own. The English distinguishes this page from their study publications.  
  Proposed fix: 이 페이지는 우리가 발표하는 연구 중 하나가 아니며, 새로운 발견을 보고하지 않습니다.
- **F5** (major, segment 24): In “코인은 자기 지갑 사이에서,” “자기” appears to refer to the coin. The point is that both wallets belong to the same person.  
  Proposed fix: 아무도 비트코인을 팔지 않아도, 누군가 자신의 두 지갑 사이에서 코인을 옮길 수 있습니다. 그렇게 옮기면 그 코인의 나이가 초기화됩니다.
- **F6** (critical, segment 38): “미지출 비트코인의 모든 양” can be read as the total quantity of unspent bitcoin. The study reconstructed each individual unspent amount.  
  Proposed fix: 이 연구는 비트코인의 공개 기록을 바탕으로 아직 지출되지 않은 비트코인의 개별 금액을 하나하나 재구성했습니다.
- **F7** (critical, segment 38): “그 기록이 알려 주지 못한 것도 밝힙니다” can imply that the study reveals information missing from the record. The English says the study explains what it could not learn from the record.  
  Proposed fix: 또한 그 기록으로는 무엇을 알 수 없었는지도 설명합니다.
