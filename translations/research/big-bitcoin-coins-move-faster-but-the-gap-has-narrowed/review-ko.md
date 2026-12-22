# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b5d9a562852b806add8a9302d58f6b5c20df1880d0090e023b9d586deeac7b61`; 53671 tokens in, 18584 out; about $0.15.

## Verdict

Only after the fixes below. Several passages change what was measured: they confuse spending frequency with amount or speed, make the turnover denominator unclear, or describe a share of spent bitcoin as a count of coins. The review also found errors in the 2014–19 comparison and in the identification of the period-test correction file.

## Findings

- **F1** (critical, segment 1): “더 많이 지출되지만” can mean that a greater amount was spent. The finding is about how often coins were spent, not how much bitcoin was spent in total.  
  Proposed fix: 금액이 큰 비트코인 코인은 작은 코인보다 더 자주 지출되지만, 빈도 격차는 줄었습니다
- **F2** (major, segment 2): “훨씬 빠르게 회전했지만” introduces unexplained turnover jargon in the standalone description and can be read as faster movement rather than more frequent movement.  
  Proposed fix: 비트코인에서 코인 하나에 담긴 금액으로 그 코인이 얼마나 자주 옮겨지는지 예측할 수 있을까요? 2014–2025년에는 큰 코인에 담긴 비트코인이 작은 코인에 담긴 비트코인보다 훨씬 더 자주 옮겨졌지만, 그 빈도 격차는 약 54배에서 2023–25년에는 6.5배로 줄었습니다.
- **F3** (critical, segment 4): “더 많이 지출되지만” can state a difference in total amount rather than the measured difference in frequency.  
  Proposed fix: 금액이 큰 비트코인 코인은 작은 코인보다 더 자주 지출되지만, 빈도 격차는 줄었습니다
- **F4** (major, segment 5): “지폐의 크기” normally means the physical dimensions of the banknote. The comparison is about denomination, as “large euro banknotes” and the later discussion of face value make clear.  
  Proposed fix: 현금에서는 지폐의 액면가가 단서가 됩니다.
- **F5** (major, segment 22): “큰 보유자” does not clearly mean someone who holds a large amount of bitcoin. The distinction is between the amount in a coin and the holdings of a person.  
  Proposed fix: 큰 코인이 움직였다고 해서 비트코인을 많이 보유한 사람이 지출했다는 뜻은 아닙니다.
- **F6** (major, segment 23): “지폐의 크기는 인쇄될 때 정해집니다” makes the cash comparison about the dimensions of the paper rather than its denomination.  
  Proposed fix: 지폐의 액면가는 인쇄할 때 정해집니다.
- **F7** (major, segment 25): The standalone chart subtitle starts with “가장 큰 코인” without identifying the coins as pieces of bitcoin. The glossary requires that identification in chart headings that use “코인”.  
  Proposed fix: 가장 큰 비트코인 코인이 가장 작은 코인보다 몇 배 더 자주 지출되었는지, 여덟 가지 크기 전체를 바탕으로 추정한 값
- **F8** (major, segment 26): In the standalone alt text, “비트코인의 코인 크기별 지출” can read as expenditure by denomination, and “2020–22년은 … 달라집니다” leaves unclear that it is the estimated gap for those years that changes.  
  Proposed fix: 두 막대는 비트코인에서 가장 큰 코인과 가장 작은 코인이 얼마나 자주 옮겨졌는지 비교합니다. 여덟 가지 크기를 바탕으로 추정한 빈도 격차는 2014–19년에 약 54배, 2023–25년에 6.5배였습니다. 2020–22년의 격차는 계산 방식에 따라 달라집니다.
- **F9** (major, segment 29): “비트코인의 코인 크기별 지출” can suggest expenditure rather than coin movement. “2020–22년은 … 달라집니다” does not identify the estimated gap as the quantity that depends on the calculation.  
  Proposed fix: 두 막대는 비트코인에서 가장 큰 코인과 가장 작은 코인이 얼마나 자주 옮겨졌는지 비교합니다. 여덟 가지 크기를 바탕으로 추정한 빈도 격차는 2014–19년에 약 54배, 2023–25년에 6.5배였습니다. 2020–22년의 격차는 계산 방식에 따라 달라집니다.
