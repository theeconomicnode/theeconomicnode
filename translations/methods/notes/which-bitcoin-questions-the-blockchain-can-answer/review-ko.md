# Translation review: /ko/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `eb80771e9605a58c3126561c77fae815a0b2601413a3a4f489f61c43a341ef32`; 8768 tokens in, 6102 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what the data shows and what is only suspected, and clarify several passages that describe the scope or limits of the methods.

## Findings

- **F1** (major, segment 1): “비트코인 질문, 블록체인으로 답할 수 있을까” turns the instruction to check a question into a rhetorical question.  
  Proposed fix: 비트코인에 관한 질문에 블록체인 기록으로 답할 수 있는지 확인하기
- **F2** (major, segment 2): “연구 설계 전 활용법” presents generic guidance instead of describing how the authors use the map before designing a study. “온체인 주장에 적용하는 법” also leaves out the explicit scope of “any on-chain claim.”  
  Proposed fix: 비트코인 공개 기록으로 답할 수 있는 질문과 답할 수 없는 질문을 네 가지 한계로 나누어 살펴보고, 우리가 연구를 설계하기 전에 이 분류를 어떻게 활용하는지, 그리고 어떤 온체인 주장에든 이를 어떻게 적용할 수 있는지 설명합니다.
- **F3** (major, segment 5): “온체인 데이터에 따르면” only attributes a statement to the data; it does not preserve the quoted assertion that the data shows something. That assertion is what the note asks readers to check.  
  Proposed fix: “온체인 데이터가 보여 준다”
- **F4** (critical, segment 29): “상장 기업” and “비상장 기업” make exchange listing the dividing line. The English distinguishes public from private companies, so the translation extends the exclusion to all unlisted companies, including ones that may be publicly held.  
  Proposed fix: 외부 증거가 이를 보완할 수 있을 때도 있습니다. 예를 들어 공개기업이 자체적으로 공시한 내용은 그 기업이 무엇을 보유하고 있는지 알려 줄 수 있습니다. 그러나 그런 증거를 체인상의 특정 활동과 연결하려면 독립적인 근거가 필요하며, 그런 연결이 불가능할 수도 있습니다. 개인이나 비공개기업에 대해서는 그런 연결을 하지 않습니다.
- **F5** (major, segment 32): “코인 스톡 전체를 나이와 크기별로” leaves the quantity being reconstructed unclear. The English means all coins that existed on a given past date, broken down by their age and amount.  
  Proposed fix: 하지만 과거의 특정 날짜에 존재했던 코인 전체를 코인의 나이와 금액별로 재구성하기에는 부족합니다.
- **F6** (major, segment 33): In “금액의 크기에 맞춰 조정되는 비트코인 기준 딱 떨어지는 금액 검정,” the modifier can be read as adjusting the amounts themselves. It is the test that scales with the size of the amount.  
  Proposed fix: 비트코인 기준으로 딱 떨어지는 금액을 검정하되 검정 방식을 금액의 규모에 맞추려면, 이 연구에서 추출한 데이터에 없는 정보가 필요합니다. 따라서 새로 스캔하기 전까지는 질문의 그 부분을 검정하지 못한 상태로 남겨 둡니다.
- **F7** (major, segment 34): “가진 데이터를 무리하게 늘려 쓰는” can be read as expanding the dataset. The English says not to push the existing data beyond what it can support.  
  Proposed fix: 질문에 더 많은 데이터가 필요하면, 가진 데이터만으로 무리하게 답을 내려 하지 않고 스캔을 계획합니다.
- **F8** (major, segment 36): “외부 가격 계열” does not clearly identify a time series and can be read as a category of prices. The method requires a series of prices over time.  
  Proposed fix: 달러에 관한 질문에는 모두 외부 출처의 가격 시계열이 필요합니다.
- **F9** (major, segment 37): “국지적인 모습” can suggest a geographically limited view. Here “local” means specific to the individual node.  
  Proposed fix: 한 노드의 mempool은 그 노드가 현재 파악하고 있는 대기 트랜잭션만 보여 줄 뿐, 완전한 과거 기록은 아닙니다.
- **F10** (major, segment 40): “각 출력을 그날의 종가에 맞추기” can mean that output amounts are adjusted to fit the closing price. The study associates each output with that day's closing price.  
  Proposed fix: 연구 #1은 각 출력을 해당 날짜의 종가와 연결하므로,
- **F11** (major, segment 40): “놓친 탐지이고 일부는 다른 활동입니다” obscures the contrast between missed detections and an actual difference in activity between the two groups of days.  
  Proposed fix: 이 격차에는 탐지 누락과 실제 활동의 차이가 모두 반영되어 있습니다.
- **F12** (critical, segment 40): “구분할 수 있을 것입니다” presents separation as an expected result of using finer-grained prices. The English “could” presents it as a possibility.  
  Proposed fix: 일별 가격으로는 두 요인을 완전히 구분할 수 없지만, 시간별 또는 블록별 가격을 쓰면 완전히 구분할 수도 있습니다.
- **F13** (critical, segment 42): “의심될 뿐인가” can mean that the existence of the limit is doubted. “Only suspected” means there is reason to think the limit exists, but it has not been demonstrated.  
  Proposed fix: 한계가 확인되었는가, 있을 것으로 짐작할 뿐인가
- **F14** (critical, segment 43): “데이터가 만들어지는 방식 때문에 의심될 뿐입니다” can read as saying that the way the data is made gives reason to doubt the limit. In the English, it gives reason to suspect the limit exists, without demonstrating it.  
  Proposed fix: 그 밖의 한계는 데이터가 만들어지는 방식으로 보아 있을 것으로 짐작할 뿐입니다. 한계가 있을 것으로 짐작된다는 점은 지표를 신뢰하기 전에 검증해 볼 이유이지, 질문을 버릴 이유가 아닙니다. 우리는 마주친 한계마다 그 종류와 실제로 확인했는지 아니면 있을 것으로 짐작할 뿐인지를 내부 기록에 남겨 계속 갱신하고, 새 연구를 설계하기 전에 그 기록을 읽습니다.
- **F15** (major, segment 45): “온체인 데이터에 따르면” again replaces an assertion about what the data shows with a general attribution to the data, changing which claims the exercise targets.  
  Proposed fix: “온체인 데이터가 보여 준다”

## Could not verify

Nothing listed.
