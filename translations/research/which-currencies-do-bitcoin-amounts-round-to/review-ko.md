# Translation review: /ko/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3a71319595078b9a7aa53ae97e7eaf2878fcd6760c156e51d5a5c05788814496`; 13651 tokens in, 6195 out; about $0.09.

Segments reviewed this round: [120, 135, 330, 334, 339, 373] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish the measured excess from the currency itself, clarify the bootstrap result and the scope of the rule fixed in advance, and make clear in both alt texts that the 0.06 maximum came from the made-up comparison currencies.

## Findings

- **F1** (major, segment 120): “일일 USD 종가” can be read as the closing price of the US dollar itself. The conversion uses Bitcoin’s daily closing price in US dollars.  
  Proposed fix: 비트코인의 일일 USD 표시 종가
- **F2** (major, segment 120): “0.001 BTC의 배수도 그 모집단에서 제거합니다” leaves it unclear whether the exclusion applies to the full population or only to the non-dollar comparison pool. The English specifies the latter, not a change to the common denominator.  
  Proposed fix: (달러 이외 통화의 비교에 쓰는 출력 집합에서는 금액이 0.001 BTC의 배수인 출력도 제외합니다).
- **F3** (major, segment 120): “부호 있게 합한 값” does not clearly say how H2 is calculated. Each currency’s excess is added with its original sign, not as an absolute value.  
  Proposed fix: H2 달러 초과분에서 유로, 엔, 파운드, 위안의 초과분을 각각 원래 부호 그대로 더한 합계를 뺀 값
- **F4** (critical, segment 120): “영 이하인 추출은 없었으므로” attaches the zero cutoff to the draws themselves. It is the statistic calculated from each bootstrap draw that was never at or below zero.  
  Proposed fix: 세 검정 모두에서 각 부트스트랩 표본으로 계산한 검정통계량이 영 이하인 경우가 없었으므로 각 p = 1/10,001입니다.
- **F5** (major, segment 120): “관찰된 양상을 설명하기 위한 결과” can suggest that the secondary analysis explains the pattern rather than describing it. The next sentence, “$10k 미만의 유로가 이를 충족합니다,” also makes the threshold sound like it applies to an amount of euros rather than to the measured euro excess in that output band.  
  Proposed fix: 관찰된 양상을 요약하는 보조 분석(각 2,000회 추출): 통화·기간(2020–22, 2023–26)·규모 조합별로, 환율을 맞춰 구성한 귀무 비교 기준 16개에서 얻은 값과 비교하며 0.1퍼센트포인트의 하한을 둡니다. 2023–26년 $10k 미만 출력 구간의 유로 초과분은 이 기준을 충족합니다(0.19퍼센트포인트, 95% 구간 0.12~0.27).
- **F6** (major, segment 135): “관찰된 양상을 설명하는” can suggest an explanation rather than a descriptive result. “10,000달러 미만의 유로는 0.19포인트” leaves both the measured quantity and its unit unclear: 0.19 is the excess in percentage points for the output band below $10,000, not a value of the euro.  
  Proposed fix: <span class="fmeta"><a href="#finding-F4">발견 6</a> · 관찰 · <b>뒷받침됨</b></span><br>관찰된 양상을 요약한 보조 결과: 2023–26년 10,000달러 미만 출력 구간의 유로 초과분은 0.19퍼센트포인트(0.12~0.27)로, 비교용 가상 통화 16개에서 얻은 값을 모두 웃돌았고 0.1퍼센트포인트 하한도 넘었습니다. 엔, 파운드, 위안에서는 어느 기간·금액 구간 조합도 이 기준을 충족하지 못했습니다.
- **F7** (major, segment 334): “우연만으로 예상한 것보다 얼마나 많았는지” frames the chart as showing how far each currency exceeded chance, even though some were within or below the chance range. The separate sentence “100개당 많아야 0.06개 더 나왔습니다” can then be read as an overall cap rather than the maximum among the made-up currencies.  
  Proposed fix: 2023년부터 2026년 11월까지의 비트코인 금액을 보여 주는 점 그래프입니다. 비교용 가상 통화 열여섯 개에서는 비트코인 금액 100개당 딱 떨어지는 경우가 우연만으로 많아야 0.06개 더 나왔습니다. 유로로 환산했을 때는 100개당 0.19개가 더 나와 이보다 훨씬 많았습니다. 위안과 엔은 우연으로 예상되는 범위 안에 있었고, 파운드는 그 범위보다 낮았습니다.
- **F8** (major, segment 339): “우연만으로 예상한 것보다 얼마나 많았는지” frames the chart as showing how far each currency exceeded chance, even though some were within or below the chance range. The separate sentence “100개당 많아야 0.06개 더 나왔습니다” can then be read as an overall cap rather than the maximum among the made-up currencies.  
  Proposed fix: 2023년부터 2026년 11월까지의 비트코인 금액을 보여 주는 점 그래프입니다. 비교용 가상 통화 열여섯 개에서는 비트코인 금액 100개당 딱 떨어지는 경우가 우연만으로 많아야 0.06개 더 나왔습니다. 유로로 환산했을 때는 100개당 0.19개가 더 나와 이보다 훨씬 많았습니다. 위안과 엔은 우연으로 예상되는 범위 안에 있었고, 파운드는 그 범위보다 낮았습니다.
- **F9** (major, segment 373): “유로가 처음에 크게 보였습니다” and “최근 유로가 … 범위 안에 들어갔습니다” leave the euro itself as the measured quantity. The English refers to the apparent excess of round euro amounts, not the size or value of the currency.  
  Proposed fix: 100분의 1 표본을 탐색할 때는 처음에 유로 초과분이 커 보였습니다. 처음에 보인 유로 패턴의 상당 부분은 측정 방법 자체가 만들어 낸 인위적 왜곡으로 드러났고, 이를 바로잡았습니다. 이어 더 엄격한 측정 방식으로 계산한 최근의 유로 초과분은 우연만으로 나올 수 있는 범위 안에 들었습니다.
- **F10** (critical, segment 373): “데이터를 살펴보기 전에 정한 규칙” can imply that the rule was fixed before any data were examined. The timing applies specifically to the 99% outside the discovery sample. “거기서” also leaves the scope of the stricter version’s non-rerun implicit.  
  Proposed fix: 탐색 표본을 제외한 나머지 99%의 데이터에는 그 99%를 살펴보기 전에 정해 둔 규칙을 적용했습니다. 이 데이터에서 2023년부터 2026년까지의 유로 초과분은 유로와 비교하기 위해 만든 가상의 환율에서 얻은 값들을 웃돌았지만, 그 차이는 작았습니다. 더 엄격한 측정 방식으로는 이 99%의 데이터를 다시 분석하지 않았습니다.
- **F1@r3** (major, segment 2): The standalone description leaves “트랜잭션” unexplained. This is specialist jargon in Korean, whereas “transactions” is an ordinary word in the English description.  
  Proposed fix: Replace “약 십억 건의 트랜잭션을 보면” with “약 십억 건의 트랜잭션(비트코인 이동 등의 기록)을 보면”.
- **F2@r3** (major, segment 106): “영어 제목에 적힌 기간에는” replaces the actual dates with a pointer to the English. The translated citation should state “2014–25” itself.  
  Proposed fix: Keep the linked English title and replace the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 더 자주 지출됐지만, 최근에는 그 차이가 줄었습니다]”.

## Could not verify

Nothing listed.
