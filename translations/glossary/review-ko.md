# Translation review: /ko/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ce0b84b90dcb6e2aa5ddb18c716423db07c6a46cae3ac89a5283fc4690e2ed3a`; 39151 tokens in, 12794 out; about $0.21.

## Verdict

Publish only after the fixes below. The Korean translation sometimes obscures what is counted, changes the scope of a result or limitation, or leaves readers to infer that technical spending means movement rather than payment. Several translated study titles also lose their time reference or change the question being asked.

## Findings

- **F1** (major, segment 4): “각 측정 지표를 세는” says the measures themselves are counted, rather than explaining how each measure is calculated.  
  Proposed fix: 우리 비트코인 연구에 나오는 용어를 쉬운 말로 풀고, 각 지표를 어떻게 산출하는지 정확히 설명합니다. 어느 항목에든 링크를 걸 수 있습니다.
- **F2** (major, segment 8): The first-use label “지출” has no gloss and reads as ordinary expenditure. This category covers movements that need not be payments.  
  Proposed fix: Replace the label “지출” with “지출(비트코인 이동)”, leaving the button markup unchanged.
- **F3** (critical, segment 28): “오래된 코인과 새 코인의 비율을 같게” can mean that the two groups are given equal shares, rather than that their shares are kept constant across years. This first body use also does not explain what a coin or a spend means here.  
  Proposed fix: 연도별 지출을 공정하게 비교하는 방법입니다. 여기서 코인은 따로 기록된 비트코인 한 조각이고, 지출은 코인이 옮겨졌다는 뜻으로 반드시 지불을 뜻하지는 않습니다. 오래된 코인과 새 코인이 각각 차지하는 비중을 연도마다 일정하게 맞추므로, 오래된 코인이 늘었다는 이유만으로 지출이 줄어든 것처럼 보이지 않습니다.
- **F4** (critical, segment 36): “더 많이 지출될까, 더 적게 지출될까?” can ask what will happen, whereas the title asks how current spending compares with past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F5** (major, segment 43): “코인의 날짜를 정하기” sounds like setting a coin’s actual date rather than estimating when it was created.  
  Proposed fix: 코인의 생성 시점을 추정하는 간편법으로, 우리 지출 연구에서 처음 사용했다가 다른 방식으로 바꿨습니다.
- **F6** (critical, segment 47): “공개된 결과가 아닙니다” suggests the first-run results were not made public. The source distinguishes results kept in the study materials from the result published as the study’s finding.  
  Proposed fix: 첫 번째 실행에서 나온 결과는 연구 자료에 보관되어 있지만, 연구에서 정식으로 발표한 결과는 아닙니다.
- **F7** (critical, segment 49): “더 많이 지출될까, 더 적게 지출될까?” can ask about future spending rather than comparing current and past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F8** (critical, segment 69): “블록 사이의 간격 2,015개를 … 일수로 나눈” can be read as dividing the time gaps themselves. The numerator is the count of gaps. The fixed term for “difficulty period” is “난이도 기간,” not “난이도 주기.”  
  Proposed fix: 2,016개 블록으로 이루어진 완전한 난이도 기간의 경우, 블록 사이 간격의 개수인 2,015를 첫 블록과 마지막 블록의 타임스탬프 사이에 경과한 일수로 나눕니다.
- **F9** (major, segment 84): “자연로그(Kraken XBTUSD)” attaches the market name to the logarithm instead of identifying the source of the daily high and low.  
  Proposed fix: UTC 기준으로, Kraken XBTUSD의 일간 고가를 같은 날의 저가로 나눈 값의 자연로그가 0.03 이하인 날입니다. 즉, 가격이 약 3% 이하로 움직인 날입니다.
- **F10** (critical, segment 100): “비트코인의 대부분” can refer to most bitcoin overall. The source refers to most of the bitcoin in that particular coin. “사용된” also loses the technical label “지출된.”  
  Proposed fix: 그 코인에 들어 있던 비트코인의 대부분이 같은 소유자에게 남더라도, 거스름돈이 생기면 그 코인은 지출된 것으로 셉니다.
