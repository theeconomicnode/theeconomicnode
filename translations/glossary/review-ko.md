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

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. In the changed segments, the Korean reverses a ratio, turns a share of fee value into a count of fee events, and obscures what several measures count or compare. One formula also needs to be restored verbatim.

- **F60** (critical, segment 193): “수수료 비중 대비 보유 비중” puts the held share over the fee share. The English puts the fee share over the held share. The heading also needs to identify the coins as Bitcoin coins.  
  Proposed fix: Replace only the heading before the anchor with “비트코인 코인 금액대별: 전체 비트코인 양에서 차지하는 비중 대비 수수료 비중”.
- **F61** (critical, segment 194): The link label repeats the reversed ratio in “수수료 비중 대비 보유 비중”.  
  Proposed fix: 링크: 비트코인 코인 금액대별: 전체 비트코인 양에서 차지하는 비중 대비 수수료 비중
- **F62** (critical, segment 196): “수수료에서도 100건 중 1건” counts fee events instead of a share of the total fee amount. “코인 집단이 … 보유하고” also makes the coins holders rather than pieces containing a share of the bitcoin.  
  Proposed fix: 어떤 코인 집단에 전체 비트코인 100개 중 1개에 해당하는 양이 들어 있다면, 마찬가지로 전체 수수료 금액의 100분의 1이 그 코인 집단에 배정될 것으로 예상할 수도 있습니다. 이 수치는 실제로 배정된 수수료 비중이 그 예상치의 몇 배였는지를 나타냅니다. 100이면 예상치의 100배입니다.
- **F63** (major, segment 202): “수수료 쪽은 지출을, 보유 쪽은 그대로 놓여 있는 것을 세므로” leaves it unclear what is counted on either side and lets “지출” read as expenditure rather than on-chain movement.  
  Proposed fix: 코인은 소유자가 아니며 수수료는 트랜잭션에 부과됩니다. 수수료 비중은 지출된 코인에 배정된 수수료를 기준으로 하고, 비트코인 비중은 지출되지 않은 코인에 들어 있는 비트코인 양을 기준으로 합니다. 따라서 이 비율은 사람별 수수료 청구액이 아닙니다.
- **F64** (critical, segment 204): “가치보다 훨씬 많은 수수료를 떠안는다” reads as saying the fees exceed the coins’ own value, rather than that their fee share exceeds their share of bitcoin value. It also portrays coins as bearing a bill and omits the required English title.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [비트코인에서 작은 코인에 배정된 수수료 비중은 이 코인들이 전체 비트코인 양에서 차지하는 비중보다 훨씬 큽니다]
- **F65** (major, segment 312): “공개된 다중서명 비중” does not tell a standalone reader that the measure is a share of coins whose lock was revealed to be multisig. The heading also leaves “코인” unqualified.  
  Proposed fix: Replace only the heading before the anchor with “비트코인 코인 금액대별: 다중서명 잠금 조건이 드러난 비율”.
- **F66** (major, segment 313): “공개된 다중서명 비중” carries the same ambiguity into the link label: it can be read as a share of disclosed signatures rather than a share of coins with a revealed multisig lock.  
  Proposed fix: 링크: 비트코인 코인 금액대별: 다중서명 잠금 조건이 드러난 비율
- **F67** (critical, segment 317): “코인 하나만 지출한 거래의 비율” changes the counted unit from single-coin spends to transactions. “확정해 둔” also does not explicitly say the classifier was frozen against changes.  
  Proposed fix: Replace the first sentence with “각 기간과 코인 금액 구간에서, 코인이 단독으로 지출된 건 가운데 드러난 잠금 조건이 연구에서 동결한 분류기에 따라 다중서명(2-of-2, 2-of-3 또는 그 밖의 m-of-n 방식)으로 분류된 비율입니다.”
- **F68** (critical, segment 321): “2023년부터 2025년 사이에 가장 많았습니다” asserts an observed maximum without saying what peaked; it can be read as a finding about the number of multisig spends. The English does not identify what “most” modifies. Also, “탭루트” violates the fixed spelling “Taproot”.  
  Proposed fix: Keep “Taproot” unchanged and make the subject of the comparison explicit after checking it with the authors. If “most” means that hiding had the greatest effect in that period, use “Taproot에서는 다중서명 지출이 드러나지 않을 수 있으며, 그 영향이 가장 큰 시기는 2023년부터 2025년까지입니다.”
