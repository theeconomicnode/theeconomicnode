# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `300ffb397a9620ad383d07857aff04ebabc6bfec0c92d955ddebb2a25a998146`; 32092 tokens in, 9033 out; about $0.08.

## Verdict

Only after the fixes below. The Korean is generally faithful, but several passages could mislead readers about what was measured, how the chart’s days were defined, or what the audit record establishes.

## Findings

- **F1** (major, segment 1): The standalone title drops the actor: “유혹, 이용한 흔적은 없다” does not say who has the incentive or whose conduct the study looked for.  
  Proposed fix: 비트코인 채굴 난이도 조정은 채굴자에게 이를 이용할 유인을 주지만, 실제로 그렇게 했다는 징후는 없습니다
- **F2** (critical, segment 5): “실제로 걸린 시간” implies the reset uses the actual elapsed time. The English does not make that claim here, and the study distinguishes recorded block times from actual arrival times.  
  Proposed fix: 약 두 주마다 비트코인은 직전 조정 주기의 블록 생성에 걸린 시간을 기준으로 그 작업을 더 쉽게 또는 더 어렵게 만듭니다.
- **F3** (critical, segment 67): “두 조정 사이 14일 동안” reads as an elapsed span of 14 calendar days. The 14 refers to the day-sized intervals into which the study divides each difficulty period.  
  Proposed fix: Replace the opening through “선 차트:” with “비트코인 채굴 난이도 조정: 각 난이도 주기를 하루에 해당하는 구간 14개로 나누고, 구간마다 블록이 해당 주기의 추세보다 얼마나 느리거나 빠르게 나왔는지 235개 주기에 걸쳐 평균한 선 그래프:”
- **F4** (critical, segment 73): “두 조정 사이 14일 동안” again makes the 14 plotted intervals sound like an elapsed span of 14 calendar days.  
  Proposed fix: Replace the opening through “선 차트:” with “비트코인 채굴 난이도 조정: 각 난이도 주기를 하루에 해당하는 구간 14개로 나누고, 구간마다 블록이 해당 주기의 추세보다 얼마나 느리거나 빠르게 나왔는지 235개 주기에 걸쳐 평균한 선 그래프:”
- **F5** (major, segment 127): “공유되는 보상을 주지만” can sound as though the protocol pays a shared mining reward. The benefit here is easier mining for everyone, while those who slow down bear the cost themselves.  
  Proposed fix: 비트코인의 난이도 규칙에 따르면, 채굴자들이 함께 속도를 늦췄을 때 이후 채굴이 쉬워지는 이익은 모든 채굴자에게 돌아가지만, 속도를 늦추는 비용은 그렇게 한 채굴자만 부담합니다.
- **F6** (critical, segment 137): “행동에 나서는 쪽은 누구일까요?” asks who acts, rather than who might act. The question should not imply that the study established that anyone acted.  
  Proposed fix: 그러면 더 흥미로운 질문이 남습니다. 평균에 드러나지 않는다면, 어떤 채굴자가 그런 행동을 할 가능성이 있을까요?
- **F7** (major, segment 181): “난이도 시계를 둘러싼 분석한 기간에는” attaches “around the difficulty clock” to the analysis period rather than to the coordination, obscuring what the interpretation is about.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">발견 4</a> · 해석 · <b>미해결</b></span><br>난이도 시계를 둘러싼 경제적으로 의미 있는 체계적 공조는 없었습니다. 개별 채굴 풀의 행동이 서로 상쇄되어 더 작거나 일부 사례에 국한된 효과가 가려지는지는 여전히 알 수 없습니다.
- **F8** (major, segment 205): “예상보다 늦은 정도” makes the formal H2 label sound like a comparison with a predicted timestamp. The label names the signed timestamp-shift measure defined in the methods.  
  Proposed fix: H2 마지막 타임스탬프 이동량(초)
- **F9** (major, segment 254): “비트코인에 타임스탬프를 찍은 매니페스트” can read as though Bitcoin was the object timestamped. The manifest was timestamped using Bitcoin.  
  Proposed fix: 확인에 사용할 절반의 데이터를 열기 전에, 프로토콜과 분석 스크립트 및 테스트를 매니페스트에 동결하고 그 매니페스트에 비트코인으로 타임스탬프를 찍음
- **F10** (critical, segment 270): “합성 테스트와 분할 파일도 동결 대상에 포함됩니다” explicitly claims that both items were frozen. The English explicitly says PF19 was frozen and lists the other materials without making that same assertion about each of them.  
  Proposed fix: <b>프로토콜:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a>(SHA-256 <code>6e1fee56…1956</code>)는 매니페스트 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a>(SHA-256 <code>4826cc57…d59d</code>)에 동결했습니다. 해당 매니페스트의 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps 증명</a>, 합성 테스트, 분할 파일도 함께 제공합니다.
- **F11** (major, segment 276): “타임스탬프의 지연” suggests a delay in recording the timestamp, rather than a shift toward a later value in the recorded time.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">난이도 조정 전 마지막 타임스탬프에 기록된 시각이 더 늦은 쪽으로 이동한 정도</a> <span class="muted">(버전 1)</span>

## Could not verify

- The supplied segments do not identify which charts are marked page-only or show how the labels appear in rendered charts and embeds.
