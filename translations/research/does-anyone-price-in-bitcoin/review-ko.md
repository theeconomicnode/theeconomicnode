# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `19cde698cb185fb07b6374f6e33619d59ff98b1b181a0c5de02c76a0c0f22b4f`; 28354 tokens in, 18972 out; about $0.12.

## Verdict

Only after the fixes below. Several passages need correction before publication: the status of the tested decline, what the reported percentages count, how the dollar baseline is calculated, and which comparison supports the pooled result. The Korean also needs fixes to preserve the scope of the limitations and to make the question headings consistent with the required polite register.

## Findings

- **F1** (minor, segment 1): The direct question ends in the plain-form “있는가?” rather than the required polite register.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F2** (minor, segment 2): “소액 비트코인 금액” is a machine-like noun stack.  
  Proposed fix: 소액의 비트코인은 지금 달러로 환산하면 딱 떨어질까요, 아니면 비트코인 단위로 딱 떨어질까요?
- **F3** (minor, segment 4): The repeated title uses the plain-form “있는가?” in a direct question.  
  Proposed fix: 비트코인으로 가격을 매기는 사람이 있습니까?
- **F4** (minor, segment 5): “쓰이고 있는가?” switches to plain form in a direct question to the reader.  
  Proposed fix: <b>독자의 질문: 비트코인은 실제로 돈으로 쓰이고 있습니까?</b>
- **F5** (minor, segment 6): “소액 금액” is redundant and sounds machine-translated.  
  Proposed fix: <b>블록체인에서는 소액이 비트코인으로 딱 떨어지는 경우가 늘고 있다는 징후가 거의 보이지 않습니다.</b>
- **F6** (major, segment 6): “2025년과 2026년 현재까지” does not clearly attach the partial-period qualifier to 2026 alone.  
  Proposed fix: 단순 트랜잭션에 속한 가치 100달러 미만의 출력 가운데, 2025년과 2026년(현재까지)에 달러로 딱 떨어지는 출력의 추정 비율
- **F7** (critical, segment 8): “감소 검정은 유지되며” says the test itself holds, rather than that the decline holds under the 1,000-sat test. “기술적 통계” can mean technical statistics, not a descriptive-only result.  
  Proposed fix: 1,000 sats 기준으로 검정한 감소는 확인됐습니다. 10,000 sats의 배수 비율도 떨어졌지만, 이는 관측된 변화를 기술한 것일 뿐입니다.
- **F8** (minor, segment 8): “어느 쪽이 앞섰는지 판정할 수 없었습니다” gives the practical meaning of “tied” but does not identify it as the same result category labeled “우열 판정 불가” in the table.  
  Proposed fix: 평온한 날의 단순 트랜잭션에서는 2020–22년에도 달러가 앞섰고, 2023–24년은 ‘우열 판정 불가’로 분류됐습니다.
- **F9** (minor, segment 10): “이 연구의 구성” is a generic description of the structure; it loses the reference to the named layers in the navigation.  
  Proposed fix: 이 연구의 각 부분
- **F10** (minor, segment 14): The translation breaks the single-sentence finding into three sentences, contradicting the label immediately above it.  
  Proposed fix: <b>사람들이 소액의 비트코인을 보낼 때, 이제 그 금액은 비트코인 쪽의 주된 기준으로 딱 떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많은데, 이는 주로 비트코인으로 딱 떨어지는 금액이 십 년 전보다 훨씬 드물어졌기 때문이며, 더 세밀한 비트코인 기준으로는 여전히 비트코인이 앞섭니다.</b>
- **F11** (critical, segment 18): “정확히 10,000 sats 또는 1,000 sats의 배수” can be read as exactly 10,000 sats or a multiple of 1,000 sats. Both thresholds define exact multiples.  
  Proposed fix: 비트코인으로 딱 떨어진다는 것은 10,000 sats의 정수배이거나 1,000 sats의 정수배라는 뜻입니다.
