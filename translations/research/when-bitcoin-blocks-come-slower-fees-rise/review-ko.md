# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `68c09601d401547214742f3ff181d977ef79101149f8717d967b738bc273ccea`; 43022 tokens in, 12741 out; about $0.21.

## Verdict

Only after the fixes below. The Korean text needs to clarify what several charts measure, preserve the comparison between consecutive periods, and correct wording that changes the interpretation of statistical results or makes an untested explanation sound assumed.

## Findings

- **F1** (major, segment 1): The standalone title introduces the unexplained term “블록” where the English simply says Bitcoin sometimes ran slow. “블록이 가끔 느리게 나왔습니다” also leaves unclear whether blocks arrived less often or took longer to process.  
  Proposed fix: 비트코인의 트랜잭션 묶음이 평소보다 뜸하게 나올 때가 있었습니다. 그때 수수료도 올랐을까요?
- **F2** (critical, segment 2): “가장 싼 공간에서 가장 컸습니다” does not say what was greatest. “꽉 찬 블록과 큰 채굴자의 영향” frames the uncertainty as being about their influence, rather than whether either mattered at all.  
  Proposed fix: 2016–2024년 비트코인에서는 트랜잭션 묶음인 블록이 더 뜸하게 나올 때 공간 한 단위당 수수료가 올랐고, 더 자주 나올 때는 내렸습니다. 오르내린 폭은 수수료가 가장 낮은 공간에서 가장 컸습니다. 꽉 찬 블록이나 대형 채굴자가 이 관계에 영향을 주는지는 확정되지 않았습니다.
- **F3** (major, segment 4): As in segment 1, the heading inserts the unexplained “블록” and makes frequency sound like the speed of an individual block.  
  Proposed fix: 비트코인의 트랜잭션 묶음이 평소보다 뜸하게 나올 때가 있었습니다. 그때 수수료도 올랐을까요?
- **F4** (major, segment 16): “공간 일부를 묶어 두었을” can sound like locking or reserving space. The hypothesis is that miners did not make some available space available to transactions.  
  Proposed fix: <b>보여 주지 않는 것:</b> 이유입니다. 비트코인의 트랜잭션 묶음인 블록을 추가하는 채굴자들이 수수료를 올리려고 블록 공간의 일부를 트랜잭션에 내주지 않았을 수도 있습니다. 이 연구로는 실제로 그렇게 한 채굴자가 있었는지 알 수 없습니다.
- **F5** (critical, segment 23): “블록이 10% 느리게 나온” leaves the 10% open to being read as a change in the time an individual block took. The study defines it as 10% fewer blocks per day.  
  Proposed fix: 비트코인에서 트랜잭션 묶음인 블록이 하루에 10% 적게 나온 기간에는 일반적인 수수료가 약 36% 더 높았습니다
- **F6** (major, segment 51): “블록이 느리게 나온” adds an unexplained Bitcoin term to the standalone title without telling readers what ran slower. The 124 periods are selected by a drop in the daily number of blocks, not by the speed of individual blocks.  
  Proposed fix: 비트코인에서 하루에 나오는 트랜잭션 묶음인 블록 수가 줄어든 기간은 124개였으며, 그중 78개에서 일반적인 수수료가 올랐습니다
- **F7** (critical, segment 52): “한 두 주 기간” can be read as “한두 주,” meaning one or two weeks. Each dot compares two periods of exactly two weeks.  
  Proposed fix: 점 하나는 비트코인에서 두 주 동안의 수치를 바로 앞 두 주의 수치와 비교한 것입니다(2016–2024년).
- **F8** (major, segment 66): “세로” names the vertical axis but drops the directional cue in “Up.” A reader can take the axis to show the level of the typical fee rate rather than its change from the preceding period.  
  Proposed fix: 점 하나는 두 주 동안의 수치를 바로 앞 두 주의 수치와 비교한 것입니다. 점이 위에 있을수록 대표 수수료율의 변화가 더 높은 쪽입니다.
- **F9** (major, segment 82): “점들은 오른쪽 위로 기웁니다” describes the dots themselves as tilting. The English describes the overall distribution of the points.  
  Proposed fix: 점들의 분포는 전반적으로 오른쪽으로 갈수록 높아지는 경향을 보입니다.
