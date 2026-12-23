# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c6f0bc11d46fb609bb7535c3ba4314ba01c508b59623f3456fd1a5c897af7cb9`; 25400 tokens in, 10596 out; about $0.16.

Segments reviewed this round: [5, 8, 11, 12, 13, 14, 15, 22, 23, 24, 25, 27, 30, 31, 32, 33, 35, 37, 38, 40, 44, 53, 55, 61, 79, 83, 87, 90, 95, 96, 101, 104, 108, 134, 137, 174, 181, 182, 185, 188, 191, 243, 244, 266, 269, 275, 277, 291, 296, 297, 298, 299, 303, 308] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. Several passages blur which measurements are being compared, how the dollar share is estimated, or what the study can infer. The standalone comparison text also needs plainer wording for the two bitcoin rounding steps.

## Findings

- **F1** (critical, segment 5): “무엇의 값이었는지도” says the record does not identify what the amount was the price of. That implies it was a price. The English says the record does not tell us what anything cost.  
  Proposed fix: 이 기록만으로는 그 금액이 어느 경우에 해당하는지, 어떤 물건이나 서비스의 가격이 얼마였는지 알 수 없습니다.
- **F2** (major, segment 11): “성긴 비트코인 간격에 맞는” and “촘촘한 비트코인 간격에 맞는” do not tell a cold reader that the two comparisons count multiples of larger and smaller bitcoin units.  
  Proposed fix: 2025년에 작은 비트코인 코인(100달러 미만)은 달러로 환산한 값이 딱 떨어지는 경우가 많았습니다. 큰 비트코인 단위의 배수로 딱 떨어지는 경우는 그보다 적었지만, 작은 비트코인 단위의 배수로 딱 떨어지는 경우는 달러 기준만큼 많았습니다.
- **F3** (critical, segment 12): “이보다 적지 않았습니다” can refer to the immediately preceding coarse-step frequency. The fine-step frequency is being compared with the dollar frequency.  
  Proposed fix: 지난해 작은 비트코인 코인 가운데 달러로 환산한 값이 딱 떨어지는 경우는 큰 비트코인 단위의 배수로 딱 떨어지는 경우의 약 두 배였습니다. 작은 비트코인 단위의 배수로 딱 떨어지는 경우는 달러 기준보다 적지 않았습니다.
- **F4** (major, segment 13): “열 달러어치 비트코인 간격으로 보면 … 더 많았습니다” sounds like a way of viewing the dollar result, without explicitly naming the frequency it exceeded.  
  Proposed fix: 2025년에는 달러로 딱 떨어지는 경우가 열 달러어치 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았습니다. 소액 가운데 한 달러어치 비트코인 단위의 배수로 딱 떨어지는 비율은 5.6%로, 달러로 딱 떨어지는 비율보다 낮지 않았습니다.
- **F5** (major, segment 14): “성긴 비트코인 간격에 맞는” and “촘촘한 비트코인 간격에 맞는” leave the two bitcoin criteria unexplained in this short comparison.  
  Proposed fix: 금액이 큰 비트코인 코인에서는 반대였습니다. 2025년에 작은 비트코인 코인(100달러 미만)은 달러로 환산한 값이 딱 떨어지는 경우가 큰 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았지만, 작은 비트코인 단위의 배수로 딱 떨어지는 경우보다는 많지 않았습니다.
- **F6** (major, segment 15): “성긴 비트코인 간격에 맞는” leaves the criterion opaque, and “그만큼” can point to the coarse-step count rather than the dollar count that the fine-step count matched.  
  Proposed fix: 단서이지 입증은 아닙니다. 2025년에 작은 비트코인 코인(100달러 미만)은 달러로 환산한 값이 딱 떨어지는 경우가 큰 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았습니다. 작은 비트코인 단위의 배수로 딱 떨어지는 경우는 달러 기준만큼 많았습니다.
- **F7** (major, segment 23): “초기 연도와 최근 연도의 평균” can be read as one average across both sets of years. The chart shows a separate average for each period.  
  Proposed fix: 작은 비트코인 단위의 배수로 딱 떨어지는 소액 코인의 연도별 비율과 초기·최근 각 기간의 연간 비율 평균
