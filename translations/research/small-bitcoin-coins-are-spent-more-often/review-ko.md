# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `542f042594b5dbc3d34cac4df037a5066edcc446a4b2d14ee0ba4b051b55ee8c`; 21906 tokens in, 10408 out; about $0.15.

Segments reviewed this round: [1, 2, 4, 5, 6, 9, 12, 13, 22, 23, 24, 25, 30, 35, 48, 49, 54, 59, 66, 69, 73, 78, 94, 98, 105, 118, 120, 124, 126, 140, 145, 156, 182, 184, 196, 198, 201, 202, 206, 214, 222, 232, 239, 241, 247, 268, 269, 270, 278, 296, 299, 300, 303, 333] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish changes in the age mix from changes in spending frequency, restore the exact scope of several comparisons and disclosures, and resolve the chart-scale wording before publication.

## Findings

- **F1** (major, segment 69): In “돌려주는 방식(거스름돈이라고 합니다),” the parenthetical appears to name the wallet’s return mechanism. “Change” is the amount returned, not the mechanism.  
  Proposed fix: 지갑이 트랜잭션의 남은 금액인 거스름돈을 돌려주는 방식의 변화가 그 한 예입니다.
- **F2** (critical, segment 73): “코인이 단순히 오래된 것” means that coins are old. The comparison separates a change in spending frequency from a change in the age mix as the coins get older.  
  Proposed fix: 이렇게 하면 코인이 지출되는 빈도의 변화와 코인 전체의 나이 구성이 더 오래된 쪽으로 바뀌는 것을 구분할 수 있습니다.
- **F3** (critical, segment 94): “코인의 노화로 설명되는 비중” attributes the estimated share to coins themselves ageing, rather than to the stock containing a greater share of older coins.  
  Proposed fix: 각 기간의 시작 시점에 어떤 코인이 존재했는지 정확히 집계하자, 코인 전체의 나이 구성이 더 오래된 쪽으로 바뀐 것으로 설명되는 비중이 약 사분의 삼에서 약 절반으로 낮아졌고, 결과는 미해결로 바뀌었습니다.
- **F4** (major, segment 98): “정정 기록에 그 경위가 나와 있습니다” says the record gives the circumstances of the departures. The English specifically says it documents how the actual dating method and run timing differed from the plan.  
  Proposed fix: 코인의 생성 시점을 정하는 방식과 실행 시점은 계획과 달랐으며, 정정 기록에는 각각 계획과 어떻게 달랐는지가 나와 있습니다.
- **F5** (critical, segment 105): “2022년 이후” can include 2022, which “after 2022” excludes. “가장 작은 크기의 코인” also reads as one smallest size rather than several of the smallest size groups.  
  Proposed fix: 2022년이 지난 뒤 가장 작은 쪽의 여러 크기 구간에서 코인이 더 많이 움직인 것은, 작은 코인이 나이로 예측되는 것보다 더 자주 지출되는 것과 같은 변화일까요?
- **F6** (critical, segment 118): “노화만 반영한 예측 M” reads as a prediction based on ageing of individual coins. M varies the age mix while holding the reference age-specific spending rates fixed.  
  Proposed fix: 코인의 나이 구성 변화만 반영한 예측 M(이번 분기의 나이 구성 × H)
- **F7** (critical, segment 120): “노화가 가치 유통 속도 하락의 약 절반을 설명” obscures both the decomposition and the measure: the explanatory component is the shift toward older coins, and the measured rate is spending by bitcoin amount, not economic circulation.  
  Proposed fix: 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것이 비트코인 양 기준 지출 속도 하락의 약 절반을 설명하지만, 구간은 절반보다 한참 아래부터 한참 위까지 걸쳐 있음.
- **F8** (major, segment 124): “같은 시드 루프” can be read as a loop over seeds. The English says the extra window is drawn within the same loop initialized with a random seed.  
  Proposed fix: 주 코드는 난수 시드를 설정한 동일한 반복문 안에서 2020–22년 구간도 재표본추출합니다(외부 검토의 3번 지적 사항).
- **F9** (major, segment 182): “프로토콜 P016c는 하나의 버전이며” can identify P016c as one version among others. The disclosure is that P016c has only one version.  
  Proposed fix: 프로토콜 P016c의 버전은 하나뿐이며, 2026년 12월 12일에 동결된 뒤 바뀌지 않았습니다.
- **F10** (major, segment 184): “두 분기에 걸친 구간” can mean a bin lasting two quarters. The pre-check excluded the bin that crossed a quarter boundary, regardless of its duration.  
  Proposed fix: 분기 시작 경계에 걸친 구간을 제외한 사전 점검에서는 H1이 0.52로 바뀌었습니다.
