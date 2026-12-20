# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6d2ea21c86ceb6652808a88c9fb4af16320951f18fa3a6f036a079e1395d01e1`; 40600 tokens in, 8042 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish annualized turnover from spending recorded through December 8, make clear which data were held out, and preserve the scope of the extreme-coin finding.

## Findings

- **F1** (critical, segment 13): The added explanation «연간 지출액이 평균 보유량의 약 열여덟 배» can be read as an observed full-year total. The figure is an annualized rate based on data through December 8. The heading also drops the explicit «so far».  
  Proposed fix: <b>아직 이전의 높은 수준으로 돌아가지 않았습니다:</b> 2026년 12월 8일까지 100 BTC 이상 코인의 보유량 대비 지출률은 연간으로 환산하면 18회였습니다. 이는 2023–25년(17회)과 비슷하고 2020–22년(74회)보다 훨씬 낮습니다.
- **F2** (critical, segment 79): «생성 직후» says the coins were spent immediately after creation. The English says they were spent quickly, not necessarily immediately.  
  Proposed fix: 초대형 코인이 생성된 지 얼마 지나지 않아 집중적으로 지출된 시기
- **F3** (critical, segment 125): The standalone alt text pairs «연간 지출액» with «2026년 12월 8일까지 18.0배» without making clear that 18.0 is an annual rate, not the ratio of spending actually recorded through December 8 to average holdings.  
  Proposed fix: 100 BTC 이상 비트코인 코인의 보유량 대비 연간 지출률을 선 끝의 점으로 나타낸 그래프입니다. 연간 지출액은 평균 보유량의 2014-19년 43.7배, 2020-22년 74.4배, 2023-25년 16.8배였습니다. 2026년 12월 8일까지의 자료를 연간으로 환산한 값은 18.0배입니다. 이 2026년 자료는 검정 때까지 따로 남겨 두었습니다.
- **F4** (critical, segment 128): The standalone alt text pairs «연간 지출액» with «2026년 12월 8일까지 18.0배» without making clear that 18.0 is an annual rate, not the ratio of spending actually recorded through December 8 to average holdings.  
  Proposed fix: 100 BTC 이상 비트코인 코인의 보유량 대비 연간 지출률을 선 끝의 점으로 나타낸 그래프입니다. 연간 지출액은 평균 보유량의 2014-19년 43.7배, 2020-22년 74.4배, 2023-25년 16.8배였습니다. 2026년 12월 8일까지의 자료를 연간으로 환산한 값은 18.0배입니다. 이 2026년 자료는 검정 때까지 따로 남겨 두었습니다.
- **F5** (major, segment 141): «사용되는 비트코인 금액» adds a restriction to amounts being used or spent. The English does not limit this possible effect of price changes to spending.  
  Proposed fix: 가격 변동으로 금액이 비트코인 단위로 정해 둔 다른 크기 구간에 속하게 되는 경우
- **F6** (critical, segment 153): «더 높다는 점을 확인했습니다» presents the ECB finding as a confirmation. The English reports what the ECB found without making that stronger claim.  
  Proposed fix: 지폐의 액면가가 높을수록 가치 저장 수단으로 보유될 가능성이 더 높다는 결과를 얻었습니다.
- **F7** (major, segment 175): «돈을 발견 하나씩 이해합니다» does not read as a grammatical sentence and can be misread as saying the project discovers money. «One finding at a time» describes how the project builds understanding.  
  Proposed fix: 연구에서 얻은 발견을 하나씩 살펴보며, 비트코인을 통해 돈을 이해합니다.
- **F8** (major, segment 182): In «제네시스 이후 누적 생성에서 지출을 뺀 것», only creation is explicitly cumulative. A reader could take the subtracted spending to be current-period spending rather than all spending since genesis.  
  Proposed fix: 각 구간의 스톡은 제네시스 이후 누적 생성량에서 같은 기간의 누적 지출량을 뺀 값입니다.
- **F9** (critical, segment 182): «2026년 12월 8일까지는 따로 남겨 둠» can make December 8 sound like the date the holdout ended. It is the last date covered by the held-out data.  
  Proposed fix: 2026년 12월 8일까지의 데이터는 따로 남겨 둠
- **F10** (critical, segment 184): The added gloss «초대형 코인을 빼면 회전이 절반 이상 줄어든다는 가설» leaves out which turnover and period the threshold applies to. It can be read as a claim about turnover across the whole study rather than the 100 BTC-or-more band in 2020–22.  
  Proposed fix: 초대형 코인의 영향에 관한 가설(10,000 BTC 이상 코인을 제외하면 2020–22년 100 BTC 이상 구간의 회전이 절반 이상 줄어든다는 가설)은 뒷받침되지 않음.
- **F11** (critical, segment 185): «2026년 12월 8일까지는 따로 남겨 둠» can make December 8 sound like the date the holdout ended. It is the last date covered by the held-out data.  
  Proposed fix: 2026년 12월 8일까지의 데이터는 따로 남겨 둠
- **F12** (major, segment 247): «누적 생성된 코인과 sats에서 지출된 것을 뺀 값» can be read as subtracting that day's spending from cumulative creation. The stock definition is cumulative on both sides.  
  Proposed fix: <b>스톡:</b> 각 구간의 UTC 날짜별로, 그날까지 누적 생성된 코인 수와 sats 금액에서 그날까지 누적 지출된 코인 수와 sats 금액을 각각 뺀 값.

## Could not verify

- Segment 241: «outside review» could mean an external review or a check outside the scope of review. «외부 검토» selects the first meaning. If the second is intended, use «검토 범위 밖».
