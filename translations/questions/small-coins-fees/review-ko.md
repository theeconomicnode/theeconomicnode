# Translation review: /ko/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `12a9b84fa5fdc7ff71ebacb9255877f08dafc7ca75c32c0aff902ccb57772b66`; 12070 tokens in, 5132 out; about $0.04.

## Verdict

Only after the fixes below. The Korean must distinguish fee allocation from actual payment, distinguish the share of fees from the share of all bitcoin, and preserve what was done in advance. The missing end of the English description also needs to be checked before publication.

## Findings

- **F1** (major, segment 6): The gloss in “아직 지출(다른 곳으로 옮겨짐)되지 않은” interrupts the negation and suggests that spending requires movement to a different destination. The intended distinction is that a spend is a movement, not necessarily a payment.  
  Proposed fix: 코인은 아직 지출되지 않은 비트코인 조각 하나입니다. 여기서 ‘지출되다’는 코인이 옮겨진다는 뜻이며, 반드시 누군가에게 지불된다는 뜻은 아닙니다.
- **F2** (critical, segment 8): “사전에 정한 다섯 해” says that the years were selected in advance. In “five years tested in advance,” the timing is attached to the testing, though the English does not make clear whether the tests were performed or specified in advance. These are different claims about the study design.  
  Proposed fix: If the testing itself took place in advance, use “사전에 검정한 다섯 해 각각에 대해”. If the tests were specified in advance, use “사전에 정해 둔 검정을 적용한 다섯 해 각각에 대해”.
- **F3** (major, segment 10): “큰 보유자” can describe the size or prominence of the holder rather than how much bitcoin the holder owns.  
  Proposed fix: 비트코인 보유량이 많은 보유자
- **F4** (critical, segment 10): “누구의 돈이 어떤 수수료를 냈는지” can be read as saying the study cannot match known payers to particular fees. The English says the study cannot identify whose money paid any individual fee.  
  Proposed fix: 이 연구로는 어느 수수료에 대해서도 누구의 돈으로 지불됐는지 알 수 없습니다.
- **F5** (major, segment 12): “수수료가 어디에 떨어지는지” is a literal rendering of “where fees fall” that does not convey allocation by coin size. “작은 보유자” likewise does not clearly mean holders who own relatively little bitcoin.  
  Proposed fix: 이 발견은 코인 크기별로 수수료가 어떻게 배정됐는지를 보여 줍니다. 비트코인 보유량이 적은 보유자가 수수료를 더 많이 냈다는 뜻은 아닙니다.
- **F6** (critical, segment 12): “비트코인은 코인이 놓여 있는 동안 셉니다” does not identify the quantity being measured and can be read as counting coins. The comparison is between fees measured when coins are spent and the amount of bitcoin measured while coins remain unspent.  
  Proposed fix: 차이의 일부는 집계 방식에서 비롯될 수 있습니다. 수수료는 코인이 지출될 때 집계하고, 비트코인 양은 코인이 지출되지 않은 채 남아 있는 동안 집계합니다.
- **F7** (critical, segment 13): “가치보다 훨씬 많은 수수료를 담습니다” implies that the fees contained in small coins exceed the coins’ own value. The study title compares small coins’ share of fees with their share of all bitcoin.  
  Proposed fix: 연구 <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [비트코인에서 작은 코인에 배정된 수수료의 비중은 이 코인들이 전체 비트코인에서 차지하는 비중보다 훨씬 큽니다]를 바탕으로 작성했습니다. 2026년 12월 24일.

## Could not verify

- Segment 2: The English description ends mid-sentence at “That shows where”. The Korean omits that fragment, and the intended ending cannot be checked without the complete English.
- Segment 8: The supplied material does not establish whether the tests were performed in advance or specified in advance.
