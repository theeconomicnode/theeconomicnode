# Translation review: /ko/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c0d1e66f2fe43de02298a5c7ccd2c04e7a6e4e67d5a593f044a086caee8c400b`; 6892 tokens in, 3997 out; about $0.03.

## Verdict

Only after the fixes below. The description should distinguish setting the minimum meaningful effect from specifying what the test can detect, and the worked example should make clear that the test did not support the claim it evaluated, not that the test itself lacked support.

## Findings

- **F1** (major, segment 2): “검정이 찾아낼 수 있는 것을 고정합니다” can read as setting what the test is capable of detecting, rather than specifying that capability in advance. The description also drops “how,” turning an explanation of the procedure into a statement that it is followed.  
  Proposed fix: 통계적으로 실재하는 결과만으로는 부족한 이유: 데이터를 보기 전에 우리 연구에서 의미 있는 최소 효과를 어떻게 정하고, 검정으로 무엇을 검출할 수 있는지를 어떻게 명시하는지 설명합니다.
- **F2** (major, segment 20): “이 검정은 뒷받침되지 않음으로 보고합니다” makes the test itself sound unsupported. “Not supported” is the reported result for the claim that turnover fell by at least half.  
  Proposed fix: 큰 효과이고 기준에 가깝지만, 기준은 50%였으므로 이 검정의 결과는 ‘뒷받침되지 않음’으로 보고합니다.

## Could not verify

- In segments 19 and 24, the English ratio phrases do not explicitly name the measured quantity. The surrounding example supports the Korean reading of these as spending-speed ratios across coin sizes, but the underlying study and protocol were not supplied to confirm it.
- In segment 24, “a failure” does not state exactly what would have failed. The Korean interprets it as failure to confirm an effect that meets the threshold.
