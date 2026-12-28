# Translation review: /ko/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `706777c10dfe641f25b5ce2aae9cec922c68f947e59d44b3fc35d3495179cf78`; 10484 tokens in, 4471 out; about $0.03.

## Verdict

Only after the fixes below. The translation should not imply that calm days served as a benchmark, and it should distinguish making a case for a limit from demonstrating it.

## Findings

- **F1** (major, segment 36): “가격 변동이 작은 날을 기준으로 한 점검” suggests that low-volatility days served as the benchmark. “Calm-day check” identifies the subject of the check without specifying that design.  
  Proposed fix: 가격 변동이 작은 날에 대한 점검에는 한 거래소에서 가져온 각 날짜의 고가와 저가를 사용합니다.
- **F2** (major, segment 43): “한계는 논증될 수도 있고 입증될 수도 있습니다” blurs the distinction between arguing that a limit exists and demonstrating it. In Korean, “논증” can itself mean establishing something by proof.  
  Proposed fix: 한계가 있다고 근거를 들어 주장할 수도 있고, 그 한계가 실제로 있음을 입증할 수도 있습니다. 우리는 두 경우를 구분합니다.

## Could not verify

- Whether “보여 주지 않는 것” in segment 30 matches the heading used in the Korean versions of the studies.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The headings should clearly identify Bitcoin as the subject of the questions, and the cited study title should convey how often bitcoin was spent, not how much. The remaining fixes clarify what the public record and the price checks measure.

- **F3** (major, segment 1): “비트코인의 어떤 질문” reads as questions belonging to Bitcoin rather than questions about Bitcoin. This makes the standalone title harder to understand.  
  Proposed fix: 비트코인에 관해 공개 기록으로 답할 수 있는 질문은 무엇일까요?
- **F4** (major, segment 4): “비트코인의 어떤 질문” misstates the relationship: Bitcoin is the subject of the questions, not their owner.  
  Proposed fix: 비트코인에 관해 공개 기록으로 답할 수 있는 질문은 무엇일까요?
- **F5** (major, segment 5): “어떤 수수료가 지불되었는지” suggests that the record shows what kind of fee was paid. The English refers to the amount paid.  
  Proposed fix: 비트코인의 공개 기록은 비트코인이 얼마나 옮겨졌는지, 수수료로 얼마가 지불되었는지를 보여 줍니다.
- **F6** (major, segment 6): Immediately after the example about spending, “비트코인을 쓰는 사람” can read as people who spend bitcoin. The second question is about people who use Bitcoin, not just those who spend it.  
  Proposed fix: “비트코인을 이용하는 사람은 몇 명인가요?”라는 질문에는 답할 수 없습니다.
- **F7** (major, segment 8): “우리의 연구가 아니며” can read as a disclaimer of authorship. The English distinguishes this explanatory page from the project's studies.  
  Proposed fix: <b>이 페이지에 대해:</b> 이 페이지는 우리가 일하는 방식을 설명합니다. 저희의 연구 중 하나에 해당하는 글은 아니며, 새로운 발견을 보고하지 않습니다.
- **F8** (major, segment 30): “더 많이 지출될까, 더 적게 지출될까?” suggests a comparison of the amount of bitcoin spent. The surrounding sentence makes clear that the study compares spending frequency.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 자주 지출될까요, 덜 자주 지출될까요?]
- **F9** (major, segment 38): “가격 변동이 작은 날을 기준으로 한 점검” can imply that low-volatility days serve as a benchmark. The English identifies them as the focus of the check, without assigning them that role.  
  Proposed fix: 가격 변동이 작은 날을 살펴보는 점검에는 한 거래소의 일별 고가와 저가를 사용합니다.
- **F10** (major, segment 42): “가장 평온한 날” does not clearly identify what was calm. The percentages compare days with the least and greatest price volatility, not days with quieter or busier Bitcoin activity.  
  Proposed fix: 2025년에 가격 변동이 가장 작은 날에는 소액 출력의 5.5%가 달러 기준으로 딱 떨어졌고(우연히 일치할 것으로 예상되는 비중을 뺀 값), 가격 변동이 가장 큰 날에는 1.2%였습니다.
- **F11** (major, segment 55): “더 많이 지출될까, 더 적게 지출될까?” makes the recommended study sound as though it compares amounts spent, although the next sentence says it measures how often bitcoin is spent.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [비트코인은 예전보다 더 자주 지출될까요, 덜 자주 지출될까요?]
- **F12** (major, segment 70): The bracketed title repeats “비트코인의 어떤 질문,” which reads as questions belonging to Bitcoin. It should match the corrected page title.  
  Proposed fix: The Economic Node (2026). Which Bitcoin questions can the public record answer? [비트코인에 관해 공개 기록으로 답할 수 있는 질문은 무엇일까요?]. 방법론 노트. https://theeconomicnode.com/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/
