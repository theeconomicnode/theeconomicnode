# Translation review: /ko/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c3800f18746bc5dcfef031d147faf502d74a7734d1072cb77c8602dfe3d492f1`; 33764 tokens in, 12098 out; about $0.19.

## Verdict

Only after the fixes below. The Korean needs to distinguish on-chain movement from payments, restore the study period in the translated citations, and clarify several measurement definitions and result labels before publication.

## Findings

- **F1** (major, segment 8): The filter label “지출” reads as monetary expenditure. The entries under it concern bitcoin moving on-chain, including moves that are not payments.  
  Proposed fix: Replace the button text “지출” with “비트코인 이동”, leaving the markup unchanged.
- **F2** (major, segment 17): “데이터와 양립하는” does not use the glossary’s “부합하다” and can read as mere coexistence rather than agreement with the data.  
  Proposed fix: 우리 연구에서는 과거의 여러 구간을 재표본추출해 얻은, 데이터에 부합하는 값의 범위를 뜻합니다. 참값이 그 범위 안에 있을 확률이 95%라는 뜻은 아닙니다.
- **F3** (major, segment 25): “연령 표준화 지출률” can read as an expenditure rate standardized by people’s ages. The age being standardized is the age composition of bitcoin coins.  
  Proposed fix: Replace the visible heading with “비트코인 코인 지출률(나이 구성을 맞춰 비교)”, leaving the markup unchanged.
- **F4** (major, segment 26): The link label “연령 표준화 지출률” carries the same ambiguity about whose age and what kind of spending are measured.  
  Proposed fix: 링크: 비트코인 코인 지출률(나이 구성을 맞춰 비교)
- **F5** (major, segment 27): The category “지출” suggests expenditure rather than the on-chain movement category.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F6** (major, segment 28): “코인” and “지출” lack their required first-use explanations. Also, “오래된 코인이 늘어도 지출이 줄어 보이지 않습니다” can imply that no reduction will show up whenever older coins increase. The English says that an increase in older coins does not itself get mistaken for less spending.  
  Proposed fix: 코인(비트코인의 개별 조각)이 지출되는 정도를 해마다 같은 기준으로 비교하는 방법입니다. 여기서 ‘지출된다’는 것은 코인이 옮겨졌다는 뜻이며, 반드시 누군가에게 지불했다는 뜻은 아닙니다. 오래된 코인과 생성된 지 얼마 안 된 코인의 비중을 각 연도에서 같게 맞춰, 오래된 코인이 늘었다는 이유만으로 지출이 줄어든 것처럼 보이지 않게 합니다.
- **F7** (major, segment 30): “나이만 반영한 값” sounds like a measure based on age alone. The calculation isolates a change in the mix of ages while keeping each age band’s spending rate at its base-period level.  
  Proposed fix: 나이 구성 변화만 반영한 값(aging-only)은 나이 구성만 바뀌고 각 구간의 지출률은 2013–16년 수준에 그대로 머물렀다면 나타났을 지출입니다.
- **F8** (major, segment 36): In the translated study title, “더 많이 지출되나요” can be read as asking about expenditure. The title asks about bitcoin moving, not necessarily being paid to someone.  
  Proposed fix: Replace only the bracketed translation with “[비트코인의 지출(이동)은 예전보다 늘었나요, 줄었나요?]”.
- **F9** (critical, segment 88): “비트코인의 대부분” leaves out “its”: the share is of the bitcoin in that particular coin, not of bitcoin in general. “사용된 것으로” also loses the defined classification as spent.  
  Proposed fix: 거스름돈이 생기면 그 코인에 들어 있던 비트코인의 대부분이 같은 소유자에게 남더라도 그 코인은 지출된 것으로 셉니다.
- **F10** (critical, segment 90): “연구가 다룬 기간에는” drops the explicit 2014–25 period from the Korean title. “더 많이 지출되었지만” can also sound like a comparison of expenditure totals.  
  Proposed fix: Replace only the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 활발히 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다]”.
- **F11** (major, segment 93): The standalone heading “코인(출력)” does not identify bitcoin. The glossary requires headings with “코인” to name bitcoin.  
  Proposed fix: Replace the visible heading with “비트코인 코인(출력)”, leaving the markup unchanged.
- **F12** (major, segment 94): “링크: 코인(출력)” omits bitcoin and does not identify the corrected heading.  
  Proposed fix: 링크: 비트코인 코인(출력)
- **F13** (major, segment 98): “1,000 sats 미만” is the first visible use of sats, but readers are not told what unit the exclusion uses until a later entry.  
  Proposed fix: 1,000 sats 미만의 코인은 우리 연구에서 제외합니다. sat 하나는 비트코인의 일억분의 일입니다.
