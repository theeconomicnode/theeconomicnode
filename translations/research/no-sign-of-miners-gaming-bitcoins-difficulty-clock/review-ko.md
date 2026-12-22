# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0f7254cdc846b7261043761ed11e7aead3d105359c6e666196cff64693a72f9b`; 41116 tokens in, 17127 out; about $0.13.

## Verdict

Only after the fixes below. The translation repeatedly blurs the distinction between when blocks came, what times were written on them, and whether miners deliberately changed those times. It also obscures which periods were tested, misstates a disclosure about the confirmation data, and makes some chart values easier to misread.

## Findings

- **F1** (major, segment 1): “함께 속도를 늦출” leaves a reader seeing only the title to guess what the miners could slow down. The question is about how often Bitcoin blocks come.  
  Proposed fix: 비트코인 채굴자들은 함께 블록이 나오는 속도를 늦출 수 있었습니다. 실제로 그랬을까요?
- **F2** (critical, segment 2): “일부에 그친 효과” can mean a partial effect rather than an effect confined to an isolated case. That changes the limitation in the standalone description.  
  Proposed fix: 효과가 작거나 개별 사례에 국한되었을 가능성은 배제할 수 없습니다.
- **F3** (major, segment 4): “함께 속도를 늦출” does not name what could be slowed, even though this heading is also used as a standalone title.  
  Proposed fix: 비트코인 채굴자들은 함께 블록이 나오는 속도를 늦출 수 있었습니다. 실제로 그랬을까요?
- **F4** (critical, segment 5): “네트워크 전체의 시간 흐름” obscures what was measured, and “기록 시각을 뒤로 미룬 흔적” reads as evidence of someone deliberately postponing a timestamp rather than a pattern in the recorded times.  
  Proposed fix: 우리는 네트워크 전체에서 블록이 나오는 간격과 블록에 적힌 시각을 살폈습니다. 평균적으로 의미가 있을 만큼 큰 둔화나 기록 시각의 차이는 발견하지 못했습니다.
- **F5** (major, segment 6): “직전 두 주가 얼마나 걸렸는지” reads as asking how long a fixed two calendar weeks lasted. The reset uses the elapsed time of the preceding block period.  
  Proposed fix: 비트코인은 약 십 분마다 새 <a href="/glossary/#block">블록</a>, 곧 트랜잭션 묶음을 추가합니다. 약 두 주마다 직전 기간의 블록을 생성하는 데 걸린 시간을 바탕으로 채굴(블록을 추가하고 보상을 받기 위한 경쟁)의 난이도를 조정합니다. 이를 ‘조정’이라고 부릅니다.
- **F6** (critical, segment 9): “하나씩 걸러서” does not reliably convey that the sample contains every other period; it can mean that periods were screened individually.  
  Proposed fix: 우리는 2009년 12월부터 2026년 11월 하순까지 한 기간씩 건너뛰어 고른 두 주 단위 기간 235개를 검정해, 채굴자들이 그래도 전체적으로 속도를 늦췄다는 흔적이 네트워크 전체의 블록 생성 간격에 나타나는지 살폈습니다.
- **F7** (major, segment 12): In the standalone finding, “블록 시간” can mean the same thing as “블록에 적힌 시각.” The English distinguishes the time between blocks from the clock times written on them.  
  Proposed fix: <b>비트코인의 두 주 단위 기간 235개를 살펴본 결과, 네트워크 전체 평균에서 블록이 나오는 간격이나 블록에 적힌 시각에 의미가 있을 만큼 큰 패턴은 나타나지 않았습니다.</b>
- **F8** (major, segment 15): “두 주의 마지막 날은 … 1.6% 더 느렸습니다” makes the day itself slower without saying what the percentage measures.  
  Proposed fix: 비트코인의 각 두 주 기간에서 마지막 날에는 기간 중간의 날들보다 블록이 평균 1.6% 느리게 나왔을 뿐입니다. 의미가 있다고 보기에는 부족한 수준으로, 우리가 미리 정한 기준은 5%였습니다.