- **F8** (major, segment 30): “그 단계의 약 사분의 삼은 달러에서 나옵니다” obscures what the fraction refers to. It is the contribution of the rise in the dollar share to the change in the gap from 2024 to 2025.  
  Proposed fix: 2024년에서 2025년 사이의 마지막 격차 변화에는 두 비율이 모두 영향을 미쳤습니다. 달러 기준 비율은 2.3퍼센트포인트 올랐고 비트코인 기준 비율은 0.7퍼센트포인트 떨어졌으므로, 그 격차 변화의 약 사분의 삼은 달러 기준 비율의 상승분에 해당합니다.
- **F9** (major, segment 33): “0.0001 비트코인의 배수, 약 10달러어치로 딱 떨어짐” can read as two criteria or as a requirement to land near $10. About $10 is the value of one 0.0001-bitcoin step.  
  Proposed fix: 각 금액 구간에서 파란색(달러로 딱 떨어지는 비율)과 주황색을 비교하십시오. 진한 주황색 막대는 0.0001 비트코인(약 10달러어치)의 배수로 딱 떨어지는 비율이고, 더 옅은 막대는 0.00001 비트코인의 배수로 딱 떨어지는 비율입니다.
- **F10** (critical, segment 37): “두 지표의 차이는 … 생기고 있을 수 있습니다” makes the hypothesis about why a difference exists. The English is about why the measures may be changing relative to each other.  
  Proposed fix: 두 지표 사이의 격차가 변하는 것은 사람들의 행동이 아니라 측정 방식 자체 때문일 수 있습니다.
- **F11** (major, segment 55): “달러로 딱 떨어지는 금액으로 확인된 개수가 아닙니다” blurs the distinction between an estimated share and a count of individual outputs identified as dollar-round.  
  Proposed fix: 보고하는 비율은 인접 구간을 바탕으로 한 추정치이며, 달러로 딱 떨어진다고 개별적으로 식별한 출력의 개수를 센 값이 아닙니다.
- **F12** (major, segment 79): “달러로 딱 떨어진다는 것은 … 우연 기준선을 뺀 값입니다” makes the adjustment sound like a property of an individual output. The adjustment is made to the aggregate count, after identifying outputs in the target band.  
  Proposed fix: 달러 기준으로는 일별 종가로 환산한 금액이 기준 금액인 (1, 2, 2.5 또는 5) × 10ⁿ 미국 달러의 ±1% 이내에 드는 출력을 셉니다. 이 집계에서 기준 금액으로부터 3–5% 떨어진 구간을 바탕으로 추정한 우연 기대 건수를 뺍니다.
- **F13** (critical, segment 101): “어느 것도 식별하지 못했으며” implies an unsuccessful identification attempt; the English states only that none of the possible sources is identified here. The subjectless “가격 책정의 증거도 아닙니다” also leaves unclear that the rounding itself is not pricing evidence.  
  Proposed fix: 이 분석에서 식별된 원인은 없으며, 대액 출력의 금액이 비트코인으로 딱 떨어진다는 사실은 가격 책정의 증거가 아닙니다.
- **F14** (major, segment 104): “그것을 충전하거나 정산하는” makes the payments themselves sound like something that is recharged. The visible transactions supply the funds or settle the payments.  
  Proposed fix: 라이트닝을 통한 지불이나 수탁 계정 안의 지불은 체인에서 하나하나 보이지 않으며, 그런 지불에 쓸 자금을 넣거나 지불을 정산하는 트랜잭션만 보입니다.
- **F15** (critical, segment 108): “시점은 토큰 프로토콜과 맞아떨어지지만” suggests an exact timing match rather than compatibility. “소액 출력 수 가운데 … 초과분” also makes it unclear that the no-rounding assumption applies to individual outputs, not to the excess count as a number.  
  Proposed fix: 증가 시점은 토큰 프로토콜의 활동 시기와 부합하지만, 이 데이터로는 토큰 출력을 식별할 수 없습니다. 2022년 수준을 넘어선 초과분에 해당하는 출력이 하나도 비트코인으로 딱 떨어지지 않는다고 가정해도 감소는 유지됩니다.
