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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The most consequential changes concern what was measured, what the study could not determine, and how the related studies are cited.

- **F12** (critical, segment 2): “꽉 찬 블록·큰 마이닝 풀의 영향은 미확정” leaves it unclear whether the existence or the size of an effect was unsettled. The English explicitly leaves open whether either factor mattered at all. “마이닝 풀” also introduces jargon into a standalone description where the English uses plain words.  
  Proposed fix: 꽉 찬 블록이나 대규모 채굴자 집단이 영향을 미쳤는지는 확정되지 않았습니다.
- **F13** (major, segment 23): “가운데(중앙값) 수수료” adds a statistical label to a standalone chart title that describes the middle of the fee range in plain language.  
  Proposed fix: 하루 트랜잭션 묶음 수가 10% 적었을 때 비트코인의 중간 수준 수수료는 약 36% 더 높았습니다
- **F14** (major, segment 35): “가장 싼 십분의 일과 가장 비싼 십분의 일을 가르는” can be read as one boundary separating the two ends from each other. The English describes two cutoffs, each separating one end from the rest.  
  Proposed fix: 싼 쪽과 비싼 쪽은 각각 블록 공간에서 수수료율이 가장 낮은 십분의 일과 가장 높은 십분의 일을 나머지와 구분하는 경계 수수료율입니다.
- **F15** (major, segment 38): “추정 수수료율 상승” can be read as a rise in an estimated fee rate. It is the size of the rise that was estimated.  
  Proposed fix: 하루 블록 수가 10% 적었을 때 수수료율이 얼마나 올랐는지에 대한 추정치, 2016–2024년
- **F16** (major, segment 87): “채굴자가 블록 공간의 일부를 트랜잭션에 내주지 않는 것” assigns the withholding to miners in a list where the English names only possible mechanisms, without specifying who withheld space. The following sentence is where the English introduces miners or pools.  
  Proposed fix: 입찰, 블록에 넣을 트랜잭션의 선별, 블록 공간의 일부를 트랜잭션에 내주지 않는 일은 모두 가능한 메커니즘이지만, 어느 것도 관찰되지 않았습니다.
- **F17** (critical, segment 119): “늦출 수 있었습니다” presents the ability as an established fact about the past. The cited title raises the possibility of a coordinated slowdown and then asks whether it happened.  
  Proposed fix: <b>이 연구를 바탕으로 한 연구:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [비트코인 채굴자들이 함께 블록이 나오는 속도를 늦출 수 있습니다. 실제로 그랬을까요?].
- **F18** (critical, segment 120): “가치보다 훨씬 많은 수수료를 떠안는다” reads as a claim that the fees exceed the coins’ value, rather than that their share of fees exceeds their share of value. It also makes the coins bear the fees and replaces the required English title instead of appending the Korean title in brackets.  
  Proposed fix: <b>이 연구가 맥락을 더해 주는 글:</b> <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [비트코인에서 작은 코인에 해당하는 수수료 비중은 가치 비중보다 훨씬 큽니다].
- **F19** (critical, segment 124): The Korean citation title omits “2014–25” and renders “were spent more” as “더 많이 지출되었지만,” which can mean a greater amount was spent rather than that the coins moved more often.  
  Proposed fix: [2014–25년 비트코인에서 큰 코인이 더 자주 지출되었지만 최근에는 그 차이가 줄었습니다]
- **F20** (critical, segment 125): “코인의 나이” and “0.01 BTC 미만의 코인” replace transaction outputs with coins, changing both the population and what is adjusted for. “사용되었을까요” also loses the specific on-chain meaning of “spent.”  
  Proposed fix: 트랜잭션 출력의 나이를 감안하면, 0.01 BTC 미만의 출력은 수수료율이 가장 낮았던 두 주 기간에 더 자주 지출되었을까요? <span class="muted">관련 연구: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 많이 지출될까요, 더 적게 지출될까요?].</span>
- **F21** (major, segment 133): “짧은 이메일을 보냅니다” does not explicitly preserve the promise of one email each Monday.  
  Proposed fix: 매주 월요일, 그 주의 새로운 비트코인 연구를 담은 짧은 이메일 한 통을 보냅니다.
- **F22** (major, segment 143): “979,892까지의 블록” leaves the number open to being read as a block count rather than the final block height.  
  Proposed fix: 블록 높이 979,892(2026년 12월)까지의 모든 완전한 난이도 기간
