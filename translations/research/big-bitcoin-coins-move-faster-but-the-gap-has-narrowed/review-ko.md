# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `1ee0e139f84082f0304f192d61cfc2b5faa45cfd3f480e0e84669484a60b2551`; 34299 tokens in, 16460 out; about $0.12.

## Verdict

Only after the fixes below. The Korean needs to distinguish turnover from spending volume and coin size, fitted ratios from observed ratios, and descriptive comparisons from statistical confirmation. Several figures and limitations also need clearer referents before the page can be published as a labelled translation.

## Findings

- **F1** (major, segment 1): “큰 코인일수록” drops Bitcoin from the standalone title and recasts the comparison as a rule that movement gets faster with each increase in size.  
  Proposed fix: 비트코인에서는 금액이 큰 코인이 더 자주 움직이지만, 격차는 줄었습니다
- **F2** (major, segment 2): “코인 크기로” omits Bitcoin from the standalone page description, where “코인” could refer to cryptocurrencies generally.  
  Proposed fix: 비트코인 코인의 크기로 그 코인이 얼마나 자주 움직이는지 예측할 수 있을까요?
- **F3** (major, segment 4): “큰 비트코인 코인일수록” turns the headline comparison between large and small coins into a claim of progressively faster movement as size increases.  
  Proposed fix: 비트코인에서는 금액이 큰 코인이 더 자주 움직이지만, 격차는 줄었습니다
- **F4** (critical, segment 11): “여덟 가지 크기 전체에 하나의 선을 그어 보면” does not make clear that the ratios come from a fitted line. “가장 작은 코인보다” also leaves out the bitcoin in the smallest coins as the comparison base.  
  Proposed fix: <b>그러나 격차는 줄었습니다:</b> 여덟 개 크기 구간 전체에 하나의 추세선을 맞춰 보면, 보유량 대비로 가장 큰 코인에 담긴 비트코인은 가장 작은 코인에 담긴 비트코인보다 2014–19년에 약 54배, 2020–22년에 38배, 2023–25년에 6.5배 자주 지출되었습니다.
- **F5** (major, segment 17): “거기에 잔돈이 더해져 정해집니다” says that change is added to the amount sent to determine a coin’s size. The English describes amounts sent and change as sources of separately sized coins.  
  Proposed fix: 코인 크기는 지폐의 액면가처럼 정해져 있지 않습니다. 각 코인의 크기는 보낸 금액이나 돌려받는 잔돈에 따라 정해집니다.
- **F6** (major, segment 17): “첫 블록 이후 … 모든 코인을 합하면” can exclude the first block and reads as adding creations and spends together rather than keeping track of both to reconstruct holdings.  
  Proposed fix: 코인은 구간을 바꾸지 않으므로, 첫 블록부터 각 구간에서 만들어진 코인과 지출된 코인을 각각 집계하면 각 구간이 매일 얼마의 비트코인을 보유했는지 알 수 있습니다.
- **F7** (major, segment 18): “모든 코인은 단 한 번만 지출되며” reads as saying every coin is spent exactly once, in conflict with the following statement that many never move. The point is that an individual coin cannot be spent more than once.  
  Proposed fix: 각 코인은 한 번만 지출할 수 있고, 아예 움직이지 않는 코인도 많습니다.
- **F8** (critical, segment 19): “전체 기간에 걸쳐 … 크기 순서대로 늘어섰고” can be read as saying that the eight bands kept their size ordering throughout the period. The English reports that ordering for the period taken as a whole, not for every year.  
  Proposed fix: 전체 기간을 하나로 묶어 보면, 여덟 구간의 회전은 코인 크기 순으로 높아졌고 가장 큰 구간의 회전은 가장 작은 구간의 약 39배였습니다.
- **F9** (major, segment 21): “코인 하나짜리 송금” can mean a transfer of one coin as an amount. The restriction is to the simplest sends that use one coin as an input.  
  Proposed fix: 2023–25년에는 코인 하나를 입력으로 쓰는 가장 단순한 송금에서 작은 코인이 지출 시점에 더 오래된 쪽이 아니었습니다.
