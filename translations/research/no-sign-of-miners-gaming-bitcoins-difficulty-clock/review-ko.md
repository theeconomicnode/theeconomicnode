# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `721530bcbcbef9784fa3f9064ebeae43c1cd1b99ac9fc23e7640488542c25f0b`; 25719 tokens in, 12304 out; about $0.17.

Segments reviewed this round: [1, 2, 4, 5, 6, 9, 12, 15, 16, 17, 23, 24, 25, 26, 27, 33, 45, 47, 48, 49, 50, 61, 72, 82, 84, 85, 89, 90, 91, 99, 101, 102, 121, 127, 132, 136, 139, 140, 141, 142, 146, 147, 150, 157, 158, 176, 207, 208, 210, 212, 213, 215, 224, 226, 228, 230, 236, 256, 262, 267, 270, 273, 274, 278, 281, 283, 284, 286, 287, 305, 311, 318] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Korean needs to distinguish more clearly between how quickly blocks arrived and how late their recorded times appeared. It also needs to preserve the direction of the timestamp allowance, the scope of several numerical results, and the conditional status of the illustrative calculation and proposed rule change.

## Findings

- **F1** (major, segment 1): “블록을 늦출 수도 있었습니다” can mean that miners might have delayed particular blocks. The headline asks whether miners used their shared ability to slow the rate at which Bitcoin blocks were produced.  
  Proposed fix: 비트코인 채굴자들은 함께 블록이 나오는 속도를 늦출 수 있었습니다. 실제로 그랬을까요?
- **F2** (critical, segment 2): “블록을 늦추거나” can refer to delaying individual blocks rather than slowing block production. “개별적인 효과” does not clearly preserve the caveat about effects confined to isolated cases.  
  Proposed fix: 2009년부터 2026년까지 비트코인 채굴자들이 다음 난이도 조정으로 채굴이 더 쉬워지도록 블록 생성 속도를 늦추거나 블록에 기록된 시각을 옮겼다는 증거는 없습니다. 규모가 작거나 일부 사례에 국한된 효과는 배제할 수 없습니다.
- **F3** (major, segment 5): “기록 시각이 늦어진 차이” is unclear about what was measured. The finding concerns a shift toward later recorded times, not differences between block timestamps in general.  
  Proposed fix: 평균적으로 블록 생성이 느려진 정도나 블록에 적힌 시각이 늦은 쪽으로 치우친 정도가 의미 있는 수준에 이르지는 않았습니다.
- **F4** (critical, segment 15): “우리가 정한 기준은 5%였습니다” gives the threshold but drops the timing in “we had set”: the threshold was already set when the result was assessed.  
  Proposed fix: 의미가 있다고 보기에는 부족합니다. 우리가 미리 정한 기준은 5%였습니다.
- **F5** (critical, segment 16): “우리가 의미가 있다고 정한 기준” drops the fact that the 600-second threshold had already been set.  
  Proposed fix: 각 두 주 기간의 마지막 블록에 적힌 시각은 평균 74초 늦었고, 우리가 미리 정한 기준은 600초였습니다.
- **F6** (major, segment 23): “타임스탬프가 늦어진 차이” does not clearly convey the directional result for recorded times. It can sound like a difference between timestamps rather than a shift toward later readings.  
  Proposed fix: 네트워크 전체에서 평균적으로 블록 생성이 느려지거나 기록 시각이 늦은 쪽으로 치우친 정도는 의미 있는 수준에 이르지 않았습니다.
- **F7** (major, segment 24): “이득을 택하기 때문입니다” says the miner chooses the later shared gain. The English describes the trade-off, not a measured or assumed motive for the choice.  
  Proposed fix: 이 비유가 정확히 들어맞는 것은 아닙니다. 채굴을 줄이는 쪽은 당장의 보상을 포기하지만, 그에 따른 이득은 나중에 생기고 모두에게 돌아갑니다.
- **F8** (major, segment 45): “유인은 모두가 함께 누리는 것” makes the shared incentive sound like a benefit already enjoyed. “조정 전 마지막 날은 … 추세에 가까웠습니다” leaves unclear what stayed close to trend.  
  Proposed fix: 채굴자들은 같은 유인을 마주하며, 그 유인은 두 주마다 되풀이됩니다. 그런데도 2009년 12월 이후 분석 요건을 충족한 470개 기간을 두 절반으로 나누어 보면, 양쪽 모두에서 조정 전 마지막 날의 블록 생성 속도는 추세에서 크게 벗어나지 않았습니다.
- **F9** (critical, segment 48): “각 두 주 기간 마지막 블록 … 32~131초” reads as a range for individual periods. The chart gives a range of averages for groups of years, not a range that covers every last block.  
  Proposed fix: 비트코인의 두 주 기간 마지막 블록에 적힌 시각은 연도 구간별 평균으로 예상보다 32~131초 늦었습니다