- **F11** (critical, segment 102): “그 기간 동안” drops the actual period from the Korean title and depends on the English beside it. “큰 코인” also omits Bitcoin and can suggest physical size.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F12** (major, segment 108): “그 답이 이전과 같은 해로 나왔다” can sound as though the two answers were produced in the same calendar year. The year itself was the answer, and it did not change.  
  Proposed fix: C1은 다시 집계해도 결과로 나온 연도가 이전과 같았다는 뜻입니다.
- **F13** (major, segment 110): “잔잔한 날에는 더 이름” does not clearly say that the crossover year was earlier; “이름” is readily read as ‘name.’ The phrasing for C3 also leaves the scope of the calm-day condition unclear.  
  Proposed fix: 다른 유형은 C2(잔잔한 날만 보면 교차 연도가 더 이른 경우), C3(잔잔한 날만 보면 교차 연도가 더 늦거나 교차가 없는 경우), C4(식별할 수 없는 경우)입니다.
- **F14** (major, segment 115): “코인(출력)” leaves the glossary heading open to being read as a generic cryptocurrency term. A heading that names coins must identify them as Bitcoin coins.  
  Proposed fix: Replace the visible heading “코인(출력)” with “비트코인 코인(출력)”, leaving the link markup unchanged.
- **F15** (major, segment 116): “링크: 코인(출력)” repeats the underspecified heading in the accessible label.  
  Proposed fix: 링크: 비트코인 코인(출력)
- **F16** (major, segment 118): “비트코인 한 건의 금액” can be read as the amount of an entire transaction. A coin is one separate piece created by a transaction, which can create more than one.  
  Proposed fix: 트랜잭션이 만들어 내는, 일정한 금액의 비트코인 한 조각입니다. 항상 통째로 지출되며 일부만 지출되는 일은 없습니다. 지갑에는 보통 코인이 여러 개 들어 있습니다.
- **F17** (major, segment 120): “사용되지 않은” does not name the defined status “unspent,” and “1,000 sats” introduces the unit before explaining it.  
  Proposed fix: Use “기술적으로는 아직 지출되지 않은 트랜잭션 출력입니다.” for the opening sentence and “금액이 1,000 sats 미만인 코인은 우리 연구에서 제외합니다. sat은 비트코인의 일억분의 일입니다.” for the closing sentence.
- **F18** (critical, segment 124): “더 많이 지출될까, 더 적게 지출될까?” can ask about future spending rather than comparing current and past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F19** (major, segment 127): “코인 크기 분류(달러)” does not identify Bitcoin, and “크기” does not directly name the dollar value used for classification.  
  Proposed fix: Replace the visible heading with “비트코인 코인의 금액 구분(달러 기준)”, leaving the link markup unchanged.
- **F20** (major, segment 128): “링크: 코인 크기 분류(달러)” repeats the underspecified heading in the accessible label.  
  Proposed fix: 링크: 비트코인 코인의 금액 구분(달러 기준)
- **F21** (critical, segment 144): “예측한 내용이 사실로 확인되었지만” initially says the prediction was confirmed as fact. The source says only part of the prediction turned out to be right.  
  Proposed fix: 우리 첫 연구의 결과에 붙인 라벨입니다. 예측한 내용 중 일부만 맞았기 때문에 연구가 주장하는 범위도 더 좁습니다.
- **F22** (critical, segment 146): “10,000 sats 이상에서 셀 때” can be read as a minimum coin amount, rather than a rounding increment of 10,000 sats or larger. “핵심 결과 옆” also changes the stated placement from beside the headline to beside the main result.  
  Proposed fix: &quot;비트코인 기준으로 딱 떨어지는 금액을 판별하는 단위를 10,000 sats 이상으로 잡을 때만 달러의 우위가 유지됩니다. 1,000 sats 단위로 산출한 결과는 제목 옆에 제시합니다. 추세는 유지됩니다.&quot;