- **F9** (critical, segment 16): “마지막 블록은 74초 늦게 적혀 있었고” can make 74 seconds a delay in recording the block. It is a difference in the value written on the block.  
  Proposed fix: 블록에 적힌 시각은 얼마나 늦었을까요? 각 두 주 기간의 마지막 블록에 적힌 시각은 평균 74초 더 늦었습니다. 우리가 미리 의미가 있다고 정한 차이는 600초였습니다.
- **F10** (major, segment 17): “한 시기의 해들은 마지막 날이 더 느려 보였습니다” can be read as a statement about the last day of each year, not an average for a subgroup of two-week periods.  
  Proposed fix: 몇 해를 한데 묶은 한 구간에서는 각 두 주 기간의 마지막 날에 블록이 더 느리게 나온 것으로 보였습니다. 검정한 절반에서는 5.1%, 다른 절반에서는 0.8%였습니다. 이 연도 구간만 따로 검정하지는 않았습니다.
- **F11** (critical, segment 23): “타임스탬프를 뒤로 미룬 흔적” describes signs of an action. This sentence reports the size of a network-wide measurement; it does not identify what a miner did.  
  Proposed fix: 네트워크 전체 평균에서는 블록 생성이 의미가 있을 만큼 느려지거나 블록에 적힌 시각이 의미가 있을 만큼 늦어진 양상이 나타나지 않았습니다.
- **F12** (major, segment 24): “참는 채굴자” does not say what the miner is holding back, and “이득을 얻기 때문” makes the analogy sound like a guarantee of an individual gain.  
  Proposed fix: 이 비유가 꼭 들어맞는 것은 아닙니다. 채굴을 줄이는 채굴자는 나중에 모두가 함께 누릴 이득을 위해 당장의 보상을 포기합니다.
- **F13** (major, segment 25): “트랜잭션 묶음은 … 느렸습니다” can suggest slower transaction processing. The title is about how slowly new batches came.  
  Proposed fix: 비트코인에서 트랜잭션 묶음은 14일 중 마지막 날에 평소보다 1.4% 느리게 나왔습니다
- **F14** (major, segment 26): “새 블록이 더 느렸을까요?” leaves the measure unclear, and “235개 두 주 기간의 평균, 날마다” does not clearly say that corresponding days across the periods were averaged.  
  Proposed fix: 비트코인 블록은 두 주 후반에 더 느리게 나왔을까요? 두 주 단위 기간 235개에서 같은 순번의 날끼리 평균한 값
- **F15** (critical, segment 27): “비트코인은 … 느린 적이 없었고” can make the 1.4% maximum sound like a claim about every day or period in Bitcoin's history. It applies to the plotted day-by-day averages.  
  Proposed fix: 꺾은선 차트입니다. 14일 동안 하루에 점이 하나씩 있으며, 각 점은 두 주 단위 기간 235개에서 같은 순번의 날을 평균한 값입니다. 이 일별 평균에서 비트코인 블록이 나오는 속도는 평소보다 1.4% 넘게 느린 날이 없었고, 14일째가 가장 느렸습니다. 5% 파선은 크기를 가늠하기 위한 표시일 뿐입니다.
- **F16** (critical, segment 33): “비트코인은 … 느린 적이 없었고” does not tie the 1.4% maximum to the plotted averages and can be read as a historical maximum.  
  Proposed fix: 꺾은선 차트입니다. 14일 동안 하루에 점이 하나씩 있으며, 각 점은 두 주 단위 기간 235개에서 같은 순번의 날을 평균한 값입니다. 이 일별 평균에서 비트코인 블록이 나오는 속도는 평소보다 1.4% 넘게 느린 날이 없었고, 14일째가 가장 느렸습니다. 5% 파선은 크기를 가늠하기 위한 표시일 뿐입니다.
- **F17** (critical, segment 45): “검정 대상이 된 470개 기간” suggests all 470 periods were tested. They were eligible periods, split into an exploration half and a tested half.  
  Proposed fix: 그런데도 2009년 12월 이후 분석 요건을 충족한 470개 기간을 두 절반으로 나누어 보면, 조정 전 마지막 날은 어느 절반에서나 추세에 가까웠습니다.
