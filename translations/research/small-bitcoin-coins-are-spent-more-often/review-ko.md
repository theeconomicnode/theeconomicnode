# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `31d66c1d8dc8a3ef02e00604559d9fe397787c9fbf9f45a448dde3778981d880`; 48163 tokens in, 12710 out; about $0.22.

## Verdict

Only after the fixes below. The translation changes the comparison group for the +0.22 result and gives the wrong scale in two chart descriptions. Several standalone texts also blur the distinction between the number of coins moved and the amount of bitcoin moved.

## Findings

- **F1** (major, segment 1): “비트코인의 지출(옮겨짐)” leads with a term normally read as monetary outlay and gives only a fragment as its gloss. As a standalone title, it does not clearly say that moving bitcoin counts as spending.  
  Proposed fix: 비트코인은 예전보다 더 많이 지출됩니까, 덜 지출됩니까? (여기서 지출은 옮겨졌다는 뜻입니다.)
- **F2** (major, segment 2): “작은 비트코인 코인” does not tell a standalone reader that a coin is a separate piece of bitcoin and that small refers to the amount it contains. “나이로 설명되는 몫” also leaves implicit that the share is of the decline in the amount moved.  
  Proposed fix: 최근 작은 코인(비트코인이 적게 담긴 개별 조각)은 2013–16년에 같은 나이였던 코인보다 더 자주 지출되었습니다. 지출은 옮겨졌다는 뜻입니다. 지출된 비트코인 양은 줄었으며, 그 감소분 중 코인의 나이로 설명할 수 있는 비중은 확정되지 않았습니다.
- **F3** (major, segment 4): The repeated headline uses “비트코인의 지출(옮겨짐)”, which reads first as an amount of money paid out rather than bitcoin being moved.  
  Proposed fix: 비트코인은 예전보다 더 많이 지출됩니까, 덜 지출됩니까? (여기서 지출은 옮겨졌다는 뜻입니다.)
- **F4** (major, segment 6): “비트코인에서 나오는 지출은 느려졌” can read as outlays taking longer to go through. The English says the rate of spending from bitcoin that already existed declined.  
  Proposed fix: 그래서 살펴보았습니다. 이미 존재하던 비트코인에서 지출되는 비율은 실제로 낮아졌지만, 지출이 멈추지는 않았습니다. 그리고 작은 코인은 더 자주 지출되었습니다.
- **F5** (major, segment 9): The standalone finding uses “비트코인의 작은 코인” and “지출” without making clear that the coins are individual pieces containing small amounts of bitcoin and that spending need not be a payment.  
  Proposed fix: <b>최근 작은 코인(비트코인이 적게 담긴 개별 조각)은 2013–16년에 같은 나이였던 코인보다 더 자주 지출됩니다. 여기서 지출은 옮겨졌다는 뜻입니다. 반면 전체적으로 지출되는 비트코인 양은 예전보다 적고, 그 이유는 확정되지 않았습니다.</b>
- **F6** (major, segment 12): The standalone summary repeats “비트코인의 작은 코인” and “지출” without making clear what is small or that the measurement counts moves, not necessarily payments.  
  Proposed fix: 최근 작은 코인(비트코인이 적게 담긴 개별 조각)은 2013–16년에 같은 나이였던 코인보다 더 자주 지출됩니다. 여기서 지출은 옮겨졌다는 뜻입니다. 반면 전체적으로 지출되는 비트코인 양은 예전보다 적고, 그 이유는 확정되지 않았습니다.
- **F7** (critical, segment 14): “아마도 그중 약 절반일 것입니다” reads as probably about half, rather than the more tentative “Perhaps about half of it.”  
  Proposed fix: 감소분의 약 절반은 그렇게 설명할 수 있을지도 모릅니다.
- **F8** (major, segment 23): “작은 비트코인 코인” leaves the size measure unexplained, and “2013–16년보다” leaves the standalone reader to infer that the earlier comparison coins were also two years old.  
  Proposed fix: 생성된 지 두 해 된 작은 코인(비트코인이 적게 담긴 조각)은 2013–16년에 같은 나이였던 코인보다 지금 더 자주 지출됩니다
- **F9** (major, segment 24): “비트코인 코인 크기별로” does not tell a chart reader that the groups are based on how much bitcoin each coin contains.  
  Proposed fix: 코인에 담긴 비트코인 양에 따라, 2013–16년보다 얼마나 더 자주 지출되었는지