- **F10** (major, segment 22): “중간은 느려지고” does not identify the middle size bands and can be read as referring to the middle of the period.  
  Proposed fix: 연도별 변화: 중간 크기 코인의 회전은 둔화했고 크기별 회전 격차는 줄었습니다
- **F11** (critical, segment 52): “가장 작은 코인보다” drops the bitcoin in those coins as the comparison base. “2023–25년이 훨씬 작습니다” and “가장 높은 기간과 가장 낮은 기간의 차이” leave unclear that the quantities being compared are the period-specific size gaps.  
  Proposed fix: 여덟 개 크기 구간 전체로 측정하면, 가장 큰 코인에 담긴 비트코인은 가장 작은 코인에 담긴 비트코인보다 2014–19년에 약 54배, 2020–22년에 약 38배, 2023–25년에 약 6.5배 자주 지출되었습니다. 가장 작은 구간과 가장 큰 구간만 비교하면 각각 약 66배, 약 115배, 약 9배입니다. 앞의 두 기간은 순서가 바뀌지만, 어느 방식으로 비교하든 2023–25년의 격차가 훨씬 작습니다. 특정 달이 이 수치에 미치는 영향을 감안해도, 격차가 가장 큰 기간의 격차는 가장 작은 기간의 약 6~11배입니다.
- **F12** (major, segment 53): “크기 격차가 줄었다” can be read as saying that coin sizes themselves became closer. The chart shows a narrowing gap in turnover across sizes.  
  Proposed fix: 2022년 이후 코인 크기별 회전 격차가 줄었습니다
- **F13** (critical, segment 73): “그 크기가 크게 변했다” says the coin size changed, not its spending frequency. “눈금은 한 단계마다 곱해집니다” does not clearly explain the multiplicative scale.  
  Proposed fix: 같은 행에서 점들이 멀리 떨어져 있으면 그 크기 구간의 지출 빈도가 기간별로 크게 달랐다는 뜻입니다. 눈금의 값은 일정한 차이가 아니라 배수로 커집니다: 1, 3, 10, 30, 100. 2023–25년(진한 점)에는 크기 구간별 지출 빈도가 이전보다 훨씬 비슷해졌습니다.
- **F14** (critical, segment 75): “오분의 일에서 삼분의 일만큼만 지출되었습니다” makes the fractions read as fractions of the amount spent. They refer to how often the coins were spent.  
  Proposed fix: 0.01~1 BTC 코인의 지출 빈도는 2023–25년에 2014–19년의 오분의 일에서 삼분의 일 수준이었습니다.
- **F15** (critical, segment 77): “만들어지자마자 곧” says the coins were spent immediately after creation. The English says they were spent soon after creation.  
  Proposed fix: 생성된 뒤 얼마 지나지 않아 지출된 초대형 코인이 이 시기의 활발한 움직임에서 큰 몫을 했습니다.
- **F16** (critical, segment 77): “지출된 코인은 평균 0.7일 존재했는데” leaves it unclear whether the 0.7-day mean is for the 10,000 BTC-or-more subset or for all spent coins of 100 BTC or more.  
  Proposed fix: 지출된 10,000 BTC 이상 코인은 생성된 뒤 지출될 때까지 평균 0.7일이 걸렸습니다. 코인별 단순 평균이므로 하루 안에 지출된 코인이 몇 개였는지는 알려 주지 않습니다.
- **F17** (critical, segment 79): “지출될 때의 평균 나이” drops “their” and leaves the age statistic’s coin group unspecified.  
  Proposed fix: 100 BTC 이상 코인에서 지출된 비트코인 중 10,000 BTC 이상 코인에서 나온 비중과, 해당 초대형 코인의 지출 시점 평균 나이
- **F18** (critical, segment 80): “지출될 때의 평균 나이” does not say that the four age figures are for the 10,000 BTC-or-more subset. The share is also a share of bitcoin spent, not of coins or spending events.  
  Proposed fix: 막대: 100+ BTC 코인에서 지출된 전체 비트코인 중 10,000 BTC 이상 코인에서 나온 비중. 2014-19년 5%, 2020-22년 54%, 2023-25년 14%, 2026년 12월 8일까지 22%. 해당 초대형 코인의 지출 시점 평균 나이: 각각 31일, 0.7일, 19일, 11일.
