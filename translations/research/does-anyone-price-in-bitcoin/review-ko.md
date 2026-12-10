# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `c3690340b078ba70664a0e7253a860f53e99337d3264af0e685cb580028faeb5`; 27894 tokens in, 19548 out; about $0.13.

## Verdict

Only after the fixes below. The Korean changes a strict threshold, obscures several statistical comparisons, and sometimes makes a measured property of outputs sound like deliberate rounding. The translation should also distinguish scan artefacts from transaction outputs and descriptive results from protocol tests.

## Findings

- **F1** (minor, segment 1): “누군가 … 가격을 매기는가?” can sound like a question about some particular person rather than whether anyone does this.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F2** (major, segment 2): “모든 블록을 … 예측으로 검정했습니다” makes the blocks the object of the test and the predictions its instrument. “2010년 이후” also leaves the inclusion of 2010 less explicit than “since 2010.”  
  Proposed fix: 소액의 비트코인은 이제 달러로 환산할 때 딱 떨어집니까, 아니면 비트코인으로 딱 떨어집니까? 데이터를 열기 전에 동결한 예측을 2010년부터의 모든 블록을 사용해 검정했습니다.
- **F3** (minor, segment 4): “누군가 … 가격을 매기는가?” does not make the existential question as clear as “does anyone.” Use the same title as in segment 1.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F4** (minor, segment 5): “많은 것을 알려 주는 한 부분” says that the aspect reveals a great deal; “one telling part” says that it is informative. The questions also switch between plain and conversational endings rather than the specified formal register.  
  Proposed fix: <b>독자의 질문: 비트코인은 실제로 돈으로 쓰이고 있습니까?</b> 이 연구는 그 질문에 답할 실마리가 되는 한 가지 측면을 살펴봅니다. 사람들이 소액을 보낼 때, 그 금액은 비트코인으로 딱 떨어집니까, 아니면 달러로 딱 떨어집니까?
- **F5** (major, segment 6): “비트코인으로 딱 떨어지는 금액이 줄어든” can mean the amounts became smaller. The finding is that such amounts became less common.  
  Proposed fix: 장기적인 변화의 대부분은 비트코인으로 딱 떨어지는 금액이 나타나는 빈도가 줄어든 데서 비롯됩니다.
- **F6** (major, segment 8): “두 번째 스캔의 출력” uses the fixed term for blockchain transaction outputs where the English refers to the scan's own outputs.  
  Proposed fix: 두 번째 스캔의 산출물을 열기 전에
- **F7** (critical, segment 8): “1,000 sats로 검정한 감소” leaves the metric unclear, and “기술적 결과” reads as a technical result rather than a descriptive observation.  
  Proposed fix: 1,000 sats의 배수 비율이 감소했다는 검정 결과는 유지됩니다. 10,000 sats의 배수 비율도 떨어졌지만, 이는 관측된 변화를 기술한 것입니다.
- **F8** (critical, segment 8): “2023–24년은 동률이었습니다” implies equal shares. “Tied” is the defined label for an interval that includes zero, not equality.  
  Proposed fix: 2023–24년에는 어느 쪽이 앞섰는지 불분명했습니다.
- **F9** (minor, segment 8): “2층” and “3층” sound like physical floors rather than parts of the page.  
  Proposed fix: “2층에 공개” → “2부에 공개”; “3층에 있습니다” → “3부에 있습니다”.
- **F10** (minor, segment 10): “이 연구의 층” is a literal rendering that does not read as a navigation label for parts of a study.  
  Proposed fix: 이 연구의 구성
- **F11** (minor, segment 11): “세 개의 층” sounds like physical layers, and “기사” can suggest a separate news story rather than the main article of this study.  
  Proposed fix: <span>이 연구는 세 부분으로 구성되어 있습니다.</span><a href="#article">1 · 본문</a><a href="#evidence">2 · 방법과 전체 결과</a><a href="#materials">3 · 연구 자료, 코드, 데이터</a>
- **F12** (major, segment 14): “비트코인의 주요 단위” suggests Bitcoin denominations. The comparison is with the study's main units for judging roundness.  
  Proposed fix: 그 금액은 이제 비트코인 쪽의 주요 판정 단위를 기준으로 딱 떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다.
- **F13** (major, segment 16): “2010년 이후 … 금액을 찾았습니다” makes finding the amounts the claim of this sentence rather than saying the study checked outputs for either pattern. Make the inclusive start explicit.  
  Proposed fix: 우리는 2010년부터의 비트코인 트랜잭션 출력을 대상으로, 금액이 달러로 딱 떨어지는지(예: 20달러) 또는 비트코인으로 딱 떨어지는지(예: 0.001 BTC) 살펴봤습니다.
- **F14** (critical, segment 16): “달러로 딱 떨어지는 숫자는 … 연간 약 2%에서 5% 사이였습니다” assigns the percentages to the figures rather than their share. The next sentence compares amounts themselves with a measure.  
  Proposed fix: 반면 달러로 딱 떨어지는 금액의 비율은 낮은 수준에서 오르내리며 2014년부터 해마다 약 2%에서 5% 사이였습니다. 그래서 지금은 달러로 딱 떨어지는 금액의 비율이 비트코인 쪽의 주요 기준으로 집계한 비율보다 높습니다.
- **F15** (minor, segment 16): “2층 참고” sounds like a reference to a physical floor.  
  Proposed fix: (2부 참고)
