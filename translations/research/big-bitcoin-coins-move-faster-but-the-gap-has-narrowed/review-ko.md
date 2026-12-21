# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d09811e484cac3e2f3d2508d3c9da52917a8785a40e7b1f37e070b4854777d38`; 51556 tokens in, 16751 out; about $0.14.

## Verdict

Only after the fixes below. The Korean translation sometimes makes a rate based on the amount of bitcoin sound like a count of how often individual coins moved, a measure of literal speed, or spending by people. Several standalone chart texts carry that ambiguity, and a few passages need to state more precisely what was tested, what was held out, and what the evidence supports.

## Findings

- **F1** (major, segment 1): In the standalone title, “큰 코인은 더 빠르게 움직이지만” can mean physically bigger coins or faster transfers. The study compares how often bitcoin moves by the amount in each coin.  
  Proposed fix: 비트코인에서는 금액이 큰 코인이 더 자주 움직이지만, 그 빈도 격차는 줄었습니다
- **F2** (major, segment 2): “큰 코인은 훨씬 빠르게 회전했지만” leaves a search reader with unexplained jargon and can sound like a claim about transfer speed. The opening “코인의 크기” also does not make clear that size means the amount of bitcoin in one coin.  
  Proposed fix: 비트코인에서 코인 한 개에 담긴 금액으로 얼마나 자주 움직이는지 예측할 수 있을까요? 2014–2025년에는 금액이 큰 코인에 담긴 비트코인이 훨씬 더 자주 옮겨졌지만, 그 격차는 약 54배에서 2023–25년 6.5배로 줄었습니다.
- **F3** (major, segment 4): “큰 코인은 더 빠르게 움직이지만” repeats the title's ambiguity about what is large and what is faster.  
  Proposed fix: 비트코인에서는 금액이 큰 코인이 더 자주 움직이지만, 그 빈도 격차는 줄었습니다
- **F4** (major, segment 5): “지폐의 크기” usually means a banknote's physical dimensions. The cash comparison is about denomination, as “고액 유로 지폐” later in the sentence makes clear.  
  Proposed fix: 현금을 볼 때는 지폐의 액면가가 단서가 됩니다.
- **F5** (major, segment 7): “큰 지폐” repeats the physical-size reading where the analogy is specifically to high-denomination notes.  
  Proposed fix: 그래서 비트코인의 공개 기록을 살펴보고 물었습니다. 고액 지폐를 흔히 저축용으로 보관하듯이, 큰 코인도 움직이지 않고 그대로 있을까요?
- **F6** (major, segment 8): The first use of “지출되었습니다” is not glossed until segment 14. A Korean reader can take the main finding to be about payments before reaching the explanation that it is about movement.  
  Proposed fix: 2014년부터 2025년까지 가장 큰 코인에 담긴 비트코인은 작은 코인에 담긴 비트코인보다 훨씬 더 자주 지출되었습니다. 여기서 ‘지출되었다’는 것은 코인이 옮겨졌다는 뜻이며, 반드시 누군가에게 지불되었다는 뜻은 아닙니다.
- **F7** (critical, segment 14): “모든 코인은 한 번만 지출됩니다” reads as though every coin is eventually spent exactly once. The point is that a coin cannot be spent more than once; some never move.  
  Proposed fix: 코인 하나가 39번 움직였다는 뜻은 아닙니다. 같은 코인은 두 번 지출될 수 없습니다. 지출의 뜻을 풀이한 마지막 문장은 첫 사용 위치인 8번으로 옮깁니다.
- **F8** (major, segment 16): “가장 큰 코인의 2020–22년 매우 높았던 비율” does not name the rate, and the bare “17” and “74” are not clearly carried through as multiples of the amount held.  
  Proposed fix: <b>2020–22년에 가장 큰 코인 구간에서 나타난 매우 높은 지출률은 아직 다시 나타나지 않았습니다.</b> 2026년 12월 초까지 100 비트코인 이상 코인에서 지출된 비트코인 양은 연간으로 환산하면 보유량의 18배였습니다. 2023–25년에는 17배, 2020–22년에는 74배였습니다.
- **F9** (major, segment 22): “큰 보유자” does not say in what sense a holder is big. The contrast is between high-value coins moving and people or entities with large holdings spending.  
  Proposed fix: 큰 코인이 움직이는 것은 비트코인을 많이 보유한 사람이 지출하는 것과 같지 않습니다.
