# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `a8b675bc0b6562169f1dd6367c2c4dbbf0f1680061558a4c0c52bbda4df0786b`; 31819 tokens in, 11127 out; about $0.09.

## Verdict

Only after the fixes below. The Korean version needs corrections to the scope of two claims, the wording of several limitations, and chart labels that obscure what was measured or which data were used.

## Findings

- **F1** (major, segment 1): The standalone title omits the miners from both clauses: “채굴 난이도 조정의 유혹, 이용한 흔적은 없다” does not say who faces the temptation or whose actions the study looked for.  
  Proposed fix: 비트코인 채굴 난이도 조정은 채굴자에게 유혹이 되지만, 채굴자들이 그 유혹에 따라 행동했다는 징후는 없습니다
- **F2** (major, segment 2): “고립된 효과” reads as disconnected effects, not effects confined to isolated cases. The distinction matters in the standalone description because it states what the study cannot rule out.  
  Proposed fix: 효과가 작았거나 일부 사례에만 나타났을 가능성은 배제할 수 없습니다.
- **F3** (major, segment 5): “직전 두 주가 얼마나 걸렸는지” sounds as if the network measures how long a fixed span of two weeks lasts. “모든 사람에게” also broadens the beneficiaries from all miners to everyone.  
  Proposed fix: 약 두 주마다 비트코인은 직전 기간의 블록을 생성하는 데 실제로 걸린 시간에 따라 채굴을 더 쉽게 하거나 더 어렵게 합니다. 그래서 조정 전에 블록이 느리게 나왔다면, 그 뒤에는 모든 채굴자에게 채굴이 더 쉬워집니다.
- **F4** (major, segment 12): “시계를 의미 있게 밀어 놓은 흔적” suggests a change to the clock itself. The measured quantity is how much later the recorded time was than the estimated time without a shift; “있었을 시각이라는 우리의 추정” obscures that comparison.  
  Proposed fix: <b>기록 시각은 의미 있을 만큼 늦어지지 않았습니다.</b> 각 기간의 마지막 타임스탬프에 적힌 시각은, 시각이 밀리지 않았다면 기록됐을 것으로 추정한 시각보다 평균 74초 늦었습니다.
- **F5** (major, segment 14): “풀” is an unexplained abbreviation in this standalone bullet, and “고립된 조작” does not clearly convey manipulation confined to isolated cases.  
  Proposed fix: <b>이 분석으로는 확인할 수 없는 것:</b> 개별 채굴자나 채굴 풀이 한 일, 일부 사례에 국한된 조작, 우리가 정한 기준보다 작은 효과.
- **F6** (major, segment 19): “그 블록들이 얼마나 걸렸는지” leaves the timed event unstated, and “작업의 어려움을 다시 정합니다” obscures that the network adjusts mining difficulty.  
  Proposed fix: 그래서 2,016개 블록마다, 즉 대략 두 주마다 그 블록들을 생성하는 데 걸린 시간을 확인하고 채굴 난이도를 조정합니다.
- **F7** (major, segment 22): “살펴보기에 유난히 분명한 자리” does not convey what the public records make unusually clear: they make this a setting where researchers can look for coordination.  
  Proposed fix: 그래서 비트코인은 채굴자들이 공조하는지 살펴보기에 유난히 좋은 사례입니다.
- **F8** (major, segment 30): In standalone alt text, “확인” can read as a confirmed outcome rather than the periods used for testing, “탐색 절반” does not clearly identify the other group, and “타임스탬프 이동” does not say that positive values mean later recorded times.  
  Proposed fix: 비트코인 난이도 조정: 각 추정치를 의미 있는 최소 효과에 대한 비율로 환산해 점과 구간으로 표시한 차트입니다. 검정에 사용한 기간: 마지막 날 블록 생성 둔화 +1.6%(−0.7%~+3.9%), 마지막 타임스탬프가 예상보다 늦은 정도 +74초(+18~+132초). 먼저 탐색한 나머지 절반의 기간에서는 각각 −0.8%와 −48초였습니다. 점선은 100%를 표시합니다.
- **F9** (major, segment 32): “마지막 날 둔화, 확인” can be read as confirmation that a slowdown occurred. The label identifies the estimate from the periods used for testing.  
  Proposed fix: <tspan font-weight="650">마지막 날 블록 생성 둔화(검정에 사용한 기간):</tspan> +1.6%(−0.7%~+3.9%)
- **F10** (major, segment 33): “이동, 확인” neither identifies the tested group clearly nor says that the signed measure is defined in the direction of a later recorded time.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프가 예상보다 늦은 정도(검정에 사용한 기간):</tspan> +74초(+18~+132초)
- **F11** (major, segment 34): “탐색 절반” does not clearly name the group as the half of the periods used for exploration.  
  Proposed fix: <tspan font-weight="650">마지막 날 블록 생성 둔화(먼저 탐색한 절반의 기간):</tspan> −0.8%(−3.0%~+1.5%)