- **F12** (minor, segment 18): “달러 규모” does not naturally identify the dollar-denominated size of the outputs, and “스팸 달들” is a literal calque.  
  Proposed fix: 출력은 트랜잭션 형태와 달러 환산 금액 구간으로 나눕니다. / 2015년 중 스팸 활동이 있었던 달을 제외하거나
- **F13** (minor, segment 27): “점선” does not distinguish a dashed stroke from a dotted one. “비트코인에 기록된 이미지 같은 데이터를” can attach “written into Bitcoin” only to the example images, and “그 흔한 기본값” is a calque.  
  Proposed fix: 주황색 파선은 1,000 sats의 배수도 셉니다. / 2023년의 비트코인 쪽 비율은 <dfn>인스크립션</dfn> 출력(이미지 등 비트코인에 기록된 데이터를 담은 소액 코인) 때문에 부풀려졌을 수 있습니다. 이러한 출력에는 정확히 10,000 sats가 기본 금액으로 흔히 쓰입니다.
- **F14** (minor, segment 30): “무엇을 측정했나” uses a plain-form question as a heading.  
  Proposed fix: 측정한 항목
- **F15** (minor, segment 31): “깔끔하게 0.001 BTC를 보냅니다” describes how the person sends it rather than identifying 0.001 BTC as a round amount. The particle in “BTC 처럼” is also incorrectly detached.  
  Proposed fix: 이는 체인에 0.00052381 BTC처럼 딱 떨어지지 않는 금액으로 나타납니다. 비트코인으로 계산하는 사람은 딱 떨어지는 금액인 0.001 BTC를 보냅니다.
- **F16** (minor, segment 35): The quoted heading “두 지표를 비교할 수 있는가?” needs to match the corrected polite heading in segment 102.  
  Proposed fix: ("두 지표를 비교할 수 있습니까?" 참고)
- **F17** (minor, segment 37): “154.5백만 개” is a machine-like hybrid number expression. Keep the English scale word with the unchanged digits.  
  Proposed fix: 출처: The Economic Node, 확인 검정 실행. 2025년 한 해 전체; 단순 트랜잭션의 출력 154.5 million 개.
- **F18** (major, segment 39): “실제적이지만 취약한 증거” can mean practical but fragile evidence. The English says the evidence is real, not that it is practical.  
  Proposed fix: 이 연구에만 해당하는 교훈은 아닙니다. 체인에는 사람들이 어떤 돈으로 계산하는지에 관한 증거가 실제로 담겨 있지만 그 증거는 취약하며, 대표 수치 하나만 보면 답이 정의에 얼마나 좌우되는지 놓칠 수 있습니다.
- **F19** (critical, segment 41): “집계한 금액보다 많습니다” can be read as a comparison of monetary amounts or totals. “Outnumber” compares the amount observations that meet each criterion.  
  Proposed fix: <b>증거가 시사하는 것:</b> 온체인 소액 출력에서 비트코인으로 딱 떨어지는 금액은 드물어졌고, 이제 달러로 딱 떨어지는 금액의 집계치가 비트코인 쪽의 주된 기준에 따른 집계치를 앞섭니다.
- **F20** (major, segment 45): “놓치는 달러로 딱 떨어지는 금액이 적은” has awkward modifier attachment, and “크기가 조정되는 비트코인 검정” does not make clear that the test criterion scales with the amount.  
  Proposed fix: 탐지 문제를 살펴보려면 가격 변동이 작은 평온한 날에 비교를 반복합니다. 그런 날에는 달러로 딱 떨어지는 금액이 집계에서 빠지는 일이 줄어들지만, 누락이 전혀 없는 것은 아닙니다. / sats 간격 문제에는 금액에 맞춰 판정 기준을 조정하는 비트코인 검정이 필요합니다.
- **F21** (minor, segment 48): “무엇을 의미하나” uses a plain-form question as a heading.  
  Proposed fix: 이 결과의 의미
