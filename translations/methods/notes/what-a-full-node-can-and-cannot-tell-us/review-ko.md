# Translation review: /ko/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a3b630d450b814ec8d15f55c8951845cb224bd32aeb5fcd09cefa1b2d2121b07`; 8535 tokens in, 3864 out; about $0.03.

## Verdict

Only after the fix below. The translation adds a single-source restriction to how the studies label claims, which the English does not state.

## Findings

- **F1** (major, segment 26): “중 하나입니다” tells readers that each claim rests on exactly one of the listed evidence types. The English lists the types used to label claims without saying they are mutually exclusive.  
  Proposed fix: 우리 연구는 중요한 주장마다 그 근거를 표시합니다. 근거 유형은 <b>노드 데이터</b>, <b>대리 지표</b>, <b>외부 데이터셋</b>입니다(<a href="/methods/">우리 방법이 작동하는 방식</a>). 글은 대리 지표나 외부 결과를 직접 관찰한 것처럼 제시하지 않습니다.

## Could not verify

- Segment 35: In “the machine it runs on,” the English does not make clear whether “it” refers to the full node or the data extraction process. The Korean chooses the full node.
