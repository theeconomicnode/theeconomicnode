# Translation review: /ko/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `46b43bd628c2c1bb5ac929ff9a0c17617a1b9bd79a3936f31ebe0c7686fcb7be`; 17518 tokens in, 9251 out; about $0.13.

Segments reviewed this round: [1, 2, 5, 23, 45, 72, 121, 127, 136, 142, 208, 213, 215, 224, 274, 281, 284, 286, 311, 318] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Korean needs to distinguish the duration of a fixed block window from the wait for a block, preserve the stated scope of the reported results, and make clear what the Bitcoin block attests.

## Findings

- **F1** (major, segment 1): In the standalone title, “블록 속도” can mean how fast a block travels rather than how often blocks are produced. “늦출 수 있었습니다” also puts the capability in the past, while the English poses the possibility and then asks whether miners acted on it.  
  Proposed fix: 비트코인 채굴자들은 함께 블록이 나오는 속도를 늦출 수 있습니다. 실제로 그랬을까요?
- **F2** (critical, segment 2): “다음 조정 때 난이도를 낮추려고” can mean seeking an outright drop from the current difficulty. The incentive is to make mining easier than it otherwise would be after the next adjustment, even if difficulty still rises.  
  Proposed fix: 2009년부터 2026년까지, 비트코인 채굴자들이 다음 난이도 조정 뒤 채굴을 그렇지 않았을 때보다 쉽게 하려고 블록 생성을 늦추거나 블록에 기록된 시각을 바꿨다는 증거는 없습니다. 작거나 일부에 국한된 효과는 배제할 수 없습니다.
- **F3** (critical, segment 45): “마지막 날에 블록이 나오는 데 걸린 시간” can be read as the wait for a block during the last day. The comparison behind −0.8% and +1.6% is based on how long the full last-day block window took.  
  Proposed fix: 그런데도 2009년 12월 이후 분석 요건을 충족한 470개 기간을 두 절반으로 나누어 보면, 양쪽 모두에서 조정 전 마지막 하루 분량의 블록이 모두 나오는 데 걸린 시간은 추세에서 크게 벗어나지 않았습니다.
- **F4** (major, segment 72): “기간들의 평균” reads as an average of the periods themselves, possibly their durations. Each bar instead averages the timestamp-shift estimates for periods in one stretch of years.  
  Proposed fix: 각 막대는 검정에 사용한 절반의 데이터에서 해당 연도 구간에 속한 기간별 블록 기록 시각 이동량 추정치를 평균한 값입니다.
- **F5** (critical, segment 208): “이 지표는 … 기간 중간에 같은 방식으로 구한 편차를 뺀 값입니다” adds a definition that assigns the 5.1% subgroup figure specifically to the placebo-adjusted D1. The English calls it the “average last-day excess” under an H1 heading but does not explicitly identify it as D1; segment 121 distinguishes end excess from D1.  
  Proposed fix: <b>H1 지표가 5%를 넘은 구간 하나:</b> 2018~2021년(블록 500,000~699,999. 구간은 블록 높이 225,000, 500,000, 700,000을 경계로 나눕니다)에 검정한 절반에 속한 49개 기간에서, 마지막 날의 평균 초과분은 5.1%의 둔화에 해당했습니다.
- **F6** (major, segment 208): “구간도 검정도 없는” follows a discussion of year and block-height ranges, so “구간” can be mistaken for one of those ranges rather than an interval around the estimate.  
  Proposed fix: 이는 하위 집단을 기술하는 평균으로, 불확실성 구간도 별도 검정도 없으며 확인 결과가 아닙니다.
- **F7** (major, segment 213): Replacing “our block-supply study” with the title alone drops both the authorship and the explicit description of the study that supplied the table.  
  Proposed fix: 동결된 분석은 블록 공급을 다룬 우리 연구 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [비트코인이 가끔 느려졌습니다. 그때 수수료는 올랐을까요?]</a>의 더 넓은 범위의 블록 표를 읽었습니다.