- **F10** (major, segment 23): “지폐의 크기는 인쇄될 때 정해집니다” points to a note's dimensions, but the comparison with a transaction's amount is about face value.  
  Proposed fix: 지폐의 액면가는 인쇄할 때 정해집니다.
- **F11** (major, segment 24): “그 정도가 줄었습니다” can mean that large coins themselves moved less often, rather than that they moved less often relative to small coins. The standalone chart title should name the gap.  
  Proposed fix: 비트코인에서 큰 코인은 작은 코인보다 훨씬 더 자주 움직였지만, 2022년이 지난 뒤에는 빈도 격차가 줄었습니다
- **F12** (major, segment 25): “비트코인이 한 해에 몇 번 지출되었는지” can be read as a count of events or repeat spends. The unit is the amount moved in a year expressed as a multiple of the amount in that size group.  
  Proposed fix: 비트코인 코인 크기별로 연간 이동량이 일평균 잔액의 몇 배였는지: 2014–2025년의 세 기간
- **F13** (major, segment 26): The standalone alt text “코인 크기별 코인 지출” and “연간 회전” leaves unexplained whether the plot shows payments, spend counts, or movement relative to the amount held.  
  Proposed fix: 비트코인의 코인 크기별 연간 이동 빈도를 보유량과 비교한 점 그래프입니다. 세 기간을 비교했으며, 2023–25년에는 모든 크기 구간의 점이 이전보다 훨씬 가까이 모였습니다.
- **F14** (major, segment 36): This second alt text repeats the unexplained “코인 지출” and “연간 회전.” It must also make sense on its own.  
  Proposed fix: 비트코인의 코인 크기별 연간 이동 빈도를 보유량과 비교한 점 그래프입니다. 세 기간을 비교했으며, 2023–25년에는 모든 크기 구간의 점이 이전보다 훨씬 가까이 모였습니다.
- **F15** (major, segment 49): The first use of “sats” is an unexplained unit in a size-band label. Without the required gloss, a general reader cannot relate the smallest band to the BTC labels.  
  Proposed fix: 1k–10k sats(1 sat는 비트코인의 일억분의 일)
- **F16** (major, segment 57): “가치가 한 해에 몇 번 지출되었는지” makes the caption sound like a count of repeated spending events, not a comparison of amounts.  
  Proposed fix: 비트코인 코인 크기별로 연간 이동량이 일평균 잔액의 몇 배였는지를 보여 줍니다.
- **F17** (critical, segment 60): “코인 크기들이 서로 가까워졌고” says the coins' sizes converged. What converged was how often bitcoin moved across the different size groups.  
  Proposed fix: 2022년이 지난 뒤에는 코인 크기별 이동 빈도가 서로 가까워졌습니다. 이런 변화는 가장 큰 코인 구간에만 국한되지 않았습니다. 세 가지 일이 동시에 일어났습니다.
- **F18** (critical, segment 61): “세 배에서 다섯 배 드물게” does not give a clear fraction of the earlier rate. The range is one fifth to one third of the 2014–19 rate.  
  Proposed fix: 0.01에서 1 비트코인 사이의 코인은 이동 빈도가 낮아졌습니다. 2023–25년의 지출 빈도는 2014–19년의 오분의 일에서 삼분의 일 수준이었습니다.
- **F19** (major, segment 63): “100 비트코인 이상 코인은 … 연 44회” makes the figures sound like repeat movements of individual coins rather than rates for the whole band.  
  Proposed fix: 가장 큰 코인 구간의 이동 빈도도 낮아졌습니다. 100 비트코인 이상 구간에서 연간 지출된 비트코인 양은 보유량 대비 2014–19년 44배, 2020–22년 74배에서 17배로 줄었습니다.
- **F20** (major, segment 65): “2023–25년처럼 움직였습니다” leaves a standalone chart reader guessing whether the comparison concerns transaction speed, frequency, or some other behavior.  
  Proposed fix: 2026년 비트코인에서 큰 코인의 이동 빈도는 2020–22년보다 2023–25년에 가까웠습니다
- **F21** (major, segment 66): “한 해에 몇 번 지출되었는지” can be mistaken for a spend count in the standalone chart subtitle. The comparison is between the amount moved and the amount in the band, not between people or their payments.  
  Proposed fix: 100 BTC 이상 코인에서 옮겨진 비트코인 양은 연간 보유량의 몇 배였는가(사람이 아닌 코인 기준)