- **F16** (critical, segment 134): “10,000 sats 격자에 해당하지 않게 된” can mean outputs that ceased to be exact multiples. The missing estimate concerns outputs that became too small even to qualify for the test.  
  Proposed fix: 금액이 10,000 sats 미만이어서 이 기준을 아예 통과할 수 없게 된 소액 출력이 얼마나 되는지, 달러 기준의 하한보다 작은 출력이 얼마나 되는지에 대한 추정은 이 페이지에 없습니다.
- **F17** (major, segment 137): “우연 배경” and “균등 우연 보정” obscure what is subtracted. The comparison is between a dollar share adjusted for expected chance matches and an unadjusted bitcoin share; the alternative subtracts chance-match shares for bitcoin too.  
  Proposed fix: 또 달러 비율에서는 우연히 기준에 맞을 것으로 예상되는 비율을 뺐지만, 비트코인 비율은 보정하지 않은 값입니다. 프로토콜에 따라 sats 기준에 우연히 맞을 확률을 균등분포로 계산해 그 비율(10,000 sats 기준에서는 0.01%, 1,000 sats 기준에서는 0.1%)을 빼도 어떤 결과도 뒤집히지 않습니다.
- **F18** (critical, segment 182): “대표 수치 옆에” changes the disclosure location from next to the headline to next to a headline figure. The English does not say there is a number in the headline or tie the disclosure to such a number.  
  Proposed fix: 1,000 sats 결과는 제목 옆에 밝히며
- **F19** (major, segment 182): “기술적이거나 탐색적” is likely to be read as “technical or exploratory.” The English distinguishes descriptive calculations from exploratory ones and excludes both from the outcome classification.  
  Proposed fix: 이 페이지에서 큰 간격의 기준으로 한 계산과 그 밖의 추가 계산은 결과를 서술하거나 탐색하기 위한 것이며, 결과 유형을 정하는 데 쓰이지 않습니다.
- **F20** (major, segment 185): “기술적 인공물 검토” reads as a review of artificial objects or artefacts in the data, rather than a review of the technical work products.  
  Proposed fix: 기술 산출물 검토에서는 실행 결과를 한 줄씩 점검했고, 이어서 별도의 AI 레드팀이 프로토콜, 코드, 실행 결과에 비추어 페이지 초안을 검토했습니다.
- **F21** (major, segment 185): “토큰 민감도” can sound like a property of the tokens themselves, and “양방향 편향 목록” can suggest every bias acts in both directions. These are a sensitivity analysis involving token outputs and a list of biases that can push the result either way.  
  Proposed fix: 두 검토에서 이 페이지에 추가한 한계는 2023년의 인스크립션, 토큰 출력에 대한 민감도 분석, 고정된 sat 간격, 딱 떨어지는 달러 가격 근처에서의 이중 집계, 그리고 결과를 어느 쪽으로든 치우치게 할 수 있는 요인의 목록입니다.
- **F22** (major, segment 188): “성긴 비트코인 간격에 맞는 코인” does not explain the comparison in a standalone chart title. The reader needs to know that it counts coins whose amounts are multiples of a larger bitcoin unit.  
  Proposed fix: 해마다 금액이 작은 비트코인 코인 100개당, 달러로 딱 떨어지는 코인이 큰 비트코인 단위의 배수로 딱 떨어지는 코인보다 몇 개 더 많았나요?
- **F23** (major, segment 191): “두 번째 막대는 평온한 날만 센 것입니다” sounds as if the bar counts days. It shows the difference between shares using only observations from calm days. “우열 판정 불가” then repeats the inconclusive label without preserving the explanation that the shares were too close to call.  
  Proposed fix: 각 연도의 두 번째 막대는 평온한 날의 데이터만으로 계산한 비율 차이입니다. 평온한 날에는 2020–22년에 달러가 앞섰고, 2023–24년에는 두 비율이 너무 비슷해 어느 쪽이 앞섰는지 결론을 내릴 수 없었습니다. 따라서 이 연구의 시작 연도 판정 규칙에 따르면, 관찰된 연도 내에서 달러의 우위가 이어지기 시작한 해는 2025년입니다.
