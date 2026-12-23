# Translation review: /ko/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4fe31c71bfe0b73ba38b28bb3f7ba8bdd798de22eaea3c64004f6673816fd0c0`; 46086 tokens in, 11941 out; about $0.21.

## Verdict

Only after the fixes below. The Korean is not yet faithful enough to publish as a labelled translation: several passages blur what was counted, what the statistical checks establish, or which figures and periods a qualification applies to.

## Findings

- **F1** (major, segment 2): The standalone description leaves “트랜잭션” unexplained and says the amounts “미국 달러를 가리킵니다” without making clear what they are a clue to.  
  Proposed fix: 2020년부터 2026년까지 비트코인 트랜잭션(비트코인 네트워크에 기록된 처리 내역) 약 십억 건에서, 딱 떨어지는 금액은 주로 미국 달러가 금액을 정하는 단위였을 가능성을 시사했습니다. 엔, 파운드, 위안에서는 패턴이 감지되지 않았습니다.
- **F2** (major, segment 7): “달러는 분명하게 찾았습니다” reads as finding the dollar itself, rather than detecting a clear pattern at round dollar values. “이웃한 금액” also leaves it unclear that the comparison is with numerically nearby values.  
  Proposed fix: 달러로 딱 떨어지는 금액에서는 뚜렷한 패턴을 찾았습니다. 10,000달러 미만의 금액 100개당, 달러로 딱 떨어지는 값에 해당한 경우가 그와 가까운 다른 값의 빈도로 예상한 것보다 약 2.7개 더 많았습니다.
- **F3** (major, segment 12): In the standalone finding, “비트코인 금액은 이웃한 금액보다 … 더 많이 놓였고” obscures the frequency comparison: it is between round dollar values and numerically nearby values.  
  Proposed fix: <b>2020년 이후 10,000달러 미만의 비트코인 금액 중에서는 달러로 딱 떨어지는 값이 그와 가까운 다른 값보다 더 자주 나타났으며, 유로, 엔, 파운드, 위안으로 딱 떨어지는 값은 훨씬 드물었습니다.</b>
- **F4** (major, segment 18): “기록에는 금액만 있고” states that the record contains nothing but amounts. The English contrasts the amounts the record shows with the people and places of residence it does not show.  
  Proposed fix: 기록에서 알 수 있는 것은 금액이지, 사람이 누구인지 또는 어디에 사는지가 아닙니다.
- **F5** (major, segment 25): On its own, “딱 떨어지는 달러 금액” versus “딱 떨어지는 유로 금액” reads as a comparison of amounts denominated in the two currencies, rather than of Bitcoin amounts that come out round when converted.  
  Proposed fix: 50달러처럼 달러로 딱 떨어지는 비트코인 금액은 유로로 딱 떨어지는 금액보다 훨씬 자주 나타났습니다
- **F6** (critical, segment 39): “약 2.6개 더 딱 떨어지는” does not clearly attach 2.6 to the excess count; it can read as modifying how round the values were.  
  Proposed fix: 10,000달러 미만의 금액 100개당, 달러로 딱 떨어지는 금액이 우연만으로 예상되는 수보다 약 2.6개 더 많았습니다.
- **F7** (critical, segment 46): “유로는 해석할 수 없음” leaves the limitation unqualified and can be read as ruling out interpretation of the euro results generally. The pooled figure includes the 2020–22 euro data, which are not interpretable.  
  Proposed fix: 0.22%(유로 수치를 해석할 수 없는 2020–22년을 포함한 통합 수치)
- **F8** (major, segment 54): The standalone title “딱 떨어지는 달러 금액은 대부분 … 소액” sounds like a claim about dollar-denominated amounts generally. The chart concerns Bitcoin amounts that come out round in dollars.  
  Proposed fix: 50달러처럼 달러로 딱 떨어지는 비트코인 금액은 대부분 3,000달러 미만이었습니다
- **F9** (major, segment 97): “엔 구간 네 개” obscures that these are four combinations of periods and size ranges. The wording also leaves the reader to guess that 0.09 per 100 is an upper bound on estimated excess, not on all amounts that come out round in yen.  
  Proposed fix: 엔에 대해 검정한 네 가지 조합(두 기간과 두 금액 범위)에서, 엔으로 딱 떨어지는 금액의 초과분에 대한 95% 구간의 상한은 금액 100개당 많아야 0.09개입니다.