- **F22** (critical, segment 67): “연간 회전” does not explain the rate in standalone alt text, and “이 기간은 검정 때까지 따로 남겨 두었습니다” names the calendar period rather than the data held back from the test.  
  Proposed fix: 비트코인에서 100 BTC 이상 코인의 보유량 대비 연간 이동률을 선 끝의 점으로 표시한 그래프입니다. 2014-19년 43.7, 2020-22년 74.4, 2023-25년 16.8, 2026년 12월 8일까지 18.0입니다. 2026년 데이터는 검정 때까지 따로 남겨 두었습니다.
- **F23** (critical, segment 70): The duplicate alt text repeats both problems: “연간 회전” leaves the metric unexplained, and “이 기간은 … 따로 남겨 두었습니다” does not identify the data that were held back.  
  Proposed fix: 비트코인에서 100 BTC 이상 코인의 보유량 대비 연간 이동률을 선 끝의 점으로 표시한 그래프입니다. 2014-19년 43.7, 2020-22년 74.4, 2023-25년 16.8, 2026년 12월 8일까지 18.0입니다. 2026년 데이터는 검정 때까지 따로 남겨 두었습니다.
- **F24** (major, segment 76): “100 BTC 이상 코인이 보유량에 비해 … 몇 번 지출되었는지” puts a count of coin spends and an amount of bitcoin on opposite sides of the comparison. Both sides of the value rate are amounts of bitcoin.  
  Proposed fix: 100 BTC 이상 코인에서 한 해 동안 지출된 비트코인 양이 일평균 잔액의 몇 배였는지
- **F25** (critical, segment 85): “모든 코인은 한 번만 지출되며” implies an actual spend for every coin and then contradicts “많은 코인은 한 번도 움직이지 않습니다.” The first clause states a maximum, not an event that must occur.  
  Proposed fix: 같은 코인이 두 번 지출되는 일은 없으며, 한 번도 움직이지 않는 코인도 많습니다.
- **F26** (major, segment 89): “어떤 크기 구간을 누가 보유하는지, 왜 움직이는지” makes the size band itself the object of holding and the thing that moves. The limitation concerns who holds the coins in a band and why those coins move.  
  Proposed fix: 각 크기 구간의 코인을 누가 보유하는지, 그 코인이 왜 움직이는지는 알 수 없으며, 누구도 식별하려 하지 않습니다.
- **F27** (major, segment 91): At first use, “라이트닝 네트워크 같은 두 번째 계층” leaves the name unexplained and makes the limitation depend on understanding an ordinal layer label. The excluded activity is payments on networks built on top of Bitcoin.  
  Proposed fix: 비트코인 위에 구축된 별도 지불망인 라이트닝 네트워크 같은 상위 계층에서 이루어지는 지불은 전혀 나타나지 않습니다.
- **F28** (critical, segment 101): “정점을 확인한 뒤” can read as formal confirmation of the peak, whereas the English expressly says it was seen during a first look. “2026년은 보지 않은 상태” also leaves the object of the holdout implicit.  
  Proposed fix: 연도별 수치를 처음 살펴봤을 때 2020–22년의 정점이 눈에 띄어 이 기간들을 골랐습니다. 기간 검정을 실행하기 전에 기간과 판정 규칙을 함께 고정했습니다. 당시 2026년 데이터는 살펴보지 않았습니다.
- **F29** (major, segment 112): “맥락을 더해 주는 글” labels the linked article as the one supplying context. “Gives context to” points the other way: this study supplies context for the linked article.  
  Proposed fix: <b>이 연구가 맥락을 더해 주는 글:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 많이 지출될까, 더 적게 지출될까?].
- **F30** (major, segment 118): “돈을 발견 하나씩 이해합니다” is hard to parse and can read as “discover money.” The discoveries are the steps toward understanding money.  
  Proposed fix: 비트코인에서 얻은 발견을 하나씩 살펴보며 돈을 이해합니다.
- **F31** (critical, segment 125): “2020–22년 b8 지출의 54%” does not distinguish 54% of the bitcoin amount from 54% of spends or spent coins. This share refers to value, as specified in segment 145.  
  Proposed fix: 2020–22년 b8 구간에서 지출된 비트코인 양의 54%, 평균 나이 0.7일
