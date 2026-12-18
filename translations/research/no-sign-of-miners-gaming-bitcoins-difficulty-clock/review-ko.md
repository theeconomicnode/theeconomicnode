# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4025a8989600059caee2cc2d80199471470c06ed79775eb043f386c247702003`; 28003 tokens in, 16057 out; about $0.11.

## Verdict

Only after the fixes below. Several labels reverse the direction of the timestamp result, and some passages misstate what was measured, what the tests ruled out, or what the proposed rule change would do.

## Findings

- **F1** (major, segment 1): “채굴 난이도 조정의 유혹, 이용한 흔적은 없다” drops Bitcoin and leaves out who faces the incentive and whose behavior was examined.  
  Proposed fix: 비트코인의 채굴 난이도 조정은 채굴자를 유혹합니다. 채굴자들이 그 유인에 따라 행동했다는 흔적은 없습니다.
- **F2** (critical, segment 2): “다음 난이도 조정을 쉽게 하려고” makes the adjustment itself easier, rather than making mining easier after the adjustment. “블록을 늦추거나” also shifts the action from slowing mining to delaying blocks.  
  Proposed fix: 2009년부터 2026년까지 비트코인 채굴자들이 다음 난이도 조정 이후의 채굴을 더 쉽게 하려고 채굴 속도를 늦추거나 블록에 기록하는 시각을 바꿨다는 증거는 없습니다. 효과가 작거나 일부 사례에만 나타났을 가능성은 배제할 수 없습니다.
- **F3** (major, segment 5): “직전 두 주가 얼마나 걸렸는지” reads as asking how long two weeks lasted. The adjustment uses the time it took to produce the blocks in the preceding period.  
  Proposed fix: 약 두 주마다 비트코인은 직전 기간의 블록들이 생성되는 데 걸린 시간에 따라 채굴을 더 쉽게 또는 더 어렵게 만듭니다.
- **F4** (critical, segment 12): “다른 경우였다면 있었을 위치” obscures the comparison behind the 74 seconds: the estimated time the final timestamp would otherwise have shown. “조직적인 조작” can also suggest formal organization rather than coordination.  
  Proposed fix: <b>기록 시각에 의미 있는 지연은 없었습니다:</b> 각 기간의 마지막 타임스탬프는 별다른 시각 이동이 없었다면 기록됐을 것으로 추정한 시각보다 평균 74초 늦었습니다. 이는 의미가 있다고 정한 600초의 약 팔분의 일입니다. 이 작은 차이는 측정할 수 있지만, 채굴자들이 공조해 조작했다는 증거는 아닙니다.
- **F5** (critical, segment 13): “기간의 절반을 먼저 탐색” omits that exploration used the other half, not the half subsequently tested.  
  Proposed fix: <b>규칙을 먼저 고정했습니다:</b> 검정에 사용할 절반이 아닌 나머지 절반을 먼저 탐색한 뒤, 규칙을 고정해 비트코인에 기록하고 검정을 한 번만 실행했습니다.
- **F6** (major, segment 21): “자기 블록을 포기합니다” can read as surrendering blocks the miner already has, rather than forgoing blocks it could have mined while its machines were idle.  
  Proposed fix: 기계를 끈 채굴자는 기계가 멈춰 있는 동안 자신이 채굴할 수 있었던 블록을 포기하게 됩니다.
- **F7** (major, segment 22): “함께 물러서면” and “혼자 물러서면” suggest withdrawing from competition or conceding, rather than cutting back activity together or alone.  
  Proposed fix: 경쟁자들이 함께 활동을 줄이면 모두가 이익을 얻을 수 있지만 각자가 혼자 활동을 줄이면 비용을 치러야 하는 곳이라면, 어디서나 같은 문제가 나타납니다.
- **F8** (major, segment 24): “힘을 빼면” does not clearly identify reduced mining activity, and “마지막 날은 … 더 오래 걸립니다” makes the day itself sound longer rather than the time needed to produce its blocks.  
  Proposed fix: 많은 채굴자가 가동을 줄이면, 기간의 마지막 날에 해당하는 블록들을 생성하는 데 앞선 날들보다 더 오래 걸릴 것입니다.