- **F10** (major, segment 99): “검정은 확정되어 있습니다” can mean the test design is finalized. The English means that the test through the stated cutoff stays fixed, with later reruns reported separately.  
  Proposed fix: 2026년 11월 30일까지의 데이터를 대상으로 한 검정은 이 버전에 그대로 남깁니다.
- **F11** (critical, segment 106): “들쭉날쭉한 금액” suggests amounts that fluctuate, not amounts that are not round. The Korean rendering of the linked title also drops “In 2014–25,” so a reader relying on it misses the study period.  
  Proposed fix: 달러로 딱 떨어지는 금액으로 만들어진 코인(비트코인의 낱개 조각)은 달러로 딱 떨어지지 않는 금액으로 만들어진 코인보다 더 일찍 지출될까요(지출되다: 옮겨졌다는 뜻)? <span class="muted">함께 볼 연구: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25년에는 큰 비트코인 코인이 더 자주 지출됐지만 최근에는 그 차이가 줄었습니다].</span>
- **F12** (major, segment 118): “기술통계로만 제시합니다” describes a type of statistical calculation. “Descriptive” here limits the role of the secondary results: they describe the pattern rather than provide confirmatory evidence.  
  Proposed fix: 보조 결과는 관찰된 양상을 설명하기 위한 것이며 확인 검정 결과가 아닙니다.
- **F13** (major, segment 120): “기대 근접 수 = 배경 × 사용 가능한 폭의 비율” leaves the first factor as the background itself, rather than the count in the background bands. Later, “기술통계로만 제시하는 보조 분석” mislabels the bootstrap analysis rather than conveying the descriptive status of its results.  
  Proposed fix: 기대 근접 수 = 배경 구간의 출력 개수 × 사용 가능한 폭의 비율. / 보조 분석(관찰된 양상을 설명하기 위한 결과이며, 각 조합에서 2,000회 추출):
- **F14** (major, segment 122): “다섯 통화의 순서는 기술통계로만 제시합니다” does not clearly state the limit on inference: the ordering describes the estimates, rather than establishing the currencies' ranks through pairwise tests.  
  Proposed fix: 따라서 네 개의 개별 쌍별 검정이 아니며, 다섯 통화의 순위는 관찰된 추정치의 순서를 보여 줄 뿐입니다.
- **F15** (critical, segment 133): “전체 추정 초과분(57.1백만 중 55.4백만)의 97%” attaches 97% to a parenthetical that already gives the subset. The 55.4 million is the 97% share of the 57.1 million total, not the number to which 97% should be applied.  
  Proposed fix: <span class="fmeta"><a href="#finding-F5">발견 4</a> · 관찰 · <b>뒷받침됨</b></span><br>관찰된 양상: 달러로 딱 떨어지는 기준 금액에 가까운 출력의 개수에서 기대 개수를 뺀 값은 전체 57.1백만 개이며, 그중 55.4백만 개(97%)가 3,000달러 미만 구간에 해당합니다. 이는 전체 추정 초과분에서 이 구간이 차지하는 몫이지, 구간 내 비율이나 개별적으로 식별할 수 있는 출력의 개수가 아닙니다.
- **F16** (major, segment 135): “기술통계로 제시한 보조 결과” labels the result as summary statistics. The English classifies the result as descriptive, not confirmatory, even though it includes a resampling interval and checks against comparison rates.  
  Proposed fix: 관찰된 양상을 설명하는 보조 결과:
- **F17** (critical, segment 136): “달러로 정해진 금액과 부합합니다” makes it sound as though the observed amounts were matched against amounts known to have been set in dollars. The English says the observed pattern is compatible with an interpretation.  
  Proposed fix: 달러로 딱 떨어지는 금액이 나타난 것은 일부 금액이 달러로 정해졌다는 해석과 부합합니다.
- **F18** (major, segment 139): “우연을 추정” implies that the method estimates chance itself. It estimates how many round amounts would occur by chance, using amounts close in value to the round figure.  
  Proposed fix: <b>우연만으로 예상되는 개수를 추정하는 방법.</b> 이 방법은 딱 떨어지는 각 숫자에 가까운 다른 금액의 빈도를 바탕으로, 우연만으로 그 숫자에 가까이 놓일 금액이 몇 개일지 추정합니다. 이는 그 규모에서 금액이 매끄럽게 분포한다고 가정합니다. 그렇지 않다면 딱 떨어지는 금액의 초과분 집계가 실제와 어긋날 것입니다.