- **F10** (major, segment 25): “코인 하나가 한 해에 … 몇 번 더 지출되었는지” sounds as though one coin can be spent repeatedly. The chart compares annual spending counts per coin for groups of the same age.  
  Proposed fix: 2014년부터 2026년까지의 꺾은선 그래프입니다. 코인에 담긴 비트코인 양에 따라, 코인당 연간 지출 횟수가 2013–16년의 같은 나이 코인과 얼마나 달랐는지 보여 줍니다. 0.01 비트코인 미만의 코인은 2018년부터 차이가 영보다 컸고, 2023–25년에는 코인당 연 약 +0.18회였습니다. 더 큰 코인의 차이는 영에 가깝거나 영보다 낮은 수준에 머물렀습니다.
- **F11** (major, segment 30): The repeated alt text says “코인 하나가 한 해에 … 몇 번 더 지출되었는지”, suggesting repeat spends of an individual coin rather than a per-coin rate across a group.  
  Proposed fix: 2014년부터 2026년까지의 꺾은선 그래프입니다. 코인에 담긴 비트코인 양에 따라, 코인당 연간 지출 횟수가 2013–16년의 같은 나이 코인과 얼마나 달랐는지 보여 줍니다. 0.01 비트코인 미만의 코인은 2018년부터 차이가 영보다 컸고, 2023–25년에는 코인당 연 약 +0.18회였습니다. 더 큰 코인의 차이는 영에 가깝거나 영보다 낮은 수준에 머물렀습니다.
- **F12** (critical, segment 47): “덜 자주 지출되었습니다” makes the standalone title read as a finding about frequency. Although the English title says “less often”, the subtitle and chart define the plotted measure as the annual amount moved relative to the amount already in existence, not a count of moves.  
  Proposed fix: 이전 해에 만들어진 비트코인 중 한 해에 지출된 비중은 2016–17년보다 최근에 낮았습니다
- **F13** (major, segment 70): “그 시기의 습관을 기준에 끼워 넣습니다” suggests deliberate insertion rather than a baseline that reflects the patterns of that period. “열린 질문” is also a literal rendering that can mean an open-ended question rather than one still unanswered.  
  Proposed fix: 둔화의 경우, 분실된 코인은 아무도 그렇게 하기로 선택하지 않아도 오래되며, 2013–16년을 기준으로 비교하면 그 시기의 지출 양상이 기준에 반영됩니다. 이 요인들을 구분하려면 어떤 종류의 트랜잭션에서 작은 코인이 지출되는지 살펴보고, 이 연구에서 사용하지 않은 이후 기간도 분석해야 합니다. 따라서 누가 코인을 옮겼고 왜 그랬는지는 여전히 알 수 없습니다.
- **F14** (major, segment 84): “코인의 첫해 안에서” can be read as the first calendar year rather than the first year after creation; “이후 몇 달” can also read as the immediately following few months rather than later months within that first year.  
  Proposed fix: 코인이 생성된 뒤 첫 일 년 동안, 지출 시점이 처음 몇 주에서 그해의 더 뒤쪽 달들로 옮겨 갔습니까?
- **F15** (major, segment 89): “비트코인이 얼마나 빠르게 손을 바꾸는지” is a literal translation of “changes hands”; it can read as transaction speed rather than the frequency with which ownership changes in the outside measure being asked about.  
  Proposed fix: <dfn>유통 속도</dfn>(비트코인의 주인이 얼마나 자주 바뀌는지)
- **F16** (major, segment 101): The Korean title in brackets, “큰 코인이 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다”, omits the study period. The date survives only in the English half of the bilingual citation.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]
- **F17** (major, segment 105): The Korean title in brackets again drops “2014–25” from the cited title, leaving Korean readers without the period in the translated label.  
  Proposed fix: [2014–25년에 비트코인이 많이 담긴 코인은 더 많이 지출되었지만 최근에는 그 차이가 줄었습니다]
- **F18** (major, segment 120): “2013–16년 나이별 비율” does not identify the reference as spending rates. In a result that also discusses age composition, it can be mistaken for the proportion of stock in each age group.  
  Proposed fix: 0.01 BTC 미만의 출력은 2013–16년의 나이별 지출률이 예측하는 것보다 더 자주 지출되었으나
- **F19** (major, segment 125): “코인베이스 플래그” leaves the first use of coinbase unexplained, so it is unclear which distinction was used in the validation comparison.  
  Proposed fix: 생성 구간, 크기, 코인베이스 여부(블록 보상을 지급하는 트랜잭션에서 생성된 출력인지 여부)별로 비교했습니다.