- **F10** (major, segment 87): “공간 일부를 묶어 두는” obscures the hypothesized withholding of usable capacity. “가격이 크게 오르내리는” also adds large up-and-down movements where the example only calls for a price swing.  
  Proposed fix: 입찰, 블록에 넣을 트랜잭션의 선별, 채굴자가 블록 공간의 일부를 트랜잭션에 내주지 않는 것은 모두 가능한 설명이지만, 어느 것도 관찰되지 않았습니다. 그러나 다른 요인도 같은 결과를 낳을 수 있습니다. 채굴자나 마이닝 풀이 블록 공간의 일부를 트랜잭션에 내주지 않아도 수수료가 오르고 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 수 있습니다. 가격이 출렁일 때 활동이 갑자기 몰리는 경우처럼, 채굴과 수요를 함께 움직이는 요인도 둘을 이어 줄 수 있습니다.
- **F11** (critical, segment 88): “꽉 찬 블록의 비율이 연구한 기간들의 중앙값보다 높을 때” gives the median of the periods, rather than the median of their full-block shares. “왜 그랬는지” then reads as though a miner did restrict space, which the test did not settle.  
  Proposed fix: 블록이 더 꽉 찼을 때(그 기간에 꽉 찬 블록의 비율이 연구 대상 기간별 비율의 중앙값보다 높을 때) 효과가 더 강했을까요? 소수의 큰 마이닝 풀이 블록 대부분을 찾았을 때 더 강했을까요? 데이터로는 어느 쪽도 확정할 수 없었습니다. 따라서 실제로 공간을 제한한 채굴자가 있었는지, 있었다면 그 이유가 무엇인지는 여전히 알 수 없습니다.
- **F12** (critical, segment 116): “그 기간을 보기 전에 정한 자체 실행 스크립트와 규칙” can read as saying that the script and rules have already been set. The English promises that they will be set before the 2027 periods are seen.  
  Proposed fix: 2027년의 기간별 데이터를 보기 전에 그 검정에만 쓸 별도 실행 스크립트와 규칙을 정할 것입니다. 그 검정은 날짜를 붙인 새 버전으로 발표하고, 이 버전은 그대로 보존합니다.
- **F13** (major, segment 130): The added gloss “채굴 보상을 받는 첫 트랜잭션” makes the transaction sound like the recipient of the reward, and can be read as the first among several transactions that receive rewards.  
  Proposed fix: coinbase(채굴 보상을 지급하는 데 쓰이는 블록의 첫 트랜잭션)
- **F14** (critical, segment 136): “싼 쪽 빼기 비싼 쪽 구간” can mean subtracting one interval from the other, and “상대적 블록 포화 구간” makes the interval sound like a range of fullness levels. These are intervals for two estimated contrasts.  
  Proposed fix: 이번 실행에서 새로 나온 것은 부트스트랩 구간, 사전에 고정한 블록 포화도 구분, 수수료율이 낮은 쪽과 높은 쪽의 기울기 차이에 대한 구간, 블록 포화도에 따른 기울기 차이를 기준 기울기 대비 비율로 나타낸 구간, 그리고 민감도 분석입니다.
- **F15** (critical, segment 139): “H1b는 p10과 p90만 검정합니다” can mean that the two percentiles are tested separately. H1b tests only the contrast between them.  
  Proposed fix: H1b가 검정하는 것은 p10과 p90의 차이뿐입니다(p10과 중앙값 중 어느 쪽이 더 큰지는 점추정치끼리 비교한 것입니다).
- **F16** (major, segment 141): “기본 수수료 설정과 재설정” reads as setting and resetting a wallet default. The English lists defaults and repricing as distinct possible influences.  
  Proposed fix: 지갑의 기본 수수료 설정과 수수료 재조정
- **F17** (critical, segment 142): “2,000회 재표본추출(과 블록 길이·포화 변형)” blurs what the audit replayed. “정의되지 않은 표본 2.5% 규칙” also leaves unclear that 2.5% refers to the share of draws with undefined results.  
  Proposed fix: 2,000회의 재표본추출과 블록 길이 및 블록 포화도 정의를 달리한 분석을 다시 실행해 점검한 결과, 추정값이 정의되지 않거나 설계행렬의 랭크가 부족한 재표본은 없었습니다. 따라서 추정값이 정의되지 않은 재표본의 비율에 관한 프로토콜의 2.5% 규칙은 발동하지 않았고, 결과 유형도 바뀌지 않았습니다.