- **F19** (critical, segment 85): “지출될 때의 평균 나이” again leaves the four age figures unattached to the 10,000 BTC-or-more subset. The share should also be identified as a share of bitcoin spent.  
  Proposed fix: 막대: 100+ BTC 코인에서 지출된 전체 비트코인 중 10,000 BTC 이상 코인에서 나온 비중. 2014-19년 5%, 2020-22년 54%, 2023-25년 14%, 2026년 12월 8일까지 22%. 해당 초대형 코인의 지출 시점 평균 나이: 각각 31일, 0.7일, 19일, 11일.
- **F20** (major, segment 92): “자기 보유량” reads as holdings owned by the coins. The limitation is that the records cannot pin down the holdings attributable to coins re-spent within hours.  
  Proposed fix: 몇 시간 안에 다시 지출되는 코인이 보유량에 얼마나 포함됐는지는 시점이 주·월 단위로 기록된 자료만으로 정확히 파악하기 어렵기 때문입니다.
- **F21** (critical, segment 94): “코인 크기들은 서로 가까워졌고” changes the finding from convergence in turnover to convergence in the sizes themselves. “위쪽” also leaves the reference to the largest sizes unclear.  
  Proposed fix: 2022년 이후 크기 구간별 코인 회전이 서로 비슷해졌으며, 이런 변화는 가장 큰 구간에만 국한되지 않았습니다.
- **F22** (major, segment 95): “큰 코인과 작은 코인이 가까워졌다” leaves the chart heading saying that the coins themselves became closer, not that their turnover rates converged.  
  Proposed fix: 큰 코인과 작은 코인의 회전이 서로 비슷해졌습니다
- **F23** (critical, segment 97): “적합한 위아래 격차” means a suitable gap between top and bottom, not an estimate from a fitted line. That distinction matters because the observed end-band ratios are different.  
  Proposed fix: 추세선으로 추정한 양 끝 크기 구간의 회전 비율은 차례로 54배, 38배, 6.5배입니다.
- **F24** (critical, segment 106): “적합한 위아래 격차” does not identify these figures as fitted end-band turnover ratios.  
  Proposed fix: 추세선으로 추정한 양 끝 크기 구간의 회전 비율: 2014–19년 54×, 2020–22년 38×, 2023–25년 6.5×.
- **F25** (critical, segment 107): “적합한 위아래 격차” again drops the distinction between the fitted ratios and the observed ratios.  
  Proposed fix: 추세선으로 추정한 양 끝 크기 구간의 회전 비율은 차례로 54배, 38배, 6.5배입니다.
- **F26** (critical, segment 116): “적합한 위아래 격차” again fails to identify the statistic as a fitted end-band turnover ratio.  
  Proposed fix: 추세선으로 추정한 양 끝 크기 구간의 회전 비율: 54×, 38×, 6.5×.
- **F27** (major, segment 117): “눈금은 한 단계마다 곱해집니다” does not clearly tell the reader to interpret changes on the axis multiplicatively rather than additively.  
  Proposed fix: 눈금이 한 단계 올라갈 때마다 값은 일정한 차이가 아니라 일정한 배수로 커집니다.
- **F28** (critical, segment 119): “보유량이 약 2.7~4.6배 늘었고” can be read as an increase by that multiple rather than growth to that multiple. “감소의 72%~95%” does not clearly say that the denominator is the fall in turnover, not the fall in spending.  
  Proposed fix: 0.001~1 BTC 코인의 보유량은 이전의 약 2.7~4.6배가 되었고, 이 변화가 회전 둔화의 약 절반 이상을 설명합니다. 0.01~1 BTC 코인에서의 지출도 줄었습니다. 1 BTC 이상 코인은 회전이 주로 지출 감소 때문에 둔화했으며, 지출 감소가 회전 하락분의 72%~95%를 설명했습니다.
