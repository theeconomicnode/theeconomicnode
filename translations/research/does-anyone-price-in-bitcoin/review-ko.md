# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `bb301c8900f43e5d673c14e829d0803d677b224438d74f1f614407887469f1b2`; 33485 tokens in, 24103 out; about $0.15.

## Verdict

Only after the fixes below. The Korean can be published as a labelled translation once it distinguishes exact multiples from exact amounts, preserves the statistical meaning of “tied,” and clearly separates descriptive results from tested findings. The remaining fixes address scope, terminology, and the required Korean register.

## Findings

- **F1** (minor, segment 1): “있는가?” uses the plain register rather than the required polite register.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F2** (minor, segment 2): “소액 비트코인 금액” is a machine-like noun stack, and “떨어질까” is in the plain register.  
  Proposed fix: 소액의 비트코인은 지금 달러로 딱 떨어집니까, 아니면 비트코인으로 딱 떨어집니까?
- **F3** (minor, segment 4): “있는가?” is in the plain register. The repeated title should match segment 1.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F4** (minor, segment 5): “쓰이고 있는가?” is in the plain register; “떨어질까요?” also departs from the specified 합니다 style.  
  Proposed fix: <b>독자의 질문: 비트코인은 실제로 돈으로 쓰이고 있습니까?</b> 이 연구는 그 질문에 답할 단서가 되는 한 가지 측면을 살펴봅니다. 사람들이 소액을 보낼 때, 그 금액은 비트코인으로 딱 떨어집니까, 아니면 달러로 딱 떨어집니까?
- **F5** (major, segment 6): “2025년과 2026년 현재까지” makes the time scope hard to parse. “100달러 미만 출력” should explicitly make the cutoff a value of the output.  
  Proposed fix: 2025년과 2026년(현재까지 집계분)에 단순 트랜잭션에서 가치가 100달러 미만인 출력을 보면, 달러로 딱 떨어지는 출력의 추정 비율(우연으로 예상되는 몫을 뺀 값)은 정확히 10,000 sats의 배수인 출력의 비율보다 높습니다.
- **F6** (minor, segment 6): “소액 금액” repeats the same idea and reads like a literal translation.  
  Proposed fix: <b>블록체인에서는 소액이 비트코인으로 딱 떨어지는 경우가 늘고 있다는 징후가 거의 보이지 않습니다.</b>
- **F7** (minor, segment 8): “한 문장으로 본 발견” reads as a literal calque rather than a heading introducing a one-sentence statement.  
  Proposed fix: 발견을 한 문장으로 요약하면
- **F8** (minor, segment 9): “주요 판정 단위” introduces the idea of an adjudication unit rather than saying that amounts are round at Bitcoin's main units.  
  Proposed fix: 그 금액은 이제 비트코인의 주요 단위로 딱 떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다.
- **F9** (minor, segment 13): “트랜잭션 형태와 달러 규모” leaves it unclear that size is the dollar value of the output.  
  Proposed fix: 출력은 트랜잭션 형태와 출력의 달러 환산 금액에 따라 나눕니다.
- **F10** (minor, segment 13): “2015년의 스팸 달들” is a machine-like rendering of the months affected by spam.  
  Proposed fix: 2015년에 스팸 활동이 있었던 달을 제외하거나 기간을 2016년부터 시작해도(둘 다 사전 등록됨)
- **F11** (critical, segment 19): “1,000 sats로 딱 떨어지는 비율” can be read as the share of outputs worth exactly 1,000 sats instead of the share at any exact multiple of 1,000 sats.  
  Proposed fix: 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F12** (minor, segment 19): “2층” denotes a physical floor and is inconsistent with “2부” in the navigation and other cross-references.  
  Proposed fix: (표는 2부 참고)
- **F13** (minor, segment 22): “딱 떨어지는 금액의 비율” obscures that the chart measures a share of outputs, not a share of monetary value.  
  Proposed fix: 단순 트랜잭션의 소액 출력(100달러 미만) 가운데 금액이 딱 떨어지는 출력의 비율, 연도별, 2014–2026년(2026년은 12월 9일까지)
- **F14** (minor, segment 24): “점선” can mean a dotted line; the chart key specifically says dashed.  
  Proposed fix: 주황색 파선은 1,000 sats의 배수도 셉니다.
- **F15** (minor, segment 26): “본 실행” is a literal calque of “main run” and does not clearly identify this as the main analysis.  
  Proposed fix: 출처: The Economic Node, 2026년 12월 10일에 실행한 주 분석. 2026년 데이터는 1월 1일부터 12월 9일까지의 일부 기간만 포함합니다.
- **F16** (minor, segment 27): “측정했나” uses the plain register.  
  Proposed fix: 측정한 항목
- **F17** (minor, segment 28): “깔끔하게 0.001 BTC를 보냅니다” makes “clean” describe the act of sending rather than the amount.  
  Proposed fix: 비트코인으로 계산하는 사람은 딱 떨어지는 금액인 0.001 BTC를 보냅니다.
