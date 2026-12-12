# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `b2583a33b8def399e3040e3d5383ac7a467ae043a3646de56842b02cd32931ba`; 33851 tokens in, 18702 out; about $0.13.

## Verdict

Only after the fixes below. The translation needs corrections to several findings and disclosures: exact multiples must not read as rounding operations, a statistically unresolved comparison must not read as equality, and the start of a sustained lead must not read as the first lead ever recorded. The review and reassessment language also needs to distinguish opening scan artefacts, examining results, and flagging the study for reassessment.

## Findings

- **F1** (minor, segment 1): The plain-form question ending in “있는가?” does not follow the requested polite register.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F2** (minor, segment 2): “소액 비트코인 금액” is an unnatural stack of modifiers, and “떨어질까?” uses the plain register.  
  Proposed fix: 소액의 비트코인은 이제 달러로 딱 떨어집니까, 아니면 비트코인으로 딱 떨어집니까?
- **F3** (minor, segment 4): “있는가?” uses the plain register.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F4** (minor, segment 5): “쓰이고 있는가?” switches to the plain register in the opening question.  
  Proposed fix: <b>독자의 질문: 비트코인은 실제로 돈으로 쓰이고 있습니까?</b>
- **F5** (minor, segment 6): “2025년과 2026년 현재까지” does not clearly attach the partial-year qualification to 2026 alone.  
  Proposed fix: 2025년과 2026년(집계 시점까지)에
- **F6** (minor, segment 11): “2014년 이후” can be read as excluding 2014; “since 2014” includes it.  
  Proposed fix: 2014년부터 해마다 약 2%에서 5% 사이였습니다.
- **F7** (minor, segment 13): “2015년의 스팸 달들을” is a literal rendering that obscures the fact that the check removes the months associated with the spam activity.  
  Proposed fix: 2015년 스팸 활동 기간에 해당하는 달을 제외하거나 기간을 2016년부터 시작해도(둘 다 사전 등록됨)
- **F8** (major, segment 19): “1,000 sats로 딱 떨어지는 비율” can mean outputs equal to 1,000 sats, not outputs whose amounts are multiples of it.  
  Proposed fix: 금액이 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F9** (minor, segment 19): “2층” reads as a building floor and does not match this page’s section label “2부.”  
  Proposed fix: (2부의 표 참고)
- **F10** (minor, segment 20): “어느 쪽에서 금액이 더 자주 딱 떨어지는지” describes only which side leads, rather than the observed difference in rounding.  
  Proposed fix: 데이터는 두 통화 기준에서 금액이 딱 떨어지는 비율의 차이를 보여 줄 뿐, 그 이유는 보여 주지 않습니다.
- **F11** (minor, segment 22): “딱 떨어지는 금액의 비율, 연도별” makes the caption sound like a ratio of monetary amounts; the statistic is a share of outputs.  
  Proposed fix: 2014–2026년 단순 트랜잭션의 소액 출력(100달러 미만) 중 금액이 딱 떨어지는 출력의 연도별 비율(2026년은 12월 9일까지)
- **F12** (minor, segment 24): In “비트코인에 기록된 이미지 같은 데이터를 담은,” the modifier can attach only to “이미지”; the English says the data, of which images are an example, are written into Bitcoin.  
  Proposed fix: <dfn>인스크립션</dfn> 출력(이미지 등의 데이터를 담은 소액 코인으로, 그 데이터는 비트코인에 기록됩니다)
- **F13** (minor, segment 26): “본 실행” is an opaque literal rendering of the study’s main analysis run.  
  Proposed fix: 출처: The Economic Node, 2026년 12월 10일에 실행한 주 분석. 2026년은 일부 기간(1월 1일부터 12월 9일까지)만 포함합니다.
- **F14** (minor, segment 27): “무엇을 측정했나” uses a plain-form question where a neutral heading would fit.  
  Proposed fix: 측정한 내용
- **F15** (minor, segment 28): “0.00052381 BTC 처럼” incorrectly separates the particle from BTC.  
  Proposed fix: 0.00052381 BTC처럼
- **F16** (minor, segment 32): “진한 주황색” adds a claim about shade; the English identifies the solid orange bar.  
  Proposed fix: 주황색으로 채운 막대는 정확히 10,000 sats의 배수인 출력의 비율을 나타내며, 옅은 막대는 1,000 sats의 배수도 셉니다.