- **F69** (major, segment 323): “키가 더 많은 잠금을 쓸까요?” frames the question as what locks the coins use, rather than what their written lock conditions specify.  
  Proposed fix: Keep the English linked title unchanged and replace the bracketed translation with “[더 큰 비트코인 코인에는 더 많은 키가 명시된 잠금 조건이 붙을까요?]”.
- **F70** (critical, segment 335): “달러와 비슷해 보이는 코인” does not identify the excluded coins as those near a round dollar amount. This obscures which part of the window is removed and what the chance estimate corrects for.  
  Proposed fix: Replace the last sentence with “달러로 환산했을 때 딱 떨어지는 금액에 가까운 코인을 제외하면 각 통화의 집계 구간이 일부 줄어들며, 우연으로 기대되는 수를 추정할 때 이를 보정합니다.”
- **F71** (major, segment 393): “추가 비용” can mean a generic extra cost, rather than the fee for adding the coin as a transaction input. The heading does not name Bitcoin, and “코인이 가진” frames the coin as a holder.  
  Proposed fix: Replace only the heading before the anchor with “트랜잭션에 입력으로 추가하는 수수료가 자체 가치보다 큰 비트코인 코인의 비율”.
- **F72** (major, segment 394): The link label repeats the ambiguous “추가 비용” and does not name Bitcoin or the transaction-input fee.  
  Proposed fix: 링크: 트랜잭션에 입력으로 추가하는 수수료가 자체 가치보다 큰 비트코인 코인의 비율
- **F73** (critical, segment 396): “새로 그 선을 넘은” can be read as coins rising above the fee threshold, whereas the measure counts coins newly meeting the condition that their value is at most the fee. “코인들이 가진 비트코인” also describes coins as holders.  
  Proposed fix: Replace the last sentence with “전체 비트코인 양에서 이 코인에 들어 있는 비트코인이 차지하는 비율도 보여 줍니다. 또한 모든 코인에 Taproot 유형을 적용한 경우 또는 각 코인에 현재 유형을 적용한 경우와 비교해, 가치가 입력 추가 수수료 이하라는 조건을 새로 충족하는 코인의 비율도 보여 줍니다.”
- **F74** (critical, segment 398): The duplicate definition repeats “새로 그 선을 넘은”, which leaves the direction of the threshold crossing unclear, and “코인들이 가진 비트코인”, which describes coins as holders.  
  Proposed fix: Replace the last sentence with “전체 비트코인 양에서 이 코인에 들어 있는 비트코인이 차지하는 비율도 보여 줍니다. 또한 모든 코인에 Taproot 유형을 적용한 경우 또는 각 코인에 현재 유형을 적용한 경우와 비교해, 가치가 입력 추가 수수료 이하라는 조건을 새로 충족하는 코인의 비율도 보여 줍니다.”
- **F75** (major, segment 400): The protected code content was translated, including “share(scheme, fee rate)” and the terms defining the numerator and denominator.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F76** (critical, segment 402): “수수료 가격은 하나로 고정했습니다” can mean the total fee was fixed. The method fixes the fee rate, while the cost of adding an input still depends on its size.  
  Proposed fix: 수수료는 하나의 고정 수수료율을 적용해 계산합니다.
- **F77** (major, segment 404): The citation replaces the required English title instead of retaining it and adding the Korean translation in brackets. “코인이 가진 가치” also frames the coins as holders.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [새 비트코인 서명의 비용은 아주 작은 코인 자체의 가치보다 클까요?]
- **F78** (major, segment 410): “주요 딱 떨어지는 금액 수치는 이것을 사용합니다” can leave readers thinking that the study uses the one or two amounts, rather than this class of transactions.  
  Proposed fix: Replace the second sentence with “딱 떨어지는 금액에 관한 주요 수치는 이런 트랜잭션을 바탕으로 계산합니다.”
- **F79** (major, segment 419): “여섯 번 확인” sounds like six separate checks. The standalone heading does not say that these are Bitcoin block confirmations or what is bunching.  
  Proposed fix: Replace only the heading before the anchor with “비트코인에서 블록 여섯 개로 확인되는 무렵의 코인 지출 쏠림”.