- **F10** (major, segment 32): “여덟 가지 크기 전체를 지나는 선” suggests that the fitted line passes through all eight observed values. The point is that all eight sizes were used to fit it, not just the endpoints.  
  Proposed fix: 이 값은 양 끝의 두 크기만으로 계산한 것이 아니라, 여덟 가지 크기 전체의 데이터에 직선을 맞춰 구한 추정치입니다.
- **F11** (critical, segment 35): “보유량에 비해 몇 배 더 자주” reads as a comparison of frequency with holdings. The ratio compares the largest and smallest groups' frequencies after normalizing for the amount held.  
  Proposed fix: 추세선으로 추정한 가장 큰 코인과 가장 작은 코인의 지출 빈도 격차(같은 양의 비트코인을 기준으로 몇 배인지)
- **F12** (critical, segment 38): “코인 크기들은 서로 가까워졌고” says the coin sizes themselves converged. The measured change was that spending rates across size bands became more similar.  
  Proposed fix: 2022년 이후 코인 크기 구간별 지출 빈도가 서로 비슷해졌으며, 이 변화는 가장 큰 코인 구간에만 국한되지 않았습니다. 2014–19년과 2023–25년 사이에 세 가지 변화가 나타납니다.
- **F13** (critical, segment 39): “세 배에서 다섯 배 드물게” leaves the reciprocal comparison unclear. The 2023–25 rate was one fifth to one third of the 2014–19 rate.  
  Proposed fix: 0.01~1 비트코인 코인의 지출 빈도는 낮아졌습니다. 2023–25년의 지출 빈도는 2014–19년의 5분의 1에서 3분의 1 수준이었습니다.
- **F14** (major, segment 43): In a title already bounded by December 8, 2026, “최근만큼” does not clearly identify an earlier comparison period and can sound like a comparison with the same recent interval.  
  Proposed fix: 2026년 12월 8일까지 비트코인의 큰 코인은 최근 몇 해와 같은 수준의 빈도로 지출되었습니다
- **F15** (critical, segment 44): “보유된 비트코인당 … 코인이 … 몇 번 지출되었는지” sounds like a count of coins spent per bitcoin held. The chart shows annual bitcoin spent divided by bitcoin held in the same size band.  
  Proposed fix: 100 비트코인 이상 코인에서 한 해에 지출된 비트코인 양이 보유량의 몇 배였는지, 네 기간별 비교
- **F16** (major, segment 51): “연간 비율” leaves the reader without the measured quantity and can make the plotted values look like percentages. This is an annual spending frequency.  
  Proposed fix: 각 선의 끝은 해당 기간에 100 BTC 이상 코인이 연간 얼마나 자주 지출되었는지를 나타냅니다.
- **F17** (critical, segment 54): “보유량에 비해 … 몇 번” does not say that the value spent is divided by the holdings of the 100 BTC-or-more band. It can be read as comparing a count of spends with a balance.  
  Proposed fix: 100 BTC 이상 코인에서 한 해에 지출된 비트코인 양이 해당 구간 보유량의 몇 배였는지
- **F18** (critical, segment 60): “누가 둘 중 어느 것을 바꾸었는지” introduces people changing one of two quantities. The limitation is that the breakdown cannot identify who spent or who held the bitcoin.  
  Proposed fix: 두 해를 비교한 것이므로 변화가 언제 일어났는지, 누가 비트코인을 지출했거나 보유했는지는 알 수 없습니다.
- **F19** (major, segment 62): “평균적인 하루에 … 담겨 있던” can mean the balance on a representative day rather than an average across days. “연 약 45” also leaves the annual rate without a stated unit.  
  Proposed fix: 이를 해당 구간에 담긴 비트코인의 일평균 보유량으로 나누었습니다. 2014년부터 2025년까지의 평균은 연간 약 45회였습니다.
