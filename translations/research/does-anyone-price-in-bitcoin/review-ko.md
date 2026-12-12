# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `09421247b0ccc115ad5df341c94d6c9616236c163069bec785216a0cb005a70e`; 34168 tokens in, 8926 out; about $0.08.

## Verdict

Only after the fixes below. Several passages can be read as counting outputs of exactly 1,000 or 10,000 sats rather than outputs whose amounts are multiples of those values. The translation also needs to distinguish a statistically unresolved comparison from equal shares and a descriptive result from a tested finding.

## Findings

- **F1** (critical, segment 19): “1,000 sats로 딱 떨어지는 비율” can be read as the share of outputs worth exactly 1,000 sats. The finding is about exact multiples of 1,000 sats.  
  Proposed fix: 금액이 1,000 sats의 정확한 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F2** (major, segment 38): “집계한 금액보다 많습니다” can read as a comparison of monetary amounts or totals. The English compares how often outputs meet the two criteria.  
  Proposed fix: 이제 달러로 딱 떨어지는 출력의 추정 비율이 비트코인 쪽의 주요 기준을 충족하는 출력의 비율보다 높습니다.
- **F3** (major, segment 61): “끝자리 검정” suggests a test of trailing digits. The proposed test checks whether amounts are round in bitcoin, with the criterion adjusted to the size of the amount.  
  Proposed fix: 금액 규모에 따라 판정 기준을 조정하는 비트코인 검정에서도, 비트코인으로 딱 떨어지는 금액에 대해 같은 결론이 나올까요?
- **F4** (major, segment 77): “재평가가 필요하면” adds an explicit condition for flagging the study that the English does not state.  
  Proposed fix: 매주 점검에서는 이 수치를 더 최근 블록의 데이터와 비교하고, 이 연구를 재평가 대상으로 표시합니다.
- **F5** (critical, segment 98): “기술적 결과” reads as a technical result, not a descriptive one. The distinction matters because the 10,000-sat decline was not tested.  
  Proposed fix: 10,000 sats의 배수인 출력의 비율도 떨어졌습니다(관측된 변화를 기술한 것이며, 검정 결과는 아닙니다).
- **F6** (major, segment 99): “비트코인 끝자리 맞춤” suggests that someone adjusted the digits. The English reports which measured share is higher, not how the amounts were chosen.  
  Proposed fix: 그 기준에서는 비트코인으로 딱 떨어지는 출력의 비율이 여전히 더 높습니다.
- **F7** (major, segment 100): “더 세밀한 비트코인 검정은 유지되지 않을 때” says the test itself does not hold. What fails is the prediction that dollars lead at the finer threshold. “등급” also makes the outcome label sound like a rating.  
  Proposed fix: 프로토콜의 결과표는 주요 교차와 감소가 확인되지만 더 세밀한 비트코인 기준에서는 달러 우위가 확인되지 않을 때 이 결과로 분류합니다.
- **F8** (critical, segment 101): “동률이었습니다” says the two shares were equal. The study defines “tied” as an interval that includes zero, not as equality.  
  Proposed fix: 평온한 날에는 단순 트랜잭션 가운데 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F9** (critical, segment 104): “2.0%는 10,000 sats로 딱 떨어졌습니다” can mean that 2.0% had an amount of exactly 10,000 sats, rather than an exact multiple of 10,000 sats.  
  Proposed fix: 2.0%는 금액이 10,000 sats의 정확한 배수였습니다.
- **F10** (critical, segment 105): “1,000 sats까지 세면” does not identify the multiple rule and can sound like an upper amount limit. “비트코인 끝자리 맞춤” also suggests deliberate adjustment rather than a measured share.  
  Proposed fix: 1,000 sats의 배수까지 포함하면 같은 출력 가운데 5.6%가 비트코인으로 딱 떨어지므로, 이 더 세밀한 기준에서도 비트코인 쪽 비율이 달러 쪽보다 높습니다.
