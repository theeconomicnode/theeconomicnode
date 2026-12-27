# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f7ff09a73c17f19cbf2dcaa6be215d25137ee440f0bad7709bb23cb9ad052b8c`; 19460 tokens in, 8031 out; about $0.12.

Segments reviewed this round: [5, 11, 12, 13, 14, 15, 23, 30, 33, 37, 55, 79, 101, 104, 108, 134, 137, 182, 185, 188, 191, 243, 244, 266, 275, 291] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. Several passages blur which outputs meet a criterion, what the percentages refer to, or whether a comparison pools days. Some standalone texts also need to name the coins being counted or explain the comparison in plain Korean.

## Findings

- **F1** (major, segment 12): “성긴 비트코인 간격에 맞는” and “촘촘한 비트코인 간격에 맞는” do not make clear that the amounts are exact multiples of larger or smaller bitcoin increments. “간격에 맞는” can be read as falling within an interval.  
  Proposed fix: 지난해 소액 코인 가운데 달러 값이 딱 떨어지는 경우는 큰 비트코인 단위의 배수로 딱 떨어지는 경우의 약 두 배였습니다. 작은 비트코인 단위의 배수로 딱 떨어지는 경우는 달러 값이 딱 떨어지는 경우보다 적지 않았습니다.
- **F2** (major, segment 13): “열 달러어치 비트코인 간격에 맞는” and “한 달러어치 비트코인 간격에 맞는” obscure what is tested: whether the amount is an exact multiple of each bitcoin increment, not whether it falls within a dollar-sized interval.  
  Proposed fix: 2025년에는 달러로 딱 떨어지는 경우가 열 달러어치 비트코인의 배수로 딱 떨어지는 경우보다 많았습니다. 한 달러어치 비트코인의 배수로 딱 떨어지는 경우는 전체 소액 금액의 5.6%였으며, 달러로 딱 떨어지는 경우보다 적지 않았습니다.
- **F3** (major, segment 15): “성긴 비트코인 간격에 맞는” and “촘촘한 비트코인 간격에 맞는” leave readers to infer the exact-multiple rule instead of telling them what was counted.  
  Proposed fix: 단서이지 입증은 아닙니다. 2025년 소액 코인(100달러 미만)은 달러 값이 딱 떨어지는 경우가 큰 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았습니다. 작은 비트코인 단위의 배수로 딱 떨어지는 경우는 달러 값이 딱 떨어지는 경우만큼 많았습니다.
- **F4** (major, segment 23): Read on its own, “작은 비트코인 단위의 배수로 딱 떨어지는 소액 코인” names bitcoin as the comparison unit but leaves “소액 코인” open to a reading about other cryptocurrencies.  
  Proposed fix: 비트코인에서 금액이 작은 코인 중 작은 비트코인 단위의 배수로 딱 떨어지는 비율: 연도별 수치와 초기·최근 기간의 평균
- **F5** (critical, segment 37): “두 지표가 서로 벌어지는” says the gap is widening. “The two measures could be drifting” allows the measures to shift without specifying what happens to the gap.  
  Proposed fix: 두 지표의 변화는 사람들의 행동 때문이 아니라 측정 방식 자체 때문일 수 있습니다.
- **F6** (critical, segment 134): “검정 대상이 될 수 없게 된” says the small outputs became ineligible to be tested. The English says they became too small to pass the 10,000-sat criterion, not that they were removed from the analysis.  
  Proposed fix: 금액이 너무 작아 10,000 sats 기준을 충족할 수 없게 된 소액 출력이 얼마나 되는지, 달러 하한보다 작은 출력이 얼마나 되는지에 대한 추정은 이 페이지에 없습니다. 집계되는 모든 출력이 1,000 sats 이상이므로, 1,000 sats 지표에서는 금액이 너무 작아 기준을 아예 충족할 수 없는 경우가 없습니다.
- **F7** (critical, segment 137): “10,000 sats에서 0.01%, 1,000 sats에서 0.1%를 뺌” reads as subtracting percentages from the sat amounts themselves. The adjustment is to the measured shares for those two increments.  
  Proposed fix: 프로토콜에서 sats에 균등분포를 가정해 적용한 우연 보정(10,000 sats 기준 비율에서 0.01%를, 1,000 sats 기준 비율에서 0.1%를 뺌)
- **F8** (major, segment 182): “핵심 결과와 함께” says the 1,000-sat result accompanies the main finding, but drops the explicit disclosure that it is stated next to the headline.  
  Proposed fix: 1,000 sats 기준의 결과는 제목 바로 옆에 밝히며
