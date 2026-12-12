# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `37d52bc925419fed5979fc048abaf239abc96a2320d16c76950147d6b166c39e`; 36960 tokens in, 9770 out; about $0.09.

## Verdict

Only after the fixes below. Several passages could misstate which Bitcoin benchmark the dollar share exceeds, what the chart values represent, or whether the reported lead holds in annual aggregates or on individual days.

## Findings

- **F1** (major, segment 38): “출력의 추정 비율” adds an estimate qualifier and recasts “outnumber” as a comparison of estimated and observed shares. The English puts the hedge in “What the evidence suggests” and then states which outputs outnumber which.  
  Proposed fix: 온체인 소액 출력에서 비트코인으로 딱 떨어지는 금액은 드물어졌고, 이제 달러로 딱 떨어지는 출력이 비트코인 쪽의 주요 기준을 충족하는 출력보다 많습니다.
- **F2** (critical, segment 43): “평온한 날의 1.9%” can assign 1.9% to the broader calm-day group. The comparison continues the preceding contrast between the calmest and most volatile groups, as the chart labels confirm.  
  Proposed fix: 비트코인 비율도 가장 평온한 날에는 1.9%, 변동이 가장 큰 날에는 2.8%로 후자에서 다소 높았습니다. 따라서 평온한 날과 변동이 큰 날은 탐지 정도뿐 아니라 활동 자체도 다릅니다.
- **F3** (critical, segment 71): “모든 날에도, 평온한 날에도” can read as a lead on each individual day. The finding compares annual aggregates using all days and using only calm days.  
  Proposed fix: 2025년부터는 연도별로 모든 날을 합쳐 집계해도, 평온한 날만 집계해도 달러가 앞섭니다
- **F4** (major, segment 75): “평온한 날만 셉니다” reads as if the second bar counts days. The bar shows the difference between output shares calculated using only calm days.  
  Proposed fix: 각 연도의 두 번째 막대는 평온한 날의 출력만으로 계산한 두 비율의 차이를 나타냅니다.
- **F5** (major, segment 86): “지불은 달러로 고정될까요, sats로 고정될까요?” can be read as asking which currency is fixed. The question is whether the payment amount stays constant when measured in dollars or in sats.  
  Proposed fix: 반복되는 지불의 금액은 달러 기준으로 일정하게 유지될까요, 아니면 sats 기준으로 일정하게 유지될까요?
- **F6** (critical, segment 129): “이 더 세밀한 기준에서도” implies that Bitcoin leads at the coarser benchmark too. It leads at 1,000 sats, but not at 10,000 sats for these outputs.  
  Proposed fix: 1,000 sats의 배수까지 포함하면 같은 출력 가운데 5.6%가 비트코인으로 딱 떨어지므로, 이 더 세밀한 기준에서는 비트코인 쪽 비율이 여전히 달러 쪽보다 높습니다.
- **F7** (critical, segment 154): In “10,000 sats 미만의 출력(가격이 100,000달러일 때 약 10달러),” the parenthesis reads as a description of the below-threshold outputs. About $10 is the value of the 10,000-sat threshold, not of those outputs.  
  Proposed fix: 10,000 sats(비트코인 가격이 100,000달러일 때 약 10달러) 미만의 출력은 이 검정을 아예 통과할 수 없으며, 가격이 오르면서 첫 배수에 미치지 못하는 소액 출력이 늘었습니다.
- **F8** (critical, segment 160): “우연 구간의 폭은 근접 구간의 1.933배” can make 1.933 the width ratio for an individual chance band. It refers to the combined width of the chance bands, as defined in segment 147.  
  Proposed fix: 로그 기준으로 우연 구간들의 폭을 합하면 근접 구간 폭의 1.933배이며, 정확히 2배는 아닙니다.
- **F9** (critical, segment 197): “10,000 sats 이상의 배수 기준” can read as a cutoff on output amounts. The English refers to the size of the step used to test for exact multiples.  
  Proposed fix: 달러의 우위는 비트코인 쪽 집계에서 10,000 sats 또는 그보다 큰 간격을 기준으로 삼아 그 간격의 정확한 배수만 셀 때에만 유지됩니다.
- **F10** (critical, segment 264): “10,000 sats에서도” attaches “also” to the benchmark and can imply that dollars lead at another benchmark as well. The additional result is that the 10,000-sat comparison also holds when transaction shapes are pooled.  
  Proposed fix: 모든 형태를 합쳐도 달러로 딱 떨어지는 비율은 2025년(3.66% 대 2.34%)과 2026년(2.63% 대 1.65%)에 10,000 sats의 배수인 출력의 비율보다 높습니다.
- **F11** (critical, segment 271): “모든 날과 평온한 날 모두에서” can turn the pooled comparison into a claim that dollars lead on individual days. The English refers to two groups used for the annual comparisons.  
  Proposed fix: 단순 트랜잭션의 소액 출력을 2025년과 2026년 현재까지 각각 집계하면, 모든 날을 포함하든 평온한 날만 포함하든 달러로 딱 떨어지는 순비율이 10,000 sats의 배수인 출력의 비율보다 높지만 1,000 sats의 배수인 출력의 비율보다 높지는 않습니다.
- **F12** (major, segment 330): “2025년 그날의 가격 변동 폭” points to a particular day that has not been named. The chart groups 2025 observations by daily price range.  
  Proposed fix: "가장 강력한 반론"에는 2025년의 일일 가격 변동폭 구간별로 딱 떨어지는 금액의 비율을

## Could not verify

- Chart labels and table cells not included in the supplied segments, and how the supplied text appears on the rendered page.
