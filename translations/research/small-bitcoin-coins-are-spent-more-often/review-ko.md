# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7640d405f5c4f398c17da98d3664dab4816a365e8047595d21dd3994329f2258`; 47743 tokens in, 15240 out; about $0.12.

## Verdict

Only after the fixes below. The translation needs to distinguish on-chain movement from payment, preserve the hypothetical nature of the aging estimate, and correct several references to what was measured or compared. In particular, segment 190 attaches +0.22 to the wrong comparison, and segment 179 attributes later additions to the wrong version.

## Findings

- **F1** (major, segment 1): In the standalone title, unqualified “지출” reads as spending money on payments. The study uses it for recorded movement, whether or not anyone was paid.  
  Proposed fix: 비트코인의 지출(이동)은 예전보다 늘었습니까, 줄었습니까?
- **F2** (major, segment 2): The standalone description leaves “코인” and “지출” unexplained, and “전체” does not identify what moved less. “그중 오래된 코인 때문인 몫” also obscures that the unresolved share is a share of the decline.  
  Proposed fix: 비트코인에서 0.01 BTC 미만의 작은 코인(비트코인의 개별 조각)은 2013–16년에 같은 나이였던 코인보다 더 자주 지출됩니다(옮겨집니다). 비트코인 전체는 덜 지출되지만, 그 둔화 중 얼마가 단지 코인이 더 오래되었기 때문인지는 확정되지 않았습니다.
- **F3** (major, segment 4): In the heading, “지출됩니까” can frame the question as one about payments before the study’s meaning of “spent” has been explained.  
  Proposed fix: 비트코인의 지출(이동)은 예전보다 늘었습니까, 줄었습니까?
- **F4** (major, segment 5): “비트코인은 직접 확인해 볼 수 있습니다” makes Bitcoin sound like the object being checked. The English says that the claim can be checked in Bitcoin’s case.  
  Proposed fix: 비트코인의 경우에는 이 주장을 확인해 볼 수 있습니다.
- **F5** (major, segment 11): In this standalone finding, “그중 단지 더 오래된 코인 때문인 정도” does not clearly identify the denominator as the slowdown in spending from existing bitcoin. The standalone wording also leaves “지출” open to a payment reading.  
  Proposed fix: <b>비트코인에서 작은 코인(비트코인의 개별 조각)은 2023–25년에 2013–16년의 같은 나이 코인보다 더 자주 지출된(옮겨진) 반면, 이미 존재하던 비트코인은 덜 지출되었습니다. 이 둔화 중 얼마가 단지 코인이 더 오래되었기 때문인지는 확정되지 않았습니다.</b>
- **F6** (critical, segment 14): “2013–16년의 같은 나이의 작은 코인보다 그중 약 18개가 더” does not clearly apply the same 100-coin denominator to the earlier group. The figure is an annual difference for equal-sized groups, not a difference between raw totals.  
  Proposed fix: 같은 나이의 작은 코인을 같은 수만큼 비교하면, 2013–16년보다 2023–25년에 한 해 기준으로 약 18개가 더 지출되었습니다.
- **F7** (critical, segment 16): “그것만으로 … 설명될 것입니다” can read as a prediction. The English gives a conditional calculation of what the change in coin ages alone would explain.  
  Proposed fix: 코인의 나이 구성 변화만 반영해 계산하면, 둔화의 약 절반이 설명되는 셈입니다.
- **F8** (critical, segment 18): “더 빨라진 지출 말고” presupposes that spending sped up. The English presents faster spending as one possible explanation for the measured small-coin result.  
  Proposed fix: 아래에서는 비트코인 전체가 덜 움직이는 가운데 작은 코인은 어떻게 더 자주 지출될 수 있는지, 그리고 작은 코인이 더 빨리 지출되었다는 가설 외에 이 결과를 설명할 수 있는 요인이 무엇인지 살펴봅니다.
- **F9** (major, segment 24): As a standalone chart title, “작은 코인은 … 지출됩니다” can be read as a finding about payments with small denominations rather than movement of small pieces of bitcoin.  
  Proposed fix: 비트코인에서 작은 코인은 예전보다 더 자주 지출됩니다(옮겨집니다)