- **F18** (major, segment 29): “지불이나 보낸 사람을 나타내는 표시가 아닙니다” does not clearly convey that shape identifies neither whether there was a payment nor who sent it.  
  Proposed fix: 형태는 구조에 따른 분류일 뿐, 트랜잭션에 지불이 있었는지 또는 누가 보냈는지를 나타내지 않습니다.
- **F19** (minor, segment 32): “진한 주황색” identifies the bar by darkness, while the source identifies it by its solid fill.  
  Proposed fix: 속을 주황색으로 채운 막대는 정확히 10,000 sats의 배수인 출력의 비율을 나타내며, 옅은 막대는 1,000 sats의 배수도 셉니다.
- **F20** (critical, segment 32): “큰 금액일수록 통과하기 쉽다” implies a progressively easier test as amounts rise. The source only says the test is easier to pass for large amounts.  
  Proposed fix: 큰 금액은 이 검정을 통과하기가 더 쉽기 때문입니다(
- **F21** (minor, segment 34): “본 실행” is a calque of “main run,” and “154.5백만 개” reads like a machine-assembled quantity in prose.  
  Proposed fix: 출처: The Economic Node, 주 분석 결과. 2025년 한 해 전체; 단순 트랜잭션의 출력 수는 백만 개 단위로 154.5입니다.
- **F22** (minor, segment 36): “이 교훈은 이 연구를 넘어섭니다” and “실제적이지만 취약한 증거” are literal calques that obscure the point about real evidence that is not robust.  
  Proposed fix: 이 점은 이 연구에만 해당하지 않습니다. 사람들이 어떤 통화로 계산하는지에 관한 증거가 체인에 실제로 있지만, 그 증거는 견고하지 않습니다. 대표 수치 하나만으로는 답이 정의에 얼마나 좌우되는지가 가려질 수 있습니다.
- **F23** (major, segment 38): “집계한 금액보다 많습니다” can sound like a comparison of monetary amounts rather than counts of outputs.  
  Proposed fix: 이제 달러로 딱 떨어지는 출력이 비트코인 쪽의 주요 기준을 충족하는 출력보다 많습니다.
- **F24** (minor, segment 41): “이 간격은 소액 지불에서 차지하는 비중이 커졌습니다” has a malformed topic construction.  
  Proposed fix: 가격이 오르면서 소액 지불에서 이 간격이 차지하는 비중이 커졌습니다.
- **F25** (major, segment 42): “놓치는 달러로 딱 떨어지는 금액이 적은” makes it hard to tell what is missed and why. “그것이 불가능하며, 다음 스캔에서 수행합니다” leaves the planned test vague.  
  Proposed fix: <b>둘을 구별할 방법:</b> 탐지 문제를 살펴보려면 가격 변동이 작은 날에 비교를 반복합니다. 그런 날에는 달러로 딱 떨어지는 금액을 덜 놓치지만, 전혀 놓치지 않는 것은 아닙니다. 우리는 이 점검을 데이터를 보기 전에 정했습니다. sats 간격 문제를 살펴보려면 금액 규모에 맞춰 판정 기준을 조정하는 비트코인 검정이 필요합니다. 이 데이터로는 그런 검정을 할 수 없지만, 다음 스캔에서는 이 검정을 실시합니다.
- **F26** (minor, segment 43): “평온한 날의 1.9%보다 변동이 큰 날의 2.8%로 다소 높았으므로” combines incompatible comparison constructions and makes the reference of the two percentages hard to follow.  
  Proposed fix: 비트코인 비율도 평온한 날에는 1.9%, 변동이 큰 날에는 2.8%로 변동이 큰 날에 다소 높았습니다. 따라서 두 부류의 날은 탐지 정도뿐 아니라 활동 구성도 다릅니다.
- **F27** (minor, segment 45): “의미하나” uses the plain register.  
  Proposed fix: 이 결과가 뜻하는 것
- **F28** (minor, segment 46): “물건의 가격” narrows “price things in” to physical goods. “우리가 말할 수 있는 최대치는” is a literal calque of the limit on the claim.  
  Proposed fix: 먼저 사람들이 그 돈으로 저축하고, 다음으로 그 돈을 써서 지출하며, 그 뒤에야 그 돈을 단위로 가격을 매긴다는 것입니다. … 이 지표 하나로 말할 수 있는 것은 온체인 소액 출력에서 비트코인으로 딱 떨어지는 금액이 늘고 있다는 징후가 보이지 않는다는 데까지입니다.
- **F29** (major, segment 47): “이것이 입증하는 것과 입증하지 못하는 것” suggests a proof, whereas the section distinguishes what the research establishes from what it merely supports as an interpretation.  
  Proposed fix: <b>이 연구로 확인할 수 있는 것과 확인할 수 없는 것.</b>
- **F30** (major, segment 50): “수수료가 오르자” frames the possible move as a response to rising fees; “as fees rose” gives the timing without establishing that causal link. “그 자금을 넣거나” is also unclear about what the funding transactions do.  
  Proposed fix: 라이트닝을 통한 지불이나 수탁 계좌 안에서 이루어지는 지불은 체인에서 하나하나 보이지 않으며, 자금을 공급하거나 정산하는 트랜잭션만 보입니다. 수수료가 오르는 동안 sats로 계산하는 사람들이 소액 지불을 그쪽으로 옮겼을 수 있으며, 그랬다면 온체인에서 비트코인으로 딱 떨어지는 금액의 비율은 낮아졌을 것입니다.
- **F31** (major, segment 51): “반드시 50달러라는 가격은 아닙니다” leaves the negation awkwardly scoped. The two alternatives are explanations for the amount other than a price.  
  Proposed fix: 딱 떨어지는 50달러는 50달러로 정해진 가격이 아니라, 누군가가 50달러어치 비트코인을 샀거나 지갑에 금액을 달러로 입력한 결과일 수 있습니다.
- **F32** (minor, segment 53): “앞서기 시작했나?” uses the plain register.  
  Proposed fix: <b>달러는 언제 앞서기 시작했습니까?</b>
- **F33** (critical, segment 54): “시기는 토큰 프로토콜과 맞아떨어지지만” sounds more conclusive than the source's compatibility claim. “그것을 식별할 수 없습니다” does not make clear what the data cannot identify.  
  Proposed fix: 급증 시점은 토큰 프로토콜이 영향을 미쳤을 가능성과 부합하지만, 이 데이터로는 어떤 출력이 토큰 프로토콜과 관련되는지 식별할 수 없습니다.
- **F34** (minor, segment 56): “새롭게 알게 된 점” says what was newly learned, not how the authors' understanding changed.  
  Proposed fix: 이해가 어떻게 달라졌는지와 다음 단계
- **F35** (major, segment 57): “직접 비교한 연구를 찾지 못했습니다” narrows “we found no direct comparison” to a search for studies. “반하는 방향을 가리켰습니다” is a literal calque.  
  Proposed fix: 이는 비트코인이 계산 단위로 자리 잡고 있다는 해석에 반하는 정황이었습니다. … 같은 출력을 대상으로 규모별로 비트코인의 전체 역사에 걸쳐 달러 기준과 비트코인 기준을 직접 비교한 사례는 찾지 못했습니다.
- **F36** (major, segment 58): “비트코인으로 딱 떨어지는 주요 비율” makes “main” describe the ratio rather than the criterion. “마지막 단계는 양쪽에서 왔습니다” does not identify what both sides contributed to.  
  Proposed fix: <b>현재:</b> 온체인 소액 출력에서 달러로 딱 떨어지는 순비율은 비트코인 쪽의 주요 기준에 따른 비율보다 높다고 말할 수 있습니다. 십 년 동안 격차 변화의 대부분은 비트코인으로 딱 떨어지는 금액이 드물어진 데서 왔으며, 2024–25년의 마지막 격차 변화에는 양쪽 비율의 변화가 모두 영향을 미쳤습니다.
- **F37** (minor, segment 58): “2015년의 스팸 달들” and “열려 있는 문제입니다” are literal constructions that obscure the exclusion and the remaining uncertainty.  
  Proposed fix: 이 하락은 2015년에 스팸 활동이 있었던 달을 제외하거나 비교를 2016년부터 시작해도 유지됩니다. 대액 출력은 달러보다 비트코인으로 딱 떨어지는 경우가 훨씬 많지만, 이 차이 중 어느 정도가 지표 자체에서 비롯되는지는 아직 알 수 없습니다.
- **F38** (major, segment 62): “비트코인 끝자리 검정” suggests a test of trailing digits rather than a roundness test whose criterion scales with the amount. “이야기를 할까요” is a literal rendering here.  
  Proposed fix: 금액 규모에 맞춰 판정 기준을 조정하는 비트코인 검정에서도 같은 결과가 나옵니까?
- **F39** (major, segment 63): “정기 지불은 달러로 고정될까요” can sound like a question about fixing the payment currency rather than about whether recurring payment amounts stay constant in that currency.  
  Proposed fix: 반복되는 지불의 금액은 달러 기준으로 일정하게 유지됩니까, 아니면 sats 기준으로 일정하게 유지됩니까?
- **F40** (minor, segment 64): “여러분에게 주는 의미” reads as a literal calque.  
  Proposed fix: 이 결과가 독자에게 뜻하는 것
- **F41** (critical, segment 65): “십 년 전보다 더 적습니다” can be read as a decline in the absolute number rather than in frequency. “비트코인 자신의 원장” and “온체인 소액 금액” are machine-like constructions.  
  Proposed fix: 비트코인이 일상에서 쓰이는 돈이 되어 사람들이 비트코인으로 가격을 매긴다는 말을 듣는다면, 비트코인 원장 자체는 그 주장을 뒷받침하지 않습니다. 온체인에서 소액이 비트코인으로 딱 떨어지는 경우는 드물며, 그 빈도는 십 년 전보다 더 낮습니다.
- **F42** (minor, segment 66): “자주 묻는” adds a claim that these questions are frequently asked.  
  Proposed fix: 질문
- **F43** (minor, segment 67): “쓰이는가?” uses the plain register.  
  Proposed fix: 비트코인은 계산 단위로 쓰입니까?
- **F44** (critical, segment 68): “비트코인으로 딱 떨어지는 금액은 5.6%” attaches the percentage to the amount itself rather than to the share of outputs.  
  Proposed fix: 1,000 sats의 배수까지 세면 비트코인으로 딱 떨어지는 출력의 비율은 5.6%로, 2015–19년의 약 21%보다 낮습니다.
- **F45** (minor, segment 69): “어떻게 아는가?” uses the plain register.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지 어떻게 알 수 있습니까?
- **F46** (critical, segment 70): “출력을, … 수를 뺀 뒤 달러로 딱 떨어진다고 셉니다” blurs the distinction between classifying an individual output and subtracting an expected count from the aggregate.  
  Proposed fix: 그날 종가 기준으로 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]의 1% 이내에 있는 출력의 수에서, 우연히 그 범위에 들어올 것으로 예상되는 출력의 수를 뺍니다. 이렇게 달러로 딱 떨어지는 출력의 수를 추정합니다.
