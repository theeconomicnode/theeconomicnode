# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3af6db2dcd7b55cd25508704ea3145a502a7392d54e914a3595578e6e0e1b942`; 18927 tokens in, 11572 out; about $0.15.

Segments reviewed this round: [1, 2, 4, 6, 9, 12, 14, 23, 24, 25, 30, 47, 70, 84, 89, 120, 125, 133, 134, 152, 161, 164, 172, 188, 196, 201, 234, 240, 241, 246, 247, 252, 270, 278, 299, 300, 303, 304, 308, 320] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The remaining issues include changes to what the charts measure, how the validation was timed, and how the study presents unanswered questions. The ambiguous chart scale should also be checked against the chart before publication.

## Findings

- **F1** (major, segment 1): The standalone title inserts the noun gloss into the verb in “지출(옮겨짐)됩니까,” producing an unnatural construction where readers need a clear explanation that spending means movement, not necessarily a payment.  
  Proposed fix: 비트코인은 예전보다 더 많이 지출됩니까, 덜 지출됩니까? (여기서 지출은 비트코인이 옮겨지는 것을 뜻합니다.)
- **F2** (major, segment 2): In the standalone description, “지출(옮겨짐)되었습니다” interrupts the verb with a noun gloss instead of clearly explaining the measured movement.  
  Proposed fix: 최근 작은 코인(비트코인이 적게 담긴 개별 조각)은 2013–16년의 같은 나이 코인보다 더 자주 지출되었습니다. 여기서 지출은 비트코인이 옮겨졌다는 뜻입니다. 지출된 비트코인 양은 줄었고, 그 감소분 중 코인의 나이로 얼마만큼을 설명할 수 있는지는 확정되지 않았습니다.
- **F3** (major, segment 24): “코인에 담긴 비트코인 양에 따라, 2013–16년보다 얼마나 더 자주 지출되었는지” omits what was spent more often. Read alone, it can be taken as referring to the amount of bitcoin rather than to the coins.  
  Proposed fix: 코인에 담긴 비트코인 양에 따라, 코인이 2013–16년보다 얼마나 더 자주 지출되었는지
- **F4** (major, segment 25): “코인당 연간 지출 횟수가 … 같은 나이 코인과 얼마나 달랐는지” compares a frequency with coins and replaces the signed comparison “how many more times” with “how different.” The standalone alt text does not clearly say what a positive difference means.  
  Proposed fix: 코인에 담긴 비트코인 양에 따라, 2013–16년의 같은 나이 코인보다 코인당 한 해에 몇 번 더 지출되었는지 보여 줍니다.
- **F5** (major, segment 30): “코인당 연간 지출 횟수가 … 같은 나이 코인과 얼마나 달랐는지” compares a frequency with coins and loses the direction of “how many more times,” which is needed to interpret the chart’s positive values.  
  Proposed fix: 코인에 담긴 비트코인 양에 따라, 2013–16년의 같은 나이 코인보다 코인당 한 해에 몇 번 더 지출되었는지 보여 줍니다.
- **F6** (critical, segment 70): “여전히 알 수 없습니다” states an inability to tell, where the English leaves who moved the coins and why as an open question.  
  Proposed fix: 따라서 누가 코인을 옮겼고 왜 옮겼는지는 여전히 답이 나오지 않은 질문입니다.
- **F7** (critical, segment 84): “그해의 더 뒤쪽 달들” can mean later months of the calendar year in which the coin was created. The English refers to later months of the coin’s first year after creation.  
  Proposed fix: 코인이 생성된 뒤 첫 일 년 안에서 지출 시점이 생성 직후 몇 주에서 생성 후 몇 달이 지난 때로 옮겨 갔습니까?
- **F8** (major, segment 120): “구성 고정 속도” can read as the speed of fixing a mix. It does not clearly identify the measure that is about 18% lower: value velocity with the coin-age mix held fixed.  
  Proposed fix: 코인의 나이 구성을 고정했을 때의 가치 기준 지출 속도는 약 18% 낮지만, 구간은 25% 기준값을 가로지름