- **F17** (minor, segment 32): The quoted cross-reference “두 지표를 비교할 수 있는가?” must match the corrected heading in segment 129.  
  Proposed fix: ("두 지표를 비교할 수 있습니까?" 참고)
- **F18** (minor, segment 34): “본 실행” is opaque and should match the wording in segment 26.  
  Proposed fix: 출처: The Economic Node, 주 분석 실행 결과.
- **F19** (minor, segment 36): “마지막 단계인 2024년에서 2025년으로의 변화는 양쪽에서 왔습니다” sounds literal and does not identify what changed on both sides until the next sentence.  
  Proposed fix: 2024년에서 2025년으로 넘어갈 때의 마지막 변화에는 두 비율의 변화가 모두 작용했습니다.
- **F20** (major, segment 36): “실제적이지만 취약한 증거” can mean practical evidence. The English says the evidence is real but fragile, not that it is practical.  
  Proposed fix: 이 점은 이 연구에만 해당하지 않습니다. 체인에는 사람들이 어떤 통화로 계산하는지 가늠할 근거가 실제로 있지만, 그 근거는 견고하지 않습니다. 하나의 대표 수치만 보면 답이 정의에 얼마나 좌우되는지 놓칠 수 있습니다.
- **F21** (minor, segment 38): “집계한 금액보다 많습니다” can suggest a comparison of monetary totals rather than how often outputs meet each criterion.  
  Proposed fix: 이제 달러로 딱 떨어지는 출력이 비트코인 쪽의 주요 기준을 충족하는 출력보다 더 많습니다.
- **F22** (minor, segment 42): “놓치는 달러로 딱 떨어지는 금액이 적은” stacks modifiers in a way that makes the detection condition hard to parse.  
  Proposed fix: 탐지 문제를 살펴보려면 가격 변동이 작은 평온한 날에 비교를 반복합니다. 그런 날에는 달러로 딱 떨어지는 금액이 집계에서 덜 누락되지만, 누락이 전혀 없지는 않습니다.
- **F23** (minor, segment 42): “크기가 조정되는 비트코인 검정” leaves it unclear what scales with the amount.  
  Proposed fix: sats 간격 문제를 살펴보려면 금액 규모에 따라 판정 기준이 달라지는 비트코인 검정이 필요합니다. 이 데이터로는 그런 검정을 할 수 없으며, 다음 스캔에서 그 검정을 합니다.
- **F24** (minor, segment 43): “평온한 날의 1.9%보다 변동이 큰 날의 2.8%로 다소 높았으므로” mixes the grammar for a comparison with the grammar for a change.  
  Proposed fix: 비트코인 비율도 평온한 날에는 1.9%, 변동이 큰 날에는 2.8%로, 변동이 큰 날에 다소 높았습니다. 따라서 두 종류의 날은 탐지 정도뿐 아니라 활동 자체도 다릅니다.
- **F25** (minor, segment 44): “50달러가 가격인지 50달러어치 비트코인 구매인지” directly equates a recorded amount with an act of purchase.  
  Proposed fix: 그리고 딱 떨어지는 50달러라는 금액이 가격을 나타내는지, 50달러어치 비트코인 구매를 나타내는지.
- **F26** (minor, segment 45): “무엇을 의미하나” uses a plain-form question.  
  Proposed fix: 이 결과가 의미하는 것
- **F27** (minor, segment 46): “물건의 가격을 매기는 수단” can restrict the monetary stage to pricing physical goods; the English is about pricing generally.  
  Proposed fix: 그 뒤에야 가격을 매기는 기준이 된다는 것입니다.
- **F28** (critical, segment 47): “입증하는 것” frames the positive side of the heading as proof, stronger than what the paragraph establishes: what the ledger shows and what is merely consistent with it.  
  Proposed fix: <b>이 결과로 확인할 수 있는 것과 확인할 수 없는 것.</b>
- **F29** (minor, segment 49): “어느 비율이든 움직일 수 있습니다” is a literal construction that obscures that change outputs could affect either estimate.  
  Proposed fix: 잔돈은 비트코인 집계에 들어갈 수도, 딱 떨어지는 달러 금액 근처에 들어갈 수도, 배경 구간에 들어갈 수도 있으므로 두 비율 중 어느 쪽에든 영향을 줄 수 있습니다.
