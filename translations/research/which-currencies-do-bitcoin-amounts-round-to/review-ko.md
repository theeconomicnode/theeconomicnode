# Translation review: /ko/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d25bcec8874a0123e1cbcfc5c7266ff658b83775c6cf0b7489825616a6305444`; 18955 tokens in, 8998 out; about $0.13.

Segments reviewed this round: [2, 7, 12, 18, 25, 39, 46, 54, 97, 99, 106, 118, 120, 122, 133, 135, 136, 139, 142, 154, 163, 185, 296, 299, 330, 332, 334, 339, 344, 348, 368, 370, 371, 373, 392] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description turns non-detection into absence, the linked title loses its study period in Korean, and several results need clearer scope or comparison wording.

## Findings

- **F1** (critical, segment 2): “엔, 파운드, 위안의 패턴은 없었습니다” asserts that no patterns existed. The English says none was detected.  
  Proposed fix: 엔, 파운드, 위안에서는 패턴이 감지되지 않았습니다.
- **F2** (major, segment 2): “미국 달러가 금액을 정한 단위였을 가능성을 시사합니다” replaces the description’s broad observation with a specific interpretation about how amounts were set, and makes it sound as though the dollar itself set the amounts. The standalone description also leaves “트랜잭션” unexplained.  
  Proposed fix: 2020~2026년 비트코인 네트워크에 기록된 약 십억 건의 트랜잭션을 보면, 딱 떨어지는 금액의 분포는 주로 미국 달러를 가리킵니다.
- **F3** (critical, segment 46): “유로 수치를 해석할 수 없는 2020–22년” confines the caveat to the early period. The English can also be read as saying that the figure including 2020–22 is not interpretable for the euro. Do not resolve that ambiguity by narrowing the caveat.  
  Proposed fix: 0.22%(2020–22년 포함, 유로는 해석할 수 없음)
- **F4** (major, segment 99): “이 버전에 그대로 남깁니다” says the test is retained in this version, rather than stating that the test itself is fixed. The following sentence separately covers retention of the version.  
  Proposed fix: 2026년 11월 30일까지의 데이터를 대상으로 한 검정은 고정되어 있습니다.
- **F5** (critical, segment 106): The Korean title gloss “큰 비트코인 코인이 더 자주 지출됐지만 최근에는 그 차이가 줄었습니다” omits “In 2014–25.” The period appears in the English link text but must also appear in the Korean title.  
  Proposed fix: [2014–25년에는 큰 비트코인 코인이 더 자주 지출됐지만, 최근에는 그 차이가 줄었습니다]
- **F6** (critical, segment 120): “홈(Holm) 보정은 5%이며” attaches 5% to the correction itself rather than identifying the significance level at which Holm correction was applied.  
  Proposed fix: 사전에 정한 세 가지 검정은 단측 검정이며, 유의수준 5%에서 Holm 보정을 적용했습니다.
- **F7** (critical, segment 120): “다른 구간은 충족하지 못합니다” reads as a statement about other size ranges. “No other cell” covers every other currency–period–size combination.  
  Proposed fix: 그 밖에 이 기준을 충족한 통화·기간·금액 구간 조합은 없습니다.
- **F8** (major, segment 135): “규칙을 충족한 엔, 파운드, 위안 구간은 없습니다” leaves “구간” sounding like an amount band alone. The finding covers every tested period and amount band for each of the three currencies.  
  Proposed fix: 엔, 파운드, 위안에서는 검정한 기간과 금액 구간의 어떤 조합도 이 규칙을 충족하지 못했습니다.
- **F9** (major, segment 299): “플라시보 16개” and “플라시보 범위” introduce an unexplained loanword for the same comparison-rate results called “가상의 비교 환율” elsewhere. A reader may not recognize that both clauses refer to the same benchmark.  
  Proposed fix: “영보다 위, 플라시보 16개를 모두 웃돎, 하한선 이상”을 “0보다 높고, 가상의 비교 환율 16개에서 얻은 값을 모두 웃돌며, 하한선 이상”으로, “플라시보 범위 안에”를 “가상의 비교 환율에서 얻은 값의 범위 안에”로 바꿉니다.
