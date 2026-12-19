# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f01d21d15c7baa702c67cc36d0d390af53aae0af9abfdcd87daf63dc627f851d`; 29117 tokens in, 10602 out; about $0.08.

## Verdict

Only after the fixes below. The Korean needs to distinguish when mining becomes easier, what the last-day comparison measures, and what was and was not held back before confirmation. Several summaries and chart labels also need clearer wording so that readers do not mistake a difference in recorded timestamps for a change to a clock.

## Findings

- **F1** (critical, segment 2): “다음 난이도 조정 때 채굴을 쉽게 하려고” places the benefit at the moment of the reset, rather than making mining easier through the next reset. “고립된 효과” also obscures that effects confined to individual cases cannot be ruled out.  
  Proposed fix: 2009년부터 2026년까지의 데이터에서는 비트코인 채굴자들이 다음 난이도 조정에서 난이도를 낮추려고 채굴 속도를 늦추거나 블록에 기록되는 시각을 바꿨다는 증거가 없습니다. 규모가 작거나 일부 사례에 국한된 효과는 배제할 수 없습니다.
- **F2** (major, segment 5): “직전 두 주가 얼마나 걸렸는지” makes it sound as if two calendar weeks themselves can take more or less time. The English uses “the last two weeks” as shorthand for the preceding difficulty period.  
  Proposed fix: 약 두 주마다 비트코인은 직전 난이도 기간에 해당하는 블록이 모두 생성되는 데 걸린 시간에 따라 채굴을 더 쉽게 또는 더 어렵게 만듭니다.
- **F3** (major, segment 12): “시계를 의미 있게 밀어 놓은” can be read as changing an actual clock. This heading summarizes a test of how much later the recorded timestamp was, not a measurement of a clock adjustment.  
  Proposed fix: <b>기록 시각이 의미 있는 수준으로 늦어지지는 않았습니다.</b>
- **F4** (critical, segment 13): “검정에 쓰지 않은” adds that none of the other half was used in the test. Segment 168 discloses that the halves share boundary timestamps.  
  Proposed fix: <b>규칙을 먼저 고정했습니다.</b> 나머지 절반의 기간을 먼저 탐색한 뒤 규칙을 고정해 비트코인에 기록하고, 그 뒤에 검정을 한 번만 실행했습니다.
- **F5** (major, segment 14): “고립된 조작” does not clearly convey manipulation confined to individual cases, an explicit limit on what the study can see.  
  Proposed fix: <b>볼 수 없는 것:</b> 개별 채굴자나 풀이 한 일, 일부 사례에 국한된 조작, 우리가 정한 기준보다 작은 효과.
- **F6** (major, segment 22): “살펴보기에 유난히 분명한 자리” is a literal rendering that obscures the point: the public record makes Bitcoin an unusually clear setting in which to look for coordination.  
  Proposed fix: 그래서 비트코인에서는 채굴자들이 공조하는지를 다른 곳보다 뚜렷하게 살펴볼 수 있습니다. 그래도 채굴자들은 공조할까요?
- **F7** (critical, segment 63): “그 앞날들의 추세” can mean the trend of the days ahead, reversing the reference period. The sentence also makes it hard to tell that 1.6% is the last-day slowdown after adjustment for the same measure taken mid-period.  
  Proposed fix: 기간 마지막 날에 블록이 그 이전 며칠의 추세보다 얼마나 느리게 나왔는지 구한 뒤 기간 중반의 같은 측정값을 빼면, 평균 둔화는 1.6%였습니다(범위: −0.7%~+3.9%).
- **F8** (major, segment 89): “평균 전방 이동” uses a spatial expression and does not tell readers of the alt text that a forward shift means a later recorded time.  
  Proposed fix: 비트코인 난이도 재설정: 마지막 타임스탬프에 기록된 시각이 평균적으로 얼마나 더 늦었는지를 시대별로 보여 주는 세로 막대 차트: 2012년까지 35초(48개 기간), 2013–17년 73초(69개 기간), 2018–21년 32초(49개 기간), 2022–26년 131초(69개 기간). 점선은 600초를 표시합니다.
- **F9** (major, segment 100): “평균 전방 이동” again fails to express the direction in time: the chart shows how much later the last timestamp was.  
  Proposed fix: 비트코인 난이도 재설정: 마지막 타임스탬프에 기록된 시각이 평균적으로 얼마나 더 늦었는지를 시대별로 보여 주는 세로 막대 차트: 2012년까지 35초(48개 기간), 2013–17년 73초(69개 기간), 2018–21년 32초(49개 기간), 2022–26년 131초(69개 기간). 점선은 600초를 표시합니다.
- **F10** (major, segment 127): “공유되는 보상을 주지만” can suggest that the protocol pays a shared reward, and “개인적인 비용” suggests a personal expense. The contrast is between the benefit of easier mining for all miners and the cost borne by whichever miner slows down.  
  Proposed fix: 비트코인의 난이도 규칙상 채굴자들이 함께 채굴 속도를 늦추면 그 이익은 모든 채굴자에게 돌아가지만, 비용은 실제로 속도를 늦춘 채굴자가 부담합니다.
