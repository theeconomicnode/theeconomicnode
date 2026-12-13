# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `76990965df89b664573a91f5465b7dd4a8168bac4f3f3dcd4361e428d2d40376`; 38557 tokens in, 7628 out; about $0.08.

## Verdict

Only after the fixes below. The Korean needs to distinguish the dollar test’s tolerance from an amount cutoff, specify what changes in the proposed amount-scaled test, and preserve the study’s limitations on what the data show.

## Findings

- **F1** (critical, segment 18): “딱 떨어지는 달러 금액의 1% 이내에 있는 출력” can read as outputs worth no more than 1% of the benchmark. The English counts outputs whose converted value differs from the benchmark by no more than 1%.  
  Proposed fix: 파란 선은 그날 가격으로 환산한 출력 금액이 딱 떨어지는 달러 금액과 1% 이내로 차이 나는 출력을 센 뒤, 우연히 그 범위에 들어올 것으로 예상되는 수를 뺀 값을 나타냅니다.
- **F2** (major, segment 36): “금액에 따라 크기가 조정되는 비트코인 검정” leaves it unclear what changes and can be read as changing the statistical size of the test. The proposed check changes the rounding criterion with the amount, rather than using a fixed sats step.  
  Proposed fix: sats 간격의 영향을 알아보려면 금액에 따라 반올림 판정 기준을 조정하는 비트코인 검정이 필요합니다.
- **F3** (critical, segment 87): “달러]의 1% 이내에 있는 출력” can be read as applying a cutoff at 1% of the benchmark amount rather than a tolerance around it. This is the FAQ’s operational definition of dollar rounding.  
  Proposed fix: 그날 종가로 환산한 출력 금액이 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]과 1% 이내로 차이 나는 경우를 세고, 그 집계치에서 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 빼서 달러로 딱 떨어지는 출력 수로 삼습니다.
- **F4** (critical, segment 149): “딱 떨어지는 금액의 1% 이내” can mean at most 1% of the benchmark amount. The comparison with the fixed bitcoin step depends on the dollar test using a relative tolerance around the benchmark.  
  Proposed fix: 달러 검정은 상대적입니다. 딱 떨어지는 기준 금액과의 차이가 그 기준 금액의 1% 이내여야 하므로, 금액 규모와 관계없이 똑같이 엄격합니다.
- **F5** (major, segment 149): “금액에 따라 크기가 조정되는 검정” leaves the scaling rule unspecified in Korean: the rounding criterion, not the statistical test size, is to vary with the amount.  
  Proposed fix: 다음 스캔에서는 금액에 따라 반올림 판정 기준을 조정하는 검정을 두 통화 모두에 적용할 계획입니다.
- **F6** (major, segment 258): “단순 트랜잭션 집단의 출력이 크게 줄었을” describes a large drop in the group’s total output count. The English gives a compositional reason for pooling: exchanges switching to batch transactions may have drained exchange activity from the simple group.  
  Proposed fix: 거래소가 배치 트랜잭션으로 옮겨 가면서 단순 트랜잭션 집단에서 거래소발 출력이 빠져나갔을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F7** (major, segment 266): “우리는 가격을 관찰하지 않습니다” reads as a choice not to examine price data. “We see no prices” states a limitation of the on-chain observations: they contain amounts, not observed prices for goods or services.  
  Proposed fix: 그는 우리가 측정하는 체인상의 금액을 살펴보지 않았습니다. 이 연구에서 관찰하는 것은 온체인 금액이지 상품이나 서비스의 가격이 아닙니다.
- **F8** (major, segment 339): “가격은 관찰하지 않는다” turns the statement “no prices observed” into a general practice of not observing prices, rather than a limitation of the evidence.  
  Proposed fix: 새 자료는 기존의 주의점(출력은 지불이 아니며, 상품이나 서비스의 가격은 관찰되지 않았음)과 일치합니다.

## Could not verify

- The rendered charts and linked research materials were not supplied, so chart styling and whether “reviews” in segment 273 is a literal directory name could not be verified.
- Segment 334: The English parenthetical “(version 1.1)” could identify the version documenting the disclosure or the version originally planned for the statement. The translation takes the latter reading, which segment 342 supports.
