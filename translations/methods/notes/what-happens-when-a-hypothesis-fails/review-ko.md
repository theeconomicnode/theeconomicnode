# Translation review: /ko/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c5a6bf4a4b1f055693fa2f17c3f1d5084b11def8460183ae0b6a5a19ea06850e`; 8192 tokens in, 4597 out; about $0.03.

## Verdict

Only after the fixes below. The translation should distinguish the comparison across coin-size bands from a trend within each band, make clear what was held constant in the follow-up test, and distinguish overriding a written rule from changing it.

## Findings

- **F1** (critical, segment 17): “여덟 개 금액 구간 모두에서 코인 금액이 클수록 회전율이 높았습니다” reads as saying that turnover rose with coin amount within each of the eight bands. The reported comparison runs across the bands, from about 1.1 times a year in the smallest to about 45 times in the largest.  
  Proposed fix: 코인을 금액별로 나눈 여덟 구간을 비교한 결과, 금액이 큰 구간일수록 회전율이 높았습니다. 금액이 가장 작은 구간에서는 연간 약 1.1회, 가장 큰 구간에서는 연간 약 45회였습니다.
- **F2** (major, segment 18): “트랜잭션 종류의 구성을 일정하게 유지해도” can be read as keeping the same set of transaction types. The test holds their relative proportions constant, not just which types are included.  
  Proposed fix: 트랜잭션 종류별 구성 비율을 일정하게 유지해도 금액에 따른 격차가 남는가(남지만 줄어든다)
- **F3** (major, segment 24): “코드가 서면 규칙을 뒤집게 두기” suggests letting the code overturn or change the rule itself. The point is that the code’s verdict must not take precedence over the written rule, even when the rule remains unchanged.  
  Proposed fix: <b>서면 규칙보다 코드의 판정을 우선하기.</b>

## Could not verify

Nothing listed.