- **F9** (critical, segment 25): “블록의 날짜” makes this a calendar-date rule, although the limit is on the recorded time. “앞서 적으면” leaves the direction unclear.  
  Proposed fix: 둘째는 비용이 더 적게 듭니다. 난이도 조정에는 마지막 블록에 기록된 시각이 쓰이며, 비트코인 규칙상 채굴자는 네트워크 시계가 가리키는 시각보다 최대 두 시간 늦은 시각을 블록에 기록할 수 있습니다. 기간의 마지막 블록에 더 늦은 시각을 기록하면 아무것도 끄지 않고도 그 기간이 더 길어 보입니다.
- **F10** (critical, segment 26): “날짜” refers to calendar dates rather than recorded times. “공격을 막습니다” drops the conditional force of the proposed change, and “보통 수준인 두 시간” makes a two-hour shift sound customary rather than describing what would remain permitted for one block.  
  Proposed fix: 공격 설명의 ‘날짜’는 ‘기록 시각’으로, ‘낮게’는 ‘이르게’로, ‘멀리 앞서 적어서’는 ‘훨씬 늦게 기록해’로 바꿉니다. 규칙 변경에 관한 두 문장은 다음과 같이 고칩니다: ‘제안된 규칙 변경인 <a href="https://bips.dev/54">Consensus Cleanup (BIP 54)</a>이 도입되면, 한 기간의 첫 블록에 바로 앞 블록의 기록 시각보다 두 시간을 넘게 이른 시각을 기록할 수 없게 되어 그 공격을 막을 수 있습니다. 개별 블록 하나에 두 시간 늦은 시각을 기록하는 것은 여전히 허용됩니다.’
- **F11** (critical, segment 27): “타임스탬프가 평균 600초 앞으로 밀리는” leaves the sign of the pre-set threshold ambiguous. The threshold is for a later recorded time.  
  Proposed fix: 기록 시각 검정의 기준은 타임스탬프가 평균 600초 더 늦어지는 경우로 정했습니다. 600초는 보통 두 블록 사이에 걸리는 시간입니다.
- **F12** (critical, segment 30): “마지막 타임스탬프 앞당김 +74초” says the timestamp was made earlier; the positive estimate means later.  
  Proposed fix: 각 추정치를 의미 있는 최소 효과 대비 비율로 표시한 점·구간 차트입니다. 확인 데이터: 마지막 날 둔화 +1.6%(−0.7%~+3.9%), 마지막 타임스탬프의 지연 추정치 +74초(+18~+132초). 탐색에 사용한 절반: −0.8%와 −48초. 점선은 100%를 나타냅니다.
- **F13** (critical, segment 33): “앞당김” reverses the sign of the positive timestamp estimate.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 지연 추정치, 확인:</tspan> +74초(+18~+132초)
- **F14** (critical, segment 35): “앞당김” defines the signed measure in the wrong direction. The negative estimate means earlier on a scale where positive means later.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 지연 추정치, 탐색에 사용한 절반:</tspan> −48초(−103~+5초)
- **F15** (critical, segment 36): “마지막 타임스탬프 앞당김 +74초” says the timestamp was made earlier; the positive estimate means later.  
  Proposed fix: 각 추정치를 의미 있는 최소 효과 대비 비율로 표시한 점·구간 차트입니다. 확인 데이터: 마지막 날 둔화 +1.6%(−0.7%~+3.9%), 마지막 타임스탬프의 지연 추정치 +74초(+18~+132초). 탐색에 사용한 절반: −0.8%와 −48초. 점선은 100%를 나타냅니다.
- **F16** (critical, segment 39): “앞당김” reverses the sign of the positive timestamp estimate.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 지연 추정치, 확인:</tspan> +74초(+18~+132초)
- **F17** (critical, segment 41): “앞당김” defines the signed measure in the wrong direction. The negative estimate means earlier on a scale where positive means later.  
  Proposed fix: <tspan font-weight="650">마지막 타임스탬프의 지연 추정치, 탐색에 사용한 절반:</tspan> −48초(−103~+5초)