- **F47** (minor, segment 71): “보고하는가?” uses the plain register.  
  Proposed fix: 왜 비트코인 기준을 두 가지로 보고합니까?
- **F48** (minor, segment 73): “식별하는가?” uses the plain register.  
  Proposed fix: 돈을 보낸 사람을 식별합니까?
- **F49** (minor, segment 75): “보이는가?” uses the plain register.  
  Proposed fix: 대액 출력은 왜 다르게 보입니까?
- **F50** (minor, segment 76): “어느 방향으로든 가격 책정의 증거로 읽지 않습니다” is a literal calque that leaves the contrast unclear.  
  Proposed fix: 그래서 이 결과를 달러로든 비트코인으로든 가격이 매겨진다는 증거로 해석하지 않습니다.
- **F51** (minor, segment 77): “바뀌는가?” uses the plain register.  
  Proposed fix: 이 수치는 바뀝니까?
- **F52** (critical, segment 78): “데이터로 미리 고정한 코드” can imply that the data were used to fix the code. “재평가가 필요하면” adds a condition to the disclosure about the weekly check, and the translation omits what is compared with newer blocks.  
  Proposed fix: 아니요. 발표된 수치는 미리 고정한 코드를 한 차례 실행해 얻었으며, 사용한 데이터는 2026년 12월 9일까지입니다. 주간 점검에서는 이 수치를 더 최근 블록과 비교하고 이 연구를 재평가 대상으로 표시합니다. 변경이 있으면 원본을 보존한 채 날짜를 붙인 새 버전으로 발표합니다.