- **F9** (critical, segment 125): Immediately after “누적 발행량,” “발행 후” can refer to bitcoin issuance rather than publication of the study. The clause also adds the specific unremoved-spending diagnosis that this English segment does not give.  
  Proposed fix: 스톡 합계는 각 분기 시작 시점까지의 누적 발행량과 대조하지 않았습니다. 연구가 공개된 뒤 실시한 그 대조에서 2009년 데이터의 로더 오류가 발견되었습니다.
- **F10** (major, segment 152): “로더를 바로잡은 보완 자료” can be read as a supplement that fixes the loader itself. The English lists a separate published companion whose results reflect the loader correction.  
  Proposed fix: 로더 오류를 바로잡아 다시 산출한 별도 자료
- **F11** (critical, segment 172): “분기 시작 시점의 출력을 정확히 집계” makes exactness a claim about how outputs were tallied. The English says the comparison uses the exact quarter-start times, rather than a proxy for those times.  
  Proposed fix: 기간별 가치 기준 지출 속도(정확한 분기 시작 시점 기준)
- **F12** (major, segment 240): “27가지 분석 설정” replaces the chart’s 27 groupings with a generic label. On its own, the title no longer says what varies across the 27 comparisons.  
  Proposed fix: 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것으로 설명할 수 있는 비트코인 지출 감소분의 비중: 코인을 나이별로 묶는 27가지 방식
- **F13** (critical, segment 241): “나이별로 묶는 방식 등을 달리한 27가지 분석 설정” suggests that factors besides age grouping vary. The English defines each dot as one of 27 ways of grouping coins by age.  
  Proposed fix: 코인을 나이별로 묶는 27가지 방식을 각각 점 하나로 나타낸 그래프입니다.
- **F14** (major, segment 246): “서로 다른 기준 기간 세 가지” describes three reference periods without saying that they are the starting periods. That distinction tells readers what the dots represent.  
  Proposed fix: 점: 비교의 출발점으로 삼은 세 기간. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F15** (critical, segment 247): “나이별로 묶는 방식 등을 달리한 27가지 분석 설정” adds unspecified changes to the analysis settings. The English says each of the 27 dots represents a way of grouping coins by age.  
  Proposed fix: 코인을 나이별로 묶는 27가지 방식을 각각 점 하나로 나타낸 그래프입니다.
- **F16** (major, segment 252): “서로 다른 기준 기간 세 가지” does not identify the three periods as starting periods, which is what distinguishes the dots in the English label.  
  Proposed fix: 점: 비교의 출발점으로 삼은 세 기간. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F17** (major, segment 303): “나이를 먹습니다” and “어린 코인” describe coins as living things. Here the distinction is between time elapsed since creation and a transaction making old coins appear newly created in the record.  
  Proposed fix: 둔화와 관련해서는, 분실된 코인이 생성된 뒤 경과한 시간은 누구의 선택과도 무관하게 늘어납니다. 대형 수탁 기관이 자기 코인을 옮기면 기록상 오래된 코인이 생성된 지 얼마 안 된 것처럼 보입니다.
- **F18** (critical, segment 304): “여전히 알 수 없습니다” turns the open question about who moved the coins and why into a statement that it cannot be determined.  
  Proposed fix: 따라서 누가 코인을 옮겼고 왜 옮겼는지는 여전히 답이 나오지 않은 질문입니다.
- **F16@r1** (major, segment 101): The Korean title in brackets, “큰 코인이 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다”, omits the study period. The date survives only in the English half of the bilingual citation.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]
- **F17@r1** (major, segment 105): The Korean title in brackets again drops “2014–25” from the cited title, leaving Korean readers without the period in the translated label.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]

## Could not verify

- Segment 201: “the larger of the other two” can refer to the larger estimated difference or to the larger coin-size group. The Korean selects the former; the underlying comparison was not supplied.
- Segment 234: The referenced chart’s Korean heading was not supplied, so I could not check whether the quoted title matches it.
- Segments 270 and 278: “jumps by ten at each gridline” does not unambiguously distinguish an increment of ten from a tenfold increase. The Korean specifies a tenfold increase; the chart axis was not supplied.
