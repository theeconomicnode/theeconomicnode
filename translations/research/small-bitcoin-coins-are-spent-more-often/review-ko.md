# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `772209a373fde3ecc4c9b5ce36981979b1242b84e62cda8923b427a92d1046dc`; 39015 tokens in, 9876 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between how often small coins were spent and how much bitcoin moved overall, make the chart measures intelligible on their own, and correct the wording of the test disclosure and correction history.

## Findings

- **F1** (major, segment 1): “작은 비트코인 코인은 더 움직이고, 비트코인 전체는 덜 움직인다” can read as a contrast between physically small coins and all coins moving less often. The first result is about spending frequency; the second is about the amount of bitcoin moved.  
  Proposed fix: 비트코인의 소액 코인은 더 자주 움직였지만, 전체 이동량은 줄었습니다
- **F2** (major, segment 4): “작은 비트코인 코인은 더 움직이고, 비트코인 전체는 덜 움직인다” uses the same vague wording for two different measures: spending frequency for small coins and the amount moved for bitcoin overall.  
  Proposed fix: 비트코인의 소액 코인은 더 자주 움직였지만, 전체 이동량은 줄었습니다
- **F3** (major, segment 5): “체인이 보여 주는 이야기” introduces “체인” without identifying it as Bitcoin’s transaction record. A general reader encountering it in the opening may not know what evidence the article is referring to.  
  Proposed fix: 하지만 비트코인 블록체인의 기록을 보면 양상은 그보다 복합적입니다.
- **F4** (major, segment 26): “개수 기준 연간 지출 빈도 잔차” leaves the comparison unexplained, and “코인은 … 영보다 위” makes it sound as though the coins themselves, rather than the differences in spending frequency, are above zero. The standalone alt text also gives +0.18 without a usable unit.  
  Proposed fix: 2014~2026년 비트코인 코인의 크기별 선 그래프입니다. 2013–16년에 같은 나이였던 코인과 비교해 코인 하나당 연간 지출 횟수가 얼마나 달랐는지 보여 줍니다. 0.01 BTC 미만 코인은 2018년부터 차이가 0보다 컸고, 2023–25년에는 코인 하나당 연간 약 +0.18회였습니다. 더 큰 코인의 차이는 0에 가깝거나 그보다 작았습니다.
- **F5** (major, segment 31): “개수 기준 연간 지출 빈도 잔차” does not tell a standalone reader what zero or +0.18 means. “코인은 … 영보다 위” also attributes the plotted difference to the coins themselves.  
  Proposed fix: 2014~2026년 비트코인 코인의 크기별 선 그래프입니다. 2013–16년에 같은 나이였던 코인과 비교해 코인 하나당 연간 지출 횟수가 얼마나 달랐는지 보여 줍니다. 0.01 BTC 미만 코인은 2018년부터 차이가 0보다 컸고, 2023–25년에는 코인 하나당 연간 약 +0.18회였습니다. 더 큰 코인의 차이는 0에 가깝거나 그보다 작았습니다.
- **F6** (major, segment 38): “잔차 중 높은 쪽보다 연 +0.22 높음” introduces an unexplained technical label and does not say what +0.22 counts. “네 분기를 한 블록으로 묶었다면” can also be mistaken for a reference to a Bitcoin block rather than a group of consecutive quarters.  
  Proposed fix: 첫 괄호는 “(작은 코인에서 같은 나이의 과거 코인보다 늘어난 지출 횟수는, 나머지 두 크기 구간에서 같은 방식으로 구한 차이 중 더 큰 값보다 코인 하나당 연간 +0.22회 컸습니다. 범위는 +0.14~+0.33회였습니다.)”로 바꿉니다. 분기를 묶는 문장은 “범위를 계산할 때 연속된 두 분기씩이 아니라 네 분기씩 묶었다면 하한은 0.042였을 것이고, 결과는 미해결로 남았을 것입니다.”로 바꿉니다.
- **F7** (major, segment 39): “코인의 나이는 더 많아졌다” reads as a statement about individual coins simply getting older, rather than a change in the age composition of existing coins.  
  Proposed fix: 이동한 비트코인 양은 줄었고, 기존 코인에서 오래된 코인의 비중은 커졌습니다
