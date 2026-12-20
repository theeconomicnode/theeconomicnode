# Translation review: /ko/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `e9a1c7e2014076a6d1f75af9f1cc2d0b398322ebf3f1f532859ba571f58ffbc7`; 14306 tokens in, 6060 out; about $0.04.

## Verdict

Only after the fixes below. The Korean needs to distinguish the estimated excess of round-dollar amounts from individual amounts identified as non-random, preserve the difference between a clue and proof, and clarify several labels and summaries for readers who encounter them on their own.

## Findings

- **F1** (major, segment 2): “보유될까” asks whether bitcoin is held, rather than whether it is saved. The search description loses the spending-versus-saving question used on the page.  
  Proposed fix: 처음이신가요? ‘비트코인은 쓰일까, 저축될까?’처럼 돈에 관한 쉬운 질문으로 시작해, 우리 연구가 무엇을 발견했고 무엇을 보여 주지 못하는지 확인해 보세요.
- **F2** (major, segment 5): “규칙을 어기는 편이 이득일 때” changes bending the rules into outright rule-breaking.  
  Proposed fix: 규칙을 편법으로 이용하면 이득을 볼 수 있을 때도 채굴자는 규칙을 따를까요?
- **F3** (major, segment 8): “체인이 보여 주는 것” leaves Korean readers to guess what “체인” refers to. The filter label should identify Bitcoin’s public record in plain language.  
  Proposed fix: Replace only “체인이 보여 주는 것” with “비트코인 공개 기록이 보여 주는 것”.
- **F4** (major, segment 20): “크기가 어느 정도인지” does not tell a newcomer that coin size means the amount of bitcoin in a coin, not its physical or data size.  
  Proposed fix: 우리가 볼 수 있는 것은 사람이 아니라 코인뿐입니다. 코인이 얼마나 자주 움직이는지, 각 코인에 비트코인이 얼마나 들어 있는지를 볼 수 있습니다.
- **F5** (major, segment 21): In the translated title, “큰 비트코인 코인” does not make clear that “big” refers to the amount of bitcoin the coin contains.  
  Proposed fix: Replace the bracketed translation with [비트코인에서는 금액이 큰 코인이 더 빨리 움직이지만 격차는 좁아졌다].
- **F6** (critical, segment 22): “각 그룹의 보유량 대비” introduces undefined groups and can read as a comparison between groups of holders. The comparison is between coins of different amounts, relative to the quantity of bitcoin held in them.  
  Proposed fix: 코인에 담긴 비트코인의 양을 기준으로 비교하면, 금액이 큰 코인에 담긴 비트코인이 금액이 작은 코인에 담긴 비트코인보다 훨씬 더 자주 쓰입니다. 다만 그 격차는 2014–19년 이후 크게 좁아졌습니다.
- **F7** (major, segment 25): In the translated title, “작은 비트코인 코인” does not make clear that “small” refers to the amount of bitcoin the coin contains.  
  Proposed fix: Replace the bracketed translation with [비트코인에서 금액이 작은 코인은 더 자주 움직이고, 전체 비트코인은 덜 자주 움직인다].
- **F8** (critical, segment 26): “예전의 같은 나이 코인” can be read as coins from the same generation. The comparison is with historical coins at the same elapsed time since creation, not coins created at the same time.  
  Proposed fix: 금액이 작은 비트코인 코인은 생성된 뒤 같은 기간이 지난 시점의 과거 코인보다 더 자주 쓰입니다. 반면 비트코인 전체로 보면 사용 빈도가 낮아졌으며, 그 하락분 중 코인이 더 오래되었다는 사실만으로 설명되는 부분이 얼마나 되는지는 아직 밝혀지지 않았습니다.
- **F9** (major, segment 30): “비트코인에서 딱 떨어지는 주요 단위에 맞는 경우” makes roundness a property of the units and can read as an exact match to a unit. The source compares whether the recorded amounts are round when expressed in dollars or in bitcoin’s main round units.  
  Proposed fix: 비트코인 네트워크에 기록된 소액은 이제 비트코인의 주요 단위를 기준으로 딱 떨어지는 경우보다 달러로 환산했을 때 딱 떨어지는 경우가 더 많습니다. 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.
- **F10** (critical, segment 39): “약 2.7건은 우연을 넘어” reads as identifying individual amounts as more than chance. The 2.7 is the estimated number of round-dollar amounts above the chance expectation per 100 amounts under $10,000. “대부분 $3,000 미만입니다” also leaves it unclear that the $3,000 threshold describes where most of that excess occurs.  
  Proposed fix: $10,000 미만의 비트코인 금액 100건당, 미국 달러로 환산했을 때 딱 떨어지는 금액은 우연만으로 예상되는 수보다 약 2.7건 더 많습니다. 이 초과분은 대부분 $3,000 미만에서 나타나며, 유로, 위안, 엔, 파운드로 환산했을 때는 이런 패턴이 거의 또는 전혀 나타나지 않습니다.
- **F11** (critical, segment 41): “증거는 아닙니다” says the pattern is not evidence. The source says it is a clue, but not proof.  
  Proposed fix: 달러로 딱 떨어지는 금액은 그 금액이 어떤 단위로 정해졌는지에 대한 단서이지만, 그것만으로 그 단위를 확정할 수는 없습니다.
- **F12** (major, segment 48): “풀” and “단일 풀” do not identify the actor as a mining pool. “이 합계” also suggests one sum rather than the aggregate figures in which a single pool’s actions might not be visible.  
  Proposed fix: <b>보여 주지 않는 것:</b> 이 연구로는 채굴 풀이 블록 공간을 일부러 비워 두는 일이 전혀 없다고 말할 수 없습니다. 채굴 풀 한 곳이 그렇게 하더라도 그 영향이 이 집계 수치에 반드시 나타나는 것은 아닙니다.
- **F13** (major, segment 49): In the translated title, “작은 비트코인 코인” does not make clear that “small” refers to the amount of bitcoin the coin contains.  
  Proposed fix: Replace the bracketed translation with [비트코인에서 금액이 작은 코인은 더 자주 움직이고, 전체 비트코인은 덜 자주 움직인다].
- **F14** (major, segment 54): “규칙의 허점을 이용하는 편이 이득이 될 때” leaves out the point that the rules themselves create the incentive to bend them.  
  Proposed fix: 규칙 자체가 편법을 쓰는 채굴자에게 이득을 주는 경우, 채굴자들은 실제로 편법을 쓸까요?
- **F15** (critical, segment 56): “235개 전체에서” can imply that no sign was found in every period individually, rather than in an analysis covering 235 periods. “타임스탬프의 조정 폭” can also imply that deliberate adjustment was observed, whereas the source reports only a small shift in recorded times.  
  Proposed fix: 2009년 이후의 두 주 단위 기간 235개를 살펴본 결과, 채굴자들이 함께 다음 기간의 채굴을 더 쉽게 만들었다는 징후는 찾지 못했습니다. 블록 생성 속도는 의미 있는 수준으로 느려지지 않았고, 기록된 시각이 어긋난 정도도 미미했습니다.
- **F16** (major, segment 58): “한 풀” does not identify a mining pool, one of the two kinds of actors whose isolated manipulation the study cannot rule out.  
  Proposed fix: <b>보여 주지 않는 것:</b> 채굴자 한 명이나 채굴 풀 한 곳이 단독으로 조작했을 가능성, 또는 우리가 미리 정해 둔 기준에 못 미치는 효과는 배제할 수 없습니다.

## Could not verify

- Whether the Korean attribute strings in segments 9–11 are inserted as the rendered tooltips for the buttons in segment 8.
