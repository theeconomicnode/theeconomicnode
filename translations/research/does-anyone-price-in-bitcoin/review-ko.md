# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `2b0e4928f3214e55e010bc69525863aee9ac0d62a5c2ac37b81410d17422e5c5`; 34113 tokens in, 18892 out; about $0.13.

## Verdict

Only after the fixes below. The Korean needs to distinguish exact-multiple tests from exact amounts, preserve the statistical meaning of “tied,” and clarify the difference between the first observed dollar lead and the start of a lasting lead. It also needs the terminology, disclosure, and register fixes listed below.

## Findings

- **F1** (minor, segment 1): “있는가?” uses the plain interrogative rather than the specified polite register.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있나요?
- **F2** (minor, segment 2): “소액 비트코인 금액” is an awkward stack of nouns, and “딱 떨어질까?” switches out of the polite register.  
  Proposed fix: 소액의 비트코인은 이제 달러로 딱 떨어지나요, 아니면 비트코인으로 딱 떨어지나요? 데이터를 열기 전에 예측을 동결하고, 2010년부터의 모든 블록을 사용해 검정했습니다.
- **F3** (minor, segment 4): “있는가?” uses the plain interrogative rather than the specified polite register.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있나요?
- **F4** (minor, segment 5): “쓰이고 있는가?” switches out of the polite register in the reader-facing question.  
  Proposed fix: <b>독자의 질문: 비트코인은 실제로 돈으로 쓰이고 있나요?</b>
- **F5** (critical, segment 6): “점점 더 비트코인으로 딱 떨어지고” can describe amounts becoming rounder rather than more amounts meeting the test. “2025년과 2026년 현재까지” also leaves the scope of the partial-year qualification unclear.  
  Proposed fix: <b>블록체인에서는 소액이 비트코인으로 딱 떨어지는 경우가 늘고 있다는 징후가 거의 보이지 않습니다.</b> 단순 트랜잭션에서 가치가 100달러 미만인 출력을 보면, 2025년과 2026년의 현재까지 집계분에서 달러로 딱 떨어지는 출력의 추정 비율(우연에 의한 몫을 뺀 값)은 정확히 10,000 sats의 배수인 출력의 비율보다 높습니다.
- **F6** (minor, segment 9): “비트코인 쪽의 주요 판정 단위로 딱 떨어지기보다” obscures the comparison with amounts that are multiples of the main bitcoin units.  
  Proposed fix: 그 금액은 이제 비트코인 쪽의 주요 기준 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 더 많습니다.
- **F7** (minor, segment 13): “달러 규모” does not clearly name the output’s dollar value, and “스팸 달들” is a literal calque.  
  Proposed fix: 출력은 트랜잭션 형태와 달러 환산 금액에 따라 나눕니다. / 2015년 중 스팸 활동이 있었던 해당 월을 제외하거나 기간을 2016년부터 시작해도(두 점검 모두 사전 등록됨), 토큰 출력에 대한 탐색적 분모 민감도 분석에서도 감소는 유지됩니다.
- **F8** (minor, segment 18): “1,000 sats의 배수까지 세면” can sound like counting up to a cutoff rather than using a finer increment.  
  Proposed fix: 기준을 1,000 sats의 배수로 세분하면 5.6%가 비트코인으로 딱 떨어졌습니다.
- **F9** (critical, segment 19): “1,000 sats로 딱 떨어지는 비율” can be read as the share of outputs worth exactly 1,000 sats. “표는 2층” also conflicts with the section label “2부.”  
  Proposed fix: 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다. 이 감소는 미리 정한 두 가지 점검과 추가 민감도 점검 한 가지에서 모두 유지됩니다(2부의 표 참고).
- **F10** (minor, segment 24): “점선” does not specifically identify a dashed line. In “2023년의 비트코인 쪽은 … 그 흔한 기본값,” neither the measure that may be inflated nor the output whose default is 10,000 sats is clearly named.  
  Proposed fix: 주황색 파선은 1,000 sats의 배수도 셉니다. / 2023년에는 <dfn>인스크립션</dfn> 출력(비트코인에 기록된 데이터, 예를 들어 이미지를 담은 소액 코인) 때문에 비트코인 쪽 비율이 높게 나왔을 수 있습니다. 이런 출력에는 정확히 10,000 sats가 기본값으로 흔히 쓰입니다.
- **F11** (minor, segment 26): “2026년 12월 10일 본 실행” reads like a literal rendering of “main run.” The dates are present, but the source also explicitly labels 2026 as partial.  
  Proposed fix: 출처: The Economic Node, 2026년 12월 10일에 실행한 주 분석. 2026년 데이터는 일부 기간(1월 1일부터 12월 9일까지)만 포함합니다.