- **F9** (critical, segment 182): “10,000 sats의 감소” makes 10,000 sats sound like the amount that declined. The percentages refer to the declining share of outputs that are exact multiples of 10,000 sats.  
  Proposed fix: 정확히 10,000 sats의 배수인 출력 비율의 감소(2015–19년 16.24%, 2022–26년 2.99%)는 동결된 검정에 포함되지 않았으며, 관찰된 변화를 서술한 것일 뿐입니다.
- **F10** (major, segment 185): “변동성이 그중 얼마나 설명하는지” leaves the referent of “그중” unclear and can point back to the days being grouped. The limitation is that grouping days does not tell us how much volatility explains the low 2024 dollar share.  
  Proposed fix: 평온한 날에는 2.2%로 여전히 낮습니다. 날을 가격 변동폭에 따라 나누어도, 2024년 달러 비율이 낮았던 것을 변동성으로 얼마나 설명할 수 있는지는 알 수 없습니다.
- **F11** (major, segment 188): In this standalone chart title, “소액 코인 100개당” does not identify the counted coins as bitcoin. Later in the title, bitcoin is named only as the unit used for comparison.  
  Proposed fix: 해마다 금액이 작은 비트코인 코인 100개 중, 달러로 딱 떨어지는 코인은 큰 비트코인 단위의 배수로 딱 떨어지는 코인보다 몇 개 더 많았는가
- **F12** (critical, segment 243): “마지막 관찰 연도인 2026년 12월 8일” calls December 8 an observation year. That date is the observation cutoff in the final year, and the distinction limits what “lasting” means.  
  Proposed fix: “지속”은 마지막 관찰 연도의 관찰 종료일인 2026년 12월 8일까지를 뜻하며, 그 이후 연도에 대해서는 아무것도 말해 주지 않습니다.
- **F13** (critical, segment 266): “모든 날과 평온한 날 모두 … 높고” can read as a dollar lead on every individual day. The finding compares pooled shares for all days and for calm days only, with the calm-day check limited to the 10,000-sat increment.  
  Proposed fix: 단순 트랜잭션의 소액 출력에서 달러로 딱 떨어지는 순비율은 2025년과 2026년 현재까지, 전체 날짜를 합쳐 비교했을 때와 평온한 날만 묶어 비교했을 때 모두 10,000 sats의 배수 비율보다 높았습니다. 평온한 날에는 10,000 sats 기준만 점검했으며, 전체 날짜를 합친 비교에서 달러 순비율은 1,000 sats의 배수 비율보다 높지 않았습니다.
- **F14** (major, segment 266): “장기적인 산술 변화” does not identify the change in the gap, and “금액이 줄어든” can mean the amounts themselves got smaller. The finding is that the falling share of round-bitcoin amounts accounts for most of the long-run change in the gap.  
  Proposed fix: 장기적인 격차 변화를 수치로 나누어 보면, 대부분은 비트코인으로 딱 떨어지는 금액의 비율이 낮아진 데서 비롯됩니다. 이 비율이 낮아진 것은 비트코인 쪽을 살펴본 <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a>가 이미 관찰했습니다.
- **F15** (major, segment 291): “우연을 뺀 값” does not tell a standalone reader what was subtracted from the blue bars. The adjustment removes the share expected to match by chance.  
  Proposed fix: 파란색은 달러로 딱 떨어지는 비율에서 우연히 그렇게 보일 것으로 예상되는 비율을 뺀 값이고, 주황색은 정확히 10,000 sats의 배수인 비율입니다.
- **F1@r2@r3** (major, segment 2): The standalone description uses “동결한 예측을 … 블록으로 검정했습니다,” which makes a straightforward test of predictions sound like unexplained technical procedure.  
  Proposed fix: 소액의 비트코인 금액은 요즘 달러로 딱 떨어질까요, 비트코인으로 딱 떨어질까요? 데이터를 열어 보기 전에 예측을 확정해 두고, 2010년부터의 모든 블록을 분석해 그 예측이 맞는지 살펴봤습니다.

## Could not verify

- Whether the required first-use glosses appear at the actual first occurrences on the page, because earlier segments were not supplied.
- Whether the linked heading in segment 108 and the quoted chart title in segment 191 exactly match their published Korean labels.
- Whether the bar styling described in segment 33 matches the chart, and what quantity the 5.0% in segment 291 labels in the table below; the chart and table were not supplied.
