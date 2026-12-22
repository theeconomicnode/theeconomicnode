# Translation review: /ko/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4f3faf16df364f1326c2a25eac755afd0ad7bed72a2c132f4dadd813a15162a4`; 45426 tokens in, 14392 out; about $0.12.

## Verdict

Only after the fixes below. Several passages change what was measured or how strong the evidence is: an excess above the expected count can read as a raw count, currencies that were tested can read as currencies in which a pattern was found, and descriptive results can read as technical explanations. The methods also contain an incorrect instruction to divide by dollar values rather than group by them.

## Findings

- **F1** (major, segment 2): The standalone description leaves “트랜잭션” unexplained and “달러를 가리킵니다” makes a finding from a completed period read like a current generalization.  
  Proposed fix: 2020년부터 2026년까지 비트코인 트랜잭션(공개 장부에 기록되는 거래 단위) 약 십억 건을 살펴본 결과, 딱 떨어지는 금액이 몰리는 양상은 주로 미국 달러에서 나타났습니다. 엔, 파운드, 위안에서는 그런 패턴이 감지되지 않았습니다.
- **F2** (critical, segment 5): “보냈다고” omits that the friend sends the bitcoin to the reader, and “달러 금액뿐입니다” replaces the conditional “would be” with a plain assertion.  
  Proposed fix: 친구가 여러분에게 “100달러어치 비트코인”을 보냈다고 해 보겠습니다. 그러면 기록에는 소수점 아래로 숫자가 길게 이어져 어색해 보이는 비트코인 금액이 남을 수 있습니다. 이 경우 딱 떨어지는 것은 달러 금액뿐일 것입니다.
- **F3** (critical, segment 6): “모두 합하면” suggests adding the monetary values, while “다섯 통화를 찾았습니다” says all five currencies were found rather than that the study looked for their traces.  
  Proposed fix: 이런 사례가 수백만 건 있다고 상상해 보십시오. 사례가 쌓이면 50달러나 100유로처럼 특정 통화로 딱 떨어지는 금액이 기록에 지문 같은 작은 흔적을 남길 수 있습니다. 금액 하나만으로는 어느 통화였는지 알 수 없습니다. 그러나 기록은 공개되어 있어 누구나 그 흔적을 찾아볼 수 있습니다. 우리는 다섯 통화의 흔적을 찾아보았습니다. 달러, 유로, 엔, 파운드, 위안입니다.
- **F4** (critical, segment 7): “약 2.7개는 ... 더 자주 ... 놓여 있었습니다” makes 2.7 sound like a subset of amounts that occurred more frequently. It is the extra count per 100 above the expectation from nearby amounts.  
  Proposed fix: 달러의 흔적은 뚜렷했습니다. 10,000달러 미만 금액 100개당, 딱 떨어지는 달러 금액에 해당한 경우가 인접한 금액의 빈도로 예상한 것보다 약 2.7개 더 많았습니다. 이는 일부 금액이 어떤 단위로 정해졌을 수 있는지에 대한 단서일 뿐, 비트코인을 누가 쓰거나 어디에 사는지를 보여 주지는 않습니다.
- **F5** (major, segment 15): “비트코인에는 ... 작은 솟음” is an opaque chart metaphor in a standalone summary, and “바로 옆 금액보다 더 많았습니다” does not clearly say what was more frequent.  
  Proposed fix: 2020년 이후 비트코인 금액은 50달러처럼 딱 떨어지는 달러 금액에서 그 바로 주변 금액보다 더 자주 나타났습니다. 이 결과는 어떤 금액이 나타났는지를 보여 줄 뿐, 누가 그 금액을 골랐는지는 보여 주지 않습니다.
