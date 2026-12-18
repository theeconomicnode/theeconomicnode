# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8d50e45355b680b342574c51fbb9d96213286f03c1dcadb9c78f5b061bf4d2b6`; 39680 tokens in, 8785 out; about $0.08.

## Verdict

Only after the fixes below. The Korean needs to distinguish changes of ownership from market trading, changes in the stock’s age mix from individual coins aging, and the length of a bootstrap block from the number of quarters compared. The key results and table labels also need to make clear what was measured.

## Findings

- **F1** (major, segment 5): “비트코인이 갈수록 덜 거래된다” can mean that bitcoin is traded less on markets. “Changing hands” refers to changes of ownership, whether or not they involve a market trade.  
  Proposed fix: 비트코인의 소유자가 바뀌는 일이 갈수록 줄고 있다는 글을 읽으셨을 수도 있습니다.
- **F2** (major, segment 19): “코인 전체가 더 오래되었습니까?” can read as asking whether all coins individually got older. The second question is about whether the stock shifted toward older coins.  
  Proposed fix: 둘째, 기존 코인의 나이 구성이 더 오래된 쪽으로 바뀌었습니까?
- **F3** (critical, segment 38): “두 분기 대신 네 분기 블록으로” does not clearly say that two and four are both lengths of the blocks used to compute the interval. It can sound as though the comparison itself used more quarters. This distinction determines whether the result passes.  
  Proposed fix: 범위를 계산할 때 분기 두 개가 아니라 네 개를 한 블록으로 묶었다면, 하한은 0.042였을 것이고 결과는 미해결이 되었을 것입니다.
- **F4** (major, segment 64): “실제 가치 유통 속도” can be read as the velocity of “real value.” The line shows the observed spending rate measured by the amount of bitcoin, not by output count or market value.  
  Proposed fix: 기존 코인의 비트코인 금액 기준 실제 지출 속도는 약 0.99(2016–17년)에서 0.63(2023–25년)으로 떨어짐.
- **F5** (major, segment 69): “실제 가치 유통 속도” obscures what weights the observed rate. Here “value” means the amount of bitcoin spent relative to the amount in existing coins.  
  Proposed fix: 기존 코인의 비트코인 금액 기준 실제 지출 속도는 약 0.99(2016–17년)에서 0.63(2023–25년)으로 떨어짐.
- **F6** (critical, segment 99): “노화로 설명되는 비중이 약 사분의 삼이었습니다” states the three-quarters share as a fact in a separate sentence. In English that share remains within the misleading impression created by the first run.  
  Proposed fix: 그 때문에 둔화가 실제보다 더 크게 나타났고, 둔화의 약 사분의 삼이 코인이 오래된 탓인 것처럼 보였습니다.
- **F7** (major, segment 124): “잔돈” on its own can mean small-denomination coins. Here “change” means the change returned in a transaction, an example of counted movement that need not be a payment.  
  Proposed fix: 한 소유자의 지갑 사이 이동, 트랜잭션에서 거스름돈을 돌려주는 경우, 코인을 한데 모으는 일도 모두 집계합니다.
- **F8** (major, segment 180): “혼합: 개수 결과 … 두 가치 결과” does not clearly identify the mixed outcome or the two measurement bases. The result based on counting outputs narrowly passes; both results based on bitcoin amounts remain unresolved.  
  Proposed fix: <b>결과는 엇갈립니다. 출력 개수 기준 결과는 사전에 정한 규칙에 따라 간신히 뒷받침됩니다(0.01 BTC 미만의 출력은 더 큰 출력과 달리 2013–16년의 나이별 지출률로 예측한 것보다 더 자주 지출됩니다). 비트코인 금액 기준의 두 결과는 모두 미해결입니다(코인이 오래된 것만으로 지출 속도 하락의 약 절반이 설명되지만, 구간은 절반보다 한참 낮은 값에서 한참 높은 값까지 걸쳐 있습니다. 나이 구성을 고정한 지출 속도는 약 18% 낮지만, 구간은 하락 폭 25%라는 기준을 가로지릅니다).</b>
- **F9** (major, segment 196): “정확한 분기 시작” describes the start itself as accurate. The column identifies the run that used quarter boundaries to determine which outputs counted in the starting stock, rather than using bin starts as a proxy.  
  Proposed fix: 분기 시작 시점에서 생성 구간을 나눠 집계한 결과(이 버전)
- **F10** (major, segment 207): “가치 유통 속도(정확한 분기 시작)” leaves both the weighting and the data version unclear. The table gives the amount-based spending rate using the scan split at quarter boundaries.  
  Proposed fix: 기간별 비트코인 금액 기준 지출 속도(분기 시작 시점에서 생성 구간을 나눈 집계)
- **F11** (major, segment 305): “읽은 각 문헌에도 이제 … 적었습니다” suggests that the authors added text to the cited works themselves. The revision adds a comparison with each work to this study.  
  Proposed fix: 이제 이 페이지에서는 읽은 문헌마다 이 연구의 결과가 그 문헌과 어떻게 관련되는지도 설명합니다(발행 점검 29, 연구 색인에 표시).

## Could not verify

- Segment 100: “more than all the bitcoin ever created” has an ambiguous referent. The Korean applies the comparison to each starting total, not to the 352,633 BTC included in it. The technical summary supports that reading, but the sentence alone does not settle it.
- Segment 189: “the larger of the two other size classes” can refer to the class with larger outputs or the class with the larger residual. The Korean uses the larger residual, as the formal H3 rule in segment 204 does.
- Segment 193: “instead of … moved … from 0.74 … to 0.54” can read as reversing which method produced which estimate. The Korean follows the table and revision log: 0.74 for the bin-start proxy and 0.54 for the quarter-start count.
- The contents of linked sources and research materials were not supplied, so their contents and official titles could not be checked independently.
