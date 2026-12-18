# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `99136c606883bb56ffe917331797c9dec001650447d6acaac8eb9f1d14131f0b`; 8533 tokens in, 3026 out; about $0.02.

## Verdict

Only after the fixes below. The Korean needs to preserve the distinction between joint control and control by a single entity, and to describe what the project publishes and how it groups those data without introducing a misleading implication.

## Findings

- **F1** (major, segment 21): “같은 주체가 통제하고 있을 가능성이 높은” narrows “probably controlled together” to probable control by one and the same entity. The English does not specify a single controller.  
  Proposed fix: 경험칙으로 함께 통제되고 있을 가능성이 높은 코인을 묶을 수는 있지만
- **F2** (major, segment 32): “노드에서 얻은 데이터 중” makes the heading sound as though the project publishes a subset of the data read from the node, rather than publishing aggregates derived from those data.  
  Proposed fix: 노드 데이터를 바탕으로 우리가 공개하는 것
- **F3** (major, segment 33): “날짜, 크기 구간, 트랜잭션 형태별” drops the explicit “or” and can make the general description sound as though all releases are grouped jointly by all three dimensions. The next sentence gives joint grouping as a specific example.  
  Proposed fix: 우리가 공개하는 데이터는 집계값뿐입니다. 날짜별, 크기 구간별 또는 트랜잭션 형태별로 집계한 건수와 합계입니다.

## Could not verify

Nothing listed.