- **F10** (major, segment 330): “달러로 딱 떨어지는 금액을 따로 빼는 방식” reads as a specific instruction to remove amounts that land exactly on round dollar figures. The English says the analysis separates each currency from dollar-round amounts; it does not state an exact-match exclusion.  
  Proposed fix: 이 연구는 각 통화의 패턴을 달러로 딱 떨어지는 금액의 패턴과 구분하여, 2020년부터 2026년까지의 비트코인 금액에 대해 그런 검정을 하나 추가합니다.
- **F11** (major, segment 332): The standalone title adds “초과분” twice without saying what was exceeded. The English makes the comparison in ordinary words without requiring the reader to know the study’s metric.  
  Proposed fix: 비트코인 금액이 유로로 딱 떨어지는 패턴은 시험 삼아 만든 가상의 통화 16개 중 어느 경우보다 더 뚜렷했습니다
- **F12** (major, segment 334): In this standalone alt text, “초과분” and “실제 유로 수치는 0.19개” leave the reader to guess what was counted. Identify the extra cases as Bitcoin amounts that landed on round figures.  
  Proposed fix: 2023년부터 2026년 11월까지 비트코인 금액이 각 통화로 딱 떨어진 경우가 우연만으로 예상한 것보다 얼마나 많았는지 점으로 보여 주는 그래프입니다. 유로와 비교한 가상의 통화 열여섯 개에서는 비트코인 금액 100개당 많아야 0.06개 더 나왔습니다. 실제 유로에서는 100개당 0.19개 더 나와 이보다 훨씬 많았습니다. 위안과 엔은 각각 우연으로 예상되는 범위 안에 있었고, 파운드는 그 범위보다 낮았습니다.
- **F13** (major, segment 339): This copy of the alt text also leaves “초과분” and the unit of “0.19개” unexplained when read on its own.  
  Proposed fix: 2023년부터 2026년 11월까지 비트코인 금액이 각 통화로 딱 떨어진 경우가 우연만으로 예상한 것보다 얼마나 많았는지 점으로 보여 주는 그래프입니다. 유로와 비교한 가상의 통화 열여섯 개에서는 비트코인 금액 100개당 많아야 0.06개 더 나왔습니다. 실제 유로에서는 100개당 0.19개 더 나와 이보다 훨씬 많았습니다. 위안과 엔은 각각 우연으로 예상되는 범위 안에 있었고, 파운드는 그 범위보다 낮았습니다.
- **F14** (major, segment 370): In “거스름돈, 수수료 공제, 일괄 처리, 거래소 출금 규칙은 나타나는 금액이 달라질 수 있지만,” the grammar leaves the listed mechanisms dangling. The English explicitly says these mechanisms can change which amounts appear, while the direction is unknown.  
  Proposed fix: 거스름돈, 수수료 공제, 일괄 처리, 거래소 출금 규칙에 따라 어떤 금액이 나타나는지가 달라질 수 있지만, 어느 방향으로 달라지는지는 데이터로 알 수 없습니다.
- **F15** (critical, segment 373): “탐색 표본을 제외하고 남은 전체 데이터의 99%에서” can be read as 99% of the data remaining after exclusion. The English means the entire remainder, which is 99% of the full dataset.  
  Proposed fix: 전체 데이터에서 탐색 표본을 뺀 나머지 99%에 데이터를 살펴보기 전에 정한 규칙을 적용하니, 2023~2026년의 유로 추정치는 가상의 환율로 얻은 값보다 높았지만 그 차이는 작았습니다.

## Could not verify

- Segment 46: Without the surrounding table, I could not verify whether “not readable for the euro” refers to 2020–22 alone or to the reported figure that includes those years.
- Segment 348: Without the display this label belongs to, I could not verify whether “lowest to highest” sorts the invented rates themselves or, as the Korean specifies, the estimates obtained from them.