- **F30** (minor, segment 50): “수수료가 오르자” can state that the rise prompted the move; “as fees rose” places the possible move amid rising fees.  
  Proposed fix: 수수료가 오르는 가운데 sats로 계산하는 사람들이 소액 지불을 그쪽으로 옮겼을 수 있으며
- **F31** (major, segment 51): “반드시 50달러라는 가격은 아닙니다” makes the non-price reading a separate, awkward qualification. The two examples are alternatives to interpreting the recorded amount as a price.  
  Proposed fix: 딱 떨어지는 50달러는 가격이 아니라, 누군가 50달러어치 비트코인을 샀거나 지갑에 달러로 금액을 입력한 결과일 수 있습니다.
- **F32** (minor, segment 53): “앞서기 시작했나?” uses the plain register.  
  Proposed fix: <b>달러는 언제 앞서기 시작했습니까?</b>
- **F33** (minor, segment 53): “인스크립션과 토큰 출력” can be read as inscriptions themselves and token outputs. Both modifiers refer to outputs.  
  Proposed fix: 인스크립션 출력과 토큰 출력이 2023–24년에 영향을 미쳤을 수 있지만, 이 데이터로는 검정할 수 없습니다.
- **F34** (major, segment 54): “소액 출력의 수 가운데 … 초과한 분이 모두 비트코인으로 딱 떨어지지 않는다” applies the classification to part of a count rather than to the excess outputs.  
  Proposed fix: 소액 출력 중 개수로 보아 2022년 수준을 초과하는 출력은 모두 비트코인으로 딱 떨어지지 않는다고 가정해도 감소는 유지됩니다.
- **F35** (minor, segment 54): “시기는 토큰 프로토콜과 맞아떨어지지만 … 그것을 식별” suggests an exact match and leaves the thing that cannot be identified unclear.  
  Proposed fix: 출력 수가 늘어난 시기는 토큰 프로토콜과 부합하지만, 이 데이터로는 토큰 출력을 식별할 수 없습니다.
- **F36** (minor, segment 56): “새롭게 알게 된 점” conveys new knowledge but loses the heading’s contrast between the earlier and current understanding.  
  Proposed fix: 이해가 달라진 점과 다음 단계
- **F37** (minor, segment 57): “점점 더 세밀한 정밀도로 적히고” is an unnatural rendering of increasing numerical precision.  
  Proposed fix: 비트코인 금액이 갈수록 더 세밀한 단위까지 적힌다는 점을 보여 주었으며
- **F38** (minor, segment 58): “마지막 단계는 양쪽에서 왔고” is literal, and “스팸 달들” obscures the periods excluded from the check.  
  Proposed fix: 십 년 동안 격차 변화의 대부분은 비트코인으로 딱 떨어지는 금액이 드물어진 데서 비롯됐습니다. 다만 2024–25년 사이의 마지막 변화에는 두 비율의 변화가 모두 작용했습니다. 이 감소는 2015년 스팸 활동 기간에 해당하는 달을 제외하거나 비교를 2016년부터 시작해도 유지됩니다.
- **F39** (major, segment 62): “크기가 조정되는 비트코인 끝자리 검정” can be read as a test of trailing digits. The question concerns a roundness criterion that scales with the amount.  
  Proposed fix: 금액 규모에 따라 판정 기준이 달라지는 비트코인 검정에서도 같은 결과가 나올까요?
- **F40** (major, segment 63): “정기 지불” narrows recurring payments to regular or scheduled payments, and “고정될까요” asks about becoming fixed rather than staying fixed.  
  Proposed fix: 반복되는 지불의 금액은 달러 기준으로 일정하게 유지됩니까, 아니면 sats 기준으로 일정하게 유지됩니까?
- **F41** (minor, segment 65): “비트코인 자신의 원장” and “일상의 돈” read as literal calques. “더 적습니다” also leaves the comparison less clearly about frequency.  
  Proposed fix: 비트코인이 일상에서 가격을 매기는 데 쓰이는 돈이 되었다는 말을 듣는다면, 비트코인 원장은 그 말을 뒷받침하지 않습니다. 소액의 온체인 금액이 비트코인으로 딱 떨어지는 경우는 드물며, 십 년 전보다 더 드뭅니다.
