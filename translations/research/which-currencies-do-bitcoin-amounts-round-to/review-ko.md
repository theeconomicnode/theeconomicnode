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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation obscures the comparison in the description, implies that a person chose the currency unit, and misstates what the yuan exchange-rate check found. Several chart texts also need to say more clearly what was counted and compared.

- **F13** (critical, segment 2): “유로, 엔, 파운드, 위안보다” compares round dollar figures with the other currencies generally. The English compares round figures in dollars with round figures in each of those currencies.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액은 유로, 엔, 파운드, 위안으로 딱 떨어지는 값보다 달러로 딱 떨어지는 값에 훨씬 많이 몰렸습니다.
- **F14** (critical, segment 2): “고른 이” implies that a person made the choice and only their identity is unknown. The study does not establish that a person, rather than software, chose the currency unit.  
  Proposed fix: 통화 단위를 누가 또는 무엇이 정했는지는 알 수 없습니다.
- **F15** (major, segment 6): “모두 더하면” suggests adding up the monetary values. The point is to look at millions of amounts together and count how often they fall on particular values.  
  Proposed fix: 그런 사례를 한데 모아 보면, 50달러나 100유로처럼 특정 통화로 딱 떨어지는 값에 금액이 몰릴 수 있습니다.
- **F16** (major, segment 12): “바로 옆의 값” does not clearly identify the comparison as slightly smaller or larger amounts, and “초과분” can be read as an excess in monetary value rather than in the number of observations.  
  Proposed fix: <b>2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액은 달러로 딱 떨어지는 값에서 그보다 조금 작거나 큰 값에서보다 더 자주 나타났습니다. 유로, 엔, 파운드, 위안으로 딱 떨어지는 값에서는 주변 값과 비교한 초과 건수가 훨씬 적었습니다.</b>
- **F17** (major, segment 27): “이웃한 금액” leaves the comparison unclear in standalone alt text. “지어낸 환율” can suggest fabricated data rather than hypothetical rates used as a check, and the text does not say that these were the yuan’s own comparison rates.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 보여 주는 막대 차트입니다. 각 통화에서 딱 떨어지는 값에 해당하는 실제 건수에서 그보다 조금 작거나 큰 값을 바탕으로 예상한 건수를 빼면, 금액 100건당 달러 2.57건, 유로 0.19건, 위안 0.15건, 엔 −0.01건, 파운드 −0.09건입니다. 위안에 적용한 가상의 환율 16개 중 3개에서도 같거나 더 큰 초과분이 나왔으므로 위안 수치는 패턴으로 보지 않았습니다. 엔과 파운드에서는 초과분이 발견되지 않았습니다.
- **F18** (major, segment 33): “이웃한 금액” leaves the comparison unclear in standalone alt text. “지어낸 환율” can suggest fabricated data rather than hypothetical rates used as a check, and the text does not say that these were the yuan’s own comparison rates.  
  Proposed fix: 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 보여 주는 막대 차트입니다. 각 통화에서 딱 떨어지는 값에 해당하는 실제 건수에서 그보다 조금 작거나 큰 값을 바탕으로 예상한 건수를 빼면, 금액 100건당 달러 2.57건, 유로 0.19건, 위안 0.15건, 엔 −0.01건, 파운드 −0.09건입니다. 위안에 적용한 가상의 환율 16개 중 3개에서도 같거나 더 큰 초과분이 나왔으므로 위안 수치는 패턴으로 보지 않았습니다. 엔과 파운드에서는 초과분이 발견되지 않았습니다.
- **F19** (critical, segment 39): “3개가 같은 크기를 보였습니다” reports three exact ties. The check counted results at least as large as the observed yuan result. “환율 16개를 모두 넘어섰습니다” also makes the euro’s excess sound as though it was compared with exchange-rate values rather than with the results obtained using those rates.  
  Proposed fix: 유로의 0.19는 작지만, 점검을 위해 유로에 적용한 가상의 환율 16개에서 나온 초과분을 모두 웃돌았습니다. 위안의 0.15는 그렇지 못했습니다. 위안에 적용한 가상의 환율 16개 중 3개에서는 이와 같거나 더 큰 초과분이 나왔습니다.
- **F20** (critical, segment 66): “그 크기 구간 금액 중의 비율” can be read as a share of monetary value. The denominator for 0.04 is the number of amount observations in that size range.  
  Proposed fix: 30,000달러 이상 구간의 0.04는 그 구간에 속하는 금액의 전체 건수를 기준으로 한 비율이지, 그 구간에서 딱 떨어지는 금액의 건수 자체가 아닙니다.
- **F21** (major, segment 114): “짧은 이메일을 보냅니다” leaves the quantity implicit where the English explicitly promises one email each Monday. In the privacy promise, bare “주소” can be read as a postal address.  
  Proposed fix: 매주 월요일, 그 주의 새로운 비트코인 연구를 담은 짧은 이메일 한 통을 보냅니다. 한 번의 클릭으로 구독을 해지할 수 있습니다. 이메일 주소는 절대 판매하지 않습니다.
