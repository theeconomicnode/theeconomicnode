# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `896138e60d17c307d67c9fba10af385e2fd47ca9e351b1c24778c1fffdd9a239`; 10595 tokens in, 4586 out; about $0.03.

## Verdict

Only after the fixes below. The translation turns rule-bending into outright rule-breaking, obscures the comparison used in the round-amount finding, and can overstate the coverage of the mining study.

## Findings

- **F1** (major, segment 5): “결제 네트워크” departs from the fixed term “지불” for “payment” and can suggest a checkout or settlement network rather than a network for making payments.  
  Proposed fix: 지불 네트워크
- **F2** (major, segment 5): “규칙을 어기는 편이 이득일 때” asks about outright rule-breaking. “Bending them” also covers using the rules to one's advantage without formally breaking them.  
  Proposed fix: 규칙의 취지를 벗어나는 편법이 이득이 될 때에도 채굴자는 규칙을 따를까요?
- **F3** (critical, segment 9): “비트코인에서 딱 떨어지는 주요 단위에 맞는 경우” can mean amounts that match particular denominations. The finding compares how often amounts are round when expressed in dollars with how often they are round in bitcoin's main round units.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인의 주요 ‘딱 떨어지는 단위’를 기준으로 볼 때보다 달러로 환산해 볼 때 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F4** (critical, segment 32): “비트코인에서 딱 떨어지는 주요 단위에 맞는 경우” can mean amounts that match particular denominations, rather than amounts that are round when expressed in those units.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인의 주요 ‘딱 떨어지는 단위’를 기준으로 볼 때보다 달러로 환산해 볼 때 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F5** (critical, segment 38): “비트코인에서 딱 떨어지는 주요 단위에 맞는 경우” can mean amounts that match particular denominations, rather than amounts that are round when expressed in those units.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인의 주요 ‘딱 떨어지는 단위’를 기준으로 볼 때보다 달러로 환산해 볼 때 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F6** (critical, segment 56): “2009년 이후 두 주 단위 기간 235개 전체에서” can imply exhaustive coverage since 2009 or a separate no-sign finding for every period. The English reports one finding from an analysis covering 235 periods.  
  Proposed fix: 2009년 이후의 두 주 단위 기간 235개를 분석한 결과, 채굴자들이 함께 다음 기간의 채굴을 더 쉽게 만들었다는 징후는 찾지 못했습니다.
- **F7** (major, segment 69): “비트코인 경제를 발견 하나씩 이해합니다” leaves the role of “발견” unclear and invites a reading in which the Bitcoin economy is itself being discovered. The English says that each finding helps readers understand the economy.  
  Proposed fix: 발견을 하나씩 살펴보며 비트코인 경제를 이해합니다.

## Could not verify

Nothing listed.
