# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `37e959606698551428b110e6dddf443879d970d1b7d8f0c558ab186761e7ff55`; 15542 tokens in, 7787 out; about $0.11.

Segments reviewed this round: [1, 103, 276, 289, 293, 316, 319, 322, 332, 423, 429, 449] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title needs to identify Bitcoin, and the methods text, result label, and chart descriptions need corrections to preserve what was measured, which data were held out, and what the checks did not establish.

## Findings

- **F1** (major, segment 1): “큰 코인” does not identify Bitcoin in a standalone title, and “더 지출됐으나” can read as a greater amount spent rather than more frequent movement relative to holdings.  
  Proposed fix: 2014–25년 비트코인에서는 큰 코인이 보유량 대비 더 자주 지출(이동)됐지만 최근 들어 격차가 줄었습니다
- **F2** (critical, segment 103): “2026년 12월 8일까지는 따로 남겨 둠” can mean that the data were kept aside until December 8. December 8 is the cutoff of the held-out data, not the date until which they were withheld.  
  Proposed fix: P009c(기간: 2014–19, 2020–22, 2023–25. 2026년 데이터는 12월 8일까지의 분량을 따로 남겨 둠):
- **F3** (major, segment 103): “스톡 상한” switches away from “보유량” and obscures which quantity’s upper bound gives no finite limit in H3.  
  Proposed fix: 보유량의 상한을 적용하면 유한한 한계가 나오지 않으며
- **F4** (critical, segment 103): “내부 이체와 거스름돈으로 이동한 비트코인 양도 반영됩니다” says those movements are also included, but leaves out the explicit limitation that turnover measures coin movement.  
  Proposed fix: 회전율은 코인의 이동을 집계하는 지표이며, 내부 이체와 거스름돈에 따른 이동도 포함합니다.
- **F5** (major, segment 276): “비트코인에 타임스탬프를 찍었습니다” can read as timestamping bitcoin itself rather than recording the timestamp on the Bitcoin blockchain.  
  Proposed fix: 비트코인 블록체인에 타임스탬프를 찍었습니다.
- **F6** (critical, segment 289): “평균 나이의 차이가 남음” says only that some difference remains. The pre-set outcome class says the size gradient survives: larger coins still tend to be younger when spent after standardization.  
  Proposed fix: 사전에 정한 결과 분류: <b>트랜잭션 종류 구성을 같게 맞춘 뒤에도 코인이 클수록 지출 시 평균 나이가 낮아지는 경향이 남음</b>.
- **F7** (major, segment 319): In “작은 코인이 더 이상 지출될 때 더 오래된 쪽이 아니었습니다,” the placement of “더 이상” makes it read as if the small coins were no longer being spent. It is the age ordering that no longer held.  
  Proposed fix: 2023–25년에는 코인 하나를 입력으로 쓰는 가장 단순한 트랜잭션만 보면, 지출 시점에 더 오래된 쪽은 더 이상 작은 코인이 아니었습니다(단일 추정치, 0.78).