- **F12** (minor, segment 27): “무엇을 측정했나” uses a plain interrogative as a section heading.  
  Proposed fix: 측정한 항목
- **F13** (minor, segment 28): “깔끔하게 0.001 BTC를 보냅니다” makes “clean” describe how the person sends rather than the amount. “BTC 처럼” also separates the particle from the unit.  
  Proposed fix: 달러로 계산하는 사람은 50달러를 보내고, 이는 체인에 0.00052381 BTC처럼 딱 떨어지지 않는 금액으로 나타납니다. 비트코인으로 계산하는 사람은 딱 떨어지는 금액인 0.001 BTC를 보냅니다.
- **F14** (minor, segment 29): “결제 대행사” changes the fixed term for “payment” in the compound “payment processor.”  
  Proposed fix: 배치는 어떤 거래소, 지불 처리업체, 수탁 서비스에서도 나올 수 있습니다.
- **F15** (minor, segment 32): “진한 주황색” identifies a darker shade rather than a solid fill. The cross-reference should also match the corrected heading in segment 132.  
  Proposed fix: 주황색으로 채운 막대는 정확히 10,000 sats의 배수인 출력의 비율이며, 옅은 막대는 1,000 sats의 배수도 셉니다. / 큰 금액일수록 통과하기 쉽기 때문입니다(“두 지표를 비교할 수 있나요?” 참고).
- **F16** (minor, segment 34): “본 실행” and “154.5백만 개” read like calques. State the scale separately without changing the digits or converting to 만 units.  
  Proposed fix: 출처: The Economic Node의 주 분석. 2025년 한 해 전체를 대상으로 했으며, 단순 트랜잭션의 출력 수는 백만 개 단위로 154.5입니다.
- **F17** (minor, segment 36): “실제적이지만” can mean practical rather than real, and “이 교훈은 이 연구를 넘어섭니다” is a literal calque.  
  Proposed fix: 이는 이 연구에만 해당하는 교훈이 아닙니다. 체인에는 사람들이 어떤 통화로 계산하는지에 관한 증거가 실제로 있지만, 그 근거는 취약합니다. 하나의 대표 수치는 답이 정의에 얼마나 좌우되는지를 가릴 수 있습니다.
- **F18** (major, segment 38): “집계한 금액보다 많습니다” can be read as a comparison of monetary amounts rather than how often outputs meet the two criteria.  
  Proposed fix: 온체인 소액 출력에서 비트코인으로 딱 떨어지는 금액은 드물어졌고, 이제 달러로 딱 떨어지는 출력의 비율이 비트코인 쪽의 주요 기준으로 집계한 비율보다 높습니다.
- **F19** (minor, segment 41): “이 간격은 소액 지불에서 차지하는 비중이” and “검정이 기계적으로” are literal constructions that obscure the mechanism.  
  Proposed fix: 가격이 오르면서 소액 지불에서 이 간격이 차지하는 비중이 커졌습니다. / 검정 방식 자체가 소액 출력에 더 엄격해진 것입니다.
- **F20** (minor, segment 42): “가격 움직임이 작아 놓치는 달러로 딱 떨어지는 금액이 적은” is difficult to parse: the items missed are amounts that are round in dollars.  
  Proposed fix: 탐지 문제를 살펴보려면 가격 변동이 작은 평온한 날만 대상으로 비교를 반복합니다. 그런 날에는 달러로 딱 떨어지는 금액을 놓치는 경우가 줄지만, 전혀 없는 것은 아닙니다.
- **F21** (minor, segment 45): “무엇을 의미하나” uses the plain interrogative as a section heading.  
  Proposed fix: 이 결과의 의미
- **F22** (minor, segment 46): “멩거” and “미제스” replace names for which the glossary does not give translations. “물건의 가격” also narrows the general price-setting stage to physical goods.  
  Proposed fix: Keep the existing links with the names <a href="https://mises.org/library/book/origins-money">Menger</a> and <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>. Use “그 뒤에야 가격을 매기는 단위가 된다는 것입니다.”
- **F23** (minor, segment 49): “어느 비율이든 움직일 수 있습니다” reads as if the change itself moves rather than affecting either reported share.  
  Proposed fix: 잔돈은 비트코인 집계에 들어갈 수도, 딱 떨어지는 달러 금액 근처에 들어갈 수도, 배경 구간에 들어갈 수도 있으므로 두 비율 중 어느 쪽에도 영향을 줄 수 있습니다.
- **F24** (minor, segment 53): “언제 앞서기 시작했나?” switches out of the polite register.  
  Proposed fix: <b>달러는 언제 앞서기 시작했나요?</b>
