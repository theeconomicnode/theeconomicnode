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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation needs to make clear that the second scan’s results were not yet viewed when the predictions were fixed, that the comparisons are between frequencies rather than between currencies or step sizes, and that the long-run decline concerns the share of round-bitcoin amounts, not the size of those amounts.

- **F17** (major, segment 2): In the standalone description, “두 번째 스캔의 출력을 열기 전에” uses “출력,” the glossary term for a transaction output. The English refers to opening the results produced by the second scan, not opening Bitcoin outputs.  
  Proposed fix: 두 번째 스캔에서 나온 결과를 열어 보기 전에 미리 정해 둔 예측을 바탕으로, 2026년 12월 9일까지의 블록을 검정했습니다.
- **F18** (major, segment 8): “한 간격 크기에서는” does not tell a standalone reader that the step is the bitcoin unit used to decide whether an amount is round.  
  Proposed fix: <b>2025년에는 비트코인 금액이 한 가지 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 더 흔했지만, 더 작은 비트코인 단위의 배수인 경우보다는 덜 흔했습니다.</b>
- **F19** (major, segment 11): “성긴 비트코인 간격을 앞섰지만, 촘촘한 비트코인 간격은 달러를 앞섰습니다” compares an interval with a currency. The finding compares how often amounts met each rounding definition.  
  Proposed fix: 2025년에는 100달러 미만의 소액이 달러로 딱 떨어지는 경우가 많았습니다. 달러로 딱 떨어지는 경우는 큰 비트코인 단위의 배수인 경우보다 많았지만, 더 작은 비트코인 단위의 배수인 경우보다는 적었습니다.
- **F20** (major, segment 12): “약 두 배 많았습니다” can be read as an excess of about twice the comparison count rather than a total frequency of about twice that count. “성긴 비트코인 간격에 맞는 경우” also leaves the rounding criterion unclear.  
  Proposed fix: 지난해 소액 가운데 달러로 딱 떨어지는 경우는 큰 비트코인 단위의 배수인 경우의 약 두 배였습니다. 더 작은 비트코인 단위의 배수인 경우는 앞의 두 경우 중 어느 쪽보다도 많았습니다.
- **F21** (major, segment 13): “성긴 간격에서는 달러가 비트코인을 앞섰습니다” can sound like a comparison of currency performance. It does not say that the larger step defines which amounts count as round in bitcoin.  
  Proposed fix: 2025년에는 큰 비트코인 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 더 많았습니다. 더 작은 비트코인 단위에서는 소액의 5.6%가 그 단위의 배수였고, 달러로 딱 떨어지는 비율은 그보다 높지 않았습니다.
- **F22** (major, segment 14): “성긴 비트코인 간격보다 … 경우가 많았지만, 촘촘한 간격보다 많지는 않았습니다” compares the frequency with the intervals themselves, not with the frequencies of amounts that met the two bitcoin criteria.  
  Proposed fix: 큰 금액은 반대였습니다. 비트코인으로 딱 떨어지는 경우가 훨씬 많았습니다. 2025년에는 100달러 미만의 소액이 큰 비트코인 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 많았지만, 더 작은 비트코인 단위의 배수인 경우보다 많지는 않았습니다.
- **F23** (critical, segment 15): “주요 어림 단위” implies approximation. The English compares dollar-round amounts with amounts that fall exactly on bitcoin’s main round units.  
  Proposed fix: 단서이지 입증은 아닙니다. 2025년에는 소액이 비트코인의 주요 단위로 딱 떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많았습니다.
- **F24** (major, segment 25): “달러로 딱 떨어지는 파란 선” makes the blue line itself round in dollars. The line represents the share of amounts that were round in dollars.  
  Proposed fix: 2025년에 달러로 딱 떨어지는 금액의 비율을 나타내는 파란 선(3.9%)은 주황 실선(2.0%)보다 높고 주황 파선(5.6%)보다 낮습니다.
- **F25** (major, segment 31): “성긴 비트코인 간격으로 딱 떨어졌고” leaves a standalone chart reader to guess what qualifies an amount for the 10.9% share.  
  Proposed fix: 큰 금액 중 10.9%는 큰 비트코인 단위의 배수였고, 0.4%는 달러로 딱 떨어졌습니다
- **F26** (major, segment 32): “달러와 비트코인으로 딱 떨어진 금액의 비율” can be read as one share of amounts that were round in both units. The chart compares two separate shares.  
  Proposed fix: 2025년 금액 크기별 비교: 달러로 딱 떨어진 비율과 비트코인으로 딱 떨어진 비율
