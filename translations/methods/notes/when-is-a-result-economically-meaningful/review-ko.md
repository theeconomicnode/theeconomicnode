# Translation review: /ko/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5ee911a340431eb309f417e3299a48bff1f941a679e300480c98a454438bd56e`; 15734 tokens in, 7577 out; about $0.11.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the written-plan requirement, distinguish what a test asks from what it establishes, and make clear what the numerical comparisons measure.

## Findings

- **F1** (major, segment 1): On its own, “발견은 얼마나 커야” reads as a question about how momentous a discovery must be, rather than how large a measured difference must be.  
  Proposed fix: 연구에서 발견한 차이는 얼마나 커야 의미가 있습니까?
- **F2** (major, segment 2): “통계적으로 실재하는 결과” is an opaque literal rendering in a standalone description. It makes the issue sound like whether the result itself exists, rather than whether a difference can be detected statistically.  
  Proposed fix: 통계 검정으로 차이를 알아낼 수 있다는 것만으로는 왜 충분하지 않을까요? 이 글은 우리 연구에서 데이터를 보기 전에 의미가 있으려면 효과가 얼마나 커야 하는지, 그리고 검정으로 무엇을 알아낼 수 있는지를 어떻게 정해 두는지 설명합니다.
- **F3** (major, segment 4): “발견은 얼마나 커야” makes the heading sound like a question about the importance of a discovery rather than the size of the difference found. It should match the corrected page title.  
  Proposed fix: 연구에서 발견한 차이는 얼마나 커야 의미가 있습니까?
- **F4** (critical, segment 6): “격차가 적어도 두 배는 변해야” can be read as requiring the gap to grow or the change itself to equal twice the original gap. The threshold compares the gap before and after, in either direction. “결과는 최대 47.2%” should also identify the number as the reduction.  
  Proposed fix: <b>예시:</b> 한 연구에서는 변화 전후의 격차 중 큰 쪽이 작은 쪽의 두 배 이상이어야 의미가 있다고 미리 정했습니다. 측정 결과 큰 쪽이 작은 쪽의 약 여덟 배였으므로 기준을 충족했습니다. 다른 검정에서는 적어도 50% 감소하는 것이 기준이었고, 감소 폭은 최대 47.2%였습니다. 이 결과는 기준에 근접했지만 충족하지는 못한 것으로 보고했습니다.
- **F5** (critical, segment 9): “우리의 모든 테스트 계획” omits “written,” extending the stated rule from written test plans to all plans.  
  Proposed fix: 그래서 이제 문서로 작성하는 모든 검정 계획에서는 검정을 실시하기 전에 두 가지 수치를 더 정해 둡니다. 의미가 있을 최소 효과와 검정으로 검출할 수 있는 최소 효과입니다.
- **F6** (major, segment 11): “체인의 모든 코인” uses both terms for the first time without the required glosses. A general reader can mistake “코인” for a whole bitcoin or a type of cryptocurrency rather than an individual piece being counted.  
  Proposed fix: 연구에서 체인(비트코인 트랜잭션이 기록되는 공개 장부)에 있는 모든 코인(크기와 관계없이 따로 구분되는 비트코인 조각)을 셀 때는, 그 데이터를 뽑아 온 더 넓은 모집단이 없습니다.
- **F7** (major, segment 15): “해당 행동” suggests a person's actions, though the definition applies to whatever behavior or pattern the study measures. “바꾸지 못합니다” also frames the hypothetical judgment as an inability to change the description.  
  Proposed fix: <b>경제적으로 의미 있는 최소 효과.</b> 효과가 이 기준보다 작다면, 통계적 근거가 아무리 강해도 독자가 관찰된 양상을 어떻게 설명해야 하는지는 달라지지 않을 것입니다. 이 기준은 데이터가 아니라 연구 질문을 바탕으로 정합니다.
- **F8** (major, segment 18): “코인 크기와 회전율” does not name Bitcoin. Read on its own, the heading can appear to refer to cryptocurrencies generally.  
  Proposed fix: 수치로 보는 예시: 비트코인 코인의 크기와 회전율