- **F23** (major, segment 156): “그 구간이 가진 코인 수” makes the size band sound like a holder instead of a group of coins used as the denominator.  
  Proposed fix: 한 해 동안 한 금액 구간에서 지출된 코인 수를 그 구간에 속한 코인 수와 비교한 값입니다.
- **F24** (critical, segment 164): “그 기간 동안” omits 2014–25 from the Korean title, and “큰 코인” does not name Bitcoin or specify monetary size.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F25** (major, segment 168): The glossary heading uses “난이도 주기” instead of the fixed term “난이도 기간” for a single 2,016-block period.  
  Proposed fix: Replace the visible heading with “난이도 기간과 난이도 시계”, leaving the link markup unchanged.
- **F26** (major, segment 169): The accessible label “링크: 난이도 주기와 난이도 시계” repeats the non-glossary term.  
  Proposed fix: 링크: 난이도 기간과 난이도 시계
- **F27** (major, segment 173): “한 주기” defines the entry under a different name from the fixed term “난이도 기간,” obscuring what the 2,016 blocks constitute.  
  Proposed fix: 난이도 기간 하나는 2,016개의 블록으로 이루어집니다.
- **F28** (major, segment 177): “채굴자들이 함께 속도를 늦출” leaves it unclear whether miners would slow their own operations or Bitcoin’s block production. The source’s “it” refers to Bitcoin.  
  Proposed fix: [비트코인 채굴자들은 함께 블록 추가 속도를 늦출 수도 있었습니다. 실제로 그렇게 했습니까?]
- **F29** (critical, segment 202): “더 많이 지출될까, 더 적게 지출될까?” can ask about future spending rather than comparing current and past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F30** (major, segment 208): “결과를 확인하는 테스트” suggests a test that confirms a result. The source says that the plan is locked before the test whose result counts.  
  Proposed fix: 연구 결과로 삼을 검정을 실행하기 전에 적어 두고, 바꿀 수 없도록 고정한 계획입니다.
- **F31** (critical, segment 210): “해당 날짜까지 존재했음” can mean that the plan remained in existence until that date. The timestamp shows that the plan already existed by that date, not how long it existed.  
  Proposed fix: 가능한 경우 그 계획의 증명도 비트코인의 공개 기록에 남깁니다. 이 타임스탬프는 늦어도 그 날짜에는 계획이 이미 존재했음을 보여 줍니다.
- **F32** (critical, segment 212): “결과는 더 약합니다” can be read as a smaller measured effect. Prior exploration makes the result weaker as evidence; it does not imply a smaller effect.  
  Proposed fix: 데이터를 이미 탐색한 상태였다면 연구에서 그 사실을 밝힙니다. 이 경우 결과의 증거력은 더 약합니다.
- **F33** (major, segment 214): “함께 속도를 늦출” drops the reference to Bitcoin as the thing slowed and can be read as slowing the miners’ own operations.  
  Proposed fix: [비트코인 채굴자들은 함께 블록 추가 속도를 늦출 수도 있었습니다. 실제로 그렇게 했습니까?]
- **F34** (major, segment 229): “함께 속도를 늦출” drops the reference to Bitcoin as the thing slowed and can be read as slowing the miners’ own operations.  
  Proposed fix: [비트코인 채굴자들은 함께 블록 추가 속도를 늦출 수도 있었습니다. 실제로 그렇게 했습니까?]
- **F35** (major, segment 235): “우리가 예상한 시각” suggests a prediction the researchers made. The source compares the recorded time with an expected time used as a benchmark.  
  Proposed fix: 두 주 구간의 마지막 블록에 찍힌 시각이 비교 기준으로 삼은 예상 시각보다 얼마나 늦었는지를 나타냅니다.
