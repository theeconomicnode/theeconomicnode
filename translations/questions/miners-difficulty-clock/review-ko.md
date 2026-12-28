# Translation review: /ko/questions/miners-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e2e4f567ff86d79a0ab57396b42a510f6be8561b74169395aba8a89c456a88b0`; 11901 tokens in, 4182 out; about $0.03.

## Verdict

Only after the fixes below. The translation weakens the question about manipulation and shifts the cited title’s hypothetical claim into the past. The description also omits an unfinished limitation; obtain the complete English sentence and translate it before publishing.

## Findings

- **F1** (major, segment 1): “난이도 조정을 이용하나요?” asks whether miners use the adjustment, not whether they deliberately exploit it to their advantage, as “game” implies.  
  Proposed fix: 비트코인 채굴자들은 난이도 조정 방식을 악용하나요?
- **F2** (critical, segment 2): The translation omits the limitation beginning “This cannot rule out is”. The English cuts off before identifying what cannot be ruled out, so the missing qualification cannot be translated faithfully from the supplied text.  
  Proposed fix: Obtain the complete English sentence and append its Korean translation using “다만 이 결과로는 …을 배제할 수 없습니다.” Replace the ellipsis with the limitation stated in the complete source before publishing.
- **F3** (major, segment 5): “난이도 조정을 이용하나요?” again reduces “game” to ordinary use, changing the question the page answers.  
  Proposed fix: 비트코인 채굴자들은 난이도 조정 방식을 악용하나요?
- **F4** (major, segment 6): “다른 곳으로 옮겨짐” makes spending sound as though it requires a different destination. The glossary defines it as movement, not necessarily a payment or a move to a different recipient.  
  Proposed fix: 코인은 아직 지출되지 않은 비트코인의 개별 조각입니다. 여기서 ‘지출되다’는 옮겨졌다는 뜻입니다.
- **F5** (major, segment 8): “검증한 절반” can read as the half of the data that was verified. “In the tested half” identifies the half used to run the test, not data that passed a verification step.  
  Proposed fix: 데이터의 두 부분 중 검정에 사용한 절반에서는
- **F6** (major, segment 12): “여전히 상황을 바꿨을 수” can make “still” sound temporal, as if the miner or group kept changing things. The English means that the network-wide result leaves open the possibility that one miner or group changed things.  
  Proposed fix: 그렇더라도 한 채굴자나 한 집단이 상황을 바꿨을 가능성은 있습니다.
- **F7** (critical, segment 13): “속도를 늦출 수 있었습니다” presents the ability to slow things down as a fact about the past. “Could slow it down together” states a hypothetical possibility; the next question separately asks whether it happened.  
  Proposed fix: 연구 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [비트코인 채굴자들이 함께 행동하면 블록이 발견되는 속도를 늦출 수 있습니다. 실제로 그랬을까요?]를 바탕으로 작성했습니다. 2026년 12월 17일.

## Could not verify

- Segment 2: What the result cannot rule out; the English sentence is truncated.
- Segment 13: Whether December 17, 2026 dates the cited study or the answer; the English does not explicitly attach the date to either.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 5, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The offer needs to distinguish a different selection of data from a different testing method, identify the blockchain as the data source, and name the deliverables and fee precisely.

- **F8** (major, segment 13): “데이터를 다르게 나눈 방식으로도 확인해 보고 싶으신가요?” makes the alternative sound like a different method of dividing the data. The English offers to run the same test on a different period or a different selection of data.  
  Proposed fix: 다른 기간을 대상으로 하거나 데이터를 다른 기준으로 골라 같은 검증을 진행해 드릴까요?
- **F9** (major, segment 14): “비트코인의 공개 블록체인에 대해” makes the blockchain the topic of the analysis rather than its data source.  
  Proposed fix: 비트코인의 공개 블록체인 데이터를 바탕으로 질문 하나를 다루는 분석을 해 드립니다.
- **F10** (major, segment 14): “짧은 방법 설명” promises a brief explanation rather than identifying the methods note as a deliverable. The glossary term is “방법론 노트”.  
  Proposed fix: 짧은 방법론 노트, 데이터, 코드를 함께 드립니다.
- **F11** (major, segment 15): “최종 범위와 비용” can refer to project costs generally. The English specifies the fee charged for the analysis, for which the glossary uses “수수료”.  
  Proposed fix: 최종 범위와 분석 수수료는 서면으로 합의합니다.

## Minimal-diff review, 2026-12-28

Segments [8, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 8 should make clear that the 74-second difference was in the recorded timestamps, and segment 14 should make clear that it is the method that is stated.

- **F12** (critical, segment 8): “약 74초 늦게 타임스탬프가 찍혔습니다” reads as saying that the act of timestamping occurred late. The measured difference was in the time recorded on the last block. “검증한 절반” can also suggest that the data in that half were verified, rather than that this was the half used for the test.  
  Proposed fix: 검사에 사용한 절반의 기간에서는 각 기간의 마지막 블록에 찍힌 타임스탬프가 예상보다 평균 약 74초 늦은 시각을 나타냈습니다.
- **F13** (major, segment 14): “질문 하나를 명시한 방법 하나로” can be read as “using one method that states one question.” The English says the analysis addresses one question using one method that is stated.  
  Proposed fix: 집중 분석에서는 명시된 방법 하나로 질문 하나를 살펴보고, 짧은 방법론 노트와 데이터, 코드를 함께 제공합니다.