- **F53** (minor, segment 82): “우리의 작업 방식이 처음이신가요?” is a literal construction and uses 해요 rather than 합니다 style.  
  Proposed fix: <b>저희의 연구 방식을 처음 접하십니까?</b>
- **F54** (major, segment 83): “각 발견을 어떻게 검정하고, 다시 실행하고” makes a finding itself sound like the thing that is executed again.  
  Proposed fix: <a href="/methods/">우리의 연구 방법: 각 발견을 검정하고, 그 검정을 다시 실행하며, 발견을 검토하는 방법.</a>
- **F55** (minor, segment 86): “발견 하나씩 이해합니다” is a calque. “다른 채널” drops “our,” and “받아 보십시오” changes an availability statement into an imperative.  
  Proposed fix: 발견을 하나씩 살피며 비트코인 경제를 이해합니다. 새 연구는 이메일이나 <a href="/feed.xml">RSS</a> 및 <a href="/subscribe/">저희의 다른 채널</a>을 통해 받아 볼 수 있습니다.
- **F56** (major, segment 88): “있는 주에만 매주” makes the mailing frequency awkward to parse. “보내기 위해서만 우리를 대신해” puts the exclusivity on purpose but not clearly on Buttondown acting solely on the project's behalf.  
  Proposed fix: 새 발행물이 있는 주에만 이메일을 한 통 보내며, 정정이 있으면 별도로 알립니다. 광고가 없고, 클릭 한 번으로 구독을 해지할 수 있습니다. 이메일 주소는 절대 판매하지 않습니다. Buttondown은 오직 저희를 대신해 소식을 보내는 데에만 이메일 주소를 처리합니다.
- **F57** (minor, segment 89): “검증 방법” can imply validation rather than the account of how the work was checked.  
  Proposed fix: 선행 연구, 그리고 이 연구를 어떻게 점검했는지
- **F58** (major, segment 95): “두 번째 스캔의 결과” can be read as the test results rather than the scan's artefacts. “첫 번째 스캔이 예측을 시사했고” is a calque that obscures how the predictions were formed.  
  Proposed fix: 우리는 두 번째 스캔의 산출물을 열기 전에 예측을 기록하고 비트코인 블록체인에 타임스탬프를 찍었으며, 그 뒤 검정을 한 번만 실행했습니다. 첫 번째 스캔의 탐색적 결과는 이미 알려져 있었고, 프로토콜에 이를 밝혀 두었습니다. 첫 번째 스캔의 결과를 바탕으로 예측을 세웠고, 두 번째 스캔으로 그 예측을 검정했습니다.
- **F59** (critical, segment 96): “기술적 결과” normally means a technical result, not a descriptive result. This distinction matters because the decline at this level was not tested.  
  Proposed fix: 10,000 sats의 배수인 출력의 비율도 떨어졌습니다(관측된 변화를 기술한 것이며, 검정 결과는 아닙니다).
