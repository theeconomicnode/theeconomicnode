# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e95cd72c2c51c6e621d18a1ee9060d5c12a6c795da0e9201f189001dd0bbecc3`; 20038 tokens in, 11121 out; about $0.15.

Segments reviewed this round: [1, 2, 5, 15, 16, 23, 24, 45, 48, 72, 90, 91, 99, 101, 121, 127, 136, 141, 142, 208, 213, 215, 224, 226, 273, 274, 278, 281, 283, 284, 286, 311] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Korean changes the purpose stated in the search description, blurs what several reported percentages and timing estimates measure, and weakens a disclosure about how the analysis was frozen. These are material differences for a labelled translation.

## Findings

- **F1** (major, segment 1): “함께 속도를 늦출 수 있었습니다” leaves the object unstated. Read on its own, the title can mean that the miners could slow their own work, without saying that they could slow Bitcoin's block production.  
  Proposed fix: 비트코인 채굴자들은 함께 블록이 나오는 속도를 늦출 수 있었습니다. 실제로 그랬을까요?
- **F2** (critical, segment 2): “다음 난이도 조정을 쉽게 하려고” makes the adjustment process itself easier, rather than making mining easier after the next adjustment. “블록 속도” also leaves open whether the text means block production or propagation.  
  Proposed fix: Replace “다음 난이도 조정을 쉽게 하려고 블록 속도를 늦추거나 시각을 옮겼다는” with “다음 조정 때 채굴 난이도를 낮추려고 블록 생성 속도를 늦추거나 블록에 적힌 시각을 바꿨다는”.
- **F3** (major, segment 2): “채굴자들이” drops “Bitcoin,” leaving the standalone search description without its subject's name.  
  Proposed fix: Replace “채굴자들이” with “비트코인 채굴자들이”.
- **F4** (critical, segment 5): “느려진 정도나 … 치우친 정도가 의미 있는 수준에 이르지는 않았습니다” reads as saying that both effects occurred but were small. The English reports that the analysis found neither effect at a meaningful size.  
  Proposed fix: 네트워크 전체에서 평균적으로 의미 있는 수준의 블록 생성 둔화나 블록에 적힌 시각이 늦은 쪽으로 치우치는 현상은 발견하지 못했습니다.
- **F5** (critical, segment 23): “블록 생성이 느려지거나 기록 시각이 늦은 쪽으로 치우친 정도가 … 이르지 않았습니다” treats the slowdown and shift as observed effects whose sizes fell short. The English says that neither was found at a meaningful size in the network-wide average.  
  Proposed fix: 네트워크 전체에서 평균적으로 의미 있는 수준의 블록 생성 둔화나 블록에 적힌 시각이 늦은 쪽으로 치우치는 현상은 발견하지 못했습니다.
- **F6** (critical, segment 45): “블록 생성 속도” makes −0.8% and +1.6% read as changes in production speed, for which a positive value suggests faster blocks. The comparison is based on time taken, for which a positive value means slower blocks.  
  Proposed fix: 그런데도 2009년 12월 이후 분석 요건을 충족한 470개 기간을 두 절반으로 나누어 보면, 양쪽 모두에서 조정 전 마지막 날에 블록이 나오는 데 걸린 시간은 추세에서 크게 벗어나지 않았습니다. 마지막 날의 추세 대비 편차에서 기간 중간에 같은 방식으로 구한 편차를 빼면, 한쪽 절반에서는 −0.8%, 다른 쪽에서는 +1.6%였고, 둘 다 2% 이내였습니다.
- **F7** (major, segment 72): “인접한 블록” suggests the immediately adjacent blocks. The English says “nearby recorded times” and does not limit the comparison to immediate neighbors.  
  Proposed fix: ‘예상보다 늦다’는 것은 주변 블록에 적힌 시각을 기준으로 잰 것이지, 실제 시각을 기준으로 잰 것이 아닙니다.
- **F8** (critical, segment 121): “짝수 기간 데이터를 물리적으로 차단해 두지는 않았습니다” describes a lack of physical access blocking, rather than disclosing that the even-period data were not physically set aside. The distinction matters because the two halves shared boundary timestamps.  
  Proposed fix: 동결 전에 짝수 기간의 결과를 계산하지는 않았지만, 짝수 기간 데이터 자체를 물리적으로 따로 떼어 두지는 않았습니다.