- **F8** (critical, segment 215): “이득을 볼 수 있다고 보였고” reads as though the possibility of profit merely appeared plausible. The English says that the authors showed the possibility in a model, not that they observed it in practice.  
  Proposed fix: <a href="https://arxiv.org/abs/1902.03899">Goren and Spiegelman</a>은 충분히 규모가 큰 채굴자가 다음 조정에서 난이도를 낮추기 위해 각 기간의 일부 동안 채굴을 중단하면 이익을 얻을 수 있음을 모형에서 보여 주었고, 그 전략이 코인(비트코인의 개별 조각)을 공격에 노출한다고 주장했습니다.
- **F9** (major, segment 215): “채굴자가 채굴 시작을 미루면서 생기는 공백 … 을 모형화했고” switches the object of the model from miners who delay starting to the gaps that result.  
  Proposed fix: <a href="https://arxiv.org/abs/2606.03153">Kim and Seo</a>는 채굴 시작을 미루는 채굴자의 행동을 모형화했고(이때 생기는 공백을 “mining gaps”라고 합니다), 2022년과 2023년 비트코인의 블록 간격을 살펴본 결과 전략적 공백을 찾지 못했습니다.
- **F10** (major, segment 224): “마지막 날에 블록이 나오는 데 … 더 오래 걸릴” suggests that a block would take longer to arrive during the last day. The English compares the duration of the full last-day window with the duration of the preceding windows.  
  Proposed fix: 많은 채굴자가 채굴을 줄인다면, 기간의 마지막 하루 분량의 블록이 모두 나오는 데 걸리는 시간은 앞선 날들에 같은 수의 블록이 나오는 데 걸린 시간보다 길어질 것입니다.
- **F11** (major, segment 274): “블록 기록 시각의 차이” can be read as the raw time difference between blocks. The chart groups estimates of a timestamp shift, not raw gaps between timestamps; the standalone heading does not make that distinction.  
  Proposed fix: <b>비트코인 난이도 조정 직전 블록의 기록 시각 이동량: 연도 구간별 추정치와 600초 기준.</b> 각 막대는 검정에 사용한 절반의 데이터에서 해당 연도 구간에 속한 기간별 기록 시각 이동량 추정치를 평균한 값입니다.
- **F12** (major, segment 286): The linked title alone does not retain the English description of what the authors’ earlier study examined: how fees responded when blocks came more slowly than usual.  
  Proposed fix: 이 연구는 블록이 평소보다 느리게 나올 때 수수료가 어떻게 달라지는지 살펴본 우리 연구 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [비트코인이 가끔 느려졌습니다. 그때 수수료는 올랐을까요?]</a>를 위해 모은 모든 블록의 시각 기록을 다시 사용합니다.
- **F13** (major, segment 311): “비트코인 블록 980,194에서 인증되었습니다” can imply that the block authenticated the proof or validated the protocol. The block provides evidence of timing, not validation of the contents.  
  Proposed fix: 이 증명의 타임스탬프를 뒷받침하는 기록은 비트코인 블록 980,194에 있으며, 이 기록은 확인에 사용한 절반의 데이터를 분석하기 전에 남았습니다.
- **F14** (major, segment 318): “블록 980,194에서 인증됨” reads as certification rather than a record in the block attesting to timing.  
  Proposed fix: 완료(2026년 12월 14일, 타임스탬프 근거는 블록 980,194에 기록됨)
- **F44@r1@r2@r3** (critical, segment 152): “확인 데이터를 보기 전에” makes the unspecified “before looking” an explicit claim that the confirmation data had not been viewed. The chronology establishes the order of the analysis, not whether anyone had viewed those data.  
  Proposed fix: 확인 검정을 실행하기 전에 정한 것

## Could not verify

- The excerpts do not establish whether the 5.1% in segment 208 is the unadjusted end excess or the placebo-adjusted D1.
- The linked page’s official English title and approved Korean title were not supplied separately, so the title pair in segments 213 and 286 could not be verified.
- The omitted segments prevent verification of page-wide first-use glosses.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The chart text should make clear that the 1.4% refers to how slowly new blocks came, the related-study entry should distinguish testing for an effect from verifying it, and the signup text should retain the promise of one email each Monday.