- **F60** (minor, segment 96): “확인된 것” departs from the fixed result label “확인됨,” and “스팸 기간” does not explicitly identify the excluded units as months.  
  Proposed fix: Use <b>확인됨:</b> and replace “2015년의 스팸 기간을 빼도” with “2015년에 스팸 활동이 있었던 달을 제외해도”.
- **F61** (major, segment 97): “비트코인 끝자리 맞춤” suggests active adjustment of the last digits rather than the observed share meeting the finer criterion. The negative result label should match the affirmative label.  
  Proposed fix: <b>확인되지 않음:</b> 1,000 sats 기준에서 달러가 앞선다는 예측입니다. 이 기준에서는 비트코인으로 딱 떨어지는 출력의 비율이 여전히 앞섭니다.
- **F62** (critical, segment 98): “더 세밀한 비트코인 검정은 유지되지 않을 때” sounds as though the test itself was not retained. It was the predicted dollar lead that did not hold at the finer level. “등급” also turns a label into a grade.  
  Proposed fix: 프로토콜의 결과표는 주요 기준에서 우위가 뒤바뀌고 감소도 확인되지만, 더 세밀한 비트코인 기준에서는 달러 우위가 확인되지 않을 때 이 명칭을 사용합니다.
- **F63** (critical, segment 99): “동률” asserts equal shares. “Tied” is defined in segment 173 as a statistical status that does not establish equality.  
  Proposed fix: 평온한 날에는 단순 트랜잭션 가운데 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F64** (major, segment 101): “추론은 통계적 점검으로 집계된 데이터를 넘어서고” can attach “통계적 점검으로” to how the data were counted, rather than to how the inference was checked.  
  Proposed fix: 추론은 통계적 점검을 거쳐 집계된 데이터가 직접 보여 주는 범위를 넘어서는 결론을 내리며
- **F65** (critical, segment 102): “2.0%는 10,000 sats로 딱 떨어졌습니다” can be read as outputs of exactly 10,000 sats, not exact multiples.  
  Proposed fix: 2.0%는 정확히 10,000 sats의 배수였습니다.
- **F66** (critical, segment 103): “1,000 sats까지 세면” can be read as an upper cutoff rather than use of the finer multiple. “끝자리 맞춤” suggests active rounding rather than a measured share.  
  Proposed fix: 1,000 sats의 배수까지 포함하면 같은 출력의 5.6%가 비트코인으로 딱 떨어집니다. 따라서 이 더 세밀한 기준에서도 비트코인으로 딱 떨어지는 출력의 비율이 앞섭니다.
- **F67** (critical, segment 104): “1,000 sats로 딱 떨어지는 소액 단순 출력” can be read as an exact amount and makes “simple” sound like a property of the output, not of the transaction.  
  Proposed fix: 단순 트랜잭션의 소액 출력 중 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F68** (minor, segment 105): “칠월~9월” mixes a spelled-out month with a numeric month, contrary to the Korean date format.  
  Proposed fix: 2015년 7월~9월의 스팸 기간
- **F69** (critical, segment 106): “10.9%는 10,000 sats로 딱 떨어졌고” can be read as an exact amount rather than an exact multiple.  
  Proposed fix: 2025년 단순 트랜잭션의 대액 출력(10,000달러 초과) 가운데 10.9%는 정확히 10,000 sats의 배수였고, 달러로 딱 떨어진 것은 0.4%였습니다.
- **F70** (critical, segment 107): “처음 앞서는 해” makes 2025 the first-ever lead despite the same sentence giving earlier leads. The English is compressed here; segments 53 and 221 make clear that the rule dates the start of the lasting lead. “동률” also wrongly implies equal shares.  
  Proposed fix: 모든 날 기준과 평온한 날 기준 모두에서 달러가 이후 매년 앞서기 시작한 해는 2025년입니다. 평온한 날에는 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F71** (major, segment 108): “끝자리 맞춤” suggests actively setting digits. The result compares the measured dollar share with the share at each exact-multiple criterion.  
  Proposed fix: 달러 기준 비율은 10,000 sats의 배수인 출력의 비율보다 높지만, 1,000 sats의 배수인 출력의 비율보다 높지는 않습니다.
- **F72** (major, segment 109): “금액을 달러로 정했다는 것과 부합합니다” can present the choice of currency as an established fact rather than an interpretation consistent with the observation.  
  Proposed fix: 이는 금액을 달러로 정했다는 해석과 부합합니다. 그러나 가격이 달러로 매겨졌다는 증거는 아닙니다.
- **F73** (major, segment 110): “비트코인 끝자리 맞춤” implies active rounding, while “수탁, 거래소, 재무 자금 이동” leaves it unclear that all three are possible types of movement.  
  Proposed fix: 대액 출력의 금액이 비트코인으로 딱 떨어지는 현상은 수탁·거래소·재무 관리와 관련된 자금 이동이라는 해석과 부합하지만, 가격 책정의 증거는 아닙니다. 데이터로는 이 세 가지를 구별할 수 없습니다.
