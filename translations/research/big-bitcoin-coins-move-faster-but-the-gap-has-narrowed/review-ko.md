# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `193305fef3aa681d5e0b8538cf99ae1b32f36bc129da19b729b0b98dfdcf04e9`; 40354 tokens in, 10658 out; about $0.09.

## Verdict

Only after the fixes below. Several standalone texts obscure the distinction between annual spending relative to holdings and the number of times a coin is spent. The translation also needs to clarify which coins the 10,000 BTC threshold includes and how sent amounts and change determine coin sizes.

## Findings

- **F1** (major, segment 2): “비트코인 코인의 크기” does not tell a standalone reader that size means the amount of bitcoin in a coin, and “회전이 훨씬 빨랐지만” leaves the measured relationship unexplained.  
  Proposed fix: 비트코인 코인에 담긴 금액으로 그 코인이 얼마나 자주 움직이는지 예측할 수 있을까요? 2014–2025년에는 보유량 대비 지출이 큰 코인에서 훨씬 활발했지만, 그 격차는 약 54배에서 2023–25년 6.5배로 줄었습니다.
- **F2** (critical, segment 13): In the standalone summary, “회전은 연간 18회” can be read as a count of spends rather than the annualized amount spent relative to holdings. “지금까지는 되돌아가지 않았다” does not identify what failed to return.  
  Proposed fix: <b>100 BTC 이상 코인의 보유량 대비 지출은 이전의 높은 수준으로 돌아가지 않았습니다:</b> 2026년 12월 8일까지의 수치를 연간으로 환산하면, 지출액은 평균 보유량의 18배였습니다. 2023–25년의 17배에 가깝고 2020–22년의 74배보다는 훨씬 낮았습니다.
- **F3** (major, segment 17): “더 많이 움직인다” can mean that a greater amount moved. The heading refers to more frequent movement, not greater volume.  
  Proposed fix: 겉으로 드러난 규칙: 큰 코인일수록 더 자주 움직였습니다
- **F4** (major, segment 21): “뚜렷한 크기 격차” reads as a gap between the sizes themselves rather than a gap in spending across sizes.  
  Proposed fix: 해마다 뚜렷했던 코인 크기별 지출 빈도 격차
- **F5** (major, segment 24): “각 코인 크기가 … 몇 번 지출되었는가” makes a size sound like the thing spent and invites a count-of-spends reading. “칸이 진할수록 빠름” does not name the quantity represented by the shading.  
  Proposed fix: 2014년부터 2025년까지, 그리고 2026년 12월 8일까지의 비트코인 지출을 코인 크기별로 보여 줍니다. 칸이 진할수록 연간 지출액이 평균 보유량의 더 큰 배수였습니다.
- **F6** (major, segment 25): “연간 회전 히트맵” leaves the quantity unexplained in standalone alt text, and “100+ BTC는 … 106.8” leaves the reader to infer what the figures mean.  
  Proposed fix: 비트코인 코인을 크기별로 여덟 구간으로 나누어, 연간 지출액이 평균 보유량의 몇 배였는지 색으로 나타낸 그래프입니다. 2014년부터 2025년까지와 2026년 12월 8일까지를 보여 주며, 2026년 수치는 연간으로 환산했습니다. 칸이 진할수록 이 비율이 높았습니다. 100 BTC 이상 구간은 12개 연도 중 8개 연도에서 1위였고, 3위 아래로 내려간 적이 없습니다. 2020년부터 중간 크기 구간(0.01~1 BTC)의 칸은 옅어지고 가장 작은 구간의 칸은 조금 진해집니다. 100 BTC 이상 구간은 2022년에 106.8배로 정점을 찍었고, 2023년부터는 12.7~19.1배였습니다.
- **F7** (major, segment 37): “연간 회전 히트맵” is unexplained in standalone alt text, and the figures “106.8” and “12.7~19.1” lack a clear referent and unit.  
  Proposed fix: 비트코인 코인을 크기별로 여덟 구간으로 나누어, 연간 지출액이 평균 보유량의 몇 배였는지 색으로 나타낸 그래프입니다. 2014년부터 2025년까지와 2026년 12월 8일까지를 보여 주며, 2026년 수치는 연간으로 환산했습니다. 칸이 진할수록 이 비율이 높았습니다. 100 BTC 이상 구간은 12개 연도 중 8개 연도에서 1위였고, 3위 아래로 내려간 적이 없습니다. 2020년부터 중간 크기 구간(0.01~1 BTC)의 칸은 옅어지고 가장 작은 구간의 칸은 조금 진해집니다. 100 BTC 이상 구간은 2022년에 106.8배로 정점을 찍었고, 2023년부터는 12.7~19.1배였습니다.
- **F8** (major, segment 54): “코인 크기별 회전 격차” adds an unexplained technical term to the standalone chart title.  
  Proposed fix: 2022년 이후 비트코인 코인 크기별 보유량 대비 지출 격차가 줄었습니다
