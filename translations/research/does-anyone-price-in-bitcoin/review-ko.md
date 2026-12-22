# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `450604c91c2879497c5de88ffdcf89d74ba1a961aa18d2eea4bc2c5b7ac93857`; 40966 tokens in, 8201 out; about $0.08.

## Verdict

Only after the fixes below. The translation changes the meaning of the rounding measure in one reader-facing passage, obscures a limitation about the currency people think in, and leaves several standalone texts harder to interpret than the English.

## Findings

- **F1** (major, segment 2): In the standalone description, “동결한 예측” reads like an unexplained technical status rather than saying plainly that the predictions were fixed before anyone opened the data.  
  Proposed fix: 데이터를 열어 보기 전에 예측을 확정해 두고, 2010년부터의 모든 블록을 대상으로 검정했습니다.
- **F2** (major, segment 8): “비트코인의 주요 딱 떨어지는 단위보다 달러로 딱 떨어지는 경우가 더 많으며” appears to compare a frequency with units. The finding compares how frequently the recorded amounts are round under two different criteria.  
  Proposed fix: <b>이제 비트코인 네트워크에 기록된 소액은 비트코인의 주요 단위에 맞춰 딱 떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.</b>
- **F3** (major, segment 16): In a standalone chart title, “소액 출력” leaves a general Korean reader guessing what kind of output has a monetary value. Keep the glossary term but identify what it denotes.  
  Proposed fix: 비트코인 트랜잭션이 만든 소액 코인(출력) 중 비트코인 단위로 딱 떨어지는 금액이 드물어졌습니다
- **F4** (major, segment 25): “대액 출력” and “소액 출력” leave the objects being compared unidentified for a general reader encountering this chart title on its own.  
  Proposed fix: 비트코인 트랜잭션이 만든 코인(출력)은 금액이 크면 비트코인으로 딱 떨어지는 경우가 더 많고, 소액에서는 달러 쪽이 앞서는 경향이 있습니다
- **F5** (major, segment 39): “평온한 날” does not tell a Korean reader encountering the chart title on its own that the days are grouped by Bitcoin price movement. “가장 많이” can also be read as a count rather than the share shown.  
  Proposed fix: 비트코인 가격 변동이 작은 날에 달러로 딱 떨어지는 금액의 비율이 가장 높습니다
- **F6** (major, segment 40): “고가와 저가 사이에서 가격이 얼마나 움직였는지” can mean how much the price moved within the range. The groups are defined by the difference between the day's high and low, not by the path the price took between them.  
  Proposed fix: 2025년 단순 트랜잭션의 소액 출력(100달러 미만) 중 각 통화로 딱 떨어지는 비율, 하루 최고가와 최저가의 차이에 따른 구간별 비교
- **F7** (critical, segment 58): “누군가 머릿속에 둔 통화” means a currency someone has in mind. The limitation is that round amounts do not reveal which currency someone uses as the basis for thinking about amounts.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지만으로는 가격도, 사람들이 어느 통화를 기준으로 금액을 생각하는지도, 화폐의 발전 단계도 알 수 없습니다.
- **F8** (major, segment 66): In the standalone chart title, “평온한 날” leaves the subset unexplained. It means days with small Bitcoin price moves, not quiet days in general.  
  Proposed fix: 2025년부터 모든 날을 합쳐 보든 비트코인 가격 변동이 작은 날만 보든, 소액 출력은 비트코인의 주요 기준보다 달러로 딱 떨어지는 비율이 더 높습니다
- **F9** (critical, segment 83): “반올림 측정” implies that the study rounds values to a new precision. It instead measures how often recorded amounts already meet a round-number criterion.  
  Proposed fix: 이제 가격이 비트코인으로 정해진다는 말을 듣는다면, 금액이 얼마나 자주 딱 떨어지는지를 보여 주는 이 지표는 그 주장을 거의 뒷받침하지 않습니다.
- **F10** (major, segment 99): The link replaces the cited study's English title with “비트코인 금액은 어느 통화 기준으로 딱 떨어지는가?” The glossary requires the original title followed by the Korean translation in square brackets.  
  Proposed fix: <b>이 연구를 바탕으로 한 연구:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to? [비트코인 금액은 어느 통화 기준으로 딱 떨어지는가?]</a>.
- **F11** (major, segment 259): “단순 트랜잭션 집단의 출력이 크게 줄었을 가능성” recasts the reason for pooling as a large fall in the group's total output count. The English hypothesis is that exchanges switching to batches drained their activity out of the simple-transaction group.  
  Proposed fix: 거래소가 배치 트랜잭션으로 전환하면서 단순 트랜잭션 집단에서 거래소 출력이 빠져나갔을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것

## Could not verify

