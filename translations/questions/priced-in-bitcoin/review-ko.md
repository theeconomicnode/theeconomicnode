# Translation review: /ko/questions/priced-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `55c4f74a917898626fd981b04d1f4bf86fe64f0c86aff67942e609b64c552538`; 11956 tokens in, 4298 out; about $0.03.

## Verdict

Publish as a labelled translation only after the fixes below and a check against the complete English description. As supplied, the description drops the comparison behind the weak hint, and the body does not always make clear what was counted or how the two tests can be compared.

## Findings

- **F1** (critical, segment 2): “딱 떨어지는 달러 금액이 더 흔했습니다” does not say what round dollar amounts were more common than. The supplied English cuts off at “than round fig”; segment 8 identifies the comparison as round amounts at large bitcoin steps.  
  Proposed fix: Restore the full English description before finalizing. Based on segment 8, the known comparison can read: “비트코인 블록체인만으로는 무엇의 가격이 어떤 통화로 매겨졌는지 알 수 없습니다. 약한 단서만 있습니다. 2025년 100달러 미만 금액 가운데 달러로 딱 떨어지는 금액은 비트코인 기준으로 큰 간격의 배수에 해당하는 금액보다 더 흔했습니다.”
- **F2** (major, segment 6): “지출(다른 곳으로 옮겨짐)되지 않은” interrupts the verb with a gloss that suggests the coin must go to a different destination. The definition is about whether it has moved, not where it went or whether it was used for a payment.  
  Proposed fix: 코인은 아직 지출되지 않은 비트코인 조각 하나입니다. 여기서 ‘지출되다’는 옮겨졌다는 뜻이며, 반드시 지불이 이루어졌다는 뜻은 아닙니다.
- **F3** (major, segment 8): “큰 비트코인 단위의 딱 떨어지는 금액” can be read as amounts in a larger bitcoin denomination, and “작은 단위에서는” does not clearly say that the smaller spacing applies to the bitcoin side of the comparison.  
  Proposed fix: 2025년 100달러 미만 금액 가운데 달러로 딱 떨어지는 금액은 비트코인 기준으로 큰 간격의 배수에 해당하는 금액보다 더 흔했습니다. 비트코인 기준으로 간격을 작게 잡았을 때는 그렇지 않았습니다.
- **F4** (critical, segment 8): “깔끔한 집계가 아닙니다” can suggest the count was messy or poorly done. The limitation is that the two tests were constructed differently, so their counts were not made on the same basis.  
  Proposed fix: 두 검사는 방식이 달라 같은 기준으로 집계한 결과는 아닙니다.
- **F5** (major, segment 10): “블록체인의 금액을 세며” can be read as counting up the money to obtain a total. The study counts occurrences of recorded amounts, including change it cannot distinguish from payments.  
  Proposed fix: 연구는 블록체인에 기록된 금액이 나타난 횟수를 집계하며, 지불과 구분할 수 없는 거스름돈도 집계에 포함합니다.
- **F6** (major, segment 12): “달러 검증은 큰 비트코인 단위 검증보다 앞섰지만” sounds like a ranking of the tests themselves and leaves the measured comparison unclear. The comparison is between frequencies of round amounts, with different spacings on the bitcoin side.  
  Proposed fix: 2025년 검사에서는 달러로 딱 떨어지는 금액이 비트코인 기준으로 큰 간격의 배수에 해당하는 금액보다 더 흔했지만, 비트코인 기준으로 간격을 작게 잡았을 때는 그렇지 않았습니다. 따라서 어느 검사도 무엇의 가격이 어떤 통화로 매겨졌는지 보여 주지 않습니다.

## Could not verify

- Segment 2: The English description ends mid-word at “than round fig”. Its exact ending and any further qualification in that description cannot be verified from the supplied text.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The offer should distinguish testing the same question on a different slice of the data from changing how the data are divided, and make clear that the analysis uses the public Bitcoin blockchain rather than being about it.

- **F7** (major, segment 13): “데이터를 다르게 나눈 방식으로도 확인해 보고” makes the alternative sound like a different way of dividing the data, rather than testing the same question on a different subset. Use “검증” for testing, as elsewhere on the page.  
  Proposed fix: 기간을 달리하거나 다른 기준으로 고른 데이터를 사용해 같은 질문을 검증해 보고 싶으신가요?
- **F8** (major, segment 14): “비트코인의 공개 블록체인에 대해” makes the blockchain the subject of the analyses. The English identifies it as the source of the data.  
  Proposed fix: 비트코인의 공개 블록체인 데이터를 바탕으로 질문 하나를 다루는 분석을 해 드립니다.
- **F9** (major, segment 14): “짧은 방법 설명” could mean an explanation given to the client. The English lists a short methods note as a deliverable alongside the data and code, and the glossary calls it “방법론 노트”.  
  Proposed fix: 짧은 방법론 노트, 데이터, 코드를 함께 드립니다.
