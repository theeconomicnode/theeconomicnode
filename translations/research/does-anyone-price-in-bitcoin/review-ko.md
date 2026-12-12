# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `564ab08c9efb575845da7bc40c4e400d808f4d85c4a1a2a909ea4cfda8baf615`; 37061 tokens in, 9203 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between the two bitcoin tests, avoid extending a result to an unverified subgroup, and state the weighting and sensitivity-check rationale precisely.

## Findings

- **F1** (critical, segment 32): “큰 금액일수록 통과하기 쉽기 때문입니다” says that the larger the amount, the easier it is to pass. The English compares large with small amounts; it does not say the test becomes progressively easier as size increases.  
  Proposed fix: 큰 금액은 작은 금액보다 이 검정을 통과하기 쉽기 때문입니다.
- **F2** (critical, segment 82): “격차가 달라진 주된 이유” identifies the main cause but drops the quantitative claim that fading bitcoin rounding accounted for most of the change in the gap.  
  Proposed fix: 십 년 동안 격차가 변한 폭의 대부분은 비트코인으로 딱 떨어지는 금액이 드물어진 데서 비롯됐습니다.
- **F3** (major, segment 85): “판정 기준을 조정해도, 비트코인으로 딱 떨어지는 금액에 대해 같은 결론이 나올까요?” leaves unspecified which test changes and narrows the question to a conclusion about round-bitcoin amounts. The English asks whether changing the bitcoin test reproduces the same overall pattern.  
  Proposed fix: 비트코인으로 딱 떨어지는지를 판정하는 검정의 기준을 금액에 따라 조정해도 같은 양상이 나타날까요?
- **F4** (major, segment 161): “출력 수를 기준으로 집계한 시계열” can read as a series of output counts. “Output-weighted” identifies the weighting that lets repeated automated activity dominate the series.  
  Proposed fix: 반복되는 자동화 활동이 출력 수로 가중한 시계열을 좌우할 수 있고, 인접한 날들은 서로 연관되어 있습니다.
- **F5** (major, segment 263): “단순 트랜잭션 집단의 출력이 크게 줄었을 가능성” frames the rationale as a large drop in the group's total output count. The concern is that exchanges moving to batch transactions may have drained their activity from the simple group.  
  Proposed fix: 거래소가 배치 트랜잭션으로 전환하면서 단순 트랜잭션 집단에서 거래소 출력이 빠져나갔을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F6** (critical, segment 271): By putting “모든 날을 포함하든 평온한 날만 포함하든” before both comparisons, the Korean explicitly claims that dollars do not lead at the 1,000-sat level even on calm days. The English places the day-group qualifier with the 10,000-sat comparison and does not clearly extend it to the 1,000-sat result.  
  Proposed fix: 단순 트랜잭션의 소액 출력에서 달러로 딱 떨어지는 순비율은 2025년과 2026년 현재까지 모든 날을 집계했을 때도, 평온한 날만 집계했을 때도 10,000 sats의 배수인 출력의 비율보다 높습니다. 다만 1,000 sats의 배수인 출력의 비율보다는 높지 않습니다.

## Could not verify

- Whether the authors intended the 1,000-sat comparison in segment 271 to apply specifically to calm days. The supplied calm-day table reports the 10,000-sat comparison, not the 1,000-sat comparison.