- **F25** (major, segment 54): “그것을 식별할 수 없습니다” can refer to the timing or protocols rather than to identifying token-related outputs. “소액 출력의 수 가운데 … 초과한 분이 모두 … 딱 떨어지지 않는다” also assigns the rounding property to a count rather than to the outputs comprising the excess.  
  Proposed fix: 급증 시점은 토큰 프로토콜의 활동 시기와 맞지만, 이 데이터로는 어떤 출력이 토큰 관련 출력인지 식별할 수 없습니다. 2022년의 출력 수를 넘어선 초과분에 해당하는 출력이 모두 비트코인으로 딱 떨어지지 않는다고 가정해도 감소는 유지됩니다.
- **F26** (minor, segment 56): “새롭게 알게 된 점” omits the contrast between previous and current understanding.  
  Proposed fix: 이해가 달라진 점과 다음 단계
- **F27** (minor, segment 57): “점점 더 세밀한 정밀도로” and “해석에 반하는 방향을 가리켰습니다” are calques. “비교한 연구” narrows the search claim from any direct comparison to a study.  
  Proposed fix: 비트코인 금액이 갈수록 더 정밀하게 기록된다는 점을 보여 주었으며, 이는 비트코인이 계산 단위로 자리 잡고 있다는 해석에 반하는 정황이었습니다. / 우리는 같은 출력에서 달러로 딱 떨어지는 금액과 비트코인으로 딱 떨어지는 금액을 규모별로, 비트코인의 전체 역사에 걸쳐 직접 비교한 사례를 찾지 못했습니다.
- **F28** (major, segment 58): “비트코인으로 딱 떨어지는 주요 비율” attaches “main” to the share rather than to the measure. “스팸 달들” and “그중 얼마가 … 열려 있는 문제” are literal calques.  
  Proposed fix: 온체인 소액 출력에서 달러로 딱 떨어지는 순비율은 비트코인 쪽의 주요 기준으로 집계한 비율보다 높다고 말할 수 있습니다. / 이 하락은 2015년 중 스팸 활동이 있었던 해당 월을 제외하거나 비교를 2016년부터 시작해도 유지됩니다. 대액 출력은 달러보다 비트코인으로 딱 떨어지는 경우가 훨씬 많지만, 이런 차이 중 얼마만큼이 지표 자체에서 비롯되는지는 아직 알 수 없습니다.
- **F29** (major, segment 62): “끝자리 검정” suggests a check of the last digit or digits rather than the proposed rounding test that scales with the amount.  
  Proposed fix: 금액에 따라 판정 기준을 조정해 비트코인으로 딱 떨어지는지를 검정해도 같은 결과가 나올까요?
- **F30** (major, segment 63): “정기 지불” can imply a fixed schedule, and “고정될까요” asks whether amounts will become fixed rather than which unit they stay fixed in across payments.  
  Proposed fix: 반복되는 지불의 금액은 달러 기준으로 일정하게 유지되나요, 아니면 sats 기준으로 일정하게 유지되나요?
- **F31** (major, segment 65): “십 년 전보다 더 적습니다” can refer to a lower count rather than a lower frequency. “비트코인 자신의 원장” is also a literal calque.  
  Proposed fix: 비트코인이 사람들이 가격을 매기는 데 쓰는 일상의 돈이 되었다는 말을 듣는다면, 비트코인 원장 자체는 그 주장을 뒷받침하지 않습니다. 온체인 소액이 비트코인으로 딱 떨어지는 경우는 드물고, 그 빈도는 십 년 전보다 낮습니다.
- **F32** (minor, segment 66): “자주 묻는” adds a claim that the questions are frequently asked.  
  Proposed fix: 질문
- **F33** (minor, segment 67): “쓰이는가?” switches out of the polite register.  
  Proposed fix: 비트코인은 계산 단위로 쓰이나요?
- **F34** (critical, segment 68): “금액은 5.6%에 이르지만” makes the percentage modify the amounts, not the share of outputs. “약 21%보다는 낮습니다” does not state the fall as directly as “down from.”  
  Proposed fix: 1,000 sats의 배수를 기준으로 하면 비트코인으로 딱 떨어지는 출력의 비율은 2015–19년 약 21%에서 2025년 5.6%로 낮아졌습니다.
- **F35** (minor, segment 69): “어떻게 아는가?” switches out of the polite register.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지 어떻게 알 수 있나요?
- **F36** (major, segment 70): “출력을, … 수를 뺀 뒤 달러로 딱 떨어진다고 셉니다” blurs the distinction between classifying an individual output and subtracting an expected count from the aggregate.  
  Proposed fix: 그날 종가 기준으로 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]의 1% 이내에 있는 출력을 셉니다. 이 집계에서 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 뺀 값을 달러로 딱 떨어지는 출력의 집계에 사용합니다.
- **F37** (minor, segment 71): “보고하는가?” switches out of the polite register.  
  Proposed fix: 왜 비트코인 기준을 두 가지로 보고하나요?
