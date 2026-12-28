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