- **F29** (major, segment 121): “한 해 안의 짧은 집중” does not make clear what could briefly have surged. The limitation is that the annualised check cannot rule out a short burst of spending activity.  
  Proposed fix: 또한 그해 중 짧은 기간에 지출 활동이 급증했을 가능성은 배제할 수 없습니다.
- **F30** (critical, segment 134): “빨리 다시 지출되는 코인의 비율을 높입니다” says the measure raises the proportion of coins that are re-spent quickly. The English says the end-of-day denominator raises the measured turnover rate for such coins.  
  Proposed fix: 같은 날 만들어지고 지출된 코인은 지출액에는 포함되지만 하루가 끝날 때의 보유량에는 포함되지 않으므로, 빠르게 재지출되는 코인의 회전을 높입니다. 잃어버렸거나 오랫동안 움직이지 않은 코인은 보유량에 남아 회전을 낮춥니다.
- **F31** (major, segment 136): “더 많은 비트코인이 보유되는 중간 크기 코인에 자리 잡았기” obscures the alternative hypothesis: more bitcoin accumulated in middle-sized coins that remained held, without a change in anyone’s spending frequency.  
  Proposed fix: 누구의 지출 빈도도 바뀌지 않은 채, 보유 상태로 남아 있는 중간 크기 코인에 더 많은 비트코인이 쌓였기 때문일 수도 있습니다.
- **F32** (major, segment 138): “사용 중인 잔액” means balances currently in use, whereas “working balances” refers back to balances kept for making payments.  
  Proposed fix: 따라서 코인 크기만으로는 지불용 잔액과 저축용 잔액을 구분할 수 없으며, 고정된 관계를 가정하는 분석은 오해를 낳을 것입니다.
- **F33** (critical, segment 138): “더 많은 코인을 보유한 것으로 추정된 주체” makes the amount held the object of estimation. In the English, the entities are estimated; the finding compares those estimated entities by holdings.  
  Proposed fix: 추정된 주체들 가운데 코인을 더 많이 보유한 주체가 그 코인을 더 빠르게 움직였다는 결과를 보고했습니다.
- **F34** (critical, segment 140): “만들어지자마자 곧 지출된” again strengthens “spent soon after they were created” to immediate spending.  
  Proposed fix: 가장 큰 코인 구간의 회전이 가장 높았던 기간에는 생성된 뒤 얼마 지나지 않아 지출되는 초대형 코인이 한때 몰렸습니다.
- **F35** (critical, segment 141): “가장 큰 코인” can refer to the full largest size band, whereas “the very largest coins” is the subset within it. “범위를 정합니다” also makes the result sound like a range the authors set rather than a limit the evidence places on the contribution.  
  Proposed fix: 2020–22년의 정점에 초대형 코인이 얼마나 기여했을 수 있는지 상한을 제시합니다.
- **F36** (major, segment 162): The link replaces the cited The Economic Node study’s English title with Korean. The glossary requires the English title followed by its translation in square brackets.  
  Proposed fix: <b>이 연구가 맥락을 제공하는 연구:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small coins move more, while bitcoin as a whole moves less [작은 코인은 더 자주 움직이고, 비트코인 전체는 덜 움직입니다]</a>.
- **F37** (critical, segment 177): “적합한 위아래 비율” does not identify H2’s fitted statistic, and “ln 회전 기울기” leaves the order of the log and slope operations unclear.  
  Proposed fix: H2 추세선으로 추정한 양 끝 크기 구간의 회전 비율(b1–b8 각 구간의 회전에 ln을 취해 구한 기울기에 7을 곱한 뒤 exp를 취한 값)은 53.9, 38.5, 6.5였으며, 최대/최소는 8.3(5.9–11.3)으로 뒷받침됨(관찰된 양 끝 구간 비율 b8/b1: 65.8, 114.5, 8.6).
- **F38** (critical, segment 177): “74.4와 … 16.8에 대해 뒷받침됨(기술적)” can read as support against both benchmarks and as technical, rather than descriptive, support. The two figures are comparisons; the prespecified threshold was based on 2020–22.  
  Proposed fix: H4 2026년 b8 회전은 18.0(2020–22년 74.4, 2023–25년 16.8과 비교). 뒷받침됨(관찰값의 서술적 비교).
