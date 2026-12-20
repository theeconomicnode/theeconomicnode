# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6fb868ec57454934eeaf4d18a993383f17913071dbad37f7312aeabdb9f89fef`; 14405 tokens in, 5650 out; about $0.04.

## Verdict

Only after the fixes below. The translation narrows who the fee question is about and changes how three findings describe what was measured.

## Findings

- **F1** (major, segment 13): “소액 이용자” narrows “small users” to users dealing in small monetary amounts. The English does not specify how the scale of use is measured.  
  Proposed fix: <a href="#fees">수수료는 이용 규모가 작은 사용자에게 공정한가요?</a>
- **F2** (critical, segment 22): “코인에 담긴 비트코인의 양을 기준으로 비교하면” reads as grouping coins by size. “For the amount held” means the spending frequency is measured relative to the amount of bitcoin held in each group.  
  Proposed fix: 보유량 대비로 보면, 금액이 큰 코인에 담긴 비트코인이 금액이 작은 코인에 담긴 비트코인보다 훨씬 더 자주 쓰이지만, 그 격차는 2014–19년 이후 크게 좁아졌습니다.
- **F3** (critical, segment 30): “비트코인의 주요 단위” can mean standard denominations such as BTC and sats. The English specifies the main round increments used for the bitcoin side of the comparison.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인에서 대표적으로 딱 떨어지는 단위의 배수인 경우보다 달러로 환산했을 때 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F4** (major, segment 43): “소액 이용자” makes the question specifically about users who deal in small amounts, whereas “small users” leaves the basis for calling their use small open.  
  Proposed fix: 수수료는 이용 규모가 작은 사용자에게 공정한가요?
- **F5** (major, segment 44): “소액 이용자는” carries the same narrowing into the explanation of the question the studies address.  
  Proposed fix: 이용 규모가 작은 사용자는 자기 몫보다 더 많이 내게 될까요?
- **F6** (critical, segment 56): “기록된 시각이 어긋난 정도” describes how far the timestamps were off in general. “Recorded times were barely pushed” refers to how little the recorded times shifted in the test for manipulation.  
  Proposed fix: 블록 생성 속도가 의미 있는 수준으로 느려지지 않았고, 기록된 시각이 옮겨진 폭도 미미했습니다.
- **F7** (major, segment 61): “소액 이용자” repeats the narrower small-amount interpretation in the link back to the fee question.  
  Proposed fix: 이 연구의 발견과 한계는 <a href="#fees">수수료는 이용 규모가 작은 사용자에게 공정한가요?</a>에 요약되어 있습니다.

## Could not verify

- Whether the Korean tooltip strings in segments 9–11 replace the English title attributes in segment 8 on the rendered page.
