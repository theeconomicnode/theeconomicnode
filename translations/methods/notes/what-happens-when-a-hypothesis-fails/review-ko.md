# Translation review: /ko/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7ab6a88e7389f84d2502341d4046245067258396d0bcb3a2b7de698d2e906c24`; 8208 tokens in, 2358 out; about $0.02.

## Verdict

Only after the fix below. Segment 17 should preserve the scope of the turnover finding without making it explicitly a comparison between size bands.

## Findings

- **F1** (critical, segment 17): “여덟 개 구간을 비교하면, 구간의 금액이 클수록” makes this explicitly a comparison between bands. The English says turnover rose with coin size “in every one of eight size bands,” which can also describe a pattern within each band. Those are different findings.  
  Proposed fix: 코인을 금액별로 나눈 여덟 구간 모두에서 코인 금액이 클수록 회전율이 높았습니다.

## Could not verify

- Segment 17: The wording alone does not establish whether the study measured the turnover pattern within each band or across the eight bands.