- **F32** (major, segment 127): “scan-2 출력” can be read as a label for transaction outputs. What had not been opened when P09 was frozen was the result of the second scan.  
  Proposed fix: P09는 두 번째 스캔 결과를 열어 보기 전에 동결했습니다.
- **F33** (critical, segment 129): “세 프로토콜(둘, 셋, 넷)” can mean protocols numbered two, three and four. The numbers say how the nine hypotheses were distributed across the three protocols. “다른 구간과 함께 묶은 것이 아닙니다” also does not say that the 95% level is individual rather than simultaneous.  
  Proposed fix: 여러 검정: 세 프로토콜의 가설은 각각 두 개, 세 개, 네 개로 모두 아홉 개이며, 보조 점검이 하나 더 있습니다. 각각 사전에 정한 자체 기준에 따라 판단했습니다. 다중 검정 보정은 하지 않았습니다. 95% 수준은 각 구간에 개별적으로 적용되며, 모든 구간을 동시에 포괄하는 수준이 아닙니다.
- **F34** (major, segment 135): “체인” is introduced without the required first-use gloss. A reader encountering the definitions of research claims is left to infer which record an observation counts.  
  Proposed fix: 관찰은 체인(비트코인의 공개 블록체인)에 기록된 것을 세고
- **F35** (major, segment 140): “입력이 하나인 단순 송금” can be read as a remittance to someone. This is a category of transaction construction, not a classification of the economic purpose.  
  Proposed fix: 입력이 하나인 단순 전송 트랜잭션만 비교했을 때는 4.40배 오래되었습니다(2.89–7.16).
- **F36** (major, segment 146): “대비됩니다” can imply that 18.0 contrasts with both comparison figures, even though it is close to 16.8. The English gives both figures as comparisons without claiming divergence from both.  
  Proposed fix: 100+ BTC 구간의 회전율은 2026년 12월 8일까지 18.0이었습니다. 비교하면 2020–22년에는 74.4, 2023–25년에는 16.8이었습니다.
- **F37** (critical, segment 149): “코인 가중” does not tell the reader whether bigger coins receive more weight. “Coin-weighted” here gives each coin equal weight, in contrast to the value-weighted construction check.  
  Proposed fix: 연간 금액 기준 회전율과 지출 시 평균 나이(일, 코인마다 같은 비중). 크기 구간별·기간별:
- **F38** (major, segment 150): “모든 코인에 대한 합계” suggests that the cells are simple sums, although the table reports turnover rates and mean ages. In context “total over every coin” specifies coverage, not the arithmetic used for every statistic.  
  Proposed fix: 각 칸의 수치는 표본이 아니라 해당 크기 구간의 모든 코인을 대상으로 계산했습니다.
- **F39** (major, segment 171): “아래쪽에서 위쪽까지 읽은 값” does not identify the result as the ratio at the two ends of the fitted line; it can be read as a range of fitted values or as the slope itself.  
  Proposed fix: 검정에 사용한 통계량은 추세선으로 추정한 양 끝 구간의 회전율 비율입니다. 구간 번호 1~8을 가로축으로 하고 각 구간의 회전율에 자연로그를 취한 값에 직선을 맞춘 뒤, 양 끝 구간의 추정 회전율을 비교합니다.
- **F40** (major, segment 198): “한계 점검” sounds like a review of study limitations, and “다른 한계로는 여전히 유한한 한계” obscures the distinction between the other stock bound used as an input and the lack of a finite limit on the resulting cut.  
  Proposed fix: <b>실행 후 상·하한 점검(외부 검토):</b> 기존 상·하한 계산에서는 일수의 소수 부분도 반영하지만, 100+ BTC 구간의 분모에는 매일 하루가 끝날 때의 보유량만 반영합니다. 같은 일말 기준으로 다시 계산하면 감소 폭이 가장 크게 나오는 쪽의 경계값을 적용해도 최대 47.2%입니다(판정 불변). 반대쪽 경계값으로는 여전히 감소 폭의 유한한 하한을 구할 수 없습니다.
- **F41** (major, segment 204): The first use of “코인베이스” is not glossed. In a definition specifying which transactions are included, Korean readers can mistake it for the company name rather than the mining-reward transaction.  
  Proposed fix: <b>코인:</b> 코인베이스(채굴 보상을 지급하는 트랜잭션)를 포함해 어떤 트랜잭션에서든 생성될 수 있는, 1,000 sats 이상의 지출 가능한 트랜잭션 출력입니다.