- **F9** (major, segment 19): “코인에 보유된 비트코인” suggests ownership rather than bitcoin contained in distinct coins. The first use of “지출되는지” is also unglossed, so readers can mistake on-chain movement for purchases or payments.  
  Proposed fix: 우리 연구 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [비트코인에서 큰 코인은 더 빠르게 움직이지만 격차는 좁아졌다]는 크기가 다른 코인에 들어 있는 비트코인이 얼마나 빨리 지출되는지, 그리고 그 속도가 2014–19년, 2020–22년, 2023–25년의 세 기간에 걸쳐 달라졌는지를 묻습니다. 여기서 ‘지출’은 비트코인이 체인에서 옮겨졌다는 뜻이며, 반드시 누군가에게 지불했다는 뜻은 아닙니다.
- **F10** (major, segment 19): “코인 크기에 따른 행동” makes the result sound like a finding about actions rather than the observed movement pattern by coin size. “바꾸지 못한다” also recasts what would follow if the differences were smaller as an inability.  
  Proposed fix: 프로토콜은 그 이유를 한 줄로 밝힙니다. 차이가 그보다 작다면, 독자가 코인 크기별 이동 양상을 어떻게 설명해야 하는지는 달라지지 않을 것입니다.
- **F11** (critical, segment 21): “코인 크기가 가장 큰 경우와 가장 작은 경우를 비교한 모형 추정 비율” can make 54, 38 and 6.5 look like ratios of coin sizes. The comparison is of turnover rates for the largest and smallest coins.  
  Proposed fix: 가장 큰 코인의 회전율이 가장 작은 코인의 회전율의 몇 배인지 모형으로 추정한 결과, 그 비율은 2014–19년에 약 54, 2020–22년에 38, 2023–25년에 6.5였습니다.
- **F12** (critical, segment 22): “절반 이상 감소하는지를 확인했습니다” can imply the test verified or settled the question. The English says the test asked whether the reduction would reach half, and the threshold was not met.  
  Proposed fix: <b>기준에 조금 못 미침.</b> 두 번째 검정에서는 가장 큰 코인(생성 당시 크기가 10,000 BTC 이상인 코인)을 빼고 계산하면 2020–22년에 100 BTC 이상인 코인의 회전율이 절반 이상 감소할 것인지를 검정했습니다.
- **F13** (critical, segment 26): “코인 크기별 비교 비율” leaves it unclear what the ratios from roughly 8 to over 100 measure; readers can take them to be ratios of coin sizes rather than comparisons of turnover across size groups.  
  Proposed fix: 그 프로토콜은 탐색에서 관찰된 효과(코인 크기별 회전율을 비교한 비율로, 약 8배에서 100배를 넘는 수준까지)가 2배를 훨씬 넘으므로, 검정에서 기준을 충족하지 못했더라도 그 결과는 판단에 도움이 되었을 것이라고 적고 있습니다.
- **F14** (major, segment 27): “가장 큰 코인이 얼마나 남아 있는지” can be read as specifically asking how many coins remain. “Stock” does not specify a coin count in the supplied text.  
  Proposed fix: 같은 연구에서는 가장 큰 코인의 잔존 규모를 정확한 값이 아니라 상한과 하한으로만 파악할 수 있으므로, 그 상한과 하한을 바탕으로 검정 결과를 판정했습니다.
- **F15** (major, segment 27): “판정 불가” replaces the fixed result label “미해결” and can suggest that no decision is possible in principle. The source specifies an outcome left unresolved by the available bounds.  
  Proposed fix: 프로토콜에는 ‘상한과 하한으로는 미해결’을 가능한 결과로 미리 명시했습니다. 결과가 하한과 상한 사이에 놓이면 ‘미해결’로 보고하며, 억지로 결론을 내리지 않습니다.
- **F16** (major, segment 47): The bracketed title “발견은 얼마나 커야 의미가 있을까?” repeats the misleading suggestion that the note is about how momentous a discovery is. The citation should use the corrected Korean title while retaining the exact English title.  
  Proposed fix: The Economic Node (2026). When is a finding big enough to matter? [연구에서 발견한 차이는 얼마나 커야 의미가 있습니까?]. 방법론 노트. https://theeconomicnode.com/methods/notes/when-is-a-result-economically-meaningful/

## Could not verify

- Segment 27 does not specify whether the stock of the largest coins is measured as a coin count, an amount of bitcoin, or another stock measure. The proposed wording leaves the unit open.