- **F38** (minor, segment 73): “식별하는가?” switches out of the polite register.  
  Proposed fix: 돈을 보낸 사람을 식별하나요?
- **F39** (major, segment 74): “금액과 날짜에 따라 집계” implies grouping outputs by both amount and date. The source says amounts and dates are counted across eligible outputs and only totals are published.  
  Proposed fix: 아니요. 집계 대상 출력의 금액과 날짜를 집계하고 합계만 공개합니다. 주소, 개인, 회사는 식별하지 않습니다.
- **F40** (minor, segment 75): “보이는가?” switches out of the polite register.  
  Proposed fix: 대액 출력은 왜 다르게 보이나요?
- **F41** (minor, segment 76): “어느 방향으로든 가격 책정의 증거로 읽지 않습니다” is a calque that leaves the two pricing alternatives unclear.  
  Proposed fix: 따라서 이 결과를 달러로든 비트코인으로든 가격을 매긴다는 증거로 해석하지 않습니다.
- **F42** (minor, segment 77): “바뀌는가?” switches out of the polite register.  
  Proposed fix: 이 수치는 바뀌나요?
- **F43** (major, segment 78): “재평가가 필요하면” adds a condition not stated in the English description of the weekly check.  
  Proposed fix: 매주 점검에서는 발표된 수치를 더 최근 블록의 수치와 비교하고, 이 연구를 재평가 대상으로 표시합니다.
- **F44** (major, segment 81): The citation lacks a bracketed Korean title. “거래 전체,” “소액 거래,” and “소액 결제” depart from the fixed terms for “transaction” and “payment.” The alternative explanation should read as a possibility, not as an observed move.  
  Proposed fix: <b>맥락 제공:</b> <a href="/research/why-bitcoin-fees-weigh-more-on-small-transactions/">Why Bitcoin fees are more on small transactions</a> [비트코인 수수료는 왜 소액 트랜잭션에서 더 큰 비중을 차지하나요?]. 같은 세 가지 달러 금액 구간을 개별 출력이 아니라 트랜잭션 전체에 적용했으며, 수수료가 차지하는 비중이 소액 트랜잭션에서 가장 크다는 사실을 발견했습니다. 이는 수수료가 오르면서 소액 지불이 체인 밖으로 옮겨갔을 가능성이라는 이 연구의 대안적 설명과 관련이 있지만, 그 이동 자체를 검정하지는 않습니다.
- **F45** (minor, segment 86): “각 발견을 … 다시 실행하고” reads as executing a finding rather than rerunning the test behind it.  
  Proposed fix: <a href="/methods/">우리의 연구 방법: 각 발견을 어떻게 검정하고, 검정을 다시 실행하며, 발견을 검토하는지 살펴봅니다.</a>
- **F46** (minor, segment 92): “발견 하나씩 이해합니다” is a calque, and “다른 채널” drops “our.”  
  Proposed fix: 발견을 하나씩 쌓아 가며 비트코인 경제를 이해합니다. 새 연구는 이메일이나 <a href="/feed.xml">RSS</a>와 <a href="/subscribe/">저희의 다른 채널</a>을 통해 받아 보실 수 있습니다.
- **F47** (major, segment 94): “소식을 보내기 위해서만 우리를 대신해” makes the sending purpose exclusive but does not clearly say that Buttondown processes the addresses solely on the publisher’s behalf.  
  Proposed fix: 이메일 주소는 절대 판매하지 않습니다. Buttondown은 오직 저희를 대신해 소식을 보내는 용도로만 이메일 주소를 처리합니다.
- **F48** (minor, segment 95): “검증 방법” reads as a general method rather than an account of how this study was checked.  
  Proposed fix: Replace “그리고 검증 방법” with “그리고 이 연구를 어떻게 점검했는지,” keeping the existing span tags.
- **F49** (minor, segment 101): “두 번째 스캔의 결과” does not preserve the distinction between scan artefacts and test results, and is inconsistent with “산출물” in segments 13 and 149. “스캔이 예측을 시사” is also a calque.  
  Proposed fix: 우리는 두 번째 스캔의 산출물을 열기 전에 예측을 기록하고 비트코인에 타임스탬프를 찍었으며, 그 뒤 검정을 한 번만 실행했습니다. / 첫 번째 스캔에서 예측의 실마리를 얻었고, 두 번째 스캔으로 그 예측을 검정했습니다.
- **F50** (critical, segment 102): “기술적 결과” can mean a technical result, not a descriptive one. “확인된 것” also departs from the fixed outcome label, and “스팸 기간” loses the reference to months.  
  Proposed fix: Use <b>확인됨:</b>, “2015년 중 스팸 활동이 있었던 해당 월을 제외해도,” and “10,000 sats 비율도 떨어졌습니다(관측된 변화를 기술한 것이며, 검정 결과는 아닙니다).”
