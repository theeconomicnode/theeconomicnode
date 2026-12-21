# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ca0215fd3f5e2581a0d3318d4a98bf04fe9b7dbdfe4e7cb98cb57f1ba7b5f5a6`; 40873 tokens in, 12263 out; about $0.10.

## Verdict

Only after the fixes below. The translation misstates the comparison behind the 10% slowdown, leaves two percentage increases unclear, and makes some unresolved results sound more conclusive than the English does. Several standalone texts also need to identify their subject or comparison more clearly.

## Findings

- **F1** (major, segment 1): “비트코인 블록이 느리게 나올 때” puts the slowdown inside the question and drops the opening statement that Bitcoin did sometimes run slow.  
  Proposed fix: 비트코인은 블록을 느리게 만들 때가 있었습니다. 그럴 때 수수료도 올랐을까요?
- **F2** (major, segment 2): “느릴 때 … 빠를 때” leaves the comparison unclear, and “블록 포화와 풀 집중도의 영향은 미해결입니다” uses unexplained labels and does not say what those factors might change.  
  Proposed fix: 2016년부터 2024년까지 비트코인 블록이 직전 기간보다 더 느리게 나왔을 때 수수료율은 올랐고, 더 빠르게 나왔을 때는 내렸습니다. 수수료율이 낮은 구간에서 변화가 가장 컸습니다. 블록이 얼마나 차 있었는지, 소수의 채굴자 집단이 블록 생산을 얼마나 많이 맡았는지에 따라 이 관계가 달라졌는지는 확정되지 않았습니다.
- **F3** (major, segment 4): “비트코인 블록이 느리게 나올 때” drops the separate opening statement that Bitcoin did sometimes run slow.  
  Proposed fix: 비트코인은 블록을 느리게 만들 때가 있었습니다. 그럴 때 수수료도 올랐을까요?
- **F4** (major, segment 7): “들어가기 위한 시세” does not tell a Korean reader what gets in or what price is being measured. It can still sound like a reference to the ferry.  
  Proposed fix: 그래서 간단한 질문을 던졌습니다. 블록이 더 느리게 나왔을 때, 트랜잭션을 블록에 넣기 위해 제시하는 수수료율은 어떻게 달라졌을까요?
- **F5** (major, segment 10): “수수료 시장에서 싼 쪽이 가장 많이 올랐습니다” does not clearly identify what rose in this standalone finding. The comparison is between increases in fee rates at different parts of the market.  
  Proposed fix: <b>2016년부터 2024년까지 비트코인이 하루에 만든 블록 수가 더 적었던 기간에는 수수료율이 더 높았고, 수수료율이 낮은 구간에서 상승률이 가장 높았습니다.</b>
- **F6** (critical, segment 13): “직전 두 주에 블록 10개를 만들었던 … 다음 두 주에 9개를 만든” makes 10 and 9 literal two-week totals. The English gives a ratio: 9 blocks for every 10 produced in the preceding period.  
  Proposed fix: 앞선 두 주에 만든 블록 10개당 다음 두 주에는 9개를 만든 경우를 떠올려 보십시오. 이것이 블록이 10% 더 느리게 나왔다는 뜻입니다.
- **F7** (critical, segment 14): “가장 비싼 십분의 일은 약 16%였습니다” can be read as saying the fee rate itself was 16%, rather than about 16% higher. The standalone lead “가장 싼 쪽” also omits the measured quantity, fee rates.  
  Proposed fix: <b>수수료율이 가장 낮은 구간에서 상승률이 가장 높았습니다.</b> 2016년부터 2024년까지 블록이 10% 더 느리게 나왔을 때, 각 블록 공간에서 가장 싼 십분의 일에 해당하는 수수료율은 약 79% 더 높았습니다. 가장 비싼 십분의 일에 해당하는 수수료율은 약 16% 더 높았습니다.
- **F8** (major, segment 23): “팽팽한 시장” suggests a tense or evenly balanced contest rather than a market with very little room to expand supply.  
  Proposed fix: 이는 공급에 여유가 적은 시장의 한 사례를 보여 줄 뿐, 다른 시장에도 적용되는 법칙은 아닙니다.
- **F9** (critical, segment 49): “비싼 쪽은 약 16%였습니다” leaves 16% open to being read as a fee rate, rather than the increase relative to the comparison period.  
  Proposed fix: 블록이 10% 더 느리게 나왔을 때, 수수료율이 낮은 쪽에서는 약 79% 더 높았고, 높은 쪽에서는 약 16% 더 높았습니다.
- **F10** (major, segment 54): “점들은 오른쪽 위로 기웁니다” describes the individual dots as tilting rather than describing the upward pattern of the plotted points.  
  Proposed fix: 점들의 분포는 오른쪽으로 갈수록 위로 향합니다. 하루 블록 수가 줄어든 기간에는 대표 수수료율이 더 높았습니다.