- **F42** (minor, segment 65): “지갑에 입력하는 금액이 달러든 sats든” treats the amount itself as the unit rather than saying which unit the reader uses to enter it.  
  Proposed fix: 직접 비트코인을 쓴다면, 달러로 입력하든 sats로 입력하든 지갑에 입력하는 그 금액이 이 연구의 집계 대상입니다.
- **F43** (minor, segment 66): “자주 묻는” adds a claim that the questions are frequently asked.  
  Proposed fix: 질문
- **F44** (minor, segment 67): “쓰이는가?” uses the plain register.  
  Proposed fix: 비트코인은 계산 단위로 쓰입니까?
- **F45** (critical, segment 68): “비트코인으로 딱 떨어지는 금액은 5.6%” leaves the percentage attached to amounts rather than explicitly to the share of eligible outputs.  
  Proposed fix: 1,000 sats의 배수까지 세면 비트코인으로 딱 떨어지는 출력의 비율은 5.6%로, 2015–19년의 약 21%에서 낮아졌습니다.
- **F46** (minor, segment 69): “어떻게 아는가?” uses the plain register.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지 어떻게 알 수 있습니까?
- **F47** (major, segment 70): “출력을, … 수를 뺀 뒤 달러로 딱 떨어진다고 셉니다” can make the chance correction sound like a step in identifying individual outputs. The subtraction is from an aggregate count.  
  Proposed fix: 그날 종가 기준으로 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]의 1% 이내에 있는 출력의 수에서, 우연히 그 범위에 들어올 것으로 예상되는 출력의 수를 뺀 값을 달러로 딱 떨어지는 출력의 집계치로 삼습니다.
- **F48** (minor, segment 71): “보고하는가?” uses the plain register.  
  Proposed fix: 왜 비트코인 기준을 두 가지로 보고합니까?
- **F49** (minor, segment 73): “식별하는가?” uses the plain register.  
  Proposed fix: 돈을 보낸 사람을 식별합니까?
- **F50** (minor, segment 75): “보이는가?” uses the plain register.  
  Proposed fix: 대액 출력은 왜 다르게 보입니까?
- **F51** (minor, segment 76): “어느 방향으로든 가격 책정의 증거로 읽지 않습니다” is a literal rendering that leaves the price-denomination comparison unclear.  
  Proposed fix: 따라서 이 결과를 어느 통화로 가격을 매기는지에 대한 증거로 보지 않습니다.
- **F52** (minor, segment 77): “바뀌는가?” uses the plain register.  
  Proposed fix: 이 수치는 바뀝니까?
- **F53** (critical, segment 78): “2026년 12월 9일까지의 데이터로 미리 고정한 코드” can attach the data to the act of fixing the code. The English says the code was fixed in advance and was then run on the dated dataset.  
  Proposed fix: 공개된 수치는 미리 고정한 코드를 2026년 12월 9일까지의 데이터에 적용해 한 차례 실행한 결과입니다.
- **F54** (major, segment 78): “재평가가 필요하면” adds a condition to the reassessment flag that the English does not state.  
  Proposed fix: 매주 점검에서 이 수치를 더 최근 블록과 비교하고, 이 연구를 재평가 대상으로 표시합니다.
- **F55** (minor, segment 83): “각 발견을 … 다시 실행하고” sounds as if a finding itself is executable.  
  Proposed fix: <a href="/methods/">우리의 연구 방법: 각 발견을 어떻게 검정하고, 관련 분석을 어떻게 다시 실행하며, 발견을 어떻게 검토하는지.</a>
- **F56** (minor, segment 89): “발견 하나씩 이해합니다” is unnatural, and “다른 채널” drops “our.”  
  Proposed fix: 발견을 하나씩 살펴보며 비트코인 경제를 이해합니다. 새 연구는 이메일이나 <a href="/feed.xml">RSS</a> 및 <a href="/subscribe/">이 프로젝트의 다른 채널</a>을 통해 받아 볼 수 있습니다.
- **F57** (minor, segment 91): “주소를 판매하지 않습니다” omits the emphatic “never” and leaves the type of address implicit in the privacy disclosure.  
  Proposed fix: 이메일 주소는 절대 판매하지 않습니다.
- **F58** (major, segment 98): “두 번째 스캔의 결과를 열기 전에” blurs the distinction between opening the scan’s generated artefacts and examining the results. Segments 13 and 146 use “산출물” for the same artefacts.  
  Proposed fix: 두 번째 스캔의 산출물을 열기 전에