- **F42** (critical, segment 217): “블록 979,414에서 재구성한 스톡이 발행량의” attaches the block height to reconstruction. The block height defines the cumulative issuance against which reconstructed stock is checked, not the block in which stock was reconstructed.  
  Proposed fix: T0: 재구성한 스톡은 블록 979,414까지 발행된 전체 비트코인의 99.9%에서 100% 사이여야 하고, 어느 날 어느 크기 구간에서도 스톡이 음수여서는 안 됩니다. 이 조건을 충족하지 않으면 검정을 중단합니다.
- **F43** (major, segment 221): “연간 건수 회전” can mean transaction-count turnover. The numerator and denominator of this measure use the number of coins, not the number of transactions or the bitcoin amount.  
  Proposed fix: 연간 코인 개수 기준 회전율
- **F44** (major, segment 258): “입력 하나짜리 송금” suggests an economic remittance. The test restricts the sample by the structure of the transaction, specifically a simple send with one input.  
  Proposed fix: H2: 입력이 하나인 단순 전송 트랜잭션에 한정한 R의 95% 하한 ≥ 2
- **F45** (critical, segment 264): “구성 방식을 거쳐도 기울기가 유지됨” sounds like coins passed through a construction process. The outcome is that the gradient remains after accounting for how transactions are constructed. “단순 단일 입력 송금” likewise should not imply that the subgroup was identified as remittances.  
  Proposed fix: 사전에 정한 결과 분류: <b>트랜잭션 구성 방식을 보정해도 기울기가 유지됨</b>. … 2023–2025년에 입력이 하나인 단순 전송 트랜잭션으로 한정하면 R = 0.78입니다.
- **F46** (major, segment 265): “각 크기가 얼마나 자주 지출되는지” makes the size itself what is spent, and the heading uses “코인” without naming Bitcoin.  
  Proposed fix: 측정 방법: 비트코인 코인의 크기와 크기별 이동 빈도
- **F47** (critical, segment 267): “그 구간이 … 지출했다” makes the size band an actor making expenditures. The example defines a ratio of recorded amounts, not spending by an actor.  
  Proposed fix: 회전율이 10이면 한 해 동안 해당 구간에서 지출된 비트코인 양이 그 구간의 일평균 잔액의 열 배였다는 뜻입니다.
- **F48** (critical, segment 268): “그 예측은 틀렸습니다” gives an unqualified declaration that the prediction was false. In the English, it failed on the study's stated measure, with the observed relationship in the opposite direction.  
  Proposed fix: 큰 코인은 잘 움직이지 않을 것이라고 데이터를 열기 전에 예측했지만, 이 척도로는 그 예측이 뒷받침되지 않았습니다. 오히려 코인이 클수록 더 자주 지출되었습니다.
- **F49** (major, segment 269): The heading “코인 크기별 지출 빈도 격차” uses the generic loanword without naming Bitcoin. On its own, it could be a comparison among different cryptocurrencies.  
  Proposed fix: 해마다 뚜렷했던 비트코인 코인 크기별 이동 빈도 격차
- **F50** (major, segment 270): “트랜잭션이 … 거스름돈을 돌려받거나” reverses the role of change: the transaction returns it to the sender; it does not receive it. The final “송금” also suggests a payment purpose not established by the one-input category.  
  Proposed fix: 트랜잭션에서 큰 금액을 보내고 큰 거스름돈이 보낸 사람에게 돌아오거나, 서비스가 여러 코인을 하나로 모으면 큰 코인이 생성된 뒤 곧 지출됩니다. … 2023–25년에는 코인 하나를 입력으로 쓰는 가장 단순한 전송에서, 작은 코인이 지출 시점에 더 오래된 쪽은 아니었습니다.
- **F51** (major, segment 272): “몇 번 지출되었는지” and the elliptical “진할수록 더 자주” leave the standalone subtitle open to a count-of-spends reading, rather than the value-rate reading.  
  Proposed fix: 비트코인 코인 크기별 연간 이동량을 일평균 잔액과 비교했습니다. 색이 진할수록 그 비율이 높습니다.