- **F11** (major, segment 69): “점들은 오른쪽 위로 기웁니다” describes the individual dots as tilting rather than describing the upward pattern of the plotted points.  
  Proposed fix: 점들의 분포는 오른쪽으로 갈수록 위로 향합니다. 하루 블록 수가 줄어든 기간에는 대표 수수료율이 더 높았습니다.
- **F12** (major, segment 83): “점들은 오른쪽 위로 기웁니다” obscures the pattern of the point cloud, and “하루 블록 수가 10% 적을 때 약 36% 더 높습니다” states the historical estimate as a present-tense rule.  
  Proposed fix: <b>읽는 법:</b> 점들의 분포는 오른쪽으로 갈수록 위로 향합니다. 하루 블록 수가 줄어든 기간에는 대표 수수료율이 대체로 더 높았습니다. 점 하나는 2주간의 한 기간을 바로 앞 기간과 비교한 것입니다. 주황색 선은 가격 변동을 감안한 평균적인 패턴을 보여 줍니다. 분석한 기간에는 하루 블록 수가 직전 기간보다 10% 적었을 때 대표 수수료율이 약 36% 더 높았습니다.
- **F13** (critical, segment 89): “어떤 채굴자든 … 그리고 왜 그랬는지” makes the question about whether any miner restricted space sound as though restriction already occurred and only the reason remains to be explained.  
  Proposed fix: 따라서 아직 남은 질문은 블록 공간 공급을 제한한 채굴자가 있었는지, 있었다면 왜 그랬는지입니다.
- **F14** (critical, segment 96): “공간 한 단위당 제시한 금액” leaves the measured amount unspecified in a key limitation. It is the fee offered, not the amount transferred in the transaction.  
  Proposed fix: 수수료율은 트랜잭션이 블록 공간 한 단위당 제시한 수수료로, 각 블록 안에서 측정합니다.
- **F15** (major, segment 107): “가상 바이트당 sats” is the page’s first use of “sats” but leaves the unit undefined until segment 210.  
  Proposed fix: 트랜잭션이 사용하는 블록 공간 한 단위당 제시하는 수수료로, 가상 바이트당 sats로 나타냅니다. sat 하나는 비트코인 하나의 일억분의 일입니다. 수수료율이 같으면 블록 공간을 더 많이 쓰는 트랜잭션의 총수수료가 더 높습니다.
- **F16** (critical, segment 111): “제한이 수수료를 더 민감하게 만든다는 예측” loses the explicit hypothetical condition and does not say what fees would respond to.  
  Proposed fix: 아닙니다. 그렇지 않다는 것을 보여 주지도 않습니다. 채굴자가 블록 공간을 제한한다면 채굴이 집중되어 있을 때 수수료가 블록 공급 변화에 더 민감하게 반응할 것이라는 예측을 검정했지만, 결론이 나지 않았습니다. 이 연구는 누구의 의도도 측정하지 않습니다.
- **F17** (critical, segment 113): “반응할 여지가 거의 없었을 수 있습니다” preserves “may” but strengthens “little room” to “almost no room.”  
  Proposed fix: 시장의 중간 구간에서 수수료는 대부분 하한에 머물렀으며, 그 수준에서는 공급 변화에 반응할 여지가 작았을 수 있습니다.
- **F18** (major, segment 131): The first use of “coinbase” is unexplained, leaving readers unable to tell what the percentile calculation excludes. “높이 979,892” also omits the glossary term “블록 높이.”  
  Proposed fix: 블록 높이 979,892까지 모든 블록의 블록별 통계(getblockstats 수수료율 백분위수: Bitcoin Core는 채굴 보상을 기록하는 블록의 첫 트랜잭션인 coinbase를 제외하고 블록 가중치를 기준으로 계산합니다. 그 밖에 블록 가중치와 coinbase 태그를 사용합니다)를 이용해, 각각 2,016개 블록으로 이루어진 완전한 난이도 기간을 구성합니다.
- **F19** (critical, segment 134): “넘어야 하는” means the effect must exceed the threshold. The English says it must reach the threshold; this matters because some of the decision rules include equality.  
  Proposed fix: “기준”은 효과가 인정되려면 도달해야 하는 크기입니다.
- **F20** (major, segment 143): “순위가 부족한 표본” turns deficient matrix rank into a shortage of rankings. It misstates what the resampling audit checked.  
  Proposed fix: 2,000회 재표본추출을 다시 실행하고 블록 길이와 블록 포화 기준을 바꾼 경우도 점검한 결과, 추정치를 정의할 수 없거나 설계행렬의 랭크가 부족한 재표본은 없었습니다. 따라서 프로토콜의 정의되지 않은 재표본에 대한 2.5% 규칙은 발동하지 않았고, 바뀐 판정 유형도 없습니다.
- **F21** (major, segment 146): “체인이 보여 주는 것” introduces “체인” without the required first-use gloss, obscuring what record the observations count.  
  Proposed fix: 관찰은 체인(비트코인 블록체인)에 기록된 것을 셉니다.