- **F51** (major, segment 103): “비트코인 끝자리 맞춤” sounds like an act of adjusting digits rather than the measured frequency of round outputs.  
  Proposed fix: 그 기준에서는 비트코인으로 딱 떨어지는 출력의 비율이 여전히 더 높습니다.
- **F52** (major, segment 104): “검정은 유지되지 않을 때” suggests the test itself does not hold, rather than that the predicted dollar lead does not hold under the finer criterion. “등급” also suggests a ranking rather than an outcome label.  
  Proposed fix: <b>"더 좁은 범위"인 이유:</b> 프로토콜의 결과표는 주 기준에서 교차와 감소가 확인되지만 더 세밀한 비트코인 기준에서는 달러가 앞서지 않을 때 이 결과를 “더 좁은 범위”로 분류합니다.
- **F53** (critical, segment 105): “동률” implies equal shares, whereas “tied” is defined in segment 179 as an interval that includes zero.  
  Proposed fix: 평온한 날만 보면 단순 트랜잭션에서는 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F54** (minor, segment 107): “추론은 … 데이터를 넘어서고, 해석은 … 의미하는지 읽습니다” is a literal rendering that obscures what the two claim types do.  
  Proposed fix: 관찰은 체인에 나타난 것을 집계하고, 분류는 미리 정한 규칙에 따라 결과를 나눕니다. 추론은 통계적 점검을 바탕으로 집계된 데이터 너머의 결론을 도출하고, 해석은 그 패턴이 무엇을 뜻하는지 설명합니다.
- **F55** (critical, segment 108): “10,000 sats로 딱 떨어졌습니다” can be read as saying 2.0% were worth exactly 10,000 sats, not that they were exact multiples.  
  Proposed fix: 2025년 단순 트랜잭션의 소액 출력(100달러 미만) 가운데 달러로 딱 떨어지는 비율은 3.9%(우연에 의한 몫을 뺀 값)였고, 정확히 10,000 sats의 배수인 출력의 비율은 2.0%였습니다.
- **F56** (critical, segment 109): “1,000 sats까지 세면” can imply a maximum amount, and “끝자리 맞춤” suggests intentional digit adjustment.  
  Proposed fix: 기준을 1,000 sats의 배수로 세분하면 같은 출력 중 5.6%가 비트코인으로 딱 떨어지므로, 이 더 세밀한 기준에서는 비트코인 쪽 비율이 여전히 앞섭니다.
- **F57** (critical, segment 110): “1,000 sats로 딱 떨어지는 소액 단순 출력” can describe outputs worth exactly 1,000 sats and makes “simple” modify the outputs rather than their transactions.  
  Proposed fix: 단순 트랜잭션의 소액 출력 가운데 정확히 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F58** (minor, segment 111): “칠월~9월” mixes a spelled-out month with a numerical one, contrary to the date convention.  
  Proposed fix: 이 감소는 2015년 7월부터 9월까지의 스팸 기간을 제외해도, 비교를 2016년부터 시작해도 유지됩니다.
- **F59** (critical, segment 112): “10,000 sats로 딱 떨어졌고” can be read as an exact amount rather than an exact-multiple criterion.  
  Proposed fix: 2025년 단순 트랜잭션의 대액 출력(10,000달러 초과) 가운데 10.9%는 정확히 10,000 sats의 배수였고, 달러로 딱 떨어지는 비율은 0.4%였습니다.
- **F60** (critical, segment 113): “처음 앞서는 해” repeats the English ambiguity: a literal first lead in 2025 conflicts with the earlier leads reported in the same segment and elsewhere. Segments 53 and 227 define 2025 as the start of the lasting lead. “동률” also incorrectly implies equal shares.  
  Proposed fix: 모든 날을 포함한 분석과 평온한 날만 포함한 분석 모두에서 달러가 그해부터 줄곧 앞서는 첫해는 2025년입니다. 평온한 날만 보면 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F61** (major, segment 114): “끝자리 맞춤” suggests intentional adjustment and does not clearly name either exact-multiple comparison.  
  Proposed fix: 달러 쪽 비율은 10,000 sats의 배수인 출력의 비율보다 높지만, 1,000 sats의 배수인 출력의 비율보다 높지는 않습니다.
- **F62** (major, segment 116): “비트코인 끝자리 맞춤” suggests deliberate digit adjustment, while “수탁, 거래소, 재무 자금 이동” does not clearly describe three types of movement.  
  Proposed fix: 대액 출력이 비트코인으로 딱 떨어지는 양상은 수탁 서비스나 거래소에서의 자금 이동 또는 재무 목적의 자금 이동과 부합하지만, 가격 책정의 증거는 아닙니다. 이 데이터로는 이들 이동 유형을 구별할 수 없습니다.