- **F22** (major, segment 49): “물건의 가격을 매기는 수단” can mean a tool for setting prices rather than the currency in which prices are stated. “멩거와 미제스” also replaces unglossed proper names.  
  Proposed fix: Vijay Boyapati(2018)의 영향력 있는 옹호 에세이는 Menger와 Mises의 논의를 바탕으로, 돈이 단계적으로 성숙한다고 주장합니다. 먼저 사람들이 그 화폐로 저축하고, 다음으로 그 화폐로 지출하며, 그 뒤에야 그 화폐 단위로 가격을 매긴다는 것입니다.
- **F23** (minor, segment 50): “상점의 가격표” is narrower than “merchant price lists”; the evidence need not come from a shop.  
  Proposed fix: 이를 보여 주려면 판매자의 가격표와 지갑의 기본 설정 같은 체인 밖의 증거가 필요합니다.
- **F24** (minor, segment 53): “라이트닝” replaces the unglossed proper name “Lightning.”  
  Proposed fix: 라이트닝 → Lightning
- **F25** (major, segment 54): “반드시 50달러라는 가격은 아닙니다” can be misread as a categorical denial that the amount is a price. The English lists alternative explanations in which it is not a price.  
  Proposed fix: <b>비트코인을 산 걸까요, 대금을 지불한 걸까요?</b> 딱 떨어지는 50달러가 가격을 나타내는 대신, 누군가 50달러어치 비트코인을 샀거나 달러로 금액을 입력하는 지갑을 사용한 결과일 수 있습니다.
- **F26** (minor, segment 56): The direct question “앞서기 시작했나?” is in plain form.  
  Proposed fix: <b>달러는 언제 앞서기 시작했습니까?</b>
- **F27** (critical, segment 57): “시기는 토큰 프로토콜과 맞아떨어지지만” implies a more exact match than “the timing fits.” The vague “그것” also leaves the identification limit unclear.  
  Proposed fix: 이 증가 시점은 토큰 프로토콜의 활동 시기와 부합하지만, 이 데이터로는 어떤 출력이 토큰 프로토콜과 관련되는지 식별할 수 없습니다.
- **F28** (minor, segment 57): “소액 출력의 수 가운데 2022년 수준을 초과한 분” is a machine-like way of referring to the excess outputs.  
  Proposed fix: 소액 출력 가운데 2022년 수준을 넘는 증가분에 해당하는 출력이 모두 비트코인으로 딱 떨어지지 않는다고 가정해도 감소는 유지됩니다.
- **F29** (minor, segment 59): “새롭게 알게 된 점” refers to new things learned, not specifically to how the researchers’ understanding changed.  
  Proposed fix: 연구진의 이해가 달라진 점과 다음 단계
- **F30** (minor, segment 60): “점점 더 세밀한 정밀도로” is redundant, and “직접 비교한 연구” restricts the stated search outcome to studies rather than any direct comparison the authors found.  
  Proposed fix: BitMEX Research(2020)는 비트코인 금액이 점점 더 작은 단위까지 기록되고 있음을 보였습니다. 이는 비트코인이 계산 단위가 되고 있다는 해석에 반하는 정황이었습니다. / 우리는 같은 출력을 대상으로 비트코인의 전체 역사에 걸쳐 규모별로 달러 기준과 비트코인 기준의 딱 떨어짐을 직접 비교한 사례를 찾지 못했습니다.
- **F31** (minor, segment 61): “비트코인으로 딱 떨어지는 주요 비율” attaches “main” to the share rather than identifying the share under the main bitcoin criterion. “스팸 달들” is a calque.  
  Proposed fix: 온체인 소액 출력에서 달러로 딱 떨어지는 순비율이 비트코인 쪽의 주된 기준에 따른 비율보다 높다고 말할 수 있습니다. / 이 감소는 2015년 중 스팸 활동이 있었던 달을 제외하거나 비교를 2016년부터 시작해도 유지됩니다.