- **F59** (critical, segment 99): “기술적 결과” ordinarily reads as a technical result, not a descriptive observation. That distinction matters because the 10,000-sat decline was not a test result.  
  Proposed fix: 10,000 sats의 배수 비율도 떨어졌습니다(변화를 기술한 것이며 검정 결과는 아닙니다).
- **F60** (minor, segment 99): “2015년의 스팸 기간” drops the reference to months as the excluded periods.  
  Proposed fix: 2015년 스팸 활동 기간에 해당하는 달을 제외해도
- **F61** (major, segment 100): “비트코인 끝자리 맞춤” suggests an action someone took to adjust digits rather than a measured property of outputs.  
  Proposed fix: 그 기준에서는 여전히 비트코인으로 딱 떨어지는 출력의 비율이 더 높습니다.
- **F62** (critical, segment 101): “더 세밀한 비트코인 검정은 유지되지 않을 때” says the test itself does not hold or continue. It is the predicted dollar lead that fails under the finer test. “등급” also suggests a ranking rather than an outcome label.  
  Proposed fix: 프로토콜의 결과표는 대표 기준에서의 역전과 감소가 확인되지만, 더 세밀한 비트코인 기준에서는 달러 우위가 확인되지 않을 때 이 결과 명칭을 사용합니다.
- **F63** (critical, segment 102): “동률” suggests equal shares. The study defines “tied” as an interval including zero, not equality.  
  Proposed fix: 2023–24년에는 우열을 판정할 수 없었습니다.
- **F64** (major, segment 104): “통계적 점검으로 집계된 데이터를 넘어서고” can be parsed as saying the data were counted through the statistical check. The check supports the inference beyond the counts.  
  Proposed fix: 추론은 통계적 점검을 바탕으로 집계된 데이터가 직접 보여 주는 범위를 넘어서는 결론을 내리며
- **F65** (critical, segment 105): “2.0%는 10,000 sats로 딱 떨어졌습니다” can be read as saying the amounts were 10,000 sats, rather than exact multiples of 10,000 sats.  
  Proposed fix: 2.0%는 금액이 정확히 10,000 sats의 배수였습니다.
- **F66** (critical, segment 106): “1,000 sats까지 세면” can read as counting amounts only up to 1,000 sats, and “끝자리 맞춤” suggests deliberate digit adjustment.  
  Proposed fix: 1,000 sats의 배수까지 세면 같은 출력 집단의 5.6%가 비트코인으로 딱 떨어지므로, 이 더 세밀한 기준에서도 비트코인 쪽 비율이 여전히 앞섭니다.
- **F67** (critical, segment 107): “1,000 sats로 딱 떨어지는 소액 단순 출력” obscures both the exact-multiple rule and the fact that “simple” classifies the transaction, not the output.  
  Proposed fix: 단순 트랜잭션의 소액 출력 가운데 금액이 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F68** (minor, segment 108): “칠월~9월” mixes a spelled-out month with a numeric month, contrary to the Korean date convention.  
  Proposed fix: 2015년 7월~9월의 스팸 기간
- **F69** (critical, segment 109): “10.9%는 10,000 sats로 딱 떨어졌고” can be read as an exact amount of 10,000 sats rather than an exact multiple.  
  Proposed fix: 10.9%는 금액이 정확히 10,000 sats의 배수였고
- **F70** (critical, segment 110): “달러가 처음 앞서는 해는 2025년” reads as first-ever leadership, contradicting the earlier leads stated in the next sentence. The English “first lead” is ambiguous here; segments 53 and 224 define the intended date as the start of the sustained lead. “동률” also incorrectly suggests equality.  
  Proposed fix: 전체 날짜를 기준으로 보든 평온한 날만 따로 보든, 달러가 계속 앞서기 시작한 해는 2025년입니다. 평온한 날에는 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F71** (major, segment 111): “끝자리 맞춤” presents the two rounding measures as digit-adjustment operations rather than exact-multiple criteria.  
  Proposed fix: 달러 쪽 비율은 비트코인 쪽을 10,000 sats의 배수로 집계했을 때는 더 높지만, 1,000 sats의 배수로 집계했을 때는 더 높지 않습니다.
