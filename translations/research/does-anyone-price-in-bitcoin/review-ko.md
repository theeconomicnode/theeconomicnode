# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `259b8cfeeb07d71084863e7c6b69ff17ec1bedc6be96b47a481fdfc830fcd1fb`; 38483 tokens in, 10206 out; about $0.09.

## Verdict

Only after the fixes below. The Korean needs to preserve the distinction between a currency someone uses to think about amounts and a currency they merely have in mind, and to state several methodological details more precisely.

## Findings

- **F1** (major, segment 36): “가격 움직임이 작아 놓치는 달러로 딱 떨어지는 금액이 적은” can be read as saying that small price movements cause amounts to be missed. The English says fewer are missed on those days. “크기가 조정되는 비트코인 검정” also leaves it unclear what scales with the amount: it is the rounding criterion, not the size of the test.  
  Proposed fix: <b>둘을 구별할 방법:</b> 탐지 문제를 살펴보려면 가격 움직임이 작은 평온한 날에 비교를 반복합니다. 그런 날에는 달러로 딱 떨어지는 금액을 놓치는 경우가 더 적지만, 아예 없는 것은 아닙니다. 우리는 데이터를 보기 전에 이 점검을 정했습니다. sats 간격 문제를 살펴보려면 금액 규모에 맞춰 딱 떨어지는지 판정하는 기준을 조정하는 비트코인 검정이 필요합니다. 이 데이터로는 그런 검정을 할 수 없지만, 다음 스캔에서는 수행합니다.
- **F2** (critical, segment 57): “누군가 머릿속에 둔 통화” means a currency someone has in mind. The limitation is more specific: rounding cannot identify the currency someone uses as the unit in which they think about amounts.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지만으로는 가격도, 사람들이 어느 통화를 기준으로 금액을 생각하는지도, 화폐가 어느 발전 단계에 있는지도 알 수 없습니다.
- **F3** (major, segment 75): “달러로 딱 떨어지는 금액을 측정하지는 않았습니다” can mean the prior studies did not measure those amounts. The English says they did not measure how often amounts were round in dollars.  
  Proposed fix: 두 연구 모두 금액이 달러로 얼마나 자주 딱 떨어지는지는 측정하지 않았습니다.
- **F4** (major, segment 148): “금액에 따라 크기가 조정되는 검정” suggests that the size of the statistical test changes. The English says the rounding criterion scales with the amount, in contrast to the fixed 10,000-sat step.  
  Proposed fix: 다음 스캔에서는 금액 규모에 맞춰 딱 떨어지는지 판정하는 기준을 조정하는 검정을 두 통화 모두에 적용할 계획입니다.
- **F5** (major, segment 155): “출력 수를 기준으로 집계한 시계열” can be read as a time series of output counts. The English specifies an output-weighted series: repeated automated activity can dominate because each output contributes separately.  
  Proposed fix: 반복되는 자동화 활동이 출력 하나하나에 같은 가중치를 두는 시계열을 지배할 수 있고, 인접한 날들은 서로 연관되어 있습니다.
- **F6** (major, segment 257): “출력이 크게 줄었을 가능성” weakens the scenario motivating the exploratory check. The English says exchanges moving to batch transactions may have emptied the simple group, not merely reduced its output count substantially.  
  Proposed fix: 거래소들이 배치 트랜잭션으로 옮겨 가면서 단순 트랜잭션 집단이 사실상 비었을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것

## Could not verify

- The rendered charts and linked research materials were not supplied, so the chart descriptions and literal directory names could only be checked against the supplied text.