- **F39** (critical, segment 189): “단서 있음” can mean a clue exists, not that the finding is qualified. “순서가 엄격하게 증가” also leaves out what increased: turnover as size rose.  
  Proposed fix: <span class="fmeta"><a href="#finding-F3">F3</a> · 관찰 · <b>한정됨</b></span><br>매년 가장 작은 구간의 회전이 가장 낮았고 가장 큰 구간의 회전은 그보다 높았습니다. 크기 구간이 커질 때마다 회전이 예외 없이 높아진 해는 2016년, 2017년, 2019년뿐입니다(탐색적).
- **F40** (major, segment 192): “단서 있음” does not identify the interpretation as qualified, and “서비스 이체” can be read as a type of transfer service rather than transfers by service operators.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">I1</a> · 해석 · <b>한정됨</b></span><br>서비스 운영자의 이체, 잔돈, 코인 선택, 수수료가 가능한 메커니즘입니다.
- **F41** (critical, segment 194): “적합한 위아래 회전 비율” fails to distinguish the ratios estimated from a fitted line from the directly observed end-band ratios.  
  Proposed fix: 추세선으로 추정한 양 끝 크기 구간의 회전 비율은 53.9(2014–19), 38.5(2020–22), 6.5(2023–25)였습니다. 최대 ÷ 최소는 8.3(5.9–11.3)이었습니다.
- **F42** (critical, segment 195): “코인 가중 평균 나이” can be read as an average weighted by the bitcoin amount. The 0.7-day statistic gives each spent coin equal weight.  
  Proposed fix: (지출된 코인마다 같은 비중으로 계산한 평균 나이: 0.7일)
- **F43** (major, segment 198): “코인 가중” does not clearly distinguish equal weighting per coin from weighting by the amount each coin contains.  
  Proposed fix: 연간 가치 회전. 지출 시점의 평균 나이(일 단위, 코인별 단순 평균).
- **F44** (critical, segment 225): “적합한 위아래 비율 … ≥ 2 차이 남” can be read as a suitable ratio differing by an additive 2. H2 uses a fitted end-band ratio and a multiplicative max-to-min threshold.  
  Proposed fix: H2 시기 의존성: 추세선으로 추정한 양 끝 크기 구간의 회전 비율(b1–b8 각 구간의 회전에 ln을 취해 구한 기울기에 7을 곱한 뒤 exp를 취한 값)이 기간 간에 2배 이상 차이 남(최대 ÷ 최소의 95% 하한으로 판정)
- **F45** (critical, segment 231): “기술적” can mean technical and does not preserve the statistical qualification that the 2026 comparison is descriptive.  
  Proposed fix: H4 2026년 12월 8일까지(관찰값의 서술적 비교, 탐색에 사용하지 않은 데이터): b8 회전 ≤ 2020–22년 수준의 절반
- **F46** (critical, segment 234): “코인 가중 지출 시 평균 나이” can be read as weighting by the amount of bitcoin, rather than by giving each spent coin equal weight.  
  Proposed fix: 지출 시점의 평균 나이(코인별 단순 평균): 각각 31일, 0.7일, 19일.
- **F47** (critical, segment 239): “2014–19년은 49.4–57.0이지만, 유한한 상한이 없습니다” can attach the absence of an upper bound to 2014–19. It applies to the 2020–22 turnover estimate without the largest coins.  
  Proposed fix: 그 코인들을 빼면 2014–19년 회전은 49.4–57.0입니다. 2020–22년 회전은 최소 39.3이지만 유한한 상한은 없습니다.
- **F48** (major, segment 240): “기술적, 검정이 아님” preserves that this is not a test but can mislabel the breakdown as technical rather than descriptive.  
  Proposed fix: <b>2016년에서 2025년으로의 변화 분해(관찰값의 서술적 비교이며, 검정이 아님):</b>
