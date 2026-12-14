# Translation review: /ko/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8a8858b4965a71ee93ef7d85c255e3557bc5ffea1652dc82192f797960f2516a`; 6749 tokens in, 7051 out; about $0.04.

## Verdict

Only after the fixes below. The Korean needs corrections to the effect thresholds, what the reported ratios compare, and what can be concluded when a test does not support a claim.

## Findings

- **F1** (major, segment 2): “검정이 찾아낼 수 있는 것을 고정합니다” sounds as though the studies set what the test can detect, rather than state its detection capability in advance. The description also drops the promise to explain how this is done.  
  Proposed fix: 통계적으로 실재하는 결과만으로는 부족한 이유: 우리 연구에서 데이터를 보기 전에 의미 있는 최소 효과를 어떻게 정하고 검정으로 무엇을 검출할 수 있는지를 어떻게 명시하는지 설명합니다.
- **F2** (major, segment 10): “우리가 이해하는 것을 실질적으로 넓히거나, 우리가 이해하지 못하는 것을 실질적으로 밝혀야” narrows improving understanding to expanding it and can imply resolving an unknown. The English also counts establishing what remains unknown.  
  Proposed fix: 우리의 이해를 실질적으로 개선하거나, 우리가 아직 무엇을 알지 못하는지를 실질적으로 밝혀야 합니다.
- **F3** (critical, segment 13): “독자가 그 행동을 설명하는 방식이 바뀌지 않을” predicts how readers describe the behavior. The threshold concerns whether the evidence should change that description.  
  Proposed fix: 이 기준보다 효과가 작으면, 통계적 근거가 얼마나 강하든 그 결과는 독자가 해당 행동을 어떻게 설명해야 하는지를 바꾸지 못합니다.
- **F4** (major, segment 14): “검정하는 각 결과” can be read as results already obtained rather than outcomes being tested. In the list of ways to state detection capability, “한계” can mean a limitation rather than a numerical bound.  
  Proposed fix: 이 설계로 검정 대상인 각 결과에 대해 무엇을 검출할 수 있는지를 뜻합니다. 검출 능력은 설계와 검정 대상에 따라 달라지므로, 연구 간에 비교할 수 있는 하나의 기준값이 아니라 검정마다 알맞은 형태(구간, 상한이나 하한, 이미 관찰된 효과의 크기)로 밝힙니다.
- **F5** (major, segment 16): “실제 예” says the example is real rather than showing how the method is applied. “회전” does not clearly name the economic measure of turnover.  
  Proposed fix: 적용 사례: 코인 크기와 회전율
- **F6** (major, segment 17): The link gives only the translated title, contrary to the glossary rule for citations to the project's own pages. “큰 비트코인 코인일수록” also implies that speed increases with each increase in size, whereas the title only says that big coins move faster.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [비트코인에서 큰 코인은 더 빨리 움직이지만, 격차는 줄었습니다]</a>
- **F7** (major, segment 17): “기간별 검정” suggests a separate test for each period. The English refers to one test that compares periods.  
  Proposed fix: 기간 간 비교 검정에서는 코인 크기에 따른 격차와 기간 간 변화 모두에 대해 의미 있는 효과를 <b>2배</b>로 정했습니다.
- **F8** (critical, segment 17): “독자가 코인 크기에 따른 행동을 설명하는 방식이 바뀌지 않는다” predicts what readers will do. The protocol's reason is that smaller differences would not warrant changing the description.  
  Proposed fix: 그보다 작은 차이는 독자가 코인 크기에 따른 행동을 어떻게 설명해야 하는지를 바꾸지 못한다는 것입니다.
- **F9** (critical, segment 19): “가장 큰 코인 크기와 가장 작은 코인 크기 사이의 적합 비율” makes the figures sound like ratios of coin sizes or model fit. They are fitted ratios comparing spending speeds across the two size groups.  
  Proposed fix: 가장 큰 코인과 가장 작은 코인의 지출 속도를 비교한 모형 추정 비율은 2014–19년에 약 54, 2020–22년에 38, 2023–25년에 6.5였습니다.