- **F20** (major, segment 133): “노화만으로 … 가치 유통 속도” obscures both the comparison and the measure. The prediction changes the mix of coin ages, and the measure is amount-based spending from existing outputs, not economic circulation.  
  Proposed fix: 코인의 나이 구성 변화만 반영하면, 2016–17년에서 2023–25년 사이 가치 기준 지출 속도 하락분의 0.54(0.39–0.96)가 설명될 것으로 예측됩니다.
- **F21** (major, segment 134): “가치 유통 속도” can be read as economic circulation or the wider velocity figure distinguished elsewhere. This finding is about the study’s amount-based spending measure.  
  Proposed fix: 2013–16년의 코인 나이 구성을 적용하면, 2023–25년의 가치 기준 지출 속도는 2016–17년 수준의 0.82(0.68–0.99)입니다.
- **F22** (major, segment 152): “로더 수정판 보완 데이터” narrows the published companion to data. The companion includes the output from the corrected loader as well.  
  Proposed fix: 로더를 바로잡은 보완 자료
- **F23** (major, segment 161): “가치 유통 속도 하락 중 노화만으로” obscures the H1 definition: it predicts a decline in amount-based spending from a change in the age mix, not a decline in economic circulation from individual outputs aging.  
  Proposed fix: H1: 2016–17년 → 2023–25년 가치 기준 지출 속도 하락분 중 코인의 나이 구성 변화만으로 예측되는 비중.
- **F24** (major, segment 164): “구성 고정 가치 유통 속도” mislabels the spending measure as circulation and leaves what is fixed needlessly opaque in the hypothesis definition.  
  Proposed fix: H2: 코인의 나이 구성을 고정했을 때의 가치 기준 지출 속도, 2023–25년 값 ÷ 2016–17년 값.
- **F25** (major, segment 172): “가치 유통 속도” mislabels the table’s measure as circulation rather than the study’s amount-based spending rate.  
  Proposed fix: 기간별 가치 기준 지출 속도(분기 시작 시점의 출력을 정확히 집계)
- **F26** (critical, segment 188): “한 해 동안 지출된 가치는 … 0.99에서 1.01로” makes the figures sound like absolute amounts or monetary values. They are annual spending ratios relative to the bitcoin already in existence.  
  Proposed fix: 이를 빼면 코인의 나이 구성 변화로 설명되는 비중은 0.539에서 0.542로 바뀝니다. 기존 비트코인 양 대비 한 해에 지출된 비트코인 양의 비율은 2016–17년에 0.99에서 1.01로, 2023–25년에 0.63에서 0.64로 바뀝니다.
- **F27** (major, segment 196): “어떤 나이의 코인이 예전보다 더 자주 지출되는가” can ask which ages saw increased spending. The English asks whether spending frequency changed when age is held constant.  
  Proposed fix: 첫째, 코인의 나이가 같을 때 예전보다 더 자주 지출됩니까, 덜 자주 지출됩니까?
- **F28** (critical, segment 201): “나머지 두 크기 등급 중 큰 쪽” makes the +0.22 comparison against the largest coin-size class. The comparator is whichever of the other two classes had the higher measured difference from its same-age reference rate.  
  Proposed fix: 작은 코인과 다른 크기의 코인 사이의 차이는 최종 실행 전에 정한 기준을 넘었습니다(작은 코인의 경우 같은 나이의 기준 코인과 비교한 지출 빈도 차이가 나머지 두 크기 구간 중 그 차이가 더 큰 쪽보다 코인당 연 +0.22회 컸으며, 범위는 +0.14~+0.33이었습니다).
- **F29** (major, segment 234): “노화만” and “나이만 바뀌었다” leave it unclear whether the counterfactual changes individual coin ages or the distribution of ages in the stock. The calculation varies the age mix and holds each age group’s spending rate fixed.  
  Proposed fix: <b>첫째, 나이 구성 변화만 반영</b>(둘째 질문, 오래된 코인에 관한 것): 각 나이의 코인이 2013–16년과 똑같은 빈도로 계속 지출되고 코인 전체의 나이 구성만 달라졌다고 가정합니다.
- **F30** (major, segment 240): “코인의 노화가 설명할 수 있는 감소의 비중, 27가지 묶음 방식별” leaves the decline unnamed and makes the 27 settings sound like 27 different age groupings. The chart varies the reference period and minimum coin size as well as the age grouping.  
  Proposed fix: 코인의 나이 구성이 더 오래된 쪽으로 바뀌면서 비트코인 지출 감소분 중 얼마를 설명할 수 있는지, 27가지 분석 설정별 비교