- **F8** (major, segment 41): “코인은 오래되었다” says that the coins became old. It does not convey the chart’s finding that a larger share of bitcoin was held in older coins.  
  Proposed fix: 오래된 코인에 담긴 비트코인의 비중이 커졌습니다
- **F9** (major, segment 43): The standalone alt text starts with “비트코인 지출” and then gives percentages of unspecified “가치”. A reader could take the chart to show spending or market value, rather than the share of the bitcoin held in existing coins by age.  
  Proposed fix: 2012~2026년 기존 코인에 담긴 비트코인의 비중을 코인 나이별로 보여 주는 누적 영역 그래프입니다. 각 분기 시작 시점에 존재한 1,000 sats 이상 코인을 집계했으며, 사 년 이상 된 코인에 담긴 비중은 2016년 21%, 2025년 39%였습니다.
- **F10** (major, segment 51): “기존 코인 … 가치의 나이별 비중” leaves the denominator unclear when read on its own. The percentages refer to the bitcoin held in eligible existing coins, not to bitcoin spent or to a market-price measure.  
  Proposed fix: 2012~2026년 기존 코인에 담긴 비트코인의 비중을 코인 나이별로 보여 주는 누적 영역 그래프입니다. 각 분기 시작 시점에 존재한 1,000 sats 이상 코인을 집계했으며, 사 년 이상 된 코인에 담긴 비중은 2016년 21%, 2025년 39%였습니다.
- **F11** (major, segment 62): “코인의 노화가 둔화의 일부를 설명한다” leaves the standalone reader to guess what slowed and makes the explanation sound like aging of individual coins rather than a shift in the age mix.  
  Proposed fix: 오래된 코인의 비중 증가는 기존 비트코인 코인의 연간 지출률 하락을 일부 설명했습니다
- **F12** (major, segment 64): “기존 코인의 관측된 가치 유통 속도” does not identify the measured ratio and can be confused with the conventional bitcoin velocity measure that the study explicitly does not test. “노화만” also obscures what changes in the comparison.  
  Proposed fix: 2012~2026년 기존 코인에 담긴 비트코인 총량 대비 연간 지출량을 세 선으로 비교합니다. 실제 비율은 2016–17년 약 0.99에서 2023–25년 0.63으로 낮아졌습니다. 코인의 나이 구성 변화만 반영한 예측치는 0.79에서 0.60으로 낮아졌고, 나이 구성을 고정했을 때는 하락 폭이 더 작았습니다.
- **F13** (major, segment 66): “노화만” does not identify what varies in this plotted scenario: the age mix changes while spending rates at each age stay fixed.  
  Proposed fix: 나이 구성 변화만 반영
- **F14** (major, segment 69): “가치 유통 속도” leaves the denominator unstated in the alt text and risks conflating this study’s ratio with ordinary bitcoin velocity. “노화만” does not identify the change in age composition.  
  Proposed fix: 2012~2026년 기존 코인에 담긴 비트코인 총량 대비 연간 지출량을 세 선으로 비교합니다. 실제 비율은 2016–17년 약 0.99에서 2023–25년 0.63으로 낮아졌습니다. 코인의 나이 구성 변화만 반영한 예측치는 0.79에서 0.60으로 낮아졌고, 나이 구성을 고정했을 때는 하락 폭이 더 작았습니다.
- **F15** (major, segment 71): “노화만” does not tell readers that the line varies only the composition of coin ages, not the spending rate at each age.  
  Proposed fix: 나이 구성 변화만 반영
- **F16** (critical, segment 100): “그 결과 각 합계가 해당 시점까지 발행된 비트코인 총량을 넘었습니다” chooses both the quantity being compared and a time cutoff. In the English, “more than all the bitcoin ever created” can modify “352,633 bitcoin” rather than “every total”, and it does not explicitly say “as of each date”. Segments 177 and 227 separately compare the totals with scheduled issuance.  
  Proposed fix: Confirm the comparison with the authors. If it modifies 352,633 bitcoin, replace the comparison sentence with “이렇게 포함된 352,633 비트코인은 지금까지 생성된 비트코인 전체보다 많았습니다.” If it modifies each total, use “각 합계는 지금까지 생성된 비트코인 총량을 넘었습니다.” Use “해당 시점까지” only if that cutoff is confirmed.
