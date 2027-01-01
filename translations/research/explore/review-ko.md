# Translation review: /ko/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9034d2c1a6ec23421e2cc064adc33868a4e20b1396bc17be2211eac8e4280032`; 16233 tokens in, 9582 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to preserve what was counted, distinguish measured activity from payments, and avoid specifying a statistical measure where the English leaves it open.

## Findings

- **F1** (major, segment 26): “상대 연구의 설명” turns a neutral source label into a claim that the text is the other study’s explanation. “상대 연구” can also suggest an opposing study.  
  Proposed fix: 해당 연구에서:
- **F2** (major, segment 37): “한 간격 크기에서는” does not tell a reader encountering the finding on its own what the interval refers to. It is the spacing between values that count as round.  
  Proposed fix: 2025년에는 딱 떨어지는 기준값 사이에 한 가지 간격을 적용했을 때 달러로 딱 떨어지는 금액이 비트코인으로 딱 떨어지는 금액보다 더 흔했습니다. 더 촘촘한 간격을 적용했을 때는 그 반대였습니다.
- **F3** (major, segment 39): The first use of “지출됩니까” lacks the required gloss. In Korean, it can be read as paying for something rather than moving bitcoin.  
  Proposed fix: 비트코인은 예전보다 더 많이 지출됩니까, 아니면 덜 지출됩니까? 여기서 지출은 비트코인이 옮겨졌다는 뜻이며, 반드시 지불을 뜻하지는 않습니다.
- **F4** (critical, segment 40): “이미 존재하던 비트코인 양에 견준 지출량” explicitly makes the second finding a ratio to the existing stock. The English says less of the already-existing bitcoin was spent without specifying whether “less” refers to an amount or a share.  
  Proposed fix: 반면 이미 존재하던 비트코인은 더 적게 지출되었습니다.
- **F5** (major, segment 40): “작은 코인” is the first use of “코인” and lacks the required gloss. Korean readers may take it to mean a type of cryptocurrency rather than a separate piece of bitcoin.  
  Proposed fix: 2023–25년에 비트코인의 작은 코인(코인은 비트코인의 개별 조각입니다)은 2013–16년의 같은 나이 코인보다 더 자주 지출되었습니다.
- **F6** (critical, segment 50): “초과 건수” specifies a difference in raw counts. The English reports a much smaller excess at round values in the other currencies without specifying a raw-count measure.  
  Proposed fix: 유로, 엔, 파운드, 위안으로 딱 떨어지는 값이 주변 값보다 더 자주 나타나는 정도는 달러의 경우보다 훨씬 작았습니다.
- **F7** (major, segment 53): “기록에 들어온” can sound like the coins entered a research dataset rather than that they arrived on Bitcoin. “당시 예상치” can also suggest that the 2025 comparison used the earlier period’s expected count, which the English does not say.  
  Proposed fix: 2015년부터 네 해 동안 비트코인에서는 코인이 새로 기록된 지 약 한 시간 뒤에 지출된 코인 수가 예상보다 많았습니다. 2025년에 이르러서는 그 초과분이 조금만 남았습니다.
- **F8** (major, segment 55): “코인일수록 키가 더 많은 잠금을 쓸까요” makes the coins the users of the locks. The question is about the locking conditions attached to the coins.  
  Proposed fix: 비트코인에서 금액이 큰 코인에는 키가 더 많은 잠금 조건이 붙어 있을까요?
- **F9** (major, segment 57): “비중보다 큰 몫의 수수료를 부담했을까요” leaves the comparison share unnamed and can imply that the pieces themselves bore or paid the fees. The question is about the share of fees attributed to those pieces.  
  Proposed fix: 작은 조각으로 나뉜 비트코인에 배정된 수수료의 비중은 그 조각들이 전체 비트코인에서 차지하는 비중보다 컸을까요?
- **F10** (major, segment 59): “작은 코인이 가진 가치” loses the distinction between “tiny” and “small” and can suggest market value rather than the amount the coins contain. “서명은 … 더 비쌀까요” also leaves unclear that the comparison concerns the fee if the new signatures were used.  
  Proposed fix: 새 비트코인 서명을 사용한다면 수수료가 아주 작은 코인에 담긴 금액보다 더 클까요?
- **F11** (major, segment 64): “트랜잭션은 … 가치에서 … 수수료로 내주었습니다” makes the transactions sound like parties surrendering value. The finding compares the share of transaction value represented by fees.  
  Proposed fix: 2012년부터 2025년까지 비트코인 트랜잭션의 가치에서 수수료가 차지한 비중은 소액 트랜잭션에서 고액 트랜잭션보다 훨씬 컸습니다.
- **F12** (major, segment 65): “소액 트랜잭션이 … 수수료로 내주었다” makes the measured transactions sound like paying parties, blurring the distinction from the hypothesized payments in the next sentence. “소액 결제” also departs from the fixed term for “small payments,” “소액 지불.”  
  Proposed fix: 그 연구에서는 소액 트랜잭션의 가치에서 수수료가 차지한 비중이 고액 트랜잭션보다 훨씬 컸습니다. 이는 이 연구 결과를 설명할 수 있는 또 다른 가능성, 즉 수수료가 오르면서 소액 지불이 비트코인 밖에서 이루어지게 되었을 가능성과 관련이 있습니다. 두 연구 모두 이 가능성을 검증하지 않습니다.