- **F10** (major, segment 26): “개수 잔차” does not tell a standalone reader what was counted or subtracted. “코인은 … 영보다 위” then attaches the plotted values to the coins rather than to the difference in spending frequency.  
  Proposed fix: 2014년부터 2026년까지 비트코인 코인의 연간 지출 횟수를 크기별로 비교한 꺾은선 그래프입니다. 코인당 실제 횟수에서 2013–16년의 같은 나이 코인에 해당하는 횟수를 뺐습니다. 0.01 BTC 미만 코인의 차이는 2018년부터 양수였고 2023–25년에는 약 +0.18이었습니다. 더 큰 코인의 차이는 영에 가깝거나 그보다 낮았습니다.
- **F11** (major, segment 31): “개수 잔차” leaves the standalone comparison unexplained, and “코인은 … 영보다 위” does not identify what the values describe.  
  Proposed fix: 2014년부터 2026년까지 비트코인 코인의 연간 지출 횟수를 크기별로 비교한 꺾은선 그래프입니다. 코인당 실제 횟수에서 2013–16년의 같은 나이 코인에 해당하는 횟수를 뺐습니다. 0.01 BTC 미만 코인의 차이는 2018년부터 양수였고 2023–25년에는 약 +0.18이었습니다. 더 큰 코인의 차이는 영에 가깝거나 그보다 낮았습니다.
- **F12** (critical, segment 46): “덜 지출된 것이 아니라 더 자주” contrasts a smaller amount with greater frequency. The English contrasts lower and higher frequency throughout.  
  Proposed fix: 2013–16년의 같은 나이 코인과 비교하면, 작은 코인은 2023–25년에 덜 자주 지출된 것이 아니라 더 자주 지출되었습니다.
- **F13** (critical, segment 47): “비트코인의 가치” and “합친 가치” suggest a monetary valuation. The annual comparison is between two quantities of bitcoin, not between their market values.  
  Proposed fix: 2016–17년에는 기존 코인에서 해마다 지출된 비트코인 양이 그 코인들에 담긴 비트코인 총량과 대략 같았습니다.
- **F14** (major, segment 48): The standalone chart title’s “코인은 덜 지출되며” can be read as fewer purchases or fewer coins spent. The chart is about the annual share of the bitcoin in existing coins that moved.  
  Proposed fix: 비트코인에서 기존 코인에 담긴 비트코인의 연간 지출(이동) 비율은 낮아졌고, 그 일부는 코인이 더 오래되었기 때문입니다
- **F15** (critical, segment 49): “한 해에 지출되는 횟수” can be read as a raw count of spending events. The chart divides the annual amount spent by the amount contained in existing coins.  
  Proposed fix: 기존 코인에 담긴 비트코인 총량 대비 연간 지출량: 실제 수치와 두 가지 비교
- **F16** (major, segment 50): “실제 가치 유통 속도” does not identify the plotted ratio for a standalone reader, and “예측” without the comparison condition can suggest a forecast.  
  Proposed fix: 2012년부터 2026년까지 비트코인에서 기존 코인에 담긴 비트코인 총량 대비 연간 지출량을 세 선으로 나타낸 그래프입니다. 실제 비율은 2016–17년 약 0.99에서 2023–25년 0.63으로 낮아졌습니다. 나이 구성 변화만 반영해 계산한 비율은 0.79에서 0.60으로 낮아졌고, 나이 구성을 고정해 계산한 비율은 그보다 덜 낮아졌습니다.
- **F17** (major, segment 55): The duplicate alt text likewise leaves “가치 유통 속도” undefined and does not distinguish the calculated comparison from a forecast.  
  Proposed fix: 2012년부터 2026년까지 비트코인에서 기존 코인에 담긴 비트코인 총량 대비 연간 지출량을 세 선으로 나타낸 그래프입니다. 실제 비율은 2016–17년 약 0.99에서 2023–25년 0.63으로 낮아졌습니다. 나이 구성 변화만 반영해 계산한 비율은 0.79에서 0.60으로 낮아졌고, 나이 구성을 고정해 계산한 비율은 그보다 덜 낮아졌습니다.