- **F16** (critical, segment 18): “1, 2, 2.5 또는 5 × 10ⁿ USD” can attach the multiplier to 5 alone. “우연 기준선을 뺍니다” also leaves unclear that the subtraction is from the share, not part of an individual output's classification.  
  Proposed fix: 달러로 딱 떨어진다는 것은 일일 종가 기준으로 (1, 2, 2.5, 5 중 하나) × 10ⁿ USD의 ±1% 이내에 있다는 뜻입니다. 비율을 산출할 때는 기준 금액에서 3–5% 떨어진 구간을 바탕으로 추정한 우연에 의한 비율을 뺍니다.
- **F17** (major, segment 18): “두 번째 스캔의 출력” conflates scan artefacts with transaction outputs.  
  Proposed fix: 두 번째 스캔의 산출물을 열기 전에
- **F18** (critical, segment 18): “2015년의 스팸 기간” omits the month granularity. “토큰 출력에 대해 분모의 탐색적 민감도 분석” obscures that the exploratory check changes the denominator to account for token outputs.  
  Proposed fix: 2015년에 스팸 활동이 있었던 달들을 제외하거나 기간을 2016년부터 시작해도(둘 다 사전 등록됨) 감소는 유지됩니다. 토큰 출력을 고려해 분모를 조정한 탐색적 민감도 분석에서도 마찬가지입니다.
- **F19** (critical, segment 21): “10,000 sats로 딱 떨어졌습니다” can be read as exactly 10,000 sats; “1,000 sats까지 세면” can be read as counting up to a cutoff. Both refer to multiples.  
  Proposed fix: 3.9%는 달러로 딱 떨어졌고 2.0%는 정확히 10,000 sats의 배수였습니다. 1,000 sats의 배수를 기준으로 하면 5.6%가 비트코인으로 딱 떨어졌습니다.
- **F20** (major, segment 22): “1,000 sats로 딱 떨어지는 비율” can suggest the share at exactly 1,000 sats rather than at any exact multiple.  
  Proposed fix: 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F21** (minor, segment 22): “표는 2층” uses the physical-floor wording for a part of the study.  
  Proposed fix: (표는 2부 참고)
- **F22** (major, segment 23): “끝자리 처리의 차이” suggests a difference in how someone processed the final digits. The data show only a difference in how often outputs meet the roundness criteria.  
  Proposed fix: 데이터는 어느 쪽에서 금액이 더 자주 딱 떨어지는지를 보여 줄 뿐, 그 이유는 보여 주지 않습니다.
- **F23** (major, segment 24): “금액이 줄었습니다” can mean the amounts became smaller rather than less common.  
  Proposed fix: 소액 출력에서 비트코인으로 딱 떨어지는 금액이 드물어졌습니다
- **F24** (critical, segment 26): In the chart's standalone description, “1,000 sats로” and “10,000 sats로 딱 떨어지는 비율” can be read as the shares at those exact amounts, not the shares at multiples.  
  Proposed fix: 정확히 1,000 sats의 배수인 출력의 비율은 2014년 37%에서 2026년 2.5%로 떨어집니다. 정확히 10,000 sats의 배수인 출력의 비율은 31%에서 0.9%로 떨어집니다.
- **F25** (major, segment 27): “데이터를 비트코인에 기록한 작은 코인” makes the coins sound like the agent that wrote the data. The coins carry data written into Bitcoin.  
  Proposed fix: <dfn>인스크립션</dfn> 출력(비트코인에 기록된 이미지 등의 데이터를 담고 있는 소액 코인)
- **F26** (major, segment 27): “눈금은 작은 숫자를 늘려” suggests the chart increases the numerical values. It stretches the display of small values.  
  Proposed fix: 작은 값들 사이의 눈금 간격을 넓혀 세 선이 모두 보이게 했습니다.
- **F27** (minor, segment 29): “확인 실행” reads like a literal calque and does not identify what was run.  
  Proposed fix: 출처: The Economic Node, 2026년 12월 10일 확인 검정 실행 결과. 2026년 데이터는 1월 1일부터 12월 9일까지입니다.
- **F28** (major, segment 31): “애매한 금액” means an ambiguous amount, not an amount that does not come out round.  
  Proposed fix: 달러로 계산하는 사람은 50달러를 보내고, 이는 블록체인에 0.00052381 BTC처럼 딱 떨어지지 않는 금액으로 나타납니다.
- **F29** (minor, segment 31): “각 출력에 대해 … 물었습니다” is a literal rendering that sounds as though a question was put to the outputs.  
  Proposed fix: 그래서 비트코인 역사의 모든 블록을 살펴보고, 각 <dfn>출력</dfn>(트랜잭션이 만들어 내는 코인)의 금액이 어느 통화로 딱 떨어지는지 확인했습니다.
- **F30** (minor, segment 32): “주요 수치는 … 사용합니다” makes the figures themselves the agent using transactions.  
  Proposed fix: 주요 수치는 <b>단순 트랜잭션</b>(출력이 하나나 둘이며 통합이 아닌 트랜잭션)을 대상으로 산출합니다.
- **F31** (major, segment 35): “파란색은 … 금액” and “진한 주황색은 10,000 sats로 딱 떨어지는 금액” make chart bars sound like amounts, not shares. The orange criterion is a multiple, not an amount of exactly 10,000 sats.  
  Proposed fix: 파란색은 달러로 딱 떨어지는 출력의 비율입니다. 진한 주황색은 정확히 10,000 sats의 배수인 출력의 비율이며, 옅은 막대는 1,000 sats의 배수까지 포함한 비율입니다.
- **F32** (minor, segment 37): “확인 실행. 2025 역년” and “154.5백만 개” read as literal calques. The period is the entire calendar year and the count is of outputs, not transactions.  
  Proposed fix: 출처: The Economic Node, 확인 검정 실행 결과. 2025년 전체(역년)에 단순 트랜잭션의 출력 154,500,000개.
