# Translation review: /ko/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0cc97175f4356db4935896e088778d6245a3c98f4bc9f760e5349e0111c856ee`; 23595 tokens in, 6387 out; about $0.06.

## Verdict

Only after the fixes below. The Korean should explicitly promise an exact counting method, make the annual basis of count turnover clear, and distinguish weaker evidence from a smaller effect. The repeated study-title translation should describe how often small coins move, not how much they move.

## Findings

- **F1** (major, segment 5): “어떻게 집계하는지” omits “exactly.” The English promises the precise counting method, not just a general explanation of how counting works.  
  Proposed fix: 우리가 쓰는 측정 지표와 핵심 용어의 뜻을 쉬운 말로 설명하고, 정확한 집계 방법을 밝힙니다. 각 항목은 해당 링크로 인용할 수 있습니다.
- **F2** (major, segment 37): “더 많이 움직이고” can be read as more bitcoin moving by amount. The finding is that small coins move more often.  
  Proposed fix: [금액이 작은 비트코인 코인은 더 자주 이동하고, 비트코인은 전체적으로 덜 이동한다]
- **F3** (major, segment 79): “더 많이 움직이고” can be read as more bitcoin moving by amount rather than small coins moving more often.  
  Proposed fix: [금액이 작은 비트코인 코인은 더 자주 이동하고, 비트코인은 전체적으로 덜 이동한다]
- **F4** (major, segment 101): “한 해 동안 소진된 코인 수” can read as the total for one particular year, especially next to a denominator explicitly averaged across years. The numerator is a count per year.  
  Proposed fix: 연간 소진 코인 수를 그 구간의 연도별 일평균 미지출 코인 수를 여러 해에 걸쳐 평균한 값으로 나눕니다.
- **F5** (major, segment 131): “결과는 더 약합니다” can suggest a smaller measured effect. Prior exploration makes the result weaker as evidence; it does not imply a smaller effect.  
  Proposed fix: 데이터를 이미 탐색했다면 연구에서 그 사실을 밝히며, 그 결과의 증거력은 더 약합니다.
- **F6** (major, segment 281): “더 많이 움직이고” can be read as more bitcoin moving by amount rather than small coins moving more often.  
  Proposed fix: [금액이 작은 비트코인 코인은 더 자주 이동하고, 비트코인은 전체적으로 덜 이동한다]
- **F7** (major, segment 295): “더 많이 움직이고” can be read as more bitcoin moving by amount rather than small coins moving more often.  
  Proposed fix: [금액이 작은 비트코인 코인은 더 자주 이동하고, 비트코인은 전체적으로 덜 이동한다]

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.10.

Only after the fixes below. The translation changes the meaning of several measures, turns a comparison with the past into a possible forecast, and omits the study period from five Korean link titles.

- **F8** (major, segment 4): “각 측정 지표를 세는” reads as counting the indicators themselves. The English says the glossary explains how the value of each measure is obtained.  
  Proposed fix: 비트코인 연구에서 쓰는 용어를 쉽게 풀어 설명하고, 각 지표의 값을 어떻게 산출하는지 정확히 안내합니다. 어느 항목에든 링크를 걸 수 있습니다.
- **F9** (major, segment 21): “비트코인이 느려진 적이 있습니다” describes Bitcoin slowing down, rather than periods when the network was running slowly. The title asks about fees in those slow periods, not specifically when speed fell.  
  Proposed fix: [비트코인 네트워크가 느리게 작동한 때가 있었습니다. 그때 수수료가 올랐을까요?]
- **F10** (critical, segment 28): “오래된 코인과 새 코인의 비율을 같게” can mean making the two groups equally large. The method instead keeps each group's share constant across years.  
  Proposed fix: 연도별 코인 지출을 공정하게 비교하는 방법입니다. 오래된 코인과 생성된 지 얼마 안 된 코인이 각각 차지하는 비율을 해마다 일정하게 맞춥니다. 이렇게 하면 오래된 코인이 많아졌다는 이유만으로 코인 지출이 줄어든 것처럼 보이지 않습니다.
