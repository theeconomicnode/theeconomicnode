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