- **F18** (critical, segment 42): “그 검정은 ‘배제’된 것입니다” reads as though the test itself was discarded. English uses “test” as shorthand here; [170] and [172] identify the specified effect as what is ruled out.  
  Proposed fix: 구간 전체가 점선 왼쪽에 있으면, 그 검정에서는 미리 정한 기준에 이르는 효과가 ‘배제됨’으로 판정됩니다.
- **F19** (critical, segment 52): “앞당김” labels the measure as a shift to an earlier time rather than a later one.  
  Proposed fix: 마지막 타임스탬프의 지연 추정치(초)
- **F20** (critical, segment 58): “앞당김” reverses the convention for this signed measure: positive values represent later timestamps.  
  Proposed fix: 마지막 타임스탬프의 지연 추정치(초)
- **F21** (critical, segment 63): “추세보다 평균 1.6% 느리게 나왔으며, 이는 … 비교한 것입니다” presents 1.6% as the raw last-day deviation before mentioning the mid-period comparison. The reported estimate includes that comparison.  
  Proposed fix: 기간의 마지막 날에 블록이 앞선 날들의 추세보다 얼마나 느리게 나왔는지를 기간 중반에 같은 방식으로 잰 값과 비교한 결과, 평균 1.6%의 둔화가 나타났습니다(범위는 −0.7%에서 +3.9%).
- **F22** (major, segment 67): “14일 각각이 … 느리거나 빠르게 나왔는지” makes the days themselves the measured quantity. The chart shows how slowly or quickly blocks came on each day.  
  Proposed fix: 난이도 조정 기간의 14일 각각에 블록이 해당 기간의 추세보다 얼마나 느리거나 빠르게 나왔는지를 235개 기간에 걸쳐 평균한 선 차트:
- **F23** (major, segment 73): “14일 각각이 … 느리거나 빠르게 나왔는지” makes the days themselves the measured quantity instead of block production on each day.  
  Proposed fix: 난이도 조정 기간의 14일 각각에 블록이 해당 기간의 추세보다 얼마나 느리거나 빠르게 나왔는지를 235개 기간에 걸쳐 평균한 선 차트:
- **F24** (critical, segment 79): “연산 능력이 늘어나는 것을 반영합니다” asserts growth rather than allowing for it. “첫 블록으로 이어집니다” does not state the measurement endpoint. “직선을 끌어올립니다(+1.4%)” makes +1.4% look like the increase in the fitted line, rather than the last-day deviation from that line.  
  Proposed fix: <b>읽는 방법:</b> 각 점은 기간의 하루를 나타냅니다. 그날의 144개 블록이 생성되는 데 걸린 시간을 열네 날 전체에 맞춘 직선과 비교합니다. 이렇게 하면 기간 중 연산 능력이 증가할 가능성을 고려할 수 있습니다. 0보다 위는 추세보다 느리다는 뜻입니다. 조정 전에 집단적인 둔화가 있었다면 마지막 점이 더 높게 나타났을 것입니다. 마지막 날의 측정 구간은 다음 기간의 첫 블록에서 끝납니다. 이 그래프는 데이터를 기술하며 검정과는 다른 값을 보여 줍니다. 여기서는 마지막 날 자체가 끌어올린 열네 날 전체의 추세선과 마지막 날을 비교한 값이 +1.4%입니다. 검정에서는 마지막 날을 앞선 닷새의 추세와 비교한 뒤 기간 중반에 같은 방식으로 잰 값을 뺍니다(+1.6%). 5% 점선은 검정 기준이며, 여기서는 크기를 가늠할 수 있도록 표시한 것일 뿐입니다.
- **F25** (major, segment 84): “시계에 가해진 작은 밀기” reads like a physical push or a demonstrated intervention, rather than a small shift in recorded time.  
  Proposed fix: 기록 시각의 작은 지연
- **F26** (critical, segment 85): “74초 늦은 날짜” calls the measured quantity a calendar date. “무언가가 발견되었지만, 많지는 않습니다” suggests few findings rather than a small measured effect. “조직적 조작” can also imply formal organization rather than coordination.  
  Proposed fix: 기록 시각 검정에서 변화가 관측됐지만 그 폭은 작았습니다. 기간의 마지막 블록에 기록된 시각은 예상보다 평균 74초 늦었습니다(그 차이는 18초에서 132초 사이일 가능성이 가장 큽니다). 마지막 문장은 ‘이는 작은 부수적 관찰 결과이며, 채굴자들이 공조해 조작했다는 증거는 아닙니다.’로 고칩니다.