- **F20** (major, segment 63): The bracketed translation “트랜잭션이 지불이 아닐 때” gives a different link label: “when a transaction is not a payment,” rather than “why a transaction is not always a payment.”  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">why a transaction is not always a payment</a> [트랜잭션이 항상 지불인 것은 아닌 이유]
- **F21** (major, segment 67): “어떤 크기 구간을 누가 보유하는지” says that someone holds a size band. People can hold coins in a band; the band itself is only a classification.  
  Proposed fix: <b>사람이 아니라 코인.</b> 각 크기 구간의 코인을 누가 보유하는지, 그 코인이 왜 움직이는지는 알 수 없으며, 누구도 식별하려 하지 않습니다.
- **F22** (critical, segment 69): In “sat는 비트코인의 일억분의 일이므로 0.00001 비트코인,” the parenthetical can make 0.00001 bitcoin read as the value of one sat rather than of 1,000 sats.  
  Proposed fix: <b>제외한 것.</b> 사전에 정한 규칙에 따라 1,000 sats(0.00001 비트코인) 미만인 코인은 제외했습니다. sat 하나는 비트코인의 일억분의 일입니다.
- **F23** (major, segment 74): “회전이 빨라진” and “수수료 여건이 움직임을 허락했기” can make the question sound like one about speed or network permission. It asks whether fee conditions made moving the coins feasible often enough to raise their spending frequency.  
  Proposed fix: 2022년 이후 가장 작은 코인이 더 자주 지출된 것은 수수료 여건상 그 코인을 옮길 수 있었기 때문일까요, 아니면 그 코인이 생성된 방식 때문일까요?
- **F24** (major, segment 77): “사용되지 않은 트랜잭션 출력” uses generic “unused” in the technical definition. Here “unspent” means specifically that no later transaction has consumed the output.  
  Proposed fix: (기술적으로는 “미지출 트랜잭션 출력”입니다.)
- **F25** (critical, segment 79): “정점을 확인한 뒤” can read as confirmation of the peak. The source says the peak appeared in the initial look at yearly figures, which is the reason the subsequent period choice was not independent of exploration.  
  Proposed fix: 연도별 수치를 처음 살펴봤을 때 2020–22년의 정점이 나타났고, 그 뒤에 이 기간들을 골랐습니다. 기간 검정을 실행하기 전에 판단 규칙과 함께 기간을 고정했습니다.
- **F26** (major, segment 90): “맥락을 더해 주는 글” labels the linked article as the one providing context. “Gives context to” says the current study provides context for the linked article.  
  Proposed fix: <b>이 연구가 맥락을 더해 주는 글:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 많이 지출될까, 더 적게 지출될까?].
- **F27** (critical, segment 103): “2020–22년 b8 지출의 54%” leaves the basis of the share unclear: it is bitcoin value, not the count of spends. “2014–19년의 상승” places the rise within 2014–19 rather than comparing 2020–22 with the 2014–19 level.  
  Proposed fix: Use “2020–22년 b8 구간에서 지출된 비트코인 양의 54%” and “이 한계는 2020–22년 회전율 수준이 얼마나 낮아질 수 있는지에만 적용됩니다. 2014–19년 수준과 비교한 상승분 중 그 코인들이 얼마나 설명하는지에는 적용되지 않습니다.”
- **F28** (major, segment 105): “스캔 2의 출력” conflates a scan's result with transaction outputs, which “출력” denotes throughout this study. The disclosure is about when the results of the second scan were opened.  
  Proposed fix: P09는 두 번째 스캔의 결과를 열기 전에 동결했습니다.
- **F29** (critical, segment 107): “세 프로토콜(둘, 셋, 넷)” makes the parenthetical look like protocol numbers. Two, three and four are the numbers of hypotheses in the respective protocols. Also, “함께 묶은 것이 아닙니다” does not clearly state that the 95% level is individual, not joint.  
  Proposed fix: 여러 검정: 세 프로토콜에 각각 두 개, 세 개, 네 개씩 총 아홉 개의 가설이 있었으며, 보조 점검도 하나 있었습니다. 각각 사전에 정한 자체 기준으로 판단했습니다. 다중 검정에 대한 보정은 하지 않았으며, 각 구간은 개별적으로 95% 구간이지 전체에 대한 동시 95% 구간이 아닙니다.
