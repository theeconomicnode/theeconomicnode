# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d5f3b2c3f2cb6b63b90729d47e1435114a18d126b1c3a30a0a53a78bc52e4bfc`; 12443 tokens in, 3944 out; about $0.06.

Segments reviewed this round: [70, 84, 120, 125, 172, 304] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fix below if segment 172 is reused as a standalone chart title. If it is a page-only label next to its explanation, the supplied segments are faithful enough to publish as a labelled translation.

## Findings

- **F1** (major, segment 172): As a standalone title, “가치 기준 회전율” does not tell a general reader what is turning over or that the measure uses the amount of bitcoin moved, rather than the number of coins moved.  
  Proposed fix: 기간별 비트코인 회전율(옮겨진 비트코인의 양과 정확한 분기 시작 시점을 기준으로 계산)
- **F16@r1@r2@r3** (major, segment 101): The Korean title in brackets, “큰 코인이 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다”, omits the study period. The date survives only in the English half of the bilingual citation.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]
- **F17@r1@r2@r3** (major, segment 105): The Korean title in brackets again drops “2014–25” from the cited title, leaving Korean readers without the period in the translated label.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]

## Could not verify

- Whether segment 172 is a shared chart title or a page-only label.
- Whether the required first-use glosses appear in the omitted segments.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The main publication blockers are the confusion between bitcoin amounts and coin counts, the wording that turns spending relative to the existing stock into an absolute amount, and several standalone chart texts that obscure what was measured.

- **F4** (critical, segment 2): “기존 비트코인이 덜 지출되는” does not distinguish spending less often from spending less relative to the bitcoin already in existence. The standalone description also leaves “지출” open to a purchase reading.  
  Proposed fix: 기존 비트코인 양에 견준 지출량이 줄어든 이유를 더 오래된 코인으로 설명할 수 있습니까? 아직 확정되지 않았습니다. 비트코인을 적게 담은 코인은 2023–25년에 2013–16년의 같은 나이 코인보다 더 자주 지출되었습니다. 여기서 지출은 옮겨졌다는 뜻입니다.
- **F5** (critical, segment 9): “지출된 양은 더 적었습니다” states a decline in absolute volume. The finding compares the amount moved with the amount of bitcoin already in existence in each period.  
  Proposed fix: <b>2023–25년에 작은 코인은 2013–16년의 같은 나이 코인보다 더 자주 지출된 반면, 이미 존재하던 비트코인 양에 견준 지출량은 더 적었습니다. 그 이유는 확정되지 않았습니다.</b>
- **F6** (critical, segment 12): “지출된 양은 더 적었습니다” states a decline in absolute volume rather than in spending relative to the existing stock.  
  Proposed fix: 2023–25년에 작은 코인은 2013–16년의 같은 나이 코인보다 더 자주 지출된 반면, 이미 존재하던 비트코인 양에 견준 지출량은 더 적었습니다. 그 이유는 확정되지 않았습니다.
- **F7** (critical, segment 13): “100개당 거의 100개” and “약 63개” make the figures read as counts of individual coins. Both sides of the ratio are amounts of bitcoin.  
  Proposed fix: 기존 비트코인 100 BTC당 연간 지출량은 2016–17년에 거의 100 BTC, 2023–25년에 약 63 BTC였습니다. 일부 비트코인은 두 번 이상 지출되었으며, 그때마다 지출량에 포함되었습니다.
- **F8** (major, segment 23): “작은 비트코인 코인” does not make clear that size means the amount of bitcoin in a coin. “예전에 같은 나이였던 코인” makes the comparison sound as if it selects coins that once shared an age, rather than comparing spending at the same age across periods.  
  Proposed fix: 비트코인을 적게 담은 코인은 예전의 같은 나이 코인보다 더 자주 지출되었습니다(지출은 옮겨졌다는 뜻입니다)
- **F9** (major, segment 24): “한 가지 크기의 코인” suggests one exact coin size per line. Each line represents a size group, as the “0.01 BTC 미만” label shows.  
  Proposed fix: 각 선은 코인에 담긴 비트코인 양으로 나눈 구간 하나를 나타냅니다
- **F10** (critical, segment 25): “연 약 +0.18” leaves out the unit: additional moves per coin per year. “코인은 … 영보다 위에” also assigns the plotted value to the coins rather than to their group's difference in spending frequency.  
  Proposed fix: 2014년부터 2026년까지, 코인에 담긴 비트코인 양으로 나눈 구간별로 2013–16년의 같은 나이 코인과 비교한 코인당 연간 지출 횟수 차이를 보여 주는 선 그래프입니다. 여기서 지출은 옮겨졌다는 뜻입니다. 0.01 비트코인 미만 구간의 차이는 2018년부터 양수였고, 2023–25년에는 코인당 연간 약 +0.18회였습니다. 더 큰 코인 구간의 차이는 2017년에 정점에 이르렀고, 2022년부터 영에 가깝거나 그보다 낮았습니다.