- **F74** (minor, segment 121): “3–5% 떨어진 구간(폭이 약 두 배)” leaves open whether each band is twice as wide. The source's plural refers to the chance bands taken together.  
  Proposed fix: 보고하는 비율은 근접 구간의 비율에서 3–5% 떨어진 양쪽 구간의 비율을 합한 값의 절반을 뺀 것입니다. 두 구간을 합친 폭은 근접 구간의 약 두 배입니다.
- **F75** (critical, segment 125): “전체 집계 대상 출력으로 나눈 개수” says to divide by the outputs, not by the number of outputs, leaving the denominator imprecise.  
  Proposed fix: 해당 개수를 같은 형태·규모·연도에 속하는 전체 집계 대상 출력의 개수로 나눈 값
- **F76** (minor, segment 126): “비교할 수 있는가?” uses the plain register. The cross-reference in segment 32 should use the same heading.  
  Proposed fix: 두 지표를 비교할 수 있습니까?
- **F77** (critical, segment 128): “규모별 패턴과 감소의 일부” can give “part” scope over the decline alone. The source limits the possible mechanical explanation to part of each.  
  Proposed fix: 규모별 패턴과 감소에는 각각 행동 변화가 아닌 이 검정 방식의 영향이 일부 있을 수 있습니다.
- **F78** (major, segment 128): “격자에 미치지 못할 만큼 작은 소액 출력” obscures the precise size exclusion. “크기가 조정되는 검정” can mean the size of the test rather than its rounding criterion.  
  Proposed fix: 얼마나 그런지는 이 데이터로 알 수 없습니다. 10,000 sats 미만이어서 이 검정을 통과할 수 없는 소액 출력의 비율은 동결된 표에 없기 때문입니다. 다음 스캔에서는 금액 규모에 맞춰 판정 기준을 조정하는 검정을 두 통화 모두에 적용할 계획입니다.
- **F79** (minor, segment 129): “평온한 날로 검정함” is a literal construction; the check uses data from calm days.  
  Proposed fix: (평온한 날의 자료로 검정했습니다)
- **F80** (minor, segment 130): “수수료 압력” is a calque, and “그 금액이 가격이 아니어도” states a condition instead of clearly saying that these outputs can arise without pricing.  
  Proposed fix: 수수료 부담과 라이트닝 때문에 sats로 계산하는 사용자들이 체인 밖으로 옮겨 갔을 수 있습니다. 법정화폐로 금액을 입력하는 지갑과 "X달러어치 구매"식 출금은 가격 책정 없이도 달러로 딱 떨어지는 출력을 만듭니다.
- **F81** (critical, segment 131): “10,000 sats에서 0.01%, 1,000 sats에서 0.1%를 뺌” can read as subtracting from the sat amounts or reducing rates by relative percentages. The deductions are chance shares subtracted from the corresponding measured shares.  
  Proposed fix: (10,000 sats 기준 비율에서는 0.01%, 1,000 sats 기준 비율에서는 0.1%를 각각 우연으로 예상되는 몫으로 빼는 방식)
- **F82** (minor, segment 133): “얼마나 되는가?” uses the plain register.  
  Proposed fix: 불확실성은 얼마나 큽니까?
- **F83** (major, segment 134): “가격 출처와 그 시점” can refer to the timing of the source rather than the price observation. “어떤 검정이나 순서도 바뀌지 않습니다” obscures that the correction changes neither test outcomes nor the ordering of the measures.  
  Proposed fix: <b>측정:</b> 가격 데이터의 출처와 가격을 관측한 시점, 그리고 우연 보정. … 정확한 비율을 적용하면 각 연도의 달러 비율이 약 0.1퍼센트포인트 낮아지지만(2025년: 3.94%에서 3.82%로) 검정 결과나 지표 간 우열은 바뀌지 않습니다.
- **F84** (minor, segment 135): “출력 가중 계열” is an opaque calque for a time series weighted by outputs.  
  Proposed fix: 반복되는 자동화 활동이 출력 수로 가중한 시계열을 지배할 수 있고
- **F85** (minor, segment 141): “2026(십이월 9일까지)” departs from the specified Korean date format.  
  Proposed fix: 2026년(12월 9일까지)
- **F86** (critical, segment 142): “보기 전에 무엇을 검정했나” makes it sound as though the tests were run before the authors looked, rather than that the tests were set in advance. It also uses the plain register.  
  Proposed fix: 결과를 보기 전에 정한 검정
- **F87** (minor, segment 143): “12월 9일 의사결정 기록” can make the date describe the log rather than when the hash was entered.  
  Proposed fix: 는 12월 9일에 의사결정 기록에 남겼으며 실행 기록에도 남겼습니다.
- **F88** (minor, segment 148): “첫 번째 스캔의 개수” does not say what was counted, and the full sentence uses the plain register.  
  Proposed fix: 두 번째 스캔은 첫 번째 스캔의 집계 수치를 정확히 재현합니다.
- **F89** (minor, segment 151): The prediction ending “높다” uses the plain register.  
  Proposed fix: 단순 트랜잭션의 소액 출력: 2025년과 2026년에 달러 비율이 10,000 sats의 배수인 출력의 비율보다 높습니다.
