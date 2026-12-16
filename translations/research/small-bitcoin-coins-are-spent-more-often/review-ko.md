# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `61ec8cfb88da3c6d0479e5d43b8093af973711f89015a52c2d91e988aab164b3`; 36431 tokens in, 10661 out; about $0.09.

## Verdict

Only after the fixes below. The Korean needs to distinguish the share of bitcoin value spent from the share of coins spent, make the age bands and denominators explicit, and preserve the uncertainty of the alternative explanations. The audit trail also needs to distinguish review comments from research findings.

## Findings

- **F1** (critical, segment 11): “약 삼분의 이로 줄었습니다” can mean that spending fell to two thirds of its earlier level. The English means about two thirds of the value of the existing coins in 2023–25.  
  Proposed fix: <b>비트코인 전체는 덜 지출됩니다:</b> 기존 코인에서 한 해에 지출된 비트코인 양은 2016–17년에는 그 코인에 담긴 비트코인 총량과 거의 같았지만, 2023–25년에는 해당 기간의 기존 코인에 담긴 총량의 약 3분의 2로 줄었습니다.
- **F2** (critical, segment 19): “그 코인들의 십분의 일에 해당하는 가치” and “그 코인들의 40%에 해당하는 가치” can be read as the value of a fraction of the coins by count. Both fractions refer to the total amount of bitcoin in the starting coins.  
  Proposed fix: 예를 들어 분기 시작 시점의 코인에 담긴 비트코인 총량 중 10분의 1이 그 분기에 지출되면, 연간 비율은 0.4입니다. 그 속도라면 한 해에 그 총량의 40%에 해당하는 비트코인이 지출되는 셈입니다.
- **F3** (critical, segment 39): “2023–25년에는 약 삼분의 이였습니다” leaves it open whether 0.63 is relative to the earlier spending level or to the existing stock. It is relative to the stock in 2023–25.  
  Proposed fix: 2023–25년에는 해당 기간의 기존 코인에 담긴 비트코인 총량의 약 3분의 2가 한 해에 지출된 셈입니다(0.63배).
- **F4** (critical, segment 81): “그 코인들에서 차지하는 비율” does not clearly identify the bitcoin amount in the starting stock as the denominator. “처음 석 달” and “처음 여섯 달” can also be read as periods of observation rather than ages of coins.  
  Proposed fix: 여기서 둔화는 기존 코인에 담긴 비트코인 총량 대비 그 코인에서 해마다 지출된 비트코인 양의 비율이 하락했다는 뜻입니다. 나이 구분별로 세 줄입니다. 생성 후 3개월 미만인 코인을 별도 집단으로 두면 53–60%, 6개월 미만인 코인을 별도 집단으로 두면 47–51%, 1년 미만인 코인을 한 집단으로 묶으면 37–43%입니다.
- **F5** (major, segment 83): “처음 3개월 분리” can be read as splitting off the first three calendar months of the analysis. The label refers to an age band.  
  Proposed fix: 생성 후 3개월 미만 별도
- **F6** (major, segment 84): “처음 6개월 분리” can be read as splitting off the first six months of the analysis. The label means that coins under six months old form their own group.  
  Proposed fix: 생성 후 6개월 미만 별도
- **F7** (critical, segment 87): “그 코인들에서 차지하는 비율” leaves the value denominator unclear, and “처음 석 달” and “처음 여섯 달” can be mistaken for observation windows rather than coin-age bands.  
  Proposed fix: 여기서 둔화는 기존 코인에 담긴 비트코인 총량 대비 그 코인에서 해마다 지출된 비트코인 양의 비율이 하락했다는 뜻입니다. 나이 구분별로 세 줄입니다. 생성 후 3개월 미만인 코인을 별도 집단으로 두면 53–60%, 6개월 미만인 코인을 별도 집단으로 두면 47–51%, 1년 미만인 코인을 한 집단으로 묶으면 37–43%입니다.
- **F8** (major, segment 89): “처음 3개월 분리” does not say that three months is a coin-age cutoff.  
  Proposed fix: 생성 후 3개월 미만 별도
- **F9** (major, segment 90): “처음 6개월 분리” does not say that six months is a coin-age cutoff.  
  Proposed fix: 생성 후 6개월 미만 별도
- **F10** (critical, segment 95): “처음 여섯 달을 합치면 47%에서 51%” can be read as pooling the first six months of the data. The 47% to 51% range applies when coins under six months old are pooled into one age band.  
  Proposed fix: 생성 후 6개월 미만인 코인을 한 집단으로 묶으면 47%에서 51%