- **F11** (critical, segment 30): “연 약 +0.18” leaves out the unit: additional moves per coin per year. “코인은 … 영보다 위에” also assigns the plotted value to the coins rather than to their group's difference in spending frequency.  
  Proposed fix: 2014년부터 2026년까지, 코인에 담긴 비트코인 양으로 나눈 구간별로 2013–16년의 같은 나이 코인과 비교한 코인당 연간 지출 횟수 차이를 보여 주는 선 그래프입니다. 여기서 지출은 옮겨졌다는 뜻입니다. 0.01 비트코인 미만 구간의 차이는 2018년부터 양수였고, 2023–25년에는 코인당 연간 약 +0.18회였습니다. 더 큰 코인 구간의 차이는 2017년에 정점에 이르렀고, 2022년부터 영에 가깝거나 그보다 낮았습니다.
- **F12** (major, segment 46): “덜 지출된 것이 아니라” can be read as denying a decrease in the amount spent. “Not less” refers to spending frequency, just as “more often” does.  
  Proposed fix: 그러나 2013–16년의 같은 나이 코인과 비교하면, 작은 코인은 2023–25년에 덜 자주 지출된 것이 아니라 더 자주 지출되었습니다.
- **F13** (critical, segment 47): The standalone title “지출된 양은 … 적었습니다” presents an absolute-volume comparison. The chart compares spending relative to the amount already in existence.  
  Proposed fix: 이미 존재하던 비트코인 양에 견준 지출량은 2023–25년에 2016–17년보다 적었습니다
- **F14** (critical, segment 49): “100개당 약 99개” and “약 63개” read as coin counts, not amounts of bitcoin. The disconnected “하락합니다” also leaves the standalone alt text without a clear subject for the decline.  
  Proposed fix: 2012년부터 2026년까지 기존 비트코인 양에 견준 연간 지출량이 줄어든 흐름을 보여 주는 선 그래프입니다. 기존 비트코인 100 BTC당 연간 지출량은 2016–17년에 약 99 BTC, 2023–25년에 약 63 BTC였습니다. 여기서 지출은 옮겨졌다는 뜻이며, 일부 비트코인은 두 번 이상 지출되어 그때마다 지출량에 포함되었습니다. 더 오래된 코인이 이 감소의 일부를 설명할 수 있습니다.
- **F15** (critical, segment 54): “100개당 약 99개” and “약 63개” read as coin counts, not amounts of bitcoin. The disconnected “하락합니다” also leaves the standalone alt text without a clear subject for the decline.  
  Proposed fix: 2012년부터 2026년까지 기존 비트코인 양에 견준 연간 지출량이 줄어든 흐름을 보여 주는 선 그래프입니다. 기존 비트코인 100 BTC당 연간 지출량은 2016–17년에 약 99 BTC, 2023–25년에 약 63 BTC였습니다. 여기서 지출은 옮겨졌다는 뜻이며, 일부 비트코인은 두 번 이상 지출되어 그때마다 지출량에 포함되었습니다. 더 오래된 코인이 이 감소의 일부를 설명할 수 있습니다.
- **F16** (major, segment 124): “이 값은 난수 추출에 따라서도 달라집니다” turns the sensitivity of the H3 result into a statement about an unidentified numerical value. The next sentence gives the lower bound as the example of that sensitivity.  
  Proposed fix: H3의 결과는 난수 추출에 따라서도 달라집니다.
- **F17** (major, segment 199): “덜 지출된 것이 아니라” can be read as denying a decrease in the amount spent, but the count-based comparison concerns frequency, not amount.  
  Proposed fix: 2013–16년의 같은 나이 코인과 비교하면, 작은 코인은 2023–25년에 덜 자주 지출된 것이 아니라 더 자주 지출되었습니다.
- **F18** (major, segment 206): In standalone alt text, “이것은 사람이 아니라 코인입니다” does not clearly say what is being measured: “이것” can point to the chart itself. The distinction is between a chart about coins and a claim about people.  
  Proposed fix: 이 그래프가 보여 주는 것은 사람에 관한 정보가 아니라 코인에 관한 정보입니다.
- **F19** (major, segment 214): In standalone alt text, “이것은 사람이 아니라 코인입니다” does not clearly say what is being measured: “이것” can point to the chart itself. The distinction is between a chart about coins and a claim about people.  
  Proposed fix: 이 그래프가 보여 주는 것은 사람에 관한 정보가 아니라 코인에 관한 정보입니다.