- **F33** (major, segment 39): “비트코인으로 딱 떨어지는 금액이 줄었기” can mean smaller amounts rather than lower prevalence.  
  Proposed fix: 주된 이유는 비트코인으로 딱 떨어지는 금액이 드물어졌기 때문입니다.
- **F34** (critical, segment 39): “1퍼센트포인트도 오르지 않았습니다” can be read as no increase. The English reports an increase of less than 1 percentage point. “달러는 … 오르고 비트코인은 … 내렸습니다” can also sound like price movements rather than changes in the two shares.  
  Proposed fix: 2015–19년과 2022–26년을 비교하면 10,000 sats의 배수 비율은 약 13퍼센트포인트 떨어진 반면, 달러로 딱 떨어지는 비율은 1퍼센트포인트 미만 상승했습니다. 마지막 변화인 2024년에서 2025년 사이에는 달러 쪽 비율이 2.3퍼센트포인트 오르고 비트코인 쪽 비율이 0.7퍼센트포인트 내렸습니다.
- **F35** (major, segment 41): “금액이 … 주요 지표보다 많습니다” compares amounts with an indicator rather than comparing amounts counted under the two criteria.  
  Proposed fix: <b>증거가 시사하는 것:</b> 온체인 소액 출력에서 비트코인으로 딱 떨어지는 금액은 드물어졌고, 이제 달러로 딱 떨어지는 금액이 비트코인 쪽의 주요 기준으로 집계한 금액보다 많습니다.
- **F36** (minor, segment 42): “달리 설명할 수 있는 것” means what can be explained differently; the heading introduces other possible explanations for the observed pattern.  
  Proposed fix: <b>다른 가능한 설명:</b> 두 지표가 달라지는 것은 행동의 변화 때문이 아니라 측정 방식 자체의 영향일 수 있습니다. 가장 중요한 작용은 두 가지입니다.
- **F37** (minor, segment 43): “달러 탐지” suggests detecting dollars, not detecting amounts that are round in dollars.  
  Proposed fix: <b>달러로 딱 떨어지는 금액의 탐지.</b>
- **F38** (major, segment 44): “고정된 sats 단위” and “10,000 sats라는 고정 단위” can suggest a denomination rather than the fixed spacing between qualifying multiples.  
  Proposed fix: <b>고정된 sats 간격.</b> 비트코인 검정은 10,000 sats의 고정 간격을 기준으로 합니다. 가격이 오르면서 이 간격이 소액 지불 금액에서 차지하는 비중이 커졌습니다.
- **F39** (critical, segment 45): “놓치는 달러 금액” drops the condition that the missed amounts are round in dollars. “반복하면 됩니다” can also imply that repeating the comparison is sufficient to settle the issue, which the English does not claim.  
  Proposed fix: 탐지 문제를 살펴보려면 가격 움직임이 작아 달러로 딱 떨어지는 금액을 놓치는 경우가 더 적은 평온한 날에 비교를 반복합니다. 놓치는 경우가 줄어드는 것이지 없어지는 것은 아닙니다.
- **F40** (major, segment 46): “변동이 큰 날에 1.9%에서 2.8%로 … 올랐으므로” can read as a rise over time within volatile days. The comparison is between calmer and more volatile days.  
  Proposed fix: 비트코인 비율도 평온한 날의 1.9%에서 변동이 큰 날의 2.8%로 다소 높아졌습니다. 따라서 평온한 날과 변동이 큰 날은 탐지 정도뿐 아니라 활동 양상도 다릅니다.
- **F41** (major, segment 47): “감소와 규모별 패턴 가운데 고정 단위가 얼마나 설명하는지” leaves the object of “설명하다” unclear and obscures the fixed-step mechanism.  
  Proposed fix: <b>아직 풀리지 않은 것:</b> sats 기준의 고정 간격이 감소와 규모별 패턴을 어느 정도까지 설명하는지, 그리고 딱 떨어지는 50달러가 가격인지 50달러어치 비트코인을 사는 금액인지.
- **F42** (major, segment 49): “끝자리가 딱 떨어지는지” narrows the observation to final digits. The study tests whether amounts meet currency-specific definitions of roundness.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지만으로는 가격, 누군가가 기준으로 삼는 통화, 화폐의 발전 단계 중 어느 것도 알 수 없습니다.
- **F43** (critical, segment 50): “금액이 그 통화로 정해졌다는 것과 부합” can present the choice of currency as a fact already established. That is an interpretation consistent with the measurement, not something proved by it.  
  Proposed fix: 이는 금액을 그 통화로 정했다는 해석과 부합하지만, 그 해석이 사실임을 증명하지는 않습니다.
- **F44** (critical, segment 53): “비트코인 끝자리 맞춤은 줄어듭니다” sounds like deliberate rounding behaviour declines. The conditional consequence concerns measured roundness among on-chain outputs.  
  Proposed fix: sats로 계산하는 사람들이 수수료가 오르면서 소액 지불을 그쪽으로 옮겼을 수 있습니다. 그랬다면 온체인에서 비트코인으로 딱 떨어지는 금액의 비율은 낮아졌을 것입니다.
- **F45** (minor, segment 54): “금액에서의 수수료 공제” adds a deduction source not specified in this list. “반드시 … 가격은 아닙니다” also makes the alternatives less direct than the English.  
  Proposed fix: 딱 떨어지는 50달러는 50달러라는 가격이 아니라, 누군가 50달러어치 비트코인을 샀거나 지갑에서 달러로 금액을 입력한 결과일 수 있습니다. 서비스 관행은 가격 책정에 아무 변화가 없어도 어느 쪽 비율이든 바꿀 수 있습니다. 거래소 출금과 지급, 지갑 기본 설정, 수수료 공제, 코인 선택 등이 그렇습니다.