- In segment 73, the English pronoun “them” could refer to the token protocols or to their outputs. The Korean takes it to mean the outputs associated with those protocols.
- The supplied segments do not show the rendered charts or which chart texts are actually reused outside the page.

## Minimal-diff review, 2026-12-20

Segments [2, 8, 11, 16, 25, 39, 40, 58, 66, 83, 84, 100, 106, 108, 260] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to preserve when the predictions were locked, what the comparisons measure, and which outputs were included. Several headings and the subscription tagline also need wording that Korean readers can understand without misreading the subject.

- **F12** (major, segment 2): “데이터를 열기 전에 확정한 예측” says the predictions were finalized before the data were opened, but does not explicitly convey that they were frozen against later changes.  
  Proposed fix: 데이터를 열기 전에 예측을 동결한 뒤, 2010년부터의 모든 비트코인 블록을 대상으로 그 예측을 검정했습니다.
- **F13** (critical, segment 8): “비트코인의 주요 단위” can mean Bitcoin's principal denominations in general. The finding is specifically about the main units used to judge whether bitcoin amounts are round; a finer unit gives a different comparison in segment 83.  
  Proposed fix: <b>이제 비트코인 네트워크에 기록된 소액은 비트코인으로 딱 떨어지는지를 판정하는 주요 기준 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.</b>
- **F14** (major, segment 11): “비트코인으로 딱 떨어지는 금액이 줄었습니다” can mean the amounts themselves got smaller. The heading says such amounts became less common.  
  Proposed fix: <b>비트코인으로 딱 떨어지는 금액이 드물어졌습니다:</b>
- **F15** (critical, segment 11): “달러 비율” leaves unclear what the 1.7% to 5.1% measures. It is the share of the sampled amounts that were round in dollars, not a share denominated or paid in dollars.  
  Proposed fix: 달러로 딱 떨어지는 금액의 비율은 연도별로 1.7%에서 5.1% 사이였고, 평균적으로 2015–19년보다 조금 높았습니다.
- **F16** (major, segment 16): “비트코인 트랜잭션이 만든 소액 코인(출력)” calls outputs coins made by a transaction. Read on its own, the title can sound as if it is about newly created bitcoin rather than amounts recorded in outputs.  
  Proposed fix: 비트코인 트랜잭션의 소액 출력(소액이 기록된 개별 항목)에서는 비트코인으로 딱 떨어지는 금액이 드물어졌습니다
- **F17** (major, segment 25): “비트코인 트랜잭션이 만든 코인(출력)” again conflates recorded outputs with coins created by a transaction. The standalone title compares outputs grouped by amount.  
  Proposed fix: 비트코인 트랜잭션의 출력(금액이 기록되는 개별 항목) 중 고액에서는 비트코인으로 딱 떨어지는 경우가 더 많고, 소액에서는 달러로 딱 떨어지는 쪽이 앞서는 경향이 있습니다
- **F18** (critical, segment 39): “비율이 가장 높습니다” makes a specific claim about where the absolute share peaks. “Shows most” says dollar rounding is most apparent on calm days without specifying that statistic.  
  Proposed fix: 비트코인 가격 변동이 작은 날에 달러로 딱 떨어지는 금액이 가장 두드러집니다
- **F19** (critical, segment 66): “연도별로” adds a claim that the comparison was made separately by year. The English gives a starting point and compares all days with calm days, but does not specify annual aggregation.  
  Proposed fix: 2025년부터는 전체 날짜를 대상으로 보든 비트코인 가격 변동이 작은 날만 따로 보든, 달러로 딱 떨어지는 비율이 앞섭니다
- **F20** (major, segment 83): “아무도 비트코인으로 계산하지 않는다” can readily be read as saying nobody pays in bitcoin. The English is about whether anyone uses bitcoin as the unit for expressing amounts.  
  Proposed fix: 아무도 비트코인을 단위로 금액을 헤아리지 않는다는 말을 듣는다면, 그것 역시 지나칩니다.
- **F21** (major, segment 106): “돈을 발견 하나씩 이해합니다” is ungrammatical and can be read as referring to discovering money. “One finding at a time” describes how the project builds understanding.  
  Proposed fix: 발견을 하나씩 살펴보며 비트코인을 통해 돈을 이해합니다.
- **F22** (critical, segment 260): “거래소 출력이 단순 트랜잭션 집단에서 빠져나갔을 가능성” adds an exchange-output category and changes the contingency from the simple group having been emptied to exchange outputs having left it.  
  Proposed fix: 거래소가 배치 트랜잭션으로 전환하면서 단순 트랜잭션 집단이 비었을 가능성을 고려해, 통합을 제외한 모든 형태를 합쳐 집계