- **F11** (critical, segment 36): “더 많이 지출될까, 더 적게 지출될까?” can read as a question about future spending. The English compares current spending with past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F12** (major, segment 49): “비트코인이 느려진 적이 있습니다” makes a drop in speed the condition, instead of asking about fees during slow network operation.  
  Proposed fix: [비트코인 네트워크가 느리게 작동한 때가 있었습니다. 그때 수수료가 올랐을까요?]
- **F13** (major, segment 63): “비트코인이 느려진 적이 있습니다” makes a drop in speed the condition, instead of asking about fees during slow network operation.  
  Proposed fix: [비트코인 네트워크가 느리게 작동한 때가 있었습니다. 그때 수수료가 올랐을까요?]
- **F14** (critical, segment 90): “그 기간 동안” replaces the explicit 2014–25 period with an unresolved reference. The Korean title also leaves Bitcoin unnamed, and “그 정도가 줄었습니다” can suggest spending itself declined rather than the difference between larger and smaller coins narrowing.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 많이 지출되었지만, 최근에는 그 격차가 줄었습니다]
- **F15** (major, segment 96): “비트코인 한 건의 금액” can be read as the amount of one Bitcoin transaction. The entry defines one discrete amount created by a transaction, not the transaction's total.  
  Proposed fix: 트랜잭션이 생성하는 개별 비트코인 금액입니다.
- **F16** (critical, segment 102): “더 많이 지출될까, 더 적게 지출될까?” can read as a forecast question instead of a comparison of current and past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F17** (major, segment 122): “그 구간이 가진 코인 수” casts a size band as a holder. The denominator is the number of coins that fall within the band, not coins owned by a group.  
  Proposed fix: 특정 금액 구간에 속한 코인 중 한 해 동안 지출된 코인 수를 그 구간에 속한 전체 코인 수와 비교한 값입니다.
- **F18** (critical, segment 130): “그 기간 동안” omits the 2014–25 period. The title leaves Bitcoin unnamed, and “그 정도가 줄었습니다” does not clearly say it was the gap that narrowed.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 많이 지출되었지만, 최근에는 그 격차가 줄었습니다]
- **F19** (major, segment 143): “채굴자들이 함께 속도를 늦출” leaves whose speed is affected unclear and can read as the miners slowing their own work. “It” in the English refers to Bitcoin.  
  Proposed fix: [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그랬을까요?]
- **F20** (major, segment 156): “비트코인이 느려진 적이 있습니다” makes a drop in speed the condition, instead of asking about fees during slow network operation.  
  Proposed fix: [비트코인 네트워크가 느리게 작동한 때가 있었습니다. 그때 수수료가 올랐을까요?]
- **F21** (major, segment 168): “채굴자들이 함께 속도를 늦출” can be read as the miners slowing their own work rather than slowing the Bitcoin network.  
  Proposed fix: [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그랬을까요?]
- **F22** (major, segment 183): “채굴자들이 함께 속도를 늦출” can be read as the miners slowing their own work rather than slowing the Bitcoin network.  
  Proposed fix: [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그랬을까요?]
- **F23** (major, segment 189): “우리가 예상한 시각” can suggest the authors made an actual forecast. “We would expect” defines the expected time used for comparison without claiming that a forecast was made.  
  Proposed fix: 두 주 구간의 마지막 블록에 찍힌 시각이 기준상 예상되는 시각보다 얼마나 늦었는지를 나타냅니다.
- **F24** (major, segment 197): “채굴자들이 함께 속도를 늦출” can be read as the miners slowing their own work rather than slowing the Bitcoin network.  
  Proposed fix: [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그랬을까요?]