- **F9** (major, segment 55): “각 코인 크기가 … 몇 번 지출되었는가” can be read as a count of spends, not the amount spent relative to holdings.  
  Proposed fix: 세 기간에 걸쳐, 비트코인 코인 크기별 연간 지출액이 평균 보유량의 몇 배였는지 보여 줍니다.
- **F10** (major, segment 56): “연간 회전 점 그래프” does not explain what each dot measures when the alt text is read alone.  
  Proposed fix: 세 기간에 비트코인 코인 크기별로 연간 지출액이 평균 보유량의 몇 배였는지 점으로 나타낸 그래프입니다. 2023–25년에는 크기별 점들이 이전보다 훨씬 가까이 모여 있습니다.
- **F11** (major, segment 65): “연간 회전 점 그래프” does not explain what each dot measures when the alt text is read alone.  
  Proposed fix: 세 기간에 비트코인 코인 크기별로 연간 지출액이 평균 보유량의 몇 배였는지 점으로 나타낸 그래프입니다. 2023–25년에는 크기별 점들이 이전보다 훨씬 가까이 모여 있습니다.
- **F12** (major, segment 79): “빠른 재지출” can suggest that the same coin was spent repeatedly. The title refers to a burst of very large coins being spent soon after creation.  
  Proposed fix: 초대형 비트코인 코인이 생성 직후 집중적으로 지출된 시기
- **F13** (major, segment 96): “큰 코인과 작은 코인의 회전” introduces unexplained jargon into the standalone chart title.  
  Proposed fix: 큰 비트코인 코인과 작은 비트코인 코인의 보유량 대비 지출이 비슷해졌습니다
- **F14** (major, segment 97): “각 코인 크기가 … 몇 번 지출되었는가” can be read as a count of spends rather than the ratio the chart displays.  
  Proposed fix: 세 기간에 걸쳐, 비트코인 코인 크기별 연간 지출액이 평균 보유량의 몇 배였는지 보여 줍니다.
- **F15** (major, segment 98): “회전의 기울기 차트” can sound like a plot of calculated slopes rather than lines joining turnover values across periods. The group figures are also given without an intelligible unit.  
  Proposed fix: 세 기간에 비트코인 코인 크기별로 연간 지출액이 평균 보유량의 몇 배였는지 로그 눈금에 표시하고 선으로 이었습니다. 100 BTC 이상 구간은 차례로 43.7배, 74.4배, 16.8배였고, 가장 작은 구간은 0.66배, 0.65배, 1.95배였습니다. 2023-25년에는 선들이 서로 가까워졌습니다. 모든 크기 구간을 아우르는 추세선으로 추정한 가장 큰 구간과 가장 작은 구간의 격차는 차례로 54배, 38배, 6.5배였습니다.
- **F16** (major, segment 108): “회전의 기울기 차트” can sound like a plot of calculated slopes rather than lines joining turnover values across periods. The group figures are also given without an intelligible unit.  
  Proposed fix: 세 기간에 비트코인 코인 크기별로 연간 지출액이 평균 보유량의 몇 배였는지 로그 눈금에 표시하고 선으로 이었습니다. 100 BTC 이상 구간은 차례로 43.7배, 74.4배, 16.8배였고, 가장 작은 구간은 0.66배, 0.65배, 1.95배였습니다. 2023-25년에는 선들이 서로 가까워졌습니다. 모든 크기 구간을 아우르는 추세선으로 추정한 가장 큰 구간과 가장 작은 구간의 격차는 차례로 54배, 38배, 6.5배였습니다.
- **F17** (major, segment 124): “100 BTC 이상 코인이 … 연간 몇 번 지출되었는가” can be read as a count of times the coins were spent. The chart shows spending relative to the group's holdings.  
  Proposed fix: 100 BTC 이상인 비트코인 코인 구간에서 연간 지출액이 평균 보유량의 몇 배였는지 보여 줍니다.
- **F18** (major, segment 125): “연간 회전 롤리팝 차트” does not explain the measure or chart form to a standalone reader. The wording “검정 전까지 따로 남겨 둔 2026년 12월 8일까지” also obscures that it was the data through that date, not the date itself, that were held out.  
  Proposed fix: 100 BTC 이상인 비트코인 코인 구간의 연간 지출액이 평균 보유량의 몇 배였는지 선 끝의 점으로 표시한 그래프입니다. 2014-19년에는 43.7배, 2020-22년에는 74.4배, 2023-25년에는 16.8배, 2026년 12월 8일까지는 18.0배였습니다. 2026년 자료는 검정 때까지 따로 남겨 두었습니다.
- **F19** (major, segment 128): “연간 회전 롤리팝 차트” does not explain the measure or chart form to a standalone reader. The wording “검정 전까지 따로 남겨 둔 2026년 12월 8일까지” obscures which data were held out.  
  Proposed fix: 100 BTC 이상인 비트코인 코인 구간의 연간 지출액이 평균 보유량의 몇 배였는지 선 끝의 점으로 표시한 그래프입니다. 2014-19년에는 43.7배, 2020-22년에는 74.4배, 2023-25년에는 16.8배, 2026년 12월 8일까지는 18.0배였습니다. 2026년 자료는 검정 때까지 따로 남겨 두었습니다.