- **F18** (critical, segment 153): “하나로 보는 방식” does not say whether untagged blocks were treated as one block or assigned to one miner. The latter is essential to the second concentration scenario.  
  Proposed fix: 표시 없는 블록은 각 블록을 서로 다른 채굴자가 찾았다고 보는 방식과, 그 블록을 모두 한 채굴자가 찾았다고 보는 방식으로 나누어 집계했습니다.
- **F19** (critical, segment 158): “수수료율 백분위수가 영인” can mean that the percentile rank is zero. The exclusion applies when the fee rate at a percentile is zero.  
  Proposed fix: 가격 수익률이 없거나 해당 백분위수에서의 수수료율이 영인 쌍은 제외합니다.
- **F20** (major, segment 164): This first use of “sats” does not gloss the unit as required. “기간 표에서 실행” also sounds as if the rebuild runs inside the table, rather than taking the table as input.  
  Proposed fix: Replace “가상 바이트당 sats 단위” with “가상 바이트당 sats 단위이며, sat 하나는 비트코인의 일억분의 일입니다” and replace the rebuild sentence with “재구성에는 블록별 데이터가 아니라 기간 표를 입력으로 사용합니다. 데이터 추출과 기간별 표 작성은 별개의 단계입니다.”
- **F21** (critical, segment 165): As in segment 158, “수수료율 백분위수가 영인” can put the zero on the percentile rank instead of on the fee-rate value.  
  Proposed fix: 가격 수익률이 없거나 해당 백분위수에서의 수수료율이 영인 쌍
- **F22** (critical, segment 173): “8쌍 블록” does not clearly say what the eight pairs count and can be taken as eight pairs of Bitcoin blocks. Each bootstrap block contains eight pairs of periods.  
  Proposed fix: 구간은 95% 순환 이동 블록 부트스트랩 구간입니다(재표본추출용 블록 하나당 기간 8쌍, 재표본추출 2,000회, 백분위수 방식).
- **F23** (critical, segment 191): “기울기 분모” sounds like the denominator used to calculate a slope. The slope itself is the denominator held fixed when calculating the concentration ranges.  
  Proposed fix: 집중도 관련 구간을 계산할 때는 비율의 분모에 쓰인 기울기를 고정값으로 취급합니다.
- **F24** (critical, segment 197): “수수료가 약 7.7% 낮아진다고 보았습니다” turns a comparative estimate of lower fees into a claim about fees falling. The English reports an estimated difference, not a before-and-after decline.  
  Proposed fix: 실효 블록 크기가 1% 더 클 때 수수료는 약 7.7% 더 낮다는 추정 결과를 얻었습니다.
- **F25** (major, segment 218): “다른 시장에서는 거의 볼 수 없는 방식으로 변합니다” says that this way of changing rarely occurs in other markets. The English says few markets let us observe a supply change like this.  
  Proposed fix: 이 시장에서는 다른 시장에서는 좀처럼 관찰하기 어려운 블록 공간 공급의 변화를 살펴볼 수 있습니다.
- **F26** (critical, segment 219): “두 주 기간마다 오르내렸습니다” can say that the daily block count rose and fell within every two-week period. The chart compares rates between periods.  
  Proposed fix: 비트코인의 하루 블록 수는 두 주 단위 기간을 비교하면 늘기도 줄기도 했습니다
- **F27** (major, segment 220): “블록의 하루 수, 두 주 기간별” is a machine-like fragment that leaves a standalone reader to work out whether the chart plots individual days or a daily rate for each two-week period.  
  Proposed fix: 2016–2024년의 두 주 단위 기간별 하루 평균 블록 수입니다. 블록은 비트코인이 약 십 분마다 추가하는 트랜잭션 묶음입니다.
- **F28** (major, segment 225): “선 위의 각 점” can mean the points above the line, particularly because the next sentence uses “점선 위” to mean just that. The English refers to every point making up the plotted line.  
  Proposed fix: 그래프의 실선을 이루는 각 점은 두 주 동안의 하루 평균 블록 수를 나타냅니다. 그 기간이 시작된 해에 점을 표시했으며, 이 값은 하루의 블록 수 한도가 아닙니다.
- **F29** (major, segment 237): “같은 큰 패턴” turns “the same broad pattern” into a statement about the pattern's size. The point is that the two mechanisms can look alike overall.  
  Proposed fix: 일반적인 경쟁과 채굴자가 일부러 블록 공간을 제한하는 행동은 전반적으로 같은 패턴을 만들어 낼 수 있습니다.