- **F25** (critical, segment 212): “그 기간 동안” omits the 2014–25 period. The title leaves Bitcoin unnamed, and “그 정도가 줄었습니다” does not clearly say it was the gap that narrowed.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 많이 지출되었지만, 최근에는 그 격차가 줄었습니다]
- **F26** (major, segment 224): “채굴자들이 함께 속도를 늦출” can be read as the miners slowing their own work rather than slowing the Bitcoin network.  
  Proposed fix: [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그랬을까요?]
- **F27** (major, segment 259): “운만으로 나올 몫을 넘는 부분” leaves it unclear what is being compared. The measure is how much the observed share of coins near a round dollar value exceeds the share expected by chance.  
  Proposed fix: 달러로 환산한 금액이 $20처럼 딱 떨어지는 수치에 가까운 코인의 비율이 우연만으로 예상되는 비율을 얼마나 웃도는지를 나타냅니다.
- **F28** (major, segment 284): In “주요 수치는 이것을 사용합니다,” “이것” can refer to the one or two recorded amounts just mentioned. The English says the main figures use transactions with one or two outputs.  
  Proposed fix: 딱 떨어지는 금액에 관한 주요 수치는 이런 트랜잭션을 바탕으로 산출합니다.
- **F29** (critical, segment 302): “그 기간 동안” omits the 2014–25 period. The title leaves Bitcoin unnamed, and “그 정도가 줄었습니다” does not clearly say it was the gap that narrowed.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 많이 지출되었지만, 최근에는 그 격차가 줄었습니다]
- **F30** (major, segment 314): “채굴자들이 함께 속도를 늦출” can be read as the miners slowing their own work rather than slowing the Bitcoin network.  
  Proposed fix: [비트코인 채굴자들은 함께 비트코인 네트워크의 속도를 늦출 수 있었습니다. 실제로 그랬을까요?]
- **F31** (critical, segment 328): “더 많이 지출될까, 더 적게 지출될까?” can read as a forecast question instead of a comparison of current and past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F32** (critical, segment 342): “더 많이 지출될까, 더 적게 지출될까?” can read as a forecast question instead of a comparison of current and past spending.  
  Proposed fix: [비트코인은 예전보다 더 많이 지출되나요, 아니면 더 적게 지출되나요?]
- **F33** (major, segment 348): “검정을 통과함” drops “our.” As a result label, it no longer explicitly limits the pass to the authors' test.  
  Proposed fix: 우리가 실시한 검정을 통과함
- **F34** (major, segment 354): “비트코인이 느려진 적이 있습니다” makes a drop in speed the condition, instead of asking about fees during slow network operation.  
  Proposed fix: [비트코인 네트워크가 느리게 작동한 때가 있었습니다. 그때 수수료가 올랐을까요?]
- **F35** (major, segment 369): “비트코인이 느려진 적이 있습니다” makes a drop in speed the condition, instead of asking about fees during slow network operation.  
  Proposed fix: [비트코인 네트워크가 느리게 작동한 때가 있었습니다. 그때 수수료가 올랐을까요?]
- **F36** (major, segment 376): “그 구간이 가진 비트코인” and “가진 양의 열 배를 지출했다” make a size band sound like an owner that spends bitcoin. The measure compares two amounts of bitcoin classified in the same band.  
  Proposed fix: 특정 금액 구간에서 한 해 동안 지출된 비트코인 양을 그 구간에 속한 전체 비트코인 양으로 나눈 값입니다. 10이면 한 해 동안 지출된 양이 그 구간에 속한 비트코인 양의 열 배라는 뜻입니다.
- **F37** (critical, segment 384): “그 기간 동안” omits the 2014–25 period. The title leaves Bitcoin unnamed, and “그 정도가 줄었습니다” does not clearly say it was the gap that narrowed.  
  Proposed fix: [2014–25년에는 금액이 큰 비트코인 코인이 작은 코인보다 더 많이 지출되었지만, 최근에는 그 격차가 줄었습니다]