- **F11** (major, segment 128): “고립된 조작” obscures the distinction between the systematic coordination tested and manipulation confined to individual cases, which the study cannot exclude.  
  Proposed fix: 일부 사례에 국한된 조작이나 우리가 미리 정한 기준보다 작은 효과는 배제하지 못합니다.
- **F12** (major, segment 130): “한 채굴자나 풀의 고립된 조작” can suggest that the miner or pool is isolated, rather than that the manipulation is confined to one miner or pool.  
  Proposed fix: 채굴자 한 명이나 채굴 풀 한 곳에 국한된 조작, 또는 우리가 미리 정한 기준보다 작은 효과는 배제할 수 없습니다.
- **F13** (critical, segment 137): “행동에 나서는 쪽은 누구일까요?” asks who takes action under the condition stated, rather than retaining the uncertainty about who might act.  
  Proposed fix: 그러면 더 흥미로운 질문이 남습니다. 평균에 가려 드러나지 않는다면, 어느 채굴자나 풀이 그런 행동에 나설 가능성이 있을까요?
- **F14** (major, segment 145): In “채굴자는 꺼져 있는 동안,” the miner reads as the thing that is switched off. It is the machines' downtime that costs the miner a chance to find blocks.  
  Proposed fix: 기계를 끄는 채굴자는 기계가 꺼져 있는 동안 자신이 채굴할 수 있었을 블록을 포기하고, 이득의 대부분은 다른 모든 채굴자에게 돌아갑니다.
- **F15** (critical, segment 163): “주소를 판매하지 않습니다” states the practice but drops the explicit “never” in the privacy assurance.  
  Proposed fix: 이메일 주소는 절대 판매하지 않습니다.
- **F16** (critical, segment 168): “접근을 물리적으로 차단하지는 않았습니다” recasts a disclosure about the data not being physically withheld as a statement about not physically blocking access. The point is that the even-period data were not physically set apart, despite no even-period result being computed before the freeze.  
  Proposed fix: 동결 전에 짝수 기간의 결과를 계산한 적은 없지만, 짝수 기간 데이터 자체를 물리적으로 따로 떼어 두지는 않았습니다.
- **F17** (critical, segment 173): “같은 기준도 보고합니다” blurs the distinction between the same detection statistic computed on a different half and the decision thresholds. As a result, “두 쌍 모두 기준보다” can be read as comparing the pairs with the power benchmark rather than with the two tests' thresholds.  
  Proposed fix: 동결된 분석은 확인 절반 자체의 산포에 같은 계산을 적용해 얻은 감지 가능 효과 크기도 보고합니다. H1은 3.4%(로그로 0.033), H2는 80초입니다. 두 쌍의 값은 모두 각 검정의 판정 기준보다 한참 낮습니다. 이 차이는 방법이 달라서가 아니라 두 절반의 산포가 달라서 생깁니다.
- **F18** (major, segment 182): “개별 풀의 상쇄 행동” can suggest that pools deliberately took counteracting action. The unresolved question is whether the effects of different pools' behaviour cancel out and thereby hide smaller or isolated effects.  
  Proposed fix: 개별 풀의 행동이 서로 상쇄되어 더 작거나 일부 사례에 국한된 효과가 가려지는지는 아직 밝혀지지 않았습니다.
- **F19** (critical, segment 237): “영을 제외하는 것은” can mean that the analysts actively excluded zero. The English says that whether the interval excluded zero was not a decision criterion frozen in advance.  
  Proposed fix: 구간에 0이 포함되지 않는다는 점은 동결된 판정 규칙에 들어 있지 않았으므로, 이 결과는 기준에 못 미치고 재현되지 않은 작은 이동으로 보고합니다.
- **F20** (major, segment 243): “더 넓은 블록 표” does not make clear that the frozen analysis read a table with additional columns, not a table covering more blocks.  
  Proposed fix: 동결된 분석은 우리의 블록 공급 연구에서 가져온, 열이 더 많은 블록 표를 읽었습니다.
- **F21** (major, segment 246): In “난이도 조정 시점에 체인 데이터로 … 검정한,” the time phrase can modify when the earlier studies performed their tests. It should locate the slowdown or timestamp shift being tested.  
  Proposed fix: 검토한 선행 연구 가운데, 비트코인의 난이도 조정 시점에 블록 생성이 둔화하거나 타임스탬프가 더 늦은 쪽으로 이동하는지를 블록체인 데이터로 검정한 연구는 찾지 못했습니다.
- **F22** (major, segment 295): “채굴자를 무엇에 대해 검정했는지” reads as if the miners themselves were tested, rather than their effect on next-period mining. In a revision log, “다시 쓰이는” can also mean rewritten, whereas the standard applies to text reused outside its original context.  
  Proposed fix: 이제 한 문장으로 요약한 발견에 검정 대상, 즉 채굴자들이 다음 기간의 채굴을 쉽게 만들었는지가 명시되어 홈페이지와 검색 결과에서도 뜻이 정확히 전달됩니다. <span class="muted">이유: 작성 기준(2026년 12월 19일): 다른 곳에서 재사용하는 모든 문구는 제목 없이도 그 자체로 이해할 수 있어야 합니다.</span>

## Could not verify

- The linked methods note's published title is not supplied, so I could not determine whether segment 157 uses a title citation that requires the English title and a bracketed Korean translation.
- Chart labels, table cells and citation text not included in the supplied segments could not be checked.