- **F52** (major, segment 273): “연간 회전” and “칸이 진할수록 빠릅니다” leave the standalone chart text sounding like a measure of transfer speed. The colors and numerical values refer to movement relative to the amount held.  
  Proposed fix: 비트코인 코인 여덟 크기 구간의 보유량 대비 연간 이동률을 색으로 나타낸 히트맵입니다. 2014년부터 2025년까지와 2026년 12월 8일까지를 보여 주며, 2026년 수치는 연간으로 환산했습니다. 칸이 진할수록 이동률이 높습니다. 100 BTC 이상 구간은 12개 전체 연도 중 8개 연도에서 가장 높았고 세 번째보다 낮은 순위를 기록한 적은 없습니다. 2020년부터 중간 크기(0.01~1 BTC) 구간의 색은 옅어지고 가장 작은 구간의 색은 조금 진해집니다. 100+ BTC 구간의 연간 이동률은 2022년 106.8로 가장 높았고, 2023년부터는 12.7~19.1이었습니다.
- **F53** (major, segment 283): This duplicate alt text likewise uses unexplained “연간 회전” and makes the shading sound like literal transfer speed with “칸이 진할수록 빠릅니다.”  
  Proposed fix: 비트코인 코인 여덟 크기 구간의 보유량 대비 연간 이동률을 색으로 나타낸 히트맵입니다. 2014년부터 2025년까지와 2026년 12월 8일까지를 보여 주며, 2026년 수치는 연간으로 환산했습니다. 칸이 진할수록 이동률이 높습니다. 100 BTC 이상 구간은 12개 전체 연도 중 8개 연도에서 가장 높았고 세 번째보다 낮은 순위를 기록한 적은 없습니다. 2020년부터 중간 크기(0.01~1 BTC) 구간의 색은 옅어지고 가장 작은 구간의 색은 조금 진해집니다. 100+ BTC 구간의 연간 이동률은 2022년 106.8로 가장 높았고, 2023년부터는 12.7~19.1이었습니다.
- **F54** (major, segment 305): “가치가 한 해에 몇 번 지출되었는지” repeats the ambiguity between an amount-based rate and a count of events.  
  Proposed fix: 비트코인 코인 크기별로 연간 이동량이 일평균 잔액의 몇 배였는지를 보여 줍니다.
- **F55** (critical, segment 310): “가장 작은 코인인 1,000~10,000 sats는” calls an amount range a coin. The following “코인은 … 연간 44회” then attaches a band-wide rate to an individual coin.  
  Proposed fix: 가장 작은 1,000~10,000 sats 코인 구간의 이동률은 연간 보유량의 한 배 미만에서 약 두 배로 높아졌습니다. 가장 큰 100 BTC 이상 구간에서는 연간 지출된 비트코인 양이 보유량 대비 2014–19년 44배, 2020–22년 74배에서 17배로 줄었습니다.
- **F56** (critical, segment 313): “코인의 지출 중 절반이 넘는 부분” in the standalone title can be read as more than half the spend events. The finding is more than half of the bitcoin amount moved from those coins.  
  Proposed fix: 2020–22년에 100+ BTC 코인에서 옮겨진 비트코인 양의 절반 넘게 10,000+ BTC 코인에서 나왔습니다
- **F57** (critical, segment 314): “100+ BTC 코인의 지출 중 … 비중” does not identify whether the denominator is a count of spends or an amount of bitcoin.  
  Proposed fix: 코인은 사람이 아니라 비트코인의 조각입니다. 100+ BTC 코인에서 옮겨진 전체 비트코인 양 중 10,000+ BTC 코인에서 나온 비중입니다.
- **F58** (critical, segment 315): “전체 지출 중” does not identify the denominator in the standalone alt text, so the percentages can be taken as shares of spend events rather than shares of bitcoin value.  
  Proposed fix: 100+ BTC 코인에서 옮겨진 전체 비트코인 양 중 10,000 BTC 이상 코인에서 나온 비중을 막대로 표시했습니다. 2014-19년 5%, 2020-22년 54%, 2023-25년 14%였습니다. 10,000 BTC 이상 코인이 생성된 뒤 지출되기까지 걸린 기간은 각각 평균 31일, 0.7일, 19일이었습니다.
- **F59** (critical, segment 320): The duplicate alt text again gives the percentages as shares of “전체 지출” without identifying the measured quantity as bitcoin value.  
  Proposed fix: 100+ BTC 코인에서 옮겨진 전체 비트코인 양 중 10,000 BTC 이상 코인에서 나온 비중을 막대로 표시했습니다. 2014-19년 5%, 2020-22년 54%, 2023-25년 14%였습니다. 10,000 BTC 이상 코인이 생성된 뒤 지출되기까지 걸린 기간은 각각 평균 31일, 0.7일, 19일이었습니다.