- **F23** (major, segment 230): “하루 144개의 일정한 블록” makes “steady” describe individual blocks rather than the daily pace. The next sentence says the two-week periods themselves moved up and down, without naming what the line measures.  
  Proposed fix: 비트코인의 규칙은 블록(트랜잭션 묶음)이 하루 144개꼴로 꾸준히 나오도록 하는 것을 목표로 합니다. 선은 2016년부터 2024년까지 실제 두 주 기간별로 하루 블록 수가 그 목표를 크게 웃돌거나 밑돌았음을 보여 줍니다.
- **F24** (major, segment 232): “하루 144개의 일정한 블록” makes “steady” describe individual blocks rather than the daily pace. The next sentence says the two-week periods themselves moved up and down, without naming what the line measures.  
  Proposed fix: 비트코인의 규칙은 블록(트랜잭션 묶음)이 하루 144개꼴로 꾸준히 나오도록 하는 것을 목표로 합니다. 선은 2016년부터 2024년까지 실제 두 주 기간별로 하루 블록 수가 그 목표를 크게 웃돌거나 밑돌았음을 보여 줍니다.
- **F25** (critical, segment 239): “블록이 빠르게 나왔을 때” and “블록이 느릴 때” turn the relative comparisons “faster” and “slower” into absolute descriptions. The comparison is with the preceding period, not with a fixed definition of fast or slow.  
  Proposed fix: 블록이 직전 기간보다 더 빠르게 나왔을 때는 수수료가 내리는 경향이 있었습니다. … 2016년부터 2024년까지 한 해씩 따로 제외해 보아도, 블록이 직전 기간보다 더 느리게 나온 때에는 수수료율이 여전히 더 높았습니다.
- **F26** (major, segment 249): “큰 마이닝 풀의 비중” does not say what the share is of, so a standalone reader could take it to mean the proportion of pools that were large. The chart concerns the share of blocks made by large mining groups. “마이닝 풀” also replaces the English title’s plain wording with specialist jargon.  
  Proposed fix: 블록이 더 꽉 찼거나 대규모 채굴자 집단이 만든 블록의 비중이 더 컸을 때 비트코인 수수료가 더 많이 올랐는지는 분명하지 않았습니다
- **F27** (major, segment 251): “비트코인이 느리게 움직였을 때” can suggest slow movement of the currency or its price, not a slower pace of block production. The standalone alt text also replaces the plain “mining groups” with “마이닝 풀.”  
  Proposed fix: 점과 함께 데이터가 뒷받침하는 불확실성의 범위를 표시했습니다(2016–2024년). 비트코인의 블록(트랜잭션 묶음)이 뜸하게 나왔을 때, 블록이 더 꽉 찼거나 몇몇 대규모 채굴자 집단이 만든 블록의 비중이 더 컸다고 해서 수수료가 더 많이 올랐는지는 분명하지 않았습니다.
- **F28** (major, segment 257): “비트코인이 느리게 움직였을 때” can suggest slow movement of the currency or its price, not a slower pace of block production. The standalone alt text also replaces the plain “mining groups” with “마이닝 풀.”  
  Proposed fix: 점과 함께 데이터가 뒷받침하는 불확실성의 범위를 표시했습니다(2016–2024년). 비트코인의 블록(트랜잭션 묶음)이 뜸하게 나왔을 때, 블록이 더 꽉 찼거나 몇몇 대규모 채굴자 집단이 만든 블록의 비중이 더 컸다고 해서 수수료가 더 많이 올랐는지는 분명하지 않았습니다.
- **F29** (major, segment 283): “채굴자가 블록 공간의 일부를 트랜잭션에 내주지 않는 것” names miners as the actors in a list where the English specifies no actor and none of the possible mechanisms was observed.  
  Proposed fix: 입찰, 블록에 넣을 트랜잭션의 선별, 블록 공간의 일부를 트랜잭션에 내주지 않는 일은 모두 가능한 메커니즘이지만, 어느 것도 관찰되지 않았습니다.

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 125 loses the cited study’s date range in Korean and leaves unclear what makes a coin small or large.

- **F30** (major, segment 125): In the standalone question, “가장 작은 코인” can read as the smallest cryptocurrency rather than a separate piece of bitcoin with the smallest amount.  
  Proposed fix: 비트코인에서 금액이 가장 작은 코인은 수수료율이 더 낮은 기간에 더 자주 옮겨질까요?
- **F31** (critical, segment 125): The English citation changes “2014–25” to “2014~25” instead of preserving the exact title. The Korean title replaces the date range with “이 기간,” which can point back to the low-fee periods in the preceding question, and “더 많이 지출” can suggest a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: <span class="muted">관련 연구: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25년에는 비트코인에서 금액이 큰 코인이 더 자주 지출되었지만, 최근에는 그 차이가 줄었습니다].</span>