- **F11** (major, segment 196): “통째로 사용됩니다” conveys that the whole coin is used but leaves out that it is used up. The old coin does not remain available for another transaction.  
  Proposed fix: 각 코인은 하나의 트랜잭션에서 만들어지고, 이후 트랜잭션에서 통째로 사용되면 기존 코인으로는 더 이상 남지 않습니다.
- **F12** (major, segment 201): The doubled subject in “연간 지출 횟수 차이가, 작은 코인의 차이가 … 컸음” makes the comparison hard to parse. The +0.22 is the gap between the small-coin result and the higher result of the other two size groups, measured in annual spends per coin.  
  Proposed fix: (2013–16년의 같은 나이 코인과 비교한 연간 지출 횟수 차이를 보면, 작은 코인의 차이는 나머지 두 크기 구간 중 차이가 더 큰 쪽보다 코인당 연 +0.22회 컸으며, 범위는 +0.14~+0.33이었습니다.)
- **F13** (major, segment 201): “작은 코인이 다르게 행동한다” makes the coins sound like actors. The preceding test shows a difference in how often the coins were spent, not a difference in anyone’s behavior.  
  Proposed fix: 이는 작은 코인의 지출 양상이 다르다는 것을 보여 줍니다.
- **F14** (critical, segment 239): “코인이 오래된 것이” makes the chart title about coins being old. The estimate concerns the shift toward an older mix of coins over time.  
  Proposed fix: 비트코인 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것이 지출된 비트코인 양 감소의 37%에서 60%를 설명할 수 있습니다
- **F15** (critical, segment 270): “열 배씩” commits to a tenfold increase per gridline. “Jumps by ten” does not unambiguously specify a multiplier, so the wording could give readers the wrong scale.  
  Proposed fix: Match the wording to the chart: if each step adds ten percentage points, use “눈금선마다 십 퍼센트포인트씩 커지는 척도입니다.” If each step multiplies the value by ten, use “눈금선 하나 위로 갈 때마다 값이 열 배가 되는 척도입니다.”
- **F16** (critical, segment 278): “열 배씩” commits to a tenfold increase per gridline. “Jumps by ten” does not unambiguously specify a multiplier, so the wording could give readers the wrong scale.  
  Proposed fix: Match the wording to the chart: if each step adds ten percentage points, use “눈금선마다 십 퍼센트포인트씩 커지는 척도입니다.” If each step multiplies the value by ten, use “눈금선 하나 위로 갈 때마다 값이 열 배가 되는 척도입니다.”
- **F17** (major, segment 300): “두 번째 비교인 같은 나이로” can suggest a comparison restricted to coins of the same age. The pale grey line instead holds the whole 2013–16 age distribution fixed while allowing spending at each age to vary.  
  Proposed fix: 연한 회색 선은 두 번째 비교입니다. 2013–16년의 코인 나이 구성을 그대로 두고, 나이별 지출은 달라질 수 있게 한 경우를 보여 줍니다.
- **F18** (critical, segment 303): “더 빨리 지출된 것이 아니라 … 종류가 달라져” can read as ruling out faster spending and positing a change in coin types. The English leaves faster spending open and offers the kinds of newly created coins as one possible explanation.  
  Proposed fix: 비슷한 코인이 더 빨리 지출되어서라기보다, 어떤 종류의 작은 코인이 새로 만들어지고 있는지에 따라 이런 결과가 나왔을 수 있습니다(예를 들어 지갑이 거스름돈을 돌려주는 방식의 변화나 데이터를 담은 코인이 영향을 미쳤을 수 있습니다).
- **F22@r1** (major, segment 89): «비트코인이 얼마나 빠르게 손을 바꾸는지» literally makes bitcoin the thing changing its hands. The gloss concerns bitcoin passing between owners and is not a definition of the study’s own measure.  
  Proposed fix: 다른 곳에서 본 <dfn>유통 속도</dfn> 수치, 즉 비트코인이 한 소유자에게서 다른 소유자에게 얼마나 빠르게 넘어가는지를 나타내는 수치와 같은 것입니까?
- **F45@r1** (major, segment 246): «시작 기간 세 가지» can be read as three early comparison windows. The chart explanation identifies them as the three reference periods.  
  Proposed fix: 점: 기준 기간 세 가지. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F47@r1** (major, segment 252): «시작 기간 세 가지» can point to the early comparison windows rather than the reference periods varied in this chart.  
  Proposed fix: 점: 기준 기간 세 가지. 음영: 주된 나이 묶음 방식의 95% 구간.

## Could not verify

- The chart image or axis labels were not supplied, so I could not verify whether the gridlines in segments 270 and 278 are ten percentage points apart or mark tenfold steps.
- The actual Korean headings referenced in segments 59, 118, and 182 were not supplied, so I could not verify that the quoted names match them exactly.