- **F16** (major, segment 27): “블록 … 느려졌습니다” and “14일째는 … 느렸고” leave a standalone reader to infer what slowed. The 1.4% and the comparison across the 14 days both refer to the pace at which new blocks appeared.  
  Proposed fix: 두 주 기간마다 끝날 무렵에는 비트코인 블록(지불 묶음)이 나오는 속도가 조금 느려졌습니다. 평균적으로 14일째에는 블록이 평소보다 1.4% 느리게 나왔으며, 14일 중 이날 블록이 나오는 속도가 가장 느렸습니다. 파선은 둔화 폭을 가늠하는 데만 쓰입니다.
- **F17** (major, segment 33): “블록 … 느려졌습니다” and “14일째는 … 느렸고” leave a standalone reader to infer what slowed. The 1.4% and the comparison across the 14 days both refer to the pace at which new blocks appeared.  
  Proposed fix: 두 주 기간마다 끝날 무렵에는 비트코인 블록(지불 묶음)이 나오는 속도가 조금 느려졌습니다. 평균적으로 14일째에는 블록이 평소보다 1.4% 느리게 나왔으며, 14일 중 이날 블록이 나오는 속도가 가장 느렸습니다. 파선은 둔화 폭을 가늠하는 데만 쓰입니다.
- **F18** (critical, segment 106): “지연과 타임스탬프 이동을 검증합니다” reads as verifying a delay and a timestamp shift, as if they had occurred. The English says the study tested whether block production slowed and timestamps shifted at the reset.  
  Proposed fix: 여기서는 난이도 재설정 시점에 블록 생성 둔화와 타임스탬프 이동이 있었는지를 검정했습니다.
- **F19** (major, segment 106): “[비트코인이 느려질 때가 있었습니다. 그때 수수료도 올랐을까요?]” differs from the Korean title used for the same study in segment 289. “수수료도” also adds an ‘also’ that the English does not have.  
  Proposed fix: [비트코인이 가끔 느려졌습니다. 그때 수수료는 올랐을까요?]
- **F20** (major, segment 118): “매주 월요일 … 짧은 이메일을 보냅니다” gives the schedule but does not explicitly promise one email each Monday.  
  Proposed fix: 매주 월요일, 그 주의 새로운 비트코인 연구를 담은 짧은 이메일을 한 통 보냅니다.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 45, 46, 48, 49, 50, 61, 72, 106, 160, 211, 216, 218, 227, 232, 277, 289, 314, 317, 319, 321] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to clarify what the study measured, what made an effect large enough to matter, and what the Bitcoin block attested.

- **F21** (critical, segment 2): In “의미가 있을 만큼 큰 둔화나 늦은 블록 시각,” the size qualifier clearly applies to the slowdown but not to the late timestamps. The description can therefore be read as saying no late timestamps were found. It also leaves unstated what slowed down.  
  Proposed fix: 비트코인의 두 주 단위 기간 235개(2009-2026년)를 살펴본 결과, 블록이 나오는 속도가 느려지거나 블록에 적힌 시각이 늦어진 정도가 평균적으로 의미가 있을 만큼 크다는 결과는 나오지 않았습니다. 작거나 일부에 국한된 효과는 배제할 수 없습니다.
- **F22** (major, segment 15): “각 두 주의 마지막 날은 … 1.6% 느렸을 뿐입니다” makes the day itself sound slow and leaves the quantity behind 1.6% unclear. The comparison is about how long blocks took to come.  
  Proposed fix: 기간 중간의 비교 결과를 반영해 조정하면, 검정한 두 주 기간의 마지막 날에 블록이 나오는 데 걸린 시간은 앞선 날들로부터 예상한 것보다 평균 1.6% 길었을 뿐입니다. 5% 더 길었다면 의미가 있었을 것입니다.