- **F14** (major, segment 102): “더 많이 지출되나요” can make the linked study sound like it measures expenditure rather than on-chain movement.  
  Proposed fix: Replace only the bracketed translation with “[비트코인의 지출(이동)은 예전보다 늘었나요, 줄었나요?]”.
- **F15** (major, segment 105): “코인 크기 분류(달러)” does not name bitcoin and leaves “크기” open to a physical-size reading. The classes are defined by dollar value.  
  Proposed fix: Replace the visible heading with “비트코인 코인의 달러 가치별 분류”, leaving the markup unchanged.
- **F16** (major, segment 106): “코인 크기 분류(달러)” repeats the ambiguous heading in the link label.  
  Proposed fix: 링크: 비트코인 코인의 달러 가치별 분류
- **F17** (major, segment 108): “코인이 달러로 작은지, 중간인지, 큰지” obscures what is being classified: the dollar value of one coin.  
  Proposed fix: 코인 하나를 달러 가치에 따라 소액, 중간 금액, 고액으로 구분합니다.
- **F18** (major, segment 119): “크기 구간별 개수 회전율” does not tell a reader what is being counted or that the bands are based on coin amounts.  
  Proposed fix: Replace the visible heading with “금액 구간별 비트코인 코인 회전율(개수 기준)”, leaving the markup unchanged.
- **F19** (major, segment 120): “크기 구간별 개수 회전율” leaves the object counted and the grouping criterion unclear in the link label.  
  Proposed fix: 링크: 금액 구간별 비트코인 코인 회전율(개수 기준)
- **F20** (major, segment 121): The category “지출” suggests expenditure instead of bitcoin moving.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F21** (critical, segment 124): “한 해 동안 소진된 코인 수” does not attach the size band to the numerator and reads as a count for a single year. The numerator is the annualized count of coins used up from that band.  
  Proposed fix: 그 구간에서 소진된 코인 수를 연간 기준으로 환산한 뒤, 같은 구간의 연도별 일평균 미지출 코인 수를 여러 해에 걸쳐 평균한 값으로 나눕니다.
- **F22** (critical, segment 130): “연구가 다룬 기간” replaces 2014–25 in the Korean title, and “더 많이 지출되었지만” can be read as a comparison of expenditure totals.  
  Proposed fix: Replace only the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 활발히 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다]”.
- **F23** (major, segment 164): “확인 실행” does not clearly identify the run of the tests used for confirmation, which is the event before which the rules are locked.  
  Proposed fix: 확인을 위한 검정을 실행하기 전에 검정 방법, 정의, 통과 여부를 가르는 기준, 의미 있는 최소 효과를 정해 고정합니다. 가능한 경우 그 기록에 비트코인 네트워크에서 타임스탬프를 찍습니다.
- **F24** (critical, segment 166): “결과는 더 약합니다” can imply a smaller measured effect. The limitation concerns the strength of the evidence when the data have already been explored.  
  Proposed fix: 이미 탐색한 데이터를 사용했다면 연구에서 그 사실을 밝히며, 그 경우 결과를 뒷받침하는 증거는 더 약합니다.
- **F25** (critical, segment 181): “상쇄됩니다” states the consequence as a plain rule rather than retaining the English hypothetical “would cancel out”.  
  Proposed fix: 이 지표는 네트워크 전체를 봅니다. 서로 다른 채굴자들이 반대 방향으로 행동했다면 그 효과는 서로 상쇄됐을 것입니다.
- **F26** (major, segment 186): “타임스탬프의 이동” sounds like moving the timestamp itself. The measure is the deviation of the recorded time on the last block.  
  Proposed fix: Replace the visible heading with “난이도 재설정 전 마지막 블록의 타임스탬프 편차”, leaving the markup unchanged.
- **F27** (major, segment 187): “마지막 타임스탬프의 이동” repeats the misleading description of a deviation as movement of a timestamp.  
  Proposed fix: 링크: 난이도 재설정 전 마지막 블록의 타임스탬프 편차
- **F28** (critical, segment 189): “우리가 예상한 시각” presents the benchmark as a time the researchers actually predicted. “Than we would expect” refers to the time expected from the comparison, not to a past forecast.  
  Proposed fix: 두 주 구간의 마지막 블록에 찍힌 시각이 다른 블록을 기준으로 예상되는 시각보다 얼마나 더 늦었는지를 나타냅니다.
- **F29** (major, segment 201): On its own, “지출 시점의 평균 나이” sounds like the average age of people when they spend. The measure counts how long bitcoin coins had existed before they moved.  
  Proposed fix: Replace the visible heading with “비트코인 코인이 지출될 때까지 생성 후 평균 경과 일수”, leaving the markup unchanged.
- **F30** (major, segment 202): “지출 시점의 평균 나이” leaves the link label open to the same reading about people’s ages.  
  Proposed fix: 링크: 비트코인 코인이 지출될 때까지 생성 후 평균 경과 일수