- **F72** (minor, segment 112): “금액을 달러로 정했다는 것과 부합합니다” leaves the inferred choice sounding more like a fact. The English states compatibility with that interpretation.  
  Proposed fix: 이는 금액을 달러로 정했다는 해석과 부합합니다.
- **F73** (major, segment 113): “비트코인 끝자리 맞춤” implies intentional adjustment, and “수탁, 거래소, 재무 자금 이동” does not clearly make all three categories kinds of movements.  
  Proposed fix: 대액 출력의 금액이 비트코인으로 딱 떨어지는 양상은 수탁·거래소·재무 관리와 관련한 자금 이동과 부합하지만, 가격 책정의 증거는 아닙니다. 데이터로는 이런 이동을 서로 구별할 수 없습니다.
- **F74** (minor, segment 124): “폭이 약 두 배” leaves the reference width unstated.  
  Proposed fix: 3–5% 떨어진 구간(폭이 근접 구간의 약 두 배)의 비율의 절반
- **F75** (minor, segment 129): “비교할 수 있는가?” uses the plain register.  
  Proposed fix: 두 지표를 비교할 수 있습니까?
- **F76** (critical, segment 131): In “10,000 sats 미만의 출력(가격이 100,000달러일 때 약 10달러),” the parenthetical can be read as valuing the below-threshold outputs at about $10. It is the cutoff itself that is worth about $10.  
  Proposed fix: 10,000 sats 미만의 출력은 이 검정을 아예 통과할 수 없습니다. 비트코인 가격이 100,000달러일 때 이 기준값은 약 10달러에 해당합니다. 가격이 오르면서 이 기준값에 못 미치는 소액 출력이 늘었습니다.
- **F77** (minor, segment 131): “10,000 sats 격자에 미치지 못할 만큼 작은” is an opaque rendering of being below the smallest qualifying multiple; “크기가 조정되는 검정” likewise leaves the scaling criterion unspecified.  
  Proposed fix: 첫 배수인 10,000 sats에 못 미치는 소액 출력의 비율이 동결된 표에 없기 때문입니다. 다음 스캔에서는 금액 규모에 따라 판정 기준이 달라지는 검정을 두 통화 모두에 적용할 계획입니다.
- **F78** (minor, segment 134): “우연이 균등하게 일어난다고 가정한” obscures that the chance model assumes a uniform distribution.  
  Proposed fix: 프로토콜이 정한, 균등분포를 가정한 sats 기준 우연 보정
- **F79** (minor, segment 136): “얼마나 되는가?” uses the plain register.  
  Proposed fix: 불확실성은 어느 정도입니까?
- **F80** (minor, segment 137): “가격 출처와 그 시점” can attach the timing uncertainty to the source rather than to the price; “설정” is too vague for the choice of test criteria.  
  Proposed fix: <b>측정:</b> 가격의 출처와 가격을 적용하는 시점, 그리고 우연 보정. <b>검정 기준:</b> 어떤 금액을 딱 떨어지는 것으로 보고 어떤 sats 단위를 적용하는가.
- **F81** (major, segment 138): “출력 가중 계열” is opaque, and “평온한 날 분석의 구간” can be confused with a range of days rather than an interval estimated by resampling days.  
  Proposed fix: 반복되는 자동화 활동이 출력 수로 가중한 시계열을 지배할 수 있으며, 인접한 날들은 서로 연관되어 있습니다. 평온한 날 분석의 구간을 추정할 때는 날을 단위로 재표본추출합니다. 이 구간에는 가격 출처, 적용 시점 또는 검정 기준에서 비롯되는 오차가 포함되지 않습니다.
- **F82** (minor, segment 144): “십이월 9일” mixes spelled-out and numeric date components.  
  Proposed fix: 2026년(12월 9일까지)
- **F83** (major, segment 145): “보기 전에 무엇을 검정했나” can imply that the tests were run before anyone looked. In context, the heading refers to which tests were set before examination; it also uses the plain register.  
  Proposed fix: 결과를 보기 전에 정해 둔 검정
- **F84** (minor, segment 151): “첫 번째 스캔의 개수” can read as the number of scans rather than the counts obtained from the first scan; “재현한다” is plain-form prose.  
  Proposed fix: 두 번째 스캔은 첫 번째 스캔에서 집계한 수치를 정확히 재현합니다.