- **F10** (major, segment 72): “파선 600초” conflates the dashed line with the threshold it marks. “한 시기의 평균이며, 따로 검정하지 않았습니다” does not clearly say that each bar summarizes a group of years and that the group itself was not tested separately.  
  Proposed fix: <b>읽는 법:</b> 모든 막대는 우리가 미리 정한 기준인 600초를 표시한 파선보다 훨씬 아래에 있습니다. 각 막대는 검정한 절반에서 한 연도 구간에 속하는 기간들의 평균입니다. 연도 구간별로 따로 검정하지 않았으며, 나머지 절반에서는 다른 수치가 나왔습니다(2022–26년은 −12초). ‘예상보다 늦다’는 것은 인접한 블록에 적힌 시각과 비교한 것이며, 실제 시각과 비교한 것이 아닙니다.
- **F11** (critical, segment 90): “효과가 … 5%와 600초보다 작았을” can read as a single effect compared with both cutoffs. The two limits apply to separate measures.  
  Proposed fix: 이 검정으로는 한 채굴자나 집단이 개별 사례에서 조작했을 가능성이나, 블록 생성 둔화 또는 기록 시각의 지연이 각각 미리 정한 기준인 5% 또는 600초보다 작았을 가능성을 배제할 수 없습니다.
- **F12** (critical, segment 91): “최대 약 두 시간 뒤일 수 있으며, 그보다 앞설 수도” is ambiguous in a clock comparison: ‘뒤’ can be read as the clock lagging. The roughly two-hour cap applies to a later, future-dated reading, not an earlier reading.  
  Proposed fix: <b>정확한 시각.</b> 블록 시각은 네트워크 시계가 가리키는 시각보다 미래 쪽으로 최대 약 두 시간까지 설정할 수 있으며, 네트워크 시각보다 이르게 기록될 수도 있습니다. 이 허용 폭은 측정된 오차가 아니며, 하루의 시작과 끝에서 생기는 오차가 반드시 서로 상쇄되는 것은 아닙니다.
- **F13** (critical, segment 99): “느렸다면 … 낮아졌을 것이고 … 찾았을 것입니다” recasts a general hypothetical calculation as a counterfactual about a past last day. “자기 블록” can also be read as blocks the miners already possess rather than blocks they forgo the chance to find.  
  Proposed fix: 예를 들어, 마지막 날 블록이 5% 더 느리게 나온다고 가정하면, 다른 조건이 같을 때 다음 난이도는 약 0.36% 낮아질 것입니다. 그러면 두 주 동안 같은 연산량으로 블록을 조금 더 많이 찾을 수 있을 것입니다. 이것은 측정된 효과의 크기가 아닙니다. 채굴을 중단한 채굴자는 중단한 동안 자신이 찾을 수 있었던 블록을 포기하는 셈이고, 이득 대부분은 다른 모두에게 돌아갑니다.
- **F14** (critical, segment 101): “블록 생성 간격과 블록에 적힌 시각을 평균해 측정했고 … 큰 평균 차이” implies that the researchers averaged the raw timestamps and looked for an unspecified difference. The English reports a network-wide timing analysis and no meaningful average shift toward later recorded times.  
  Proposed fix: 우리는 검정한 기간에 걸쳐 블록 생성 간격과 기록 시각을 바탕으로 네트워크 전체의 평균적인 시간 양상을 측정했고, 기록 시각이 늦은 쪽으로 의미 있을 만큼 치우치는 현상은 발견하지 못했습니다.
- **F15** (major, segment 121): “95% 구간은 기간에 대한 백분위 부트스트랩입니다” calls the interval a method and does not clearly identify periods as the resampling unit.  
  Proposed fix: 추정치는 기간별 측정값의 평균이며, 95% 구간은 기간을 단위로 재표집하는 백분위 부트스트랩으로 구했습니다(재표집 10,000회, 시드 19).
- **F16** (major, segment 127): “같은 수치도 보고” says the numerical values are the same. The English says the same benchmark was calculated from the confirmation half’s own spread, yielding different values.  
  Proposed fix: 동결된 분석은 확인에 사용한 절반 자체의 산포를 바탕으로 같은 방식으로 계산한 기준값도 보고합니다. H1은 3.4%(로그 척도에서 0.033), H2는 80초입니다.
- **F17** (major, segment 136): “두 평균 시간 측정값” can be read as two averages of times, and “타임스탬프가 늦어진 차이” obscures the directional timestamp measure. The finding is about two timing indicators, not average clock readings.  
  Proposed fix: 검정한 절반에서 네트워크 전체를 대상으로 산출한 두 시간 지표는 경제적으로 의미 있는 블록 생성 둔화나 기록 시각이 늦은 쪽으로 치우치는 현상을 보이지 않았습니다.
