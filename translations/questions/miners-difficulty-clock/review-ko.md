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