- **F9** (major, segment 127): “두 쌍 모두 기준보다 훨씬 작으며” leaves “기준” pointing back to the detection and power benchmarks just discussed. The English compares the two pairs of detection figures with the tests’ decision thresholds.  
  Proposed fix: 두 쌍의 수치는 모두 사전에 정한 각 검정의 판정 기준보다 훨씬 작으며, 차이는 두 절반의 산포에서 나오는 것이지 방법이 바뀐 것이 아닙니다.
- **F10** (critical, segment 136): “네트워크 전체를 대상으로 산출한 두 시간 지표” omits “average.” The negative result is for two network-wide averages, not for all timing behavior across the network.  
  Proposed fix: 검정한 절반에서 네트워크 전체의 평균을 나타내는 두 시간 지표에서는 경제적으로 의미 있는 블록 생성 둔화나 기록 시각이 늦은 쪽으로 치우치는 현상이 나타나지 않았습니다.
- **F11** (critical, segment 142): “그 경우 구간의 폭을 얼마나 과소평가했는지” presupposes that the width was underestimated if neighboring periods moved together. The English says the intervals could be too narrow and leaves the possible extent unknown.  
  Proposed fix: 적정한 폭보다 얼마나 좁을 수 있는지는 알 수 없으며, 두 판정 모두 기간이 서로 독립이라는 가정에 달려 있습니다.
- **F12** (critical, segment 208): “마지막 날 블록이 평균 5.1% 느리게 나왔습니다” reads as a raw last-day slowdown. The 5.1% is the subgroup average on H1, which compares the last day with its preceding trend and subtracts the equivalent mid-period comparison.  
  Proposed fix: Replace “중 검정한 절반에 속하는 49개 기간에서는 H1 지표로 볼 때 마지막 날 블록이 평균 5.1% 느리게 나왔습니다” with “ 중 검정한 절반에 속하는 49개 기간에서 H1 지표는 평균 5.1%의 둔화를 나타냈습니다. 이 지표는 마지막 날의 추세 대비 소요 시간 편차에서 기간 중간에 같은 방식으로 구한 편차를 뺀 값입니다”.
- **F13** (major, segment 213): The source citation uses “우리의 블록 공급 연구” in place of the exact English title and bracketed Korean title required for citations of the project's own pages.  
  Proposed fix: Keep the existing link and use the format <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">정확한 영문 제목 [한국어 제목]</a> for its text. Fill in both titles from the cited page; the URL slug is not enough to verify them.
- **F14** (major, segment 215): “비트코인 블록 시간을 보고” can mean that Kim and Seo looked at recorded timestamps. The next sentence says they did not test timestamps; the first clause should distinguish when blocks came from the timestamps written on them.  
  Proposed fix: Replace “2022년과 2023년 비트코인 블록 시간을 보고” with “2022년과 2023년에 비트코인 블록이 나온 간격을 살펴본 결과”.
- **F15** (critical, segment 215): After “모형화했고,” the separate assertion “나타나지 않았으며 … 나타났습니다” does not explicitly attribute the 2026 and later-halving results to the model. It can read as a report of observed outcomes.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç and Akar</a>는 수수료에 따라 채굴 공백이 언제 생길지를 모형화했습니다. 모형에서는 2026년 조건에서 채굴 공백이 나타나지 않았고, 반감기가 여러 차례 더 지난 조건에서만 나타났습니다.
- **F16** (major, segment 224): “채굴자가 시간을 바꿀 수 있는 방법” sounds as if both methods change the clock or the recorded time. The first method changes how quickly blocks actually come.  
  Proposed fix: 채굴자가 블록이 나오는 간격이나 블록에 적히는 시각에 영향을 줄 수 있는 방법은 두 가지입니다.
- **F17** (major, segment 274): “시대별 타임스탬프 이동과 기준” does not tell a reader encountering the caption on its own that “시대” means a range of years or that the chart compares times written on Bitcoin blocks. “모든 시대가 … 아래” also makes the eras, rather than the averages, the things being compared.  
  Proposed fix: Use “<b>연도 구간별 비트코인 블록 기록 시각의 차이와 600초 기준.</b> 각 막대는 검정에 사용한 데이터의 절반에서 해당 연도 구간에 속하는 기간별 기록 시각 차이를 평균한 값입니다. 파선은 600초를 나타냅니다. 모든 연도 구간의 평균이 이 기준보다 훨씬 낮습니다.”
- **F18** (major, segment 274): “인접한 블록” narrows “nearby recorded times” to what reads as the immediately adjacent blocks.  
  Proposed fix: ‘더 늦다’는 것은 주변 블록에 적힌 시각을 기준으로 잰 것이지, 실제 시각을 기준으로 잰 것이 아닙니다.
