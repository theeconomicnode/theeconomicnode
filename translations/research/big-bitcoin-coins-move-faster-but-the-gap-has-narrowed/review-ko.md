# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2eb407179ac57f18ffb1d5b42bfa6fb70e68187a8002949907161cd3a5621449`; 53934 tokens in, 13437 out; about $0.24.

## Verdict

Only after the fixes below. The headlines need to distinguish spending frequency from the amount spent and a narrowing gap from an outright decline. Several other passages need to clarify what was measured, what the held-out data were used for, and what the study does not establish.

## Findings

- **F1** (critical, segment 1): “더 지출되었지만 최근엔 덜합니다” can mean that more bitcoin was spent and that spending itself later declined. The title is about frequency and a narrowing gap between large and small coins.  
  Proposed fix: 2014–25년에는 큰 비트코인 코인이 작은 코인보다 더 자주 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다
- **F2** (critical, segment 4): “더 많이 지출되었지만 … 그 정도가 줄었습니다” points to the amount spent rather than the frequency gap. The heading also omits Bitcoin, which the glossary requires in headings that say “coin.”  
  Proposed fix: 2014–25년에는 큰 비트코인 코인이 작은 코인보다 더 자주 지출(이동)됐지만, 최근에는 그 격차가 줄었습니다
- **F3** (critical, segment 17): “누가 이 코인들을 가지고 있는지” asks who has the coins, which may be a custodian. The limitation here is about who owns them.  
  Proposed fix: Replace “누가 이 코인들을 가지고 있는지” with “이 코인들의 소유자가 누구인지”.
- **F4** (major, segment 18): “양쪽 끝” does not identify the two ends of the size range, and “격차를 세는” makes the gap sound like something counted rather than calculated.  
  Proposed fix: 아래에서는 큰 코인 쪽과 작은 코인 쪽에서 각각 어떤 변화로 격차가 좁아졌는지(<a href="#gap-two-ways">격차를 계산하는 두 가지 방법</a>), 그리고 그 변화만으로는 보유자에 관해 무엇을 알 수 없는지 살펴봅니다.
- **F5** (major, segment 38): “맨 위에서만” can refer to the top of a chart. Here it means that convergence was not confined to the largest coins.  
  Proposed fix: 2022년 이후 크기별 지출 빈도가 서로 가까워졌고, 이런 변화는 가장 큰 코인 구간에만 나타난 것이 아닙니다. 2014–19년과 2023–25년을 비교하면 세 가지 변화가 나타납니다.
- **F6** (critical, segment 39): “코인은 느려졌습니다” and “오분의 일에서 삼분의 일 수준으로 지출되었습니다” leave the fraction open to being read as a fraction of the amount spent. It refers to spending frequency.  
  Proposed fix: 0.01~1 비트코인 크기의 코인은 지출 빈도가 낮아졌습니다. 2023–25년의 지출 빈도는 2014–19년의 오분의 일에서 삼분의 일 수준이었습니다.
- **F7** (major, segment 42): “각 크기 전체의 비율” can be read as a proportion of the coins within each group. The English distinguishes a group-level spending rate from a count of movements of individual coins.  
  Proposed fix: 이 수치는 크기 구간 전체의 지출 빈도이며, 개별 코인이 몇 번 움직였는지를 센 것이 아닙니다.
- **F8** (major, segment 45): “2026년은 우리 작업이 끝날 때까지 따로 남겨 두었습니다” literally sets aside a year rather than its data. This obscures the held-out-data disclosure in standalone alt text.  
  Proposed fix: 2026년 데이터는 연구의 마지막 단계까지 따로 남겨 두었습니다.
- **F9** (major, segment 48): “2026년은 우리 작업이 끝날 때까지 따로 남겨 두었습니다” literally sets aside a year rather than its data. This obscures the held-out-data disclosure in standalone alt text.  
  Proposed fix: 2026년 데이터는 연구의 마지막 단계까지 따로 남겨 두었습니다.
- **F10** (critical, segment 59): “누구의 지출 빈도도 달라지지 않았는데도” can present unchanged spending habits as an observed fact. In the English, unchanged habits are part of a possible explanation, not a finding.  
  Proposed fix: 또는 사람들의 지출 빈도가 전혀 달라지지 않았더라도, 보유 중인 중간 크기 코인에 더 많은 비트코인이 담기게 되었을 수도 있습니다.
