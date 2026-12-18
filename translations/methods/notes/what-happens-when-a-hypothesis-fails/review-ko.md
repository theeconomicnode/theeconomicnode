# Translation review: /ko/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b1d266883e69c4b22553eb1689c78c043effee4b1c5d50a613b682dcc49f9c39`; 8202 tokens in, 3305 out; about $0.02.

## Verdict

Only after the fixes below. Preserve the scope of the turnover finding across all eight size bands, and make clear that the null label applies to a test result, not to the test itself.

## Findings

- **F1** (critical, segment 17): “여덟 개 구간을 비교하면, 금액이 큰 구간일수록 회전율이 높았습니다” states the finding only as a comparison between bands. The English says the relationship held “in every one of eight size bands,” without specifying whether it was also measured within each band.  
  Proposed fix: 코인 금액이 클수록 회전율이 높아지는 양상은 금액별로 나눈 여덟 개 구간에 걸쳐 예외 없이 나타났습니다.
- **F2** (major, segment 26): “약한 검정을 영(null) 결과라고 부르기” reads as classifying the test itself as a null result. The distinction in the English is between a test that lacks the ability to detect a meaningful effect and the result that such a test can justify.  
  Proposed fix: <b>검정력이 부족한 검정의 결과를 영(null) 결과라고 부르기.</b>

## Could not verify

- Segment 17 does not establish whether the turnover relationship was measured within each size band or only across the eight bands.
