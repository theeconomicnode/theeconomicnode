# Translation review: /ko/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7ab6a88e7389f84d2502341d4046245067258396d0bcb3a2b7de698d2e906c24`; 8208 tokens in, 2358 out; about $0.02.

## Verdict

Only after the fix below. Segment 17 should preserve the scope of the turnover finding without making it explicitly a comparison between size bands.

## Findings

- **F1** (critical, segment 17): “여덟 개 구간을 비교하면, 구간의 금액이 클수록” makes this explicitly a comparison between bands. The English says turnover rose with coin size “in every one of eight size bands,” which can also describe a pattern within each band. Those are different findings.  
  Proposed fix: 코인을 금액별로 나눈 여덟 구간 모두에서 코인 금액이 클수록 회전율이 높았습니다.

## Could not verify

- Segment 17: The wording alone does not establish whether the study measured the turnover pattern within each band or across the eight bands.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish a prediction from the result that went against it, and to make the publication commitment, page type, and test procedure clear.

- **F2** (major, segment 5): “결과를 발표합니다” can mean announcing the result without publishing it. The English commits to publishing the result either way, consistent with “발행” elsewhere on the page.  
  Proposed fix: 우리는 결과가 어떻게 나오든 그 결과를 연구에 실어 발행합니다.
- **F3** (major, segment 8): “우리의 연구가 아니며” can suggest that the research belongs to someone else. The English distinguishes this explanatory page from the project's studies.  
  Proposed fix: <b>이 페이지에 대해:</b> 이 페이지에서는 우리가 일하는 방식을 설명합니다. 연구를 발표하는 페이지가 아니며, 새로운 발견을 보고하지 않습니다.
- **F4** (major, segment 18): “첫 번째 동결 검정” reads like the name of a kind of test. Here “frozen” means that the procedure for the test had been fixed in advance.  
  Proposed fix: 검정 절차를 미리 정해 동결한 첫 검정에서는 비트코인에서도 마찬가지로 금액이 작은 코인이 금액이 큰 코인보다 더 자주 지출될 것으로 예측했습니다.
- **F5** (major, segment 22): “아니면 모두 달러일까요?” leaves it unclear whether the second half of the title is still about how prices are set. The English contrasts prices set in bitcoin with prices set in dollars.  
  Proposed fix: [비트코인으로 가격이 매겨진 것이 있을까요, 아니면 모든 가격이 달러로 매겨져 있을까요?]
- **F6** (critical, segment 34): “첫 번째 예측이 반대로 나온” makes the prediction itself sound as if it came out the other way. The observed result went in the opposite direction from the first prediction.  
  Proposed fix: 첫 번째 예측과 반대되는 결과가 나온 연구입니다.
