# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `057ef988ea25b60e8c10487ea08a6c10f38852b416d8425882a12454bb5955da`; 29980 tokens in, 9023 out; about $0.08.

## Verdict

Only after the fixes below. The Korean translation needs corrections to several statements about what was measured, how numerical results should be read, and which conclusions the study supports.

## Findings

- **F1** (critical, segment 31): “블록이 빨리 왔을 때” says blocks arrived quickly, rather than faster than in the preceding period. The finding concerns a change in pace, not an absolute threshold.  
  Proposed fix: 앞 기간보다 블록 생성 속도가 빨랐을 때는 수수료가 내려가는 경향이 있었습니다.
- **F2** (critical, segment 54): “수수료율 반응의 95% 구간을 나타낸 점 차트” describes the chart as plotting intervals, without identifying -5.5%, -2.9%, and -1.4% as point estimates shown alongside those intervals.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 하루 블록 수가 1% 늘 때의 수수료율 변화 추정치를 점으로 표시하고 95% 구간을 함께 나타낸 차트입니다. 추정치는 가장 싼 십분의 일에서 -5.5%, 중앙값에서 -2.9%, 가장 비싼 십분의 일에서 -1.4%입니다.
- **F3** (critical, segment 58): “수수료율 반응의 95% 구간을 나타낸 점 차트” does not distinguish the three listed point estimates from the 95% intervals that accompany them.  
  Proposed fix: 비트코인 블록 공급과 수수료율: 하루 블록 수가 1% 늘 때의 수수료율 변화 추정치를 점으로 표시하고 95% 구간을 함께 나타낸 차트입니다. 추정치는 가장 싼 십분의 일에서 -5.5%, 중앙값에서 -2.9%, 가장 비싼 십분의 일에서 -1.4%입니다.
- **F4** (major, segment 92): “유일한 검정은 2027년의 기간들에서 나옵니다” makes the test sound as though it is derived from the 2027 periods. The English says those periods will supply the unseen data on which the test is run.  
  Proposed fix: 아무도 본 적 없는 데이터로 실시하는 유일한 검정에는 2027년의 난이도 기간 데이터를 사용합니다.
- **F5** (critical, segment 95): “가격 급변 때의 활동 폭증” intensifies both parts of the example: “price swing” does not require an abrupt move, and “burst of activity” does not imply explosive growth.  
  Proposed fix: 가격이 출렁일 때 활동이 일시적으로 크게 늘어나는 경우처럼, 채굴과 수요를 함께 움직이는 요인도 둘을 이어 줄 수 있습니다.
- **F6** (critical, segment 107): “특히 그랬습니다” means “particularly so,” not “most of all.” It drops the finding that the difference was greatest at the lowest fee rates.  
  Proposed fix: 조사한 기간에는 블록 생성 속도가 느린 상태가 이어질 때 수수료율이 더 높았으며, 수수료율이 가장 낮은 트랜잭션에서 그 차이가 가장 컸습니다.
- **F7** (major, segment 135): “기술 통계로만 제시” can imply that only descriptive statistics were calculated. “Descriptive” limits how the 2025–26 results are presented and used, not the method used to estimate the slope.  
  Proposed fix: 2025–26년(수수료 하한, 별도로 기술만 함, 26쌍): 수수료율 중앙값의 기울기 +0.00.
- **F8** (major, segment 140): “한 해 기간을 실행할 수 없습니다” makes a year sound like something the script executes, or like a limit on its runtime. The limitation is that the unchanged script cannot analyze a one-year data window.  
  Proposed fix: 동결된 스크립트는 수정하지 않고는 1년치 데이터를 대상으로 검정을 실행할 수 없습니다.
- **F9** (critical, segment 150): “하루 블록 수가 로그 포인트로 한 단위 움직일 때” leaves the direction of the input change unstated. A slope of -2.89 is the change per one-log-point increase, not per one-log-point movement in either direction.  
  Proposed fix: 2016–2024년에는 연속한 난이도 기간 사이에 하루 블록 수가 한 로그 포인트 증가할 때마다 블록 수수료율 중앙값이 -2.89 로그 포인트 변했습니다(-3.62~-1.82). 가격 수익률은 통제했습니다.
- **F10** (critical, segment 152): “중앙값 기울기” can mean the median of several slopes. The denominator is the slope for the median fee rate.  
  Proposed fix: 더 꽉 찬 기간의 기울기에서 덜 찬 기간의 기울기를 뺀 값을 수수료율 중앙값의 기울기에 대한 비율로 나타내면 -49%(-144%~+14%)입니다.
- **F11** (critical, segment 172): “기울기 분모” suggests the denominator used to calculate the slope. The English says that the slope itself, which serves as the denominator of the concentration ratio, is treated as fixed when calculating the intervals.  
  Proposed fix: 집중도 구간을 계산할 때는 분모로 쓰인 기울기를 고정값으로 취급합니다.
- **F12** (major, segment 176): “기술 통계로만 제시” can be read as a restriction on the statistical method. The English labels the 2025–26 analysis as descriptive rather than as evidence for either conclusion.  
  Proposed fix: <b>2025–26년(수수료 하한, 별도로 기술만 함):</b>
- **F13** (major, segment 178): “최대 약 두 시간까지 순서가 뒤바뀔 수” can be read as saying that the timestamps remain out of order for up to two hours. The two hours refer to how much earlier a later block’s timestamp can be.  
  Proposed fix: 블록 타임스탬프는 채굴자가 정하며, 뒤에 나온 블록에 앞선 블록보다 최대 약 두 시간 이른 시각이 기록될 수 있습니다. 두 주에 비하면 작은 차이입니다.
- **F14** (critical, segment 179): “블록 무게를 기준으로 계산한 10번째, 50번째, 90번째 수수료율 백분위수” does not clearly say what the percentile positions refer to. They are positions in cumulative block weight, not ranks in a count of transactions.  
  Proposed fix: <b>수수료율:</b> getblockstats 수수료율 백분위수(Bitcoin Core에서 coinbase를 제외하고 수수료율 순으로 블록 무게를 누적했을 때 10번째, 50번째, 90번째 백분위 지점에 해당하는 수수료율, 단위는 sat/vB).
- **F15** (major, segment 239): “정해진 기간” means a fixed or designated period. “A stated period” means a period the write-up explicitly identifies; the editorial rule is not limited to periods fixed in advance.  
  Proposed fix: 제목은 발견보다 강하지 않아야 하며, 명시된 기간에 관찰된 연관성을 일반 법칙처럼 쓰지 않습니다.

## Could not verify

- The actual scatterplot axes are not supplied. The English in segment 38 labels both axes as changes, while segment 44 names the levels without saying “change.” The Korean follows each respective segment.
- The English in segments 144, 152, and 153 refers to a slope as the denominator without explicitly saying absolute magnitude, while segments 135, 164, and 167 explicitly use absolute magnitude. The shorter passages do not independently resolve that distinction.
- The English H3 rule in segment 167 does not unambiguously say whether one bound classified as “opposite” and the other as “no material interaction” together yield “not supported.” The Korean permits that combination; the protocol text needed to verify it was not supplied.
