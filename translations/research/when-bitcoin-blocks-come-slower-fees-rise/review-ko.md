# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `7e50085d943e020a631fed3a974585a6bd7d22b465279b5d2746caa887080a8a`; 32438 tokens in, 10889 out; about $0.09.

## Verdict

Only after the fixes below. The Korean text turns some period-specific findings into general claims, leaves the meaning of a 10% slowdown unclear in chart text, and obscures several distinctions that matter for interpreting the results.

## Findings

- **F1** (major, segment 2): “블록 포화와 마이닝 풀 집중도: 미해결” leaves standalone readers to guess what was unresolved. The open question was whether either factor changed the fee-rate response.  
  Proposed fix: 블록이 얼마나 꽉 찼는지나 채굴이 소수의 마이닝 풀에 얼마나 집중됐는지에 따라 수수료율 반응이 달라졌는지는 결론이 나지 않았습니다.
- **F2** (critical, segment 11): “블록이 느리면 수수료가 높다” states a general rule rather than the observed association summarized in the bullet.  
  Proposed fix: <b>블록 생성이 느렸을 때 수수료가 더 높았습니다:</b>
- **F3** (critical, segment 32): “블록이 느리면 수수료가 높다” turns the chart’s historical comparison into a general rule and leaves unclear what about a block is slow.  
  Proposed fix: 블록 생성이 느렸을 때 수수료가 더 높았습니다
- **F4** (major, segment 34): “오른쪽일수록 적고(느리고)” can be read as a comparison of absolute daily counts rather than changes between periods. “점들은 오른쪽 위로 기웁니다” describes individual dots as tilting rather than describing the pattern they form.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 2016년부터 2024년까지 연속된 난이도 기간 241쌍을 나타낸 산점도입니다. 가로축은 하루 블록 수의 변화로, 블록 수가 줄어 생성 속도가 느려진 쪽이 오른쪽입니다. 세로축은 수수료율 중앙값의 변화로, 상승한 쪽이 위쪽입니다. 점들은 대체로 왼쪽 아래에서 오른쪽 위로 분포합니다. 블록 생성이 느려졌을 때 수수료율 중앙값은 올랐습니다.
- **F5** (major, segment 36): “더 빠른 블록” labels the blocks themselves as faster. The axis refers to the pace at which blocks were produced.  
  Proposed fix: ← 블록 생성이 더 빠름
- **F6** (major, segment 37): “더 느린 블록” labels the blocks themselves as slower rather than describing the pace of block production.  
  Proposed fix: 블록 생성이 더 느림 →
- **F7** (major, segment 40): “오른쪽일수록 적고(느리고)” can be read as a comparison of absolute daily counts rather than changes between periods. “점들은 오른쪽 위로 기웁니다” describes individual dots as tilting rather than describing the pattern they form.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 2016년부터 2024년까지 연속된 난이도 기간 241쌍을 나타낸 산점도입니다. 가로축은 하루 블록 수의 변화로, 블록 수가 줄어 생성 속도가 느려진 쪽이 오른쪽입니다. 세로축은 수수료율 중앙값의 변화로, 상승한 쪽이 위쪽입니다. 점들은 대체로 왼쪽 아래에서 오른쪽 위로 분포합니다. 블록 생성이 느려졌을 때 수수료율 중앙값은 올랐습니다.
- **F8** (major, segment 42): “더 빠른 블록” labels the blocks themselves as faster. The axis refers to the pace at which blocks were produced.  
  Proposed fix: ← 블록 생성이 더 빠름
- **F9** (major, segment 43): “더 느린 블록” labels the blocks themselves as slower rather than describing the pace of block production.  
  Proposed fix: 블록 생성이 더 느림 →
- **F10** (major, segment 52): “싼 쪽이 가장 많이 올랐습니다” leaves a standalone reader to infer what rose. The chart compares increases in fee rates across market segments.  
  Proposed fix: 수수료율이 낮은 구간에서 상승률이 가장 컸습니다
- **F11** (critical, segment 53): “블록이 10% 느렸을 때” does not identify the base for the 10%. The study means 10% fewer blocks per day, not 10% longer between blocks.  
  Proposed fix: 2016–2024년, 하루 블록 수가 10% 적었을 때 수수료 시장의 세 지점에서 수수료율이 얼마나 높았는지