- **F22** (major, segment 208): “하루 블록 수는 … 값이며, 어느 블록 탐색기에서든 확인할 수 있습니다” implies that the explorer displays the computed daily rate. The English says it displays the timestamps needed for the calculation.  
  Proposed fix: <b>우리 파일 없이 해 볼 수 있는 점검:</b> 한 기간의 첫 블록과 마지막 블록의 타임스탬프는 어느 블록 탐색기에서든 확인할 수 있습니다. 2,015를 두 타임스탬프 사이의 일수로 나누면 해당 기간의 하루 블록 수가 나옵니다.
- **F23** (major, segment 223): “블록이 빨리 왔을 때” drops the comparison in “when they came faster.” It can be read as a claim about periods with a fast pace rather than periods that sped up relative to the preceding period.  
  Proposed fix: 직전 기간보다 블록이 더 빠르게 나왔을 때는 수수료가 내려가는 경향이 있었습니다.
- **F24** (critical, segment 228): “먼저 영향을 받기 때문입니다” states the effect as a fact and uses it as an explanation. The English presents what would happen in a hypothetical market where miners hold back space.  
  Proposed fix: 채굴자가 블록 공간 공급을 제한하는 시장이라면, 그 경우에도 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 것입니다.
- **F25** (critical, segment 231): “입증하지 못했습니다” and “입증되지 않음” introduce a proof standard where the English says the data did not establish the effect.  
  Proposed fix: 데이터로는 효과가 더 강하다고 결론 내릴 수 없었습니다. 추정치가 너무 불확실해 차이가 전혀 없을 가능성을 배제할 수 없고, “꽉 찬” 블록의 정의를 조금만 바꿔도 추정치의 방향이 뒤집히므로 여기서는 방향을 보고하지 않습니다. <b>확정되지 않음</b>.
- **F26** (critical, segment 232): “반응은 오히려 더 약했습니다” drops “if anything” and reports a weaker response as established, rather than as the direction the estimates point in.  
  Proposed fix: 두 방식 모두에서 추정치는 공간 제한 가설의 예측과 반대 방향이었습니다. 추정치가 가리키는 방향만 보면, 채굴이 더 집중되어 있을 때 반응은 오히려 더 약한 쪽이었습니다.
- **F27** (major, segment 233): “마이닝 집중도” adds an unexplained loanword to a standalone chart title even though the page uses the ordinary Korean word “채굴” for mining.  
  Proposed fix: 블록이 얼마나 차 있었는지, 채굴이 얼마나 집중됐는지에 따라 비트코인 수수료의 반응이 달라졌는지는 확정되지 않았습니다.
- **F28** (major, segment 247): “각 점은 … 얼마나 바뀌는지와 그 범위입니다” makes the dot itself represent both the estimate and its range. The English describes a point estimate shown with its range.  
  Proposed fix: 각 점은 평소보다 수수료 반응의 강도가 얼마나 달라지는지를 나타내며, 점에 딸린 선은 그 추정치의 범위를 보여 줍니다.
- **F29** (major, segment 262): “하한 때문에 평평한 결과가 나왔다는 것” is a literal rendering of “flat result” that can be read as constant fee levels. The caveat concerns the absence of a clear response to the pace of blocks.  
  Proposed fix: 이 결과는 수수료가 블록 생성 속도에 반응할 수 없었다거나, 뚜렷한 반응이 관찰되지 않은 원인이 수수료 하한이었다는 뜻이 아닙니다.
- **F30** (major, segment 264): “점들은 왼쪽 아래에서 오른쪽 위로 기웁니다” makes the dots themselves tilt rather than describing their distribution. “비트코인 가격을 감안한 뒤의 적합된 관계” also obscures what the fitted line shows.  
  Proposed fix: 점들의 분포는 왼쪽 아래에서 오른쪽 위로 향합니다. 블록이 더 느리게 나온 기간에는 수수료가 더 높았습니다. 선은 비트코인 가격을 감안해 추정한 관계를 보여 줍니다.
- **F31** (critical, segment 271): “공간 한 단위당 제시한 금액” leaves the measured amount unspecified in a key limitation. It is the fee offered, not the amount transferred in the transaction.  
  Proposed fix: 수수료율은 트랜잭션이 블록 공간 한 단위당 제시한 수수료로, 각 블록 안에서 측정합니다.
- **F32** (critical, segment 276): “어느 쪽도 입증하지 못했습니다” introduces a proof standard. The English says the final test did not establish either result.  
  Proposed fix: 초기 탐색에서는 블록 포화와 집중도에 관한 두 질문에 답할 수 있을 듯했지만, 최종 검정으로는 어느 쪽도 결론 내릴 수 없었습니다.
- **F33** (major, segment 300): “검정을 다시 만들기” suggests designing or building the test again. This check reran the existing test from the published period table to reproduce its result.  
  Proposed fix: 공개된 기간 표를 사용해 검정 결과 재현

## Could not verify

- Segment 167: “both are opposite or no material interaction” does not unambiguously say how to classify a mixed pair in which one scenario is opposite and the other has no material interaction. The Korean takes the rule to cover that mixed pair; the protocol itself was not supplied.
