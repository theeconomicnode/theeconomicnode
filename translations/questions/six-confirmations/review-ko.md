# Translation review: /ko/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `63b6d13fafe4d20ac4924c874cf011b32743b72e8602ac092be45459564aed48`; 11919 tokens in, 4093 out; about $0.03.

## Verdict

Only after the fixes below. The description and main finding compare the one-hour mark with the time around arrival, rather than with the times just before and after the one-hour mark. The translation also needs to distinguish Bitcoin’s six confirmations from six separate checks and preserve the timing of the later finding.

## Findings

- **F1** (major, segment 1): “여섯 번의 확인” can read as six separate checks. The standalone title does not tell a general reader that the count starts with the block that records the transaction.  
  Proposed fix: 비트코인에서 사람들은 트랜잭션이 기록된 블록을 포함해 블록이 여섯 개 쌓일 때까지 기다립니까?
- **F2** (critical, segment 2): “도착하기 직전이나 직후보다” compares the one-hour mark with times just before or after arrival. The comparison is with times just before or after the one-hour mark, as the complete sentence in segment 8 makes clear.  
  Proposed fix: 2015년부터 2018년까지, 도착한 지 약 한 시간(블록 여섯~일곱 개가 추가되는 시간)이 지났을 때 지출된 비트코인 코인이 그보다 조금 이르거나 늦은 시점에 지출된 코인보다 많았습니다.
- **F3** (major, segment 2): In the standalone description, “지출된 비트코인 코인” can be read as bitcoin paid to someone or as whole bitcoins. The finding counts separate pieces that moved, regardless of whether a payment took place.  
  Proposed fix: In the corrected sentence, use “지출된(옮겨진) 비트코인 코인(비트코인의 개별 조각)” at first mention.
- **F4** (major, segment 5): “여섯 번의 확인” again sounds like six separate checks rather than a count of blocks. Use the same wording as in the page title.  
  Proposed fix: 비트코인에서 사람들은 트랜잭션이 기록된 블록을 포함해 블록이 여섯 개 쌓일 때까지 기다립니까?
- **F5** (major, segment 6): “다른 곳으로 옮겨짐” suggests that a coin must move to a different destination to count as spent. The glossary requires only that it moved.  
  Proposed fix: 코인은 아직 지출되지 않은 비트코인의 개별 조각입니다. 여기서 ‘지출되다’는 ‘옮겨지다’라는 뜻이며, 반드시 누군가에게 지불했다는 뜻은 아닙니다.
- **F6** (critical, segment 8): “도착하기 직전이나 직후보다” attaches the comparison to arrival. The study compares the number of coins spent at about one hour with the numbers spent at nearby times on either side of that mark.  
  Proposed fix: 2015년부터 2018년까지, 도착한 지 약 한 시간(블록 여섯~일곱 개가 추가되는 시간)이 지났을 때 지출된 코인이 그보다 조금 이르거나 늦은 시점에 지출된 코인보다 많았습니다.
- **F7** (critical, segment 8): “2022년부터 2025년에는 이 솟아오름이 대부분 사라졌습니다” can place the decline within 2022–2025. The English says that the excess was already mostly gone by the period examined.  
  Proposed fix: 2022년부터 2025년까지의 기간에는 도착한 지 약 한 시간 뒤에 지출된 코인이 앞뒤 시점보다 많았던 현상이 이미 대부분 사라진 상태였습니다.
- **F8** (major, segment 10): “여섯 번의 확인이 충분한지” can be read as asking whether six separate checks are enough, rather than whether six blocks counted from the block recording the transaction are enough.  
  Proposed fix: 트랜잭션이 기록된 블록을 포함해 블록이 여섯 개 쌓이면 충분한지도 블록체인은 알려 주지 않습니다.
- **F9** (major, segment 12): “지불이 언제 확정된 것으로 보는지” makes the payment the grammatical subject of “보는지” and does not clearly distinguish a payment being considered final from an individual confirmation.  
  Proposed fix: 비트코인에는 지불을 언제 최종적으로 확정된 것으로 간주할지 정하는 규칙이 없습니다.