- **F90** (major, segment 154): “같은 검정” can imply that T2 is simply repeated. What carries over is the prediction of a dollar lead, with the finer bitcoin criterion substituted.  
  Proposed fix: 같은 예측을 적용하되, 비트코인 쪽은 1,000 sats 기준
- **F91** (minor, segment 157): “배치 형태 대 단순 트랜잭션” pairs a shape label with a transaction type and leaves the objects of comparison awkwardly implicit.  
  Proposed fix: 배치 형태 트랜잭션과 단순 트랜잭션의 소액 출력 비교(결과만 보고하며 통과 여부는 판정하지 않음)
- **F92** (minor, segment 160): The prediction ending “낮다” uses the plain register.  
  Proposed fix: 1,000 sats의 배수인 출력의 비율은 2015–19년보다 2022–26년에 낮습니다.
- **F93** (minor, segment 163): “도박·스팸 달들” is a machine-like calque, and “유지된다” uses the plain register.  
  Proposed fix: 2015년에 도박과 스팸 활동이 있었던 달을 제외해도, 2016년부터 비교를 시작해도 T5의 결과가 유지됩니다.
- **F94** (minor, segment 166): The prediction ending “앞선다” uses the plain register.  
  Proposed fix: 단순 트랜잭션의 대액 출력: 비트코인이 달러보다 앞섭니다.
- **F95** (minor, segment 169): The prediction ending “유지된다” uses the plain register.  
  Proposed fix: 교차 연도는 평온한 날(하루 변동폭 약 3% 이내)만으로 비교해도 같습니다.
- **F96** (minor, segment 172): “설명할 수 있는가?” uses the plain register.  
  Proposed fix: 변동성으로 교차를 설명할 수 있습니까?
- **F97** (critical, segment 173): “0.8–1.25 범위를 벗어난 연도” omits that it is the ratio in the last column, not the year, that is tested against the range.  
  Proposed fix: 이 비율이 0.8–1.25 범위를 벗어나는 해가 전체의 3분의 1을 넘으면 수정안의 구성 경고가 발동합니다. 이 범위를 벗어나는 해는 없습니다.
- **F98** (minor, segment 217): “2026(십이월 8일까지)” departs from the specified Korean date format.  
  Proposed fix: 2026년(12월 8일까지)
- **F99** (minor, segment 221): “그해부터 이후 모든 해에 … 첫해” is a redundant calque, and “날 수가 너무 적어” obscures that the very-calm subset contains too few days.  
  Proposed fix: 동결된 규칙에 따르면, 달러가 그해부터 매년 앞서기 시작한 해는 평온한 날 기준과 모든 날 기준에서 모두 2025년입니다(수정안의 분류 C1). 매우 평온한 날(변동폭 2% 이내)만으로 비교해도 2025년입니다. 이 기준에 해당하는 날이 2021년에는 너무 적어 우열을 판단할 수 없었고, 2023년에는 달러가 앞섭니다.
- **F100** (major, segment 222): “평온한 날의 연도는” loses the reference to the crossover, and “초기 날들 … 데이터가 적고” can imply missing records rather than sparse trading.  
  Proposed fix: 교차 연도는 모든 날을 대상으로 할 때는 점추정치로, 평온한 날만 대상으로 할 때는 부트스트랩 판정으로 정합니다. … <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> 자료의 가장 이른 시기(2013년 10월)에는 거래가 드물었으며, 거래가 한 건뿐인 날도 평온한 날로 셉니다.
- **F101** (minor, segment 223): “민감한가?” uses the plain register.  
  Proposed fix: 이 감소는 분석 조건에 얼마나 민감합니까?
- **F102** (minor, segment 231): “칠월~9월” mixes a spelled-out month with a numeric month.  
  Proposed fix: 초기 기간에서 2015년 7월~9월을 제외(2015년 플러드 공격)
- **F103** (minor, segment 232): “늦은 시작” can mean a delayed start rather than a comparison with a later starting date.  
  Proposed fix: A1, 비교 시작 시점을 늦춤
- **F104** (minor, segment 233): “주사위 도박과 스팸의 해들” is a literal calque.  
  Proposed fix: 주사위 도박과 스팸 활동이 있었던 시기가 지난 뒤인 2016년부터 초기 기간을 집계
- **F105** (minor, segment 235): “60.0백만 개” and “최근 분모” read like machine-assembled terms. The latter means the denominators for the recent period.  
  Proposed fix: 2022년 수준(출력 수는 백만 개 단위로 연간 60.0이며, 2026년에는 집계 기간 343일에 비례해 조정) … 이 때문에 최근 기간의 분모가 작아져 해당 기간의 비율이 높아집니다.
- **F106** (major, segment 237): “출력이 빠져나갔을 가능성” only implies some departures. “Emptied the simple group” describes a possible substantial depletion, not merely the presence of departures.  
  Proposed fix: 거래소가 배치 트랜잭션으로 전환하면서 단순 트랜잭션 집단의 출력이 대거 줄었을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F107** (major, segment 238): “10,000 sats에서도” attaches “also” to the threshold and can suggest another threshold also shows the lead. The additional result is that the lead persists when shapes are pooled.  
  Proposed fix: 이렇게 여러 형태를 합쳐도 10,000 sats 기준에서는 2025년(3.66% 대 2.34%)과 2026년(2.63% 대 1.65%)에 달러가 앞섭니다.