- **F46** (critical, segment 56): “2025년 이후” can be read as after 2025, whereas the lasting lead includes 2025 itself.  
  Proposed fix: 모든 날을 합쳐 보면 2025년부터 매년 달러가 앞서며(2026년은 일부 기간), 2021년과 2022년에도 앞섰습니다.
- **F47** (critical, segment 57): “2022년 수준을 넘는 출력” can be read as outputs whose individual value exceeds a threshold. The assumption applies to the excess in the number of outputs relative to 2022.  
  Proposed fix: 소액 출력의 수가 2022년 수준을 초과한 만큼, 그 초과분의 출력은 모두 비트코인으로 딱 떨어지지 않는다고 가정해도 감소는 유지됩니다.
- **F48** (critical, segment 57): “한계값” is unclear as a statistical qualification. The sensitivity result provides neither a lower nor an upper bound on the actual effect.  
  Proposed fix: 이는 하나의 가정에 따른 민감도 분석이지, 토큰 출력의 실제 영향에 대한 상한이나 하한이 아닙니다(2부 참고).
- **F49** (minor, segment 58): “같은 체인, 두 번째 읽기” sounds like literal reading of text rather than a second scan of the same chain.  
  Proposed fix: <b>같은 블록체인을 다시 스캔했습니다.</b>
- **F50** (minor, segment 59): “우리의 이해에서 바뀐 것” reads like a literal calque.  
  Proposed fix: 새롭게 알게 된 점과 다음 단계
- **F51** (critical, segment 60): “불리한 증거였습니다” makes the prior result sound firmer than “pointed against.” “달러 끝자리 맞춤” also suggests deliberate rounding rather than measured roundness.  
  Proposed fix: BitMEX Research(2020)는 비트코인 금액이 점점 더 정밀하게 표기된다는 점을 보였으며, 이는 비트코인이 계산 단위로 자리 잡고 있다는 해석에 반하는 방향을 시사했습니다. 또 2024년의 한 주소 클러스터링 연구는 사람들이 금액을 달러로 정한다고 가정했습니다. 두 연구 모두 금액이 달러로 얼마나 자주 딱 떨어지는지는 측정하지 않았습니다. 우리는 동일한 출력에서 금액이 달러로 딱 떨어지는지와 비트코인으로 딱 떨어지는지를 규모별로 전체 기간에 걸쳐 직접 비교한 사례를 찾지 못했습니다.
- **F52** (critical, segment 61): “비트코인 끝자리 맞춤이 줄어든” can imply less deliberate rounding, and “2015년의 스팸 기간” drops the month granularity of the exclusion.  
  Proposed fix: 십 년 동안 격차가 변한 주된 이유는 비트코인으로 딱 떨어지는 금액이 드물어졌기 때문입니다. 2024–25년의 마지막 변화에는 양쪽 비율의 변화가 모두 작용했습니다. 이 감소는 2015년에 스팸 활동이 있었던 달들을 빼거나 비교를 2016년부터 시작해도 유지됩니다.
- **F53** (major, segment 62): “고정된 sats 단위” does not clearly refer back to the fixed spacing of the roundness test.  
  Proposed fix: sats 기준의 고정 간격이 관측된 패턴에 얼마나 영향을 미치는지
- **F54** (major, segment 63): “끝자리 검정” suggests a test of terminal digits. “정기 지불은 … 고정될까요” turns an empirical question about whether recurring payment amounts remain fixed into a question about what will happen to the payments.  
  Proposed fix: <b>다음 질문:</b> 금액에 따라 기준이 달라지는 비트코인 검정에서도 같은 양상이 나타납니까? 반복되는 지불의 금액은 달러 기준으로 일정하게 유지됩니까, 아니면 sats 기준으로 일정하게 유지됩니까? 이 질문들은 향후 연구 목록에 반영됩니다.
- **F55** (major, segment 65): “어떤 상점의 요금도 아니며” narrows “what any shop charges” to charges or fees rather than the prices shops charge.  
  Proposed fix: 여기서 알 수 있는 것은 블록체인에 금액이 어떻게 적히는지뿐입니다. 상점이 얼마를 받는지는 알 수 없으며, 이 연구는 투자로서의 비트코인에 대해서는 아무것도 말해 주지 않습니다.
- **F56** (minor, segment 66): “자주 묻는 질문” adds that the questions are frequently asked.  
  Proposed fix: 질문
- **F57** (critical, segment 68): “소액 단순 출력” attaches “simple” to outputs rather than their transactions. “1,000 sats 금액까지” suggests exactly 1,000 sats, and “비트코인 끝자리 맞춤” suggests deliberate rounding.  
  Proposed fix: 2025년 단순 트랜잭션의 소액 출력 중 정확히 10,000 sats의 배수인 것은 2.0%였고, 달러로 딱 떨어진 것은 3.9%였습니다. 1,000 sats의 배수를 기준으로 하면 비트코인으로 딱 떨어지는 비율은 5.6%로, 2015–19년의 약 21%보다 낮습니다. 금액이 딱 떨어지는지는 금액이 어떻게 적혔는지를 보여 줄 뿐, 사람들이 무엇을 의도했는지는 보여 주지 않습니다.
- **F58** (critical, segment 70): “1, 2, 2.5 또는 5 × 10ⁿ 달러” can attach the multiplier to 5 alone. “수를 뺀 뒤 … 출력을 … 셉니다” also makes it unclear that the chance correction is to the aggregate count.  
  Proposed fix: 그날 종가 기준으로 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]의 1% 이내에 있는 출력을 집계한 뒤, 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 뺍니다.