- **F36** (major, segment 243): “함께 속도를 늦출” drops the reference to Bitcoin as the thing slowed and can be read as slowing the miners’ own operations.  
  Proposed fix: [비트코인 채굴자들은 함께 블록 추가 속도를 늦출 수도 있었습니다. 실제로 그렇게 했습니까?]
- **F37** (critical, segment 254): “실제 통화처럼 움직인다” narrows the caveat to exchange-rate movement, even though the comparison currencies are constructed to move with the real currency. The caveat concerns whether the comparison behaves like the real currency in this test.  
  Proposed fix: 가상 비교 통화 16개의 값을 모두 웃도는 것만으로는 유의성 검정이 되지 않습니다. 이 비교에서 가상 통화들이 실제 통화와 같은 양상을 보인다는 보장이 없기 때문입니다.
- **F38** (critical, segment 256): The Korean title drops “like $50,” the concrete example that tells a standalone reader what a round dollar figure means.  
  Proposed fix: [비트코인 금액은 $50처럼 딱 떨어지는 달러 금액과 일치합니까?]
- **F39** (critical, segment 270): “그 기간 동안” omits 2014–25 from the Korean title, and “큰 코인” does not name Bitcoin or specify monetary size.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F40** (major, segment 278): “블록의 속도” can mean a block’s propagation speed, and “모든 채굴자를 합쳐서” sounds as if miners themselves are counted or combined. The study uses block records across all miners.  
  Proposed fix: 우리가 보는 것은 블록이지, 그 뒤에 있는 사람이 아닙니다. 우리 채굴 연구는 모든 채굴자가 만든 블록을 한데 모아, 블록이 추가되는 속도와 블록에 기록된 시각을 측정합니다.
- **F41** (major, segment 282): “함께 속도를 늦출” drops the reference to Bitcoin as the thing slowed and can be read as slowing the miners’ own operations.  
  Proposed fix: [비트코인 채굴자들은 함께 블록 추가 속도를 늦출 수도 있었습니다. 실제로 그렇게 했습니까?]
- **F42** (major, segment 289): “실행 전에 확정한” says the plan was finalized but does not convey that it was locked against changes before the run.  
  Proposed fix: 연구 결과에 붙는 라벨로, 실행 전에 바꿀 수 없도록 고정해 둔 계획에서 가져옵니다.
- **F43** (major, segment 354): “주요 수치는 이것을 사용합니다” leaves “이것” open to referring to the one or two recorded amounts rather than to the class of transactions used for the analysis.  
  Proposed fix: 딱 떨어지는 금액에 관한 주요 수치는 이런 트랜잭션을 대상으로 산출합니다.
- **F44** (major, segment 356): “배치(batch)” uses an unexplained loanword in place of the fixed term “일괄.” The label should identify a transaction class, without implying that the outputs are payments.  
  Proposed fix: 일괄 트랜잭션은 출력이 열 개 이상이며 따로 보고합니다.
- **F45** (critical, segment 372): “그 기간 동안” omits 2014–25 from the Korean title, and “큰 코인” does not name Bitcoin or specify monetary size.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F46** (major, segment 384): “함께 속도를 늦출” drops the reference to Bitcoin as the thing slowed and can be read as slowing the miners’ own operations.  
  Proposed fix: [비트코인 채굴자들은 함께 블록 추가 속도를 늦출 수도 있었습니다. 실제로 그렇게 했습니까?]
- **F47** (major, segment 387): “개수 기준 지출률(기존 코인)” uses “코인” without identifying Bitcoin in the heading.  
  Proposed fix: Replace the visible heading with “개수 기준 지출률(기존 비트코인 코인)”, leaving the link markup unchanged.
- **F48** (major, segment 388): The accessible label “링크: 개수 기준 지출률(기존 코인)” also leaves the subject unspecified.  
  Proposed fix: 링크: 개수 기준 지출률(기존 비트코인 코인)
- **F49** (major, segment 401): “금액 기준 지출률(기존 코인)” uses “코인” without identifying Bitcoin in the heading.  
  Proposed fix: Replace the visible heading with “금액 기준 지출률(기존 비트코인 코인)”, leaving the link markup unchanged.