- **F27** (major, segment 74): “짧은 이메일을 보냅니다” gives the Monday schedule but leaves out the explicit promise of one email each week.  
  Proposed fix: 매주 월요일, 그 주의 새로운 비트코인 연구를 담은 짧은 이메일을 한 통 보냅니다.
- **F28** (major, segment 83): “A2는 유형으로 등급을 매깁니다” can suggest that a type is used to assign a grade. The English says that A2’s result is assigned to a class, as distinct from a pass/fail decision.  
  Proposed fix: 나머지(T2, T3, T5, T6, A1)는 각각 자체 규칙에 따라 통과 또는 불통과로 판정하며, A2의 결과는 유형별로 분류합니다.
- **F29** (major, segment 141): “배치 형태” and “배치는” do not use the glossary term “일괄” and can be read as referring to the arrangement of outputs rather than to a transaction shape associated with batching.  
  Proposed fix: 일괄 처리 형태의 트랜잭션(출력 열 개 이상)의 출력은 <a href="#evidence">방법과 전체 결과</a>에 따로 보고합니다. 일괄 처리 트랜잭션은 어느 거래소, 결제 처리업체 또는 수탁 서비스에서든 나올 수 있습니다.
- **F30** (major, segment 187): “비트코인의 큰 간격보다” compares a frequency directly with a step size. The chart title should compare the frequency of dollar-round amounts with the frequency of amounts that are multiples of the larger bitcoin unit.  
  Proposed fix: 2025년에는 소액이 큰 비트코인 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 더 많았습니다
- **F31** (major, segment 188): “성긴 비트코인 간격에 맞는 금액” does not explain the bitcoin criterion to a reader seeing the chart text on its own.  
  Proposed fix: 해마다 소액 100건 가운데, 달러로 딱 떨어진 금액은 큰 비트코인 단위의 배수인 금액보다 몇 건 더 많았는가
- **F32** (major, segment 262): “비트코인에 가격이 있는 역사” is a literal rendering that obscures the comparison’s scope: the full period for which Bitcoin price data were available.  
  Proposed fix: 비트코인 가격 자료가 있는 전체 기간(2010년 8월~2026년 12월)에 걸쳐
- **F33** (major, segment 266): “10,000 sats 비율” and “1,000 sats 비율” can be read as the shares of outputs worth exactly those amounts. The two figures refer to shares of outputs whose amounts are multiples of the respective units.  
  Proposed fix: 단순 트랜잭션의 소액 출력에서 달러로 딱 떨어지는 순비율은 2025년과 2026년 집계 기간에 모든 날을 포함했을 때도, 평온한 날만 봤을 때도 10,000 sats의 배수인 출력의 비율보다 높았습니다(평온한 날 점검은 큰 단위에만 적용했습니다). 다만 1,000 sats의 배수인 출력의 비율보다는 높지 않았습니다.
- **F34** (critical, segment 266): “비트코인으로 딱 떨어지는 금액이 줄어든” can mean that the amounts got smaller. The English attributes most of the long-run change to such amounts becoming less common.  
  Proposed fix: 장기적인 격차 변화는 수치상 대부분 비트코인으로 딱 떨어지는 금액의 비율이 낮아진 데서 비롯되며, 이는 <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a>가 이미 비트코인 쪽에서 관찰한 현상입니다.
- **F35** (critical, segment 269): “비트코인으로 딱 떨어지는 금액은 줄었습니다” can say that the amounts became smaller. The result in the following sentence is a decline in their share of small recorded amounts.  
  Proposed fix: <b>비트코인으로 딱 떨어지는 금액의 비율이 낮아졌습니다.</b>
- **F36** (major, segment 298): “성긴 비트코인 간격으로 딱 떨어졌고” leaves a standalone chart reader to guess what qualifies an amount for the 10.9% share.  
  Proposed fix: <b>큰 금액 중 10.9%는 큰 비트코인 단위의 배수였고, 0.4%는 달러로 딱 떨어졌습니다</b>
- **F37** (major, segment 307): “비트코인에 가격이 있는 역사” obscures that the comparison covers the full historical period for which Bitcoin price data were available.  
  Proposed fix: 비트코인 가격 자료가 있는 전체 기간(2010년 8월~2026년 12월)에 걸쳐

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The label in segment 67 can make readers reverse the relationship between the two studies.

- **F38** (major, segment 67): “맥락을 제공하는 연구” reads as if the linked study provides context. “Gives context to” says that the current study provides context for the linked study.  
  Proposed fix: <b>이 연구가 맥락을 제공하는 연구:</b>