- **F59** (minor, segment 71): “비트코인 수준” can sound like a level of Bitcoin itself rather than either of two roundness criteria.  
  Proposed fix: 왜 비트코인으로 딱 떨어지는지 판단하는 기준을 두 가지로 제시합니까?
- **F60** (major, segment 72): “비트코인 끝자리 맞춤이 여전히 앞섭니다” can suggest deliberately rounded digits. The result is a higher measured share under the finer criterion.  
  Proposed fix: 정확히 1,000 sats의 배수인 출력의 비율은 여전히 달러로 딱 떨어지는 출력의 비율보다 높습니다.
- **F61** (major, segment 74): “금액과 날짜를 세고” sounds as though amounts and dates themselves are counted, rather than eligible outputs being tallied using their amounts and dates.  
  Proposed fix: 아니요. 집계 대상 출력을 금액과 날짜에 따라 집계하고 합계만 공개합니다. 주소, 개인, 회사는 식별하지 않습니다.
- **F62** (major, segment 76): “대액 단순 출력” makes “simple” sound like an output class. “10,000 sats 격자보다 작을” hides the operational point that a small output can be below the first qualifying multiple.  
  Proposed fix: 단순 트랜잭션의 대액 출력 중 약 11%는 0.25 BTC나 1.5 BTC처럼 정확히 10,000 sats의 배수이며, 달러로 딱 떨어지는 비율은 0.4%입니다. 소액 출력은 첫 배수인 10,000 sats에 못 미칠 수 있지만 대액 출력은 그렇지 않습니다.
- **F63** (critical, segment 78): “한 번 실행한 동결된 결과” describes the results as frozen. The English says the published numbers come from a single frozen run.  
  Proposed fix: 아니요. 발표된 수치는 2026년 12월 9일까지의 데이터로 동결된 검정을 한 차례 실행해 얻은 결과입니다.
- **F64** (minor, segment 81): “우리의 작업 방식이 처음이신가요?” sounds as though the working method itself is new and shifts away from the specified formal register.  
  Proposed fix: <b>저희의 연구 방식을 처음 접하십니까?</b>
- **F65** (minor, segment 84): “2층” sounds like a floor and “위의 기사” suggests a news item. “그 자체로 완결됩니다” is also less clear than saying the article can be read without this optional material.  
  Proposed fix: <span class="label">2부 · 선택</span><span class="lt">방법과 전체 결과</span><span class="ld">정의, 동결된 검정과 그 결과, 평온한 날 점검, 민감도 표, 선행 연구, 그리고 점검 방법. 전문가용이며, 위의 본문은 이 부분을 읽지 않아도 이해할 수 있습니다.</span>
- **F66** (critical, segment 89): “이를 구분할 방법이 없습니다” can be read as a general impossibility. The limitation is that the counted outputs here do not distinguish change.  
  Proposed fix: 잔돈 출력도 포함됩니다. 이 데이터에서는 잔돈 출력을 따로 구분할 수 없습니다.
- **F67** (major, segment 95): “일일 미국 달러 종가” can sound like the closing price of the US dollar rather than Bitcoin's closing price denominated in dollars.  
  Proposed fix: Bitview(bitview.space)의 미국 달러 기준 비트코인 일일 종가
- **F68** (critical, segment 97): “1, 2, 2.5 또는 5 × 10ⁿ 달러” can attach the multiplier to 5 alone. “표시되지” can mean not displayed, whereas “never tagged” means the output is never assigned to the dollar-round category. “원래 비율” does not clearly mean pre-correction shares.  
  Proposed fix: (1, 2, 2.5, 5 중 하나) × 10ⁿ 달러의 ±1%(로그 대칭) 이내, 0.50달러부터. … 0.50달러 미만의 출력은 달러로 딱 떨어지는 것으로 분류하지 않지만 분모에는 포함합니다. 보정 전 비율은 아래 표에 있습니다.
- **F69** (major, segment 104): “격자보다 작은” and “격자보다 위” obscure the numeric cutoff: below the first multiple, an output is ineligible; at or above it, passing depends on the distribution of amounts.  
  Proposed fix: 가격이 오르면서 첫 배수인 10,000 sats에 미치지 못하는 소액 출력이 늘었습니다. 이 기준값 이상에서는 금액이 정확한 배수인지가 규모만이 아니라 금액이 어떻게 분포하는지에 달려 있습니다.
- **F70** (minor, segment 105): “달러 집합은 좁고” does not clearly say that the set of qualifying dollar figures is narrow.  
  Proposed fix: 달러로 딱 떨어지는 것으로 인정하는 기준 금액은 제한적이어서 30달러, 40달러, 75달러는 집계하지 않습니다. 반면 10,000 sats의 배수는 모두 집계합니다.
- **F71** (critical, segment 106): “가격과 무관하게” can mean prices have no influence. The claim is that these mechanisms can produce round-dollar outputs even when the amount is not a price.  
  Proposed fix: 법정화폐로 금액을 입력하는 지갑이나 “X달러어치 구매” 방식의 출금에서는, 그 금액이 가격이 아니어도 달러로 딱 떨어지는 출력이 생깁니다.
- **F72** (critical, segment 107): “순수치” and “원래 값” do not clearly distinguish a chance-adjusted estimate from an unadjusted share. “균일 우연 보정” obscures the uniform-chance assumption, and “1,000 sats 금액” can mean exactly that amount rather than multiples.  
  Proposed fix: 달러 쪽 수치는 우연으로 예상되는 몫을 뺀 값이고, 비트코인 쪽 수치는 보정하지 않은 값입니다. 프로토콜에 따라 균등분포를 가정해 sats 기준에 우연 보정을 적용해도(10,000 sats 기준에서 0.01%, 1,000 sats 기준에서 0.1%를 뺌) 어떤 결과도 뒤집히지 않습니다. 다만 2026년에는 1,000 sats의 배수 비율이 달러 비율을 앞서는 폭이 0.03퍼센트포인트로 줄어듭니다.