- **F18** (critical, segment 60): “약 절반이 설명될 것입니다” can read as a future prediction. The English gives a counterfactual result for the age-only comparison.  
  Proposed fix: 이 가정에서 더 오래된 코인만으로 하락의 약 절반이 설명되는 셈입니다(범위 39%에서 96%).
- **F19** (critical, segment 67): “지출된 가치” divided by “그 코인들의 가치” can be read as a ratio of market values. Both terms are amounts of bitcoin.  
  Proposed fix: 기존 코인에서 해마다 지출된 비트코인 양을 그 코인들에 담긴 비트코인 총량으로 나눈 값.
- **F20** (major, segment 70): “지갑이 … 돌려받는 방식” says the wallet receives the remainder. The English says the wallet returns it as change.  
  Proposed fix: 지갑이 트랜잭션의 나머지 금액(거스름돈)을 돌려주는 방식의 변화가 그 한 예입니다.
- **F21** (major, segment 74): “해마다 같은 나이의 코인끼리 비교합니다” can mean a comparison within each year. The method compares coins of the same age across different years.  
  Proposed fix: 그래서 서로 다른 해의 코인 가운데 나이가 같은 것끼리 비교합니다.
- **F22** (major, segment 79): The first use of “체인” leaves the source of the holding-period limitation unnamed for a general reader.  
  Proposed fix: 한 소유자의 지갑 사이에서 옮겨진 코인은 나이가 다시 영부터 시작하며, 체인(비트코인의 공개 기록)은 누군가가 얼마나 오래 보유했는지 보여 주지 않습니다.
- **F23** (critical, segment 93): “나이별 코인의 지출 감소” does not specify the alternative being tested: less frequent spending among coins of each age, not simply a fall in the amount spent.  
  Proposed fix: 이미 존재하는 코인의 경우, 둔화 중 얼마가 코인의 나이 구성 변화 때문이고 얼마가 각 나이의 코인이 덜 자주 지출된 탓인지는 확정할 수 없었습니다.
- **F24** (critical, segment 99): “이후의 수정은 … 발행하며” states the procedure without the English condition. The source says what would happen if there were a later revision, not that a revision will occur.  
  Proposed fix: 나중에 수정한다면, 이 버전은 그대로 보존하고 수정본은 날짜를 붙인 새 버전으로 발행할 것입니다.
- **F25** (major, segment 102): “보유량” suggests someone’s holdings rather than the existing stock in each size class. “기존 보유량의 나이” also obscures the distinction between the age composition of existing coins and spending at each age.  
  Proposed fix: 그 연구는 각 크기 등급에 속한 기존 코인 전체를 기준으로 회전율을 측정합니다. 이 연구는 기존 코인의 나이 구성과 나이별 지출 빈도를 구분하며, 작은 코인이 예전의 같은 나이 코인보다 더 자주 지출되었다는 결과를 보여 줍니다.
- **F26** (critical, segment 119): “네 분기 부트스트랩 블록” does not clearly say that each bootstrap block spans four quarters. The 0.042 result is tied to block length, not the number of blocks drawn.  
  Proposed fix: 조건 (a)의 하한은 0.05를 0.002 넘을 뿐이며, 부트스트랩에서 블록 하나를 네 분기로 구성하면 하한이 0.042로 떨어져 판정은 미해결이 됩니다.
- **F27** (critical, segment 121): “추정치를 이미 본 상태에서 검정을 정했습니다” replaces the explicit “not blind” disclosure and says the test as a whole was chosen after seeing estimates. The English separately specifies that the thresholds were chosen after seeing them.  
  Proposed fix: 동결된 검정은 하나(P016c)이며, 블라인드 검정은 아니었습니다.