- **F19** (critical, segment 142): “잡아낼 수 있는 패턴의 크기” drops “how small”: the limitation is that the smallest detectable pattern varies by currency and period, not that patterns the method detects vary in size.  
  Proposed fix: 이 방법으로 얼마나 작은 패턴까지 감지할 수 있는지는 통화와 기간에 따라 다릅니다.
- **F20** (major, segment 154): “지갑에서 누군가 … 보낸다고” drops the wallet's role in letting the user send a dollar-specified amount. “들쭉날쭉한 sats 수” then suggests fluctuation rather than a single amount that is not round.  
  Proposed fix: 예를 들어 어떤 지갑에서 이용자가 “100달러어치 비트코인”을 보낼 수 있다고 가정해 보겠습니다. 이 경우 비트코인 금액은 그날 100달러로 살 수 있는 만큼이 될 것이고, sats로는 대개 딱 떨어지지 않으며 달러로만 딱 떨어질 것입니다(연구의 일일 종가가 보내는 사람의 환율과 같을 필요는 없습니다).
- **F21** (major, segment 163): “통화와 규모 구간의 조합별로” implies one currency paired with one size bin. The English specifies a currency and a set of size bins.  
  Proposed fix: 통화 하나와 규모 구간의 한 묶음을 기준으로, 검정에 포함된 날짜 전체에 대해:
- **F22** (major, segment 185): “플라시보 16개의 범위” can be read as the range of the comparison exchange rates themselves. The table gives the range of estimates obtained by applying those rates.  
  Proposed fix: 가상의 비교 환율 16개로 구한 추정치의 범위
- **F23** (major, segment 296): “결과는 기술통계로만 제시합니다” misstates the limitation following the disclosure that there was no multiple-testing correction. The results describe the observed pattern; they are not presented as confirmatory tests.  
  Proposed fix: 따라서 이 결과는 관찰된 양상을 설명하기 위한 것이며 확인 검정 결과가 아닙니다.
- **F24** (major, segment 299): “기술통계로 제시한 보조 결과” makes the distinction about the type of statistics used. The English distinguishes a descriptive secondary result from a confirmatory test.  
  Proposed fix: 이는 관찰된 양상을 설명하는 보조 결과이지 확인 검정은 아니며, 더 엄격한 측정 방식은 확인 데이터에서 다시 실행하지 않았습니다.
- **F25** (critical, segment 330): “검정한 것이 없었습니다” states absence rather than reporting that the authors found no such test. “각 통화를 … 금액에서 분리하여” also obscures that it is dollar-round amounts that are set aside in calculating the other currencies' results.  
  Proposed fix: 검토한 연구에서는 일별 환율과 가상의 비교 환율을 사용해, 비트코인 금액이 여러 국가 통화로 딱 떨어지는지를 검정한 사례를 찾지 못했습니다. 이 연구는 달러 이외 통화를 분석할 때 달러로 딱 떨어지는 금액을 따로 빼는 방식으로, 2020년부터 2026년까지의 데이터에 대해 그런 검정을 하나 추가합니다.
- **F26** (major, segment 332): “우리가 시도한 가상의 통화 … 보다 더 눈에 띄었습니다” is unclear on its own: it sounds like currencies were tried, and it does not tell the reader that the chart compares estimated excess counts under real and invented exchange rates.  
  Proposed fix: 유로로 딱 떨어지는 비트코인 금액의 초과분은 가상의 환율 16개로 각각 계산한 초과분보다 컸습니다
- **F27** (critical, segment 334): “가상의 통화 열여섯 개는 … 100개당 초과분이 많아야 0.06개” reads as a shared ceiling across currencies. The accompanying figures show that 0.06 is the maximum for the euro's comparisons, not for the yuan, yen or pound comparisons.  
  Proposed fix: 2023년부터 2026년 11월까지의 비트코인 금액을 보여 주는 점 차트입니다. 유로에 적용한 가상의 환율 열여섯 개가 보여 주는 우연에 따른 초과분은 금액 100개당 많아야 0.06개입니다. 실제 유로 수치는 0.19개로 이를 크게 웃돕니다. 위안과 엔은 각각의 가상 환율에서 나온 범위 안에 있고, 파운드는 그 범위보다 낮습니다.