- **F31** (major, segment 203): The category “지출” suggests expenditure instead of bitcoin moving.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F32** (critical, segment 212): The Korean title replaces 2014–25 with “연구가 다룬 기간”, and “더 많이 지출되었지만” can be read as a comparison of expenditure totals.  
  Proposed fix: Replace only the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 활발히 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다]”.
- **F33** (major, segment 228): “금액(1,000 sats)” can label a single amount of exactly 1,000 sats. The number specifies the step, so all qualifying multiples are included.  
  Proposed fix: Replace the visible heading with “비트코인 기준 1,000 sats 단위로 딱 떨어지는 금액”, leaving the markup unchanged.
- **F34** (major, segment 229): The link label “금액(1,000 sats)” likewise leaves the step open to being read as one exact amount.  
  Proposed fix: 링크: 비트코인 기준 1,000 sats 단위로 딱 떨어지는 금액
- **F35** (major, segment 242): “금액(10,000 sats)” can label a single amount of exactly 10,000 sats rather than the step used to classify multiples.  
  Proposed fix: Replace the visible heading with “비트코인 기준 10,000 sats 단위로 딱 떨어지는 금액”, leaving the markup unchanged.
- **F36** (major, segment 243): The link label “금액(10,000 sats)” likewise leaves the step open to being read as one exact amount.  
  Proposed fix: 링크: 비트코인 기준 10,000 sats 단위로 딱 떨어지는 금액
- **F37** (major, segment 259): “코인의 달러 가치가 … 코인의 비율로, 운만으로 나올 몫을 넘는 부분” makes it difficult to tell that the result is the observed share minus the share expected by chance.  
  Proposed fix: 달러 가치가 $20처럼 딱 떨어지는 금액에 가까운 코인의 비율에서, 우연히 그렇게 될 것으로 예상되는 비율을 뺀 값입니다.
- **F38** (major, segment 286): “통합이 아닙니다” does not say what is being combined or excluded, and “배치(batch)” substitutes unexplained jargon for the glossary’s “일괄”.  
  Proposed fix: 출력이 하나 또는 두 개인 트랜잭션을 말하며, 여러 코인을 합치는 통합 트랜잭션은 제외합니다. 이 형태는 트랜잭션이 어떻게 구성됐는지를 보여 줄 뿐, 그 목적을 알려 주지는 않습니다. 일괄 트랜잭션은 출력이 열 개 이상이며 별도로 보고합니다.
- **F39** (major, segment 293): “크기 구간” can be read as a band of physical sizes. The bands group coins by their bitcoin amounts.  
  Proposed fix: Replace the visible heading with “비트코인 코인의 금액 구간”, leaving the markup unchanged.
- **F40** (major, segment 294): “크기 구간” leaves the grouping criterion unclear in the link label.  
  Proposed fix: 링크: 비트코인 코인의 금액 구간
- **F41** (major, segment 295): The category “지출” suggests expenditure instead of bitcoin moving.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F42** (critical, segment 302): The Korean title omits 2014–25 in favor of “연구가 다룬 기간”; “더 많이 지출되었지만” can also suggest expenditure totals.  
  Proposed fix: Replace only the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 활발히 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다]”.
- **F43** (major, segment 310): “확인 실행” does not clearly say that the threshold is written down before the test is run for confirmation.  
  Proposed fix: Replace “확인 실행 전에, 동결된 프로토콜에 이 기준을 적어 둡니다.” with “확인을 위한 검정을 실행하기 전에 동결된 프로토콜에 이 기준을 적어 둡니다.”
- **F44** (major, segment 317): “개수 기준 지출률(기존 코인)” leaves bitcoin unnamed in a heading that refers to coins, and the count basis is less clear than it is when attached directly to coins.  
  Proposed fix: Replace the visible heading with “기존 비트코인 코인의 지출률(코인 개수 기준)”, leaving the markup unchanged.
- **F45** (major, segment 318): The link label “개수 기준 지출률(기존 코인)” does not identify bitcoin or clearly attach the count to coins.  
  Proposed fix: 링크: 기존 비트코인 코인의 지출률(코인 개수 기준)
- **F46** (major, segment 319): The category “지출” suggests expenditure instead of bitcoin moving.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F47** (major, segment 328): “더 많이 지출되나요” can make the linked study sound like it measures expenditure rather than on-chain movement.  
  Proposed fix: Replace only the bracketed translation with “[비트코인의 지출(이동)은 예전보다 늘었나요, 줄었나요?]”.
- **F48** (major, segment 331): “금액 기준 지출률(기존 코인)” does not name bitcoin, and “금액 기준” can be read as dollar value rather than the amount of bitcoin.  
  Proposed fix: Replace the visible heading with “기존 비트코인 코인의 지출률(비트코인 양 기준)”, leaving the markup unchanged.
