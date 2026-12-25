# Translation review: /ko/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9bdcd2ec1824ec2a10a34a7fdb509c9e27a9eb908ae4a83e44eb33edf8a66946`; 11844 tokens in, 4272 out; about $0.03.

## Verdict

Only after the fixes below. The Korean needs to distinguish how often bitcoin moved from how quickly a transfer happened, and the standalone description must not complete a claim cut off in the supplied English.

## Findings

- **F1** (major, segment 1): In the standalone title, “더 빨리 움직이나요?” can be read as asking whether transfers finish faster. The study compares how often bitcoin moved.  
  Proposed fix: 금액이 큰 비트코인 코인은 작은 코인보다 더 자주 옮겨집니까?
- **F2** (major, segment 2): The standalone description leaves “지출되었습니다” open to the ordinary reading of money being spent on purchases. The gloss in the body does not travel with this text. The wording “100 비트코인 이상 코인” also does not clearly state that the threshold applies to the amount in each coin.  
  Proposed fix: 열두 해 동안, 코인(비트코인의 개별 조각) 하나에 100 비트코인 이상이 담긴 경우 그 비트코인의 지출 빈도는 가장 작은 코인에 담긴 비트코인의 지출 빈도의 약 39배였습니다. 여기서 ‘지출’은 비트코인이 옮겨졌다는 뜻이며, 반드시 지불을 뜻하지는 않습니다.
- **F3** (critical, segment 2): The English ends at “Big coins still”. The Korean adds a complete finding, “그래도 큰 코인이 더 빨리 움직였습니다.” Segment 8 contains a similar sentence, but it does not establish what the missing description text says.  
  Proposed fix: 완전한 영어 원문을 확인하기 전에는 ‘격차는 최근 줄었습니다.’에서 설명을 끝냅니다.
- **F4** (major, segment 5): “더 빨리 움직이나요?” can ask about the speed of an individual transfer rather than how often bitcoin moved.  
  Proposed fix: 금액이 큰 비트코인 코인은 작은 코인보다 더 자주 옮겨집니까?
- **F5** (critical, segment 8): “격차는 최근 훨씬 작아졌습니다” places the narrowing in the recent period. The English says the gap observed in that period was much smaller, without specifying when the narrowing took place.  
  Proposed fix: 최근 기간에는 그 격차가 훨씬 작았습니다.
- **F6** (major, segment 8): “큰 코인이 더 빨리 움직였습니다” can be read as a finding about transfer speed. Here “moved faster” sums up the difference in frequency just described.  
  Proposed fix: 그래도 금액이 큰 코인이 더 자주 옮겨졌습니다.
- **F7** (major, segment 9): “확립하지 못한 것” suggests the study tried and failed to establish something. The heading marks what readers cannot conclude from the study, not a failed research objective.  
  Proposed fix: 이 연구만으로는 결론 내릴 수 없는 점
- **F8** (major, segment 12): “큰 보유자” does not clearly mean people who hold large amounts of bitcoin; it can suggest prominent or large-scale actors. That distinction matters because a coin’s size does not identify its holder.  
  Proposed fix: 금액이 큰 코인이 옮겨지는 것과 비트코인을 많이 보유한 사람이 비트코인을 지출하는 것은 같은 일이 아닙니다.
- **F9** (major, segment 13): The cited study title, “In 2014–25, big coins were spent more, but less so lately”, is left in English only. A citation to the project’s own page must also give the Korean title in square brackets.  
  Proposed fix: 2026년 12월 14일자 연구 <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25년에 금액이 큰 비트코인 코인은 더 자주 지출됐지만, 최근에는 그 차이가 더 작았습니다]를 바탕으로 작성했습니다.

## Could not verify

- The intended ending of the English description in segment 2, which stops after “Big coins still”.