- **F27** (critical, segment 88): “앞으로 이동한 평균” does not say whether the timestamp moved earlier or later, and “밀어내기” does not identify the quantity represented by the 600-second threshold.  
  Proposed fix: 시기별로 집계한 각 기간의 마지막 타임스탬프 지연 추정치의 평균(초). 비교 기준인 600초는 의미 있는 최소 지연 폭으로 미리 정했습니다.
- **F28** (critical, segment 89): “평균 앞당김” reverses the direction of all four positive era estimates.  
  Proposed fix: ‘시대별 마지막 타임스탬프의 평균 앞당김을 나타낸 막대 차트’를 ‘시기별 마지막 타임스탬프의 평균 지연 추정치를 나타낸 막대 차트’로 바꿉니다.
- **F29** (major, segment 90): “가장 작은 밀어내기” does not identify that the 600-second reference line represents a shift to a later recorded time.  
  Proposed fix: 600초 = 의미 있는 최소 시각 지연
- **F30** (critical, segment 100): “평균 앞당김” reverses the direction of all four positive era estimates.  
  Proposed fix: ‘시대별 마지막 타임스탬프의 평균 앞당김을 나타낸 막대 차트’를 ‘시기별 마지막 타임스탬프의 평균 지연 추정치를 나타낸 막대 차트’로 바꿉니다.
- **F31** (major, segment 101): “가장 작은 밀어내기” does not identify that the 600-second reference line represents a shift to a later recorded time.  
  Proposed fix: 600초 = 의미 있는 최소 시각 지연
- **F32** (critical, segment 120): “추세의 2% 이내” can mean at most 2% of the trend value. English says that the deviation from trend was no more than 2% in either half.  
  Proposed fix: 그런데도 2009년 12월 이후 470개 기간의 데이터를 두 절반으로 나누어 보면, 조정 전 마지막 날의 블록 생성 속도는 양쪽 모두에서 평균적으로 추세와 2% 이내의 차이를 보였습니다(한쪽은 −0.8%, 다른 쪽은 +1.6%).
- **F33** (major, segment 123): “마지막 블록으로 들어가는 간격” and “거기서 나오는 간격” leave the two intervals unclear. They are the intervals from the preceding block to the last block and from the last block to the next.  
  Proposed fix: 직전 블록에서 마지막 블록까지의 간격이 더 길거나 마지막 블록에서 다음 블록까지의 간격이 더 짧아도 이 측정값은 커집니다. 기간 경계에서 채굴 소프트웨어의 동작 방식이나 풀의 관행 때문에 어느 쪽이든 생길 수 있습니다.
- **F34** (critical, segment 127): “십칠 년 동안 경쟁해 온 익명의 채굴자들” suggests the same miners competed throughout the period. “측정된 유일한 효과” says only one effect was measured, rather than that one effect was measurable.  
  Proposed fix: 익명의 채굴자들이 경쟁하는 비트코인의 십칠 년을 살펴본 결과, 이 유인은 평균적으로 경제적으로 의미 있는 집단적 반응으로 이어지지 않았습니다. 측정할 수 있었던 유일한 효과는 마지막 타임스탬프가 74초 늦었다는 점입니다. 이는 기준의 약 팔분의 일이며 원인은 알려져 있지 않습니다.
- **F35** (major, segment 136): “타이밍을 스스로 만들어 내는가” suggests the miners determine timing outright. The question is whether they influence it.  
  Proposed fix: 앞선 연구에서는 블록 생성 속도가 원인이었습니다. 이번 연구에서는 채굴자들 스스로 블록이 나오는 시점이나 블록에 기록되는 시각에 영향을 주는지 물었습니다.
- **F36** (major, segment 137): “누가 움직일 수 있을까요?” asks who is capable of acting. English asks who might actually act without showing up in the average.  
  Proposed fix: 그러면 더 흥미로운 질문이 남습니다. 평균에 가려 드러나지 않을 뿐, 행동에 나서는 쪽이 있다면 누구일까요?