- **F49** (major, segment 242): “스크립트 유형 nulldata” transliterates the fixed Bitcoin term “script” in a technical definition, although the glossary requires it to stay unchanged.  
  Proposed fix: OP_RETURN 데이터 출력(script 유형 nulldata, 담긴 금액과 상관없이)
- **F50** (critical, segment 244): “음수인 구간·일” does not say what must be non-negative. T0 requires non-negative reconstructed stock for each band on each day.  
  Proposed fix: T0: 블록 979,414에서 재구성한 스톡이 발행량의 99.9%와 100% 사이이고, 어느 날 어느 크기 구간에서도 스톡이 음수가 아니어야 합니다. 이 조건을 충족하지 않으면 중단합니다. 결과: 통과(99.9996%).
- **F51** (critical, segment 244): “ρ는 기술적인 값” can mean that ρ is a technical statistic, not that it is reported descriptively and does not carry a claim about a p-value.  
  Proposed fix: 크기 구간이 여덟 개이므로 ρ는 관찰된 관계를 기술하는 값으로만 사용하며, p값은 제시하지 않습니다.
- **F52** (critical, segment 289): “약해지는 중” asserts that weakening is ongoing. The result supports a weakening between the two periods compared, not a continuing trend.  
  Proposed fix: 뒷받침됨(격차가 줄었음)
- **F53** (critical, segment 292): “가장 큰 코인” again risks referring to the full top size band rather than the extreme subset. “범위를 정합니다” does not clearly convey that the study bounds the contribution rather than setting a range by choice.  
  Proposed fix: 2020–22년의 정점에 초대형 코인이 얼마나 기여했을 수 있는지 상한을 제시합니다.
- **F54** (critical, segment 293): “이전 가치” can mean a previous value. The cited five- to tenfold overstatement refers to the value transferred.  
  Proposed fix: 잔돈 출력만으로도 이체 금액이 실제보다 다섯 배에서 열 배까지 크게 집계될 수 있다고 추정하며
- **F55** (major, segment 293): “더 부유한 클러스터 주체일수록 속도가 높다” leaves both the clustering and the measured velocity unclear. The finding concerns monetary velocity for agents inferred by clustering, not generic movement speed.  
  Proposed fix: 다른 네 개 블록체인에서 클러스터링으로 추정한 주체들 가운데 자산이 더 많은 주체일수록 화폐 유통속도가 높다는 사실을 발견했습니다.
- **F56** (critical, segment 301): “반대 방향으로 뒷받침되지 않음” makes “opposite direction” modify the lack of support. The English reports two facts: neither prediction was supported, and the observed direction was opposite to what was predicted.  
  Proposed fix: 완료(2026년 12월 10일): T0는 통과했습니다. H1과 H2는 뒷받침되지 않았으며, 관찰된 방향은 두 예측과 반대였습니다.
- **F57** (major, segment 310): “확인 결과를 대체하는 것도 아닙니다” reads as saying the file does not replace a confirmatory result. The disclosure is that the correction file is not itself a new confirmatory result offered as a replacement.  
  Proposed fix: 별도의 파일이며, 검정을 재실행한 결과도 아니고 기존 결과를 대체할 새로운 확인 결과도 아닙니다.
- **F58** (major, segment 313): “모든 발견에 답변” conflates the outside review’s findings with the study’s research findings. The authors answered every point raised by the reviewer.  
  Proposed fix: 완료(2026년 12월 10–11일). 이 버전에 대한 외부 AI 검토(2026년 12월 12일)의 모든 지적 사항에 답변했습니다.
- **F59** (major, segment 316): “실행이 적은 그대로” is ambiguous in Korean: “적은” can read as “few” rather than “wrote.” This obscures the disclosure that the published frozen output is exactly what the run produced.  
  Proposed fix: P009c를 실행했을 때 생성된 그대로의 동결 출력

## Could not verify

- Segment 166: The supplied material does not establish whether the linked wording is the methods page’s formal English title or a descriptive link label. The glossary’s bilingual-title rule applies if it is the formal title.
- Segment 236: “Outside review” could mean an external review or a check conducted outside the review. The Korean chooses the former; the supplied material does not resolve the ambiguity.