- **F18** (critical, segment 47): “마지막 블록은 예상보다 74초 늦게 적혀 있었고” can be read as a 74-second delay in writing. The comparison concerns the timestamp value.  
  Proposed fix: 평균적으로 각 기간의 마지막 블록에 적힌 시각은 예상보다 74초 늦었습니다. 이는 의미가 있을 차이인 600초의 약 팔분의 일입니다.
- **F19** (major, segment 48): “블록의 시각은 32~131초 늦었습니다” does not tell a reader seeing the title alone whether the chart shows actual arrivals or recorded times. The chart subtitle and alt text identify the latter.  
  Proposed fix: 비트코인의 각 두 주 기간 마지막 블록에 적힌 시각은 예상보다 32~131초 늦었습니다
- **F20** (major, segment 49): “블록이 … 몇 초 늦게 적혀 있었는지” describes the block being written late rather than the time written on it being later.  
  Proposed fix: 각 두 주 기간의 마지막 블록에 적힌 시각이 평균 몇 초 더 늦었는지, 연도 구간별
- **F21** (critical, segment 50): “시각은 … 늦게 적혀 있었습니다” can attach the four averages to a delay in writing rather than to differences in recorded timestamp values.  
  Proposed fix: 막대 차트입니다. 각 두 주 기간의 마지막 블록에 적힌 시각은 예상보다 평균 2012년까지 35초, 2013~2017년에는 73초, 2018~2021년에는 32초, 2022~2026년에는 131초 늦었습니다. 600초 파선은 의미가 있을 차이를 나타냅니다. 모든 막대가 그보다 훨씬 아래에 있습니다.
- **F22** (critical, segment 61): “시각은 … 늦게 적혀 있었습니다” can attach the four averages to a delay in writing rather than to differences in recorded timestamp values.  
  Proposed fix: 막대 차트입니다. 각 두 주 기간의 마지막 블록에 적힌 시각은 예상보다 평균 2012년까지 35초, 2013~2017년에는 73초, 2018~2021년에는 32초, 2022~2026년에는 131초 늦었습니다. 600초 파선은 의미가 있을 차이를 나타냅니다. 모든 막대가 그보다 훨씬 아래에 있습니다.
- **F23** (critical, segment 72): “주변에 기록된 시각” can mean times recorded elsewhere nearby, while “실제 시간” can mean elapsed time. The limitation distinguishes neighboring blocks' recorded timestamps from actual times.  
  Proposed fix: ‘예상보다 늦다’는 것은 인접한 블록에 적힌 시각을 기준으로 한 것이며, 실제 시각을 기준으로 한 것이 아닙니다.
- **F24** (major, segment 82): “평균이 그것을 가린다면, 누가 행동에 나설 수 있을까요?” asks who is able to act. The open question is who might actually act without that behavior appearing in the average.  
  Proposed fix: 그러면 아직 답하지 못한 질문이 남습니다. 평균에 가려 드러나지 않는 그런 행동을 누가 할 가능성이 있을까요?
- **F25** (critical, segment 84): “기간 중간에서 같은 비교를 빼 주었습니다” can reverse the subtraction: it sounds like subtracting from the middle of the period. The mid-period comparison is subtracted from the last-day comparison.  
  Proposed fix: 그런 다음 마지막 날에 대해 구한 비교값에서, 조정 시점이 가깝지 않은 기간 중간에 같은 방식으로 구한 비교값을 뺐습니다(<a href="/glossary/#last-day-slowdown">정의</a>).
- **F26** (critical, segment 85): “시각이 너무 늦게 적히면” can mean the act of writing happens late. The explanation concerns the value entered, and “들어오는 간격” and “나가는 간격” do not clearly identify the two pairs of blocks.  
  Proposed fix: 기록 시각 검정에서는 직전 블록과 마지막 블록 사이의 간격을 마지막 블록과 다음 블록 사이의 간격과 비교했습니다. 마지막 블록에 적힌 시각이 지나치게 늦으면 앞의 간격은 길어지고 뒤의 간격은 짧아집니다(<a href="/glossary/#timestamp-shift">정의</a>).
- **F27** (critical, segment 89): “얼마나 기여했는지” narrows the limitation to the size of a contribution, as though the effect of a particular group had already been identified.  
  Proposed fix: 한 집단이 평균에 영향을 줄 수는 있지만, 이 데이터로는 그 집단이 평균에 어떤 영향을 미쳤는지 따로 알아낼 수 없습니다.
