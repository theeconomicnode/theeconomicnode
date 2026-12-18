# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f48ad644b787fc5670befdcd33b9e9a658960828c52ec4c8c919526797e88bef`; 28262 tokens in, 12222 out; about $0.09.

## Verdict

Only after the fixes below. The Korean needs to distinguish a later value written in a block header from a delay in recording it, preserve the disclosure about access to confirmation data, and state the statistical comparisons clearly enough that readers can tell what was measured.

## Findings

- **F1** (major, segment 2): “시계를 움직였다는” can be read as physically moving or adjusting a clock. The description refers to recording a later time in a block.  
  Proposed fix: 2009년부터 2026년까지의 자료에서, 비트코인 채굴자가 다음 난이도 조정으로 채굴이 더 쉬워지도록 블록 생성 속도를 늦추거나 블록에 더 늦은 시각을 적었다는 증거는 없습니다. 효과가 작거나 일부 사례에만 나타났을 가능성은 배제할 수 없습니다.
- **F2** (major, segment 5): “직전 두 주가 얼마나 걸렸는지” makes the elapsed time sound like the length of a fixed two-week calendar interval. It is the time it took to produce the blocks in the previous adjustment period.  
  Proposed fix: 약 두 주마다 비트코인은 직전 조정 기간의 블록이 생성되는 데 걸린 시간을 기준으로 채굴을 더 쉽게 또는 더 어렵게 만듭니다.
- **F3** (major, segment 8): “기록된 시각도 거의 밀려 있지 않았습니다” can suggest that recording was not running behind schedule, rather than that the recorded time values shifted very little toward later times.  
  Proposed fix: 조정 전에 블록 생성 속도가 의미 있게 느려지지 않았고, 기록된 시각이 더 늦은 쪽으로 이동한 폭도 아주 작았습니다.
- **F4** (major, segment 12): “시계를 의미 있게 밀어 놓은” suggests an action on a clock, while “별다른 이동이 없었다면 있었을 시각” obscures that the 74 seconds are measured against an estimated baseline, not an observed clock change.  
  Proposed fix: <b>기록 시각은 의미 있는 수준만큼 늦지 않았습니다.</b> 기간의 마지막 타임스탬프에 적힌 시각은 그런 이동이 없었을 경우의 추정 시각보다 평균 74초 늦었습니다.
- **F5** (major, segment 22): “살펴보기에 유난히 분명한 자리” does not clearly convey that the public records and competitive setting make Bitcoin an unusually clear case in which to look for coordination.  
  Proposed fix: 그래서 비트코인은 채굴자들이 공조하는지 살펴보기에 이례적으로 좋은 사례입니다.
- **F6** (critical, segment 27): “타임스탬프가 평균 600초 늦게 기록되는 것” can attach the 600-second threshold to a delay in writing the timestamp rather than to the value written.  
  Proposed fix: 시계 검정에서는 타임스탬프에 적힌 시각이 평균 600초 더 늦은 쪽으로 이동하는 것을 기준으로 삼았습니다. 600초는 두 블록 사이의 일반적인 간격입니다.
- **F7** (major, segment 30): “마지막 타임스탬프 지연 +74초” can be read as a delay in recording the final timestamp. The chart shows a shift in the recorded value.  
  Proposed fix: 마지막 타임스탬프에 적힌 시각의 이동량 +74초(+18~+132초)
- **F8** (major, segment 33): “마지막 타임스탬프 지연” can label recording latency rather than a shift in the time value.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 시각 이동량, 확인:</tspan> +74초(+18~+132초)
- **F9** (major, segment 35): “마지막 타임스탬프 지연” can label recording latency rather than a signed shift in the time value.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 시각 이동량, 탐색에 사용한 절반:</tspan> −48초(−103~+5초)
- **F10** (major, segment 36): “마지막 타임스탬프 지연 +74초” can be read as a delay in recording the final timestamp. The chart shows a shift in the recorded value.  
  Proposed fix: 마지막 타임스탬프에 적힌 시각의 이동량 +74초(+18~+132초)
- **F11** (major, segment 39): “마지막 타임스탬프 지연” can label recording latency rather than a shift in the time value.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 시각 이동량, 확인:</tspan> +74초(+18~+132초)
- **F12** (major, segment 41): “마지막 타임스탬프 지연” can label recording latency rather than a signed shift in the time value.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 시각 이동량, 탐색에 사용한 절반:</tspan> −48초(−103~+5초)
- **F13** (major, segment 52): “마지막 타임스탬프 지연(초)” can be read as a latency column, not the shift in the final timestamp value.  
  Proposed fix: 마지막 타임스탬프의 시각 이동량(초)
- **F14** (major, segment 58): “마지막 타임스탬프 지연(초)” can be read as a latency column, not the signed shift in the final timestamp value.  
  Proposed fix: 마지막 타임스탬프의 시각 이동량(초)