- **F11** (critical, segment 106): “1,000 sats로 딱 떨어지는 소액 단순 출력” can mean outputs worth exactly 1,000 sats and makes “simple” sound like a property of the output rather than of its transaction.  
  Proposed fix: 단순 트랜잭션의 소액 출력 가운데 금액이 1,000 sats의 정확한 배수인 출력의 비율은 2015–19년 평균 21.5%, 2022–26년 평균 6.7%였습니다.
- **F12** (critical, segment 108): “10.9%는 10,000 sats로 딱 떨어졌고” can mean that 10.9% were worth exactly 10,000 sats. The percentage is for exact multiples.  
  Proposed fix: 10.9%는 금액이 10,000 sats의 정확한 배수였고, 달러로 딱 떨어진 것은 0.4%였습니다.
- **F13** (critical, segment 109): “처음 앞서는 해” can be read as the first-ever lead, although the next sentence reports earlier leads. Here “first” refers to the start of the lasting lead under the rule defined in segments 53 and 223. “동률” also incorrectly implies equal shares.  
  Proposed fix: 모든 날을 기준으로 보든 평온한 날만 보든, 달러가 그해부터 이후 모든 해에 앞서기 시작한 시점은 2025년입니다. 평온한 날에는 2020–22년에도 달러가 앞섰고, 2023–24년에는 우열을 판정할 수 없었습니다.
- **F14** (major, segment 110): “10,000 sats 끝자리 맞춤” and “1,000 sats 끝자리 맞춤” describe apparent digit adjustment rather than the two criteria used to classify output amounts.  
  Proposed fix: 비트코인으로 딱 떨어지는 출력을 10,000 sats의 배수로 집계하면 달러 쪽 비율이 더 높지만, 1,000 sats의 배수로 집계하면 그렇지 않습니다.
- **F15** (major, segment 112): “비트코인 끝자리 맞춤” suggests deliberate adjustment. “수탁, 거래소, 재무 자금 이동” also leaves it unclear that the alternatives are types of fund movements the data cannot distinguish.  
  Proposed fix: 대액 출력에서 비트코인으로 딱 떨어지는 금액이 나타나는 것은 수탁·거래소·재무 관리와 관련된 자금 이동과 부합하지만, 가격 책정의 증거는 아닙니다. 이 데이터로는 이러한 자금 이동 유형을 서로 구별할 수 없습니다.
- **F16** (critical, segment 133): “10,000 sats에서 0.01%, 1,000 sats에서 0.1%를 뺌” can be read as subtracting from the sat amounts. The adjustments are subtracted from the measured shares at the respective thresholds.  
  Proposed fix: 10,000 sats 기준의 비율에서 0.01%를, 1,000 sats 기준의 비율에서 0.1%를 뺌
- **F17** (critical, segment 136): “어떤 검정이나 순서도 바뀌지 않습니다” can read as saying the test procedures and their sequence are unchanged. The robustness claim is that the test results and the ordering of the measured shares do not change.  
  Proposed fix: 정확한 비를 쓰면 매년 달러 비율이 약 0.1퍼센트포인트 낮아지지만(2025년: 3.94%에서 3.82%로), 검정 결과나 비율의 순위는 바뀌지 않습니다.
- **F18** (major, segment 150): “첫 번째 스캔의 개수” reads as the number of scans, not the counts produced by the first scan.  
  Proposed fix: 두 번째 스캔이 첫 번째 스캔에서 얻은 집계 수치를 정확히 재현한다
- **F19** (major, segment 224): “데이터가 적고” can suggest missing records. In context, “thin” refers to sparse trading, which explains why days with a single trade could be classified as calm.  
  Proposed fix: <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a>의 초기 기록(2013년 10월)에서는 거래가 드물었으며, 거래가 한 건뿐인 날도 평온한 날로 셉니다.
- **F20** (major, segment 302): “링크 공개를 위해” says the founder reviewed the page in order to make links public. The English describes a review of the published page for readability and link accessibility, not a separate act of disclosure.  
  Proposed fix: <span class="muted">이유: 창립자가 발행된 페이지의 가독성과 링크 접근성을 검토함.</span>

## Could not verify

- In segment 302, the English does not specify whether “open links” means links that work or destinations that are publicly accessible. The proposed wording leaves that distinction open.