- **F85** (minor, segment 154): “높다” uses the plain register in a complete prediction sentence.  
  Proposed fix: 단순 트랜잭션의 소액 출력: 2025년과 2026년에 달러로 딱 떨어지는 출력의 비율이 10,000 sats의 배수인 출력의 비율보다 높습니다.
- **F86** (major, segment 157): “같은 검정” can identify T3 as the same test as T2. In the Prediction column, “Same” carries over the predicted dollar lead while changing the bitcoin criterion.  
  Proposed fix: 앞의 예측과 같되, 비트코인 쪽은 1,000 sats의 배수를 기준으로 합니다.
- **F87** (minor, segment 160): “배치 형태 대 단순 트랜잭션” makes the comparison asymmetric: a shape versus a transaction. Both sides are transaction classes.  
  Proposed fix: 소액 출력: 배치 형태 트랜잭션과 단순 트랜잭션 비교(결과만 보고하며 통과 여부는 판정하지 않음)
- **F88** (minor, segment 163): “1,000 sats 비율” is underspecified in this standalone prediction, and “낮다” uses the plain register.  
  Proposed fix: 1,000 sats의 배수인 출력의 비율은 2015–19년보다 2022–26년에 낮습니다.
- **F89** (minor, segment 166): “도박·스팸 달들을 빼도” is a literal rendering of excluding the affected months; “유지된다” uses the plain register.  
  Proposed fix: 2015년 도박·스팸 활동 기간에 해당하는 달을 제외해도, 비교를 2016년부터 시작해도 T5의 결과는 유지됩니다.
- **F90** (minor, segment 169): “앞선다” uses the plain register in a complete prediction sentence.  
  Proposed fix: 단순 트랜잭션의 대액 출력: 비트코인 쪽 비율이 달러 쪽보다 높습니다.
- **F91** (minor, segment 172): “교차 연도가 평온한 날 … 에도 유지된다” can sound as though the year holds on individual days. The comparison is repeated on the calm-day subset; the sentence also uses the plain register.  
  Proposed fix: 평온한 날(하루 변동폭이 약 3% 이내인 날)만 따로 봐도 교차 연도는 같습니다.
- **F92** (minor, segment 175): “설명할 수 있는가?” uses the plain register.  
  Proposed fix: 변동성으로 교차를 설명할 수 있습니까?
- **F93** (minor, segment 176): “2014년 날짜 열흘분” is an unnatural description of missing dates in the price file.  
  Proposed fix: Kraken 파일에는 2014년 자료가 열흘치 빠져 있습니다.
- **F94** (critical, segment 176): “0.8–1.25 범위를 벗어난 연도” does not clearly identify the quantity being tested against that range. The threshold applies to the ratio of the two bitcoin shares, not either share alone.  
  Proposed fix: 마지막 열은 평온한 날의 비트코인 비율을 전체 날짜의 비트코인 비율로 나눈 값입니다. 이 값이 0.8–1.25 범위를 벗어나는 해가 전체의 삼분의 일을 넘으면 수정안의 구성 경고가 발동합니다. 범위를 벗어난 해는 없습니다.
- **F95** (minor, segment 220): “십이월 8일” mixes spelled-out and numeric date components.  
  Proposed fix: 2026년(12월 8일까지)
- **F96** (minor, segment 225): “초기 날들” is a calque, and “2014년 이후” can be read as excluding 2014 even though the English explicitly includes it.  
  Proposed fix: <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>의 가장 이른 거래 기록(2013년 10월)은 거래 건수가 적고, 거래가 한 건뿐인 날도 평온한 날로 집계합니다. 이는 2014년부터 교차가 일어날 가능성이 있는 어느 해에도 영향을 주지 않습니다.
- **F97** (minor, segment 226): “감소는 얼마나 민감한가?” is a literal heading with a plain-form ending; the section tests sensitivity to changes in analysis conditions.  
  Proposed fix: 분석 조건을 바꾸면 감소 결과는 얼마나 달라집니까?
- **F98** (minor, segment 234): “칠월~9월” mixes a spelled-out month with a numeric month.  
  Proposed fix: 초기 기간에서 2015년 7월~9월을 제외(2015년 플러드 공격)
- **F99** (minor, segment 235): “늦은 시작” can read as a delayed launch rather than a later start year for the comparison period.  
  Proposed fix: A1, 시작 연도를 늦춤