- **F20** (major, segment 234): “같은 나이의 코인이 예전보다 덜 지출되는지” can mean that a smaller amount was moved, although the comparison varies how often coins of each age were moved. The chart reference also needs to match the corrected title in segment 47.  
  Proposed fix: 이는 같은 나이의 코인이 예전보다 덜 자주 지출되는지를 보여 줍니다. 본문의 “이미 존재하던 비트코인 양에 견준 지출량은 2023–25년에 2016–17년보다 적었습니다” 차트가 두 비교를 모두 보여 줍니다.
- **F21** (major, segment 239): “코인이 더 오래된 것이 지출된 비트코인 감소의” is difficult to parse on its own. It obscures both what declined—the amount moved—and what might explain that decline—the shift toward older coins.  
  Proposed fix: 코인 구성이 오래된 쪽으로 바뀐 것이 비트코인 지출량 감소분의 37%에서 60%를 설명할 수 있습니다(지출은 옮겨졌다는 뜻입니다)
- **F22** (critical, segment 240): “세 가지 나이 묶음 기준” can mean three age groups. The number refers to three different ways of grouping coins by age, not to the number of groups.  
  Proposed fix: 비트코인 지출량 감소분 중 더 오래된 코인으로 설명할 수 있는 비중: 코인을 나이별로 묶는 세 가지 방식으로 계산
- **F23** (major, segment 269): “그 코인이 지출되지 않은 기간별, 세 기간” does not clearly distinguish the three comparison periods from the lengths of time the coins had gone unmoved before being spent.  
  Proposed fix: 세 시기의 연간 비트코인 지출 비중을 비교합니다. 각 시기에는 코인이 지출되기 전까지 옮겨지지 않은 기간에 따라 비중을 나누어 표시합니다.
- **F24** (major, segment 299): The bold heading repeats “작은 비트코인 코인” and “예전에 같은 나이였던 코인,” obscuring what size means and whether the comparison is at the same age across periods.  
  Proposed fix: <b>비트코인을 적게 담은 코인은 예전의 같은 나이 코인보다 더 자주 지출되었습니다(지출은 옮겨졌다는 뜻입니다).</b>
- **F25** (critical, segment 300): The bold heading “지출된 양은 … 적었습니다” casts a decline relative to the existing stock as a decline in absolute volume. It should match the corrected chart title in segment 47.  
  Proposed fix: <b>이미 존재하던 비트코인 양에 견준 지출량은 2023–25년에 2016–17년보다 적었습니다.</b>

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Korean title in both citations omits the study period and turns a finding about how much bitcoin moved into one about how often coins moved. The surrounding text also needs to keep those two measures distinct.

- **F26** (critical, segment 101): The Korean title «큰 비트코인 코인이 작은 코인보다 더 자주 지출되었지만» omits 2014–25, changes the amount moved to spending frequency («더 자주»), and adds an explicit comparison with small coins («작은 코인보다») that the English title does not state.  
  Proposed fix: Replace the bracketed translation with [2014–25년에는 큰 비트코인 코인에 담긴 비트코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]. Leave the English link unchanged.
- **F27** (major, segment 101): «코인 크기별로 얼마나 많이 움직이는지» can be read as how often coins move, while «나이별 지출» can be read as an amount. This obscures the contrast between how much bitcoin moved in each size group and how often coins of a given age were spent.  
  Proposed fix: 그 연구는 크기 구간별로 코인에 담긴 비트코인이 얼마나 옮겨졌는지를 측정합니다. 이 연구는 이미 존재하던 코인의 나이 구성과 나이별 지출 빈도를 구분해 살펴본 결과, 나이가 같을 때 작은 코인이 더 자주 지출되었다는 점을 발견했습니다.
- **F28** (major, segment 105): «코인이 움직이는 정도가 늘어난» leaves it unclear whether more bitcoin moved or coins moved more often. The question asks whether the increase in how much moved and the higher-than-expected spending frequency are the same change.  
  Proposed fix: 2022년 이후 가장 작은 크기 구간들에서 코인에 담긴 비트코인이 더 많이 옮겨진 것은, 작은 코인이 나이에 비추어 예상되는 빈도보다 더 자주 지출된 것과 같은 변화일까요?
- **F29** (critical, segment 105): The Korean title «큰 비트코인 코인이 작은 코인보다 더 자주 지출되었지만» again omits 2014–25, substitutes frequency for the amount moved, and makes small coins an explicit comparator not stated in the English title.  
  Proposed fix: Replace the bracketed translation with [2014–25년에는 큰 비트코인 코인에 담긴 비트코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]. Leave the English link and surrounding tags unchanged.