- **F23** (major, segment 16): “우리가 미리 정한 기준은 600초였습니다” gives a pre-set benchmark but omits what it meant: 600 seconds was the difference the authors had said would matter.  
  Proposed fix: 평균적으로 각 두 주 기간의 마지막 블록에 적힌 시각은 예상보다 74초 늦었습니다. 저희는 600초 차이가 나면 의미가 있을 것이라고 미리 밝혔습니다.
- **F24** (major, segment 27): “검증한” suggests verification rather than testing. The subject of “14일 중 가장 느린 날이었습니다” is also left as “블록,” obscuring that day 14 was the day on which blocks came slowest.  
  Proposed fix: 검정한 비트코인의 두 주 기간에서 14일째에는 블록(트랜잭션 묶음)이 나오는 데 평소보다 평균 1.4% 더 오래 걸렸습니다. 14일 중 블록이 가장 느리게 나온 날이었습니다. 파선은 차이의 크기를 가늠하는 데만 쓰입니다.
- **F25** (major, segment 33): “검증한” suggests verification rather than testing. The subject of “14일 중 가장 느린 날이었습니다” is also left as “블록,” obscuring that day 14 was the day on which blocks came slowest.  
  Proposed fix: 검정한 비트코인의 두 주 기간에서 14일째에는 블록(트랜잭션 묶음)이 나오는 데 평소보다 평균 1.4% 더 오래 걸렸습니다. 14일 중 블록이 가장 느리게 나온 날이었습니다. 파선은 차이의 크기를 가늠하는 데만 쓰입니다.
- **F26** (major, segment 44): “마지막 날은 아주 조금 느렸을 뿐입니다” can be read as saying the day itself passed more slowly. The heading is about the pace at which blocks came.  
  Proposed fix: 뜻밖의 점: 마지막 날에는 블록이 조금 더 느리게 나왔을 뿐입니다
- **F27** (major, segment 46): “두 주의 윤곽은 평평에 가깝습니다” and “마지막 날이 올라가는” leave unclear what is nearly flat and what would rise. It is the daily block-timing measure, not the day itself, that would rise if blocks came slower.  
  Proposed fix: 하루 단위로 보면 두 주 동안의 블록 생성 시간에는 큰 차이가 없었습니다. 모든 날의 수치가 해당 기간 추세에서 약 1.5% 이내에 있었습니다. 난이도 조정 전에 블록 생성이 느려졌다면 마지막 날의 수치가 높아지는 경향이 있었겠지만, 그런 상승분의 일부는 추세를 나타내는 직선에 반영됩니다. 검정한 기간에서 이 직선과 비교하면 마지막 날에 블록이 14일 중 가장 느리게 나왔지만 그 차이는 근소했습니다. 추세 대비 편차는 마지막 날 +1.4%, 1일째 +1.2%였습니다.
- **F28** (major, segment 48): “검증한 두 주 기간” suggests that the periods were verified, rather than that they were the periods used in the test.  
  Proposed fix: 검정한 두 주 기간에서 비트코인의 마지막 블록에 적힌 시각은 평균적으로 예상보다 조금 늦었습니다
- **F29** (major, segment 49): “시각이 예상보다 늦은 평균 초” is not idiomatic Korean and makes the plotted quantity hard to identify on its own. “검증한” also suggests verification rather than testing.  
  Proposed fix: 검정한 기간에서 두 주를 마감하는 블록에 적힌 시각이 예상보다 평균 몇 초 늦었는지 연도 구간별로 표시합니다
- **F30** (major, segment 72): “타임스탬프 이동량” can be read as the amount by which timestamps were actually changed. The bars instead show deviations from an expected time based on nearby recorded times.  
  Proposed fix: 각 막대는 검정한 절반에서 한 연도 구간에 속하는 기간들의 블록 기록 시각이 예상 시각에서 얼마나 벗어났는지를 평균한 값입니다.
- **F31** (major, segment 106): “타임스탬프 이동이 있었는지” can suggest that the test checked whether timestamps were actually changed. The study tested differences in the times recorded on blocks around the reset.  
  Proposed fix: 같은 블록과 같은 두 주 난이도 기간을 쓰며, 여기서는 난이도 조정 시점에 블록 생성이 느려졌는지, 블록에 적힌 시각이 예상과 달라졌는지를 검정했습니다.
