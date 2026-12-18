# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d0aaf10a8a5c13dbaf1118c025c300469ad59e6090b3572815a18bc9f25992f8`; 37844 tokens in, 11314 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish turnover from a count of spending events, preserve which size bands and years the findings apply to, and clarify several statements about methods and limitations.

## Findings

- **F1** (major, segment 5): “코인의 크기는 제각각입니다” says that sizes vary but loses the point that a coin can be any size. “작은 잔돈만” also adds an exclusivity that is not in the English.  
  Proposed fix: 비트코인은 코인이라고 부르는 별개의 조각으로 보유하며, 코인의 크기는 정해져 있지 않습니다. 아주 큰 코인은 가만히 있고 작은 잔돈은 돌아다닐 것이라고 예상할 수 있습니다.
- **F2** (critical, segment 13): “100 BTC 이상 코인은 연간 18회 지출되었습니다” can be read as a count of spending events, or as 18 spends per coin. The figure is the annualised turnover of the size band.  
  Proposed fix: 2026년 12월 8일까지의 데이터로 계산한 100 BTC 이상 코인 구간의 연간 회전은 18회였습니다. 2023–25년의 17회에 가깝고, 2020–22년의 74회보다 훨씬 낮습니다.
- **F3** (major, segment 25): “가장 작은 크기는” reads as the single smallest band, whereas the English says that the cells for the smallest sizes, plural, darken slightly.  
  Proposed fix: 2020년부터 중간 크기 구간(0.01~1 BTC)의 칸은 옅어지고, 가장 작은 쪽의 여러 크기 구간에 해당하는 칸은 조금 진해집니다.
- **F4** (major, segment 37): “가장 작은 크기는” reads as the single smallest band. The finding in this repeated chart description applies to multiple bands at the small end.  
  Proposed fix: 2020년부터 중간 크기 구간(0.01~1 BTC)의 칸은 옅어지고, 가장 작은 쪽의 여러 크기 구간에 해당하는 칸은 조금 진해집니다.
- **F5** (major, segment 51): “가운데 열” and “왼쪽 열” can each be read as a single column. The English describes changes across groups of columns.  
  Proposed fix: 그 뒤로는 가운데에 있는 여러 열의 칸이 옅어지고, 왼쪽에 있는 여러 열의 칸이 조금 진해집니다.
- **F6** (critical, segment 54): “2022년 이후” can include 2022. The English places the narrowing after 2022, not in the peak year itself.  
  Proposed fix: 2023년부터 코인 크기별 회전 격차가 줄었습니다
- **F7** (critical, segment 95): “2022년 이후” can include 2022, and “가장 큰 구간” narrows “at the top” to a single band rather than the upper end of the size range.  
  Proposed fix: 2023년부터 코인 크기 구간별 회전이 서로 비슷해졌으며, 이런 변화는 큰 코인 구간에만 국한되지 않았습니다.
- **F8** (major, segment 120): “중간과 위쪽” can refer to positions in the chart rather than the middle and upper coin-size bands. “우리의 검정이나 이유에 대한 설명이 아닙니다” also blurs two separate qualifications: this was not a test, and it does not explain why the slowdown happened.  
  Proposed fix: 중간 크기 구간과 큰 크기 구간에서는 회전이 둔화한 요인이 서로 달랐습니다. 각 크기 구간에서 2016년과 2025년 두 해 사이의 회전 변화를 비트코인 지출량의 변화와 보유량의 변화로 나누어 보았습니다. 이는 선택한 두 해의 수치를 산술적으로 분해한 것일 뿐, 이 연구의 검정에 해당하지도 않고 변화의 원인을 설명하지도 않습니다.
- **F9** (major, segment 135): “어떤 크기 구간을 누가 보유하는지, 그 구간이 왜 움직이는지” makes the band itself the thing held and moved. The limitation concerns the coins in each band.  
  Proposed fix: 각 크기 구간에 속한 코인을 누가 보유하는지, 그 코인들이 왜 움직이는지는 알 수 없으며, 누구도 식별하려 하지 않습니다.
- **F10** (critical, segment 136): “해마다의 일평균 종가” does not clearly identify what is averaged. The dollar equivalents use the average of the daily closing prices within each year.  
  Proposed fix: 각 연도의 일일 종가를 평균한 가격으로 환산하면, 1,000–10,000 sats는 2014년에는 약 반 센트에서 다섯 센트, 2025년에는 약 1달러에서 10달러의 가치였습니다.
- **F11** (critical, segment 140): “움직이지 않고 보유되는” adds that the middle-sized coins do not move. “지출 빈도에는 아무 변화가 없는데도” also loses the distinction between unchanged spending frequency for each person and an unchanged aggregate spending rate.  
  Proposed fix: 또는 어느 누구도 지출하는 빈도를 바꾸지 않았는데도, 더 많은 비트코인이 중간 크기 코인에 보유되었을 수도 있습니다.
- **F12** (major, segment 141): “도 마찬가지입니다” can attach the listed mechanisms to the immediately preceding scenario of more bitcoin being held without a change in spending. The English lists them as additional possible explanations for the narrowing.  
  Proposed fix: 지갑의 코인 선택 및 잔돈 처리 기본 설정, 일괄 처리, 통합(여러 작은 코인을 하나로 합치기), 그리고 고정된 비트코인 기준 구간 사이에서 금액의 분포를 바꾸는 가격 변동도 격차가 줄어든 이유일 수 있습니다.