- **F10** (critical, segment 19): “가장 높은 기간과 가장 낮은 기간” does not say what is highest or lowest, and “차이는 8.3” reads as an additive difference. The test compares the periods with the highest and lowest fitted ratios by a multiplicative factor.  
  Proposed fix: 검정에서는 추정 비율이 가장 높은 기간과 가장 낮은 기간 사이에 적어도 2배의 격차가 있는지를 구간의 하한으로 판단했습니다. 두 기간을 비교한 배율은 8.3이었고, 그 구간은 5.9에서 11.3이었습니다.
- **F11** (critical, segment 20): “적어도 절반으로 줄어드는지” can mean that at least half remains. The criterion is a reduction of at least half in the turnover rate of 100+ BTC coins during the stated period.  
  Proposed fix: 두 번째 검정에서는 가장 큰 코인들(생성 당시 크기가 10,000 BTC 이상인 코인)을 제외하면 100+ BTC 코인의 2020–22년 회전율이 절반 이상 감소하는지를 확인했습니다. 회전율은 최대 47.2% 감소했습니다.
- **F12** (major, segment 20): “이 검정은 뒷받침되지 않음으로 보고합니다” can mean that the test itself lacks support. The label classifies the result of the test.  
  Proposed fix: 기준은 50%였으므로 검정 결과는 “뒷받침되지 않음”으로 보고합니다.
- **F13** (major, segment 22): “영 결과” omits the glossary's “(null)” and can be mistaken for a measured zero, precisely the interpretation the rule warns against.  
  Proposed fix: 영(null) 결과
- **F14** (critical, segment 24): “크기 비율이 대략 8에서 100 이상” can refer to ratios of coin sizes themselves. It also changes “over 100” to a comparison that includes 100.  
  Proposed fix: 코인 크기별 지출 속도를 비교한 비율이 약 8배에서 100배를 넘는 수준까지
- **F15** (major, segment 24): “실패했더라도” can mean that the test failed to run. Here the point is that failing to find a qualifying effect would itself have been informative.  
  Proposed fix: 검정에서 기준을 충족하는 효과를 확인하지 못했더라도 그 결과는 판단에 도움이 되었을 것이라고 적고 있습니다.
- **F16** (critical, segment 25): “스톡은 정확하지 않고 한계로만 묶여” suggests an inaccurate quantity subject to general limitations. The quantity is known only within numerical bounds. “한계로 인한 미해결” likewise obscures the pre-specified outcome: the bounds do not settle the result.  
  Proposed fix: <b>상한과 하한.</b> 어떤 양은 일정한 범위 안에서만 알 수 있습니다. 연구 #9에서는 가장 큰 코인이 얼마나 남아 있는지 정확히 알 수 없고 상한과 하한만 알려져 있으므로, 그 범위에 근거해 검정 결과를 판정했습니다. 프로토콜에는 “상한과 하한만으로는 판정 불가”를 가능한 결과로 미리 명시했습니다. 결과가 하한과 상한 사이에 놓이면 판정 불가로 보고하며, 억지로 판정을 내리지 않습니다.
- **F17** (critical, segment 27): “하나를 통과했다고 다른 것을 통과한 것은 결코 아닙니다” can be read as saying the criteria cannot be met together. The English says that meeting one does not establish that the others are met.  
  Proposed fix: 한 기준을 충족했다고 해서 다른 기준도 충족했다고 볼 수는 없습니다.
- **F18** (major, segment 27): “발행할 만큼 유익하지 않음” can mean the study is not beneficial enough to publish. The English outcome concerns whether the result adds enough information.  
  Proposed fix: “발행할 만큼 충분한 정보를 주지 않음”도 정당한 결과입니다.

## Could not verify

- The supplied text does not define the exact fitted measure behind the ratios in segments 19 and 24 or specify the precise condition meant by “a failure” in segment 24.