- **F6** (critical, segment 16): “초과한 ... 금액” does not identify the excess over expectation, “초과한 유로 금액” drops “round,” and “엔, 파운드, 위안은 ... 나타나지 않았습니다” implies the currencies themselves scarcely or never appeared.  
  Proposed fix: 2023년 이후 비트코인 금액에서, 우연으로 예상되는 수를 뺀 초과분은 딱 떨어지는 달러 금액이 딱 떨어지는 유로 금액의 약 13배였습니다. 엔, 파운드, 위안에서는 그런 초과분이 거의 없거나 전혀 없었습니다.
- **F7** (critical, segment 17): “초과한 ... 금액” can mean amounts exceeding a value cutoff, rather than excess occurrences of round dollar amounts. The finding concerns where that excess count is concentrated.  
  Proposed fix: 비트코인 금액에서 딱 떨어지는 달러 금액이 우연으로 예상되는 수보다 더 많이 나타난 경우를 세면, 그 초과분은 거의 모두 3,000달러 미만에 해당합니다. 아주 큰 금액에서는 이런 초과분이 거의 나타나지 않습니다.
- **F8** (critical, segment 23): “초과로 딱 떨어진 금액” does not convey that the count above expectation is what is compared across the five currencies.  
  Proposed fix: 한 가지 단서가 있습니다. 2020년부터 2026년 11월까지 달러, 유로, 엔, 파운드, 위안으로 딱 떨어지는 금액이 우연으로 예상되는 수를 얼마나 넘었는지 비교한 결과, 전체 초과분의 대부분은 달러로 딱 떨어지는 금액에서 나왔습니다.
- **F9** (major, segment 24): “누군가 무엇으로 생각하는지” is not understandable as a limitation about which currency people think in.  
  Proposed fix: 비트코인 사용자가 미국인인지, 사람들이 어떤 통화를 기준으로 생각하는지, 물건 가격이 어떤 통화로 매겨졌는지는 말해 주지 않습니다.
- **F10** (major, segment 27): In this standalone alt text, “이웃한 금액보다 많은 딱 떨어지는 금액” can describe larger monetary values instead of an excess count over nearby values.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 비교한 막대 차트입니다. 인접한 금액의 빈도로 예상한 수와 비교한 초과분은 금액 100개당 달러 2.57개, 유로 0.19개, 위안 0.15개(확신하기에는 너무 작음), 엔 −0.01개, 파운드 −0.09개입니다. 엔과 파운드에는 초과분이 전혀 없었다는 뜻입니다.
- **F11** (major, segment 33): In this duplicate alt text, “이웃한 금액보다 많은 딱 떨어지는 금액” likewise obscures that the figures are differences in counts, not monetary values.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 비교한 막대 차트입니다. 인접한 금액의 빈도로 예상한 수와 비교한 초과분은 금액 100개당 달러 2.57개, 유로 0.19개, 위안 0.15개(확신하기에는 너무 작음), 엔 −0.01개, 파운드 −0.09개입니다. 엔과 파운드에는 초과분이 전혀 없었다는 뜻입니다.
- **F12** (critical, segment 39): “16개 중 3개” omits that the 16 are the yuan's own comparison rates. The preceding reference to the euro's rates makes the count easy to misattribute.  
  Proposed fix: 위안의 0.15는 그렇지 않습니다. 위안에 적용한 가상의 환율 16개 중 3개에서 0.15 이상의 값이 나왔기 때문입니다.
- **F13** (critical, segment 43): “합산” can tell the reader that period estimates were added together. “Pooled” means the data were combined before estimating.  
  Proposed fix: 2020년부터 2026년 11월까지(전체 기간의 데이터를 통합해 산출)
- **F14** (major, segment 53): “비트코인 금액의 반올림” suggests an arithmetic rounding operation, not the observed concentration of amounts at round figures.  
  Proposed fix: 통화 거래량과 비트코인 금액이 딱 떨어지는 수치에 몰리는 정도는 서로 다른 것을 측정하므로, 이 비교는 검정이 아니라 배경 설명입니다. 우리가 점검한 범위에서 통화 시장의 높은 순위에 상응하는 흔적은 비트코인 금액에 나타나지 않았다는 뜻일 뿐입니다.