- **F17** (major, segment 101): “오래된 코인은 예전보다 더 많이 지출된다” can be read as more old coins being spent. This section reports a larger annual share of the bitcoin held in those coins being spent, not a count of coins.  
  Proposed fix: 오래된 코인에 담긴 비트코인 중 해마다 지출된 비중이 예전보다 커졌습니다
- **F18** (major, segment 103): The chart title “오래된 코인은 예전보다 더 많이 지출된다” leaves the measure open to a count-based reading. The chart shows a share of the bitcoin held in old coins.  
  Proposed fix: 오래된 코인에 담긴 비트코인 중 해마다 지출된 비중이 예전보다 커졌습니다
- **F19** (major, segment 105): “연간 지출된 가치를 보유 가치로 나눈 값” does not identify the numerator and denominator as amounts of bitcoin and can be read as a ratio of market values. The percentage examples inherit that ambiguity when the alt text is read on its own.  
  Proposed fix: 2013–16년, 2017–21년, 2022–25년에 각 나이대 코인에 담긴 비트코인 중 해마다 지출된 비중을 로그 눈금으로 보여 주는 선 그래프입니다. 사 년에서 팔 년 된 코인의 비중은 2013–16년에 연 약 2%, 2022–25년에 연 22%였습니다.
- **F20** (major, segment 113): “지출된 가치” and “보유 가치” leave it unclear whether the chart measures bitcoin amounts or market valuations. The alt text needs to say what the percentages are shares of.  
  Proposed fix: 2013–16년, 2017–21년, 2022–25년에 각 나이대 코인에 담긴 비트코인 중 해마다 지출된 비중을 로그 눈금으로 보여 주는 선 그래프입니다. 사 년에서 팔 년 된 코인의 비중은 2013–16년에 연 약 2%, 2022–25년에 연 22%였습니다.
- **F21** (critical, segment 128): “결과를 미리 모른 채 한 검정이 아닙니다” implies that the final results were already known. The disclosure says the main yearly figures had been seen before the tests were set, but the alternative runs and ranges were new.  
  Proposed fix: <b>주요 수치를 미리 본 검정입니다.</b>
- **F22** (critical, segment 144): “일정한 나이의 코인이 덜 지출되는지” drops the explicit frequency qualifier in “spent less often” and can be read as a reduction in the amount spent. “장부” also departs from the fixed ledger term “원장”.  
  Proposed fix: 비트코인의 원장에는 모든 코인이 언제 만들어졌는지가 기록되어 있어, 같은 나이의 코인이 예전보다 덜 자주 지출되는지와 기존 코인의 나이 구성이 더 오래된 쪽으로 바뀌었는지를 따로 살펴볼 수 있습니다.
- **F23** (major, segment 170): “돈을 발견 하나씩 이해합니다” is not idiomatic Korean and obscures the tagline’s point: each research finding helps readers understand money through Bitcoin.  
  Proposed fix: 비트코인 연구에서 얻은 발견을 하나씩 살펴보며 돈을 이해합니다.
- **F24** (critical, segment 182): “2,776개의 키가 다릅니다” suggests that the keys themselves differ, or that these are cryptographic keys. The validation disclosure is that the compared balances differ for 2,776 comparison keys.  
  Proposed fix: 2,776개 비교 키에서 잔액이 일치하지 않습니다(스캔의 <code>validation_ok</code> 필드는 불일치 건수를 세는 것이지, 검증 통과를 뜻하지 않습니다).
- **F25** (critical, segment 192): “1,000블록 구간의 시작점으로 잡았더니 … 0.74 …에서 0.54 …로 바뀌었습니다” explicitly says switching to the proxy lowered the estimate. The English construction leaves the direction unclear, but the version comparison assigns 0.74 to the proxy and 0.54 to the exact quarter-start count.  
  Proposed fix: 출력의 생성 시점을 1,000블록 구간의 시작점으로 근사했을 때는 코인의 나이 구성 변화만으로 설명되는 비중이 0.74(뒷받침됨)였고, 각 분기 시작 시점에 실제로 존재한 출력을 정확히 집계했을 때는 0.54(미해결)였습니다. 비트코인 양을 기준으로 한 결과의 경제적 해석은 이 측정 방식의 선택에 따라 달라집니다.

## Could not verify

- Segment 100: The English does not unambiguously identify what exceeded issuance or whether the comparison is with issuance as of each period or with all bitcoin ever created. The authors need to confirm the intended comparison.