- **F28** (critical, segment 125): “두 분기 블록을 넷” and “한 분기 블록에서 … 네 분기 블록에서” do not reliably distinguish the number of blocks drawn from the number of quarters in each block. The sensitivity result varies the latter.  
  Proposed fix: 초기 기간에서는 재표본을 한 번 뽑을 때마다 두 분기씩 묶은 블록을 네 개만 뽑을 수 있으며, 기준 기간과 초기 기간은 2016년을 공유합니다. … 조건 (a)의 하한은 블록당 한 분기일 때 0.063, 동결된 규칙대로 블록당 두 분기일 때 0.052, 블록당 네 분기일 때 0.042입니다. 마지막 경우에는 판정이 미해결이 됩니다.
- **F29** (major, segment 126): The first use of “코인베이스 플래그” is unglossed, making it unclear that this is a category used in the snapshot comparison, not an exchange or a validation flag.  
  Proposed fix: 스캔의 최종 잔액을 블록 979,718 시점의 UTXO 스냅숏과 비교했습니다. 비교는 생성 구간, 크기, 채굴 보상을 지급하는 트랜잭션(코인베이스)의 출력인지 여부에 따라 나누어 진행했습니다.
- **F30** (major, segment 140): “정확한 분기 시작” sounds like a label about dating the boundary itself. The column identifies results based on which outputs actually existed at the boundary, as opposed to the bin-start proxy.  
  Proposed fix: 분기 시작 시점에 존재한 출력을 정확히 집계(이 버전)
- **F31** (major, segment 167): “기준 스톡의 0.5% 미만을 보유한 나이대” gives an age band the role of a holder. The rule concerns the share of baseline stock that falls in the band.  
  Proposed fix: 기준 스톡에서 차지하는 비중이 0.5% 미만인 나이대에는 바로 한 단계 아래 나이대의 해저드를 적용합니다.
- **F32** (critical, segment 179): “버전 2는 … 표를 담고 있습니다” attributes the later corrections, literature and table to version 2. The English identifies these as additions incorporated into the current version 2.4.  
  Proposed fix: <b>버전:</b> 이 페이지는 버전 2.4입니다. 정확한 분기 시작 데이터를 바탕으로 만든 버전 2에 아래의 수정 사항(2.1), 선행 문헌(2.2), ‘대안에도 살아남는 것’ 표(2.3)를 추가한 버전입니다.
- **F33** (major, segment 181): “분기 시작 시점의 소속” does not say what was wrongly included, and “표시 변형” does not identify a separately labeled analysis variant.  
  Proposed fix: 외부 검토 study-16-v1-r1(지적 사항 17건, 11번 지적: 분기 시작 스톡에 어떤 출력이 포함되는지). … 2009년 지출분도 차감한 별도 표시 결과에서는 중요한 변화가 없었습니다(H1 0.54, H2 0.81).
- **F34** (major, segment 185): “코인 전체가 오래되었는가” can mean that every coin got older, and “해마다 … 비교합니다” can mean comparisons within years. The two parts of the method are the aging of the existing stock as a group and a comparison at equal ages across years.  
  Proposed fix: 둘째, 기존 코인의 나이 구성이 더 오래된 쪽으로 바뀌었습니까? … 둘을 구분하기 위해 인구 통계에서 쓰는 표준 방법으로 서로 다른 해의 같은 나이 코인을 비교합니다.
- **F35** (major, segment 187): The heading “작은 코인은 …” omits Bitcoin. On its own, it can be read as being about physical coins or small denominations of currency.  
  Proposed fix: 비트코인의 작은 코인은 예전보다 더 자주 지출됩니다
- **F36** (critical, segment 188): “덜 지출되는 것이 아니라 더 자주” contrasts quantity with frequency. Both sides of the English contrast are about frequency.  
  Proposed fix: 2013–16년의 같은 나이 코인과 비교하면, 작은 코인은 이제 덜 자주 지출되는 것이 아니라 더 자주 지출됩니다.
- **F37** (critical, segment 190): “나머지 두 크기 등급 중 더 큰 쪽” selects the physically larger size class. The +0.22 gap is to the higher of the two other classes’ spending-frequency differences, regardless of which class has larger coins.  
  Proposed fix: 같은 나이의 과거 코인과 비교한 연간 지출 횟수 차이는 작은 코인에서 나머지 두 크기 등급의 차이 중 더 높은 값보다 코인 하나당 연 +0.22회 컸습니다(범위 +0.14~+0.33).