- **F30** (major, segment 115): “96일에서 10 BTC 이상의 7–8일로” attaches the amount threshold awkwardly to the time figure instead of identifying the coins to which 7–8 days refers.  
  Proposed fix: 코인 금액이 클수록 지출 시점까지의 평균 경과 기간은 짧았습니다. 이 기간은 96일에서 10 BTC 이상 코인의 경우 7–8일로 줄었습니다(ρ −0.98).
- **F31** (critical, segment 123): “2014–19년의 상승” moves the increase into 2014–19. The source distinguishes a bound on the 2020–22 level from a bound on the increase relative to the 2014–19 level.  
  Proposed fix: (이는 2020–22년 회전율 수준의 감소 폭에 대한 한계이지, 2014–19년 수준과 비교한 상승분 중 그 코인들이 얼마나 설명하는지에 대한 한계가 아닙니다)
- **F32** (major, segment 127): “연도별 일평균 종가” can be read as a daily average price rather than the average of the daily closing prices within each year. The latter is the reference price for the dollar figures.  
  Proposed fix: 각 해의 일별 종가를 평균한 가격으로 환산하면
- **F33** (critical, segment 128): The construction “sat는 … 일이므로 0.00001 비트코인” blurs the value of one sat and the 0.00001 bitcoin exclusion threshold.  
  Proposed fix: <b>제외한 것.</b> 사전에 정한 규칙에 따라 1,000 sats(0.00001 비트코인) 미만인 코인은 제외했습니다. sat 하나는 비트코인의 일억분의 일입니다.
- **F34** (critical, segment 129): “빨리 다시 지출되는 코인의 비율을 높입니다” can mean the proportion of coins that are quickly re-spent rises. The effect described is on turnover, not on the proportion of such coins.  
  Proposed fix: 같은 날 생성되고 지출된 코인은 지출량에는 포함되지만 하루 종료 시점의 보유량에는 포함되지 않습니다. 따라서 빠르게 다시 지출되는 코인의 회전율은 높아집니다. 분실되었거나 오래 움직이지 않은 코인은 보유량에 남아 회전율을 낮춥니다.
- **F35** (major, segment 131): “코인베이스” is left unexplained at first use. Also, “열두 개 연평균 일별 스톡의 평균” obscures the two averaging steps in the turnover denominator: first across days within each year, then across the twelve yearly values.  
  Proposed fix: Use “코인베이스 트랜잭션(블록의 채굴 보상을 지급하는 트랜잭션)을 비롯해” and “2014–2025년에 그 구간에서 지출된 sats 합계를 12로 나눈 값을, 열두 해 각각의 일평균 스톡을 구한 뒤 그 열두 값의 평균으로 나눈 것”.
- **F36** (major, segment 142): “각 크기가 얼마나 자주 지출되는지” makes a size itself the thing spent. The heading concerns coins of each size.  
  Proposed fix: 측정 방법: 코인, 크기, 그리고 크기별 코인이 얼마나 자주 지출되는지
- **F37** (critical, segment 144): “각 크기가 보유량에 비해 얼마나 자주 지출되는지” makes a size the thing spent and blurs the denominator. “평균적인 하루” can mean a representative day rather than a daily mean.  
  Proposed fix: 크기 구간마다 해당 구간에 담긴 비트코인의 보유량을 기준으로 지출 빈도를 측정합니다. 한 해 동안 그 구간에서 지출된 비트코인 양을 해당 구간의 일평균 비트코인 보유량으로 나눈 값입니다.
- **F38** (critical, segment 169): “2023–25년에 좁아졌습니다” places the narrowing within that period. “Narrowed by 2023–25” says the gap was already smaller when measured for that period, without dating the change more precisely.  
  Proposed fix: 비트코인의 큰 코인과 작은 코인 사이의 지출 빈도 격차는 2023–25년에 이르러 좁아져 있었습니다
