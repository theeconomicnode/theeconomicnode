# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9fa8463d494415dafc02476064f8d7c95482411dc372fa07c8f40b9fa9507295`; 42269 tokens in, 8167 out; about $0.08.

## Verdict

Only after the fixes below. The Korean summary needs to identify the bitcoin rounding benchmark accurately, and the methods and interpretation need to distinguish how outputs are counted from how people pay or think about amounts.

## Findings

- **F1** (critical, segment 8): “비트코인의 주요 단위” means Bitcoin’s main denomination units, not the main increments used to classify amounts as round. That leaves the comparison in the headline finding unclear.  
  Proposed fix: <b>이제 비트코인 네트워크에 기록된 소액은 비트코인 쪽의 주요 반올림 기준 단위에 딱 맞아떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많으며, 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.</b>
- **F2** (major, segment 31): “사람들이 어떤 돈으로 계산하는지” can mean which currency people pay with. The English refers to the currency in which people reckon amounts.  
  Proposed fix: Replace “사람들이 어떤 돈으로 계산하는지에 대한” with “사람들이 금액을 생각할 때 어느 통화를 기준으로 삼는지에 대한”.
- **F3** (major, segment 37): “크기가 조정되는 비트코인 검정” makes it sound as if the size of the test changes. What needs to scale with the amount is the criterion for classifying it as round.  
  Proposed fix: sats 간격의 영향을 확인하려면 금액 규모에 따라 딱 떨어짐의 판정 기준이 달라지는 비트코인 검정이 필요합니다.
- **F4** (major, segment 62): In the context of small payments, “sats로 계산하는 사람들” can be read as people who pay in sats. The hypothesis concerns people who use sats as their unit for reckoning amounts.  
  Proposed fix: 수수료가 오르면서 sats를 금액의 기준 단위로 삼는 사람들이 소액 지불을 그쪽으로 옮겼을 수 있으며, 그랬다면 온체인에서 비트코인으로 딱 떨어지는 금액의 비율은 낮아졌을 것입니다.
- **F5** (major, segment 83): “아무도 비트코인으로 계산하지 않는다” can be read as saying nobody pays in bitcoin. The English is about using bitcoin as the unit for reckoning amounts.  
  Proposed fix: 아무도 비트코인을 금액의 기준 단위로 삼지 않는다는 말을 듣는다면, 그것 역시 지나칩니다.
- **F6** (major, segment 149): “금액에 따라 크기가 조정되는 검정” does not say what scales and could refer to the size of the test rather than its rounding criterion.  
  Proposed fix: 다음 스캔에서는 금액 규모에 따라 딱 떨어짐의 판정 기준이 달라지는 검정을 두 통화 모두에 적용할 계획입니다.
- **F7** (major, segment 151): “sats로 계산하는 사용자들” can be read as users who settle payments in sats. The proposed mechanism concerns users who reckon amounts in sats.  
  Proposed fix: 수수료 부담과 라이트닝 때문에 sats를 금액의 기준 단위로 삼는 사용자들이 체인 밖으로 옮겨 갔을 수 있습니다.
- **F8** (critical, segment 153): “사람들이 계산하는 방식에 관한 확정된 사실” sounds like a statement about how people perform calculations. The limitation concerns whether the measured pattern establishes which unit people use to reckon amounts.  
  Proposed fix: 그래서 1,000 sats 결과를 대표 수치 옆에 두고, 달러의 우위를 사람들이 금액을 어느 단위로 생각하는지에 관한 확정된 사실이 아니라 측정된 패턴으로 설명합니다.
- **F9** (major, segment 156): “출력 수를 기준으로 집계한 시계열” can be read as a time series of output counts. The limitation is that each output contributes to the series, so repeated automated activity can dominate it.  
  Proposed fix: 각 출력에 같은 가중치를 부여한 시계열에서는 반복되는 자동화 활동이 전체 양상을 좌우할 수 있고, 인접한 날들은 서로 연관되어 있습니다.
- **F10** (major, segment 265): “사용자들은 흔히 달러로 생각한다” is a literal rendering that does not clearly convey the cited assumption that users commonly think of amounts in dollar terms.  
  Proposed fix: "users frequently think in terms of dollars"("사용자는 금액을 생각할 때 달러를 기준으로 삼는 경우가 많다")

## Could not verify

- The supplied text does not establish whether the link label in segment 100 is the official English title of the linked methods note or descriptive link text, so the glossary's rule for titles of the project's own pages could not be applied conclusively.