- **F38** (major, segment 190): “작은 코인이 다르게 행동한다” gives the coins agency. The evidence concerns a difference in how often they are spent, not an action the coins take.  
  Proposed fix: 이는 작은 코인의 지출 양상이 다르다는 것을 보여 줍니다.
- **F39** (major, segment 194): “얼마나 오래되었는지별 비중” is difficult to parse as standalone chart text and obscures that the chart divides the total bitcoin amount into shares by time unspent.  
  Proposed fix: 전체 코인에 담긴 비트코인 중, 코인이 지출되지 않은 기간별로 각 집단이 차지하는 비중, 2012–2026년
- **F40** (critical, segment 211): “맨 위의 층, 즉 가장 오래된 코인은 … 커집니다” says the oldest coins themselves get bigger. The English says the upper layers grow: those age groups account for a larger share of the total.  
  Proposed fix: 위쪽 층에 해당하는 가장 오래된 코인 집단들이 차지하는 비중은 시간이 지날수록 커집니다.
- **F41** (critical, segment 221): “기존 비트코인의 가치 중” suggests a share of market value. The chart allocates the existing amount of bitcoin among coin age groups.  
  Proposed fix: 기존 비트코인의 총량 중 각 나이대의 코인에 담긴 비트코인이 차지하는 비중.
- **F42** (major, segment 223): “나이만 바뀌었다” does not identify the changing input as the age mix, and “둘째, 같은 나이” sounds like an individual age match rather than a comparison with the mix held fixed. The quoted chart label also differs from the corresponding bold label in segment 292.  
  Proposed fix: <b>첫째, 나이 구성 변화만 반영</b>(둘째 질문, 오래된 코인에 관한 것): 각 나이의 코인이 2013–16년과 똑같은 빈도로 계속 지출되고 코인의 나이 구성만 바뀌었다고 가정합니다. … <b>둘째, 나이 구성 고정</b>(첫째 질문, 특정 나이의 코인에 관한 것): … 본문의 ‘더 오래된 코인이 둔화의 일부를 설명합니다’ 차트가 두 비교를 모두 보여 줍니다.
- **F43** (major, segment 235): “시작 기간 세 가지” can be read as three early test windows. The dots vary the reference period used for the age-specific rates.  
  Proposed fix: 점: 세 가지 기준 기간. 음영: 기본 나이 구분 방식의 95% 범위.
- **F44** (major, segment 241): “시작 기간 세 가지” likewise fails to distinguish the reference periods from the early windows used to measure the slowdown.  
  Proposed fix: 점: 세 가지 기준 기간. 음영: 기본 나이 구분 방식의 95% 범위.
- **F45** (major, segment 260): In the standalone chart title, “더 지출되지만 … 덜 지출됩니다” can be read as comparing coin counts or purchases. The chart compares the annual share of bitcoin moved within each age group.  
  Proposed fix: 비트코인에서 오래된 코인에 담긴 비트코인의 연간 지출(이동) 비율은 예전보다 높지만, 나이가 적은 코인보다 훨씬 낮습니다
- **F46** (major, segment 262): “지출된 양” and “담긴 양” leave the standalone reader to infer whether the units are coin counts or bitcoin amounts. “로그 눈금 선” also obscures that the lines are plotted on a logarithmic scale.  
  Proposed fix: 2013–16년, 2017–21년, 2022–25년의 비트코인 지출을 코인 나이별로 비교한 로그 눈금의 선 그래프입니다. 각 나이대에서 해마다 지출된 비트코인 양을 그 나이대 코인에 담긴 비트코인 총량으로 나눴습니다. 사 년에서 팔 년 된 코인의 비율은 2013–16년에 연 약 2%, 2022–25년에 22%였습니다.
- **F47** (major, segment 270): The duplicate alt text likewise leaves the numerator and denominator unmarked as bitcoin amounts and describes the display as “로그 눈금 선”.  
  Proposed fix: 2013–16년, 2017–21년, 2022–25년의 비트코인 지출을 코인 나이별로 비교한 로그 눈금의 선 그래프입니다. 각 나이대에서 해마다 지출된 비트코인 양을 그 나이대 코인에 담긴 비트코인 총량으로 나눴습니다. 사 년에서 팔 년 된 코인의 비율은 2013–16년에 연 약 2%, 2022–25년에 22%였습니다.