- **F39** (major, segment 171): “코인 크기 각각이 … 지출” and “큰 코인과 작은 코인이 … 가까이 모여 있습니다” can make the alt text sound as though the sizes themselves were spent and then converged. The dots compare spending rates for size groups.  
  Proposed fix: 세 기간에 걸쳐 비트코인 코인의 여덟 가지 크기 구간별 연간 지출 빈도를 비교한 점 차트입니다. 2023–25년에는 큰 코인과 작은 코인의 지출 빈도가 훨씬 더 비슷했습니다.
- **F40** (major, segment 181): “코인 크기 각각이 … 지출” names the size as the thing spent, and “큰 코인과 작은 코인이 … 가까이 모여 있습니다” leaves the convergence metric unclear in standalone alt text.  
  Proposed fix: 세 기간에 걸쳐 비트코인 코인의 여덟 가지 크기 구간별 연간 지출 빈도를 비교한 점 차트입니다. 2023–25년에는 큰 코인과 작은 코인의 지출 빈도가 훨씬 더 비슷했습니다.
- **F41** (major, segment 191): “여덟 가지 크기가 … 가깝게 모여 있습니다” makes the sizes sound closer, and “보유량에 비해 더 자주” obscures that the horizontal axis compares spending frequency for equal holdings.  
  Proposed fix: <b>읽는 방법:</b> 2023–25년(가장 굵은 점)에는 여덟 가지 코인 크기 구간의 지출 빈도가 이전보다 훨씬 더 비슷했습니다. 각 행은 코인 크기 하나이고 각 점은 한 기간입니다. 오른쪽에 있을수록 같은 양의 비트코인을 기준으로 더 자주 지출되었다는 뜻입니다. 여덟 가지 크기 전체를 바탕으로 추정한 격차는 2014–19년의 약 54배에서 2023–25년의 6.5배로 줄었습니다.
- **F42** (major, segment 205): “아래쪽에서 위쪽까지 읽은 값” sounds like a vertical reading or difference on the graph. It does not identify the tested statistic as the fitted ratio of turnover in the largest band to turnover in the smallest.  
  Proposed fix: 검정 대상 통계량은 여덟 구간(번호 1~8)의 회전율에 자연로그를 취한 값에 직선을 맞춘 뒤, 그 직선으로 추정한 가장 큰 구간의 회전율을 가장 작은 구간의 회전율로 나눈 비율입니다.
- **F43** (major, segment 232): “소수 일수를 세지만” can mean counting a small number of days. The methodological difference is that the original bounds include fractions of days, but the denominator uses holdings measured at the end of each day.  
  Proposed fix: 원래의 상·하한 계산에서는 하루 미만의 시간도 일수의 일부로 반영하지만, 100+ BTC 구간의 회전율 분모는 하루 종료 시점의 보유량을 기준으로 합니다.
- **F44** (critical, segment 239): “블록 979,414에서 발행량” can mean bitcoin issued in that block alone. The validation threshold is a share of cumulative issuance through that block.  
  Proposed fix: T0: 재구성한 스톡이 블록 979,414까지 발행된 전체 비트코인의 99.9%에서 100% 사이여야 하고, b1–b8에서 코인 수가 음수인 날이 없어야 합니다. 조건을 충족하지 않으면 중단합니다. 결과: 통과(99.9996%).
- **F45** (major, segment 276): “단순 다중 입력” merges “simple, multi-input” into one label without preserving the source's distinction or punctuation. The source list is ambiguous enough that the exact category labels should be checked against P009b.  
  Proposed fix: Pending that check, preserve the source list's separation: “단일 입력 단순 트랜잭션(입력 하나에 출력 하나 또는 둘); 단순, 다중 입력, 일괄, 통합, 인스크립션, 기타”.
- **F46** (major, segment 289): “구성 방식을 거쳐도 기울기가 유지됨” sounds as though the gradient persists through the process of constructing transactions. The outcome class says the size gradient remains after adjusting for transaction construction.  
  Proposed fix: 사전에 정한 결과 분류: <b>트랜잭션 구성 방식을 보정해도 크기에 따른 경향이 유지됨</b>.