- **F12** (major, segment 35): “이동, 탐색 절반” obscures both the sign convention and the group: −48 seconds is a negative estimate on a measure defined toward later times, for the half explored first.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프가 예상보다 늦은 정도(먼저 탐색한 절반의 기간):</tspan> −48초(−103~+5초)
- **F13** (major, segment 36): In standalone alt text, “확인” can read as a confirmed outcome, “탐색 절반” does not clearly identify the comparison group, and “타임스탬프 이동” leaves the direction of the measure unclear.  
  Proposed fix: 비트코인 난이도 조정: 각 추정치를 의미 있는 최소 효과에 대한 비율로 환산해 점과 구간으로 표시한 차트입니다. 검정에 사용한 기간: 마지막 날 블록 생성 둔화 +1.6%(−0.7%~+3.9%), 마지막 타임스탬프가 예상보다 늦은 정도 +74초(+18~+132초). 먼저 탐색한 나머지 절반의 기간에서는 각각 −0.8%와 −48초였습니다. 점선은 100%를 표시합니다.
- **F14** (major, segment 38): “마지막 날 둔화, 확인” can be read as confirmation that a slowdown occurred, rather than as a label for the periods used for testing.  
  Proposed fix: <tspan font-weight="650">마지막 날 블록 생성 둔화(검정에 사용한 기간):</tspan> +1.6%(−0.7%~+3.9%)
- **F15** (major, segment 39): “이동, 확인” obscures both the direction of the measure and the fact that “confirmation” names the tested group, not the outcome.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프가 예상보다 늦은 정도(검정에 사용한 기간):</tspan> +74초(+18~+132초)
- **F16** (major, segment 40): “탐색 절반” does not clearly name the group as the half of the periods used for exploration.  
  Proposed fix: <tspan font-weight="650">마지막 날 블록 생성 둔화(먼저 탐색한 절반의 기간):</tspan> −0.8%(−3.0%~+1.5%)
- **F17** (major, segment 41): “이동, 탐색 절반” obscures the direction of the measure and which half of the periods the estimate describes.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프가 예상보다 늦은 정도(먼저 탐색한 절반의 기간):</tspan> −48초(−103~+5초)
- **F18** (major, segment 52): “마지막 타임스탬프 이동” names a generic movement and loses the English label’s direction toward a later recorded time.  
  Proposed fix: 마지막 타임스탬프가 예상보다 늦은 정도(초)
- **F19** (major, segment 58): “마지막 타임스탬프 이동” does not explain that the measure is defined toward later recorded times, even when the estimate is negative.  
  Proposed fix: 마지막 타임스탬프가 예상보다 늦은 정도(초)
- **F20** (major, segment 63): “마지막 날에 블록은 … 평균 얼마나 느리게 나왔는지를 … 비교하면 1.6%였습니다” obscures what the 1.6% measures. It is the last-day slowdown relative to trend after subtracting the corresponding mid-period measure, not the raw last-day slowdown.  
  Proposed fix: 기간 마지막 날에 블록이 앞선 날들의 추세보다 얼마나 느리게 나왔는지 측정하고, 기간 중반에 같은 방식으로 잰 값을 빼면 평균 1.6%였습니다(범위: −0.7%~+3.9%).
- **F21** (major, segment 67): “난이도 기간 14일 각각에서” is an opaque label in standalone alt text. It does not tell a Korean reader that the 14 days are the days between difficulty adjustments.  
  Proposed fix: Replace the lead-in before the numbered day values with: “비트코인 난이도 조정: 두 조정 사이 14일 동안 하루하루 블록이 해당 기간의 추세보다 얼마나 느리거나 빠르게 나왔는지 235개 기간에 걸쳐 평균한 선 차트입니다:”
- **F22** (major, segment 73): “난이도 기간 14일 각각에서” is an opaque label in standalone alt text. It does not tell a Korean reader that the 14 days are the days between difficulty adjustments.  
  Proposed fix: Replace the lead-in before the numbered day values with: “비트코인 난이도 조정: 두 조정 사이 14일 동안 하루하루 블록이 해당 기간의 추세보다 얼마나 느리거나 빠르게 나왔는지 235개 기간에 걸쳐 평균한 선 차트입니다:”
- **F23** (major, segment 89): “평균 전방 이동” sounds like physical movement and does not tell a reader of the alt text that the values represent later times on the timestamp measure.  
  Proposed fix: Replace “시대별로 마지막 타임스탬프의 평균 전방 이동을 나타낸 막대 차트” with “각 난이도 조정 직전 마지막 타임스탬프가 예상보다 얼마나 늦었는지 시기별로 평균해 보여 주는 막대 차트”