- **F28** (critical, segment 90): “일부 조작” can mean partial manipulation rather than manipulation confined to an isolated case. The heading “일부에 그친 효과” carries the same ambiguity.  
  Proposed fix: <b>작거나 개별 사례에 국한된 효과.</b> 이 검정으로는 한 채굴자나 집단이 개별 사례에서 조작했을 가능성이나, 효과가 우리가 미리 정한 5%와 600초보다 작았을 가능성을 배제할 수 없습니다.
- **F29** (critical, segment 91): “두 시간 늦게 적힐” can refer to when the timestamp is written, not the time it shows. “상쇄될 필요는 없습니다” sounds like an absence of obligation rather than a warning that the errors might not cancel.  
  Proposed fix: <b>정확한 시각.</b> 블록에 적힌 시각은 네트워크 시계가 가리키는 시각보다 최대 약 두 시간 뒤일 수 있으며, 그보다 앞설 수도 있습니다. 이 허용 폭은 측정된 오차가 아니며, 하루의 시작과 끝에서 생기는 오차가 반드시 서로 상쇄되는 것은 아닙니다.
- **F30** (critical, segment 99): “낮아지므로 … 찾게 됩니다” makes the illustrative consequence read as an ordinary assertion. The English keeps both consequences within an all-else-equal hypothetical.  
  Proposed fix: 예를 들어, 다른 조건이 같고 마지막 날의 블록 생성이 5% 더 느렸다면 다음 난이도는 약 0.36% 낮아지고, 그다음 두 주 동안 연산 작업 한 단위당 블록을 조금 더 많이 찾을 수 있었을 것입니다.
- **F31** (major, segment 101): “평균 시간 흐름” and especially “평균적 밀어내기” do not identify the timing measurement or what was shifted.  
  Proposed fix: 우리는 검정한 기간에 걸쳐 네트워크 전체의 블록 생성 간격과 블록에 적힌 시각을 평균해 살폈으며, 기록 시각에서 의미가 있을 만큼 큰 평균 차이는 발견하지 못했습니다.
- **F32** (major, segment 102): “바뀔 수 있습니까?” asks whether change is possible. The English asks whether the published numbers will change, which the answer addresses by saying the results are fixed.  
  Proposed fix: 이 수치는 앞으로 바뀔까요?
- **F33** (critical, segment 121): “둘 다 ‘배제됨’으로 읽힙니다” gives the exploration figures a categorical outcome. The English says they would receive that classification if the rules were applied.  
  Proposed fix: 탐색: H1 −0.0080, H2 −48초. 판정 규칙을 적용한다면 둘 다 ‘배제됨’에 해당합니다.
- **F34** (major, segment 127): “분산” names the specific statistic variance. The English uses the broader “spread” for what the detection benchmark was calculated from.  
  Proposed fix: 이 문단에서 “탐색 절반의 분산”, “확인 절반 자체의 분산”, “두 절반의 분산”을 각각 “탐색 데이터의 산포”, “확인 데이터 자체의 산포”, “두 데이터 절반의 산포”로 바꿉니다.
- **F35** (major, segment 132): “체인” appears without the required first-use gloss. A Korean general reader is left to guess which record the observations count.  
  Proposed fix: 관찰은 체인(블록이 차례로 연결된 비트코인의 공개 기록)에 나타난 것을 세고,
- **F36** (critical, segment 136): “타임스탬프를 뒤로 미룬 흔적” implies an act where the finding reports a measurement. “개별 풀의 상쇄하는 행동” also leaves it unclear that different behaviors could offset each other in the average.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">발견 4</a> · 해석 · <b>미해결</b></span><br>검정한 절반의 네트워크 전체 평균을 보면, 두 지표 모두 경제적으로 의미 있는 블록 생성 둔화나 기록 시각의 차이를 보이지 않았습니다. 개별 채굴 풀의 행동이 서로 상쇄되어 더 작거나 개별 사례에 국한된 효과가 가려졌는지는 미해결입니다.
- **F37** (critical, segment 139): “얼마나 기여했는지” limits the uncertainty to the size of a contribution rather than whether and how the pool affected the average.  
  Proposed fix: 풀은 평균에 영향을 줄 수 있지만, 이 데이터로는 해당 풀이 평균에 어떤 영향을 미쳤는지 따로 알아낼 수 없습니다.