- **F47** (critical, segment 293): “누가 둘 중 어느 것을 바꾸었는지” changes the limitation from not knowing who spent or held bitcoin to not knowing who changed either quantity.  
  Proposed fix: 두 해를 비교한 것이므로 변화가 언제 일어났는지, 누가 비트코인을 지출했거나 보유했는지는 알 수 없습니다. 따라서 이 변화가 개별 보유자의 행동을 반영하는지는 아직 알 수 없습니다.
- **F48** (major, segment 296): “달라질 수 있는 것” asks what might change generally. The heading asks which quantity would change if the explanation in that row were correct.  
  Proposed fix: 이 설명이 맞다면 달라지는 항목
- **F49** (major, segment 298): “지출 시 나이로 검정함” can mean age was the instrument used to test something else. This row says transaction construction was tested for its relationship with age at spending, not for turnover.  
  Proposed fix: 지출 시점의 나이를 대상으로 검정함(구성 점검): 격차가 13.9배에서 4.78배로 줄지만 남아 있음
- **F50** (major, segment 309): “구간 사이에서 금액이 옮겨 가는 것” suggests that existing bitcoin amounts or coins move from one fixed band to another. The mechanism is that the same dollar amount falls in a different bitcoin band when the price changes.  
  Proposed fix: 가격이 변해 같은 달러 금액에 해당하는 비트코인 양이 다른 크기 구간에 속하게 되는 것
- **F51** (major, segment 316): “하나를 더합니다” does not identify what the study adds, and “한계를 둡니다” sounds like the study imposes a threshold rather than estimates a bound on the largest coins' contribution.  
  Proposed fix: 이 연구는 그 기간의 코인 크기별 회전율을 측정합니다. 크기별 지출 빈도 격차가 2023–25년에 크게 좁아졌음을 보여 줍니다. 또한 2020–22년 정점의 회전율 가운데 가장 큰 코인들이 설명할 수 있는 몫의 상한을 제시합니다.
- **F52** (major, segment 319): “한 트랜잭션이 … 큰 거스름돈을 돌려받거나” reverses the direction of the change: the transaction returns it to the sender. “코인 하나짜리 송금” can also mean a transfer of one bitcoin, rather than one using a single coin as input.  
  Proposed fix: Use “한 트랜잭션이 큰 금액을 보내면서 보낸 사람에게 큰 거스름돈을 돌려주거나” and “코인 하나를 입력으로 쓰는 가장 단순한 송금에서는”.
- **F53** (major, segment 320): The standalone title “큰 코인” leaves the currency unspecified. A headline using the glossary term “코인” must identify it as bitcoin.  
  Proposed fix: 큰 비트코인 코인은 12년 중 8년에 가장 자주 지출되었습니다
- **F54** (critical, segment 321): “보유된 비트코인당 각 코인 크기가 … 몇 번 지출” makes the metric sound like a count of spends or of sizes per bitcoin. It is the amount of bitcoin spent relative to holdings in each size band.  
  Proposed fix: 2014년부터 2025년까지, 각 크기 구간에서 한 해에 지출된 비트코인 양이 보유량의 몇 배였는지 보여 줍니다. 색이 진할수록 지출 빈도가 높습니다.
- **F55** (major, segment 322): “보유된 비트코인당 더 자주 지출” does not identify what was divided by holdings, and “106.8회” can be read as a count of spends instead of an annual rate in the standalone alt text.  
  Proposed fix: 비트코인 코인의 크기별 지출 빈도를 색으로 나타낸 표입니다. 2014년부터 2025년까지 해마다 한 행이 있고, 2026년은 현재까지의 자료를 별도 행으로 표시했습니다. 각 열은 하나의 크기 구간이며, 색이 진할수록 같은 양의 비트코인을 기준으로 더 자주 지출되었다는 뜻입니다. 가장 큰 코인(100 비트코인 이상)은 대부분의 해에 색이 가장 진했고, 2022년에 연 106.8회로 정점에 달했습니다.