- **F28** (critical, segment 339): The repeated alt text again makes “많아야 0.06개” sound like a ceiling applying to all the currencies. It applies to the comparison estimates for the euro.  
  Proposed fix: 2023년부터 2026년 11월까지의 비트코인 금액을 보여 주는 점 차트입니다. 유로에 적용한 가상의 환율 열여섯 개가 보여 주는 우연에 따른 초과분은 금액 100개당 많아야 0.06개입니다. 실제 유로 수치는 0.19개로 이를 크게 웃돕니다. 위안과 엔은 각각의 가상 환율에서 나온 범위 안에 있고, 파운드는 그 범위보다 낮습니다.
- **F29** (critical, segment 344): “그중 세 개가 그만큼 큽니다” suggests that three values equalled the yuan estimate. The comparison counts estimates at least as large. The compared quantities are estimates obtained from the rates, not the rates themselves.  
  Proposed fix: 위안의 0.15%는 가상의 환율을 적용해 얻은 추정치 범위 안에 있습니다(가상의 환율 세 개에서 위안 수치 이상인 추정치가 나왔습니다).
- **F30** (major, segment 348): “가상의 환율, 가장 낮은 것부터 가장 높은 것까지” labels the numbers as exchange rates. The numbers are the lowest and highest estimates calculated using those rates.  
  Proposed fix: 가상의 환율로 구한 추정치, 최솟값부터 최댓값까지
- **F31** (major, segment 368): “보내는 사람이든 소프트웨어든 달러로 정해졌다는” leaves the actor grammatically unattached and can read as if the sender or software itself was denominated in dollars. These are two possible agents that set the amounts.  
  Proposed fix: 이는 일부 금액을 보내는 사람이나 소프트웨어가 달러로 정했을 가능성과 부합합니다. 기록만으로는 어느 쪽인지 알 수 없습니다.
- **F32** (major, segment 370): “거스름돈, 수수료 공제, 일괄 처리, 거래소 출금 규칙은 어떤 금액이 나타나는지가 달라질 수 있지만” fails to state the relationship clearly: those mechanisms can shift which amounts appear, but the data do not show the direction of the shift.  
  Proposed fix: 거스름돈, 수수료 공제, 일괄 처리, 거래소 출금 규칙에 따라 나타나는 금액이 달라질 수 있지만, 어느 방향으로 달라지는지는 데이터로 알 수 없습니다.
- **F33** (major, segment 371): “사용자와 서비스가 기본값과 함께 달라질 것입니다” can be read as a prediction that users and services would change when defaults change. The English means that the wallets being compared would differ in users and services as well as in defaults.  
  Proposed fix: 이를 구분하려면 기본 통화가 서로 다른 지갑에서 나온 금액을 비교해야 합니다. 그렇게 비교하더라도 지갑마다 기본 통화뿐 아니라 이용자와 서비스도 다를 것입니다.
- **F34** (critical, segment 373): “우리 방법의 특이한 결과” calls the initial euro signal a peculiar result. It loses the finding that much of the signal was an artefact produced by the method and was corrected.  
  Proposed fix: 처음에 보인 유로 패턴의 상당 부분은 측정 방법 자체가 만들어 낸 인위적 왜곡으로 드러났고, 이를 바로잡았습니다.
- **F35** (major, segment 392): “딱 떨어지는 금액에서의 근접 수와 기대 수” can read as counts at exact round amounts. The published counts are observed and expected counts in the near bands around those amounts.  
  Proposed fix: 날짜, 통화 또는 가상의 환율, 규모 구간별로 딱 떨어지는 금액의 근접 구간에 실제로 들어온 출력의 개수, 그 구간의 기대 개수, 대상 출력 수를 제공합니다.

## Could not verify

- The linked pages and the rendered charts were not supplied, so headings on other pages and the pairing of chart text with the rendered marks could not be checked directly.
- The English alt text in segments 334 and 339 does not explicitly attach the 0.06 ceiling to the euro. The accompanying chart note and table support that reading.