- **F38** (major, segment 140): “블록 시간에서 추정합니다” can be read as inference from individual timestamps rather than from the time between blocks.  
  Proposed fix: 블록은 무작위로 도착하므로 연산 능력을 직접 관찰하는 대신 블록이 나오는 간격을 바탕으로 추정합니다.
- **F39** (critical, segment 141): “두 시간 늦게 적힐” can refer to when the timestamp is written. “상쇄될 필요는 없습니다” does not clearly preserve the uncertainty about whether the errors cancel.  
  Proposed fix: <b>정확한 시각.</b> 블록에 적힌 시각은 네트워크 시계가 가리키는 시각보다 최대 약 두 시간 뒤일 수 있으며, 그보다 앞설 수도 있습니다. 이 허용 폭은 측정된 오차가 아니며, 하루의 시작과 끝에서 생기는 오차가 반드시 서로 상쇄되는 것은 아닙니다.
- **F40** (critical, segment 142): After “이웃한 기간이 함께 움직인다면,” the phrase “그 가정” can refer to neighboring periods moving together. The two verdicts depend on the assumption of independence.  
  Proposed fix: 이웃한 기간의 값이 함께 움직인다면 구간이 지나치게 좁을 수 있습니다. 얼마나 좁아지는지는 알 수 없으며, 두 판정 모두 기간이 서로 독립이라는 가정에 달려 있습니다.
- **F41** (critical, segment 146): “가격, 트랜잭션, 풀 표시는 없습니다” says these items are absent. The English limits what the analysis used; it does not say that transactions or the other information do not exist in the underlying records.  
  Proposed fix: 그 밖의 데이터는 사용하지 않았습니다. 가격, 트랜잭션, 채굴 풀 식별 정보는 분석에 넣지 않았습니다.
- **F42** (major, segment 147): “높이와 시각, 두 열” translates the dataset column names a reader needs to locate. The glossary requires keeping column names in English.  
  Proposed fix: 분석은 이 표에서 height(블록 높이)와 time(헤더 시각) 두 열을 읽습니다.
- **F43** (critical, segment 150): “높이에서 하나를 뺀 블록” does not clearly say that one is subtracted from the block height. The parenthetical is a rule for finding the last block, not for removing a block.  
  Proposed fix: 어느 블록 탐색기에서나 기간의 마지막 블록(블록 높이가 2,016의 배수보다 1 작은 블록)과 그 앞뒤 블록의 시각을 볼 수 있습니다.
- **F44** (critical, segment 152): “확인 데이터를 보기 전에” makes the unspecified “before looking” an explicit claim that the confirmation data had not been viewed. The chronology establishes the order of the analysis, not whether anyone had viewed those data.  
  Proposed fix: 확인 검정을 실행하기 전에 정한 것
- **F45** (major, segment 157): “블록 980,194에 기록되었습니다” can say that the submitted timestamp itself was stored in the block. The English says the block attests to the timestamp.  
  Proposed fix: <b>동결 일 분 뒤:</b> 매니페스트의 타임스탬프를 제출했습니다. 약 35분 뒤 비트코인 블록 980,194를 통해 그 타임스탬프가 증명되었습니다.
- **F46** (major, segment 158): “블록 기록 … 먼저 블록 기록을 확인하는 관문” makes the timing reference and the gate sound like a check for a generic block record. Both refer to the timestamp attestation.  
  Proposed fix: <b>2026년 12월 15일, 타임스탬프가 증명되고 두 시간 남짓 뒤:</b> 먼저 타임스탬프 증명을 검증하는 절차를 거쳐 짝수 기간에 대한 첫 실행을 시도했습니다. 분석은 이미 메모리에서 실행됐지만, 출력 폴더가 없어 출력 파일을 여는 단계에서 멈췄습니다.
- **F47** (major, segment 176): “예상보다 늦은 정도” makes the signed H2 measure sound like an amount of lateness only. The table names the timestamp-shift measure, not a direct delay against an expected arrival time.  
  Proposed fix: H2 마지막 타임스탬프 이동량(초)