- **F50** (major, segment 402): The accessible label “링크: 금액 기준 지출률(기존 코인)” also leaves the subject unspecified.  
  Proposed fix: 링크: 금액 기준 지출률(기존 비트코인 코인)
- **F51** (major, segment 415): “미결” can suggest a decision still pending, rather than a result the data could not resolve. The fixed result label is “미해결.”  
  Proposed fix: Replace the visible heading with “뒷받침됨, 미해결, 배제됨”, leaving the link markup unchanged.
- **F52** (major, segment 416): The accessible label repeats “미결” instead of the fixed result label “미해결.”  
  Proposed fix: 링크: 뒷받침됨, 미해결, 배제됨
- **F53** (critical, segment 420): “기준선에 걸쳐” does not clearly distinguish crossing the threshold from merely touching it. That distinction is part of the stated result rule. “미결” is also not the fixed label.  
  Proposed fix: 미해결: 범위가 너무 넓거나 기준선 양쪽에 걸쳐 있어 데이터로 결론을 내릴 수 없었습니다.
- **F54** (major, segment 422): “미결” repeats the pending-decision wording rather than naming the defined “미해결” result.  
  Proposed fix: 미해결은 효과가 없다는 뜻이 아닙니다. 우리가 알 수 없었다는 뜻입니다.
- **F55** (major, segment 443): “수수료율이 가장 낮은 십분의 일, 중간, 가장 높은 십분의 일의 트랜잭션” can make the tenths sound like fractions of the fee rate. They are positions in the distribution of transactions.  
  Proposed fix: 두 주 동안 트랜잭션을 수수료율 순으로 놓았을 때, 가장 낮은 쪽 십분의 일, 가운데, 가장 높은 쪽 십분의 일에 해당하는 트랜잭션이 블록 공간 한 단위당 낸 금액입니다.
- **F56** (major, segment 445): “난이도 주기” uses a different term for the period supplying the blocks in the calculation. The fixed name is “난이도 기간.”  
  Proposed fix: 난이도 기간 하나와 백분위수 하나(10번째, 50번째 또는 90번째)를 정합니다. 그 기간에 트랜잭션이 두 개 이상인 블록마다 해당 백분위수의 수수료율을 구한 뒤, 그 값들의 중앙값을 취합니다. 수수료율은 블록 공간의 단위인 가상 바이트당 sats로 나타냅니다.
- **F57** (major, segment 458): “그 구간이 가진” and “가진 양의 열 배를 지출했다” present a size band as a holder and spender. The measure compares bitcoin amounts associated with coins in the group.  
  Proposed fix: 한 금액 구간에서 한 해 동안 지출된 비트코인 양을 그 구간에 속한 코인에 들어 있는 비트코인 양으로 나눈 값입니다. 10이면 한 해 동안 지출된 양이 분모에 쓰인 양의 열 배였다는 뜻입니다.
- **F58** (major, segment 460): “그 구간이 매일 보유한” and “그 구간이 … 지출했다” make the size band an economic actor. The denominator is the average daily amount in the band, not anyone’s holdings.  
  Proposed fix: 한 해 동안 그 구간에서 지출된 sats를 그 구간에 속한 미지출 코인에 들어 있던 sats의 일평균으로 나눕니다. 회전율 10은 한 해 동안 지출된 sats가 그 일평균의 열 배였다는 뜻입니다. 코인마다 열 번씩 움직였다는 뜻은 아닙니다.
- **F59** (critical, segment 466): “그 기간 동안” omits 2014–25 from the Korean title, and “큰 코인” does not name Bitcoin or specify monetary size.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 더 많이 지출됐지만, 최근에는 그 차이가 줄었습니다]

## Could not verify

- The referenced Korean study pages and protocols were not supplied, so their published titles, section headings, and verbatim result labels could not be checked against the quotations on this page.