- **F18** (critical, segment 141): “최대 약 두 시간 뒤일 수 있으며, 그보다 앞설 수도” leaves the direction of the capped allowance ambiguous. The cap applies to future dating; earlier timestamps are a separate possibility.  
  Proposed fix: <b>정확한 시각.</b> 블록 시각은 네트워크 시계가 가리키는 시각보다 미래 쪽으로 최대 약 두 시간까지 설정할 수 있으며, 네트워크 시각보다 이르게 기록될 수도 있습니다. 이 허용 폭은 측정된 오차가 아니며, 하루의 시작과 끝에서 생기는 오차가 반드시 서로 상쇄되는 것은 아닙니다.
- **F19** (critical, segment 142): “얼마나 좁은지는 알 수 없고” makes the unknown sound like the width of the reported intervals. What is unknown is how much their width may be understated if neighboring periods move together.  
  Proposed fix: 이웃한 기간의 값이 함께 움직인다면 구간이 지나치게 좁을 수 있습니다. 그 경우 구간의 폭을 얼마나 과소평가했는지는 알 수 없으며, 두 판정 모두 기간이 서로 독립이라는 가정에 달려 있습니다.
- **F20** (critical, segment 208): “마지막 날 평균 초과분이 5.1% 느렸습니다” makes the excess itself the thing that slowed. The 5.1% describes how much slower blocks were on the last day under the H1 measure, averaged over the 49 periods in that subgroup.  
  Proposed fix: 2018~2021년(블록 500,000~699,999. 연도 구간은 블록 높이 225,000, 500,000, 700,000을 경계로 나눈 범위입니다) 중 검정한 절반에 속하는 49개 기간에서는 H1 지표로 볼 때 마지막 날 블록이 평균 5.1% 느리게 나왔습니다.
- **F21** (critical, segment 213): “두 절반 모두 같은 결과가 나옵니다” can say that the two halves give the same result as each other. The English says the rerun reproduces each half’s own original result.  
  Proposed fix: 분석에 사용한 열은 height(블록 높이)와 time(헤더 시각)뿐이며, 이 두 열을 공개합니다. 이 열만으로 다시 실행해도 각 절반의 결과가 원래 분석 결과와 정확히 일치합니다.
- **F22** (major, segment 215): “기간마다 일부 동안 채굴을 꺼서” does not clearly express a temporary shutdown for part of each period. “두 지렛대” also reads like physical equipment rather than the two ways miners might affect timing.  
  Proposed fix: Use “각 기간의 일부 시간 동안 채굴을 중단해” and “우리는 두 가지 수단에 대해 모두 기간 경계를 직접 검정했으며”.
- **F23** (critical, segment 215): “반감기가 여러 번 더 지난 뒤에야 공백이 생긴다고” can sound like a prediction rather than an outcome under the model’s conditions. “제한하게 되며” likewise states a future restriction without making it conditional on the proposal being adopted.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç and Akar</a>의 모형에서는 수수료에 따라 생기는 채굴 공백이 2026년 조건에서는 나타나지 않았고, 반감기가 여러 차례 더 지난 조건에서만 나타났습니다. <a href="https://bips.dev/54">Consensus Cleanup 제안(BIP 54)</a>이 채택된다면, 한 기간의 첫 블록에 적는 시각을 직전 기간의 마지막 블록보다 얼마나 이르게 설정할 수 있는지가 제한됩니다.
- **F24** (major, segment 224): “두 개의 지렛대” can suggest physical controls in a passage about mining equipment. The English refers to two ways miners could affect the timing.  
  Proposed fix: 채굴자가 시간을 바꿀 수 있는 방법은 두 가지입니다. 첫째는 앞에서 설명한 대로, 조정 전에 채굴 속도를 늦추는 것입니다.
- **F25** (major, segment 226): “블록 하나에 적는 시각을 두 시간 늦추는 것은 여전히 허용됩니다” drops “ordinary.” In a paragraph about the proposed restriction, this reads like an unconditional exception for any one-block shift rather than a statement about ordinary cases.  
  Proposed fix: 다만 일반적인 경우에 블록 하나의 기록 시각을 두 시간 늦추는 것은 여전히 허용됩니다.
