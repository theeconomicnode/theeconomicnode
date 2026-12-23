# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f6231ec91eaecb150cd748fe31f7262c6e2466b5785a45aa1e763c8276653a13`; 16901 tokens in, 7590 out; about $0.11.

Segments reviewed this round: [1, 4, 38, 39, 42, 45, 48, 59, 103, 148, 276, 289, 291, 293, 316, 319, 322, 332, 404, 423, 429, 449] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The standalone title needs to identify Bitcoin and distinguish a rate from a total. Several passages also need to clarify what was measured, what remained after adjustment, or how strongly the evidence supports the comparison.

## Findings

- **F1** (major, segment 1): The standalone title does not name Bitcoin, and “더 많이 지출됐으나” can read as a greater total spent on purchases rather than a higher rate of movement relative to holdings.  
  Proposed fix: 2014–25년 비트코인: 큰 코인은 작은 코인보다 보유량 대비 지출(이동) 비율이 높았지만 최근 격차는 줄었습니다
- **F2** (critical, segment 103): “회전은 … 코인의 움직임을 셉니다” reads as a count of coin movements, even though the formula measures value moved relative to stock. Using “회전” for the numerical results also obscures that they are rates.  
  Proposed fix: 회전율에는 내부 이체와 거스름돈으로 이동한 비트코인 양도 반영됩니다. Use “회전율” rather than “회전” for P09 and the H1–H4 rates, including “ln(회전율)” in H2.
- **F3** (major, segment 276): In “평균 지출 시 나이,” “평균” appears to modify spending rather than age, obscuring which quantity is averaged.  
  Proposed fix: 측정: 크기 구간별 지출 시 평균 나이(일 단위, 각 코인에 담긴 비트코인 양을 가중치로 사용)
- **F4** (critical, segment 289): “나이 차이가 유지됨” can imply that the size of the age gap stayed unchanged. The outcome label says the gradient remained after adjustment, not that it remained undiminished.  
  Proposed fix: 사전에 정한 결과 분류: <b>트랜잭션 종류 구성을 같게 맞춘 뒤에도 코인 크기에 따른 지출 시 평균 나이의 차이가 남음</b>.
- **F5** (major, segment 289): “지출 쪽만 본 것이며” does not clearly identify the spent-coin side of the analysis. “회전(흐름 ÷ 스톡)” also obscures the distinction between the age measure and the stock-normalized rate.  
  Proposed fix: 여기서는 지출된 코인의 나이만 살펴보았으며, 연구의 주된 지표인 회전율(이동한 비트코인 양 ÷ 보유량)은 다시 계산하지 않았습니다.
- **F6** (critical, segment 293): “가장 큰 구간에서는” limits the finding to the single largest band, whereas “the top sizes” refers to the upper size bands.  
  Proposed fix: 상위 크기 구간에서는 지출된 비트코인 양이 줄어든 것이 회전율 하락의 주된 요인이었습니다.
- **F7** (major, segment 316): “2020–22년의 회전 수준” drops the fact that the bound concerns the peak, not just a rate from that period.  
  Proposed fix: 또한 초대형 코인을 제외했을 때 2020–22년 정점의 회전율이 얼마나 낮아질 수 있는지 그 상한을 제시합니다.
- **F8** (major, segment 319): “가장 작은 코인이 매년 가장 조용했습니다” can suggest quiet prices or low trading activity. The comparison is the annual turnover ranking by coin size; “100 BTC 이상 코인은 … 가장 활발한 구간” also makes the coins themselves the band being ranked.  
  Proposed fix: 2014년부터 2025년까지 매년 가장 작은 코인 구간의 회전율이 가장 낮았습니다. 우리는 몇몇 이례적인 해가 격차의 크기를 좌우하는지는 검정하지 않았습니다. 100 BTC 이상인 코인 구간의 회전율은 12년 중 8개 연도에 가장 높았고, 어느 해에도 3위 아래로 내려가지 않았습니다.
- **F9** (major, segment 322): In standalone alt text, “지출된 비트코인 양” and “연간 지출량” can make the heatmap sound like it measures purchases rather than coin movement.  
  Proposed fix: 비트코인 코인의 크기 구간별로 지출된(옮겨진) 비트코인 양이 연간 보유량 대비 몇 배였는지를 색의 진하기로 보여 주는 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계 시점까지의 수치를, 열은 코인 크기 구간을 나타냅니다. 보유량 대비 이동한 양이 많을수록 색이 진합니다. 가장 큰 코인(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에 이동한 양이 보유량의 106.8배로 정점에 이르렀습니다.
- **F10** (major, segment 332): In standalone alt text, “지출된 비트코인 양” and “연간 지출량” can make the heatmap sound like it measures purchases rather than coin movement.  
  Proposed fix: 비트코인 코인의 크기 구간별로 지출된(옮겨진) 비트코인 양이 연간 보유량 대비 몇 배였는지를 색의 진하기로 보여 주는 표입니다. 행은 2014년부터 2025년까지 각 연도와 2026년 집계 시점까지의 수치를, 열은 코인 크기 구간을 나타냅니다. 보유량 대비 이동한 양이 많을수록 색이 진합니다. 가장 큰 코인(100 비트코인 이상)의 칸이 대부분의 해에 가장 진했고, 2022년에 이동한 양이 보유량의 106.8배로 정점에 이르렀습니다.
- **F11** (critical, segment 423): “비슷합니다” states similarity outright, while “looks like” signals a descriptive resemblance. That distinction matters because the check did not test equivalence.  
  Proposed fix: <b>2026년 수치는 2020–22년이 아니라 2023–25년 수치와 비슷해 보입니다.</b>
- **F12** (major, segment 423): “연간 비율” and “연간 지출률” make it unclear whether the threshold and the untested equivalence refer to the same stock-normalized turnover rate plotted in the chart.  
  Proposed fix: 사전에 정한 점검은 12월 8일까지의 연간 환산 회전율이 2020–22년 수준의 절반 이하인지 보는 것이었습니다(그 수준의 0.24배였습니다). 2023–25년 회전율과 동등한지, 또는 짧은 기간에 지출이 급증했는지는 검정하지 않았습니다.
- **F13** (major, segment 429): “2020–22년의 회전 수준” drops the fact that the bound concerns the peak, not just a rate from that period.  
  Proposed fix: 또한 초대형 코인을 제외했을 때 2020–22년 정점의 회전율이 얼마나 낮아질 수 있는지 그 상한을 제시합니다.
- **F14** (major, segment 449): “실행 당시 그대로 동결해 둔” can be read as dating the freeze to the time of execution. The English says the frozen output matches exactly what the run wrote, not when it was frozen.  
  Proposed fix: 실행에서 기록한 그대로 동결해 둔 기간 검정 결과, 그리고 별도 파일로 제공하는 해당 검정의 H3 라벨 정정 기록(재실행이 아님).
- **F11@r1@r2** (major, segment 63): The explanatory link “why a transaction is not always a payment” remains in English, while its Korean wording sits outside the link. Korean readers do not get the same usable link text.  
  Proposed fix: Replace the parenthetical link with (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">트랜잭션이 항상 지불인 것은 아닌 이유</a>).

## Could not verify

- Page-wide first-use glosses for 코인, 지출되다, sats, and 코인베이스 cannot be verified from the selected segments.
