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