- **F11** (critical, segment 103): “해마다 지출된 비트코인의 비중, 그 코인의 나이별” can read as a breakdown of all spending by age. The chart shows the fraction of bitcoin held in each age group that was spent per year.  
  Proposed fix: 세 기간의 코인 나이별 연간 지출 비율: 각 나이대의 코인에 담긴 비트코인 중 한 해에 지출된 비중(각 눈금선의 값은 바로 아래 눈금선 값의 10배)
- **F12** (critical, segment 127): “그런 코인이 더 빨리 지출되어서가 아니라” can rule out faster spending even though the English presents a change in the kinds of coins created as a possible alternative, not a settled explanation.  
  Proposed fix: 비슷한 코인이 더 빨리 지출된 것이 아니라, 새로 만들어지는 작은 코인의 종류가 달라져 이런 결과가 나왔을 가능성도 있습니다(예를 들어 지갑이 거스름돈을 돌려주는 방식이 달라졌거나 데이터를 담은 코인이 만들어졌을 수 있습니다).
- **F13** (major, segment 130): “약 절반이며, 불확실성이 큽니다” repeats the previous sentence’s estimate and uncertainty. The English gives one qualified estimate, not two statements of the result.  
  Proposed fix: 그 몫은 약 절반으로 추정되지만, 불확실성 범위가 넓어 얼마인지는 확정할 수 없었습니다.
- **F14** (major, segment 155): “코인 크기별 회전을 각 크기의 스톡 대비로 측정” obscures what the other study measures: turnover relative to the stock in the same size group. “사실을 발견했습니다” also frames the present study’s result as an established fact.  
  Proposed fix: 그 연구는 코인 크기 구간별로 해당 구간의 코인 보유량 대비 회전율을 측정합니다. 이 연구는 기존 코인의 나이 구성과 나이별 지출을 구분한 결과, 작은 코인이 과거의 같은 나이 코인보다 더 자주 지출된 것으로 나타났습니다.
- **F15** (major, segment 159): “가장 작은 코인 크기의 회전이 높아진” sounds as though the coins themselves are rotating. The question is about an increase in turnover in the smallest size groups.  
  Proposed fix: 2022년 이후 가장 작은 크기 구간의 코인 회전율이 높아진 것은, 작은 코인이 나이로 예측되는 것보다 더 자주 지출되는 것과 같은 변화일까요?
- **F16** (critical, segment 174): “각 시점의 예정 발행량” can mean the amount scheduled to be issued at each individual date. The stock totals exceeded the cumulative amount scheduled to have been issued by each date.  
  Proposed fix: 2010년부터 공개된 각 스톡 합계에는 이미 지출된 352,633 BTC가 포함되어 있었고, 각 시점까지 발행 일정에 따라 발행되었어야 할 누적량을 넘었습니다.
- **F17** (major, segment 174): “외부 검토(발견 11)” labels a numbered comment from the outside review as a research finding.  
  Proposed fix: 외부 검토의 11번 지적 사항에서 이 근사가 분기 시작 후에 생성된 출력을 시작 스톡에 포함한다는 점이 드러났고, 정확한 분기 시작 데이터 파일로 이를 대체했습니다.
- **F18** (major, segment 176): “눈을 가린 검정이 아닙니다” is a literal rendering of “not blind.” It does not clearly state the methodological disclosure: the researchers had already seen exploratory estimates.  
  Proposed fix: 동결된 검정은 하나(P016c)이며, 탐색 단계에서 추정치를 이미 본 상태에서 검정을 정했습니다.
- **F19** (critical, segment 176): “보여 줄 뿐이며” adds “only.” The English explains what passing the chosen threshold shows and notes that the threshold was not independent; it does not make an exclusive claim about what the result can show.  
  Proposed fix: 따라서 H3이 통과했다는 것은 앞서 본 탐색적 추정치를 참고해 정한 기준보다 추정치가 높게 유지되었다는 뜻입니다. 그 기준은 탐색적 추정치와 독립적이지 않았습니다.
- **F20** (major, segment 178): “외부 검토 발견 3” presents the third point raised by the outside reviewer as a research finding.  
  Proposed fix: 외부 검토의 3번 지적 사항
- **F21** (critical, segment 179): “각 분기 시작 시점의 발행량” can mean issuance at the boundary rather than total issuance up to that boundary. The omitted validation was a reconciliation of stock levels against cumulative issuance.  
  Proposed fix: 스톡 합계는 각 분기 시작 시점까지의 누적 발행량과 대조하지 않았습니다.
- **F22** (major, segment 209): “보고용” means “for reporting.” The English marks 2020–22 as a window whose figures were reported, not one designated for reporting.  
  Proposed fix: 2020–22년(수치 보고됨)