## Could not verify

- The English description in segment 2 is cut off after “than just before o”. Segment 8 supplies the apparent completion of the comparison, but the exact ending of the description cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to make clear that it counts separate pieces of bitcoin moved, not bitcoins paid, and the body and offer need to preserve the comparison, the scope of a possible follow-up, and the promised deliverables.

- **F10** (major, segment 2): In the standalone description, “지출된 비트코인 코인” can read as whole bitcoins used for payment. The English counts separate pieces of bitcoin that were moved, whether or not anyone was paid. “이는” also leaves the reader to infer that what faded was the excess over the nearby times.  
  Proposed fix: 2015년부터 2018년까지 비트코인의 개별 조각인 코인 가운데, 도착한 지 약 한 시간(블록이 여섯 개에서 일곱 개 추가되는 시간) 뒤에 지출된(옮겨진) 코인이 그 직전이나 직후에 지출된 코인보다 많았습니다. 이 차이는 이후 대부분 사라졌습니다.
- **F11** (major, segment 8): “2022년부터 2025년에는 이 솟아오름” does not clearly mark 2022 to 2025 as the later comparison period, and “솟아오름” can sound like a general rise over time rather than the excess at about one hour compared with the times just before and after.  
  Proposed fix: 2022년부터 2025년까지의 기간에는 이 차이가 이미 대부분 사라진 상태였습니다.
- **F12** (major, segment 13): “데이터를 다르게 나눈 방식으로도” suggests testing by a different data-partitioning method. “A different cut of the data” refers to the data selected for the follow-up test, not the method used to divide it.  
  Proposed fix: 다른 기간을 대상으로 하거나 데이터를 다른 기준으로 골라서도 같은 분석을 해 보고 싶으신가요?
- **F13** (major, segment 14): “비트코인의 공개 블록체인에 대해” makes the blockchain the topic of the analyses. The English identifies it as the data source for analyses that each address one question.  
  Proposed fix: 비트코인의 공개 블록체인 데이터를 바탕으로 질문 하나를 다루는 분석을 해 드립니다.
- **F14** (major, segment 14): “짧은 방법 설명” promises a brief explanation, not the short methods note listed as a deliverable alongside the data and code. The glossary term is “방법론 노트”.  
  Proposed fix: 집중 분석은 질문 하나를 명시한 방법 하나로 다루며, 짧은 방법론 노트와 데이터, 코드를 함께 드립니다.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 14] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to make clear what was counted, the later observation period needs to be unambiguous, and the service description needs to say clearly that the method is stated.

- **F15** (major, segment 2): Read on its own, “도착하고 … 지출된 비트코인 코인” does not tell readers what a coin is or where it arrived, and “지출된” can sound like a payment rather than a movement. “그 추가분” can then sound like bitcoin that disappeared, rather than a difference between coin counts.  
  Proposed fix: 2015년부터 2018년까지 비트코인의 개별 조각인 코인 가운데, 블록체인에 새로 기록된 뒤 약 한 시간(블록이 여섯 개에서 일곱 개 추가되는 시간)이 지나 지출된(다른 곳으로 옮겨진) 코인이 그 직전이나 직후에 지출된 코인보다 더 많았습니다. 여러 해 뒤에는 이 코인 수의 차이가 대부분 사라졌습니다.
- **F16** (major, segment 8): “2022년부터 2025년에는” does not clearly identify 2022 through 2025 as the later observation period. The English says that by that period most of the excess was already gone, not that it disappeared over those years.  
  Proposed fix: 2022년부터 2025년까지의 기간에는 지출된 코인 수의 차이가 이미 대부분 사라져 있었습니다.
- **F17** (major, segment 14): “질문 하나를 명시한 방법 하나로” can read as ‘using a method that states one question.’ The English says that the analysis addresses one question and that the method itself is stated.  
  Proposed fix: 집중 분석에서는 질문 하나를 다루고, 그 질문에 사용하는 방법 하나를 명시합니다. 짧은 방법론 노트, 데이터, 코드를 함께 제공합니다.