- **F19** (major, segment 281): “규칙은 … 보상을 주고 … 비용을 지웁니다” can read as a payout and a charge imposed by the protocol. The English contrasts a benefit shared by miners with a cost borne only by the miners who slow down.  
  Proposed fix: 비트코인의 난이도 규칙에 따르면, 채굴자들이 함께 채굴 속도를 늦추면 그 이득은 모든 채굴자에게 돌아가지만, 비용은 실제로 속도를 늦춘 채굴자만 부담합니다.
- **F20** (critical, segment 281): “치우친 정도는 … 수준에 이르지 않았습니다” treats both effects as observed. The next sentence also leaves out the explicit “one” and does not make clear that 74 seconds is an average, not the result for a single block.  
  Proposed fix: 검정한 235개 기간의 네트워크 전체 평균에서는 경제적으로 의미 있는 블록 생성 둔화나 블록에 적힌 시각이 늦은 쪽으로 치우치는 현상이 나타나지 않았습니다. 측정 가능한 효과는 하나였습니다. 각 기간의 마지막 블록에 적힌 시각이 평균적으로 예상보다 74초 늦었다는 점입니다. 이는 기준의 약 팔분의 일에 해당하며, 그 원인은 파악하지 못했습니다.
- **F21** (critical, segment 284): “모두가 이득을 보지만” says that every member gains if everyone holds back. The English says the group gains, then separately compares the incentives of individual members.  
  Proposed fix: 이 연구에 깔린 물음은 비트코인보다 훨씬 오래되었습니다. 구성원 모두가 자제하면 집단 전체로는 이득이지만, 각 구성원은 자제하지 않는 편이 더 이득이라면, 그래도 자제할까요?
- **F22** (critical, segment 284): “느려지거나 … 치우친 정도는 의미 있는 수준에 이르지 않았습니다” reads as a finding that the two effects occurred at small sizes, rather than that neither appeared at a meaningful size in the network-wide average.  
  Proposed fix: 우리가 검정한 기간의 네트워크 전체 평균에서는 의미 있는 수준의 블록 생성 둔화나 블록에 적힌 시각이 늦은 쪽으로 치우치는 현상이 나타나지 않았습니다.
- **F23** (major, segment 286): The source citation uses “블록이 평소보다 느리게 나올 때 수수료가 어떻게 반응하는지에 관한 우리 연구” rather than the required exact English title and bracketed Korean title.  
  Proposed fix: Keep the existing link and use the format <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">정확한 영문 제목 [한국어 제목]</a> for its text. Fill in both titles from the cited page.
- **F24** (critical, segment 286): “느려지거나 … 치우친 정도는 의미 있는 수준에 이르지 않았습니다” implies the analysis observed both effects and found them small. The English reports not finding either at a meaningful size.  
  Proposed fix: 네트워크 전체에서 평균적으로 의미 있는 수준의 블록 생성 둔화나 블록에 적힌 시각이 늦은 쪽으로 치우치는 현상은 발견하지 못했습니다.
- **F25** (critical, segment 311): “동결되었고 … 함께 있습니다” says the proof and files are present alongside the protocol, without saying that the synthetic tests and split file were part of the freeze. “증명 파일” also adds a file designation that the English “proof” does not state.  
  Proposed fix: <b>프로토콜:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a>(SHA-256 <code>6e1fee56…1956</code>)는 매니페스트 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a>(SHA-256 <code>4826cc57…d59d</code>)에 동결되었습니다. 동결 기록에는 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps 증명</a>이 함께 제시되며, 합성 테스트와 분할 파일도 이 동결에 포함되었습니다. 확인에 사용한 절반의 데이터를 분석하기 전에 기록된 비트코인 블록 980,194가 이 증명을 뒷받침합니다.
- **F44@r1@r2** (critical, segment 152): “확인 데이터를 보기 전에” makes the unspecified “before looking” an explicit claim that the confirmation data had not been viewed. The chronology establishes the order of the analysis, not whether anyone had viewed those data.  
  Proposed fix: 확인 검정을 실행하기 전에 정한 것

## Could not verify

- The exact English and Korean titles of the block-supply study cited in segments 213 and 286 are not supplied; the link slug does not verify either title.
- The omitted segments prevent verification of page-wide first-use glosses, including whether “체인” had already been explained before segment 215.
