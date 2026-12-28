# Translation review: /ko/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `89ff0155da5ab93337ed7ceacad946dc0037bcca3ec42ce8f3520beafe006089`; 11905 tokens in, 3150 out; about $0.03.

## Verdict

Only after the fixes below. The Korean must distinguish the excess over the expected count from a simple comparison of counts, and it must identify which amounts the study cannot classify. Check the description against the complete English before publishing.

## Findings

- **F1** (critical, segment 2): “주변 금액보다” makes the 2.7 per 100 sound like a direct comparison with the count of nearby amounts. The English compares the observed count with the count expected from nearby amounts.  
  Proposed fix: 2020년부터 2026년 11월까지, 10,000달러 미만 금액 중 딱 떨어지는 달러 금액은 주변 금액을 바탕으로 한 예상치보다 100건당 약 2.7건 더 많았습니다.
- **F2** (major, segment 2): “유로, 엔, 파운드, 위안은 훨씬 적었습니다” supplies a full currency list although the English description ends mid-word at “Far less for eu.” It also leaves readers to guess what was lower.  
  Proposed fix: Restore the full English ending first. If it names the same four currencies as segment 8, use: “유로, 엔, 파운드, 위안에서는 같은 방식으로 계산한 100건당 차이가 훨씬 작았습니다.”
- **F3** (critical, segment 8): “유로, 엔, 파운드, 위안은 훨씬 적었습니다” can be read as saying there were far fewer round amounts in those currencies. The finding is that the difference from the expected count was much smaller.  
  Proposed fix: 유로, 엔, 파운드, 위안에서는 같은 방식으로 계산한 100건당 차이가 훨씬 작았습니다.
- **F4** (critical, segment 12): “딱 떨어지는 달러 금액이 많다는 것은” says there were many round dollar amounts. The inference rests on there being more than expected, not merely on there being many.  
  Proposed fix: 딱 떨어지는 달러 금액이 예상보다 많았다는 점은 그중 일부가 사람이나 소프트웨어에 의해 달러로 정해졌음을 시사합니다.
- **F5** (major, segment 12): “어느 것인지 알 수 없으므로” could refer to whether a person or software chose the amounts. “Which ones” refers to which individual amounts were set in dollars.  
  Proposed fix: 어떤 금액이 달러로 정해졌는지는 이 연구로 알 수 없으므로, 이 연구는 대부분의 사람이 달러를 쓴다고 말하지 않습니다.
- **F6** (major, segment 13): The bracketed Korean title omits “like $50.” The example remains in the English link text but is missing from the Korean rendering of the cited title.  
  Proposed fix: [비트코인 금액은 $50처럼 딱 떨어지는 달러 금액과 일치하나요?]

## Could not verify

- The exact ending and currency list of the English description in segment 2, which is cut off at “Far less for eu.”

## Minimal-diff review, 2026-12-28

Segments [2, 8, 12, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fixes below. The standalone description needs a clearer comparison, the study’s limitation needs an explicit referent, and the offer needs to identify what is tested, delivered, and agreed in writing.

- **F7** (major, segment 2): “주변 금액 기준 예상” is opaque in a standalone description: it does not clearly tell a general reader that the expected count comes from amounts slightly above and below the round figures.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만 금액 가운데, 딱 떨어지는 달러 금액은 그보다 조금 크거나 작은 금액을 바탕으로 예상한 것보다 100건당 약 2.7건 더 많았습니다.
- **F8** (critical, segment 12): “어느 것인지 알 수 없으므로” can be read as saying the study cannot tell whether a person or software set the amounts. The stated limitation is that the study cannot identify which amounts were set in dollars.  
  Proposed fix: 이 연구로는 어떤 금액이 달러로 정해졌는지 알 수 없으므로, 대부분의 사람이 달러를 쓴다고 말하지 않습니다.
- **F9** (major, segment 13): “데이터를 다르게 나눈 방식으로도 확인해 보고” makes a different cut of the data sound like a different way of testing, rather than different data on which to test the same question.  
  Proposed fix: 같은 질문을 다른 기간의 데이터나 다른 기준으로 나눈 데이터로 검토해 드릴까요?
- **F10** (major, segment 14): “공개 블록체인에 대해” makes the blockchain the subject of the analyses, rather than the source of the data used to answer each question.  
  Proposed fix: 공개 비트코인 블록체인 데이터를 바탕으로 질문 하나를 다루는 분석을 해 드립니다.
- **F11** (major, segment 14): “짧은 방법 설명” promises a brief explanation but does not identify the methods note as a deliverable or use its fixed glossary term.  
  Proposed fix: 집중 분석은 질문 하나를 명시한 방법 하나로 다루며, 짧은 방법론 노트와 데이터, 코드를 함께 제공합니다.
- **F12** (major, segment 15): “최종 범위와 비용” uses a general term for costs where the English specifies the fee for the service. The glossary term is “수수료.”  
  Proposed fix: 최종 작업 범위와 분석 수수료는 서면으로 합의합니다.