- **F32** (major, segment 63): “금액에 따라 기준이 달라지는 비트코인 검정” leaves out what the proposed test measures: whether amounts are round in bitcoin.  
  Proposed fix: 금액에 맞춰 판정 기준을 조정해 비트코인으로 딱 떨어지는지를 검정해도 같은 양상이 나타날까요?
- **F33** (critical, segment 65): “십 년 전보다 더 적습니다” can refer to fewer outputs in absolute terms, while the English says that they are round in bitcoin less often.  
  Proposed fix: 온체인에서 소액이 비트코인으로 딱 떨어지는 경우는 드물며, 그 비율은 십 년 전보다 낮습니다.
- **F34** (minor, segment 66): “자주 묻는 질문” adds “frequently asked”; the English label is simply “Questions.”  
  Proposed fix: 질문
- **F35** (minor, segment 67): The direct question ends in the plain-form “쓰이는가?”  
  Proposed fix: 비트코인은 계산 단위로 쓰입니까?
- **F36** (critical, segment 68): “비트코인으로 딱 떨어지는 금액은 5.6%” assigns the percentage to the amount rather than to the share of outputs meeting the criterion.  
  Proposed fix: 1,000 sats의 배수까지 세면 비트코인으로 딱 떨어지는 출력의 비율은 5.6%입니다. 이는 2015–19년의 약 21%에서 하락한 수치입니다.
- **F37** (minor, segment 69): The direct question ends in the plain-form “아는가?”  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지 어떻게 알 수 있습니까?
- **F38** (major, segment 70): “출력을, … 수를 뺀 뒤 … 셉니다” conflates identifying outputs in the near band with subtracting the expected count from the aggregate.  
  Proposed fix: 그날 종가로 환산한 금액이 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]의 1% 이내인 출력을 셉니다. 이 집계에서 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 빼서 달러로 딱 떨어지는 출력 수를 추정합니다.
- **F39** (minor, segment 71): The direct question ends in the plain-form “보고하는가?”  
  Proposed fix: 왜 비트코인 기준을 두 가지로 보고합니까?
- **F40** (minor, segment 73): The direct question ends in the plain-form “식별하는가?”  
  Proposed fix: 돈을 보낸 사람을 식별합니까?
- **F41** (major, segment 74): “금액과 날짜에 따라 집계” can imply that the published totals are broken down by exact amount and date. The English says what is counted across eligible outputs and that only totals are published.  
  Proposed fix: 아니요. 집계 대상 출력의 금액과 날짜를 바탕으로 집계하되, 합계만 공개합니다. 주소, 개인, 회사는 식별하지 않습니다.
- **F42** (minor, segment 75): The direct question ends in the plain-form “보이는가?”  
  Proposed fix: 대액 출력은 왜 다르게 보입니까?
- **F43** (major, segment 76): “어느 방향으로든 가격 책정의 증거로 읽지 않습니다” is a literal rendering that does not make clear that “either way” refers to pricing in either currency.  
  Proposed fix: 따라서 이 결과를 달러나 비트코인으로 가격이 매겨진다는 증거로 해석하지 않습니다.
- **F44** (minor, segment 77): The direct question ends in the plain-form “바뀌는가?”  
  Proposed fix: 이 수치는 바뀝니까?
- **F45** (major, segment 78): “재평가가 필요하면” adds a condition to the description of how the weekly check flags the study. The English does not state that condition.  
  Proposed fix: 매주 점검에서는 발표된 수치를 더 최근의 블록과 비교하고, 이 연구를 재평가 대상으로 표시합니다.
- **F46** (minor, segment 84): “검증 방법” can imply formal validation, while the English says how the work was checked.  
  Proposed fix: 선행 연구, 그리고 연구를 점검한 방법.