- **F15** (major, segment 63): “블록은 … 평균 얼마나 느리게 나왔는지를 … 비교하면 1.6%였습니다” obscures what the 1.6% refers to. It is the last-day slowdown relative to the preceding trend after subtracting the same measure taken mid-period, as explained in segments 79 and 168.  
  Proposed fix: 기간 마지막 날에 블록이 앞선 날들의 추세보다 얼마나 느리게 나왔는지 계산한 뒤, 기간 중반에 같은 방식으로 구한 값을 뺐습니다. 이렇게 구한 둔화는 평균 1.6%였습니다(범위는 −0.7%에서 +3.9%).
- **F16** (major, segment 84): “기록 시각의 작은 지연” can be read as a delay in making the record, rather than as a later recorded value.  
  Proposed fix: 기록된 시각은 조금 더 늦었습니다
- **F17** (major, segment 85): “변화가 관측되었지만” presents a change as directly observed. The English only says the test picked up a small difference, which it then defines relative to an expected time.  
  Proposed fix: 시계 검정에서는 차이가 나타났지만, 그 폭은 작았습니다.
- **F18** (major, segment 88): “타임스탬프가 더 늦게 기록된 정도” can describe when recording took place, not how much later the value in the timestamp was. “지연” repeats that ambiguity for the threshold.  
  Proposed fix: 시대별로 각 기간의 마지막 타임스탬프에 적힌 시각이 더 늦은 쪽으로 이동한 정도의 평균(초)을, 의미 있는 최소 이동량으로 미리 정한 600초와 비교합니다.
- **F19** (major, segment 89): “마지막 타임스탬프의 평균 지연” can describe average recording latency. The bars represent the average forward shift of the time value.  
  Proposed fix: 시대별로 마지막 타임스탬프에 적힌 시각이 더 늦은 쪽으로 이동한 정도의 평균을 보여 주는 막대 차트:
- **F20** (major, segment 90): “시각 지연” can make the threshold sound like the minimum time spent waiting, not the minimum meaningful movement toward a later timestamp value.  
  Proposed fix: 600초 = 기록된 시각을 더 늦은 쪽으로 옮긴 것으로 볼 때 의미 있는 최소 이동량
- **F21** (major, segment 100): “마지막 타임스탬프의 평균 지연” can describe average recording latency. The bars represent the average forward shift of the time value.  
  Proposed fix: 시대별로 마지막 타임스탬프에 적힌 시각이 더 늦은 쪽으로 이동한 정도의 평균을 보여 주는 막대 차트:
- **F22** (major, segment 101): “시각 지연” can make the threshold sound like the minimum time spent waiting, not the minimum meaningful movement toward a later timestamp value.  
  Proposed fix: 600초 = 기록된 시각을 더 늦은 쪽으로 옮긴 것으로 볼 때 의미 있는 최소 이동량
- **F23** (major, segment 122): “앞에 더 쉬운 채굴이 있는 것을 보고” obscures that the miners in this hypothetical anticipate easier mining. “타임스탬프를 밀고” also leaves unclear what the pools would do.  
  Proposed fix: 일부 채굴자는 속도를 늦추고, 다른 채굴자는 곧 채굴이 쉬워질 것으로 보고 속도를 높였다고 해 봅시다. 또는 몇몇 풀만 타임스탬프에 더 늦은 시각을 적고 대부분은 그러지 않았다고 해 봅시다.
- **F24** (major, segment 127): “공유되는 보상을 주지만 … 개인적인 비용” can read as a separate reward paid by the protocol and a personal expense. The point is that every miner shares the benefit, while whoever slows down bears the cost.  
  Proposed fix: 비트코인의 난이도 규칙에 따르면 채굴자들이 함께 속도를 늦출 때 그 이익은 모든 채굴자에게 돌아가지만, 비용은 실제로 속도를 늦춘 채굴자가 부담합니다.
- **F25** (critical, segment 127): “마지막 타임스탬프의 74초 지연” can attach the 74 seconds to a delay in recording rather than to the later value of the final timestamp.  
  Proposed fix: 측정할 수 있었던 유일한 효과는 마지막 타임스탬프에 적힌 시각이 예상보다 74초 늦었다는 점입니다. 이는 기준의 약 팔분의 일이며, 원인은 알려져 있지 않습니다.
- **F26** (major, segment 131): “여러 풀이 서로 상쇄되었다면” says that the pools cancel one another out. It is the effects of their actions that can cancel out in the network-wide measure.  
  Proposed fix: 한 풀이 단독으로 행동하거나 여러 풀의 행동이 서로의 효과를 상쇄하면, 네트워크 전체 수치에는 드러나지 않습니다.
- **F27** (major, segment 139): “블록이나 타임스탬프의 시각을 다르게 정하는가” blurs the distinction between when a pool produces blocks and what times it writes in their timestamps.  
  Proposed fix: 개별 채굴 풀은 두 주마다 이루어지는 조정 전후에, 네트워크 전체 평균으로는 드러나지 않는 방식으로 블록 생성 시점을 조절하거나 타임스탬프에 다른 시각을 기록하나요?