- **F100** (minor, segment 236): “주사위 도박과 스팸의 해들” is an unnatural calque.  
  Proposed fix: 초기 기간의 시작점을 주사위 도박과 스팸 활동이 두드러졌던 시기 이후인 2016년으로 옮김
- **F101** (major, segment 240): “출력이 빠져나갔을 가능성” can mean any loss of outputs. “Emptied the simple group” is a stronger hypothesis about substantial depletion, not an observation that a few outputs moved.  
  Proposed fix: 거래소가 배치 트랜잭션으로 옮겨 가면서 단순 트랜잭션 집단의 출력이 크게 줄었을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F102** (minor, segment 242): “무엇을 점검했나” uses a plain-form question.  
  Proposed fix: 실행 후 점검한 사항
- **F103** (major, segment 245): “satoshi 단위까지 정밀하게 적힌 비율” can be read as all amounts expressed in sats, rather than the share using the smallest decimal place; “정수 BTC 금액은 … 떨어졌습니다” makes the fall sound like a decrease in amounts rather than their share of outputs.  
  Proposed fix: satoshi 자리까지 값을 기록한 출력의 비율은 2012년 약 40%에서 최근 몇 년에는 70%를 넘는 수준으로 올랐고(모든 연도를 합친 비율 60.1%), 금액이 정수 BTC인 출력의 비율은 2012년 약 10%에서 2019년부터 약 0.6%로 떨어졌습니다.
- **F104** (minor, segment 245): “영이 아닌 출력” applies the non-zero condition to the output as a whole rather than to its value.  
  Proposed fix: 금액이 영이 아닌 출력
- **F105** (minor, segment 246): “금액이 이미 달러이므로” can identify the assets as actual dollars, rather than state how the stablecoin amounts are denominated.  
  Proposed fix: 금액이 이미 달러 단위로 표시되므로 환율이 개입하지 않습니다.
- **F106** (minor, segment 247): “2025년과 2026년 현재까지” does not clearly attach the partial-period qualification to 2026 alone.  
  Proposed fix: 2025년과 2026년(집계 시점까지)에
- **F107** (minor, segment 252): “검증 방법” suggests validation rather than the broader set of checks and reviews documented in the audit trail.  
  Proposed fix: 감사 기록: 점검 절차
- **F108** (major, segment 256): “비트코인으로 타임스탬프를 찍음” can mean using bitcoin as the means of payment or as a tool. The English specifies where the timestamp was recorded.  
  Proposed fix: 확인 프로토콜과 수정안에 비트코인 블록체인상에서 타임스탬프를 찍음
- **F109** (minor, segment 260): “교차 연도의 평온한 날 점검” is an opaque modifier chain: the check dates the crossover using the calm-day subset.  
  Proposed fix: 평온한 날만 따로 본 교차 연도 점검
- **F110** (minor, segment 276): “연구 자료” omits the explicit reference to this study’s materials.  
  Proposed fix: 아래의 모든 것은 이 사이트에서 제공하는 <a href="/research/does-anyone-price-in-bitcoin/materials/">이 연구의 자료</a>에 있습니다.
- **F111** (minor, segment 283): “공유 정의” can mean definitions made available to others, rather than definitions used across studies. The English also links each definition to all studies that use it.  
  Proposed fix: <a href="/methods/measures/">지표 페이지</a>에는 여러 연구에서 공통으로 쓰는 정의와 각 정의를 사용하는 모든 연구가 함께 실려 있습니다.
- **F112** (minor, segment 302): “2층과 3층” reads as building floors and does not match the page labels “2부” and “3부.”  
  Proposed fix: 과정의 세부 사항은 2부와 3부로 옮겼으며
- **F113** (major, segment 302): “링크 공개를 위해” makes the founder’s review sound like an effort to publish links. The English describes a review for readability and link accessibility.  
  Proposed fix: <span class="muted">이유: 창립자가 발행된 페이지의 가독성과 링크 접근성을 점검함.</span>

## Could not verify

- The rendered charts and page were not supplied. The review could compare the chart descriptions and HTML strings, but could not verify the visual treatment of the bars or the rendered cross-references.
- The linked research materials, review folder, archives, and citation block were not supplied as content. Their contents, availability, and exact on-site names could not be verified from the segments.
