# Translation review: /ko/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b69e941a77905db9c6018c1f4736e6b7d202c43776069ab9ce60451bd6b43e12`; 8979 tokens in, 4577 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to identify the excluded output category precisely, preserve what could explain the rise in round-dollar outputs, and distinguish the hypothetical effects of change-detection rules from what the study actually measures.

## Findings

- **F1** (major, segment 17): “데이터를 담도록 설계된 출력” describes outputs by their intended design rather than naming the specific data-carrier output category. Readers could apply a broader exclusion than the study uses.  
  Proposed fix: Replace “데이터를 담도록 설계된 출력이 아니며” with “데이터 운반용 출력(data-carrier output)이 아니며”.
- **F2** (major, segment 24): “달러 금액의 출금이 일괄 처리되는 경우가 늘었다” can be read as more occasions of batching withdrawals of actual dollars. The English refers to more individual withdrawals of bitcoin amounts specified in dollars being included in batches.  
  Proposed fix: "달러 기준으로 딱 떨어지는 출력"이 늘었다는 것은 달러를 기준으로 금액을 정하는 사람이 늘었다는 뜻일 수도 있고, 단지 달러 기준으로 금액을 정한 비트코인 출금 가운데 일괄 처리된 건수가 늘었다는 뜻일 수도 있습니다.
- **F3** (critical, segment 29): “그 자체로 하나의 추세를 끌어들이게 됩니다” can read as an effect that occurs as wallet software changes. The English describes a trend that changing error rates would introduce into the measure if the heuristics were used.  
  Proposed fix: 첫째, 그런 경험칙은 추측일 뿐입니다. 요즘 지갑은 이런 경험칙을 무력화하려 하며, 지갑 소프트웨어가 바뀌면 경험칙의 오류율도 시간에 따라 달라집니다. 이런 경험칙을 사용한다면 오류율의 변화 자체가 지표에 별도의 추세를 만들어 낼 것입니다.
- **F4** (major, segment 29): “지불을 고르는” can mean selecting among known payments. The rule instead uses roundness to decide which output to classify as the payment.  
  Proposed fix: Replace “금액이 얼마나 딱 떨어지는지로 지불을 고르는 규칙” with “출력 금액이 얼마나 딱 떨어지는지를 기준으로 어느 출력을 지불로 분류할지 정하는 규칙”.

## Could not verify

- The annual table’s data rows and the Python script referenced in segments 37–38 were not included in the supplied segments.
