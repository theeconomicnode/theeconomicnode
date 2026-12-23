# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b4b19ce269bb429ee67f561e9d324c3dd90664847bb20e8c925f1043fa32d8be`; 19879 tokens in, 10646 out; about $0.15.

Segments reviewed this round: [1, 4, 17, 18, 38, 39, 42, 45, 48, 59, 69, 87, 103, 118, 123, 128, 148, 276, 283, 289, 291, 293, 297, 302, 305, 316, 319, 322, 332, 359, 380, 383, 385, 395, 404, 423, 425, 429, 449, 460, 468] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The main publication blocker is that several passages make turnover read like a count of spending events rather than the amount of bitcoin moved relative to the amount in each size band. Some passages also misstate the comparison period, the scope of a limitation, or what the analysis adjusted for.

## Findings

- **F1** (major, segment 1): “더 자주 지출” reads as a count of spending events. The standalone title does not tell readers that the comparison is relative to the amount of bitcoin in each size band.  
  Proposed fix: 2014–25년에는 큰 비트코인 코인의 보유량 대비 지출(이동)이 작은 코인보다 많았지만, 최근에는 격차가 줄었습니다
- **F2** (major, segment 4): “더 자주 지출(이동)됐지만” explains what spending means but still makes the finding sound like a comparison of event counts, not of amounts moved relative to stock.  
  Proposed fix: 2014–25년에는 보유량 대비 지출(이동)된 비트코인 양이 큰 비트코인 코인에서 작은 코인보다 많았지만, 최근에는 그 격차가 줄었습니다.
- **F3** (critical, segment 38): “2022년 이후” can include 2022, which “After 2022” excludes. “2014–19년과 2023–25년 사이에” also suggests changes observed in the intervening years rather than differences found by comparing the two periods. “지출 빈도” makes the rates sound like event frequencies.  
  Proposed fix: 2022년이 지난 뒤에는 코인 크기 구간별로 보유량 대비 지출된 비트코인 양의 차이가 줄었고, 이런 변화는 가장 큰 코인 구간에만 나타난 것이 아닙니다. 2014–19년과 2023–25년을 비교하면 세 가지 변화가 나타납니다.
- **F4** (critical, segment 39): “지출 빈도” makes the one-fifth-to-one-third comparison refer to how often spending events occurred. The comparison is between the two periods’ turnover rates for this size range.  
  Proposed fix: 0.01~1 비트코인 크기 구간의 회전율은 낮아졌습니다. 2023–25년에 보유량 대비 지출된 비트코인 양은 2014–19년의 오분의 일에서 삼분의 일 수준이었습니다.
- **F5** (critical, segment 42): “크기 구간 전체의 지출 빈도” rules out counting moves of an individual coin but still reads as a count of spending events across the band. The English distinguishes the band-level turnover rate from counts.  
  Proposed fix: 모든 기간에 보유량 대비 지출된 비트코인 양은 가장 큰 코인 구간에서 가장 작은 코인 구간보다 많았지만, 그 차이는 크게 달랐습니다. 이 수치는 각 크기 구간 전체의 회전율이며, 개별 코인이 몇 번 움직였는지를 센 것이 아닙니다.
- **F6** (critical, segment 45): “해마다 얼마나 자주 지출되었는지” can make 18.0 and 16.8 read as frequencies of spending events, even with “같은 양의 비트코인을 기준으로.” The chart compares annual amounts moved relative to stock.  
  Proposed fix: 가장 큰 비트코인 코인(100 비트코인 이상)에서 해마다 보유량의 몇 배에 해당하는 비트코인이 지출(이동)됐는지 보여 주는 차트입니다. 2026년 12월 8일까지의 값은 18.0으로, 2023–25년의 16.8에 가깝습니다. 2026년 데이터는 연구 작업이 끝날 때까지 따로 남겨 두었습니다.
- **F7** (critical, segment 48): “해마다 얼마나 자주 지출되었는지” can make 18.0 and 16.8 read as frequencies of spending events, even with “같은 양의 비트코인을 기준으로.” The chart compares annual amounts moved relative to stock.  
  Proposed fix: 가장 큰 비트코인 코인(100 비트코인 이상)에서 해마다 보유량의 몇 배에 해당하는 비트코인이 지출(이동)됐는지 보여 주는 차트입니다. 2026년 12월 8일까지의 값은 18.0으로, 2023–25년의 16.8에 가깝습니다. 2026년 데이터는 연구 작업이 끝날 때까지 따로 남겨 두었습니다.
- **F8** (critical, segment 59): “사람들의 지출 빈도가 전혀 달라지지 않았더라도” can refer to the group’s overall spending frequency staying unchanged. The hypothesis is that the gap could narrow without any individual changing how often they spend.  
  Proposed fix: 또는 개개인의 비트코인 이동 빈도에 아무 변화가 없었더라도, 보유 중인 중간 크기 코인에 더 많은 비트코인이 담기게 되었을 수도 있습니다.