- **F15** (major, segment 56): “딱 떨어지는 달러 비트코인 금액” conflates the units in this standalone alt text. The amounts are in bitcoin and are round when expressed in dollars; the bars show excess counts per 100.  
  Proposed fix: 2020년부터 2026년 11월까지, 달러로 환산했을 때 딱 떨어지는 비트코인 금액이 우연으로 예상한 수보다 얼마나 더 많았는지 보여 주는 막대 차트입니다. 규모별 금액 100개당 초과분은 3,000달러 미만 2.81개, 3,000~10,000달러 1.06개, 10,000~30,000달러 1.18개, 30,000달러 이상 0.04개입니다.
- **F16** (major, segment 61): The duplicate alt text also uses “딱 떨어지는 달러 비트코인 금액,” leaving it unclear which unit the original amounts are in and which unit they are round in.  
  Proposed fix: 2020년부터 2026년 11월까지, 달러로 환산했을 때 딱 떨어지는 비트코인 금액이 우연으로 예상한 수보다 얼마나 더 많았는지 보여 주는 막대 차트입니다. 규모별 금액 100개당 초과분은 3,000달러 미만 2.81개, 3,000~10,000달러 1.06개, 10,000~30,000달러 1.18개, 30,000달러 이상 0.04개입니다.
- **F17** (critical, segment 66): “추가로 딱 떨어지는 달러 비중” sounds like a share of dollars. It is the excess share of amounts that were round in dollars.  
  Proposed fix: <b>읽는 법:</b> 달러로 딱 떨어지는 금액의 실제 비중에서 우연으로 예상한 비중을 뺀 값은 3,000달러 미만에서 가장 크고 30,000달러 이상에서는 0에 가깝습니다. 전체 초과 개수의 97%는 3,000달러 미만 구간에 해당합니다. 30,000달러 이상 구간의 0.04는 그 구간 내 비율이지, 딱 떨어지는 큰 금액의 개수가 아닙니다.
- **F18** (major, segment 69): “추가 비중” does not tell readers that the table gives a share after subtracting the expected share, rather than the total share at round dollar values.  
  Proposed fix: 달러로 딱 떨어지는 금액의 비중에서 우연으로 예상한 비중을 뺀 값
- **F19** (major, segment 76): “달러 청구서를 비트코인으로 바꿉니다” says the service converts the invoice itself, rather than the amount billed in dollars.  
  Proposed fix: 결제 서비스는 달러로 청구된 금액을 비트코인으로 환산합니다.
- **F20** (critical, segment 79): “100달러의 1% 이내에 있는 금액” can mean amounts up to 1% of $100, not amounts within a band extending 1% to either side of $100.  
  Proposed fix: 우리는 모든 비트코인 금액을 그날의 종가로 달러로 환산한 뒤, 100달러와의 차이가 그 기준 금액의 1% 이내인 경우를 세었습니다.
- **F21** (major, segment 80): “트랜잭션이 만들어 내어 이어서 보내는 비트코인의 합” can imply a transaction-wide total of several outputs. The unit counted is one amount created and sent on by the transaction.  
  Proposed fix: 여기서 금액은 트랜잭션이 만들어 다음으로 보내는 개별 비트코인 금액을 뜻하며, 보낸 사람에게 돌아가는 <a href="/glossary/#change">거스름돈</a>도 포함합니다.
- **F22** (major, segment 90): “달러 청구서를 비트코인으로 바꾸는” again makes the document, rather than the billed amount, the object of the conversion.  
  Proposed fix: 달러로 청구된 금액을 비트코인으로 환산하는 결제 서비스에서 달러 패턴의 어느 정도가 비롯될까요?