- **F60** (critical, segment 328): “코인에서 지출된 것 중” can point to the coins or spend events themselves. The table column is a share of the total bitcoin amount spent.  
  Proposed fix: 100+ BTC 코인에서 지출된 전체 비트코인 양 중 10,000+ BTC 코인에서 나온 비중
- **F61** (critical, segment 334): “지출의 절반 넘게” and “지출률의 적어도 절반” do not make the key distinction explicit in Korean. The first is the share of the amount spent; the second concerns how much the turnover rate would fall after removing both spending and holdings.  
  Proposed fix: 따라서 이 코인들에서 지출된 비트코인 양은 전체 지출액의 절반을 넘었습니다. 하지만 이 코인들을 제외하면 그 기간의 보유량 대비 지출률이 절반 이상 낮아진다고는 데이터로 확정할 수 없습니다.
- **F62** (major, segment 337): “더 가까운 속도로 움직였습니다” is a literal rendering that can make the standalone title sound like a comparison of transfer speeds.  
  Proposed fix: 2023–25년에는 비트코인의 큰 코인과 작은 코인 사이 이동 빈도 격차가 줄었습니다
- **F63** (major, segment 338): “한 해에 몇 번 지출되었는지” again leaves the chart subtitle open to a reading about individual coins moving repeatedly or a count of spend events.  
  Proposed fix: 세 기간에 걸쳐 비트코인 코인 크기별 연간 이동량이 일평균 잔액의 몇 배였는지
- **F64** (major, segment 339): “기울기 그래프” and “코인 크기별 회전” do not readily tell a standalone reader what the lines show. “맨 위와 맨 아래 사이의 추세선 격차” can also be mistaken for the observed distance between the two plotted lines rather than an estimate fitted across all sizes.  
  Proposed fix: 비트코인 코인 크기별 보유량 대비 이동률을 세 기간에 걸쳐 로그 눈금에 선으로 표시한 그래프입니다. 100 BTC 이상 구간은 43.7, 74.4, 16.8이었고, 가장 작은 구간은 0.66, 0.65, 1.95였습니다. 2023-25년에 선들이 서로 가까워졌습니다. 전체 크기 구간을 이용해 추정한 가장 큰 구간과 가장 작은 구간의 이동률 비율은 차례로 54배, 38배, 6.5배였습니다.
- **F65** (major, segment 349): The duplicate alt text repeats the opaque chart label and the wording that can confuse the fitted gap with the raw distance between lines.  
  Proposed fix: 비트코인 코인 크기별 보유량 대비 이동률을 세 기간에 걸쳐 로그 눈금에 선으로 표시한 그래프입니다. 100 BTC 이상 구간은 43.7, 74.4, 16.8이었고, 가장 작은 구간은 0.66, 0.65, 1.95였습니다. 2023-25년에 선들이 서로 가까워졌습니다. 전체 크기 구간을 이용해 추정한 가장 큰 구간과 가장 작은 구간의 이동률 비율은 차례로 54배, 38배, 6.5배였습니다.
- **F66** (major, segment 359): “크기들이 더 비슷하게 움직인다” makes the sizes themselves sound as though they change. The lines show the size groups' movement rates becoming closer.  
  Proposed fix: 선들이 서로 가까워질수록 크기 구간별 이동률이 서로 비슷해졌다는 뜻입니다.
- **F67** (major, segment 370): “가치가 한 해에 몇 번 지출되었는지” repeats the ambiguous wording about event counts in a chart label.  
  Proposed fix: 비트코인 코인 크기별로 연간 이동량이 일평균 잔액의 몇 배였는지를 보여 줍니다.
- **F68** (critical, segment 376): “그 크기가 … 지출” makes the size itself what was spent, and “그 크기가 많이 달라졌다” explicitly says the coin size changed. It is the movement rate within that size group that changed.  
  Proposed fix: <b>2022년 이후 비트코인 코인의 크기별 이동 빈도 격차가 줄었습니다.</b> 각 행은 코인 크기 구간 하나이고, 각 점은 한 기간의 보유량 대비 지출률입니다. 같은 행에서 점이 멀리 떨어져 있으면 그 구간의 지출률이 크게 달라졌다는 뜻입니다. 눈금은 배수 관계로 표시됩니다: 1, 3, 10, 30, 100. 2023–25년(진한 점)에는 크기 구간별 지출률이 이전보다 훨씬 비슷해졌습니다.
