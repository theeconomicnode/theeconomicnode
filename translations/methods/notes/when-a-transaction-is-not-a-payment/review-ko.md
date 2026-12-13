# Translation review: /ko/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9c44b417d3a20c9c4a06bcf1aa9d6cb2165ec714528b60a5e912c8348e046b41`; 7125 tokens in, 3451 out; about $0.02.

## Verdict

Only after the fixes below. The Korean needs to distinguish dollar-valued Bitcoin withdrawals from withdrawals of US dollars, describe differences between output categories without implying observed human behavior, and state clearly what the data cannot separate.

## Findings

- **F1** (major, segment 24): “달러 금액의 일괄 출금” can be read as batch withdrawals of US dollars. The English refers to Bitcoin withdrawals in dollar-based amounts, not to dollars being withdrawn.  
  Proposed fix: 단지 달러 기준 금액으로 일괄 처리된 비트코인 출금 건이 늘었다는 뜻일 수도 있습니다.
- **F2** (major, segment 25): “그룹마다 행동이 다릅니다” suggests that groups of people behave differently, especially after the preceding sentence about people choosing amounts. The groups are transaction-shape categories, and the comparison is between their output shares.  
  Proposed fix: 실제로 출력에서 나타나는 양상은 그룹마다 다릅니다.
- **F3** (major, segment 29): “데이터로는 이를 분리할 수 없다” leaves “이를” unclear after naming two shares. The limitation is that the data cannot separate out change, not that the two shares cannot be distinguished.  
  Proposed fix: 데이터만으로는 잔돈에 해당하는 출력을 따로 구분할 수 없다고 분명히 밝힙니다.
- **F4** (major, segment 35): “달러로 정한 금액과 부합함” sounds as if the observations match particular dollar amounts. The English describes an interpretation about how the amounts were chosen: the observations are consistent with people using dollars as the basis for choosing them.  
  Proposed fix: 행동에 대한 해석("금액이 달러를 기준으로 정해졌다는 설명과 부합함")은 해석이라고 표시하고, 실제로 센 것과 구분합니다.

## Could not verify

- The annual table rows and the Python script mentioned in the text were not included, so they could not be compared.
