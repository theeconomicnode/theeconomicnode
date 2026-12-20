# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `52fa3c9965d65fbae72f058b2e5389c0d0e886020b5c504111ca5e6f1eb8943b`; 39261 tokens in, 7974 out; about $0.08.

## Verdict

Only after the fixes below. The headline and several chart texts need to distinguish the amount of bitcoin from the number of coins, and the small-coin result needs to name the correct comparator.

## Findings

- **F1** (critical, segment 1): “전체 이동량은 줄었다” reads as a drop in absolute movement volume and can be read as referring to small coins alone. The English explicitly contrasts small coins with bitcoin overall without claiming a drop in absolute volume.  
  Proposed fix: 작은 비트코인 코인은 더 자주 움직였지만, 비트코인 전체로는 움직임이 줄었습니다.
- **F2** (critical, segment 4): “전체 이동량은 줄었다” turns less movement for bitcoin overall into a claim about absolute movement volume and leaves the scope of “전체” implicit.  
  Proposed fix: 작은 비트코인 코인은 더 자주 움직였지만, 비트코인 전체로는 움직임이 줄었습니다.
- **F3** (critical, segment 12): “거의 전량에 해당했지만” means just short of the full amount. “About their whole value” gives an approximate benchmark without specifying which side of it the rate falls on.  
  Proposed fix: 기존 코인에서 해마다 지출된 비트코인 양은 2016–17년에는 그 코인들에 담긴 비트코인 총량과 비슷했지만, 2023–25년에는 그 총량의 약 삼분의 이로 줄었습니다.
- **F4** (critical, segment 38): “나머지 두 크기 등급 중 더 큰 쪽” points to the class with bigger coins. The +0.22 gap is measured against whichever of the other two classes had the higher residual, as specified in segment 203.  
  Proposed fix: (같은 나이의 과거 코인과 비교한 연간 지출 횟수 차이는 작은 코인에서 나머지 두 크기 등급의 차이 중 더 높은 값보다 코인 하나당 +0.22회 컸음, 범위 +0.14~+0.33)
- **F5** (critical, segment 39): “기존 코인 중 오래된 코인의 비중” reads as the share of coins by count. The English heading says the stock got older; the evidence immediately below measures the share by bitcoin amount, not by coin count.  
  Proposed fix: 비트코인은 덜 움직였고, 기존 코인의 나이 구성은 더 오래된 쪽으로 바뀌었습니다.
- **F6** (critical, segment 43): “비트코인의 21%, … 39%” can be read as shares of all bitcoin. In this standalone alt text, the denominator is the bitcoin held in the existing coins included in the chart.  
  Proposed fix: 사 년 이상 된 코인이 이 집계에 포함된 기존 코인의 비트코인 총량에서 차지한 비중은 2016년에 21%, 2025년에 39%였습니다.
- **F7** (critical, segment 51): “비트코인의 21%, … 39%” leaves the denominator sounding like all bitcoin rather than the bitcoin held in the existing coins included in the chart.  
  Proposed fix: 사 년 이상 된 코인이 이 집계에 포함된 기존 코인의 비트코인 총량에서 차지한 비중은 2016년에 21%, 2025년에 39%였습니다.
- **F8** (major, segment 81): “코인의 노화만으로” obscures the comparison in the chart subtitle: it is about a shift toward older coins in the stock, not a change in what happens to an individual coin as it ages.  
  Proposed fix: 오래된 코인 쪽으로 나이 구성이 바뀐 것만으로 설명되는 둔화의 비중, 검정을 실행하는 27가지 방법
- **F9** (major, segment 82): “코인의 노화만으로” makes the alt text sound as though the chart isolates the effect of individual coins aging. The comparison isolates the change in the stock’s age mix.  
  Proposed fix: “코인의 노화만으로 설명되는 비중”을 “코인의 나이 구성이 더 오래된 쪽으로 바뀐 것만으로 설명되는 비중”으로 바꿉니다.
- **F10** (major, segment 88): “코인의 노화만으로” obscures what the chart isolates: a shift in the stock’s age mix toward older coins.  
  Proposed fix: “코인의 노화만으로 설명되는 비중”을 “코인의 나이 구성이 더 오래된 쪽으로 바뀐 것만으로 설명되는 비중”으로 바꿉니다.
- **F11** (critical, segment 189): “그 가치의 21%를 … 39%를” leaves the denominator unclear just after a sentence about spending velocity. These are shares of the bitcoin held in the existing stock, not shares of the amount spent.  
  Proposed fix: 사 년 이상 된 출력에 담긴 비트코인이 기존 스톡의 비트코인 총량에서 차지한 비중은 2016년에 21%, 2025년에 39%였습니다.

## Could not verify

- Segment 100: The English phrase “more than all the bitcoin ever created” does not clearly identify what exceeded issuance or the date at which issuance is measured. The Korean reads it as each starting total exceeding cumulative issuance at that time, consistent with segments 177 and 227.
- Segment 192: The English “instead of” construction points in the opposite direction from the surrounding correction history. The Korean assigns 0.74 to the bin-start proxy and 0.54 to the exact quarter-start data, consistent with segments 198–199 and 225–226. The intended direction in segment 192 needs author confirmation.