- **F9** (critical, segment 103): “누적 생성에서 지출을 뺀 값” does not identify the stock as an amount of bitcoin rather than a count of outputs, and “일말 스톡 합” obscures that the denominator sums the stock measured at the end of each day.  
  Proposed fix: 각 구간의 보유량은 첫 블록부터 누적한 생성 금액에서 누적 지출 금액을 뺀 값입니다. 금액 기준 회전율 = 365.25 × 한 기간에 지출된 sats ÷ 그 기간의 매일 종료 시점 보유량 합계.
- **F10** (major, segment 103): “지폐 예측” can be read as a prediction about banknotes. The result runs opposite to the prediction derived from the comparison with banknotes.  
  Proposed fix: 지출 시점의 평균 나이는 96일에서 7–8일로 낮아져, 지폐의 패턴을 바탕으로 한 예측과 반대였습니다.
- **F11** (critical, segment 103): “코인마다 같은 비중으로 계산한” adds a weighting specification to the 0.7-day mean. Segment 123 specifies that weighting, but this English summary does not.  
  Proposed fix: 2020–22년 b8에서 지출된 비트코인 양의 54%, 평균 나이 0.7일
- **F12** (major, segment 103): “같은 날 안의 잦은 재지출” adds a frequency condition and can suggest repeatedly spending the same output. The point is that coins can be created and spent within the same day without appearing in end-of-day stock.  
  Proposed fix: 보유량은 매일 종료 시점의 합계이므로, 같은 날 생성되어 지출되는 코인은 회전율을 높이고 오래 움직이지 않은 코인은 회전율을 낮춥니다.
- **F13** (major, segment 148): “연간 가치 회전” does not clearly label an annual rate measured using bitcoin amounts, as distinct from the coin-weighted age measure that follows.  
  Proposed fix: 금액 기준 연간 회전율, 지출 시점의 평균 나이(일 단위, 코인마다 같은 비중으로 계산). 크기 구간별·기간별:
- **F14** (major, segment 276): “가치 가중 평균 지출 시 나이” leaves the weight and its relation to age unclear. “월 블록 부트스트랩” can also be read as resampling Bitcoin blocks rather than using months as the resampling blocks.  
  Proposed fix: 측정: 크기 구간별 지출 시점의 평균 나이(일). 각 코인에 담긴 비트코인 양을 가중치로 사용하고, 2014–2025년 데이터를 합쳐 구한 트랜잭션 종류 구성으로 표준화했습니다(입력이 하나인 단순 트랜잭션, 즉 입력 하나에 출력 하나 또는 둘인 것; 단순, 다중 입력, 일괄 처리, 통합, 인스크립션, 기타). R = 구간 b1(1,000–9,999 sats) ÷ 구간 b8(100 BTC 이상). 불확실성: 한 달을 하나의 블록으로 삼아 부트스트랩으로 1,000회 재표집했습니다.
- **F15** (major, segment 289): “트랜잭션 구성 방식을 보정해도” suggests that the analysis adjusted how transactions were built. It standardized the mix of transaction kinds and checked whether the age gradient by size remained.  
  Proposed fix: 사전에 정한 결과 분류: <b>트랜잭션 종류 구성을 같게 맞춰도 코인 크기에 따른 지출 시점의 나이 차이가 유지됨</b>.
- **F16** (critical, segment 291): “사람들의 지출 빈도가 전혀 달라지지 않았더라도” can refer to the group’s overall spending frequency staying unchanged. The hypothesis is that the gap could narrow without any individual changing how often they spend.  
  Proposed fix: 또는 개개인의 비트코인 이동 빈도에 아무 변화가 없었더라도, 보유 중인 중간 크기 코인에 더 많은 비트코인이 담기게 되었을 수도 있습니다.
- **F17** (major, segment 293): “누가 비트코인을 지출했거나 보유했는지도” makes the limitation about identifying spenders or holders in general. “Who did either” refers to who was behind either of the two changes just described.  
  Proposed fix: 두 해를 비교한 것이므로 변화가 언제 일어났는지는 알 수 없으며, 어느 쪽 변화에 누가 기여했는지도 알 수 없습니다. 따라서 이 변화가 개별 보유자의 행동을 반영하는지는 아직 알 수 없습니다.
- **F18** (critical, segment 316): “각 크기의 스톡에 비해 코인 크기별 회전을 측정” makes stock sound like a separate comparator rather than the denominator. “크기 격차” then makes the result sound like the coins’ sizes converged, rather than their turnover rates.  
  Proposed fix: 우리가 검토한 연구 가운데 2014년부터 2025년까지 코인 크기 구간별로 보유량 대비 지출된 비트코인 양, 즉 회전율을 측정한 연구는 찾지 못했습니다. 이 연구에서는 그 기간의 회전율을 측정했습니다. 이 측정은 2023–25년에 크기 구간별 회전율 격차가 크게 좁아졌음을 보여 줍니다.