- **F12** (critical, segment 54): “블록이 10% 느렸을 때” leaves the percentage base unclear. “가장 싼 십분의 일” and “가장 비싼 십분의 일” also leave a standalone reader to guess what is divided into tenths: the groups are defined by block space, not transaction counts.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 하루 블록 수가 10% 적었을 때 수수료율이 얼마나 높았는지를 95% 구간과 함께 나타낸 점 그래프입니다. 블록 공간 중 수수료율이 가장 낮은 십분의 일은 +79%(46%~104%), 중앙값은 +36%(21%~46%), 수수료율이 가장 높은 십분의 일은 +16%(8%~24%)입니다.
- **F13** (critical, segment 58): “블록이 10% 느렸을 때” leaves the percentage base unclear. “가장 싼 십분의 일” and “가장 비싼 십분의 일” also leave a standalone reader to guess what is divided into tenths: the groups are defined by block space, not transaction counts.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 하루 블록 수가 10% 적었을 때 수수료율이 얼마나 높았는지를 95% 구간과 함께 나타낸 점 그래프입니다. 블록 공간 중 수수료율이 가장 낮은 십분의 일은 +79%(46%~104%), 중앙값은 +36%(21%~46%), 수수료율이 가장 높은 십분의 일은 +16%(8%~24%)입니다.
- **F14** (critical, segment 68): “그것들을 모두 하나로 세는 방식” can mean counting all unlabelled blocks as one block. The blocks are still counted individually; what changes is which miner they are assigned to.  
  Proposed fix: 한 방식에서는 표시가 없는 블록을 각각 다른 채굴자가 찾은 것으로 보았고, 다른 방식에서는 그런 블록을 모두 같은 채굴자가 찾은 것으로 보았습니다.
- **F15** (major, segment 71): “95% 구간 점 차트와 … 음영 구간” does not clearly identify what the dots estimate. “어느 구간도 자기 질문에 답을 내지 못합니다” is a literal rendering that obscures which questions remain open.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 블록이 더 꽉 찬 경우와 채굴 집중도를 낮게 또는 높게 잡은 경우에 수수료 반응이 평소보다 얼마나 달라졌는지를 비율로 표시한 점 그래프입니다. 각 추정치의 95% 구간과 -25%에서 +25%까지의 음영 구간을 보여 줍니다. 이 추정 구간들로는 블록이 얼마나 꽉 찼는지나 채굴 집중도에 따라 수수료 반응이 달라졌는지 어느 쪽도 결론 내릴 수 없습니다.
- **F16** (major, segment 77): “95% 구간 점 차트와 … 음영 구간” does not clearly identify what the dots estimate. “어느 구간도 자기 질문에 답을 내지 못합니다” is a literal rendering that obscures which questions remain open.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 블록이 더 꽉 찬 경우와 채굴 집중도를 낮게 또는 높게 잡은 경우에 수수료 반응이 평소보다 얼마나 달라졌는지를 비율로 표시한 점 그래프입니다. 각 추정치의 95% 구간과 -25%에서 +25%까지의 음영 구간을 보여 줍니다. 이 추정 구간들로는 블록이 얼마나 꽉 찼는지나 채굴 집중도에 따라 수수료 반응이 달라졌는지 어느 쪽도 결론 내릴 수 없습니다.
- **F17** (critical, segment 87): “수수료 중앙값이 … 뚜렷하게 반응하지 않았습니다” can read as a finding that the median fee did not respond. The English says that no clear response was observed.  
  Proposed fix: 가격이 이 하한에 머물렀던 이 기간에는 블록 생성 속도 변화에 대한 수수료 중앙값의 뚜렷한 반응이 관찰되지 않았습니다(기간 26쌍, 블록 생성 속도 1% 변화당 약 0%의 반응).
- **F18** (major, segment 92): “유일한 검정은 2027년의 기간들에서 나옵니다” makes it sound as if the test comes out of the periods. The periods supply the data for a future test.  
  Proposed fix: 아직 아무도 본 적 없는 데이터로 하는 검정은 2027년 난이도 기간의 데이터를 사용하는 검정뿐이며, 앞으로 실시할 예정입니다.