- **F49** (major, segment 332): The link label “금액 기준 지출률(기존 코인)” leaves the value basis open to a dollar-value reading.  
  Proposed fix: 링크: 기존 비트코인 코인의 지출률(비트코인 양 기준)
- **F50** (major, segment 333): The category “지출” suggests expenditure instead of bitcoin moving.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F51** (major, segment 342): “더 많이 지출되나요” can make the linked study sound like it measures expenditure rather than on-chain movement.  
  Proposed fix: Replace only the bracketed translation with “[비트코인의 지출(이동)은 예전보다 늘었나요, 줄었나요?]”.
- **F52** (major, segment 345): “미결” can suggest a decision still pending rather than a completed test whose data did not settle the question. The fixed result label is “미해결”.  
  Proposed fix: Replace the visible labels with “뒷받침됨, 미해결, 배제됨”, leaving the markup unchanged.
- **F53** (major, segment 346): The link label “미결” does not identify the fixed result label “미해결”.  
  Proposed fix: 링크: 뒷받침됨, 미해결, 배제됨
- **F54** (critical, segment 350): “기준선에 걸쳐” can include a range that only touches the threshold; the English says that it crosses the threshold. “미결” also replaces the fixed result label.  
  Proposed fix: 미해결: 범위가 너무 넓거나 기준선의 양쪽에 걸쳐 있어 데이터로 결론을 내릴 수 없었습니다.
- **F55** (major, segment 352): “미결” again suggests a pending decision rather than the defined result “미해결”.  
  Proposed fix: 미해결은 효과가 없다는 뜻이 아닙니다. 우리가 알 수 없었다는 뜻입니다.
- **F56** (major, segment 363): “각 블록의 해당 백분위수 수수료율의 중앙값” obscures which values enter the median. The calculation takes one specified percentile per eligible block, then takes the median across those blocks.  
  Proposed fix: 난이도 주기마다 트랜잭션이 두 개 이상인 블록만 대상으로 삼습니다. 각 블록에서 지정된 백분위수(제10, 제50 또는 제90백분위수)의 수수료율을 구한 뒤, 그 블록별 값들의 중앙값을 냅니다. 수수료율은 블록 공간의 단위인 가상 바이트당 sats로 나타냅니다.
- **F57** (major, segment 373): “크기 구간별 금액 회전율” leaves the band criterion unclear and can make the value basis sound like a fiat amount. The turnover is measured in bitcoin by coin amount band.  
  Proposed fix: Replace the visible heading with “금액 구간별 비트코인 회전율(비트코인 양 기준)”, leaving the markup unchanged.
- **F58** (major, segment 374): “크기 구간별 금액 회전율” repeats the ambiguity about the bands and value basis in the link label.  
  Proposed fix: 링크: 금액 구간별 비트코인 회전율(비트코인 양 기준)
- **F59** (major, segment 375): The category “지출” suggests expenditure instead of bitcoin moving.  
  Proposed fix: Replace the category label “지출” with “비트코인 이동”.
- **F60** (critical, segment 376): “그 구간에 속한 전체 비트코인 양” can mean all bitcoin that fell into the band over the year, including bitcoin already spent. The denominator is the band’s unspent stock.  
  Proposed fix: 한 금액 구간에서 한 해 동안 지출된 비트코인 양을 그 구간의 미지출 코인에 들어 있는 비트코인 양으로 나눈 값입니다. 10은 한 해 동안 지출된 양이 그 미지출 비트코인 양의 열 배라는 뜻입니다.
- **F61** (major, segment 378): “그 구간이 매일 보유한” and “그 구간이 … 지출했다” make a classification group sound like a holder that spends bitcoin. The measure compares recorded amounts in that group.  
  Proposed fix: 한 해 동안 그 구간에서 지출된 sats를, 같은 구간의 미지출 코인에 들어 있는 sats의 일별 합계를 평균한 값으로 나눕니다. 회전율 10은 한 해 동안 지출된 양이 그 일평균 비트코인 양의 열 배라는 뜻입니다. 코인마다 열 번씩 옮겨졌다는 뜻은 아닙니다.
- **F62** (critical, segment 384): “연구가 다룬 기간” omits 2014–25 from the Korean title, and “더 많이 지출되었지만” can read as a comparison of expenditure totals.  
  Proposed fix: Replace only the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 활발히 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다]”.

## Could not verify

- Whether the bracketed Korean study titles match the titles used on the linked Korean study pages, which were not supplied.
- Whether the count of 29 entries matches the rendered page; the supplied segments show 22 entry headings.
- Whether the search, topic filters, letter navigation, entry links, and copy-citation buttons work on the rendered page; only segment text and markup were supplied.