- **F28** (major, segment 140): “타임스탬프가 조금 더 늦게 나타나는” can refer to the timestamp appearing later, not the value recorded in it being later.  
  Proposed fix: 기간의 마지막 타임스탬프에 적힌 시각이 예상보다 조금 늦은 이유는 무엇인가요? 채굴 소프트웨어 때문인가요, 풀의 시계 때문인가요, 아니면 다른 이유가 있나요?
- **F29** (major, segment 147): “의미 있는 밀어내기” gives no intelligible referent for the measured shift in this answer about timestamps.  
  Proposed fix: 비트코인의 역사에 걸쳐 평상시의 양상을 살펴본 결과, 기록된 시각이 평균적으로 의미 있는 정도만큼 더 늦은 쪽으로 이동했다는 흔적은 찾지 못했습니다.
- **F30** (critical, segment 168): “물리적으로 분리해 따로 보관하지는 않았습니다” describes a storage arrangement. The disclosure in “were not physically withheld” is about whether the confirmation data were kept out of reach before the freeze.  
  Proposed fix: 동결 전에 짝수 기간의 결과를 계산한 적은 없지만, 짝수 기간 데이터에 대한 접근이 물리적으로 차단된 것은 아니었습니다.
- **F31** (major, segment 173): “같은 수치도” implies that the numerical values are the same. The English refers to the same detection benchmark recalculated from the confirmation half, which produces different values.  
  Proposed fix: 동결된 분석에는 같은 방식으로 확인에 사용한 절반 자체의 산포에서 계산한 값도 나옵니다. H1은 3.4%(로그로 0.033), H2는 80초입니다.
- **F32** (major, segment 176): “로그 비율” can be read as a ratio of logarithms. H1 is the logarithm of a ratio.  
  Proposed fix: H1은 비율의 로그값입니다.
- **F33** (major, segment 178): “통계적 점검으로 센 데이터 너머에 이르고” does not clearly define inference as using a statistical check to draw a conclusion beyond what was directly counted.  
  Proposed fix: 추론은 통계적 점검을 통해 직접 집계한 데이터의 범위를 넘어 결론을 도출하며,
- **F34** (major, segment 180): The finding label “마지막 타임스탬프 지연” can attach the estimate of 73.7 seconds to recording latency rather than to a shift in the recorded value.  
  Proposed fix: 마지막 타임스탬프에 적힌 시각의 이동량 73.7초
- **F35** (major, segment 184): “타임스탬프 지연” labels the defined statistic as a delay, although it is a signed measure that rises when a later value is written.  
  Proposed fix: <b>타임스탬프의 시각 이동량:</b> 직전 블록에서 마지막 블록까지의 간격에서, 마지막 블록에서 다음 블록까지의 간격을 이전 난이도에 맞춰 조정한 값을 뺀 뒤 절반으로 나눈 값입니다. 실제 시각보다 늦은 시각을 적으면 이 값이 커집니다.
- **F36** (major, segment 206): “H2 마지막 타임스탬프 지연” can make the technical results row look like a test of recording latency.  
  Proposed fix: H2 마지막 타임스탬프의 시각 이동량(초)
- **F37** (major, segment 224): “타임스탬프 지연” labels the era-level H2 mean as a delay rather than a signed shift in the recorded value.  
  Proposed fix: 타임스탬프의 시각 이동량(H2 평균, 초)
- **F38** (major, segment 238): “평균 마지막 날 초과분이 5.1% 느렸습니다” makes the excess itself sound slow. The 5.1% expresses the size of the slowdown represented by that excess.  
  Proposed fix: 검정에 사용한 절반에서는 마지막 날의 평균 초과 소요 시간이 5.1%의 둔화에 해당했습니다(49개 기간).
- **F39** (major, segment 240): “풀이나 템플릿 타이밍 관행” can be parsed as a pool itself or a template convention. The English identifies timing conventions in either case as possible sources of the observed value.  
  Proposed fix: 채굴 풀이나 블록 템플릿에서 시각을 정하는 관행
- **F40** (major, segment 243): “이를 다시 실행하면 두 절반 모두 동일한 결과가 나옵니다” leaves unclear what is rerun and can suggest that the two halves agree with each other. The analysis is rerun on the published columns and reproduces each half’s original results.  
  Proposed fix: 우리는 분석에 사용된 열인 블록 높이와 시각만 공개합니다. 이 두 열로 분석을 다시 실행하면 두 절반 각각의 원래 결과가 그대로 재현됩니다.
- **F41** (major, segment 246): “둔화나 타임스탬프가 더 늦게 기록되는지를” does not state the two test targets in parallel and can make the second sound like a delay in recording.  
  Proposed fix: 검토한 선행 연구 가운데, 체인 데이터로 비트코인의 난이도 조정 시점에 블록 생성이 둔화되는지 또는 타임스탬프에 더 늦은 시각이 적히는지를 검정한 연구는 찾지 못했습니다.

## Could not verify

- The rendered page and any chart labels or table cells not included in the supplied segments.
- Exact dataset column identifiers and the contents of linked research materials.