- **F63** (major, segment 127): “구간(폭이 약 두 배)” does not say that the chance bands are about twice as wide in combination or that the comparison is with the near band.  
  Proposed fix: 보고하는 비율은 근접 구간의 비율에서 3–5% 떨어진 구간들의 비율을 합한 값의 절반을 뺀 것입니다. 이 구간들의 폭을 합하면 근접 구간 폭의 약 두 배입니다.
- **F64** (major, segment 131): “전체 집계 대상 출력으로 나눈” omits the denominator’s unit: the count of all eligible outputs in that group.  
  Proposed fix: 집계한 개수를 같은 트랜잭션 형태, 규모, 연도에 속하는 전체 집계 대상 출력의 개수로 나눈 값
- **F65** (minor, segment 132): “비교할 수 있는가?” switches out of the polite register.  
  Proposed fix: 두 지표를 비교할 수 있나요?
- **F66** (major, segment 134): “출력(가격이 100,000달러일 때 약 10달러)” can attach the approximate dollar value to the below-threshold outputs instead of to the 10,000 sats threshold. “격자에 미치지 못할 만큼 작은” also obscures the cutoff.  
  Proposed fix: 비트코인 가격이 100,000달러일 때 10,000 sats는 약 10달러이며, 10,000 sats 미만의 출력은 이 검정을 아예 통과할 수 없습니다. 가격이 오르면서 첫 배수에 못 미치는 소액 출력이 늘었습니다. / 첫 배수인 10,000 sats에 못 미치는 소액 출력의 비율이 동결된 표에 없기 때문입니다.
- **F67** (minor, segment 135): “평온한 날로 검정함” is a calque, and “비트코인 쪽을 부풀립니다” does not identify what is inflated.  
  Proposed fix: 변동성 때문에 달러로 딱 떨어지는 금액이 집계에서 누락됩니다(평온한 날의 데이터를 사용해 검정함). 인스크립션 출력은 2023년에 비트코인으로 딱 떨어지는 것으로 집계된 비율을 높입니다.
- **F68** (major, segment 137): “우연이 균등하게 일어난다고 가정한” does not say what is assumed to be uniform in the chance adjustment.  
  Proposed fix: 프로토콜은 sats 금액을 각 기준 단위로 나눈 나머지가 균등하게 분포한다고 가정해 우연에 따른 몫을 뺍니다(10,000 sats 기준에서는 0.01%, 1,000 sats 기준에서는 0.1%).
- **F69** (minor, segment 139): “얼마나 되는가?” switches out of the polite register.  
  Proposed fix: 불확실성은 어느 정도인가요?
- **F70** (minor, segment 141): “출력 가중 계열” is a calque that does not clearly identify how the time series is weighted.  
  Proposed fix: 반복되는 자동화 활동이 출력 수로 가중한 시계열을 좌우할 수 있으며, 인접한 날들은 서로 연관되어 있습니다.
- **F71** (minor, segment 147): “2026(십이월 9일까지)” departs from the Korean date convention.  
  Proposed fix: 2026년(12월 9일까지)
- **F72** (major, segment 148): “보기 전에 무엇을 검정했나” can imply that the tests were run before looking. Here “before looking” refers to fixing what would be tested, as the next segment explains.  
  Proposed fix: 결과를 보기 전에 정한 검정
- **F73** (major, segment 149): “같은지 확인했습니다” says the team checked whether the files matched, rather than explicitly confirming the match. “12월 9일 의사결정 기록과 실행 기록” can also attach the date to both logs.  
  Proposed fix: T1 전에 가격 파일이 첫 번째 스캔의 파일과 바이트 단위로 동일함을 확인했습니다. 두 스캔은 같은 파일을 사용했으며, 그 SHA-256 해시 <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code>는 12월 9일에 의사결정 기록에 남겼고 실행 기록에도 남아 있습니다.
- **F74** (minor, segment 154): “첫 번째 스캔의 개수” can read as the number of scans rather than the counts produced by the first scan.  
  Proposed fix: 두 번째 스캔에서 첫 번째 스캔의 집계 수치를 정확히 재현
- **F75** (minor, segment 163): “배치 형태 대 단순 트랜잭션” puts a shape on one side of the comparison and a transaction class on the other.  
  Proposed fix: 배치형 트랜잭션과 단순 트랜잭션의 소액 출력 비교(결과만 보고하며 통과 여부는 판정하지 않음)
- **F76** (minor, segment 169): “도박·스팸 달들” is a literal calque.  
  Proposed fix: 2015년 중 도박과 스팸 활동이 있었던 해당 월을 제외해도, 비교를 2016년부터 시작해도 T5가 유지됨