- **F26** (critical, segment 273): “그 날들이 걸린 시간” names the days rather than the time the blocks took. “열네 날 전체를 지나는 직선” can mean a line that passes through every plotted value rather than a trend fitted to all fourteen days. “이어집니다” also leaves unclear that the last day’s measurement extends to the next period’s first block.  
  Proposed fix: Use “각 점은 블록 144개로 정의한 하루를 나타냅니다. 블록 144개가 나오는 데 걸린 시간을 기록 시각으로 재고, 열나흘 전체의 값에 맞춘 직선 추세와 비교했습니다(이렇게 하면 기간 중 연산 능력이 늘어나는 경우를 반영할 수 있습니다).” Replace the later “열네 날 전체를 지나는 직선” with “열나흘 전체의 값에 맞춘 직선 추세”, and replace “마지막 날은 다음 기간의 첫 블록으로 이어집니다” with “마지막 날의 소요 시간은 다음 기간의 첫 블록까지 잽니다.”
- **F27** (major, segment 274): “시대는 서술적이며” attributes a property of the analysis to the time periods themselves. The English says the figures by group are descriptive, not separate test results.  
  Proposed fix: 연도 구간별 수치는 자료를 요약한 것으로, 각 구간을 따로 검정하지 않았습니다. 먼저 탐색한 절반에서는 연도 구간별 수치가 다르게 나왔습니다.
- **F28** (critical, segment 278): “나타나지 않았을 가능성을 설명” puts the uncertainty on the absence and makes the hypothesis explain that possibility. The English offers collective action as one possible explanation if a larger effect was absent.  
  Proposed fix: 더 큰 효과가 나타나지 않았다면, 집단행동 문제가 그 이유 중 하나일 수 있습니다.
- **F29** (critical, segment 281): “기록 시각의 차이” loses the direction of the timestamp finding. “측정된 유일한 효과” can mean that only one effect was measured, rather than that one measurable effect emerged from the two measures.  
  Proposed fix: 검정한 235개 기간에 걸쳐 네트워크 전체의 평균을 보면, 블록 생성 둔화나 기록 시각이 늦은 쪽으로 치우친 정도는 경제적으로 의미 있는 수준에 이르지 않았습니다. 측정 가능한 효과는 마지막 블록에 적힌 시각이 예상보다 74초 늦었다는 점으로, 기준의 약 팔분의 일에 해당합니다. 그 원인은 파악하지 못했습니다.
- **F30** (major, segment 283): “기록 시각이 늦어진 차이” is unclear about what was measured. “타임워프 수정안” can also sound like a change to the attack itself rather than a proposed rule change intended to prevent it.  
  Proposed fix: 이 연구는 네트워크 전체 평균에서 의미가 있을 만큼 큰 블록 생성 둔화나 기록 시각이 늦은 쪽으로 치우치는 현상을 발견하지 못했습니다. 그 규칙에 대한 공격이 불가능하다는 뜻은 아닙니다. 타임워프 공격을 막기 위해 제안된 규칙 변경안이 <a href="https://bips.dev/54">BIP 54</a>이며, 이 연구는 그 변경안을 검정하지 않습니다.
- **F31** (major, segment 284): “블록 생성 간격과 블록에 적힌 시각은 … 둔화나 늦어진 차이” leaves unclear which phenomenon applies to which measure and what the timestamp difference represents.  
  Proposed fix: 검정한 기간에 네트워크 전체의 평균을 보면, 블록 생성이 느려지거나 기록 시각이 늦은 쪽으로 치우친 정도는 의미 있는 수준에 이르지 않았습니다.
- **F32** (critical, segment 286): “직접 영향을 주는지” adds a direct-mechanism requirement not present in “miners shape the timing themselves.” “기록 시각의 차이” then drops the direction of the timestamp finding.  
  Proposed fix: 이 연구에서는 채굴자들 스스로 블록이 나오는 간격이나 블록에 적히는 시각에 영향을 미쳤는지를 물었습니다. 네트워크 전체에서 평균적으로 블록 생성이 느려지거나 기록 시각이 늦은 쪽으로 치우친 정도는 의미 있는 수준에 이르지 않았습니다.
- **F33** (major, segment 311): “이 증명 파일의 타임스탬프가 확인되었습니다” says a timestamp belonging to the proof file was confirmed. The English says the proof itself was attested through the cited block.  
  Proposed fix: 확인에 사용한 절반의 데이터를 분석하기 전에 비트코인 블록 980,194를 통해 이 증명이 인증되었습니다.
- **F44@r1** (critical, segment 152): “확인 데이터를 보기 전에” makes the unspecified “before looking” an explicit claim that the confirmation data had not been viewed. The chronology establishes the order of the analysis, not whether anyone had viewed those data.  
  Proposed fix: 확인 검정을 실행하기 전에 정한 것

## Could not verify

- Whether the required first-use glosses occur at the actual first use on the page, because intervening segments were omitted.
- Which chart text marked only as “text” is reused on its own and which belongs to a page-only chart; the supplied material does not include those chart assignments.