- **F108** (minor, segment 239): “점검했나” uses the plain register.  
  Proposed fix: 실행 후 점검한 사항
- **F109** (major, segment 240): “딱 떨어지는 달러 가격 근처의 이중 집계” can refer to outputs near round dollar amounts. The limitation concerns double counting when the bitcoin price itself is near a round dollar level.  
  Proposed fix: 비트코인 가격이 달러로 딱 떨어지는 수준에 가까울 때의 이중 집계
- **F110** (critical, segment 242): “정수 BTC 금액은 … 10%에서 … 0.6%로 떨어졌습니다” makes the amount, rather than the share of outputs, the thing that fell.  
  Proposed fix: 정수 BTC 금액으로 적힌 출력의 비율은 2012년 약 10%에서 2019년 이후 약 0.6%로 떨어졌습니다.
- **F111** (major, segment 242): “약 1.28십억 개의 영이 아닌 출력” is hard to parse, and “탓으로 보았고” weakens “traced … to” into an opinion about the causes.  
  Proposed fix: 블록 613,999까지 금액이 0이 아닌 출력(십억 개 단위로 약 1.28)의 소수점 정밀도를 집계했습니다. … 초기 이상치의 원인을 코인베이스 보상, 주사위 도박, 2015년 7월의 플러드 공격에서 찾았고
- **F112** (minor, segment 243): “187백만 건” is awkward in prose, “금액이 이미 달러” can imply the stablecoin transfers are transfers of dollars themselves, and “수준을 … 맞대어” is an opaque calque.  
  Proposed fix: 전송은 백만 건 단위로 약 187이었으며, 평균 23.7%가 정수 달러 금액이었습니다. … 그 논문은 비트코인을 다루지 않으며, 금액이 처음부터 달러 단위로 표시되므로 환율이 개입하지 않습니다. 그 논문의 지표도 정확히 정수 달러인 금액만 세므로 우리 지표와 다르며, 두 연구의 비율을 직접 비교할 수 없습니다.
- **F113** (minor, segment 249): “검증 방법” can imply validation rather than an audit trail of checks, as in segment 89.  
  Proposed fix: 감사 기록: 이 연구를 어떻게 점검했는지
- **F114** (minor, segment 250): “검토 폴더” translates the folder name “reviews,” making it harder to identify the named location.  
  Proposed fix: 모든 발견과 우리의 답변은 reviews 폴더에 있습니다.
- **F115** (major, segment 253): “비트코인으로” describes Bitcoin as the means used, but the source specifies where the timestamps were recorded.  
  Proposed fix: 확인 프로토콜과 수정안의 타임스탬프를 비트코인 블록체인에 찍음
- **F116** (minor, segment 257): “교차 연도의 평온한 날 점검” leaves the modifier relationship unclear. The check recalculates the crossover using calm days.  
  Proposed fix: 평온한 날 기준 교차 연도 점검
- **F117** (minor, segment 267): “이의 제기 및 편집” treats “challenger” as an activity. The English label is compressed, but “challenger” reads as a role.  
  Proposed fix: 외부 AI 검토, 2차(이의 제기 역할 및 편집)
- **F118** (minor, segment 273): “연구 자료” drops “study's,” making the link less specifically identify this study's materials.  
  Proposed fix: 아래 항목은 모두 이 사이트에서 제공하는 <a href="/research/does-anyone-price-in-bitcoin/materials/">이 연구의 자료</a>에 있습니다.
- **F119** (minor, segment 280): “공유 정의” is a calque; the source describes definitions used across studies and says the page lists every study that uses them.  
  Proposed fix: 여러 연구에 공통으로 쓰이는 정의입니다. 각 정의와 그 정의를 사용하는 모든 연구는 <a href="/methods/measures/">지표 페이지</a>에 함께 실려 있습니다.
- **F120** (minor, segment 287): “그 이유, 결론에 영향을 주는지와 함께” is malformed and makes the two pieces of revision metadata hard to read.  
  Proposed fix: 발행 후 이 연구의 모든 변경 사항을 기록하고, 변경 이유와 결론에 영향이 있는지도 함께 밝힙니다.
- **F121** (major, segment 299): “2층과 3층” is inconsistent with the navigation's “2부” and “3부.” “언급한 모든 출처” is broader than “every named source,” and “링크 공개” implies making links public rather than checking that they can be opened or accessed.  
  Proposed fix: 과정의 세부 사항은 2부와 3부로 옮겼으며, 이름을 밝힌 모든 출처에 링크를 달고 … <span class="muted">이유: 가독성과 링크 접근성을 확인하기 위해 창립자가 발행된 페이지를 검토함.</span>

## Could not verify

- The rendered chart fills and line patterns, the live link destinations, and the official titles of internal pages whose titles are not given in the excerpts.
- The underlying code, data, protocol and proof files, logs, review folders, and archive copies were not supplied. Their existence and contents were not independently checked.