- **F77** (minor, segment 178): “설명할 수 있는가?” switches out of the polite register.  
  Proposed fix: 변동성으로 교차를 설명할 수 있나요?
- **F78** (major, segment 179): “첫 완전한 연도” can suggest no dates are missing. “하루씩 재표본추출” can suggest one day per bootstrap sample rather than resampling with individual days as the unit. The flag sentence also leaves unclear what must fall outside 0.8–1.25.  
  Proposed fix: Kraken 자료가 한 해 전체를 다루기 시작한 2014년부터 매년을 다룹니다(다만 Kraken 파일에는 2014년 날짜 열흘분이 빠져 있습니다. 2014년에는 비트코인이 약 28퍼센트포인트 앞서므로 교차 연도에는 영향을 줄 수 없습니다). / 개별 날짜를 단위로 재표본추출하므로 인접한 날 사이의 연관은 반영되지 않으며, 구간이 다소 지나치게 좁습니다. / 평온한 날의 비트코인 비율을 모든 날의 비트코인 비율로 나눈 값이 0.8–1.25 범위를 벗어나는 연도가 전체의 3분의 1을 초과하면 수정안의 구성 경고가 발동합니다. 범위를 벗어나는 해는 없습니다.
- **F79** (minor, segment 186): “비트코인 비율, 평온한 날 / 모든 날” can be read as a label for two values rather than the ratio shown in the last column.  
  Proposed fix: 비트코인 비율의 비(평온한 날 / 모든 날)
- **F80** (minor, segment 223): “2026(십이월 8일까지)” departs from the Korean date convention.  
  Proposed fix: 2026년(12월 8일까지)
- **F81** (minor, segment 227): “그해부터 이후 모든 해에 … 첫해” and “여기서 2021년은 날 수가” are literal constructions that make the dating rule harder to follow.  
  Proposed fix: 동결된 규칙에 따르면 평온한 날만 분석했을 때 달러가 그해부터 줄곧 앞서는 첫해는 2025년이며, 모든 날을 포함한 분석과 같습니다(수정안의 분류 C1). 매우 평온한 날(변동폭 2% 이내)만 분석해도 2025년입니다. 이 기준에서는 2021년에 해당하는 날이 너무 적어 우열을 판정할 수 없고, 2023년에는 달러가 앞섭니다.
- **F82** (major, segment 228): “모든 날의 교차 연도는 점추정치를 … 사용합니다” obscures which rule is used to assign the year. “2014년 이후” can be read as excluding 2014, whereas the English explicitly includes it.  
  Proposed fix: 모든 날을 포함한 분석에서는 점추정치로 교차 연도를 정하고, 평온한 날만 포함한 분석에서는 부트스트랩 판정으로 정합니다. / 이는 2014년부터 교차가 일어날 수 있었던 어느 해에도 영향을 주지 않습니다.
- **F83** (minor, segment 229): “감소는 얼마나 민감한가?” uses the plain interrogative and leaves the sensitivity question needlessly opaque.  
  Proposed fix: 감소 결과는 분석 조건에 얼마나 민감한가요?
- **F84** (minor, segment 237): “칠월~9월” mixes a spelled-out month with a numerical one.  
  Proposed fix: 초기 기간에서 2015년 7월부터 9월까지를 제외(2015년 플러드 공격)
- **F85** (minor, segment 239): “주사위 도박과 스팸의 해들” is a literal calque.  
  Proposed fix: 주사위 도박과 스팸 활동이 있었던 시기가 지난 뒤인 2016년부터 초기 기간을 시작
- **F86** (minor, segment 241): “연간 60.0백만 개” is a calque. “최근 분모” and “최근 비율” should name the years to which those denominators and shares belong.  
  Proposed fix: 연간 출력 수를 백만 개 단위로 나타내면 60.0이며, 2026년은 집계 기간 343일에 비례해 조정 / 이 때문에 최근 연도의 분모가 작아져 해당 연도의 비율이 높아집니다.
- **F87** (major, segment 243): “집단에서 출력이 빠져나갔을 가능성” weakens the scenario being checked from depletion of the group to any outflow.  
  Proposed fix: 거래소가 배치 트랜잭션으로 옮겨 가면서 단순 트랜잭션 집단의 출력이 고갈됐을 가능성에 대비해, 통합을 제외한 모든 형태를 합친 것
- **F88** (minor, segment 245): “무엇을 점검했나” switches out of the polite register.  
  Proposed fix: 실행 후 점검한 항목
- **F89** (minor, segment 246): “토큰 민감도” can sound like a property of tokens rather than a sensitivity analysis. “양방향 편향 목록” is a calque.  
  Proposed fix: 2023년의 인스크립션, 토큰 출력에 대한 민감도 분석, 고정된 sats 간격, 딱 떨어지는 달러 가격 근처의 이중 집계, 그리고 달러와 비트코인 양쪽에 각각 유리하게 작용할 수 있는 편향의 목록입니다.
