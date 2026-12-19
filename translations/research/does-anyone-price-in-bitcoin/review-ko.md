# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ccddd97d8ddd4555889928d2e93754a6f6d1395c26e1185ca5043cdbaf131013`; 42234 tokens in, 11049 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish measuring whether recorded amounts are round from rounding the amounts themselves, and to preserve the scope of the comparisons and the status of untested alternatives.

## Findings

- **F1** (critical, segment 8): “비트코인의 주요 기준” drops the unit reference from “bitcoin’s main round units.” The headline comparison is against amounts that are round at specified bitcoin denominations, not against a general Bitcoin criterion.  
  Proposed fix: <b>이제 비트코인 네트워크에 기록된 소액은 비트코인 쪽의 주요 단위의 배수인 경우보다 달러로 딱 떨어지는 경우가 더 많은데, 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.</b>
- **F2** (major, segment 11): “달러 비율” does not say what the 1.7%–5.1% figures count. In this standalone summary point, readers could take them to be the share of amounts denominated in dollars rather than the share that look round in dollars.  
  Proposed fix: 달러로 딱 떨어지는 소액의 비율은 연도별로 1.7%에서 5.1% 사이였으며, 평균은 2015–19년보다 조금 높았습니다.
- **F3** (critical, segment 27): “큰 금액일수록 통과하기 쉽기 때문입니다” says the test gets easier to pass as the amount increases. The English only says the test is easier to pass for large amounts; it does not claim that passability increases with size.  
  Proposed fix: 큰 금액은 이 검정을 통과하기가 더 쉽기 때문입니다("두 지표를 비교할 수 있는가?" 참고).
- **F4** (major, segment 37): In “놓치는 달러로 딱 떨어지는 금액이 적은,” “놓치는” can attach to “달러,” obscuring the point that the test misses fewer dollar-round amounts on calm days, but can still miss some.  
  Proposed fix: 탐지 문제를 살펴보려면 가격 움직임이 작은 평온한 날에 비교를 반복합니다. 그런 날에는 달러로 딱 떨어지는 금액을 놓치는 경우가 더 적지만, 전혀 없는 것은 아닙니다.
- **F5** (major, segment 39): “금액은 평온한 날에 가장 많이 나타납니다” can be read as saying calm days have the greatest number of dollar-round amounts. The heading describes where dollar rounding shows up most clearly in the measured share.  
  Proposed fix: 달러로 딱 떨어지는 것으로 집계된 소액 출력의 비율은 평온한 날에 가장 높습니다
- **F6** (critical, segment 73): “토큰 프로토콜이 영향을 미쳤을 가능성과 부합” recasts the observed timing match as a claim about possible causal influence. The English reports that the timing fits token protocols and then says the data cannot identify the relevant outputs.  
  Proposed fix: 증가 시점은 토큰 프로토콜의 활동 시기와 부합하지만, 이 데이터로는 어느 출력이 토큰 프로토콜과 관련됐는지 식별할 수 없습니다.
- **F7** (critical, segment 83): “반올림 측정” suggests a measurement based on rounding values. The study measures whether recorded amounts are already round under its criteria.  
  Proposed fix: 이제 가격이 비트코인으로 정해진다는 말을 듣는다면, 금액이 어느 단위로 딱 떨어지는지를 보는 이 지표는 그 주장을 거의 뒷받침하지 않습니다.
- **F8** (major, segment 104): “비트코인 경제를 발견 하나씩 이해합니다” is a broken calque: it does not clearly convey that each finding helps readers understand Bitcoin’s economy.  
  Proposed fix: 발견을 하나씩 살펴보며 비트코인 경제를 이해합니다.
- **F9** (critical, segment 111): “2015–19년 평균 21.5%에서 2022–26년 6.7%로” marks only the first figure as a mean. The 6.7% is also a mean of yearly shares, not a share pooled over all outputs in the later period.  
  Proposed fix: 1,000 sats의 배수인 출력의 비율은 2015–19년 평균 21.5%에서 2022–26년 평균 6.7%로 떨어졌습니다.
- **F10** (critical, segment 354): “한 번도 검증하지 않은 대안” can mean alternatives that were tried but never validated. “The ones never tested” says those alternatives were not tested at all.  
  Proposed fix: 결과를 약하게 하거나 뒤집는 대안과 한 번도 시험하지 않은 대안도 포함합니다.
- **F11** (critical, segment 366): “그 반올림” says the revised text describes rounding the amounts, rather than whether the recorded amounts are round. “결제” departs from the fixed term “지불,” and “당신에게 의미하는 것” does not match the Korean heading in segment 82.  
  Proposed fix: 검색 제목, 독자 질문, 차트 설명 두 개, 그리고 &quot;여러분에게 주는 의미&quot;는 이제 지불, 사람들의 송금, 가격 책정이 아니라 비트코인 네트워크에 기록된 금액과 그 금액이 어느 단위로 딱 떨어지는지를 설명합니다.

## Could not verify

- The official English title of the linked methods note in segment 100 is not supplied. I could not verify whether the link text is a cited title, which would require keeping the English and adding the Korean translation in square brackets, or descriptive link text.