- **F80** (major, segment 420): “여섯 번 확인 시점 쏠림” repeats the ambiguity about what is being confirmed and what is bunching.  
  Proposed fix: 링크: 비트코인에서 블록 여섯 개로 확인되는 무렵의 코인 지출 쏠림
- **F81** (major, segment 422): “양옆 나이 값으로 예측되는 수” sounds as if the age values themselves predict the count. The comparison uses spend counts at the block ages immediately before and after the six-to-seven-block window.  
  Proposed fix: 코인이 만들어진 뒤 블록이 여섯 개 또는 일곱 개 지났을 때 지출된 코인의 수가, 그 구간 바로 앞뒤의 지출 건수로 예상한 수보다 얼마나 많았는지를 퍼센트포인트로 나타냅니다.
- **F82** (critical, segment 424): “나이 다섯과 여덟” and “대조용 나이 4, 9, 10, 11” leave the unit unstated for both the comparison ages and the placebo ages. All are blocks elapsed since coin creation.  
  Proposed fix: 연도별 또는 월별로, 코인이 생성된 뒤 블록이 여섯 개 또는 일곱 개 지났을 때의 지출 건수가 블록이 다섯 개 지났을 때와 여덟 개 지났을 때의 지출 건수로 예상한 수보다 얼마나 많은지 구합니다. 여기서 코인 생성 후 4, 9, 10, 11블록이 지난 대조 시점에 같은 방식으로 측정한 초과분을 뺍니다. 대조 시점은 지출 쏠림이 없을 것으로 예상되는 시점입니다.
- **F83** (critical, segment 428): “두 번째 기준선은 … 3~4포인트 낮습니다” leaves the unit unspecified and can be read as a difference between the baselines themselves, rather than a difference in the estimated bunching under the alternative baseline.  
  Proposed fix: 기준선에 따라 추정값이 달라집니다. 다른 기준선을 적용하면 2022년부터 2025년까지의 추정값은 3~4퍼센트포인트 낮습니다.
- **F84** (major, segment 527): “블록의 공간이 싼 쪽, 가운데 또는 비싼 쪽에서” can sound as if the description concerns different locations in a block. The three positions are in the distribution of prices for block space.  
  Proposed fix: 두 주 동안 비트코인 블록 공간을 사용하는 데 드는 비용이 낮은 편, 중간, 높은 편에서 각각 보통 얼마였는지를 나타냅니다.
- **F85** (major, segment 533): “큰 트랜잭션” can be read as a transaction involving more money. The weighting is by the block space the transaction occupies, not by its bitcoin value.  
  Proposed fix: Replace the last sentence with “낮은 쪽과 높은 쪽의 경곗값은 블록 공간을 기준으로 정하므로, 블록 공간을 더 많이 차지하는 트랜잭션이 더 큰 비중을 갖습니다.”

## Minimal-diff review, 2026-12-28

Segments [43, 47, 69, 84, 100, 102, 108, 110, 118, 120, 144, 156, 164, 168, 169, 173, 177, 193, 194, 196, 204, 222, 224, 228, 237, 243, 251, 257, 284, 292, 296, 303, 312, 313, 314, 317, 321, 335, 396, 398, 402, 410, 412, 420, 421, 424, 428, 442, 459, 468, 499, 500, 504, 506, 529, 542, 544, 550] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The Korean translations of the cited titles omit a study period or leave the activity being slowed too vague. Several definitions also change the scope of a confirmation, the meaning of a coin, or the direction of a measurement threshold.

- **F86** (major, segment 43): “생성 시점을 부여하기 위해” says the method assigns coins a creation time. “Dating coins” means estimating when they date from. “우리 지출 연구” can also read as a study of expenditure rather than of coins being spent.  
  Proposed fix: 코인의 생성 시점을 가늠하는 간편한 방법입니다. 코인 지출을 다룬 우리 연구에서 처음 사용했다가 다른 방법으로 대체했습니다.