- **F23** (critical, segment 95): “페소가 20 부근, 스위스 프랑이 1 부근” does not clearly attach the figures to the exchange rate per US dollar, the condition that makes dollar-round amounts also look round in those currencies.  
  Proposed fix: 겉보기 신호의 상당수는 1달러당 약 20멕시코 페소나 약 1스위스 프랑처럼, 1달러를 해당 통화로 환산한 값이 딱 떨어지는 수에 가까워서 생겼습니다.
- **F24** (major, segment 102): “달러 대 비트코인 반올림 비교” describes a comparison of arithmetic rounding operations, not a comparison of amounts that are round in each unit.  
  Proposed fix: 첫 번째 연구에서 금액이 달러로 딱 떨어지는 경우와 비트코인으로 딱 떨어지는 경우를 비교한 것을 다섯 국가 통화로 넓혔습니다. 달러 수치는 일관성 점검을 위해 개선한 추정량으로 같은 측정을 반복한 결과입니다.
- **F25** (critical, segment 118): “보조 결과는 기술적 설명입니다” means the secondary results are technical explanations. It omits the limitation that they are descriptive.  
  Proposed fix: 실제로 실행한 세 검정은 모두 통과했습니다. 프로토콜 문구와 다른 두 가지 점은 아래에 기록했으며, 보조 결과는 기술통계로만 제시합니다.
- **F26** (critical, segment 120): “1,000 sats 하한 ... 제외” can imply that outputs exactly at the floor are excluded, although they are eligible. In H2 and H3, “달러에서 ... 뺀 값” also makes the quantities being subtracted sound like currencies or dollar values rather than excess estimates.  
  Proposed fix: 기대 근접 수를 계산할 때는 1,000 sats 미만에 해당하는 부분을 제외하며, 달러 이외 통화에서는 딱 떨어지는 달러 금액의 5% 이내에 해당하는 부분도 제외합니다. H2 달러 초과분에서 유로, 엔, 파운드, 위안의 초과분을 각각의 부호를 유지해 더한 값을 뺀 차이 = 2.48퍼센트포인트(95% 구간 2.27~2.68), H3 3,000달러 미만 구간의 달러 초과분에서 30,000달러 이상 구간의 달러 초과분을 뺀 차이 = 2.77퍼센트포인트(95% 구간 2.59~2.94).
- **F27** (critical, segment 120): “보조·기술 분석” does not mean descriptive secondary analysis, and “16개의 일치 환율 영(null)” fails to identify the 16 comparison rates as constructed null benchmarks.  
  Proposed fix: 기술통계로만 제시하는 보조 결과(각 2,000회 추출): 통화·기간(2020–22, 2023–26)·금액 규모 조합별로 실제 환율의 움직임을 따르는 가상의 비교 환율 16개에서 나온 값과 비교하며, 0.1퍼센트포인트의 하한을 적용합니다.
- **F28** (critical, segment 122): “다섯 통화의 순서는 기술적 설명입니다” loses the evidentiary limitation: the ordering is descriptive, not the result of separate pairwise tests.  
  Proposed fix: 따라서 네 통화를 각각 달러와 비교하는 별도의 쌍별 검정은 아니며, 다섯 통화의 순위는 기술통계로만 제시합니다.
- **F29** (major, segment 125): “홈 보정” does not reliably identify the named Holm procedure; the Roman-letter name is absent.  
  Proposed fix: (Holm 보정, 5%)
- **F30** (critical, segment 126): “거기서는 정확한 금액” can suggest more precise measurement, rather than counting only exact matches. This obscures why the two measures are not strictly comparable. This is also the first use of “체인,” without the required gloss.  
  Proposed fix: 같은 체인(비트코인 블록체인)에서 / 두 측정은 엄밀히 비교할 수 없습니다. 이 연구는 기준선을 보정한 구간을 쓰지만, 이전 연구는 딱 떨어지는 금액과 정확히 일치하는 경우만 셌습니다.