- **F37** (critical, segment 140): “앞으로 조금 이동” leaves the direction of the effect under discussion unclear. It is the shift to a later recorded time.  
  Proposed fix: 기간의 마지막 타임스탬프가 조금 더 늦게 나타나는 이유는 무엇입니까? 채굴 소프트웨어 때문입니까, 풀의 시계 때문입니까, 아니면 다른 이유가 있습니까?
- **F38** (major, segment 142): “규칙을 … 자기 쪽에 유리하게 휘었다” is an opaque calque. “바로 그 때문에 있습니다” also leaves the purpose of the proposed fix unclear.  
  Proposed fix: 이 연구에서는 채굴자들이 평균적으로 경제적 의미가 있을 만큼 난이도 조정 규칙을 자신들에게 유리하게 이용했다는 흔적을 찾지 못했습니다. 이 규칙을 겨냥한 공격이 불가능하다는 뜻은 아닙니다. 제안된 수정안은 바로 그런 타임워프 공격을 막기 위한 것입니다.
- **F39** (major, segment 145): “채굴자는 꺼져 있는 동안 자기 블록을 포기” makes the miner sound switched off and the blocks sound already owned. The opportunity cost is the blocks the miner could have mined while the machines are off.  
  Proposed fix: 기계를 끈 채굴자는 기계가 멈춰 있는 동안 자신이 채굴할 수 있었던 블록을 포기하게 되고, 이익의 대부분은 나머지 채굴자들에게 돌아갑니다.
- **F40** (critical, segment 147): After “이 수정안은 … 겨냥한 것으로,” the unmarked subject of “난이도를 끌어내릴 수 있으며” can be read as the fix. The attack, not the fix, could drive difficulty down across periods.  
  Proposed fix: 아닙니다. 이 수정안은 연산 능력의 과반을 가진 채굴자들이 수행하는 타임워프 공격을 겨냥합니다. 그런 공격은 여러 기간에 걸쳐 난이도를 끌어내릴 수 있지만, 이 연구는 그 공격을 검정하지 않았습니다.
- **F41** (major, segment 153): The citation gives “When bitcoin blocks come slower, fees rise” without the bracketed Korean title required for citations to the project's own pages.  
  Proposed fix: <span class="muted"><a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [비트코인 블록 생성이 느려지면 수수료가 오릅니다]와 관련됩니다.</span>
- **F42** (critical, segment 168): “977,759블록까지” can read as a block count rather than the ending block height. “물리적으로 차단하지는 않았습니다” does not clearly disclose that the confirmation data were not physically set aside. “144개 블록 간격의 창” obscures what is counted. “앞당김” reverses the sign of S, and “둘 다 배제됨으로 읽힙니다” loses the conditional status of the exploratory classifications.  
  Proposed fix: ‘e = 블록 높이 ÷ 2,016’, ‘블록 977,759까지’, ‘동결 전에 짝수 기간의 결과를 계산한 적은 없지만, 짝수 기간 데이터 자체를 물리적으로 분리해 따로 보관한 것은 아닙니다’, ‘기간마다 블록 간 간격 144개로 이루어진 창 14개’로 고칩니다. S의 식 뒤에서는 ‘앞당김’을 ‘기록 시각이 더 늦은 쪽으로 이동한 정도’로 바꿉니다. 마지막 문장은 ‘탐색: H1 −0.0080, H2 −48초. 같은 판정 규칙을 적용한다면 둘 다 “배제됨”에 해당합니다.’로 고칩니다.
- **F43** (major, segment 171): The territory label “창발과 조정” can be read as emergence and adjustment, especially on a page about difficulty adjustment. Here “coordination” refers to behavior among actors.  
  Proposed fix: 영역: 창발과 공조
- **F44** (critical, segment 176): “시간의 퍼센트” makes the converted value sound like a share of time. It is a percentage difference in duration.  
  Proposed fix: <b>단위:</b> H1은 소요 시간 비율의 로그입니다(이 페이지에서는 이를 소요 시간의 백분율 차이로 환산하며, 상한 0.0386은 3.94%에 해당합니다). H2의 단위는 초입니다. 기준 차트는 각각을 해당 검정의 기준 대비 비율로 보여 줍니다(H1은 로그 단위). 따라서 비율이 같아도 경제적 효과가 같다는 뜻은 아닙니다.