- **F47** (critical, segment 97): “3–5% 떨어진 구간(폭이 약 두 배)” can be read as a single band whose width is twice that of the near band. The width comparison concerns the two background bands together. “달러로 딱 떨어지는 것으로 분류하지 않지만” also narrows “never tagged” to a negative near-band classification.  
  Proposed fix: 보고하는 비율은 근접 구간의 비율에서, 딱 떨어지는 달러 금액보다 3–5% 낮거나 높은 두 구간을 합한 비율의 절반을 뺀 값입니다. 두 구간을 합한 폭은 근접 구간의 약 두 배입니다. 식별된 출력의 개수가 아니라 순추정치입니다. 0.50달러 미만 출력에는 달러 기준 판정 표지를 붙이지 않지만 분모에는 포함합니다.
- **F48** (minor, segment 102): The direct question ends in the plain-form “있는가?”  
  Proposed fix: 두 지표를 비교할 수 있습니까?
- **F49** (major, segment 104): “이 기준값 이상” includes the threshold itself, while the English here says “above the grid.” Later, “크기가 조정되는 검정” says the size of the test is adjusted rather than that its criterion scales with the amount.  
  Proposed fix: 이 첫 배수를 넘는 금액이 정확한 배수인지는 금액의 크기만이 아니라 금액의 분포에 달려 있습니다. / 다음 스캔에서는 금액에 맞춰 판정 기준을 조정하는 검정을 두 통화 모두에 적용할 계획입니다.
- **F50** (minor, segment 106): “수수료 압력” is a calque for the fee burden, and “라이트닝” replaces the unglossed proper name “Lightning.”  
  Proposed fix: 수수료 부담과 Lightning 때문에 sats로 계산하는 사용자들이 체인 밖으로 옮겨 갔을 수 있습니다.
- **F51** (minor, segment 109): The direct question ends in the plain-form “되는가?”  
  Proposed fix: 불확실성은 어느 정도입니까?
- **F52** (major, segment 110): “어떤 검정이나 순서도 바뀌지 않습니다” can mean neither the test procedures nor their sequence changes. The English refers to the outcomes and the ordering of the measured shares.  
  Proposed fix: 정확한 비를 쓰면 매년 달러 비율이 약 0.1퍼센트포인트 낮아지지만(2025년: 3.94%에서 3.82%로) 어느 검정의 결과도, 비교한 비율의 순위도 바뀌지 않습니다.
- **F53** (major, segment 111): “출력 가중 계열” obscures what is weighted, and “평온한 날 분석의 구간” can be mistaken for the price-range bands rather than the reported statistical intervals.  
  Proposed fix: 반복되는 자동화 활동이 출력 수를 기준으로 가중한 시계열을 지배할 수 있고, 인접한 날들은 서로 연관되어 있습니다. 평온한 날 분석에서 보고하는 통계적 구간은 날짜 단위로 재표본추출해 구합니다. 이 구간에는 가격 데이터의 출처, 가격 기준 시점, 판정 기준 설정에서 오는 오차가 포함되지 않습니다.
- **F54** (major, segment 112): “3–5% 우연 구간의 비율” leaves the two-sided baseline implicit, which can be misread as a single band.  
  Proposed fix: 딱 떨어지는 달러 금액의 ±1% 이내에 있는 출력의 비율, 그 금액보다 3–5% 낮거나 높은 두 우연 구간을 합한 비율, 그리고 이 페이지에서 쓰는 순비율(근접 구간 비율에서 두 우연 구간을 합한 비율의 절반을 뺀 값).
- **F55** (minor, segment 115): “우연 구간” does not distinguish the two chance bands from the single near band in the adjacent column.  
  Proposed fix: 양쪽 우연 구간
- **F56** (minor, segment 117): “2026(십이월 9일까지)” mixes date formats instead of using the specified Korean numeral-and-unit format.  
  Proposed fix: 2026년(12월 9일까지)
- **F57** (critical, segment 118): “보기 전에 무엇을 검정했나” can imply that the tests were run before opening the scan results. In context, what was fixed before looking was what to test.  
  Proposed fix: 결과를 보기 전에 정한 검정 항목
