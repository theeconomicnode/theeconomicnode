# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `81b0118d7fc98a8eca97069343b6a5723b9e3f1bc8d5206ade7454a678973b33`; 19832 tokens in, 9288 out; about $0.13.

Segments reviewed this round: [1, 2, 4, 16, 23, 51, 52, 66, 82, 87, 88, 116, 130, 136, 139, 141, 142, 153, 158, 164, 165, 173, 191, 197, 218, 219, 220, 225, 237, 254, 257, 271, 273, 274, 275, 276, 315] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Publish only after the fixes below. The title and description need to preserve the scope and wording of the findings, the chart text must identify the two-week periods being counted, and both passages on miners withholding space must retain withholding as a possible cause rather than a concession.

## Findings

- **F1** (major, segment 1): “비트코인이 느려지면” frames the title as a general if–then question. The English first states that Bitcoin sometimes ran slow, then asks what happened to fees on those occasions.  
  Proposed fix: 비트코인이 느려질 때가 있었습니다. 그때 수수료도 올랐을까요?
- **F2** (major, segment 2): “블록이 뜸하게 나올 때 공간당 수수료는” drops Bitcoin, leaves “블록” unexplained, and does not clearly identify the denominator as one unit of block space. The description is less intelligible on its own than the English.  
  Proposed fix: 2016–2024년 비트코인에서는 트랜잭션 묶음인 블록이 더 뜸하게 나올 때 블록 공간 한 단위당 수수료가 올랐고, 더 자주 나올 때는 내렸습니다.
- **F3** (critical, segment 2): “가장 싼 공간에서 폭이 컸습니다” says the change was large for the cheapest space, not that it was largest there.  
  Proposed fix: 수수료가 가장 낮은 공간에서 오르내린 폭이 가장 컸습니다.
- **F4** (major, segment 4): “평소보다” introduces a comparison with the usual pace. The English says only that Bitcoin sometimes ran slow; it does not say that those occasions were identified by comparison with a usual rate.  
  Proposed fix: 비트코인의 트랜잭션 묶음이 뜸하게 나올 때가 있었습니다. 그때 수수료도 올랐을까요?
- **F5** (critical, segment 51): “기간은 124개였으며, 그중 78개” omits that each counted period was two weeks long.  
  Proposed fix: 비트코인에서 하루에 나오는 블록(트랜잭션 묶음) 수가 줄어든 두 주 단위 기간 124개 중 78개에서 대표 수수료가 올랐습니다.
- **F6** (critical, segment 87): “내주지 않아도” means “even if they withhold the space.” The English instead presents withholding space as a possible cause of higher fees and of the cheapest transactions being affected first.  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간의 일부를 트랜잭션에 내주지 않는 것도 수수료를 올리고 수수료율이 가장 낮은 트랜잭션에 먼저 영향을 미칠 수 있습니다.
- **F7** (major, segment 142): “블록 길이 및 블록 포화도 정의를 달리한 분석” can be read as varying the length of Bitcoin blocks. The length being varied is that of the resampling blocks; fullness is a separate variant concerning Bitcoin blocks.  
  Proposed fix: 2,000회의 재표본추출과 재표본추출 블록의 길이 또는 비트코인 블록의 포화도 정의를 달리한 분석을 다시 실행해 점검한 결과, 추정값이 정의되지 않거나 설계행렬의 랭크가 부족한 재표본은 없었습니다.
- **F8** (major, segment 191): “(하한)” and “(상한)” can be mistaken for statistical bounds on the estimates. Each range belongs to a different concentration assignment scenario, not to a true bound.  
  Proposed fix: 집중도 하한 시나리오 -6%~+93%, 집중도 상한 시나리오 +9%~+47%
- **F9** (major, segment 197): “우리의 중앙값 기울기” can be read as the median of several slopes. The comparison uses the slope estimated for the median fee rate, as identified in the results.  
  Proposed fix: 이 연구에서 수수료율 중앙값을 대상으로 추정한 기울기 2.9는 이 범위보다 크지만
- **F10** (critical, segment 275): “내주지 않아도” again makes withholding space a concession rather than the mechanism that could raise fees and affect the cheapest transactions first.  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간의 일부를 트랜잭션에 내주지 않는 것도 수수료를 올리고 수수료율이 가장 낮은 트랜잭션에 먼저 영향을 미칠 수 있습니다.
- **F11** (major, segment 276): “검정은 미해결이었고” makes the test itself sound unfinished. The test was run; it did not settle the question about concentration.  
  Proposed fix: 집중도에 대한 검정으로는 결론을 내리지 못했고,

## Could not verify

- The chart for segment 225 was not supplied, so I could not verify the translation’s added description of the plotted line as solid (“실선”).
