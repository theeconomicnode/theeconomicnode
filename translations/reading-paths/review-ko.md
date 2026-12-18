# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `52f80c274b0849460d4b43366700758d53dd080c2d3d24df3791e46688d50562`; 9428 tokens in, 4962 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish spending frequency from amount, preserve the basis of the round-amount comparison, and keep the wording of the fee-rate and mining findings within the scope of the English.

## Findings

- **F1** (major, segment 17): “더 많이 움직이고 … 덜 움직인다” can be read as a change in the amount of bitcoin moved. In context, the title refers to how often coins move.  
  Proposed fix: [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체로 보면 덜 자주 움직인다]
- **F2** (critical, segment 18): “비트코인 전체는 덜 쓰이며, 그중 얼마가” leaves it unclear whether the result concerns spending frequency or the amount spent. “그중 얼마” can also be read as a share of the coins, rather than the share of the overall decline explained by coins being older.  
  Proposed fix: 작은 비트코인 코인은 과거에 같은 나이였던 코인보다 더 자주 쓰이는 반면, 비트코인 전체로 보면 덜 자주 쓰입니다. 전체 사용 빈도의 하락을 코인이 더 오래되었다는 사실만으로 얼마나 설명할 수 있는지는 아직 밝혀지지 않았습니다.
- **F3** (critical, segment 26): “비트코인의 주요 단위” drops “round” from “bitcoin’s main round units,” making the comparison sound as though it uses standard Bitcoin denominations in general rather than the principal units used to identify round bitcoin amounts.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인에서 딱 떨어지는 금액을 판별하는 주요 기준 단위에 맞아떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F4** (major, segment 30): “달러로 생각할 수 있습니다” is a literal rendering that does not clearly convey what people may think of in dollar terms: the amounts, even when they pay in bitcoin.  
  Proposed fix: 비트코인으로 지불하는 사람도 금액은 달러 기준으로 생각할 수 있습니다.
- **F5** (critical, segment 32): “비트코인의 주요 단위” drops “round” from “bitcoin’s main round units,” obscuring the basis for classifying amounts as round in bitcoin.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인에서 딱 떨어지는 금액을 판별하는 주요 기준 단위에 맞아떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F6** (critical, segment 39): “수수료율이 가장 크게 오른” states that the cheapest transactions had the largest increase. This sentence says their fee rates changed the most; the upward direction is stated separately in segment 40.  
  Proposed fix: 수수료율이 가장 크게 변한 것은 가장 저렴한 트랜잭션이었습니다.
- **F7** (major, segment 42): “더 많이 움직이고 … 덜 움직인다” can be read as a change in the amount of bitcoin moved rather than in how often coins move.  
  Proposed fix: [작은 비트코인 코인은 더 자주 움직이고, 비트코인 전체로 보면 덜 자주 움직인다]
- **F8** (critical, segment 43): “비트코인 전체는 덜 쓰이며, 그중 얼마가” obscures both the overall decline in spending frequency and what remains unresolved: how much of that decline is explained simply by coins being older.  
  Proposed fix: 작은 비트코인 코인은 과거에 같은 나이였던 코인보다 더 자주 쓰이는 반면, 비트코인 전체로 보면 덜 자주 쓰입니다. 전체 사용 빈도의 하락을 코인이 더 오래되었다는 사실만으로 얼마나 설명할 수 있는지는 아직 밝혀지지 않았습니다.
- **F9** (major, segment 48): “규칙을 지키기를 요구합니다” followed by “규칙을 비틀까요?” can suggest that miners would break or rewrite the protocol rules. The English asks whether miners take advantage of incentives in the existing rules to act against their intended purpose.  
  Proposed fix: 비트코인의 규칙은 서로 경쟁하는 익명의 채굴자들이 규칙의 취지에 맞게 행동하기를 요구합니다. 규칙의 허점을 이용하는 편이 이득이 될 때, 채굴자들은 그렇게 할까요?
- **F10** (critical, segment 54): “수수료율이 가장 크게 오른” turns “moved most” into an explicit claim about the largest increase. The final clause of this sentence describes the size of the change, not its direction.  
  Proposed fix: 수수료율이 가장 크게 변한 것은 가장 저렴한 트랜잭션이었습니다.
- **F11** (major, segment 55): “블록 속도” can mean block propagation or processing speed. “Block pace” here means how frequently blocks arrive.  
  Proposed fix: <b>이 경로에 있는 이유:</b> 블록이 얼마나 자주 나오는지와 수수료 사이의 관계를 살펴봅니다. 자체 방법을 가진 별개의 연구이며, 후속 연구가 아닙니다.

## Could not verify

Nothing listed.
