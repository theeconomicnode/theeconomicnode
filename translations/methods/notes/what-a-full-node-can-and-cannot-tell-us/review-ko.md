# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bf69aec753f59771d78076fa5cf8e4f6057bf7f94238b9a912c6ed0ff921d8ba`; 8524 tokens in, 3605 out; about $0.03.

## Verdict

Only after the fixes below. The ownership paragraph can be read as predicting future control rather than inferring who currently controls the coins, and the final scope statement needs to name what runs on the hardware it does not describe.

## Findings

- **F1** (major, segment 21): “함께 통제될 가능성이 높은 코인” can read as coins likely to come under common control in the future. The English describes a heuristic for grouping coins that are probably already under common control.  
  Proposed fix: 경험칙으로 같은 주체가 통제하고 있을 가능성이 높은 코인을 묶을 수는 있지만
- **F2** (major, segment 35): “그것이 실행되는 기계” points most readily to the data extraction just mentioned. If the English “it” refers to the full node, as the paragraph suggests, this misdirects the reader about which hardware the note does not describe.  
  Proposed fix: If “it” refers to the full node: “우리가 데이터를 어떻게 추출하는지는 자세히 설명하지 않으며, 풀 노드를 구동하는 기계에 대해서는 전혀 설명하지 않습니다.”

## Could not verify

- Segment 35: The English does not explicitly say whether “it” in “the machine it runs on” means the full node or the data extraction process.
