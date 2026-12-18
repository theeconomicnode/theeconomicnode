# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f7d73fd6f71c0b2c26f067dd682973d3aa5ecc0e1e24adbeaf9ef53345bc0856`; 41884 tokens in, 9714 out; about $0.09.

## Verdict

Only after the fixes below. The Korean wording can misstate the headline’s bitcoin benchmark and the dollar test’s 1% tolerance, and it weakens the distinction between prices not being visible in the data and prices simply not being examined.

## Findings

- **F1** (major, segment 5): “그 트랜잭션이 지급한 모든 금액” sounds as though it refers to one particular transaction and can suggest payments alone. The English refers to every amount produced by Bitcoin transactions, including change and transfers between a person's own wallets.  
  Proposed fix: 비트코인의 공개 기록에는 트랜잭션에서 나온 금액이 모두 남습니다. 지불이든, 잔돈이든, 한 사람이 자기 지갑 사이에서 옮긴 금액이든 모두 포함됩니다.
- **F2** (critical, segment 8): “비트코인의 주요 단위” can mean Bitcoin's ordinary denominations rather than the study's main criteria for what counts as a round bitcoin amount. That distinction defines the headline comparison.  
  Proposed fix: <b>이제 비트코인 네트워크에 기록된 소액은 비트코인 쪽의 주요 기준에서 딱 떨어지는 것으로 집계되는 경우보다 달러로 딱 떨어지는 경우가 더 많으며, 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.</b>
- **F3** (major, segment 13): “딱 떨어지는 정도의 차이” can be read as a difference in how close amounts are to round figures. The 10.9% and 0.4% figures compare how often amounts meet the two rounding criteria.  
  Proposed fix: 데이터는 두 통화에서 금액이 딱 떨어지는 빈도의 차이를 보여 줄 뿐, 그 이유는 보여 주지 않습니다.
- **F4** (critical, segment 19): “딱 떨어지는 달러 금액의 1% 이내” can mean that the output is worth no more than 1% of the target amount. The chart counts outputs within 1% on either side of the target, then subtracts the expected chance count.  
  Proposed fix: 파란 선은 그날 가격으로 환산한 금액이 딱 떨어지는 달러 금액을 중심으로 위아래 1% 이내에 있는 출력의 수에서, 우연히 그 범위에 들어올 것으로 예상되는 출력의 수를 뺀 값을 나타냅니다.
- **F5** (critical, segment 88): “달러 금액[…]의 1% 이내” can be read as a ceiling of 1% of the target, not as a tolerance around the target.  
  Proposed fix: 그날 종가로 환산한 출력 금액이 딱 떨어지는 달러 금액[(1, 2, 2.5, 5 중 하나) × 10ⁿ 달러]을 중심으로 위아래 1% 이내이면 집계에 넣고, 그 집계치에서 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 빼서 달러로 딱 떨어지는 출력 수를 구합니다.
- **F6** (critical, segment 149): “딱 떨어지는 금액의 1% 이내” can be read as a fraction of the target amount rather than a tolerance on either side of it. This obscures how the relative dollar test differs from the fixed bitcoin test.  
  Proposed fix: 딱 떨어지는 금액을 중심으로 위아래 1% 이내에 들어야 하므로, 금액의 규모와 관계없이 똑같이 엄격합니다.
- **F7** (critical, segment 266): “우리는 가격을 관찰하지 않습니다” sounds like a choice not to examine prices. In context, “we see no prices” is a limitation of what the observed on-chain amounts reveal.  
  Proposed fix: 그는 우리가 측정하는 온체인 금액을 살펴보지 않았습니다. 우리가 보는 온체인 금액에서는 가격이 드러나지 않습니다.
- **F8** (major, segment 339): “가격은 관찰하지 않는다” recasts “no prices observed” as a decision not to look at prices, rather than a caution about what was observed.  
  Proposed fix: 새 자료는 기존의 주의점(출력은 지불이 아니며, 온체인 금액에서 가격이 관찰된 것은 아님)과 일치합니다.

## Could not verify

- Segment 128 says “first lead in 2025” but also lists earlier calm-day leads. The Korean resolves this as the first year of a lasting lead, consistent with the rule described elsewhere on the page.
- Segment 259 says “all shapes” without repeating the exclusion of consolidations stated for the pooled check in segment 258. The excerpts do not establish whether segment 259 uses shorthand for that same population.