- **F87** (critical, segment 102): The Korean title omits “In 2014–25.” “더 많이 지출되었지만” can also be read as a greater amount of bitcoin spent, rather than a higher spending rate for larger coins.  
  Proposed fix: Replace only the bracketed title with [2014–25년에 비트코인 금액이 큰 코인이 작은 코인보다 더 높은 비율로 지출되었지만, 최근에는 그 차이가 줄었습니다].
- **F88** (critical, segment 110): “잔잔한 날에도 확인된” means confirmed on calm days as well, implying confirmation outside that subset that the quoted rule does not state.  
  Proposed fix: Replace the quoted rule with “가격이 안정적이었던 날의 데이터에서 확인된 교차 연도를 명시할 수 있다”.
- **F89** (major, segment 110): “잔잔한 날” obscures the sample condition. It means days when bitcoin’s price was steady, as in segment 108, not quiet days by some other measure.  
  Proposed fix: In the definitions of Y_calm, C2 and C3, use “비트코인 가격이 안정적이었던 날만 보면” in place of “잔잔한 날에” or “잔잔한 날만 보면”.
- **F90** (major, segment 118): “비트코인 한 조각의 금액” defines a coin as the value of a piece of bitcoin, rather than as the distinct piece of bitcoin itself.  
  Proposed fix: Replace the first sentence with “트랜잭션이 만들어 내는 비트코인 한 조각으로, 그 자체가 하나의 금액입니다.”
- **F91** (critical, segment 144): “사실로 확인되었으므로” turns the plain statement that part of the prediction turned out to be right into a formal-sounding confirmation. “더 적게 주장합니다” can suggest fewer claims rather than a narrower claim.  
  Proposed fix: 우리 첫 연구에 나온 결과 라벨입니다. 예측한 내용이 일부만 맞았기 때문에 연구가 주장하는 범위도 더 좁습니다.
- **F92** (critical, segment 164): The Korean title omits “In 2014–25” and leaves “더 많이” open to a reading about the total amount spent.  
  Proposed fix: Replace only the bracketed title with [2014–25년에 비트코인 금액이 큰 코인이 작은 코인보다 더 높은 비율로 지출되었지만, 최근에는 그 차이가 줄었습니다].