- **F31** (major, segment 241): “코인을 나이별로 나누는 27가지 방법” identifies every dot as a distinct age grouping, and “코인이 더 오래 머문” can suggest time held in a wallet. The dots are analysis settings, and the explanation is a shift in the age mix.  
  Proposed fix: 코인을 나이별로 묶는 방식 등을 달리한 27가지 분석 설정을 점 하나씩으로 나타낸 그래프입니다. 모든 점은 37%와 60% 사이에 있습니다. 이는 지출된 비트코인 양의 감소분 중 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것으로 설명할 수 있는 비중입니다.
- **F32** (critical, segment 246): “시작 기간 세 가지” can make the three periods sound like different analysis start windows. The dots use three reference periods for estimating age-specific spending rates.  
  Proposed fix: 점: 서로 다른 기준 기간 세 가지. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F33** (major, segment 247): The repeated alt text again says “코인을 나이별로 나누는 27가지 방법” and “코인이 더 오래 머문”, which obscure what varies across dots and what explains the decline.  
  Proposed fix: 코인을 나이별로 묶는 방식 등을 달리한 27가지 분석 설정을 점 하나씩으로 나타낸 그래프입니다. 모든 점은 37%와 60% 사이에 있습니다. 이는 지출된 비트코인 양의 감소분 중 코인의 나이 구성이 더 오래된 쪽으로 바뀐 것으로 설명할 수 있는 비중입니다.
- **F34** (critical, segment 252): The repeated key “시작 기간 세 가지” again misidentifies the reference periods as start periods.  
  Proposed fix: 점: 서로 다른 기준 기간 세 가지. 음영: 주된 나이 묶음 방식의 95% 구간.
- **F35** (critical, segment 270): “눈금선마다 값이 열씩” specifies an additive step of ten. The chart uses a factor of ten at each gridline, as the reading note in segment 286 makes explicit.  
  Proposed fix: 눈금선이 한 칸 올라갈 때마다 값은 열 배가 됩니다.
- **F36** (critical, segment 278): The repeated alt text gives the same additive scale, “값이 열씩”, instead of the chart’s tenfold steps.  
  Proposed fix: 눈금선이 한 칸 올라갈 때마다 값은 열 배가 됩니다.
- **F37** (major, segment 299): The repeated chart title leaves the earlier same-age comparison implicit, and “각 선은 코인 크기 하나” can make each line sound like a single exact size rather than a size range.  
  Proposed fix: <b>생성된 지 두 해 된 작은 코인(비트코인이 적게 담긴 조각)은 2013–16년에 같은 나이였던 코인보다 지금 더 자주 지출됩니다.</b> 각 선은 코인에 담긴 비트코인 양을 기준으로 나눈 구간 하나를 나타냅니다.
- **F38** (critical, segment 300): The repeated chart title says “덜 자주 지출되었습니다”, suggesting fewer moves. The chart and accompanying comparison are about the annual share of existing bitcoin moved.  
  Proposed fix: <b>이전 해에 만들어진 비트코인 중 한 해에 지출된 비중은 2016–17년보다 최근에 낮았습니다.</b>
- **F39** (major, segment 303): “그 시기의 습관을 기준에 끼워 넣습니다” implies actively inserting something into the benchmark. The English says that choosing this reference period carries its observed patterns into the comparison.  
  Proposed fix: 또한 2013–16년을 기준으로 비교하면 그 시기의 지출 양상이 기준에 반영됩니다.
- **F40** (major, segment 304): “열린 질문은 누가 코인을 옮겼는지, 그리고 왜인지입니다” can read as labeling the question open-ended rather than stating what remains unknown.  
  Proposed fix: 따라서 누가 코인을 옮겼고 왜 그랬는지는 여전히 알 수 없습니다.
- **F41** (major, segment 308): “어떤 나이의 코인이 덜 자주 지출되는지” can ask which age group is spent less often. The English asks whether spending became less frequent for coins of a given age, separately from whether the age mix shifted.  
  Proposed fix: 비트코인의 원장에는 모든 코인이 언제 만들어졌는지가 기록되어 있어서, 같은 나이의 코인이 예전보다 덜 자주 지출되는지와 코인 전체의 나이 구성이 더 오래된 쪽으로 바뀌었는지를 따로 살펴볼 수 있습니다.
- **F42** (major, segment 320): “체인” replaces the glossary term for “blockchain” with an insider shorthand in a label that should name the data source clearly.  
  Proposed fix: 블록체인에서 데이터를 읽은 날짜

## Could not verify

- Exact matches to official Korean titles or section headings on linked pages whose Korean text was not supplied.