- **F73** (critical, segment 108): “순방향” means forward direction; it does not convey that the direction of the combined effect of the biases is unknown.  
  Proposed fix: 이 편향들을 종합하면 어느 쪽에 유리하게 작용하는지는 알 수 없습니다.
- **F74** (major, segment 111): “평온한 날 구간은 날을 재표본추출한 것입니다” can be read as periods of calm days, not uncertainty intervals calculated by resampling days.  
  Proposed fix: 평온한 날 분석의 구간 추정치는 날짜를 단위로 재표본추출해 구합니다. 이 구간은 가격 출처, 시점 또는 검정 기준 설정에서 발생하는 오차를 반영하지 않습니다.
- **F75** (major, segment 112): “달러의 원래 비율” obscures which shares are unadjusted. “근접 구간에서 배경의 절반을 뺀” sounds like subtracting bands rather than subtracting their shares.  
  Proposed fix: <b>달러 기준 보정 전 비율.</b> 단순 트랜잭션의 소액 출력 중 딱 떨어지는 달러 금액의 ±1% 이내에 있는 비율, 3–5% 떨어진 우연 구간에 있는 비율, 그리고 이 페이지에서 쓰는 순비율(근접 구간 비율에서 우연 구간 비율의 절반을 뺀 값).
- **F76** (minor, segment 117): “2026(십이월 9일까지)” does not use the glossary's Korean date format.  
  Proposed fix: 2026년(12월 9일까지)
- **F77** (major, segment 119): “두 번째 스캔의 출력” conflates artefacts produced by a scan with transaction outputs.  
  Proposed fix: 두 번째 스캔의 산출물을 열기 전에
- **F78** (major, segment 119): “같은 파일인 SHA-256 … 를 사용” presents the hash as the file. “실행 기록에 남겨 둡니다” sounds like a practice or a future action, rather than saying the first-view time is recorded.  
  Proposed fix: 두 스캔은 같은 파일을 사용했습니다. 이 파일의 SHA-256 해시 <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code>는 12월 9일 의사결정 기록과 실행 기록에 남아 있습니다. 타임스탬프는 프로토콜 문서가 언제 존재했는지를 증명하지만, 결과를 처음 본 시점은 증명하지 못합니다. 그 시점은 실행 기록에 남아 있습니다.
- **F79** (minor, segment 125): “8개 개수” is unnatural and can be mistaken for a count of eight items instead of eight matching count values.  
  Proposed fix: 통과: 집계 수치 8개가 모두 일치
- **F80** (critical, segment 127): “소액 단순 출력” attaches “simple” to outputs. “달러가 10,000 sats 비트코인보다 앞선다” sounds like a comparison of currencies or amounts instead of shares under two criteria.  
  Proposed fix: 단순 트랜잭션의 소액 출력: 2025년과 2026년에 달러로 딱 떨어지는 비율이 정확히 10,000 sats의 배수인 비율보다 높다
- **F81** (major, segment 133): “통과 기준 없음” claims there is no pass criterion. The English says the comparison is reported without a pass/fail determination.  
  Proposed fix: 소액 출력: 배치 형태 트랜잭션과 단순 트랜잭션 비교(결과만 보고하며 통과 여부는 판정하지 않음)
- **F82** (critical, segment 139): “2015년의 도박·스팸 기간” drops the fact that the exclusion is by month.  
  Proposed fix: 2015년에 도박·스팸 활동이 있었던 달들을 빼도, 2016년부터 시작해도 T5가 유지된다
- **F83** (major, segment 142): “대액 단순 출력” attaches “simple” to outputs instead of transactions.  
  Proposed fix: 단순 트랜잭션의 대액 출력: 비트코인이 달러보다 앞선다
- **F84** (minor, segment 146): “등급 C1” suggests a grade or rank. “Class C1” is a protocol classification.  
  Proposed fix: 분류 C1: 모든 날, 평온한 날, 매우 평온한 날 모두 2025년
- **F85** (critical, segment 147): “끝자리 맞춤을 10,000 sats 이상으로 셀 때” can be read as counting all outputs above an amount threshold. The threshold applies to the spacing used to test exact multiples.  
  Proposed fix: 달러의 우위는 비트코인 금액이 딱 떨어지는지를 판정하는 간격을 10,000 sats 이상으로 두고 그 간격의 정확한 배수만 셀 때 유지됩니다. 1,000 sats 기준의 결과는 대표 수치 옆에 밝히며, 감소는 유지됩니다.
- **F86** (critical, segment 147): “10,000 sats의 감소” can mean a drop in the amount, while “기술적 결과” reads as a technical result, not descriptive only.  
  Proposed fix: 10,000 sats의 배수 비율 감소(2015–19년 16.24% 대 2022–26년 2.99%)는 동결된 검정의 대상이 아니었으며, 관측된 변화를 기술한 것일 뿐입니다.
- **F87** (critical, segment 149): “삼분의 일 이상” means at least one third. The composition flag triggers only if more than one third are outside the range.  
  Proposed fix: 수정안의 구성 경고는 0.8–1.25 범위를 벗어난 연도가 전체 연도의 삼분의 일을 초과할 때 발동합니다. 범위를 벗어난 연도는 없습니다.
