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