- **F31** (major, segment 130): “딱 떨어지는 달러의 초과분” sounds like an excess of dollars, rather than an excess in the share of outputs at round dollar values.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만에서, 달러로 딱 떨어지는 금액에 해당한 출력의 비중은 예상치보다 2.72퍼센트포인트 높았습니다(95% 구간 2.57~2.88).
- **F32** (critical, segment 131): “합산” can imply that separate period estimates were added to obtain 0.22. The figure was estimated using pooled data, including the uninterpretable 2020–22 period.  
  Proposed fix: 유로는 0.22(유로 결과를 해석할 수 없는 2020–22년까지 포함해 전체 기간의 데이터를 통합한 추정치)
- **F33** (critical, segment 133): “기술적 설명” loses the descriptive status of the finding. “비중이며, 비율도 아니고” also makes the estimand sound self-contradictory instead of distinguishing a share of the aggregate excess from a within-bin rate.  
  Proposed fix: 기술통계: 달러로 딱 떨어지는 금액의 근접 개수에서 예상 개수를 뺀 전체 추정 초과분의 97%(57.1백만 중 55.4백만)가 3,000달러 미만 구간에 해당합니다. 이는 전체 추정 초과분에서 해당 구간이 차지하는 몫이지, 해당 구간 내 비율이나 개별적으로 식별할 수 있는 출력의 개수가 아닙니다.
- **F34** (major, segment 134): “홈 보정 5%” omits the identifiable name of the multiple-testing procedure used for this outcome.  
  Proposed fix: 연구 결과: 확인됨(H1, H2, H3 통과, Holm 보정 5%).
- **F35** (critical, segment 135): “기술적 보조 결과” means a technical secondary result, not a descriptive one.  
  Proposed fix: 기술통계로 제시한 보조 결과:
- **F36** (critical, segment 139): “틀릴 수 있습니다” changes “would be off” under the stated condition to “could be off.”  
  Proposed fix: 그렇지 않다면 딱 떨어지는 금액의 초과분을 센 값은 실제 초과분과 어긋날 것입니다.
- **F37** (critical, segment 141): “순 방향은 확립되지 않았습니다” can be read as a statement about a forward direction. The limitation is that the net effect of the exclusion has not been established as upward or downward.  
  Proposed fix: 따라서 추정치는 높아질 수도 낮아질 수도 있으며, 전체적으로 어느 방향으로 달라지는지는 확립되지 않았습니다.
- **F38** (critical, segment 145): “그 달러 가치로 나누고” and “자신의 달러 가치로 나눕니다” read as division by dollar values, not assignment to size bins. In the excess definition, “출력에서 ... 수를 뺀” also leaves out that the first term is a count.  
  Proposed fix: <b>초과분:</b> 딱 떨어지는 금액의 1% 이내에 있는 출력의 개수에서 3–5% 떨어진 구간으로 예상한 개수(사용 가능한 구간 폭을 반영해 비례 조정)를 뺀 뒤, 대상 출력 전체의 개수로 나눈 값입니다. <b>규모 구간:</b> 분자를 계산할 때는 딱 떨어지는 기준 금액을 그 달러 가치에 해당하는 규모 구간에 넣고, 분모를 계산할 때는 각 출력을 그 출력 자체의 달러 가치에 해당하는 규모 구간에 넣습니다. 근접 구간이 규모 구간의 경계에 걸칠 수 있어 두 배정 방식은 비슷하지만 일치하지는 않습니다. 모든 통화의 분모는 그 통화의 분자에서 따로 제외한 출력까지 포함해 대상 출력 전체를 셉니다.
- **F39** (major, segment 145): “일치 환율 영(null)” does not name an intelligible comparison benchmark, and “골랐습니다” does not clearly identify the constants as what was chosen.  
  Proposed fix: <b>실제 환율의 움직임을 따르는 가상의 비교 환율:</b> 각 통화의 일일 환율에 16개의 상수를 각각 곱해 만든 환율입니다. 한 딱 떨어지는 숫자가 다른 딱 떨어지는 숫자 근처로 옮겨지지 않도록 상수를 골랐습니다. 이 환율은 실제 환율과 똑같이 움직이지만, 여기서 딱 떨어지는 숫자 자체에는 의미가 없습니다.