- **F24** (critical, segment 191): “모든 날에서 비트코인이 앞섰습니다” reads as a lead on each individual day. The result is for the all-days sample taken together.  
  Proposed fix: 1,000 sats 기준으로는 2025년의 모든 날을 합쳐 비교했을 때 비트코인이 앞섰습니다(평온한 날만 따로 검정하지는 않았습니다).
- **F25** (critical, segment 243): “모든 날에서는 비트코인이 앞섭니다” can be read as a day-by-day claim. The 2020 contrast is between the calm-day subset and the pooled all-days sample.  
  Proposed fix: 2020년에는 평온한 날만 모아 비교하면 달러가 앞서지만, 모든 날을 합쳐 비교하면 비트코인이 앞섭니다.
- **F26** (critical, segment 244): “달러가 2025년부터 이후 모든 연도에서 처음 앞서며” can mean 2025 was the first dollar lead at all. It was the first year of an uninterrupted lead through the observed period; this paragraph also reports earlier leads.  
  Proposed fix: 통합을 제외한 모든 형태를 합치면, 관찰 기간 내에서 달러 우위가 이어지기 시작한 첫해는 2025년입니다. 모든 날을 합친 비교(3.66% 대 2.34%)와 평온한 날만 모은 비교(4.74% 대 2.30%)에서 모두 그렇고, 구성 경고는 발생하지 않습니다.
- **F27** (major, segment 266): “달러 쪽은 우연을 뺀 값으로” does not say what is subtracted. The method subtracts expected chance matches from the dollar count, not “chance” itself.  
  Proposed fix: 이 연구에서는 같은 출력에 두 기준을 적용했습니다. 달러 기준 집계에서는 우연히 기준에 맞을 것으로 예상되는 출력 수를 뺐습니다. 2010년부터 모든 블록을 대상으로 트랜잭션 형태와 금액 규모를 나눠 분석했고, 확인을 위한 분석을 실행하기 전에 예측을 고정하고 타임스탬프를 찍었습니다. 가격 변동의 영향을 살피기 위해 평온한 날만 따로 비교하는 점검도 했습니다.
- **F28** (major, segment 275): In “놓치는 달러로 딱 떨어지는 금액이 적은,” “놓치는” appears to modify “달러.” This obscures the reason for the check: smaller price moves cause fewer dollar-round amounts to be missed, but do not eliminate misses.  
  Proposed fix: 탐지 문제를 살펴보려면 가격 변동이 작은 날에 비교를 반복합니다. 이런 날에는 달러로 딱 떨어지는 금액이 집계에서 빠지는 경우가 더 적지만, 전혀 없는 것은 아닙니다.
- **F29** (critical, segment 291): “각 집단은 2025년의 날들을 가장 평온한 날부터 가장 변동이 큰 날까지 묶은 것” can mean that each group mixes days across the full volatility range. Each group is a separate set of days, and the groups are ordered by volatility.  
  Proposed fix: <b>읽는 방법:</b> 각 집단은 2025년의 날들을 가격 변동폭에 따라 나눈 한 구간입니다. 집단은 변동폭이 가장 작은 날들부터 가장 큰 날들까지 순서대로 놓여 있습니다. 파란색은 달러로 딱 떨어지는 비율(우연히 기준에 맞을 것으로 예상되는 비율을 뺀 값)이고, 주황색은 정확히 10,000 sats의 배수인 비율입니다.
- **F1@r2** (major, segment 2): The standalone description uses “동결한 예측을 … 블록으로 검정했습니다,” which makes a straightforward test of predictions sound like unexplained technical procedure.  
  Proposed fix: 소액의 비트코인 금액은 요즘 달러로 딱 떨어질까요, 비트코인으로 딱 떨어질까요? 데이터를 열어 보기 전에 예측을 확정해 두고, 2010년부터의 모든 블록을 분석해 그 예측이 맞는지 살펴봤습니다.

## Could not verify

- First-use glosses across the full page, including whether 체인 is glossed where it first appears, because intervening segments were omitted.
- Whether the translated links to section headings reproduce the exact headings at their destinations.
- Which short strings marked only as “text” are reused as standalone titles, descriptions, or captions, where that role is not apparent from the excerpt.