- **F13** (major, segment 67): “코인의 나이” switches from outputs to coins. “Their age” refers to the age of the outputs under 0.01 BTC.  
  Proposed fix: 출력이 생성된 뒤 지난 시간을 고려했을 때, 두 주 단위로 나눈 기간 중 수수료율이 가장 낮았던 기간에 0.01 BTC 미만의 출력이 더 자주 지출됩니까?
- **F14** (major, segment 68): “타임스탬프 이동” can be read as moving the timestamp itself rather than a shift in the time recorded on a block. “속도 저하” also leaves what slowed unspecified.  
  Proposed fix: 같은 블록과 같은 두 주 단위의 난이도 기간을 사용해, 여기서는 난이도 재설정 시점에 블록이 나오는 속도가 느려졌는지, 블록에 기록된 시각(타임스탬프)에 변화가 있었는지 검증합니다.
- **F15** (critical, segment 69): “평소보다 많은 지출” can mean a larger amount of bitcoin spent or higher expenditure. “Extra spends” is a count of spending events. “곧 여섯 블록” also makes the time and block count sound exactly interchangeable, although the question distinguishes them.  
  Proposed fix: 비트코인에서는 한때 코인이 들어온 지 약 한 시간 뒤, 블록으로는 여섯 개가 지난 무렵에 지출된 코인 수가 예상보다 많았습니다. 블록 여섯 개가 나오는 데 한 시간 넘게 걸려도 이런 증가가 나타날까요? 그렇다면 블록 여섯 개가 지난 시점일까요, 한 시간이 지난 시점일까요, 아니면 둘 다 아닐까요?
- **F16** (major, segment 71): “각 수수료를 금액에 따라 나눌 때” says only that the allocation depends on some amount. It does not state that each fee is divided in proportion to the value in the coins.  
  Proposed fix: 이 연구는 다른 질문을 던집니다. 각 수수료를 코인에 담긴 금액에 비례해 나누면, 크기가 다른 코인에 수수료가 어떻게 배분됩니까?
- **F17** (critical, segment 72): “보유된 비트코인에서 그 코인이 차지하는 비중” does not specify that the comparison is with the share of the total bitcoin amount contained in those coins, not their share of the coin count. “금액에 따라” also leaves the proportional allocation rule implicit.  
  Proposed fix: 다른 연구가 검증한 해들에는 각 수수료를 코인에 담긴 금액에 비례해 나누었을 때, 0.01비트코인 미만인 코인에 배정된 수수료 비중이 그 코인에 담긴 비트코인 양이 전체 보유 비트코인 양에서 차지하는 비중보다 훨씬 컸습니다.
- **F18** (major, segment 74): “반복 금액” does not clearly identify amounts received repeatedly at one address. “비트코인 수량” also departs from the fixed “비트코인 양” and can suggest a count rather than an amount.  
  Proposed fix: 이 연구는 다른 질문을 던집니다. 같은 주소로 여러 번 들어온 금액을 추적해, 가격이 크게 변할 때 달러 가치가 일정하게 유지되는지, 아니면 비트코인 양이 일정하게 유지되는지 살펴봅니다.
- **F19** (major, segment 75): “주변 금액보다 … 더 많이 놓였다” obscures the comparison of frequencies, and “반복 금액” does not clearly identify the repeated arrivals being tested.  
  Proposed fix: 그 연구에서는 10,000달러 미만의 개별 금액이 바로 아래나 위의 값보다 달러로 딱 떨어지는 값에서 더 자주 나타났습니다. 이 연구는 개별 금액 하나로는 알 수 없는 것을 검증합니다. 같은 주소로 여러 번 들어온 금액이 가격 변동 뒤에도 달러 가치를 유지하는지 살펴봅니다. 어느 결과도 다른 결과를 확인해 주지 않습니다.
- **F20** (major, segment 76): “정기적인 결제” narrows “recurring payments” to payments made on a regular schedule. “반복 금액” and “결제” also obscure the distinction between amounts observed repeatedly and payments, for which the glossary requires “지불.”  
  Proposed fix: 첫 번째 연구는 가격이 변할 때 반복해서 이루어지는 지불이 달러 기준으로 고정되는지, 비트코인 기준으로 고정되는지 답하지 않은 채로 남겼습니다. 이 연구는 같은 주소로 여러 번 들어온 금액을 검증해 그 질문을 간접적으로 다룹니다. 그 금액이 실제 지불에 해당했는지는 이 연구로 확인되지 않습니다.
- **F21** (major, segment 79): “가치에서 더 큰 비중을 수수료로 내주는 트랜잭션” describes transactions as surrendering value, rather than asking whether fees make up a larger share of the value of those transactions.  
  Proposed fix: 달러로 딱 떨어지는 금액이 들어 있는 트랜잭션은 총가치가 같은 다른 트랜잭션보다 총가치에서 수수료가 차지하는 비중이 더 큽니까?

## Could not verify

- Segment 40: The English alone does not resolve whether “less of the bitcoin that already existed” means a smaller absolute amount or a smaller share of the existing stock.
- Segment 50: The English alone does not identify whether the excess at the round values is expressed as a raw count or a normalized measure.