- **F69** (major, segment 377): “코인이 한 해에 몇 번 지출되었는지” can be read as repeated spends of one coin. The standalone bold line also leaves the subject of the comparison entirely unstated.  
  Proposed fix: <b>2026년 비트코인에서 큰 코인의 이동률은 2020–22년보다 2023–25년에 가까웠습니다.</b> 각 선의 끝은 한 기간에 100 BTC 이상 코인에서 연간 지출된 비트코인 양이 일평균 잔액의 몇 배였는지를 나타냅니다.
- **F70** (critical, segment 384): “달라질 수 있는 것” means what could change. The English heading identifies what would change if the proposed explanation applied.  
  Proposed fix: 그 설명이 맞다면 달라지는 지표
- **F71** (major, segment 385): “단순 송금” suggests a category identified as economic remittances, but the table concerns types of transaction construction.  
  Proposed fix: 트랜잭션 종류의 구성(일괄 처리, 통합, 단순 전송)
- **F72** (major, segment 390): “가장 큰 코인의 지출” can be read as expenditure made by the coins themselves. The table refers to the amount of bitcoin moved from those coins.  
  Proposed fix: 가장 큰 코인에서 지출된 비트코인 양
- **F73** (major, segment 393): “가장 작은 코인의 지출” repeats the reading of coins as actors making expenditures rather than the source of moved bitcoin.  
  Proposed fix: 가장 작은 코인에서 지출된 비트코인 양
- **F74** (major, segment 397): “금액이 옮겨 가는 것” can suggest existing coins move between fixed size groups. The next cell specifies that the same dollar amount, converted to bitcoin at a different price, can fall into a different group.  
  Proposed fix: 가격 변동으로 같은 달러 금액을 비트코인으로 환산했을 때 속하는 고정 크기 구간이 달라지는 것
- **F75** (critical, segment 405): “보낸 금액에 거스름돈을 더한 값” says a single coin's size equals the sum of the payment and its change. The English shorthand “plus change” is ambiguous in isolation, but segments 23 and 266 distinguish the amount sent from separate change returned as a new coin.  
  Proposed fix: 코인은 지폐가 아닙니다. 코인의 크기는 트랜잭션이 보내는 금액이나 거스름돈으로 돌려주는 금액에 따라 정해집니다.
- **F76** (major, segment 409): “두 번째 계층” repeats the opaque ordinal label in the full statement of a material exclusion. The limitation should identify the separate payment networks whose activity the Bitcoin record does not show.  
  Proposed fix: 비트코인 위에 구축된 별도 지불망인 라이트닝 네트워크 같은 상위 계층에서 이루어지는 지불은 전혀 나타나지 않습니다.
- **F77** (major, segment 421): “생성되고 지출된 코인과 sats” reads as coins and sats that were both created and spent, rather than separate created and spent totals. The data description should distinguish both flows and the two units.  
  Proposed fix: 생성된 코인의 개수와 sats 금액, 지출된 코인의 개수와 sats 금액, 지출된 코인의 나이 합계, 2009-01-03부터 2026-12-09까지
- **F78** (major, segment 428): “묶음 단위로 동결” means it was frozen in batches. “Frozen with its batch” says the original test was frozen together with the batch it belonged to.  
  Proposed fix: 원래 검정을 해당 묶음과 함께 동결하고, 데이터를 열기 전에 비트코인에 타임스탬프를 찍음
- **F79** (critical, segment 433): “구성 방식을 거쳐도 기울기가 유지됨” repeats the claim that the gradient survives a process, rather than stating the result of the adjustment for transaction construction.  
  Proposed fix: 완료(2026년 12월 12일): 트랜잭션 구성 방식을 보정해도 기울기가 유지됨
- **F80** (major, segment 452): “건수 회전” in the measure link can read as turnover by number of transactions. This measure uses output counts, distinct from the value-based measure in the preceding link.  
  Proposed fix: <a href="/methods/measures/#count-turnover-by-band">출력 크기 구간별 개수 기준 회전율</a> <span class="muted">(버전 1)</span>

## Could not verify

- The rendered charts and reuse metadata were not supplied, so I could not verify which chart texts travel independently, or how the text matches the plotted labels and visuals.
- The destination pages and linked files were not supplied, so I could not verify their published Korean headings or citation wording. The repeated headings shown within the supplied segments could be compared.