- **F48** (critical, segment 207): “영을 제외하는 것은 따로 동결한 판정이 아니었으므로” makes this sound like a decision that was or was not frozen after seeing the interval. The English says exclusion of zero was not a separate pre-specified decision. “알려진 원인으로 보고하지 않습니다” also makes the shift itself sound like a candidate cause.  
  Proposed fix: 구간이 0을 제외하는지는 동결된 프로토콜에서 별도의 판정 기준으로 정하지 않았습니다. 따라서 이를 탐색 데이터에서는 나타나지 않았던 작고 기준에 못 미치는 기록 시각 차이로 보고합니다. 실제로 시계가 바뀌었다거나 원인이 밝혀졌다는 뜻은 아닙니다.
- **F49** (critical, segment 208): “합산 추정치” and “합산 검정” suggest adding subgroup estimates. The confirmatory test instead uses one pooled estimate across the tested periods.  
  Proposed fix: 프로토콜은 검정용 절반의 기간을 한데 모아 구한 추정치만 검정합니다. … 개별 연도 구간의 수치에는 잡음이 큽니다. 확인 결과는 기간을 한데 모은 검정의 결과이며, 여기서 연도 구간별 비교, 탐색 데이터와의 비교, 마지막 12개 블록 비교는 데이터를 요약한 것이지 강건성 검정이 아닙니다.
- **F50** (critical, segment 210): “실제 블록 간격의 경계 변화와 무관한 연산 능력 변동” reads as a single factor: computing-power changes unrelated to block spacing. The English lists two factors. “양쪽 이웃 타임스탬프의 오류” also suggests both timestamps must be wrong rather than either one.  
  Proposed fix: “양쪽 이웃 타임스탬프의 오류”는 “양옆 블록의 타임스탬프 중 어느 하나에 생긴 오류”로 바꿉니다. 마지막 문장은 “기간 경계에서 실제 블록 간격이 달라지거나 별개의 이유로 연산 능력이 변해도, 전략적 행동 없이 측정값이 달라질 수 있습니다.”로 바꿉니다.
- **F51** (major, segment 212): “코드는 결정적이어서” can mean the code is decisive rather than deterministic. “블록 기록 두 시간 남짓 뒤” likewise obscures that the time is measured from the timestamp attestation.  
  Proposed fix: “블록 기록 두 시간 남짓 뒤”는 “타임스탬프가 증명되고 두 시간 남짓 뒤”로 바꿉니다. 마지막 문장은 “코드는 같은 입력에 항상 같은 출력을 내므로, 공개한 블록 표로 다시 실행하면 출력이 정확히 재현됩니다.”로 바꿉니다.
- **F52** (major, segment 213): “높이와 시각 열” replaces the names of the two published columns, rather than preserving the labels readers will see in the table.  
  Proposed fix: 분석이 읽는 열은 height(블록 높이)와 time(헤더 시각)뿐입니다. 이 두 열을 공개했으며, 이를 사용해 다시 실행하면 두 절반 모두 같은 결과가 나옵니다.
- **F53** (critical, segment 215): “시작을 미루는 채굴자(‘mining gaps’, 채굴 공백)” labels miners as gaps. “제한할 것인데” turns the proposed rule's conditional effect into a future statement. “검색은 철저하지 않았으므로” describes the quality of the search rather than its non-exhaustive scope.  
  Proposed fix: “채굴자가 채굴 시작을 미루면서 생기는 공백(‘mining gaps’)을 모형화했고”로 바꿉니다. 제안의 효과를 설명하는 부분은 “제안이 채택된다면 … 제한하게 됩니다”로 조건을 밝힙니다. 마지막 문장은 “관련 연구를 빠짐없이 검토한 것은 아니므로, 이 연구가 최초라고 주장하지 않습니다.”로 바꿉니다.
- **F54** (critical, segment 224): “많은 채굴자가 채굴을 줄이면 … 더 오래 걸립니다” presents the consequence as a rule. The English frames it as what would happen in a hypothetical case.  
  Proposed fix: 많은 채굴자가 채굴을 줄인다면, 기간의 마지막 날에 블록이 나오는 데 그 앞의 날들보다 더 오래 걸릴 것입니다.