- **F58** (minor, segment 119): “2026년 수치는 일부 기간이며” identifies the figures themselves as a period rather than stating their coverage.  
  Proposed fix: 2026년 수치는 연간 전체가 아니라 12월 9일까지의 일부 기간을 다룹니다(평온한 날은 12월 8일까지).
- **F59** (major, segment 124): “첫 번째 스캔의 개수” can mean the number of scans rather than the counts produced by the first scan.  
  Proposed fix: 두 번째 스캔이 첫 번째 스캔에서 얻은 집계값을 정확히 재현한다
- **F60** (major, segment 130): “같은 검정” can identify T3 as the same test as T2. The English carries over the prediction, changing the bitcoin threshold.  
  Proposed fix: 비트코인 기준을 1,000 sats의 배수로 바꿔도 달러 비율이 앞선다
- **F61** (major, segment 136): “1,000 sats 비율” can mean the share at exactly 1,000 sats rather than the share of outputs whose amounts are exact multiples of 1,000 sats.  
  Proposed fix: 1,000 sats의 배수인 출력의 비율은 2015–19년보다 2022–26년에 낮다
- **F62** (minor, segment 139): “도박·스팸 달들” is a literal calque.  
  Proposed fix: 2015년 중 도박과 스팸 활동이 있었던 달을 제외해도, 2016년부터 시작해도 T5의 결과가 유지된다
- **F63** (minor, segment 148): The direct question ends in the plain-form “있는가?”  
  Proposed fix: 변동성으로 교차를 설명할 수 있습니까?
- **F64** (minor, segment 149): “Kraken의 첫 완전한 연도” sounds as if the year has no gaps, whereas the next clause explicitly notes missing dates. “날짜 열흘분” is also a calque.  
  Proposed fix: 표는 단순 트랜잭션의 소액 출력 비교를 평온한 날에 한해 반복한 것으로, Kraken 자료에서 연중 비교가 가능한 첫해인 2014년부터 매년을 다룹니다(2014년 자료는 Kraken 파일에서 열흘치가 빠져 있습니다. 2014년에는 비트코인이 약 28퍼센트포인트 앞서므로 교차 연도에는 영향을 줄 수 없습니다).
- **F65** (critical, segment 149): “0.8–1.25 범위를 벗어난 연도” does not say which value must fall outside the range. It is the ratio of the calm-day bitcoin share to the all-days bitcoin share, not either share on its own.  
  Proposed fix: 수정안에 따르면, 평온한 날의 비트코인 비율을 모든 날의 비트코인 비율로 나눈 값이 0.8–1.25 범위를 벗어나는 해가 전체의 삼분의 일을 넘으면 구성 경고가 발동합니다. 이 범위를 벗어난 해는 없습니다.
- **F66** (minor, segment 193): “2026(십이월 8일까지)” mixes date formats instead of using the specified Korean numeral-and-unit format.  
  Proposed fix: 2026년(12월 8일까지)
- **F67** (minor, segment 198): “Kraken의 초기 날들” is a literal calque that obscures the reference to sparse early trading records.  
  Proposed fix: Kraken 자료의 초반(2013년 10월)에는 거래 기록이 적으며, 거래가 한 건뿐인 날도 평온한 날로 셉니다.
- **F68** (minor, segment 199): The direct question ends in the plain-form “민감한가?”  
  Proposed fix: 감소 결과는 분석 조건에 얼마나 민감합니까?
- **F69** (minor, segment 207): “칠월~9월” mixes written-out and numeric months rather than following the Korean date format.  
  Proposed fix: 초기 기간에서 2015년 7월부터 9월까지를 제외(2015년 플러드 공격)
- **F70** (minor, segment 209): “주사위 도박과 스팸의 해들” is a machine-like rendering.  
  Proposed fix: 주사위 도박과 스팸 활동이 있었던 시기가 지난 2016년부터 초기 기간을 시작