- **F88** (critical, segment 149): “벗어나는 달러 금액” drops “round” and thus enlarges the set of outputs to which the detection claim applies.  
  Proposed fix: 그런 날에는 달러로 딱 떨어지는 금액이 ±1% 구간 밖으로 벗어나는 경우가 줄지만, 일부는 여전히 벗어날 수 있습니다.
- **F89** (major, segment 149): “소액 단순 출력” attaches “simple” to outputs. “동률” usually means equal values and conflicts with the stated bootstrap definition.  
  Proposed fix: 표는 단순 트랜잭션의 소액 출력 비교를 평온한 날에 한해 반복한 것입니다. … “우열 불분명”은 차이의 95% 일 단위 부트스트랩 구간이 0을 포함한다는 뜻이며(10,000회 추출, 고정 시드), 두 비율이 같다는 뜻은 아닙니다.
- **F90** (major, segment 153): “10,000 sats로 딱 떨어짐” can suggest a value of exactly 10,000 sats in the column heading.  
  Proposed fix: 정확히 10,000 sats의 배수
- **F91** (critical, segment 186): “동률” suggests equal shares. This result label means the interval for the difference includes zero.  
  Proposed fix: 우열 불분명
- **F92** (critical, segment 189): “동률” suggests equal shares. This result label means the interval for the difference includes zero.  
  Proposed fix: 우열 불분명
- **F93** (minor, segment 193): “2026(십이월 8일까지)” does not use the glossary's Korean date format.  
  Proposed fix: 2026년(12월 8일까지)
- **F94** (critical, segment 197): “이후 모든 해에 달러가 앞서는 첫해” can exclude the crossover year itself. “동률인 두 해” also implies actual equality.  
  Proposed fix: 동결된 규칙에 따르면, 평온한 날 기준으로 그해부터 매년 달러가 앞서기 시작한 해는 2025년입니다. 모든 날 기준으로도 같습니다(수정안의 분류 C1). … 그리고 어느 쪽이 앞섰는지 불분명한 두 해인 2023–24년은 우리가 왜곡을 의심하는 해입니다.
- **F95** (minor, segment 198): “둘 다 2025년과 등급 C1을 줍니다” reads like a literal calque and makes C1 sound like a grade.  
  Proposed fix: 두 방식 모두 교차 연도는 2025년이며 분류는 C1입니다.
- **F96** (major, segment 200): “1,000 sats로 딱 떨어지는” can suggest outputs of exactly 1,000 sats rather than any exact multiple.  
  Proposed fix: 각 행은 초기 기간에 정확히 1,000 sats의 배수인 소액 출력의 비율을 2022–26년의 같은 비율과 비교합니다.
- **F97** (minor, segment 207): “2015년 칠월~9월” mixes spelled-out and numeric months, contrary to the glossary's Korean date format.  
  Proposed fix: 초기 기간에서 2015년 7월부터 9월까지를 제외(2015년 플러드 공격)
- **F98** (critical, segment 211): “소액 단순 출력” conflates output and transaction classes. “그를 넘는 출력” can imply a threshold on individual output amounts. “343일로 비례 배분” does not clearly say that the annual cap is prorated for the 343 days covered in 2026.  
  Proposed fix: 2022–26년 단순 트랜잭션의 소액 출력 수에는 2022년 수준인 연간 60,000,000개를 상한으로 적용합니다(2026년 상한은 집계 기간인 343일에 비례해 조정). 개수 기준으로 이 상한을 넘는 초과분의 출력은 모두 비트코인으로 딱 떨어지지 않는 것으로 처리합니다. 이 때문에 최근 분모가 줄어들어 최근 비율이 올라갑니다.
- **F99** (major, segment 213): “단순 집단이 비었을 경우” reads as the complete disappearance of simple transactions. In context, the check concerns whether exchanges shifting to batching depleted the simple-transaction group.  
  Proposed fix: 거래소가 배치 트랜잭션으로 옮겨 가면서 단순 트랜잭션 집단에서 거래소 출력이 빠져나갔을 가능성을 고려해, 통합을 제외한 모든 형태를 합칩니다.
- **F100** (critical, segment 214): “한계값” does not clearly convey that this sensitivity estimate places no bound on the actual token effect.  
  Proposed fix: 그 가정 아래의 결과를 보여 줄 뿐, 토큰 출력의 실제 영향에 대한 상한이나 하한을 제시하지는 않습니다.
- **F101** (major, segment 216): “출력을 한 줄씩” and “코드, 출력과 대조” make the review sound like it examined blockchain transaction outputs rather than run artefacts. “토큰 출력의 물결” also obscures the proposed surge in token outputs.  
  Proposed fix: 기술 산출물 검토에서는 실행 산출물을 한 줄씩 살펴봤고, 이후 별도의 AI 레드팀은 프로토콜, 코드, 실행 산출물과 대조해 페이지 초안을 검토했습니다. … 가능한 원인은 토큰 출력의 급증, 2024년 4월 반감기 이후의 수수료 급등, 그리고 보내는 금액에서 수수료를 빼는 지갑입니다. 이 가운데 어느 것도 이 데이터로 검정할 수 없습니다.
- **F102** (critical, segment 218): “70% 이상” includes 70%, unlike “over 70%.” “전체 연도 합계 60.1%” suggests summing percentages. “비트코인 단위로 딱 떨어지는” does not clearly restrict the category to whole BTC amounts.  
  Proposed fix: satoshi 단위까지 정밀하게 적힌 비율은 2012년 약 40%에서 최근 몇 년에는 70%를 넘는 수준으로 올랐습니다(모든 연도를 합친 출력 중 비율은 60.1%). 금액이 정수 BTC인 출력의 비율은 2012년 약 10%에서 2019년 이후 약 0.6%로 떨어졌습니다.