- **F56** (major, segment 332): The standalone alt text leaves the normalization unclear in “보유된 비트코인당 더 자주 지출” and gives “106.8회” without identifying it as an annual rate.  
  Proposed fix: 비트코인 코인의 크기별 지출 빈도를 색으로 나타낸 표입니다. 2014년부터 2025년까지 해마다 한 행이 있고, 2026년은 현재까지의 자료를 별도 행으로 표시했습니다. 각 열은 하나의 크기 구간이며, 색이 진할수록 같은 양의 비트코인을 기준으로 더 자주 지출되었다는 뜻입니다. 가장 큰 코인(100 비트코인 이상)은 대부분의 해에 색이 가장 진했고, 2022년에 연 106.8회로 정점에 달했습니다.
- **F57** (critical, segment 360): “사람이 아니라 코인을 센 값” describes the share as a count of coins. The numerator and denominator are amounts of bitcoin spent; “coins not people” identifies the unit of observation, not the unit of the share.  
  Proposed fix: 큰 비트코인 코인에서 지출된 전체 비트코인 양 중 초대형 코인에서 나온 몫입니다. 분석 대상은 사람이 아니라 코인입니다.
- **F58** (major, segment 361): “큰 코인 전체 지출 중 가장 큰 코인들이 차지한 비중” leaves the standalone chart's denominator open to a count of spends or economic expenditure. The share is of the amount of bitcoin spent from large coins.  
  Proposed fix: 세 막대는 비트코인의 큰 코인에서 지출된 전체 비트코인 양 가운데 초대형 코인에서 나온 몫을 세 기간에 걸쳐 비교합니다. 그 몫은 2020–22년에 절반을 넘었고, 다른 두 기간에는 훨씬 작았습니다. 분석 대상은 사람이 아니라 코인입니다.
- **F59** (major, segment 366): “전체 지출 … 비중” does not identify the denominator as an amount of bitcoin and can be read as a share of spending events. This matters when the alt text is read without the chart notes.  
  Proposed fix: 세 막대는 비트코인의 큰 코인에서 지출된 전체 비트코인 양 가운데 초대형 코인에서 나온 몫을 세 기간에 걸쳐 비교합니다. 그 몫은 2020–22년에 절반을 넘었고, 다른 두 기간에는 훨씬 작았습니다. 분석 대상은 사람이 아니라 코인입니다.
- **F60** (major, segment 374): “지출된 것 중” leaves the table denominator unspecified. It is the amount of bitcoin spent from the 100+ BTC band, not the number of coins or spends.  
  Proposed fix: 100+ BTC 코인에서 지출된 비트코인 양 중 10,000+ BTC 코인에서 나온 몫
- **F61** (critical, segment 384): “보유된 비트코인당 각 코인 크기가 … 몇 번 지출” suggests counting how many times a size was spent. The annual numerator is the amount of bitcoin spent in each size band.  
  Proposed fix: 세 기간에 걸쳐, 각 크기 구간에서 한 해에 지출된 비트코인 양이 해당 구간 보유량의 몇 배였는지
- **F62** (major, segment 385): “기울기 차트” is an unexplained literal chart label, and “각 코인 크기가 … 몇 번 지출” leaves the reader unsure whether the listed values are counts or normalized rates.  
  Proposed fix: 세 기간에 걸쳐 비트코인 코인의 각 크기 구간에서 한 해에 지출된 비트코인 양이 보유량의 몇 배였는지 선으로 비교한 차트입니다. 100 비트코인 이상 코인은 43.7, 74.4, 16.8이며, 가장 작은 코인은 0.66, 0.65, 1.95입니다. 2023–25년에는 선들이 서로 가까워집니다.
- **F63** (major, segment 394): “가장 큰 크기와 가장 작은 크기의 격차” identifies the quantities being compared as coin sizes. The three multiples compare spending rates, fitted across all eight sizes.  
  Proposed fix: 가장 큰 코인과 가장 작은 코인의 지출 빈도 격차(여덟 크기 구간 전체로 추정): 54배, 38배, 그다음 6.5배.