- **F19** (critical, segment 95): In “수수료가 오르고, … 영향을 받을 수 있습니다,” the possibility marker can apply only to which transactions are affected, making the fee increase sound definite. Both effects are hypothetical in the English.  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간 공급을 제한하면 수수료가 오를 수 있고, 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 수 있습니다.
- **F20** (critical, segment 107): “특히 그랬습니다” says that the pattern was especially apparent for the cheapest transactions but drops the explicit finding that their response was the strongest.  
  Proposed fix: 조사한 기간에는 블록 생성 속도가 느린 상태가 이어졌을 때 수수료율이 더 높았으며, 수수료율이 가장 낮은 트랜잭션에서 그 차이가 가장 컸습니다.
- **F21** (major, segment 127): “돈을 발견 하나씩 이해합니다” is malformed and can be misread as “find money.” Each finding is a step toward understanding money through Bitcoin.  
  Proposed fix: 비트코인에서 얻은 발견을 하나씩 살펴보며 돈을 이해합니다.
- **F22** (major, segment 134): “하한 +44% … 상한 +28%” can look like lower and upper limits of one effect estimate. These are estimates from two different ways of assigning blocks when measuring concentration.  
  Proposed fix: H3 HHI 사분위 범위에 걸친 집중도 상호작용, |기울기| 대비 비율: 집중도 하한 시나리오 +44%(-13%~+148%), 미해결; 집중도 상한 시나리오 +28%(+12%~+199%), 반대 방향; 전체적으로 <b>미해결</b>.
- **F23** (major, segment 139): “한 해 기간을 실행할 수 없습니다” makes the time window rather than the test the thing being run, obscuring what the frozen script cannot do.  
  Proposed fix: 동결된 스크립트는 수정하지 않으면 한 해치 데이터를 대상으로 검정을 실행할 수 없습니다.
- **F24** (major, segment 142): “확정된 블록에 포함되는 수수료가 낮은 트랜잭션” can attach “included in confirmed blocks” to the fees. The mechanism is that low-fee transactions drop out of the included set, even without changes in bids.  
  Proposed fix: 아무도 입찰가를 바꾸지 않아도 수수료가 낮은 트랜잭션이 확정된 블록에 덜 포함되면 블록의 p10이 오를 수 있으므로, 입찰과 선별 모두 가능한 메커니즘입니다.
- **F25** (critical, segment 149): “하루 블록 수가 로그 포인트로 한 단위 움직일 때” leaves the direction of the change unspecified. The signed coefficient is relative to a one-log-point increase in blocks per day.  
  Proposed fix: 2016–2024년에는 가격 수익률을 통제했을 때, 연속된 난이도 기간 사이에 하루 블록 수가 한 로그 포인트 증가할 때마다 블록 수수료율 중앙값의 변화는 -2.89 로그 포인트였습니다(-3.62~-1.82).
- **F26** (critical, segment 151): “중앙값 기울기” can mean the median of several slopes. The reference is the slope estimated for the median fee rate.  
  Proposed fix: 꽉 찬 블록의 비율이 높은 기간의 기울기에서 그 비율이 낮은 기간의 기울기를 뺀 값을 수수료율 중앙값에 대해 추정한 기울기 대비 비율로 나타내면 -49%(-144%~+14%)입니다.
- **F27** (major, segment 152): “하한 +44% … 상한 +28%” can be mistaken for the limits of one effect. The labels refer to the two concentration assignment scenarios, each of which has its own estimate and interval.  
  Proposed fix: 집중도의 사분위 범위에 걸친 기울기 변화를 기울기에 대한 비율로 나타내면, 집중도 하한 시나리오에서는 +44%(-13%~+148%), 집중도 상한 시나리오에서는 +28%(+12%~+199%, 블록 공간 공급 제한 가설의 예측과 반대 방향)입니다. 사전에 정한 규칙에 따르면 전체적으로 미해결입니다.

## Could not verify

- Segment 90: The English does not explicitly name the two variables meant by “both.” The Korean preserves that ambiguity.
- Segment 166: The excerpt does not establish whether the overall “not supported” rule allows one scenario to be opposite and the other to show no material interaction, or requires both scenarios to receive the same classification. The Korean takes the former reading.