- **F30** (critical, segment 254): “평소 수수료 반응” suggests the response during ordinary times, rather than the study's reference response. “상한 시나리오 측정은 전부” also obscures that the range, not a set of individual measurements, lies wholly to the right of zero.  
  Proposed fix: <b>읽는 법:</b> 각 점은 기준이 되는 수수료 반응이 얼마나 달라지는지를 나타내며, 점에 붙은 선은 그 추정치의 범위입니다. 영의 왼쪽은 더 강한 반응, 오른쪽은 더 약한 반응입니다. −25%에서 +25%까지의 음영 구간은 실질적으로 중요하지 않다고 판단한 변화 폭입니다. 블록 포화도의 경우 범위가 영을 가로지르므로 결론을 내릴 수 없습니다. 집중도에 대해서는 두 방식의 결과가 일치하고, 효과가 충분히 크며 예측한 방향과 같아야 했습니다. 상한 시나리오의 범위는 전체가 영의 오른쪽에 있어 공간 제한 가설의 예측과 반대로 더 약한 반응을 나타냅니다. 하지만 하한 시나리오의 범위는 영을 가로지르므로 이 질문 역시 결론을 내릴 수 없습니다.
- **F31** (critical, segment 257): “평소 반응” suggests a denominator measured during normal times. The column expresses a change as a share of the reference response.  
  Proposed fix: 수수료 반응의 변화(기준 수수료 반응 대비 비율)
- **F32** (major, segment 271): “점들은 … 기울며” makes the points themselves tilt, and “새 검정이 아니라 기술로 추가했습니다” does not plainly convey that the counts were added only to describe the observed data.  
  Proposed fix: 점들의 분포는 왼쪽 아래에서 오른쪽 위로 향하는 경향을 보입니다. 블록이 더 뜸하게 나온 기간에는 수수료가 더 높았습니다. 선은 비트코인 가격을 감안해 추정한 관계입니다. 단순 집계는 동결된 검정을 실행한 뒤 관측 데이터를 설명하기 위해 추가한 것이며, 새 검정이 아닙니다.
- **F33** (major, segment 273): “일반적인 경쟁이 큰 패턴과 부합하지만” says competition fits a large pattern. The English says it fits the overall pattern, without asserting any magnitude here.  
  Proposed fix: 일반적인 경쟁은 전반적인 패턴과 부합하지만, 이 검정으로는 일반적인 경쟁과 의도적인 블록 공간 제한을 구별할 수 없었습니다.
- **F34** (major, segment 274): “쓸 수 있는 공간 일부를 묶어 두는” can suggest that capacity is locked or reserved. The mechanism is not making some usable space available to transactions.  
  Proposed fix: 입찰, 블록에 넣을 트랜잭션의 선별, 채굴자가 블록 공간의 일부를 트랜잭션에 내주지 않는 것은 모두 가능한 설명이지만, 어느 것도 관찰되지 않았습니다.
- **F35** (major, segment 275): “공간 일부를 묶어 두어도” obscures the withholding mechanism, and “가격이 크게 오르내리는” adds a claim about the size and up-and-down pattern of the price movement.  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간의 일부를 트랜잭션에 내주지 않아도 수수료가 오르고 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 수 있습니다. 가격이 출렁일 때 활동이 갑자기 몰리는 경우처럼, 채굴과 수요를 함께 움직이는 요인도 둘을 이어 줄 수 있습니다.
- **F36** (critical, segment 276): “그리고 왜 그랬는지” reads as if a miner did restrict space and only the reason remains unknown. Whether anyone did so is itself unresolved.  
  Proposed fix: 따라서 실제로 공간을 제한한 채굴자가 있었는지, 있었다면 그 이유가 무엇인지는 여전히 알 수 없습니다.
- **F37** (major, segment 315): “검정을 다시 만들기” suggests designing or reconstructing the test itself, rather than reproducing the existing test from the published data.  
  Proposed fix: 공개된 기간 표를 사용한 검정 재현

## Could not verify

- The English “both” in segments 96 and 152 has no explicit pair of antecedents in those segments. The Korean preserves that ambiguity rather than guessing.
- Segment 186 does not unambiguously say whether one scenario classified as opposite and the other as no material interaction is sufficient for “not supported.” The Korean allows that combination; the protocol would be needed to verify it.
- The rendered charts and the headings of linked pages outside the supplied segments were not available to check.