- **F13** (critical, segment 142): “가장 큰 구간” limits the spending-driven slowdown to the single largest band. “The top sizes” refers to multiple bands at the large end.  
  Proposed fix: 중간 크기 구간의 회전이 둔화한 것은 주로 그 구간에 더 많은 비트코인이 보유되었기 때문이고, 큰 코인 구간들의 회전이 둔화한 것은 주로 지출량이 줄었기 때문입니다.
- **F14** (critical, segment 146): “2023년 이전에는 … 그 뒤로는” leaves 2023 on an ambiguous side of the comparison. The English includes 2023 in the period with the much smaller gap.  
  Proposed fix: 격차는 2022년까지는 매우 컸고, 2023년부터는 훨씬 작았습니다.
- **F15** (critical, segment 149): “2020년 이후” can include 2020, but “after 2020” excludes it.  
  Proposed fix: 2020년이 지난 뒤에는 왜 훨씬 더 많은 비트코인이 0.001~1 BTC 코인에 자리 잡았을까요?
- **F16** (critical, segment 150): “2022년 이후” can include 2022, but the question concerns the increase after that year. “코인이 빨라진” also leaves unclear that it is turnover that increased.  
  Proposed fix: 2023년부터 가장 작은 코인 구간의 회전이 빨라진 것은 수수료 여건상 이 코인들을 옮길 수 있었기 때문일까요, 아니면 이 코인들이 생성된 방식 때문일까요?
- **F17** (major, segment 152): “큰 보유자” does not clearly say what makes the holders large. The distinction is between the amount in a coin and the amount of bitcoin a holder owns.  
  Proposed fix: 금액이 큰 코인이 움직인다고 해서 비트코인 대량 보유자가 지출하는 것과 같지는 않으며, 한 기간의 패턴이 다음 기간에는 유지되지 않을 수 있습니다.
- **F18** (major, segment 158): “큰 보유자들” does not clearly refer to holders with large bitcoin holdings.  
  Proposed fix: 비트코인 대량 보유자들이 지출하고 있다는 뜻인가요?
- **F19** (major, segment 168): “맥락을 제공하는 연구:” makes the linked study sound like the one providing context. The English says the present study provides context for the linked study.  
  Proposed fix: <b>이 연구가 맥락을 제공하는 관련 연구:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less</a> [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체는 덜 자주 움직입니다].
- **F20** (critical, segment 183): “두 번째 전체 스캔 … 에서 생성된 출력” can mean outputs generated by the scan itself. The scan supplied the data used to tabulate transaction outputs created and spent on the blockchain.  
  Proposed fix: 두 번째 전체 스캔(블록 0~979,414) 결과를 바탕으로, 생성된 출력과 지출된 출력 각각의 일별 건수와 금액을 크기 구간(b1 1,000–9,999 sats … b8 100 BTC 이상)별로 집계했습니다.
- **F21** (critical, segment 201): “100+ BTC 지출 가치의 54%” can mean 54% of the value of spends of 100 BTC or more. The denominator is the total bitcoin spent from coins individually sized at 100 BTC or more.  
  Proposed fix: 생성 시 금액이 10,000 BTC 이상이었던 코인은 2020–22년 100 BTC 이상 코인에서 지출된 전체 비트코인 금액의 54%를 차지했습니다(지출된 코인마다 같은 비중으로 계산한 평균 나이: 0.7일).
- **F22** (critical, segment 244): “가장 빨리 움직이는 코인일수록 회전을 낮춥니다” implies a progressively larger effect as coins move faster. The English says only that turnover is depressed most for the fastest-moving coins.  
  Proposed fix: 이 때문에 보유량이 부풀려지고, 회전은 가장 빠르게 움직이는 코인에서 가장 크게 낮아집니다.
- **F23** (critical, segment 246): “감소의 72%가 지출에서” leaves the denominator of 72% unclear immediately after the spending and stock changes. The 72%, 95% and 89% figures are shares of the turnover decline attributable to lower spending.  
  Proposed fix: 1–10 BTC: 지출 −71%, 스톡 +60%(회전 감소분의 72%는 지출 감소에 해당). 10–100 BTC: 지출 −66%, 스톡 +5%(회전 감소분의 95%는 지출 감소에 해당). 100+ BTC: 지출 −81%, 스톡 +23%(회전 감소분의 89%는 지출 감소에 해당).
- **F24** (major, segment 312): “최종 기여 점검” does not identify what contribution was checked and can read like a check of contributors' work. This is a prior-research check of what the study adds.  
  Proposed fix: 선행 연구 점검: 착수 시 A 단계, 기간 검정 전 B 단계, 이 연구가 선행 연구에 무엇을 더하는지 최종 점검
- **F25** (critical, segment 358): “해석상 유의 사항” restricts the unchanged caveats to interpretation. The English says no caveat changed, including any about data or methods.  
  Proposed fix: 아니요. 글의 표현만 바뀌었으며, 수치, 발견, 유의 사항, 차트는 바뀌지 않았습니다.

## Could not verify

- Whether the rendered page shows a 2026 share and mean age for the 10,000+ BTC coins. The supplied English chart descriptions in segments 81 and 86 give both values, while segment 242 says neither is shown. The translation carries over that discrepancy.