- **F19** (major, segment 319): “보낸 사람에게” adds an attribution to a person. The English describes a transaction that returns a large change output without identifying who receives it.  
  Proposed fix: 한 트랜잭션에서 큰 금액이 전송되고 큰 거스름돈이 나오거나, 한 서비스가 많은 코인을 하나로 모으면, 큰 코인이 생성되어 빠르게 지출됩니다.
- **F20** (critical, segment 319): “지출되는 빈도 격차의 어떤 부분이라도 구성 방식이 원인이라는 것을” both mislabels the turnover gap as a frequency gap and makes the scope of the causal limitation hard to parse. The age check does not establish that transaction construction causes any part of the turnover gap.  
  Proposed fix: 다만 이 점검으로는 트랜잭션을 만드는 방식이 코인 크기별 회전율 격차에 조금이라도 영향을 주었는지 알 수 없습니다.
- **F21** (major, segment 322): The standalone alt text defines the color using “지출 빈도” and “더 자주 지출될수록,” which suggest event counts, but correctly describes 106.8 as an amount-to-stock ratio. These read as different measures.  
  Proposed fix: 비트코인 코인의 크기 구간별로 연간 지출된 비트코인 양이 보유량의 몇 배였는지를 색의 진하기로 보여 주는 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계 시점까지의 수치를, 열은 코인 크기 구간을 나타냅니다. 보유량 대비 지출된 비트코인 양이 많을수록 색이 진합니다. 가장 큰 코인(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에 연간 지출량이 보유량의 106.8배로 정점에 이르렀습니다.
- **F22** (major, segment 332): The standalone alt text defines the color using “지출 빈도” and “더 자주 지출될수록,” which suggest event counts, but correctly describes 106.8 as an amount-to-stock ratio. These read as different measures.  
  Proposed fix: 비트코인 코인의 크기 구간별로 연간 지출된 비트코인 양이 보유량의 몇 배였는지를 색의 진하기로 보여 주는 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계 시점까지의 수치를, 열은 코인 크기 구간을 나타냅니다. 보유량 대비 지출된 비트코인 양이 많을수록 색이 진합니다. 가장 큰 코인(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에 연간 지출량이 보유량의 106.8배로 정점에 이르렀습니다.
- **F23** (critical, segment 404): “지출 빈도 격차” makes 54, 38, and 6.5 sound like fitted ratios of spending-event frequencies. They are fitted ratios of turnover rates.  
  Proposed fix: 여덟 크기 구간의 회전율에 맞춘 추세선으로 구한 최대·최소 크기 구간의 회전율 격차: 54배, 38배, 그다음 6.5배.
- **F24** (critical, segment 423): “코인이 한 해에 몇 번 지출되었는지” makes the plotted values sound like counts of repeat spending. “값을 한 해 전체로 환산한 것으로, … 보지 않았던 해입니다” also conflates the annualized value with the year whose data were held back.  
  Proposed fix: 각 선의 끝은 해당 기간에 100 BTC 이상 코인 구간에서 연간 지출된 비트코인 양이 보유량의 몇 배였는지를 나타냅니다. 속이 빈 점은 2026년 12월 8일까지의 회전율을 연간 기준으로 환산한 값입니다. 검정을 확정할 당시에는 2026년 데이터를 살펴보지 않았습니다. 사전에 정한 점검은 12월 8일까지의 데이터를 연간 기준으로 환산한 회전율이 2020–22년 수준의 절반 이하인지 보는 것이었습니다(그 수준의 0.24배였습니다).
- **F25** (critical, segment 429): “코인의 지출 빈도” suggests the study counted spending events; “크기 격차” suggests coin sizes themselves converged. The measured gap was between size bands’ amounts spent relative to stock.  
  Proposed fix: <b>이 연구가 더하는 것:</b> 우리가 검토한 연구 가운데 2014년부터 2025년까지 코인 크기 구간별로 보유량 대비 지출된 비트코인 양을 측정한 연구는 찾지 못했습니다. 이 연구에서는 그 기간의 수치를 측정했습니다. 이 측정은 2023–25년에 크기 구간별 회전율 격차가 크게 좁아졌음을 보여 줍니다.
- **F26** (major, segment 449): “기간별 검정 동결 출력” can be mistaken for transaction outputs in this list of blockchain data. Here “output” means the results produced by the test run.  
  Proposed fix: 기간별 검정의 실행 결과를 실행 당시 그대로 동결해 둔 파일
- **F11@r1** (major, segment 63): The explanatory link “why a transaction is not always a payment” remains in English, while its Korean wording sits outside the link. Korean readers do not get the same usable link text.  
  Proposed fix: Replace the parenthetical link with (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">트랜잭션이 항상 지불인 것은 아닌 이유</a>).

## Could not verify

- With the intervening segments omitted, I could not verify page-wide first-use glosses, whether cross-referenced labels match their destination headings, or how the chart alt text appears alongside the rendered charts.