- **F24** (major, segment 100): “평균 전방 이동” sounds like physical movement and does not tell a reader of the alt text that the values represent later times on the timestamp measure.  
  Proposed fix: Replace “시대별로 마지막 타임스탬프의 평균 전방 이동을 나타낸 막대 차트” with “각 난이도 조정 직전 마지막 타임스탬프가 예상보다 얼마나 늦었는지 시기별로 평균해 보여 주는 막대 차트”
- **F25** (major, segment 128): “고립된 조작” suggests disconnected manipulation rather than manipulation limited to isolated instances, which the study explicitly cannot exclude.  
  Proposed fix: 이 결과가 일부 사례에 국한된 조작이나 우리가 미리 정한 기준보다 작은 효과까지 배제하는 것은 아닙니다.
- **F26** (major, segment 130): “한 채굴자나 풀의 고립된 조작” blurs the distinction between who acted and whether the manipulation was confined to an isolated case.  
  Proposed fix: 어느 한 채굴자나 채굴 풀이 일부 사례에서 조작했을 가능성이나, 효과가 우리가 미리 정한 기준보다 작았을 가능성은 배제할 수 없습니다.
- **F27** (major, segment 134): “이어진 기간” names adjacency rather than dependence, and “이웃한 기간이 함께 움직인다면” sounds as though the periods themselves move. The limitation concerns values from neighboring periods moving together.  
  Proposed fix: <b>기간 간 연관성.</b> 구간을 계산할 때 각 기간을 독립적인 것으로 취급했습니다. 서로 이웃한 기간의 값이 함께 움직인다면 실제 불확실성의 범위는 다소 더 넓습니다.
- **F28** (critical, segment 148): “비트코인 역사 전체” asserts complete historical coverage. The English says the study looked across Bitcoin’s history, and the methods specify that some periods were excluded.  
  Proposed fix: 비트코인의 여러 시기에 걸쳐 통상적인 채굴 양상을 살펴보았고, 평균적으로 기록 시각이 의미 있을 만큼 늦어졌다는 징후는 찾지 못했습니다.
- **F29** (major, segment 160): “돈을 발견 하나씩 이해합니다” is not intelligible Korean and can be misread as discovering money. The English says the project builds understanding of money through Bitcoin, one research finding at a time.  
  Proposed fix: 비트코인에 관한 발견을 하나씩 쌓아 가며 돈을 이해합니다.
- **F30** (critical, segment 167): “데이터에 대한 접근을 물리적으로 차단하지는 않았습니다” frames the disclosure as the absence of a physical access barrier. The English says the even-period data themselves were not held apart, even though no even-period result had been computed.  
  Proposed fix: 동결 전에 짝수 기간의 결과를 계산한 적은 없지만, 짝수 기간 데이터 자체를 별도로 격리해 두지는 않았습니다.
- **F31** (major, segment 172): “같은 기준도 보고합니다” can be read as reporting the same threshold. The analysis reports a new pair of detection-capability estimates calculated in the same way from a different half’s spread.  
  Proposed fix: 동결된 분석에서는 확인에 사용한 절반의 산포를 바탕으로 같은 방식으로 계산한 값도 보고합니다. H1은 3.4%(로그로 0.033), H2는 80초입니다.
- **F32** (critical, segment 181): “체계적 조율은 없습니다” reads as a general present-tense assertion. The English lists an interpretation of the study’s results, not a claim that such coordination is absent at all times.  
  Proposed fix: 분석한 기간에는 난이도 시계를 둘러싼 경제적으로 의미 있는 체계적 공조가 없었던 것으로 해석됩니다.
- **F33** (critical, segment 244): “논증했습니다” makes the claim that the strategy exposes coins to attacks sound established by demonstration. The English distinguishes what the authors showed in their model from what they argued about exposure to attacks.  
  Proposed fix: 그 전략이 코인을 공격에 노출시킨다고 주장했습니다.
- **F34** (major, segment 270): “OpenTimestamps 증명, 합성 테스트, 분할 파일 포함” makes the proof sound like another item included in the manifest. The English identifies it as the proof for the manifest and lists the synthetic tests and split file alongside the frozen protocol.  
  Proposed fix: <b>프로토콜:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a>(SHA-256 <code>6e1fee56…1956</code>)는 매니페스트 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a>(SHA-256 <code>4826cc57…d59d</code>)에 동결했습니다. 이 매니페스트의 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps 증명</a>을 제공합니다. 합성 테스트와 분할 파일도 동결 대상에 포함됩니다.

## Could not verify

- Which chart instances are marked page-only, and where the duplicate chart texts are rendered; the segments do not include chart metadata or rendered charts.