- **F40** (major, segment 148): “그날의 환율로 환산” can be read as using only the foreign exchange rate. “That day's rates” here includes the Bitcoin closing price used in the conversion.  
  Proposed fix: 1,000 sats 이상이며 데이터(OP_RETURN) 출력이 아닌 각 출력의 금액을 그날의 비트코인 종가와 환율로 환산해 딱 떨어지는 금액 주변의 구간에서 셌습니다.
- **F41** (critical, segment 155): “숫자의 1% 이내” can mean up to 1% of the number, rather than within 1% on either side of it.  
  Proposed fix: 그런 다음 20, 50, 100, 250처럼 딱 떨어지는 기준 금액과의 차이가 그 기준 금액의 1% 이내인 경우가 몇 개인지 셌습니다.
- **F42** (major, segment 158): “영(null)” reads as zero and fails to identify the set of comparison benchmarks that was fixed in advance.  
  Proposed fix: 세 가지 검정, 추정량, 가상의 비교 환율, 보조 “신호” 판정에 적용할 0.1퍼센트포인트 하한, 부트스트랩, 판정 규칙은 확인 데이터를 읽기 전에 정해 타임스탬프를 찍었습니다.
- **F43** (major, segment 169): “홈 5%” does not reliably identify Holm in this table heading.  
  Proposed fix: Holm 보정 5%
- **F44** (critical, segment 173): “10,000달러 미만의 달러 초과분에서 유로, 엔, 파운드, 위안의 합” makes the cutoff appear to apply only to the dollar and never identifies the other terms as excess estimates.  
  Proposed fix: H2: 10,000달러 미만에서, 달러 초과분에서 유로·엔·파운드·위안의 초과분을 더한 값을 뺀 차이
- **F45** (critical, segment 186): “같은 크기” means exact equality. The column counts placebo estimates that are at least as large as the real estimate, including larger estimates.  
  Proposed fix: 실제 추정치 이상인 플라시보 수
- **F46** (critical, segment 193): “읽지 않음” can imply the data were not read or the estimate was not computed. The estimate was displayed but was not interpreted.  
  Proposed fix: 해석하지 않음(프로토콜에 명시된, 추정 방식에서 생기는 알려진 인위적 효과)
- **F47** (critical, segment 199): “읽지 않음” again misstates a limitation on interpreting the estimate as possible non-use of the data.  
  Proposed fix: 해석하지 않음(프로토콜에 명시된, 추정 방식에서 생기는 알려진 인위적 효과)
- **F48** (critical, segment 296): “이것들은 기술적 설명입니다” means these are technical explanations. The source limits the uncorrected cell results to descriptive use.  
  Proposed fix: 이 조합들에 대해서는 다중 검정 보정을 하지 않았으며, 결과는 기술통계로만 제시합니다.
- **F49** (critical, segment 297): “구간이 신호로 불리려면 ... 구간이 영보다” uses the same word for a table cell and its statistical interval. This obscures which object meets the rule and which interval must lie above zero.  
  Proposed fix: 통화·기간·금액 규모의 한 조합을 신호로 분류하려면 세 조건을 모두 충족해야 합니다. 추정 구간 전체가 0보다 높고, 추정치가 플라시보 16개에서 나온 값을 모두 웃돌며, 추정치가 0.1포인트 하한선 이상이어야 합니다. 따라서 추정 구간에 0이 포함되지 않는다는 것만으로는 충분하지 않습니다.