- **F23** (major, segment 213): “첫 분기 분리” can be read as separating a calendar quarter. This specification separates coins under three months old from the next age band.  
  Proposed fix: 생성 후 3개월 미만인 코인을 별도 구간으로 분리
- **F24** (major, segment 223): “발견 17건. 발견 11: 어떤 출력을 각 분기 시작 스톡에 넣을지” treats review comments as research findings and makes quarter-start membership sound like a discretionary inclusion decision. The issue is which outputs actually existed at the boundary.  
  Proposed fix: 외부 검토 study-16-v1-r1(지적 사항 17건. 11번: 분기 시작 시점에 실제로 존재한 출력의 판별).
- **F25** (major, segment 224): “외부 AI 방법 검토” can mean an outside review of AI methods. AI conducted the review; the study’s methods were what it reviewed.  
  Proposed fix: 수정된 데이터, 스캔 코드, 재실행을 대상으로 한 외부 AI 검토와 별도의 레드팀 점검에서 모두, 연구 방법을 점검하는 과정에서 동결된 로더가 2009년에 이루어진 지출을 한 번도 빼지 않았다는 점을 발견했습니다.
- **F26** (critical, segment 224): “각 시점의 예정 발행량” can be read as scheduled issuance at that moment rather than the cumulative amount scheduled to have been issued by then. The comparison is between cumulative totals.  
  Proposed fix: 그래서 2010년부터 공개된 각 스톡 합계에는 이미 지출된 352,633 BTC(출력 2,887개)가 포함되어 있었고, 각 시점까지 발행 일정에 따라 발행되었어야 할 누적량을 넘었습니다.
- **F27** (major, segment 241): “발견 17건” labels the points raised in the first AI review as 17 research findings.  
  Proposed fix: 완료(2026년 12월 13일): "더 좁은 범위로만", 검토 지적 사항 17건. 답변 공개
- **F28** (major, segment 245): “발견 각각 9건과 6건” does not distinguish the two reviews’ numbered comments from discoveries made by the study.  
  Proposed fix: 완료(2026년 12월 13일): 두 검토 모두 2009년 로더 오류를 발견했습니다. 검토 지적 사항은 각각 9건과 6건이며, 답변을 공개했습니다. 오류는 버전 2.1에서 수정했습니다.
- **F29** (critical, segment 270): “노화 비중 0.74 … 0.54” can be read as the share of old coins in the stock. These numbers are the share of the slowdown explained by the stock getting older.  
  Proposed fix: 둔화 중 코인이 오래된 것만으로 설명되는 비중: 0.74(뒷받침됨) -&gt; 0.54(미해결).
- **F30** (critical, segment 285): “각 시점의 예정 발행량” makes the comparator sound like scheduled issuance at each date rather than the scheduled cumulative issuance by that date.  
  Proposed fix: 그래서 2010년부터 공개된 각 스톡 합계에는 이미 지출된 352,633 BTC가 포함되어 있었고, 각 시점까지 발행 일정에 따라 발행되었어야 할 누적량을 넘었습니다.
- **F31** (major, segment 289): “경제적으로 의미 있는 트랜잭션과 연결되어 있지 않다” changes what this log entry says was cited: here the English describes an estimate that most on-chain volume itself was not economically meaningful.  
  Proposed fix: &quot;블록체인이 알려 줄 수 없는 것&quot;의 한 문장은 이제 온체인 이동량의 대부분이 경제적으로 의미 있는 이동이 아니라는 그들의 추정치를 인용합니다.
- **F32** (major, segment 290): “코인의 이동은 경제적 이전이 아님” can be read as saying that no coin movement is an economic transfer. The caution is that observing coin movement does not by itself establish that an economic transfer took place.  
  Proposed fix: 새 출처는 기존의 주의 사항(코인이 움직였다고 해서 경제적 이전이 일어났다는 뜻은 아니며, 코인의 나이는 보유 기간이 아님)을 뒷받침합니다.

## Could not verify

- In segment 99, “more than all the bitcoin ever created” can grammatically attach to 352,633 BTC or to each inflated stock total. The translation chooses the stock totals, consistent with segments 174, 224 and 285.
- In segments 37, 174 and 185, “the larger” can refer to the larger size class or to the larger residual of the two other classes. The Korean chooses the larger residual, consistent with the explicit rule in segment 200.
- In segment 189, the order implied by “instead of” is difficult to reconcile with the stated move from 0.74 to 0.54. The Korean pairs 0.74 with the bin-start proxy and 0.54 with the exact quarter-start count, consistent with the results table and revision log.