- **F55** (major, segment 226): “블록 하나를 … 미루는” can mean delaying the block itself. The sentence is about the time written on one block.  
  Proposed fix: “블록 하나를 평범하게 두 시간 미루는 것은”을 “블록 하나에 적는 시각을 두 시간 늦추는 것은”으로 바꿉니다.
- **F56** (major, segment 228): “비트코인의 둔화” does not name what slowed, and “기록 시각의 지연” can mean a delay in recording. The title needs to distinguish block pace from recorded time values.  
  Proposed fix: 비트코인에서 블록이 더 느리게 나온 정도와 블록에 적힌 시각이 더 늦은 정도는 각각 의미가 있을 수준에 크게 못 미쳤습니다
- **F57** (critical, segment 230): “느려진 블록은 32%” can mean 32% of blocks slowed, and “시각은 12%” likewise leaves the denominator unclear. Each number is a share of that measure's own threshold.  
  Proposed fix: 마지막 날의 블록 생성 둔화는 그 지표의 기준값 대비 32%였고, 마지막 블록에 적힌 시각이 더 늦은 정도는 그 지표의 기준값 대비 12%였습니다.
- **F58** (critical, segment 236): “느려진 블록은 32%” can mean 32% of blocks slowed, and “시각은 12%” likewise leaves the denominator unclear. Each number is a share of that measure's own threshold.  
  Proposed fix: 마지막 날의 블록 생성 둔화는 그 지표의 기준값 대비 32%였고, 마지막 블록에 적힌 시각이 더 늦은 정도는 그 지표의 기준값 대비 12%였습니다.
- **F59** (major, segment 256): “예상보다 늦은 정도” implies only lateness, while this row reports a signed difference in the recorded timestamp measure.  
  Proposed fix: 마지막 타임스탬프 이동량(초)
- **F60** (major, segment 262): “예상보다 늦은 정도” labels the measure as lateness even though the exploration estimate is negative. The measure can move in either direction.  
  Proposed fix: 마지막 타임스탬프 이동량(초)
- **F61** (critical, segment 267): “기간 중간에서 같은 측정값을 뺀” can read as subtracting a value from the mid-period result. The 1.6% figure is the last-day comparison minus the mid-period comparison.  
  Proposed fix: 기간의 마지막 날에 블록이 나온 속도를 그 앞 날들의 추세와 비교하고, 그 비교값에서 기간 중간에 같은 방식으로 구한 값을 뺐습니다. 보정한 결과는 평균 1.6% 둔화였습니다(95% 부트스트랩 구간 −0.7%~+3.9%).
- **F62** (critical, segment 270): “블록은 예상보다 74초 늦게 적혀” can refer to the act of writing rather than the recorded value. “따로 동결한 판정” also obscures that excluding zero was not a separate pre-specified decision rule.  
  Proposed fix: 평균적으로 각 기간의 마지막 블록에 적힌 시각은 예상보다 74초 늦었습니다(동결된 규칙에 따른 95% 부트스트랩 구간 18~132초). 구간은 0을 제외하지만, 0을 제외하는지는 동결된 프로토콜에서 별도의 판정 기준으로 정하지 않았습니다. 탐색 데이터에서는 같은 패턴이 나타나지 않았습니다(−48초, 구간에 0 포함).
- **F63** (critical, segment 273): “연산 능력의 증가를 반영함” treats growth as observed, whereas the line allows for it. “직선은 마지막 날 자체가 끌어올립니다(+1.4%)” attaches +1.4% to the amount the line was lifted, rather than the last day's deviation from the fitted line.  
  Proposed fix: 각 점은 기간의 하루(기록 시각을 기준으로 한 블록 144개)에 해당합니다. 블록이 나오는 데 걸린 시간을 열네 날 전체에 맞춘 직선과 비교합니다. 이 직선은 기간 중 연산 능력이 늘어날 가능성을 반영할 수 있습니다. … 마지막 날의 값도 그 직선을 끌어올리며, 그 직선과 비교한 마지막 날의 값은 +1.4%입니다.