- **F50** (critical, segment 299): “전체 데이터에서는 유지되며” makes it unclear what held, after saying the stricter exploratory measure put the euro inside the placebo range. “기술적 보조 결과” also loses the expressly descriptive status of the finding.  
  Proposed fix: 그래서 신호 기준을 충족하지 못할 수도 있다고 예상했습니다. 전체 데이터에서는 그 기준을 충족했으며, 유로 수치는 달러 수치의 약 십삼분의 일입니다. 이는 확인 검정이 아니라 기술통계로 제시한 보조 결과이며, 더 엄격한 측정 방식은 확인 데이터에 다시 적용하지 않았습니다.
- **F51** (critical, segment 300): “모든 영(null)보다 위” can be read as above zero, rather than above every estimate produced by the comparison rates.  
  Proposed fix: 0.099포인트로 모든 가상 비교 환율에서 나온 값을 웃돌았지만, 0.1포인트 하한에 조금 못 미쳐 신호로 분류하지 않습니다.
- **F52** (critical, segment 301): “영(null) 16개” treats the benchmarks as zeros instead of estimates from 16 constructed rates; those estimates are what the count of three refers to.  
  Proposed fix: 0.15포인트이며, 가상의 비교 환율 16개 중 세 개에서 그 이상의 값이 나왔으므로 플라시보 결과와 구별되지 않습니다.
- **F53** (major, segment 304): “조합 열네 개를 읽었습니다” reads as loading or reading the data. Here “were read” refers to interpreting the results for those combinations.  
  Proposed fix: 통화·기간·금액 규모의 조합 열네 개에 대해 결과를 해석했습니다.
- **F54** (major, segment 312): “딱 떨어지는 달러 선” and “딱 떨어지는 유로 선” do not make sense on their own as descriptions of the plotted series. The lines represent excess counts at round figures in each currency.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 연도별로 보여 주는 차트입니다. 달러로 딱 떨어지는 금액의 초과분은 해마다 뚜렷이 0보다 높았으며, 금액 100개당 1.9~3.2개였습니다. 유로로 딱 떨어지는 금액의 초과분은 100개당 0.4개 미만이었고, 2020~2022년 수치는 신뢰하기에는 너무 불안정합니다.
- **F55** (major, segment 315): The duplicate alt text also uses “딱 떨어지는 달러 선” and “딱 떨어지는 유로 선” without identifying what the lines measure.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 연도별로 보여 주는 차트입니다. 달러로 딱 떨어지는 금액의 초과분은 해마다 뚜렷이 0보다 높았으며, 금액 100개당 1.9~3.2개였습니다. 유로로 딱 떨어지는 금액의 초과분은 100개당 0.4개 미만이었고, 2020~2022년 수치는 신뢰하기에는 너무 불안정합니다.
- **F56** (critical, segment 318): “점은 읽을 수 없습니다” can imply the plotted points are illegible. The limitation is that the plotted values cannot be interpreted as euro results.  
  Proposed fix: 유로의 2023~2026년 값은 반 퍼센트 미만이었으며, 속이 빈 점으로 표시한 2020~2022년 값은 해석할 수 없습니다(이유는 위의 통화별 기간과 규모 표에 있습니다).
- **F57** (major, segment 329): “달러 반올림” and “달러와 비트코인의 반올림” suggest arithmetic rounding. “거래소의 규제 통화” can mean a restricted currency, rather than the currency in which the exchange's screening thresholds are set.  
  Proposed fix: Kappos 문장의 끝은 “달러로 딱 떨어지는 금액이 얼마나 흔한지는 측정하지 않았습니다.”로 바꿉니다. 스테이블코인 연구의 설명은 “달러 토큰에서 달러로 딱 떨어지는 금액이 나타나는 정도를 측정했으며, 다른 통화는 다루지 않았습니다.”로 바꿉니다. Nershi 문장에서는 “각 기준액은 해당 거래소에 적용되는 규정에서 정한 통화로 표시되었으므로, 어느 통화인지는 거래소를 보고 알 수 있었습니다.”로 바꿉니다. 이전 연구의 설명은 “우리의 이전 연구는 달러로 딱 떨어지는 금액과 비트코인으로 딱 떨어지는 금액이 나타나는 정도를 비교했습니다.”로 바꿉니다.