- **F22** (major, segment 310): “달러 금액은 … 비트코인에서” makes the standalone title sound as if dollar amounts appeared inside Bitcoin. The chart counts Bitcoin amounts whose dollar equivalents were round.  
  Proposed fix: 비트코인 금액 가운데 50달러처럼 달러로 딱 떨어지는 금액은 해마다 예상보다 더 많았습니다
- **F23** (major, segment 311): “이웃한 금액과 비교한 딱 떨어지는 달러 금액” can be read as a comparison of monetary values. The chart compares how often amounts fell on round dollar figures with how often they fell just above or below those figures.  
  Proposed fix: 달러로 딱 떨어지는 금액과 그보다 조금 작거나 큰 금액의 건수 비교, 연도별, 2020년부터 2026년 11월까지
- **F24** (major, segment 312): “유로로 딱 떨어지는 금액의 선은 0.4개 미만” reads like a raw count. The euro line uses the same excess-per-100 scale as the dollar line.  
  Proposed fix: 유로로 딱 떨어지는 금액의 초과분은 금액 100개당 0.4개 미만입니다. 2020~2022년의 점은 이 방법이 그 기간의 유로 결과를 왜곡하기 때문에 해석할 수 없습니다.
- **F25** (major, segment 315): “유로로 딱 떨어지는 금액의 선은 0.4개 미만” reads like a raw count. The euro line uses the same excess-per-100 scale as the dollar line.  
  Proposed fix: 유로로 딱 떨어지는 금액의 초과분은 금액 100개당 0.4개 미만입니다. 2020~2022년의 점은 이 방법이 그 기간의 유로 결과를 왜곡하기 때문에 해석할 수 없습니다.
- **F26** (major, segment 334): “환율 16개를 모두 넘었습니다” and “환율보다 낮았습니다” compare the measured excess with exchange-rate values rather than with the excess obtained under those rates. “지어낸 환율” also departs from the reviewed chart’s clearer “가상의 환율”.  
  Proposed fix: 점검을 위해 통화마다 가상의 환율 16개를 적용해 다시 검정했습니다. 유로의 초과분은 100개당 0.19개로, 유로에 적용한 가상의 환율 16개에서 나온 결과를 모두 웃돌았습니다. 위안과 엔은 각 통화에 적용한 가상의 환율에서 나온 결과를 모두 웃돌지는 못했고, 파운드는 파운드에 적용한 가상의 환율에서 나온 결과보다 낮았습니다.
- **F27** (major, segment 339): “환율 16개를 모두 넘었습니다” and “환율보다 낮았습니다” compare the measured excess with exchange-rate values rather than with the excess obtained under those rates. “지어낸 환율” also departs from the reviewed chart’s clearer “가상의 환율”.  
  Proposed fix: 점검을 위해 통화마다 가상의 환율 16개를 적용해 다시 검정했습니다. 유로의 초과분은 100개당 0.19개로, 유로에 적용한 가상의 환율 16개에서 나온 결과를 모두 웃돌았습니다. 위안과 엔은 각 통화에 적용한 가상의 환율에서 나온 결과를 모두 웃돌지는 못했고, 파운드는 파운드에 적용한 가상의 환율에서 나온 결과보다 낮았습니다.
- **F28** (major, segment 368): “어떤 국가 단위” can suggest a country-level grouping rather than the national currency unit in which some amounts may have been set.  
  Proposed fix: 비트코인의 공개 기록을 보면 누구의 신원도 모르는 상태에서 일부 금액이 어느 나라의 통화 단위로 정해졌을 수 있는지에 대한 단서를 찾을 수 있습니다.
- **F29** (major, segment 368): “일부 금액을 보내는 사람이나 소프트웨어가 달러로 정했을” can attach “일부 금액” to the act of sending, leaving unclear what was set in dollars. The hypothesis is about how some amounts were set, regardless of who or what set them.  
  Proposed fix: 이는 일부 금액이 달러로 정해졌을 가능성과 부합합니다. 그렇다면 보낸 사람이 정했는지 소프트웨어가 정했는지는 기록만으로 알 수 없습니다.

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 103 reverses which study provides context for the other.

- **F30** (major, segment 103): “맥락을 제공하는 연구:” labels the linked study as the one that provides context. “Gives context to:” means the current study provides context for the linked study.  
  Proposed fix: <b>이 연구는 다음 연구에 맥락을 제공합니다:</b>

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Korean rendering of the linked study title in segment 107 omits the study period and specifies a comparison and a measure that the English title leaves implicit. Segments 380 and 381 need no changes.

- **F31** (critical, segment 107): The bracketed Korean title omits “In 2014–25.” It also renders “were spent more” as “작은 코인보다 더 자주 지출되었지만,” explicitly making the claim about frequency and naming small coins as the comparison group. The English title specifies neither.  
  Proposed fix: Replace only the bracketed Korean title with: [2014–25년에 큰 비트코인 코인이 더 많이 지출되었지만, 최근에는 그 차이가 줄었습니다]