- **F48** (critical, segment 288): “보유된 가치” suggests the market value someone holds. The denominator is the quantity of bitcoin contained in the relevant coins, regardless of who holds them.  
  Proposed fix: 각 나이대에서 해마다 지출된 비트코인 양을 그 나이대 코인에 담긴 비트코인 총량으로 나눈 값.
- **F49** (major, segment 291): The bold chart-note heading “작은 코인은 …” omits Bitcoin, so the heading alone can be read as a comparison of ordinary currency denominations.  
  Proposed fix: <b>비트코인의 작은 코인은 예전의 같은 나이 코인보다 더 자주 지출됩니다.</b>
- **F50** (major, segment 292): “두 번째 비교인 같은 나이” can be read as matching individual coin ages, rather than holding the full 2013–16 age mix fixed.  
  Proposed fix: 연한 회색 선은 나이 구성을 고정한 두 번째 비교입니다. 2013–16년의 코인 나이 구성을 유지한 채 각 나이에서의 지출 빈도는 달라질 수 있게 둔 것입니다.
- **F51** (major, segment 295): “잔돈” can mean small denominations rather than the transaction remainder, and “오래된 코인이 어려 보입니다” obscures the measurement effect: historically old coins register as young after the custodian’s move.  
  Proposed fix: ‘지갑이 잔돈을 돌려주는 방식의 변화’를 ‘지갑이 거스름돈을 돌려주는 방식의 변화’로 바꿉니다. … 대형 수탁 기관이 자체 코인을 옮기면 오래된 코인이 기록상 나이가 적은 코인으로 잡힙니다.
- **F52** (major, segment 299): “코인이 그저 오래된 것은 아닌지” asks whether coins are old. The English asks whether the coin population simply got older over the period.  
  Proposed fix: 비트코인이 그 어느 때보다 덜 움직인다는 글을 읽으면, 코인의 나이 구성이 그저 더 오래된 쪽으로 바뀐 것은 아닌지 물어보십시오.
- **F53** (major, segment 305): “라이트닝 네트워크(Lightning Network) 같은 세컨드 레이어” merely transliterates the terms. It leaves a general reader unable to tell what kind of payments the study cannot see.  
  Proposed fix: <b>제외된 것.</b> 1,000 sats 미만의 코인은 제외하며, 라이트닝 네트워크(Lightning Network)처럼 비트코인 블록체인 바깥에서 지불을 처리하는 보조 계층의 지불은 기록에 나타나지 않습니다.
- **F54** (critical, segment 311): “비트코인 역사 전체에 걸쳐” claims the comparison covers the entire history. “Across Bitcoin’s history” does not expressly claim that every part of that history is covered.  
  Proposed fix: 이 연구는 비트코인 역사의 여러 시기에 걸쳐 같은 나이의 코인을 비교합니다.
- **F55** (major, segment 318): In “각각을 공개된 출력 결과와 대조합니다,” the nearest referents of “각각” are the three inputs. The check compares each rerun’s result with its corresponding published result, not the input data with the output.  
  Proposed fix: 공개된 합계, 로더 수정판 보완 데이터, 첫 번째 실행의 데이터에 대해 각각 동결된 검정을 실행하고, 각 실행 결과를 그에 해당하는 공개 결과와 대조합니다.

## Could not verify

- Segment 136: The English “instead of” construction appears to reverse the direction of the change relative to segments 95, 143–144 and 256. The Korean follows those other segments: the proxy gave 0.74 and the exact counts gave 0.54. The intended reading of segment 136 needs author confirmation.
- The actual heading for the table cited as “What survives the alternatives” in segment 179 was not supplied, so its Korean cross-reference could not be checked against the destination heading.
- The rendered charts and pages were not supplied. The review checks the supplied chart text and alt text, but cannot verify which variants appear on shared embeds or how they are displayed.