- **F45** (critical, segment 180): “앞당김 73.7초” makes finding F2 a shift to an earlier time. The positive estimate and interval describe a later timestamp.  
  Proposed fix: 마지막 타임스탬프의 지연 추정치 73.7초(95% 구간 18.3~131.9). 상한은 600초보다 낮고 하한은 0보다 높습니다.
- **F46** (major, segment 182): “개별 풀의 상쇄 행동” can sound like deliberately offsetting other pools. The unresolved question is whether their actions happen to cancel one another out.  
  Proposed fix: 개별 풀의 행동이 서로 상쇄되어 더 작거나 일부 사례에 국한된 효과가 가려지는지는 미해결입니다.
- **F47** (critical, segment 184): After “다음 기간의 첫 블록,” “그 기간” can refer to the next period, but the adjustment uses the preceding period's first and last blocks. “144개 블록 간격” does not clearly count the gaps between blocks, and “타임스탬프 앞당김” contradicts the definition's positive direction.  
  Proposed fix: <b>난이도 기간:</b> 2,016으로 나누어떨어지는 블록 높이에서 시작하는 연속된 블록 2,016개입니다. 현재 기간의 첫 블록과 마지막 블록 사이에 걸린 시간을 바탕으로 다음 기간의 첫 블록에서 난이도를 재설정합니다. <b>창:</b> 헤더 시각(관측된 도착 시각이 아님)으로 잰 연속된 블록 간 간격 144개로, 약 하루에 해당합니다. 창 14는 다음 기간의 첫 블록에서 끝나므로 새 난이도로 채굴된 첫 블록까지의 간격도 포함합니다. <b>끝 초과분:</b> 마지막 창이 앞선 다섯 개 창의 추세보다 얼마나 더 오래 걸렸는지를 로그 단위로 나타낸 값입니다. <b>플라시보:</b> 난이도 조정이 임박하지 않은 기간 중반에 같은 방식으로 구한 값입니다. <b>타임스탬프 이동:</b> 직전 블록에서 마지막 블록까지의 간격에서 마지막 블록부터 다음 블록까지의 간격(이전 난이도에 맞춰 조정한 값)을 뺀 뒤 절반으로 나눈 값입니다. 실제 시각보다 늦은 타임스탬프를 기록하면 이 값이 커집니다.
- **F48** (critical, segment 185): “보기 전에 검정한 것” says the tests were run before the data were viewed. The compressed English heading is clarified by the timeline: the tests were specified before the confirmation data were examined.  
  Proposed fix: 확인 데이터를 보기 전에 정한 검정
- **F49** (critical, segment 206): “앞당김” reverses the direction of the H2 measure.  
  Proposed fix: H2 마지막 타임스탬프 이동(초)
- **F50** (critical, segment 224): “앞당김” makes the positive era averages shifts to earlier times rather than later times.  
  Proposed fix: 타임스탬프 이동(H2 평균, 초)
- **F51** (critical, segment 238): “합산 추정치” and “합산 검정” imply summation and could also be read as combining both halves. The confirmatory test pools periods within the confirmation half; it does not sum the era estimates.  
  Proposed fix: 프로토콜은 확인에 사용한 절반의 기간을 모두 모아 산출한 추정치만 검정합니다. 마지막 문장은 ‘시기별 수치는 잡음이 크며, 확인 결과는 확인에 사용한 절반의 기간을 모두 모아 검정한 결과입니다.’로 고칩니다.
- **F52** (critical, segment 239): “기간 중반에서 … 비교하여 마지막 날의 나머지보다 0.6% 빠르게” leaves it unclear whether 0.6% is the raw last-day comparison or the result after comparison with the mid-period measure. “첫 블록으로 들어가는 간격” also leaves the endpoints unclear.  
  Proposed fix: <b>마지막 두 시간:</b> 기간의 마지막 12개 블록이 마지막 날의 나머지 블록보다 얼마나 빠르게 나왔는지를 기간 중반에 같은 방식으로 잰 값과 비교한 결과, 0.6% 더 빠른 것으로 나타났습니다(범위 −5.7%~+4.8%, 기술통계). 마지막 창과 마찬가지로, 이 계산에는 해당 기간의 마지막 블록에서 다음 기간의 첫 블록까지의 간격이 포함됩니다.
