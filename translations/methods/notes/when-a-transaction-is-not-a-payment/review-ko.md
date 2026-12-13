# Translation review: /ko/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a2e0e04fd26e4d5c2c8fd098e57549648e14d94fdb28a6a25422069533c6c252`; 7081 tokens in, 5219 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between an output and a payment, state the eligibility and dollar-value groupings precisely, and avoid strengthening claims about terminology and wallet design.

## Findings

- **F1** (critical, segment 5): "다른 사람들이 ‘지불’이나 ‘사람’이라고 말할 곳에서" drops the hedge in "where others might say," presenting that wording as what others would use rather than what they might use.  
  Proposed fix: 그래서 다른 이들이 "지불"이나 "사람"이라고 표현할 수도 있는 경우에 우리 연구에서는 "출력"과 "트랜잭션"이라고 씁니다.
- **F2** (major, segment 11): "그중 어느 것이 지불인지" asks which output is a payment. The English asks whether either output represents a payment and, if so, which one.  
  Proposed fix: 의도한 지불은 한 건일 수 있지만, 체인은 두 개의 출력을 기록하며 그중 지불을 나타내는 출력이 있는지, 있다면 어느 것인지 식별할 수 없습니다.
- **F3** (major, segment 15): In "그 자금을 넣거나 정산하는 트랜잭션," "그 자금을" reads as the object of both verbs. The English says that the transactions fund or settle the off-chain payments, not that they settle the funds.  
  Proposed fix: Lightning을 통한 지불이나 수탁 계정 내부의 지불은 그러한 지불에 자금을 대거나 해당 지불을 정산하는 트랜잭션을 통해서만 드러납니다.
- **F4** (critical, segment 17): "데이터 저장용 출력" makes the exclusion sound specific to outputs used for data storage. The English excludes data-carrier outputs, without limiting the exclusion to a storage purpose.  
  Proposed fix: 데이터를 담기 위한 출력이 아니며
- **F5** (major, segment 25): "모든 달러 규모를 통틀어" does not clearly identify what is grouped by size. The reported percentages pool outputs across all dollar-value ranges.  
  Proposed fix: 같은 표의 2025년 데이터에서 달러 기준 금액 구간을 모두 합쳐 보면,
- **F6** (major, segment 26): "지불, 출금, 자기 이체가 모두 담길 수 있습니다" can be read as saying that one simple transaction can carry all three together. The English lists alternative uses of the same structural class.  
  Proposed fix: 단순 트랜잭션에는 지불, 출금, 자기 이체 중 어느 것이든 담길 수 있습니다.
- **F7** (critical, segment 28): "초기 연구 중 하나" weakens "one of the earliest studies" to "one of the early studies."  
  Proposed fix: 비트코인 지불을 다룬 가장 이른 시기의 연구들 가운데 하나인
- **F8** (critical, segment 29): "최신 지갑은 이를 무력화하도록 설계되며" narrows "modern wallets" to the latest wallets and makes a specific design claim. The English says that modern wallets work to defeat the heuristics.  
  Proposed fix: 요즘 지갑은 이런 경험칙이 통하지 않게 하려 하며, 지갑 소프트웨어가 바뀌면서 경험칙의 오류율도 시간에 따라 달라지므로, 그 변화 자체가 지표에 별도의 추세를 만들어 낼 수 있습니다.
- **F9** (major, segment 30): "지표는 2013년에도 2025년에도 동일하며" can read as saying that the numerical value was identical in the two years. In context, the English says that the same measure is used in both years, not that the measured share is unchanged.  
  Proposed fix: 그 대신 2013년과 2025년에 같은 방식으로 지표를 산출하며, 그 방식에는 누구의 가정도 숨어 있지 않습니다.
- **F10** (major, segment 37): "달러 규모 구간별로" obscures the meaning of the grouping variable: it is the range of an output's value in dollars.  
  Proposed fix: 이 파일은 UTC 날짜, 트랜잭션 형태, 달러 기준 금액 구간별로 출력을 셉니다.

## Could not verify

- The table's data rows and the body of the Python script were not included in the supplied segments.