- **F64** (major, segment 395): The standalone alt text uses the unexplained label “기울기 차트” and describes “코인 크기” as the thing spent. It does not clearly tell readers what the listed annual rates measure.  
  Proposed fix: 세 기간에 걸쳐 비트코인 코인의 각 크기 구간에서 한 해에 지출된 비트코인 양이 보유량의 몇 배였는지 선으로 비교한 차트입니다. 100 비트코인 이상 코인은 43.7, 74.4, 16.8이며, 가장 작은 코인은 0.66, 0.65, 1.95입니다. 2023–25년에는 선들이 서로 가까워집니다.
- **F65** (critical, segment 422): “그 크기가 많이 달라졌다는 뜻” says the coins changed size. Distance between dots in a row shows how much the spending rate for that fixed size changed. The last sentence likewise concerns convergence of rates, not sizes.  
  Proposed fix: <b>2022년 이후 코인 크기별 지출 빈도 격차가 좁아졌습니다.</b> 각 행은 코인 크기 하나를, 각 점은 해당 기간의 지출 빈도를 나타냅니다. 같은 행의 점들이 멀리 떨어져 있으면 그 크기 구간의 지출 빈도가 크게 달라졌다는 뜻입니다. 눈금은 일정한 수를 더하는 대신 배수로 커집니다: 1, 3, 10, 30, 100. 2023–25년(진한 점)에는 크기별 지출 빈도가 이전보다 훨씬 더 비슷했습니다.
- **F66** (major, segment 428): “매우 큰 코인이 생성된 직후 지출된 급증” does not make clear what surged. The surge was in very large coins being spent shortly after creation, not in the creation of very large coins.  
  Proposed fix: 가장 큰 코인 구간의 지출 빈도가 가장 높았던 기간에는, 초대형 코인이 생성된 지 얼마 지나지 않아 지출되는 일이 한때 급증했습니다.
- **F67** (major, segment 429): “각 코인 크기가 보유량에 비해 얼마나 자주 지출” makes a size the thing spent and obscures normalization by holdings. “한계를 둡니다” implies a threshold imposed by the authors, rather than a bound on the contribution.  
  Proposed fix: <b>이 연구가 더하는 것:</b> 우리가 검토한 연구 중에는 2014년부터 2025년까지 각 크기 구간의 비트코인 보유량을 기준으로 코인의 지출 빈도를 측정한 연구가 없었습니다. 이 연구는 그 기간에 대해 크기별 지출 빈도를 측정했습니다. 2023–25년에 크기별 격차가 크게 좁아졌음을 보여 주며, 2020–22년 정점의 회전율 가운데 가장 큰 코인들이 설명할 수 있는 몫의 상한도 제시합니다.
- **F68** (major, segment 456): “묶음 단위로 동결” describes a method of freezing by batch, losing the provenance detail that the original test was frozen together with its batch.  
  Proposed fix: 원래 검정을 해당 묶음과 함께 동결하고, 데이터를 열기 전에 비트코인에 타임스탬프를 찍음
- **F69** (major, segment 461): “구성 방식을 거쳐도” can read as passing through transaction construction. The result is that the gradient survives adjustment for construction, and the wording should match the outcome class in segment 289.  
  Proposed fix: 완료(2026년 12월 12일): 트랜잭션 구성 방식을 보정해도 크기에 따른 경향이 유지됨
- **F70** (critical, segment 470): “기계 판독 출력(data/p009c_correction.json)에 대한 정정 기록” attaches the correction filename to the original output. It is the separate correction record; data/p009c_results.json is the untouched frozen output.  
  Proposed fix: 기간별 검정의 기계 판독용 출력에 대한 정정 기록(data/p009c_correction.json): 재실행도, 기존 결과를 대체하는 확인 결과도 아닌 별도 파일입니다. 동결된 원래 출력(data/p009c_results.json)과 함께 제공되며, 원래 출력은 수정 없이 공개합니다. H3 판정은 서면 판정 규칙에 따릅니다.

## Could not verify

- Whether P009b uses “simple, multi-input” as one category or as two. The supplied English list is ambiguous, and the protocol itself was not supplied.
- The official titles of linked internal pages whose link text may be descriptive rather than their published title, including the methods note linked in segment 63.
- How the translated chart text is rendered in the actual charts and embeds; only the text segments were supplied.