- **F71** (minor, segment 211): “60.0백만 개” is a machine-like hybrid number expression, and “상한을 넘는 초과분” is redundant.  
  Proposed fix: 2022–26년 단순 트랜잭션의 소액 출력 수를 2022년 수준(연간 60.0 million 개, 2026년은 343일에 비례해 조정)으로 제한하고, 상한을 넘는 출력은 모두 비트코인으로 딱 떨어지지 않는 것으로 처리합니다.
- **F72** (major, segment 213): “출력이 빠져나갔을 가능성” only says some outputs may have left. “Emptied the simple group” raises the possibility that the shift substantially depleted the group.  
  Proposed fix: 거래소가 배치 트랜잭션으로 옮겨 가면서 단순 트랜잭션 집단의 출력이 크게 줄었을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F73** (critical, segment 214): “10,000 sats에서도” attaches “also” to the threshold and can imply that dollars lead at another bitcoin threshold as well. The English says the 10,000-sat dollar lead also holds in the pooled population.  
  Proposed fix: 모든 형태를 합쳐도 10,000 sats 기준에서는 2025년(3.66% 대 2.34%)과 2026년(2.63% 대 1.65%)에 달러가 앞섭니다.
- **F74** (minor, segment 215): “실행 후에 무엇을 점검했나” uses the plain-form question ending.  
  Proposed fix: 실행 후 점검한 사항
- **F75** (minor, segment 218): “1.28십억” uses an 억-based scale contrary to the glossary and sounds machine-made.  
  Proposed fix: 블록 613,999까지 약 1.28 billion 개의 0이 아닌 출력에 대해 소수점 정밀도를 집계했습니다.
- **F76** (critical, segment 218): “탓으로 보았고” makes the attribution sound like the authors’ opinion. “Traced … to” reports that they traced the anomalies to those causes.  
  Proposed fix: 초기의 이상치가 코인베이스 보상, 주사위 도박, 2015년 7월의 플러드 공격에서 비롯됐음을 추적해 밝혔고
- **F77** (minor, segment 219): “이더리움” replaces the unglossed proper name “Ethereum,” and “약 187백만 건” is a machine-like hybrid number expression.  
  Proposed fix: 2025년 Ethereum의 달러 스테이블코인 전송에서 정수 달러 금액을 측정합니다. 약 187 million 건의 전송 가운데 평균 23.7%가 정수 달러였고
- **F78** (major, segment 220): “2025년과 2026년 현재까지” does not clearly mark only 2026 as partial. “10,000 sats 비율” and “1,000 sats 비율” also leave the multiples implicit in the statement of the new result.  
  Proposed fix: 단순 트랜잭션의 소액 출력에서는 2025년과 2026년(현재까지) 모두, 전체 날짜를 기준으로 하든 평온한 날만을 기준으로 하든, 달러로 딱 떨어지는 순비율이 10,000 sats의 배수인 출력의 비율보다 높지만 1,000 sats의 배수인 출력의 비율보다 높지는 않습니다.
- **F79** (minor, segment 221): “상점 가격” is narrower than “merchant price”: the English disclosure covers prices set by sellers, not just shops.  
  Proposed fix: 판매자가 제시한 가격이나 청구서 데이터가 없으며
- **F80** (major, segment 229): “교차 연도의 평온한 날 점검” can be read as a check of calm days within the crossover year. The check uses calm days to determine the crossover year.  
  Proposed fix: 평온한 날을 기준으로 교차 연도 점검
- **F81** (minor, segment 239): “이의 제기 및 편집” turns “challenger,” a role label, into the activity “challenge.”  
  Proposed fix: 외부 AI 검토, 2차(이의 제기자 역할 및 편집)

## Could not verify

- The rendered charts were not supplied, so the line and bar styles could be checked against the English descriptions but not against the visuals.
- The English shorthand “challenger and edit” does not specify whether the labels denote separate passes, roles or deliverables.
- Only the “How to cite” heading was supplied; the citation itself could not be checked.