- **F20** (major, segment 141): “고정된 비트코인 구간 사이로 금액을 옮기는 가격 변동” can be read as price changes moving existing coins between fixed bands. The bands are defined by BTC amounts, and an existing coin never changes bands.  
  Proposed fix: 그리고 가격 변동에 따라 사용되는 비트코인 금액이 달라져 그 금액이 다른 고정 크기 구간에 속하게 되는 경우도
- **F21** (major, segment 153): “보낸 금액에 거스름돈을 더한 것” makes an ambiguous English shorthand into an explicit arithmetic rule: it says a coin's size is the sent amount plus the change. Segment 18 establishes that sent amounts and change give rise to separate coins.  
  Proposed fix: 코인의 크기는 보내는 금액이나 거스름돈 금액에 따라 정해지며
- **F22** (critical, segment 161): “10,000 BTC 코인” can be read as coins worth exactly 10,000 BTC. The abbreviated English question refers to the tested group of 10,000 BTC or more.  
  Proposed fix: 그럼 10,000 BTC 이상인 코인은 중요하지 않았나요?
- **F23** (critical, segment 162): “그 집단이 지출되는 빈도는 최대 47% 낮아질” can make the 47% refer to a count of spending events. It applies to spending relative to holdings, distinct from the share of spending in the previous sentence.  
  Proposed fix: 하지만 이 코인들을 제외해도 그 구간의 보유량 대비 지출률은 최대 47% 낮아질 뿐이어서, 기준으로 정한 절반에 미치지 못합니다.
- **F24** (major, segment 175): “돈을 발견 하나씩 이해합니다” is difficult to parse and fails to convey that each finding contributes to understanding money. “RSS 및 … 다른 채널” also groups delivery routes that the English offers as alternatives.  
  Proposed fix: 발견을 하나씩 쌓아 가며 비트코인을 통해 돈을 이해합니다. 새 연구는 이메일, <a href="/feed.xml">RSS</a> 또는 <a href="/subscribe/">다른 채널</a>로 받아 보실 수 있습니다.
- **F25** (critical, segment 182): “10,000 BTC 이상으로 만들어진 코인” can describe how much bitcoin was used to create the coins. H3 filters on the amount of each coin at creation.  
  Proposed fix: H3 생성 당시 금액이 10,000 BTC 이상인 코인
- **F26** (critical, segment 184): “극단 코인 민감도 뒷받침되지 않음” can be read as finding no meaningful effect from the largest coins. What was not supported was the specific H3 claim that excluding them would cut turnover by at least half.  
  Proposed fix: 초대형 코인을 제외하면 2020–22년 100 BTC 이상 구간의 회전이 절반 이상 줄어든다는 가설은 뒷받침되지 않음.
- **F27** (critical, segment 200): “10,000 BTC 이상으로 만들어진 코인” can refer to an amount used in creating the coin rather than the amount of the resulting coin, which defines the group contributing 54%.  
  Proposed fix: 생성 당시 금액이 10,000 BTC 이상인 코인은
- **F28** (critical, segment 233): “10,000 BTC 이상으로 만들어진” blurs the amount used to create a coin with the amount of the coin at creation. “다른 한계로도 &lt; 50%이면” leaves unclear that the second threshold is also applied to the reduction in turnover.  
  Proposed fix: H3 초대형 코인의 영향: 생성 당시 금액이 10,000 BTC 이상인 코인을 제외했을 때, 보수적인 보유량 경계값을 적용한 2020–22년 b8 회전의 감소 폭이 50% 이상인지 검정합니다. 반대쪽 경계값을 적용해도 회전 감소 폭이 &lt; 50%이면 H3는 뒷받침되지 않습니다.
- **F29** (critical, segment 239): “10,000 BTC 이상으로 만들어진 코인” can be read as a threshold on the bitcoin used to create a coin. The monthly spending and bounded holdings are for coins whose own amount was at least 10,000 BTC at creation.  
  Proposed fix: 생성 당시 금액이 10,000 BTC 이상인 코인의 지출은 월 단위로 정확하지만
- **F30** (major, segment 247): “코인베이스를 포함한 모든 트랜잭션의” can make Coinbase sound like an exchange included in the sample. The English refers to coinbase as a transaction type and says that a qualifying output can come from any type of transaction.  
  Proposed fix: <b>코인:</b> 코인베이스 트랜잭션을 비롯해 어떤 유형의 트랜잭션에서든 생성될 수 있는, 1,000 sats 이상의 지출 가능한 트랜잭션 출력.

## Could not verify

- The rendered charts were not supplied, so label placement, clipping, and which text appears together in standalone embeds could not be checked.