- **F8** (critical, segment 322): “연간 보유량” puts the annual time basis on the stock. The chart shows the annual rate of movement relative to holdings, so 106.8 is a turnover rate, not a multiple of an annual stock total.  
  Proposed fix: 비트코인을 코인 크기별로 나눠, 각 구간에서 지출된(옮겨진) 비트코인 양이 연간 기준으로 보유량의 몇 배에 해당하는지를 색으로 보여 주는 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계 시점까지의 기간을, 열은 코인 크기 구간을 나타냅니다. 보유량 대비 이동량이 많을수록 색이 진합니다. 가장 큰 코인 구간(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에는 연간 이동량이 보유량의 106.8배에 이르러 정점을 기록했습니다.
- **F9** (critical, segment 332): “연간 보유량” puts the annual time basis on the stock. The chart shows the annual rate of movement relative to holdings, so 106.8 is a turnover rate, not a multiple of an annual stock total.  
  Proposed fix: 비트코인을 코인 크기별로 나눠, 각 구간에서 지출된(옮겨진) 비트코인 양이 연간 기준으로 보유량의 몇 배에 해당하는지를 색으로 보여 주는 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계 시점까지의 기간을, 열은 코인 크기 구간을 나타냅니다. 보유량 대비 이동량이 많을수록 색이 진합니다. 가장 큰 코인 구간(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에는 연간 이동량이 보유량의 106.8배에 이르러 정점을 기록했습니다.
- **F10** (critical, segment 423): “통계적으로 동등한지” narrows the limitation to statistical equivalence. The English says the check did not test equivalence to 2023–25, without that qualifier.  
  Proposed fix: 2023–25년의 회전율과 동등한지, 또는 짧은 기간에 지출이 급증했는지는 검정하지 않았습니다.
- **F11** (major, segment 429): “보유량 대비 지출된 비트코인 양” can be read as the share of holdings that was spent. The English describes how often bitcoin moved relative to the amount held in each size band.  
  Proposed fix: <b>이 연구가 더하는 것:</b> 우리가 검토한 연구 중에서는 2014년부터 2025년까지 코인 크기 구간별로 보유량에 견줘 비트코인이 얼마나 자주 지출됐는지를 측정한 연구를 찾지 못했습니다. 이 연구는 그 기간의 보유량 대비 지출 빈도, 즉 회전율을 측정했습니다.
- **F12** (major, segment 449): “기간별 검정 결과 파일” can be read as results of separate tests for each period. The English identifies the frozen output of one period test.  
  Proposed fix: 기간 비교 검정의 실행 결과를 생성된 그대로 동결한 파일
- **F11@r1@r2@r3** (major, segment 63): The explanatory link “why a transaction is not always a payment” remains in English, while its Korean wording sits outside the link. Korean readers do not get the same usable link text.  
  Proposed fix: Replace the parenthetical link with (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">트랜잭션이 항상 지불인 것은 아닌 이유</a>).

## Could not verify

- Whether the required first-use glosses for terms such as “코인,” “지출되다,” “sats,” and “코인베이스” appear elsewhere on the page; only selected segments were supplied.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The Korean specifies the Monday schedule but does not explicitly say that subscribers receive one email each week.

- **F14** (critical, segment 98): “짧은 이메일을 보냅니다” omits the explicit count in “One short email every Monday.”  
  Proposed fix: 매주 월요일, 그 주의 새로운 비트코인 연구를 담은 짧은 이메일을 한 통 보냅니다.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 14, 15, 16, 43, 73, 272, 319, 322, 332, 353, 383] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The main publication blockers are wording that can make a ratio of bitcoin moved to bitcoin held sound like a count of spending events, and wording that obscures what narrowed or which figures are estimates.

- **F15** (major, segment 2): In the standalone description, «큰 비트코인 코인» leaves “coin” unexplained, and «지출되나요» can be read as asking about payments rather than movements of bitcoin.  
  Proposed fix: 비트코인의 개별 조각인 코인 중에서 큰 코인은 작은 코인보다 더 자주 지출(이동)되었나요? 2014년부터 2025년까지는 그렇습니다. 다만 우리가 추정한 격차는 2014–19년 54배에서 2023–25년 6.5배로 줄었습니다.
- **F16** (major, segment 14): «코인은 아직 지출되지 않은 비트코인입니다» does not distinguish one coin from unspent bitcoin in aggregate. The definition also uses «지출» without clarifying that it need not be a payment.  
  Proposed fix: <b>큰 코인이 훨씬 더 자주 지출(이동)되었습니다.</b> 코인은 아직 지출되지 않은 비트코인의 개별 조각입니다. 여기서 지출은 비트코인이 옮겨졌다는 뜻이며, 반드시 지불이 이루어졌다는 뜻은 아닙니다.
- **F17** (critical, segment 14): «같은 양의 비트코인을 기준으로 39배 더 자주 지출되었습니다» can make 39 sound like a ratio of event counts. It compares the amount of bitcoin spent relative to the amount held in each size band.  
  Proposed fix: 보유량 대비 지출된 비트코인 양의 비율은 가장 큰 코인 구간에서 조사한 가장 작은 코인 구간의 39배였습니다.
- **F18** (critical, segment 15): «54배 더 자주 지출된 것으로 추정되며, 2023–25년에는 6.5배입니다» explicitly marks 54 as an estimate but presents 6.5 without that qualification. The English carries the estimate qualification into the second period.  
  Proposed fix: 보유량 대비 지출량의 비율을 비교한 결과, 큰 코인 구간의 비율은 작은 코인 구간의 비율보다 2014–19년에 54배, 2023–25년에 6.5배였던 것으로 추정됩니다.
- **F19** (critical, segment 16): «한 해에 약 18회 지출되었으며» reads as about 18 spending events a year. The figure is the annualized amount of bitcoin moved relative to the amount held, not the number of times a coin moved.  
  Proposed fix: 12월 8일까지의 수치를 연간 기준으로 환산하면, 큰 코인 구간에서 지출된 비트코인 양은 보유량의 약 18배로 2023–25년의 비율에 가까웠습니다.
- **F20** (major, segment 43): Read on its own, «비트코인의 큰 코인은 … 덜 자주 지출되었습니다» can sound like a comparison of how often large coins were used for payments rather than how much bitcoin moved relative to the amount held.  
  Proposed fix: 2026년 12월 8일까지 큰 비트코인 코인에서 보유량 대비 지출(이동)된 비트코인 양은 2020–22년보다 적었습니다
- **F21** (major, segment 73): «코인에 담긴 양» leaves the quantity unnamed in a standalone question. What grew was the amount of bitcoin in those coins.  
  Proposed fix: 2016년과 2025년 사이에 0.001~1 BTC 크기의 코인에 담긴 비트코인 양은 왜 그렇게 많이 늘었나요?
- **F22** (critical, segment 272): «크기 격차» says the difference in coin sizes shrank. The finding is that the gap in spending rates between size bands shrank.  
  Proposed fix: 열두 해를 세 기간으로 나누면, 큰 코인과 작은 코인 사이의 보유량 대비 지출 비율 격차는 마지막 기간에 크게 줄어듭니다.
- **F23** (major, segment 272): «여덟 가지 크기 전체를 지나는 선 하나» can imply that the line passes through all eight observations, rather than that one line is fitted using all eight size bands.  
  Proposed fix: 여덟 크기 구간의 자료에 선 하나를 맞춰 추정하면
- **F24** (critical, segment 272): «같은 양을 기준으로 … 더 자주 지출되었습니다» leaves the denominator implicit and can make 54, 38 and 6.5 read as ratios of event counts. They compare the amount spent per amount held.  
  Proposed fix: 여덟 크기 구간의 자료에 선 하나를 맞춰 추정하면, 보유량 대비 지출된 비트코인 양의 비율은 가장 큰 코인 구간에서 가장 작은 구간의 2014–19년 약 54배, 2020–22년 38배, 2023–25년 6.5배였습니다.
- **F25** (major, segment 319): «코인 하나를 입력으로 쓰는 가장 단순한 트랜잭션» replaces “one-coin sends” with a description of transaction inputs. The English names a kind of send but does not spell out the technical selection rule.  
  Proposed fix: 2023–25년에는 코인 하나를 써서 보내는 가장 단순한 경우만 보면, 지출될 때 작은 코인이 더 오래된 쪽은 더 이상 아니었습니다(추정치 하나, 0.78).
- **F26** (critical, segment 322): «연간 보유량» adds a yearly qualification to the denominator. The English says “per bitcoin held”; it does not say that the denominator is a full year's holdings, including for the partial 2026 row.  
  Proposed fix: 비트코인 코인의 크기 구간별로 지출된(옮겨진) 비트코인 양이 보유량의 몇 배였는지를 색의 진하기로 보여 주는 표입니다.
- **F27** (critical, segment 332): «연간 보유량» adds a yearly qualification to the denominator. The English says “per bitcoin held”; it does not say that the denominator is a full year's holdings, including for the partial 2026 row.  
  Proposed fix: 비트코인 코인의 크기 구간별로 지출된(옮겨진) 비트코인 양이 보유량의 몇 배였는지를 색의 진하기로 보여 주는 표입니다.
- **F28** (critical, segment 383): «더 자주 지출되었고 … 훨씬 덜 지출되었습니다» starts with frequency but can end as a claim about a much smaller total amount spent. Both periods refer to the same rate relative to the amount held.  
  Proposed fix: 큰 비트코인 코인에서 보유량 대비 지출(이동)된 비트코인 양은 2020–22년에 더 많았고, 2023–25년에는 훨씬 적었습니다