- **F64** (critical, segment 274): “앞선 절반” can be read as the earlier chronological half of the periods. The periods alternate; the half referred to here is the one explored first.  
  Proposed fix: 연도 구간별 수치는 데이터를 요약한 것으로, 따로 검정하지 않았습니다. 먼저 탐색한 절반에서는 구간별 수치가 다르게 나왔습니다.
- **F65** (critical, segment 278): “더 큰 효과가 없는 이유” takes the absence of a larger effect as established. The English offers a possible explanation for why a larger effect might be absent.  
  Proposed fix: 더 큰 효과가 나타나지 않았을 가능성을 설명하는 한 가지 가설은 집단행동 문제입니다. 이는 측정된 동기가 아니며, 이 연구는 효과가 왜 작은지를 보여 주지 않습니다.
- **F66** (critical, segment 281): “타임스탬프를 뒤로 미룬 흔적” implies deliberate action, and “마지막 타임스탬프의 74초 지연” can be read as an actual clock or recording delay.  
  Proposed fix: 검정한 235개 기간의 네트워크 전체 평균에서는 경제적으로 의미 있는 블록 생성 둔화나 기록 시각의 차이가 나타나지 않았습니다. 측정할 수 있었던 유일한 효과는 마지막 블록에 적힌 시각이 예상보다 74초 늦었다는 점입니다. 이는 기준의 약 팔분의 일이며, 원인은 확인하지 못했습니다.
- **F67** (major, segment 283): “그것을 겨냥하며, 이 연구는 그것을 검정하지 않습니다” leaves two adjacent pronouns pointing ambiguously to the attack, the rule, or the proposed fix.  
  Proposed fix: 제안된 타임워프 수정안인 <a href="https://bips.dev/54">BIP 54</a>는 그 공격을 막으려는 것이며, 이 연구는 그 수정안의 효과를 검정하지 않습니다.
- **F68** (critical, segment 284): “평균 시간 흐름 … 뒤로 미룬 흔적” does not name what was shifted and can turn a network-wide timing result into a claim about intentional postponement.  
  Proposed fix: 검정한 기간의 네트워크 전체 평균에서는 블록이 의미가 있을 만큼 느리게 나오거나 블록에 적힌 시각이 의미가 있을 만큼 늦어지는 양상이 나타나지 않았습니다.
- **F69** (major, segment 286): “시간 흐름이 원인이었습니다” makes the passage of time the cause in the earlier study. “시간 흐름을 스스로 만드는지” similarly obscures this study's question about whether miners affect block timing.  
  Proposed fix: 그 연구에서는 블록이 나오는 간격이 원인이었습니다. 이번 연구의 질문은 채굴자들이 블록이 나오는 간격이나 블록에 적히는 시각에 직접 영향을 주는지였습니다. 네트워크 전체 평균에서는 의미가 있을 만큼 큰 블록 생성 둔화나 기록 시각의 차이를 발견하지 못했습니다.
- **F70** (critical, segment 287): “행동에 나서는 쪽은 누구일까요?” presupposes that someone acts. “Who might act” leaves that possibility open.  
  Proposed fix: 그러면 더 흥미로운 질문이 남습니다. 평균에 가려 드러나지 않는 그런 행동을 누가 할 가능성이 있을까요?
- **F71** (major, segment 305): “모든 수치를 다시 실행하는 코드” is machine-like and does not say what the code does: reproduce all the numbers.  
  Proposed fix: 모든 수치를 다시 계산해 재현하는 코드
- **F72** (critical, segment 311): “이 증명 파일은 … 블록 980,194에 기록되었습니다” says that the proof file itself was written into the block. The English describes a blockchain attestation, not on-chain storage of the file.  
  Proposed fix: 확인 데이터에 대한 분석을 실행하기 전에 비트코인 블록 980,194를 통해 이 증명 파일의 타임스탬프가 증명되었습니다.
- **F73** (major, segment 318): “블록 980,194에 기록” conflates the attestation with putting the timestamped material itself in the block.  
  Proposed fix: 완료(2026년 12월 14일, 블록 980,194를 통해 타임스탬프가 증명됨)

## Could not verify

- Actual chart rendering, including whether Korean labels fit and how labels are paired with values, is not visible in the supplied segments.
- Exact matches to Korean titles or headings on linked pages not included in the supplied segments could not be checked.