- **F53** (major, segment 240): “들어가는 간격” and “나오는 간격” obscure which blocks bound the intervals. “양쪽 이웃 타임스탬프의 오차” can also imply that both neighboring timestamps must be wrong, whereas either one can affect the measure.  
  Proposed fix: <b>H2에 영향을 주는 다른 요인:</b> 직전 블록에서 마지막 블록까지의 간격이 더 길거나 마지막 블록에서 다음 블록까지의 간격이 더 짧으면, 시계가 바뀌지 않아도 측정값이 커집니다. 기간 경계에서 연산 능력이 달라지거나, 풀 또는 블록 템플릿의 시각 설정 관행이 영향을 주거나, 앞뒤 블록 중 어느 한쪽의 타임스탬프에 오차가 있어도 같은 일이 생길 수 있습니다.
- **F54** (major, segment 242): “출력되거나 확인된 것은 없습니다” does not clearly say that nothing was displayed or seen. “코드는 결정적” can mean the code is decisive or crucial, instead of deterministic.  
  Proposed fix: ‘아무 내용도 화면에 출력되지 않았고 결과를 본 사람도 없었습니다.’ 마지막 문장은 ‘코드는 같은 입력에 항상 같은 출력을 내므로, 공개한 블록 표로 다시 실행하면 출력이 정확히 재현됩니다.’로 고칩니다.
- **F55** (critical, segment 245): “시작을 미루는 채굴자(‘채굴 공백’)” attaches the name ‘mining gaps’ to the miners rather than the gaps they create. “첫 블록 날짜가 … 얼마나 앞설 수 있는지” describes dates and does not clearly state that the proposal limits how much earlier the first block's recorded time can be. “탐색은 철저하지 않았” can mean the search was careless rather than non-exhaustive.  
  Proposed fix: <a href="https://arxiv.org/abs/2606.03153">Kim and Seo</a>는 채굴자들이 채굴 시작을 미뤄 생기는 ‘채굴 공백’을 모형화했습니다. 제안 설명은 ‘<a href="https://bips.dev/54">Consensus Cleanup 제안(BIP 54)</a>은 한 기간의 첫 블록에 이전 기간의 마지막 블록보다 얼마나 더 이른 시각을 기록할 수 있는지 제한해, 연산 능력의 과반을 가진 쪽의 타임워프 공격을 막는 방안입니다.’로 고칩니다. 마지막 문장은 ‘선행 연구를 빠짐없이 조사한 것은 아니므로, 최초라고 주장하지 않습니다.’로 고칩니다.
- **F56** (major, segment 246): “타임스탬프 밀어내기” does not identify the behavior the literature search was looking for: recording a later timestamp.  
  Proposed fix: 검토한 선행 연구 중에는 비트코인의 난이도 조정 시점에 채굴 속도가 둔화하거나 타임스탬프가 더 늦게 기록되는지를 블록체인 데이터로 검정한 사례가 없었습니다.
- **F57** (major, segment 262): “실행 출력과 정확히 일치” says the tables and charts matched the run output. English says the tables and charts were reproduced exactly using the run output as input.  
  Proposed fix: 완료(2026년 12월 15일): 실행 출력을 바탕으로 정확히 재현
- **F58** (major, segment 274): “사용한 측정값” labels this a list of observed values. It lists reusable measures and their definitions.  
  Proposed fix: 사용한 측정 지표
- **F59** (critical, segment 277): “앞당김” reverses the direction in the name of the linked measure.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">난이도 조정 전 마지막 타임스탬프가 더 늦은 쪽으로 이동한 정도</a> <span class="muted">(버전 1)</span>

## Could not verify

- The rendered charts, any table cells not included in the supplied segments, and any citation entry under [273] were not available for comparison.