- **F103** (major, segment 218): “법정화폐 끝자리 맞춤” suggests an intentional digit-setting action, and “금액의 감소” can mean that individual amounts fell rather than becoming less common.  
  Proposed fix: 금액을 법정화폐로 정한 지불이 이러한 정밀도 증가를 이끌었을 가능성을 제시했지만, 금액이 법정화폐로 딱 떨어지는 빈도는 측정하지 않았습니다. 비트코인으로 딱 떨어지는 금액이 드물어졌다는 우리의 결과는 이 선행 연구와 부합합니다.
- **F104** (minor, segment 218): “약 1.28십억 개” is a literal unit construction that is hard to read in Korean.  
  Proposed fix: 블록 613,999까지의 출력 중 금액이 0이 아닌 약 1,280,000,000개를 대상으로 소수 자릿수의 정밀도를 집계했습니다.
- **F105** (major, segment 219): “Kappos와 공동 저자들 … 은 … 연구로” makes the authors themselves the study. “전송이 … 정수였습니다” assigns the integer property to transfers rather than to their dollar amounts.  
  Proposed fix: Kappos와 공동 저자들(2024, arXiv 2403.00523)의 주소 클러스터링 방법 연구는 “users frequently think in terms of dollars”(“사용자들은 흔히 달러로 생각한다”)라는 가정에서 출발합니다. … 약 187,000,000건의 전송을 분석한 결과, 전송 금액의 평균 23.7%가 정수 달러였습니다. 단독 전송은 여러 전송이 담긴 트랜잭션 안의 전송보다 금액이 정수 달러인 경우가 훨씬 더 많았습니다.
- **F106** (major, segment 220): “달러 끝자리 맞춤과 비트코인 끝자리 맞춤” can imply deliberate rounding in the two currencies. “달러 쪽에서는 우연을 빼고” also obscures what the estimator subtracts.  
  Proposed fix: 우리가 찾은 연구 가운데 같은 비트코인 출력에서 금액이 달러로 딱 떨어지는지와 비트코인으로 딱 떨어지는지를 모두 측정한 것은 없습니다. 이 연구는 두 가지를 모두 측정합니다. 달러로 딱 떨어지는 비율에서는 우연으로 예상되는 몫을 뺍니다.
- **F107** (major, segment 220): “2010년 이후” leaves the inclusion of 2010 unclear; “확인 실행” obscures what was run. “금액이 줄어든” can mean smaller amounts rather than lower prevalence.  
  Proposed fix: 2010년부터의 모든 블록을 대상으로 하며, 확인 검정을 실행하기 전에 예측을 정하고 타임스탬프를 찍었습니다. … 장기적인 변화의 대부분은 비트코인으로 딱 떨어지는 금액이 드물어진 데서 비롯되며, BitMEX는 이미 비트코인 쪽에서 이 변화를 관찰했습니다.
- **F108** (minor, segment 222): “검증 방법” can suggest formal validation of the claims, while the section lists the steps taken to check the work.  
  Proposed fix: 연구를 점검한 절차
- **F109** (minor, segment 223): “전체 결과 전에” leaves unclear what happened before writing the questions: seeing the full results, not publishing them.  
  Proposed fix: 전체 결과를 보기 전에 질문 작성
- **F110** (minor, segment 225): “비트코인 타임스탬프” is an unfinished noun phrase and loses the action of timestamping on Bitcoin.  
  Proposed fix: 확인 프로토콜과 수정안에 비트코인으로 타임스탬프를 찍음
- **F111** (minor, segment 230): “등급 C1” suggests a grade or rank rather than the protocol classification.  
  Proposed fix: 완료(2026년 12월 10일): 분류 C1, 2025년
- **F112** (minor, segment 236): “3층” sounds like a physical floor.  
  Proposed fix: 완료(2026년 12월 10일): 발견 25건에 각각 답변(3부)
- **F113** (minor, segment 238): “3층” sounds like a physical floor.  
  Proposed fix: 완료(2026년 12월 10일): 발견 15건에 각각 답변(3부)
- **F114** (minor, segment 239): “반론자와 편집” awkwardly pairs a person with a task. The English label is terse and does not explain the role further.  
  Proposed fix: 외부 AI 검토, 2차(이의 제기 및 편집)
- **F115** (minor, segment 240): “3층” sounds like a physical floor.  
  Proposed fix: 완료(2026년 12월 10일): 발견 12건에 각각 답변(3부)
- **F116** (minor, segment 245): “3층” uses the physical-floor wording, and “모든 검토와 우리의 답변” does not clearly pair each review with its responses.  
  Proposed fix: <span class="label">3부 · 선택</span><span class="lt">연구 자료, 코드, 데이터</span><span class="ld">데이터, 코드, 타임스탬프를 찍은 프로토콜, 모든 검토와 각 검토에 대한 답변, 그리고 이 연구의 인용 방법.</span>
- **F117** (minor, segment 249): “검정이 읽는” changes past use to present tense. The ISO dates also do not follow the glossary's Korean date format for running text.  
  Proposed fix: <b>데이터(CC0):</b> 검정에 사용한 <a href="https://github.com/theeconomicnode/theeconomicnode/tree/main/studies/does-anyone-price-in-bitcoin/data">일일 집계표</a>(날짜, 트랜잭션 형태, 규모별 개수, 2010년 8월 16일부터 2026년 12월 9일까지)와 평온한 날 점검의 동결된 산출물.

## Could not verify

- Segment 239 does not establish whether “challenger” is a formal reviewer role or shorthand for the challenge portion of the review. If it is a formal role, the Korean should identify it as a role.