- **F90** (critical, segment 248): “정수 BTC 금액은 … 떨어졌습니다” gives the decline to the amounts rather than the share of outputs with whole-bitcoin amounts. “1.28십억 개의 영이 아닌 출력” is also a calque.  
  Proposed fix: 블록 613,999까지 금액이 0이 아닌 출력을 대상으로 소수점 정밀도를 집계했습니다. 대상 출력 수는 십억 개 단위로 약 1.28입니다. / 정수 BTC 금액인 출력의 비율은 2012년 약 10%에서 2019년 이후 약 0.6%로 떨어졌습니다.
- **F91** (minor, segment 249): “187백만 건” is a calque, and “그 수준을 우리의 비율과 맞대어 볼 수 없습니다” leaves unclear that it is the numerical results that cannot be compared directly.  
  Proposed fix: 전송 건수는 백만 건 단위로 약 187이며, 그중 평균 23.7%가 정수 달러 금액이었습니다. / 그 연구의 지표(정확히 정수인 달러 금액)는 우리 지표와도 다르므로, 두 연구의 비율을 직접 비교할 수 없습니다.
- **F92** (critical, segment 250): “트랜잭션 형태와 규모” can make both dimensions attributes of the transaction even though the size bands classify outputs. “2025년과 2026년 현재까지” leaves the partial-year scope unclear.  
  Proposed fix: 트랜잭션 형태와 출력의 달러 환산 금액 구간에 따라 나누고 / 단순 트랜잭션의 소액 출력에서 달러로 딱 떨어지는 순비율은 2025년과 2026년의 현재까지 집계분에서, 모든 날을 포함한 경우와 평온한 날만 포함한 경우 모두, 10,000 sats의 배수인 출력의 비율보다 높지만 1,000 sats의 배수인 출력의 비율보다 높지는 않습니다.
- **F93** (minor, segment 255): “검증 방법” reads as a general method rather than the audit trail of checks performed.  
  Proposed fix: 감사 기록: 이 연구를 어떻게 점검했는지
- **F94** (minor, segment 259): “비트코인으로 타임스탬프” names Bitcoin as an instrument rather than saying the timestamps are on Bitcoin.  
  Proposed fix: 확인 프로토콜과 수정안에 비트코인 블록체인상에서 타임스탬프를 찍음
- **F95** (minor, segment 263): “교차 연도의 평온한 날 점검” can sound like checking the calm days within the crossover year, rather than using calm days to check which year qualifies.  
  Proposed fix: 평온한 날을 기준으로 교차 연도 점검
- **F96** (minor, segment 265): “두 실행을 독립적으로 재실행” is a calque; “pinned” refers to fixed versions of the inputs.  
  Proposed fix: 코드와 데이터의 고정된 버전으로 두 분석을 독립적으로 다시 실행
- **F97** (minor, segment 282): “각각 … 증명이 있으며, … 폴더에 있습니다” leaves it unclear whether each proof is in the folder along with its document.  
  Proposed fix: <b>프로토콜:</b> 확인 프로토콜 v1.2(SHA-256 <code>08938231…8614</code>)와 그 수정안(SHA-256 <code>9d11bd5b…b117</code>)은 각각의 <a href="https://opentimestamps.org">OpenTimestamps</a> 증명과 함께 <a href="/research/does-anyone-price-in-bitcoin/materials/#protocol">연구의 프로토콜 폴더</a>에 있습니다.
- **F98** (minor, segment 293): “그 이유, 결론에 영향을 주는지와 함께” is a calque that obscures the two fields recorded for every change.  
  Proposed fix: 발행 후 이 연구에 이루어진 모든 변경을 기록하고, 변경마다 그 이유와 결론에 영향을 주는지를 밝힙니다.
- **F99** (minor, segment 305): “2층과 3층” conflicts with the labels “2부” and “3부.” “언급한 모든 출처” broadens “every named source,” while “링크 공개” implies making links public rather than checking accessibility.  
  Proposed fix: 과정의 세부 사항은 2부와 3부로 옮겼으며, 이름을 명시한 모든 출처에 링크를 달고 / <span class="muted">이유: 창립자가 발행된 페이지의 가독성과 링크 접근성을 검토했습니다.</span>

## Could not verify

- The linked charts, research materials, protocols, review files, and archive copies were not supplied. Their contents and availability could not be checked against the page text.
- In segment 113, the English wording alone does not establish whether “first lead” is shorthand for the pre-set lasting-lead rule. The proposed wording follows the explicit rule in segments 53 and 227.
