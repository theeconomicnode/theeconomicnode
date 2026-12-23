# Translation review: /ko/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d318b40f906cf0249c7bc34e51858445da263ccca351cd53a5c69f80e6539586`; 14903 tokens in, 7794 out; about $0.11.

Segments reviewed this round: [2, 46, 99, 106, 120, 135, 299, 330, 332, 334, 339, 370, 373] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Korean description needs a plain-language gloss, the cited title needs its date range, and several results need to distinguish the measured amounts from the benchmarks used to interpret them.

## Findings

- **F1** (major, segment 2): The standalone description leaves “트랜잭션” unexplained. This is specialist jargon in Korean, whereas “transactions” is an ordinary word in the English description.  
  Proposed fix: Replace “약 십억 건의 트랜잭션을 보면” with “약 십억 건의 트랜잭션(비트코인 이동 등의 기록)을 보면”.
- **F2** (major, segment 106): “영어 제목에 적힌 기간에는” replaces the actual dates with a pointer to the English. The translated citation should state “2014–25” itself.  
  Proposed fix: Keep the linked English title and replace the bracketed translation with “[2014–25년에는 금액이 큰 비트코인 코인이 더 자주 지출됐지만, 최근에는 그 차이가 줄었습니다]”.
- **F3** (major, segment 120): “실제 환율처럼 움직이는” says the comparison rates move like real rates. “Matched-rate nulls” says that the rates were matched, but does not specify that their movements were matched.  
  Proposed fix: Replace “실제 환율처럼 움직이는 가상의 비교 환율 16개에서 나온 값과 비교하며” with “환율을 맞춰 구성한 귀무 비교 기준 16개에서 얻은 값과 비교하며”.
- **F4** (major, segment 135): “가상의 비교 환율 16개” turns the 16 placebo currencies into 16 exchange rates. The English counts comparison currencies, not individual rates.  
  Proposed fix: Replace “가상의 비교 환율 16개에서 나온 추정치를 모두 웃돌았고” with “비교용 가상 통화 16개에서 얻은 추정치를 모두 웃돌았고”.
- **F5** (major, segment 135): “검정한 기간과 금액 구간” suggests formal tests of those combinations. The English describes a secondary result and says only that no combination met the rule.  
  Proposed fix: 엔, 파운드, 위안에서는 어느 기간·금액 구간 조합도 이 기준을 충족하지 못했습니다.
- **F6** (major, segment 330): “각 통화의 패턴을 달러로 딱 떨어지는 금액의 패턴과 구분하여” describes distinguishing two patterns. The English says the test separates dollar-round amounts from the amounts examined for each other currency.  
  Proposed fix: 이 연구는 달러로 딱 떨어지는 금액을 달러 이외의 각 통화에 대한 검정에서 분리해, 2020년부터 2026년까지의 비트코인 금액에 대해 그런 검정을 하나 추가합니다.
- **F7** (critical, segment 334): “유로와 비교한 가상의 통화 열여섯 개에서는” reports the artificial currencies’ maximum but does not say that their results show what chance alone produces. That is what makes 0.06 per 100 the benchmark for interpreting the euro’s 0.19.  
  Proposed fix: Replace the first three sentences with “2023년부터 2026년 11월까지 비트코인 금액이 각 통화로 딱 떨어진 경우의 초과분을 점으로 보여 주는 그래프입니다. 가상의 통화 열여섯 개는 우연만으로 얼마나 더 나올 수 있는지를 보여 줍니다. 비트코인 금액 100개당 많아야 0.06개 더 나왔습니다. 유로에서는 100개당 0.19개 더 나와 이보다 훨씬 많았습니다.”
- **F8** (critical, segment 339): “유로와 비교한 가상의 통화 열여섯 개에서는” reports the artificial currencies’ maximum but does not say that their results show what chance alone produces. That is what makes 0.06 per 100 the benchmark for interpreting the euro’s 0.19.  
  Proposed fix: Replace the first three sentences with “2023년부터 2026년 11월까지 비트코인 금액이 각 통화로 딱 떨어진 경우의 초과분을 점으로 보여 주는 그래프입니다. 가상의 통화 열여섯 개는 우연만으로 얼마나 더 나올 수 있는지를 보여 줍니다. 비트코인 금액 100개당 많아야 0.06개 더 나왔습니다. 유로에서는 100개당 0.19개 더 나와 이보다 훨씬 많았습니다.”
- **F9** (major, segment 373): “가상의 환율로 얻은 값보다” leaves out the reference in “its invented rates”: the comparison is with the artificial rates used for the euro, not with an unspecified benchmark.  
  Proposed fix: Replace “2023~2026년의 유로 추정치는 가상의 환율로 얻은 값보다 높았지만 그 차이는 작았습니다” with “2023년부터 2026년까지의 유로 추정치는 유로와 비교하기 위해 만든 가상의 환율에서 얻은 값들의 범위를 웃돌았지만, 그 차이는 작았습니다”.

## Could not verify

- The surrounding label for segment 46 was not provided, so the measure to which 0.22% refers could not be verified.
