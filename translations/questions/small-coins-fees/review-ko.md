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

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to explain what a coin is, and the text needs to make clear that the bitcoin share was averaged separately for each year. The offer also needs to preserve what is being tested and what the client receives.

- **F8** (major, segment 2): In the standalone description, “0.01 비트코인 미만 코인” leaves “코인” unexplained. A reader may take it to mean a type of cryptocurrency rather than a separate piece of bitcoin whose amount is below the cutoff.  
  Proposed fix: 2025년에 비트코인의 개별 조각인 코인 가운데 하나에 담긴 비트코인 양이 0.01 비트코인 미만인 것들에 비트코인 수수료의 약 57%가 배정되었지만, 그해 이 코인들이 비트코인 전체에서 차지한 비중은 반 퍼센트 미만이었습니다.
- **F9** (major, segment 8): “사전에 검정한” makes the generic “tested in advance” sound like a formal statistical test, which the English does not specify.  
  Proposed fix: Replace “사전에 검정한” with “사전에 점검한”.
- **F10** (major, segment 8): “그 트랜잭션이 지출한 코인들” casts the transaction as the spender and can suggest a payment. The source identifies the coins moved in that transaction; it does not classify the movement as a payment.  
  Proposed fix: Replace “각 수수료는 그 트랜잭션이 지출한 코인들에 코인 가치에 비례해 나누어졌습니다” with “각 수수료는 해당 트랜잭션에서 지출된 코인들에 각 코인의 가치에 비례해 나누어 배정되었습니다”.
- **F11** (critical, segment 8): “매년 평균으로” can be read as an average across years. The source says that the share was averaged separately within each year and was below half a percent in each.  
  Proposed fix: 이 코인들이 비트코인 전체에서 차지한 비중을 해마다 따로 평균 내면, 어느 해든 반 퍼센트 미만이었습니다.
- **F12** (major, segment 13): “확인해 보고 싶으신가요?” asks whether readers want to try checking for themselves. The English asks whether they want the same question tested under a different period or cut of the data, without making them the ones who do the testing.  
  Proposed fix: 다른 기간을 대상으로 하거나 데이터를 다른 기준으로 나누어 같은 분석을 해 드릴까요?
- **F13** (major, segment 14): “블록체인에 대해” makes the blockchain the subject of every analysis. The English identifies the public Bitcoin blockchain as the data source.  
  Proposed fix: 공개 비트코인 블록체인의 데이터를 바탕으로 분석마다 질문 하나를 다룹니다.
- **F14** (major, segment 14): “짧은 방법 설명” could mean an explanation bundled into the results. The English lists a short method note as a deliverable alongside data and code; the glossary term is “방법론 노트”.  
  Proposed fix: Replace “짧은 방법 설명” with “짧은 방법론 노트”.