- **F93** (major, segment 177): “비트코인의 속도” can mean the speed of Bitcoin generally, including transaction processing. The cited study concerns how fast blocks are produced.  
  Proposed fix: Replace only the bracketed title with [비트코인 채굴자들이 함께 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F94** (critical, segment 196): “전체 비트코인 100개 중 1개” can be read as one whole bitcoin out of a total of 100. The example is about one hundredth of the total amount of bitcoin, not a count of individual coins.  
  Proposed fix: Replace the first sentence with “어떤 코인 집단이 전체 비트코인 양의 100분의 1을 차지한다면, 전체 수수료 금액에서도 그 집단에 배정되는 비중이 100분의 1일 것으로 예상할 수도 있습니다.”
- **F95** (major, segment 222): “결과로 인정되는 테스트” reads as a test that is itself accepted as a result. The English means the test whose outcome will count.  
  Proposed fix: 연구 결과에 쓰일 테스트를 실행하기 전에 문서로 작성해 고정해 둔 계획입니다.
- **F96** (major, segment 228): “비트코인의 속도” does not identify the pace of block production and can be read as the speed of Bitcoin transactions generally.  
  Proposed fix: Replace only the bracketed title with [비트코인 채굴자들이 함께 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F97** (major, segment 237): “마지막 날까지” adds a last-day reference to the first subtraction. The English defines the target by the last 144 blocks, not by a calendar day.  
  Proposed fix: Replace the first sentence with “마지막 144개 블록에 걸린 시간의 자연로그에서, 그 앞 닷새의 값으로 그은 직선을 마지막 144개 블록 구간에 적용해 얻은 값을 뺍니다.”
- **F98** (major, segment 243): “비트코인의 속도” is broader than the pace of block production and leaves the reader guessing what miners could slow down.  
  Proposed fix: Replace only the bracketed title with [비트코인 채굴자들이 함께 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F99** (major, segment 257): “비트코인의 속도” can be read as network or transaction speed rather than the pace of block production.  
  Proposed fix: Replace only the bracketed title with [비트코인 채굴자들이 함께 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F100** (critical, segment 284): The Korean title omits “In 2014–25” and leaves “더 많이” open to a reading about the total amount spent.  
  Proposed fix: Replace only the bracketed title with [2014–25년에 비트코인 금액이 큰 코인이 작은 코인보다 더 높은 비율로 지출되었지만, 최근에는 그 차이가 줄었습니다].
- **F101** (major, segment 296): “비트코인의 속도” can be read as network or transaction speed rather than the pace of block production.  
  Proposed fix: Replace only the bracketed title with [비트코인 채굴자들이 함께 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F102** (major, segment 312): The heading “코인 크기별 공개된 다중서명 비중” does not name Bitcoin, leaves “크기” ambiguous, and can suggest that multisignatures were published rather than that the spending conditions revealed a multisignature lock. It also differs from the clearer linked label in segment 313.  
  Proposed fix: Replace the heading text before the anchor with “비트코인 코인 금액대별: 다중서명 잠금 조건이 드러난 비율”.
- **F103** (critical, segment 321): “그 영향이 가장 큰 시기” asserts a comparison of the size of an unspecified impact. The English ties 2023 to 2025 to multisignature spends being hidden, not to a separately measured impact.  
  Proposed fix: Replace the Taproot sentence with “Taproot에서는 다중서명 지출이 드러나지 않을 수 있으며, 이런 누락이 가장 많이 일어날 수 있는 시기는 2023년부터 2025년까지입니다.”
- **F104** (major, segment 335): “코인을 센 것입니다” presents the result as a count of coins. The English distinguishes the unit of observation from the result, which is an estimated excess over chance, not a count of individually identified coins.  
  Proposed fix: Replace the first two sentences with “관측 단위는 지불이 아니라 코인입니다. 우연으로 예상되는 수를 뺀 순초과분이지, 개별적으로 식별한 코인의 수가 아닙니다.”
- **F105** (critical, segment 398): “새로 그 선을 넘은” can mean that the coin’s value rose above the fee. The line introduced earlier is the opposite condition: coin value at or below the fee for adding the input.  
  Proposed fix: Replace the final comparison with “또한 모든 코인에 Taproot 유형을 적용한 경우 또는 각 코인에 현재 유형을 적용한 경우와 비교해, 가치가 입력 추가 수수료 이하라는 조건을 새로 충족하는 코인의 비율도 보여 줍니다.”
- **F106** (major, segment 398): “이 코인들이 가진 비트코인” makes coins sound like owners and departs from the wording in segment 396 for the same amount.  
  Proposed fix: Use “전체 비트코인 양에서 이 코인에 들어 있는 비트코인이 차지하는 비율도 보여 줍니다.”
- **F107** (major, segment 420): “블록 여섯 개로 확인되는” leaves it unclear what is confirmed and can be read as six blocks elapsing, rather than the transaction that created the coin reaching six confirmations.  
  Proposed fix: 링크: 비트코인에서 코인을 만든 트랜잭션의 확인 횟수가 여섯 번이 될 무렵의 코인 지출 쏠림
- **F108** (critical, segment 442): The Korean title omits “In 2014–25” and leaves “더 많이” open to a reading about the total amount spent.  
  Proposed fix: Replace only the bracketed title with [2014–25년에 비트코인 금액이 큰 코인이 작은 코인보다 더 높은 비율로 지출되었지만, 최근에는 그 차이가 줄었습니다].
- **F109** (major, segment 468): “비트코인의 속도” can be read as network or transaction speed rather than the pace of block production.  
  Proposed fix: Replace only the bracketed title with [비트코인 채굴자들이 함께 블록 생성 속도를 늦출 수도 있었습니다. 실제로 그랬을까요?]
- **F110** (critical, segment 550): The Korean title omits “In 2014–25” and leaves “더 많이” open to a reading about the total amount spent.  
  Proposed fix: Replace only the bracketed title with [2014–25년에 비트코인 금액이 큰 코인이 작은 코인보다 더 높은 비율로 지출되었지만, 최근에는 그 차이가 줄었습니다].

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 207, 208, 331, 442] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The heading and its link label obscure what the excess measures, and several passages need corrections to the sampling rule, the chance comparison, the size-band boundaries, or the distinction between coin movements and spending decisions. The formula must also be restored verbatim.

- **F111** (major, segment 180): In the standalone heading, “달러 가치를 유지한 초과분과 비트코인 수량을 유지한 초과분” can read as surplus dollar or bitcoin amounts. The excess is a difference between proportions, not an amount of money.  
  Proposed fix: 가격 변동기에 반복해서 나타난 금액 중 달러 가치가 유지된 비율과 비트코인 양이 유지된 비율에서 각각 우연만으로 예상되는 비율을 뺀 값<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F112** (major, segment 181): “달러 가치를 유지한 초과분과 비트코인 수량을 유지한 초과분” carries the same ambiguity into the standalone link label: it can sound like surplus amounts rather than differences between proportions.  
  Proposed fix: 링크: 가격 변동기에 반복해서 나타난 금액 중 달러 가치가 유지된 비율과 비트코인 양이 유지된 비율에서 각각 우연만으로 예상되는 비율을 뺀 값
- **F113** (major, segment 183): “같은 수신 스크립트가 되풀이해 받은 계열” makes the series itself sound like what the script received. “이동 규칙” can also sound like a rule for moving bitcoin rather than a spacing rule that uses the last counted output as its reference.  
  Proposed fix: 같은 수신 스크립트에 해당하는 출력이 반복해서 나타나는 계열(1,000 sats를 넘는 출력 4~500개를 집계하되, 직전에 집계한 출력으로부터 최소 이레 간격을 둡니다. 가격 변동이 작을 때 sats 금액이 거의 변하지 않는 계열로, 가격 변화가 5% 미만인 쌍 둘 이상에서 sats 금액의 로그 변화 절댓값의 중앙값이 0.02 이하입니다)에서, 연이은 두 집계 출력 사이에 일별 종가 기준 BTC/USD 가격이 20% 이상 오르거나 16.67% 이상 내린 쌍을 고릅니다(|Δlog p| ≥ log 1.2).
- **F114** (major, segment 185): The repeated definition again says “같은 수신 스크립트가 되풀이해 받은 계열” and “이동 규칙,” obscuring what forms the series and how the minimum spacing is applied.  
  Proposed fix: Replace the opening sentence with the corrected sentence in segment 183.
- **F115** (critical, segment 185): In “이 크기의 변동은 모두 한 구간에 들어갑니다. 이것이 우연 수준이며,” the immediate referent of “이것” is the single bucket. The chance level is the mean proportion from the 100 permutations, not the bucket.  
  Proposed fix: 달력 연도·계열의 경과 기간·출력 간격·가격 변동폭 구간이 같은 쌍끼리 가격 변화를 섞습니다. 이 크기의 가격 변동은 모두 하나의 구간에 넣습니다. 100회 섞어서 얻은 같은 비율의 평균을 우연만으로 예상되는 비율로 삼아, 각각 원래 비율에서 뺍니다. 결과는 가격 변동 조건을 충족한 출력 쌍에 대한 퍼센트포인트로 나타냅니다.
- **F116** (major, segment 187): The inline formula was translated, including “share” and “Δlog price.” Inline code must be kept verbatim.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F117** (critical, segment 189): “아무것도 바꾸지 않은 금액” uses an active verb: it can suggest either that the amounts changed nothing or that someone chose not to change them. The limitation is simply that the bitcoin side includes cases where the amount did not change.  
  Proposed fix: 비트코인 쪽에는 sats 금액이 전혀 변하지 않은 경우도 포함됩니다.
- **F118** (critical, segment 331): “0.01 이상 0.1 미만, 0.1 이상 1 미만, 1 이상 10 미만” assigns exact internal boundary values to the higher band. The English “to” ranges do not specify which band gets those values.  
  Proposed fix: 구간은 코인에 들어 있는 비트코인 양을 기준으로 0.01 미만, 0.01~0.1, 0.1~1, 1~10, 10~100, 100 이상입니다.
- **F119** (major, segment 442): “지출을 센 것이며” can be read as counting expenditures. The English distinguishes recorded coin movements from decisions; those movements need not be payments.  
  Proposed fix: 코인이 지출된 건(옮겨진 건으로, 반드시 지불을 뜻하지는 않습니다)을 센 것이지, 사람의 결정을 센 것이 아닙니다.