- **F58** (critical, segment 349): “실제만큼 큰 가상의 환율” compares exchange-rate levels, not the estimates produced by those rates. The column counts estimates at or above the real estimate.  
  Proposed fix: 실제 환율을 적용한 추정치 이상이 나온 가상의 환율 수
- **F59** (critical, segment 364): “약 2.6개가 ... 더 많이 ... 놓였다” makes 2.6 sound like the size of a group with a higher frequency. It is the difference between the observed and expected counts per 100.  
  Proposed fix: 2.57%는 10,000달러 미만 금액 100개당, 달러로 딱 떨어지는 금액이 우연으로 예상되는 수보다 약 2.6개 더 많았다는 뜻입니다.
- **F60** (major, segment 365): “딱 떨어지는 달러 비트코인 금액” merges the two units instead of saying that the bitcoin amounts are round in dollars.  
  Proposed fix: <b>달러로 환산했을 때 딱 떨어지는 비트코인 금액은 대부분 소액입니다.</b>
- **F61** (critical, segment 366): “읽을 수 없습니다” miscasts the limitation as readability. The method produces a known artefact, so the plotted euro estimates for those years cannot be interpreted.  
  Proposed fix: 유로의 2023~2026년 값은 반 퍼센트 미만이었습니다. 속이 빈 점으로 표시한 2020~2022년 값은 우리 방법이 그 기간의 유로 추정치에 알려진 인위적 효과를 남기므로 해석할 수 없습니다.
- **F62** (critical, segment 369): “지출(옮겨졌다는 뜻)” imports the glossary sense of “spent” into a sentence that distinguishes actual spending from other movements. “30,000달러 이상” also includes the boundary, whereas this sentence says “above $30,000.”  
  Proposed fix: 소액이라고 해서 모두 실제로 돈을 쓴 경우는 아닙니다. 거스름돈, 출금, 본인 지갑 사이의 이체도 포함됩니다. <span data-ten-own>30,000달러</span>를 넘는 금액에서 달러 패턴이 거의 나타나지 않았다고 해서, 그 금액이 어떤 단위로 정해졌는지 알 수 있는 것은 아닙니다.
- **F63** (major, segment 370): “달러 청구서를 비트코인으로 바꿉니다” again misidentifies what is converted. “지갑 시대” is an opaque literal rendering of periods distinguished by wallet use.  
  Proposed fix: 결제 서비스는 달러로 청구된 금액을 비트코인으로 환산합니다. / 수수료 수준과 트랜잭션 구성도 지갑 사용 양상이 달랐던 시기별로 다를 수 있으며, 이 역시 검정하지 않았습니다.
- **F64** (critical, segment 373): “탐색 표본 밖 데이터의 99%” means 99% of the data outside the sample. The source means the entire 99% left after setting aside the discovery sample.  
  Proposed fix: 탐색 표본을 제외한 나머지 99%의 데이터에, 데이터를 보기 전에 정한 규칙을 적용하자 2023~2026년 유로 수치는 가상의 비교 환율에서 나온 값과 구별됐지만 그 차이는 작았습니다.
- **F65** (major, segment 397): “이 증명은 ... 비트코인 블록 ... 에 기록되었습니다” says the proof itself was stored in the block. The source says the proof was attested there.  
  Proposed fix: 이 증명을 뒷받침하는 기록은 단 한 번의 확인 실행 약 세 시간 전 비트코인 블록 979,624에 남았습니다.

## Could not verify

- The standalone English in segments 334 and 339 does not specify whose 16 comparison rates the maximum of 0.06 refers to. The later table gives 0.06 for the euro, but higher maxima for other currencies.
- The full rendered charts and the headings on linked pages were not supplied, so I could not check text embedded in chart images or exact matches to headings outside this page.
