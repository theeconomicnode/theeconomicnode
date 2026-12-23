# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `311ce6137d82324ea0f7a6b6f78c1aee15a55cac6bb893edd5d5513f5152eb5c`; 13574 tokens in, 5645 out; about $0.08.

Segments reviewed this round: [1, 2, 4, 51, 87, 142, 191, 197, 275, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description obscures what was measured and what remained unsettled, and several passages change the measurement basis, the interpretation of a check, or the strength of a claim.

## Findings

- **F1** (critical, segment 2): “가장 낮은 공간” does not say that the space was cheapest in terms of fees. “블록이 뜸하면 … 잦으면” also reads as a general rule about infrequent or frequent blocks rather than a comparison of slower and faster arrivals during the study period.  
  Proposed fix: 2016–2024년 비트코인에서 블록이 더 느리게 나왔을 때는 공간 한 단위당 수수료가 올랐고, 더 빠르게 나왔을 때는 내렸습니다. 오르내린 폭은 수수료가 가장 낮은 블록 공간에서 가장 컸습니다.
- **F2** (major, segment 2): The standalone description drops “transaction batches,” the English explanation of what blocks are.  
  Proposed fix: In the corrected opening, replace “블록이 더 느리게” with “트랜잭션 묶음인 블록이 더 느리게”.
- **F3** (critical, segment 2): “꽉 찬 블록·큰 채굴자 영향은 미확정” can mean that an effect exists but has not been pinned down. The English leaves open whether either factor matters at all.  
  Proposed fix: 블록이 꽉 찬 것이 이 관계에 영향을 미치는지, 대형 채굴자가 영향을 미치는지는 확정되지 않았습니다.
- **F4** (critical, segment 51): “하루에 나오는 … 수가 줄어든” adds a per-day counting basis to the condition that defines the 124 periods. The English says only that Bitcoin ran more slowly in those periods.  
  Proposed fix: 비트코인에서 블록(트랜잭션 묶음)이 더 느리게 나온 두 주 단위 기간 124개 중 78개에서 대표 수수료가 올랐습니다.
- **F5** (major, segment 87): “수수료율이 가장 낮은 트랜잭션에 먼저 영향을 미칠” makes the effect neutral and specifies a fee-rate ranking. The English says those transactions could be adversely affected first and calls them only “the cheapest transactions.”  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간의 일부를 트랜잭션에 내주지 않는 것도 수수료를 올리고, 가장 저렴한 트랜잭션에 먼저 불리한 영향을 줄 수 있습니다.
- **F6** (major, segment 142): “비트코인 블록의 포화도 정의를 달리한” says the audit reran analyses that changed the definition of fullness. “Fullness variants” does not specify that the definition was what changed.  
  Proposed fix: 2,000회의 재표본추출(그리고 재표본추출 블록 길이와 비트코인 블록 포화도에 관한 대안 분석)을 다시 실행해 점검한 결과,
- **F7** (critical, segment 191): “집중도 하한 시나리오” and “집중도 상한 시나리오” recast the bounds associated with the two intervals as hypothetical scenarios. The English labels them as bounds, not scenarios.  
  Proposed fix: 집중도 하한에 대한 구간 -6%~+93%, 집중도 상한에 대한 구간 +9%~+47%
- **F8** (major, segment 197): “블록 속도 하락” can mean that individual blocks took longer to process, rather than that blocks arrived less frequently. “탄력성을 … 두었습니다” also makes the elasticity sound like an assumed input rather than an estimate from the two episodes.  
  Proposed fix: <a href="https://ethresear.ch/t/estimating-cryptocurrency-transaction-demand-elasticity-from-natural-experiments/2330">Buterin (2018)</a>은 2017년 8월과 11월에 블록이 나오는 빈도가 낮아진 것을 자연 실험으로 삼아, 이 두 짧은 시기를 바탕으로 비트코인의 트랜잭션 수요 탄력성을 약 0.4–0.7로 추정했습니다.
- **F9** (major, segment 197): “그 검정은 미해결이었습니다” can imply that the test itself was unfinished. The English says the test was run but its result was unresolved.  
  Proposed fix: 그 검정의 결과는 미해결이었습니다.
- **F10** (major, segment 275): “수수료율이 가장 낮은 트랜잭션에 먼저 영향을 미칠” makes the effect neutral and specifies a fee-rate ranking. The English says the cheapest transactions could be adversely affected first.  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간의 일부를 트랜잭션에 내주지 않는 것도 수수료를 올리고, 가장 저렴한 트랜잭션에 먼저 불리한 영향을 줄 수 있습니다.
- **F11** (critical, segment 276): “여전히 알 수 없습니다” states an inability to determine the answer. The English identifies what remains an open research question.  
  Proposed fix: 따라서 블록 공간을 제한한 채굴자가 있었는지, 있었다면 왜 그랬는지는 여전히 열린 질문입니다.

## Could not verify

- The excerpts do not establish whether “cheapest transactions” in segments 87 and 275 are ranked by total fee or by fee rate.
- The excerpts do not specify what differs among the fullness variants in segment 142.
