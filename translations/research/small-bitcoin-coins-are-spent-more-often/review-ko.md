# Translation review: /ko/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6e6af69064b75377c01a1b53622303a98abf57ae71b219c1f3f184c4870e45c9`; 39726 tokens in, 10987 out; about $0.09.

## Verdict

Only after the fixes below. The Korean needs to clarify the denominator of the headline spending measure, the date boundary in the related-study question, and several disclosures about the data and its validation.

## Findings

- **F1** (critical, segment 12): “해당 기간의 기존 코인에 담긴 총량” can be read as a total pooled across 2023–25. The denominator is the BTC held in the same existing coins from which spending is measured, not a multi-year total.  
  Proposed fix: <b>비트코인 전체는 덜 지출됩니다:</b> 기존 코인에서 해마다 지출된 비트코인 양은 그 코인들에 담긴 전체 비트코인 양을 기준으로 2016–17년에는 거의 전량에 해당했지만, 2023–25년에는 약 삼분의 이로 줄었습니다.
- **F2** (critical, segment 40): The denominator changes in wording from “그 코인 전체의 가치,” which can mean market value, to “해당 기간의 기존 코인에 담긴 비트코인 총량,” which can suggest a pooled period total. Both ratios compare BTC spent with BTC held in the same existing coins.  
  Proposed fix: 비트코인 양으로 재면, 기존 코인에서 해마다 지출된 양은 그 코인들에 담긴 전체 비트코인 양을 기준으로 2016–17년에는 거의 전량(0.99배), 2023–25년에는 약 삼분의 이(0.63배)였습니다.
- **F3** (major, segment 64): “실제 가치 유통 속도” can be read as the velocity of the coins’ real value. “Actual” distinguishes the observed spending rate from the two modeled lines.  
  Proposed fix: 기존 코인의 가치 기준 지출 속도 실측치는 약 0.99(2016–17년)에서 0.63(2023–25년)으로 떨어짐.
- **F4** (major, segment 69): “실제 가치 유통 속도” can be read as the velocity of the coins’ real value rather than the observed value-based spending rate.  
  Proposed fix: 기존 코인의 가치 기준 지출 속도 실측치는 약 0.99(2016–17년)에서 0.63(2023–25년)으로 떨어짐.
- **F5** (major, segment 105): “로그 눈금 선” reads like a reference to gridlines. The English describes data lines plotted on a logarithmic scale.  
  Proposed fix: 로그 눈금을 사용한 선 그래프입니다. 2013–16년, 2017–21년, 2022–25년 각각에 대해 코인 나이대별로 보유한 비트코인 양 대비 연간 지출량의 비율을 보여 줍니다. 사 년에서 팔 년 된 코인의 연간 지출 비율은 2013–16년에 약 2%, 2022–25년에 22%였습니다.
- **F6** (major, segment 113): “로그 눈금 선” reads like a reference to gridlines. The English describes data lines plotted on a logarithmic scale.  
  Proposed fix: 로그 눈금을 사용한 선 그래프입니다. 2013–16년, 2017–21년, 2022–25년 각각에 대해 코인 나이대별로 보유한 비트코인 양 대비 연간 지출량의 비율을 보여 줍니다. 사 년에서 팔 년 된 코인의 연간 지출 비율은 2013–16년에 약 2%, 2022–25년에 22%였습니다.
- **F7** (major, segment 128): “눈가림 검정” suggests experimental blinding. The limitation here is specifically that the researchers had seen the main figures before setting the tests.  
  Proposed fix: <b>주요 수치를 미리 본 검정입니다.</b>
- **F8** (major, segment 159): “코인 보유량 대비 회전율” can be read as dividing an already calculated turnover rate by the stock. The stock of each size class is the denominator used to calculate its turnover rate.  
  Proposed fix: 그 연구는 코인 크기 구간마다 해당 구간의 코인 보유량을 분모로 삼아 회전율을 측정합니다.
- **F9** (critical, segment 163): “2022년 이후” can include 2022, whereas “after 2022” excludes it.  
  Proposed fix: 2022년이 끝난 뒤 가장 작은 크기 구간의 코인 회전율이 높아진 것은, 작은 코인이 나이로 예측되는 것보다 더 자주 지출되는 것과 같은 변화일까요?
- **F10** (major, segment 183): “2009년 로더 오류” can date the loader error to 2009. The year identifies the spends that the loader failed to deduct.  
  Proposed fix: 발행 후에 한 그 대조에서 2009년 지출분을 차감하지 않은 로더 오류가 발견되었습니다.
- **F11** (major, segment 215): “확인할 수 있었던 그 이전 마지막 블록” can be read as saying the immediately preceding block was verified. The cutoff is the latest block among the earlier blocks the authors could verify.  
  Proposed fix: 마지막 분기의 지출은 블록 979,718(12월 11일)까지 집계했습니다. 연율 환산에 쓰는 관측 기간은 이제 블록 979,718보다 앞선 블록 중 확인할 수 있었던 가장 늦은 블록의 시각인 12월 11일 01:44 UTC에 끝납니다.
- **F12** (critical, segment 228): “분기 소속을 확정할 수 없다” leaves unclear whether the limitation concerns a coin’s creation quarter or its inclusion in the stock at a quarter start. The English is referring to the latter.  
  Proposed fix: 스냅숏 점검만으로는 각 분기 시작 시점에 어떤 출력이 실제로 존재했는지 확인할 수 없다는 점
- **F13** (major, segment 230): “별도의 개수 결과” can read as a separate tally of outputs. It refers to a result about spending measured by output count, rather than by BTC value.  
  Proposed fix: 그리고 별도로 분석한 출력 개수 기준의 지출 결과입니다.
- **F14** (major, segment 249): “2009년 로더 오류” can suggest that the error occurred in 2009 rather than that it concerned spends made in 2009.  
  Proposed fix: 두 검토 모두 2009년 지출분을 차감하지 않은 로더 오류를 발견.
- **F15** (major, segment 293): “모든 출처에 데이터, 기간, 발견의 비교가 있습니다” reads as if the comparison appears in each cited source. The revision added the comparisons to this study page.  
  Proposed fix: 이제 이 페이지에서는 각 출처의 데이터, 연구 기간, 발견을 이 연구의 것과 비교합니다.
- **F16** (major, segment 305): “첫 번째 실행의 날짜 부여 방식” can mean how the date of the run itself was assigned. The alternative concerns how the first run dated output creation.  
  Proposed fix: 첫 번째 실행에서 출력의 생성 시점을 추정한 방식

## Could not verify

- In segment 100, the attachment of “more than all the bitcoin ever created” is ambiguous in English. The Korean applies it to each stock total against issuance to that date, the reading supported by the technical descriptions in segments 178, 228 and 289.
- The rendered charts and linked materials were not supplied, so the chart descriptions and links could be checked against the supplied text but not against their external contents.