- **F32** (critical, segment 160): “그 타임스탬프가 기록되었습니다” says the timestamp itself was written into the block. The English says the block attested to it.  
  Proposed fix: <b>동결 일 분 뒤:</b> 매니페스트의 타임스탬프를 제출했습니다. 약 35분 뒤 비트코인 블록 980,194에 그 타임스탬프를 뒷받침하는 기록이 남았습니다.
- **F33** (major, segment 211): “시대” and “연도 구간” name the same block-height-defined groups but read as different categories. In particular, “시대, 탐색 절반, 마지막 12개 블록 비교” makes it unclear that all three comparisons are descriptive and none is a robustness test.  
  Proposed fix: <b>H1 지표가 5%를 넘은 연도 구간 하나:</b> 2018~2021년(연도 구간은 각 기간의 첫 블록을 기준으로 블록 높이 225,000, 500,000, 700,000에서 나누므로, 이 구간은 블록 501,984부터 701,567까지입니다) 중 검정한 절반에 속하는 49개 기간에서 마지막 날의 평균 초과분은 5.1%의 둔화에 해당했습니다. 이것은 불확실성 구간도 검정도 없는 서술적 하위 집단 평균이며 확인 결과가 아닙니다. 프로토콜은 기간을 한데 모아 구한 추정치만 검정합니다. 탐색한 절반에서 같은 연도 구간의 수치는 0.8%였습니다. 개별 연도 구간의 추정치는 변동성이 큽니다. 확인 결과는 기간을 한데 모은 검정의 결과입니다. 여기서 제시한 연도 구간별 비교, 탐색에 사용한 절반의 데이터에서 한 비교, 마지막 12개 블록을 대상으로 한 비교는 모두 서술적이며 강건성 검정은 아닙니다.
- **F34** (major, segment 218): “대상 기간 가운데 짝수 번호 235개” blurs the distinction between periods that met the eligibility criteria and the 235 even-numbered periods actually tested.  
  Proposed fix: 우리는 2009년 12월 30일부터 2026년 11월 27일까지 분석 요건을 충족한 기간 중 짝수 번호가 붙은 235개 기간에서 두 가지 수단을 모두 대상으로 기간 경계를 직접 검정했습니다. 나머지 절반은 먼저 탐색했으며, 검정 기준은 미리 정했습니다.
- **F35** (major, segment 232): “의미가 있을 만큼 큰 크기(100%)” does not clearly tell a reader what 100% represents: the size an effect needed to reach to matter, not an observed percentage.  
  Proposed fix: 효과가 의미를 갖는 기준을 100%로 놓고, 각 결과가 그 기준에 얼마나 가까웠는지 데이터의 두 절반에 대해 각각 표시합니다
- **F36** (major, segment 277): “타임스탬프 이동량” in the heading and explanation can suggest an actual change to timestamps. The chart shows the average deviation of recorded times from expected times, not how much someone changed them.  
  Proposed fix: <b>연도 구간별 블록 기록 시각의 편차와 기준.</b> 각 막대는 검정한 절반에서 한 연도 구간에 속하는 기간들의 블록 기록 시각이 예상 시각에서 얼마나 벗어났는지를 평균한 값입니다.
- **F37** (critical, segment 314): “이 증명은 … 비트코인 블록 980,194에 기록되었습니다” says the OpenTimestamps proof itself was stored in the block. The English says the proof was attested in that block before the confirmation half was run.  
  Proposed fix: 확인에 사용한 절반의 데이터를 분석하기 전에 비트코인 블록 980,194에 이 증명을 뒷받침하는 기록이 남았습니다.
- **F38** (critical, segment 321): “블록 980,194에 기록됨” says the item itself was recorded in the block, rather than attested through the block.  
  Proposed fix: 완료(2026년 12월 14일, 블록 980,194를 통해 증빙됨)

## Minimal-diff review, 2027-01-01

Segments [296, 297] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 296 and 297 are faithful enough to publish as part of the labelled Korean translation.

None.
