# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `98610619d9d30d0253706425d16b57b4bd0ad62af6c0d69f1f3b5267245a88c7`; 37931 tokens in, 7977 out; about $0.08.

## Verdict

Only after the fixes below. The Korean should preserve the open question about holders’ habits, distinguish consuming a coin from merely using it, and make clear that the 54% share is calculated from bitcoin amounts spent.

## Findings

- **F1** (major, segment 131): “연간 몇 번 지출되었는지에서 끝납니다” makes the chart instruction hard to parse. The end of each line marks the numerical annual spending rate for one period.  
  Proposed fix: 각 선의 끝점은 해당 기간에 100 BTC 이상 코인이 연간 몇 번 지출되었는지를 나타냅니다.
- **F2** (critical, segment 140): “습관을 바꾸었다는 뜻은 아닙니다” can be read as ruling out a change in habits as the explanation. “Need not mean” leaves that explanation open and says the narrowing does not necessarily imply it.  
  Proposed fix: 격차가 줄었다고 해서 반드시 보유자들이 습관을 바꾸었다는 뜻은 아닙니다.
- **F3** (major, segment 159): “코인이 쓰이는 것” describes use in general. “Coins being used up” specifies that a transaction consumes the entire coin, even if the bitcoin is returned to the sender.  
  Proposed fix: 트랜잭션이 코인을 통째로 소진하면, 비트코인이 보낸 사람 자신의 지갑으로 가거나 잔돈으로 돌아오더라도 그 코인은 지출된 것으로 셉니다. 우리가 측정하는 것은 코인이 통째로 소진되는 것이지, 사람들이 사고파는 것이 아닙니다.
- **F4** (critical, segment 201): “지출된 전체 비트코인 가치의 54%” can be read as a share of market value. The 54% is a share of the amount of bitcoin spent from the 100 BTC or more band, not a dollar-valued share.  
  Proposed fix: 생성 당시 금액이 10,000 BTC 이상이었던 코인은 2020–22년 100 BTC 이상 코인에서 지출된 전체 비트코인 금액의 54%를 차지했습니다
- **F5** (major, segment 319): “이 버전에 대한 외부 AI 검토(2026년 12월 12일)의 모든 지적 사항” explicitly limits the response disclosure to the December 12 review. The English leaves the scope of “every finding answered” implicit.  
  Proposed fix: 완료(2026년 12월 10–11일). 이 버전에 대한 외부 AI 검토(2026년 12월 12일)도 완료했습니다. 모든 지적 사항에 답변했습니다.

## Could not verify

- Segment 172: The linked page’s formal title is not given, so it is unclear whether the link text is a title subject to the English-title-plus-bracketed-translation rule or a descriptive label.
- Segment 242: “Outside review” could identify an external review or mean that the check was conducted outside the review process. The Korean chooses the former; the supplied material does not resolve the ambiguity.