- **F11** (major, segment 63): The explanatory link “why a transaction is not always a payment” remains in English, while its Korean wording sits outside the link. Korean readers do not get the same usable link text.  
  Proposed fix: Replace the parenthetical link with (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">트랜잭션이 항상 지불인 것은 아닌 이유</a>).
- **F12** (critical, segment 69): “그것을 충전하거나” suggests recharging the payments themselves. The limitation is that only transactions that provide the funds for those payments or settle them can appear in Bitcoin’s main record.  
  Proposed fix: Replace “그것을 충전하거나 정산하는 트랜잭션만 나타날 수 있습니다” with “그 지불에 필요한 자금을 마련하거나 그 지불을 정산하는 트랜잭션만 기록에 나타날 수 있습니다”.
- **F13** (critical, segment 87): “어떤 수정도 … 발행하고” does not clearly preserve the conditional “Any revision would be published.” The English sets a rule if the study is revised; it does not announce a revision.  
  Proposed fix: 수정이 있다면 날짜를 명시한 새 버전으로 발행하고, 이 버전은 그대로 보존합니다.
- **F14** (critical, segment 103): “생성되고 지출된 출력의 일별 건수와 가치” can be read as counting only outputs that were both created and spent. The study tabulated creation and spending separately by day and size band.  
  Proposed fix: 두 번째 전체 스캔(블록 0~979,414)에서 생성된 출력과 지출된 출력의 건수와 금액을 각각 날짜별·크기 구간별로 집계했습니다(b1 1,000–9,999 sats … b8 100 BTC 이상).
- **F15** (critical, segment 103): “모집단에서 표본을 추출한 것이 아닙니다” sounds like a statement that no sampling was done. The limitation concerns what the intervals represent: sensitivity to particular months, not population-sampling uncertainty.  
  Proposed fix: 이 구간은 수치가 특정 월에 얼마나 민감한지를 나타내며, 모집단에서 표본을 추출할 때 생기는 불확실성을 나타내지는 않습니다.
- **F16** (major, segment 118): “입력이 하나인 단순 송금” can be read as a remittance or payment rather than a class defined by transaction construction.  
  Proposed fix: Replace “입력이 하나인 단순 송금만 비교했을 때는” with “입력이 하나인 단순 트랜잭션만 비교했을 때는”.
- **F17** (critical, segment 123): “100+ BTC 지출 가치” does not clearly identify the denominator as all bitcoin spent from the 100+ BTC coin band. “코인 수로 가중한” also leaves unclear that each coin receives equal weight in the age average.  
  Proposed fix: 생성 당시 10,000 BTC 이상이었던 코인은 2020–22년에 100+ BTC 코인에서 지출된 비트코인 양의 54%를 차지했습니다(코인마다 같은 비중으로 계산한 평균 나이 0.7일).
- **F18** (critical, segment 128): “그것을 충전하거나” suggests recharging the payments themselves. The limitation is that only transactions that provide the funds for those payments or settle them can appear in Bitcoin’s main record.  
  Proposed fix: Replace “그것을 충전하거나 정산하는 트랜잭션만 나타날 수 있습니다” with “그 지불에 필요한 자금을 마련하거나 그 지불을 정산하는 트랜잭션만 기록에 나타날 수 있습니다”.
- **F19** (critical, segment 148): “코인 가중” does not say whether each coin counts equally or whether the mean is weighted by the bitcoin it contains. The English specifies the former.  
  Proposed fix: 연간 가치 회전율 및 지출 시 평균 나이(일 단위, 코인마다 같은 비중으로 계산). 크기 구간별·기간별:
- **F20** (major, segment 276): “실행이 아직 수집 중이던” leaves it unclear what was still being collected at the time of the timestamp. This is part of the disclosure about when the check was frozen, timestamped, and first inspected.  
  Proposed fix: 확인 데이터를 수집하기 전에 커밋(내부 기록)으로 동결했습니다. 2026년 12월 12일, 검정 실행 과정에서 데이터 수집이 아직 진행 중이고 실행 결과를 열어 보기 전에 비트코인에 타임스탬프를 찍었습니다.
- **F21** (major, segment 283): “입력 하나짜리 송금” suggests an economic transfer rather than a category defined by transaction construction.  
  Proposed fix: H2: 입력이 하나인 단순 트랜잭션에서 구한 R의 95% 하한 ≥ 2
- **F22** (major, segment 289): “단순 단일 입력 송금” describes the sample in payment terms. The result is for a subset of transactions classified by their construction.  
  Proposed fix: 2023–2025년에 입력이 하나인 단순 트랜잭션으로 한정하면 R = 0.78입니다.
- **F23** (critical, segment 291): “누구의 지출 빈도도 달라지지 않았는데도” can present unchanged spending habits as an observed fact. In the English, unchanged habits are part of a possible explanation, not a finding.  
  Proposed fix: 또는 사람들의 지출 빈도가 전혀 달라지지 않았더라도, 보유 중인 중간 크기 코인에 더 많은 비트코인이 담기게 되었을 수도 있습니다.
- **F24** (major, segment 293): “중간 크기가 느려진” and “가장 큰 크기는” make the sizes themselves sound as if they slowed. What slowed was turnover, and the two groups slowed for different accounting reasons.  
  Proposed fix: 이렇게 나누어 보면 변화의 일부를 이해할 수 있습니다. 중간 크기 구간에서는 그 구간에 담긴 비트코인 양이 늘어난 것이, 가장 큰 구간에서는 지출된 비트코인 양이 줄어든 것이 회전율 하락의 주된 요인이었습니다.
- **F25** (major, segment 297): “단순 송금” describes an economic transfer rather than a transaction type. The row concerns the mix of transaction constructions, regardless of who receives the bitcoin.  
  Proposed fix: 트랜잭션 종류의 구성(일괄 전송, 통합, 단순 트랜잭션)
- **F26** (major, segment 302): “가장 큰 코인의 지출” leaves the coins as the apparent spenders. The affected quantity is the amount of bitcoin spent from that size group.  
  Proposed fix: 가장 큰 코인에서 지출되는 비트코인 양
- **F27** (major, segment 305): “가장 작은 코인의 지출” leaves the coins as the apparent spenders. The affected quantity is the amount of bitcoin spent from that size group.  
  Proposed fix: 가장 작은 코인에서 지출되는 비트코인 양
- **F28** (critical, segment 316): “정점 가운데 … 설명할 수 있는 몫” can be read as the share of the rise to the peak explained by the largest coins. The study bounds the drop in the 2020–22 turnover level when those coins are removed, not their share of the rise.  
  Proposed fix: 또한 초대형 코인을 제외했을 때 2020–22년의 회전율 수준이 얼마나 낮아질 수 있는지 그 상한을 제시합니다.
- **F29** (major, segment 319): “가장 단순한 송금 안에서” suggests that the 0.78 estimate is specifically for remittances. It is for the simplest transactions using one coin as input.  
  Proposed fix: 2023–25년에 코인 하나를 입력으로 쓰는 가장 단순한 트랜잭션만 보면, 작은 코인이 지출 시점에 더 오래된 쪽은 아니었습니다(단일 추정치, 0.78).
- **F30** (major, segment 322): “해마다 한 줄씩 … 지금까지의 2026년 … 히트맵” does not plainly identify the subject or explain the partial-year row. The standalone description should make clear what the rows, columns, and colours represent.  
  Proposed fix: 비트코인 코인의 지출 빈도를 색의 진하기로 나타낸 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계분을, 열은 코인 크기 구간을 나타냅니다. 같은 양의 비트코인을 기준으로 더 자주 지출될수록 색이 진합니다. 가장 큰 코인(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에 연간 지출량이 보유량의 106.8배로 정점에 이르렀습니다.
- **F31** (major, segment 332): “해마다 한 줄씩 … 지금까지의 2026년 … 히트맵” does not plainly identify the subject or explain the partial-year row. The standalone description should make clear what the rows, columns, and colours represent.  
  Proposed fix: 비트코인 코인의 지출 빈도를 색의 진하기로 나타낸 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계분을, 열은 코인 크기 구간을 나타냅니다. 같은 양의 비트코인을 기준으로 더 자주 지출될수록 색이 진합니다. 가장 큰 코인(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에 연간 지출량이 보유량의 106.8배로 정점에 이르렀습니다.
- **F32** (major, segment 359): “지출의 절반 넘게가” is ungrammatical and leaves the standalone title open to being read as a share of spending events rather than a share of the bitcoin amount spent.  
  Proposed fix: 2020–22년 큰 비트코인 코인에서 지출된 비트코인 양의 절반이 넘는 몫이 초대형 코인에서 나왔습니다
- **F33** (critical, segment 380): “그 코인들을 지출과 보유 비트코인까지 함께 빼면” does not specify that the exclusions are those coins’ own spending and the bitcoin contained in them. These are two adjustments, to the numerator and denominator respectively.  
  Proposed fix: 그 코인들에서 지출된 비트코인 양과 그 코인들에 담겨 있던 비트코인 양을 각각 빼면, 2020–22년 100 BTC 이상 코인의 지출률은 최대 47% 낮아져 74에서 39 아래로는 내려가지 않습니다.
- **F34** (critical, segment 383): “큰 코인은 한 해에 44번 지출되다가 17번으로 줄었습니다” can be read as a count of how often an individual coin was spent. The chart shows an annual rate relative to the total bitcoin in the group.  
  Proposed fix: 큰 비트코인 코인 구간의 연간 지출량은 구간 보유량의 44배에서 17배로 줄었습니다
- **F35** (major, segment 385): “선들은 2023–25년에 모입니다” can imply the lines meet. The plotted rates move closer together; they do not become equal.  
  Proposed fix: 2023–25년에는 선 사이의 간격이 좁아집니다.
- **F36** (major, segment 395): “선들은 2023–25년에 모입니다” can imply the lines meet. The plotted rates move closer together; they do not become equal.  
  Proposed fix: 2023–25년에는 선 사이의 간격이 좁아집니다.
- **F37** (major, segment 404): “추세선 격차” reads as a gap between trend lines. This is the largest-to-smallest spending-frequency gap estimated from a line fitted across all eight sizes.  
  Proposed fix: 여덟 크기 구간을 바탕으로 추정한 최대·최소 크기 구간의 지출 빈도 격차: 54배, 38배, 그다음 6.5배.
- **F38** (critical, segment 423): “2023–25년과 같은지” can narrow the limitation to whether the figures were exactly equal. The study did not test whether the annual rate was statistically equivalent to the 2023–25 rate.  
  Proposed fix: 2023–25년의 연간 지출률과 통계적으로 동등한지, 또는 짧은 기간에 지출이 급증했는지는 검정하지 않았습니다.
- **F39** (critical, segment 425): “고정된 관계를 가정하는 분석은 오해를 낳을 것입니다” reads as a forward prediction. The English makes a hypothetical claim about what would happen if an analysis assumed a fixed relationship.  
  Proposed fix: 따라서 코인 크기만으로는 지불용 잔액과 저축용 잔액을 구분할 수 없으며, 그 관계가 고정되어 있다고 가정해 분석한다면 잘못된 인상을 주게 됩니다.
- **F40** (critical, segment 429): “정점 가운데 … 설명할 수 있는 몫” can be read as the share of the rise to the peak explained by the largest coins. The study bounds the drop in the 2020–22 turnover level when those coins are removed, not their share of the rise.  
  Proposed fix: 또한 초대형 코인을 제외했을 때 2020–22년의 회전율 수준이 얼마나 낮아질 수 있는지 그 상한을 제시합니다.
- **F41** (critical, segment 449): “생성되고 지출된 코인과 sats” can suggest that the published table includes only coins that were both created and spent. It contains separate creation and spending totals, each in coin counts and sats.  
  Proposed fix: Replace “생성되고 지출된 코인과 sats” with “생성분과 지출분 각각의 코인 수 및 sats 합계”.
- **F42** (major, segment 460): “실행이 아직 수집 중일 때 출력을 열기 전에” obscures the chronology: the timestamp was made during data collection for the run, before its results were opened.  
  Proposed fix: 확인 데이터를 수집하기 전에 구성 점검을 커밋(내부 기록)으로 동결함. 검정 실행 과정에서 데이터 수집이 진행 중이고 실행 결과를 열어 보기 전에 비트코인에 타임스탬프를 찍음. 한 번 실행.
- **F43** (critical, segment 468): “실행 후에 만든, 기간별 검정 매니페스트의 비트코인 타임스탬프” can attach “made after the run” to the manifest. The disclosure is that the timestamp itself was made after the run.  
  Proposed fix: 기간별 검정을 실행한 뒤 매니페스트에 찍은 비트코인 타임스탬프

## Could not verify

- The official Korean title of the separate study cited in segment 90 was not provided.
- The rendered charts were not provided, so the placement of their labels and notes could not be checked.
