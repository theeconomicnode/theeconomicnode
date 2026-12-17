# Translation review: /ko/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7508d6c131ca0c2754e7c8dc6c38ae4dc1831beff226130fa205641bcbeb8455`; 37375 tokens in, 9376 out; about $0.08.

## Verdict

Only after the fixes below. The Korean broadly follows the English, but several passages could mislead readers about what the charts measure, which records enter the calculation, what was held out, or how strongly a finding is stated.

## Findings

- **F1** (major, segment 19): In “그것이 데이터를 열기 전에 적어 둔 우리의 예측이었고,” the nearest antecedent of “그것이” is “이 척도로는 그렇지 않습니다.” That can make the observed result sound like the prediction that failed. The failed prediction was that large coins would move less.  
  Proposed fix: 현금의 사례를 바탕으로 큰 코인은 잘 움직이지 않을 것이라고 데이터를 열기 전에 적어 두었습니다. 하지만 이 척도에서는 그 예측이 맞지 않았습니다. 코인이 클수록 더 자주 지출되었습니다.
- **F2** (major, segment 49): “사람이 아니라 코인을 셉니다” adds that the chart counts coins. It plots value turnover; “Coins, not people” identifies the subject of the analysis, not the unit plotted.  
  Proposed fix: 출처: The Economic Node. 분석 대상은 사람이 아니라 코인입니다. 한 소유자의 지갑 사이 이체도 포함됩니다.
- **F3** (major, segment 52): “가장 작은 기간의 약 6~11배” can read as a multiple of the shortest period. The 6-to-11-fold comparison is between the largest and smallest gaps across periods, not between the durations of the periods.  
  Proposed fix: 특정 달이 이 수치에 미칠 수 있는 영향을 감안해도, 기간별 격차의 최댓값은 최솟값의 약 6~11배입니다.
- **F4** (major, segment 74): “사람이 아니라 코인을 셉니다” makes the plotted statistic sound like a count of coins rather than value turnover. The English identifies what the analysis is about.  
  Proposed fix: 출처: The Economic Node. 분석 대상은 사람이 아니라 코인입니다. 한 소유자의 지갑 사이 이체도 포함됩니다.
- **F5** (major, segment 91): “사람이 아니라 코인을 셉니다” can make the percentage sound like a share of the number of coins. The chart shows a share of bitcoin spent and, separately, mean coin age.  
  Proposed fix: 출처: The Economic Node. 분석 대상은 사람이 아니라 코인입니다.
- **F6** (major, segment 118): “사람이 아니라 코인을 셉니다” makes the chart sound like a coin count. “Coins, not people” limits the analysis to coins; it does not redefine the turnover measure.  
  Proposed fix: 출처: The Economic Node. 분석 대상은 사람이 아니라 코인입니다. 한 소유자의 지갑 사이 이체도 포함됩니다.
- **F7** (major, segment 131): “사람이 아니라 코인을 셉니다” makes the chart sound like a count of large coins. The chart shows their annual turnover.  
  Proposed fix: 출처: The Economic Node. 분석 대상은 사람이 아니라 코인입니다.
- **F8** (major, segment 138): “비트코인의 코인 크기는 그렇게 정렬되지 않습니다” reads as a statement about how sizes are sorted. The English says that Bitcoin does not show the same pattern as cash.  
  Proposed fix: 비트코인에서는 코인 크기에 따라 현금에서와 같은 패턴이 나타나지 않습니다.
- **F9** (major, segment 140): “초대형 코인이 한때 몰렸습니다” suggests that very large coins accumulated or clustered. The English describes a burst of spending very large coins soon after their creation.  
  Proposed fix: 가장 큰 코인 구간이 가장 활발했던 시기에는 생성된 지 얼마 안 된 초대형 코인의 지출이 한때 집중됐습니다.
- **F10** (critical, segment 177): “만들어지고 지출된 출력” can restrict the tally to outputs that were both created and spent, rather than separate totals for creation and spending. In the formula, “그 기간 하루 끝 스톡의 합” also fails to make clear that the denominator sums the end-of-day stock for every day in the period.  
  Proposed fix: 두 번째 전체 스캔(블록 0~979,414)에서 각 크기 구간(b1 1,000–9,999 sats … b8 100 BTC 이상)별로 생성된 출력과 지출된 출력의 건수와 금액을 각각 일별로 집계했습니다. 각 구간의 스톡은 제네시스 이후의 누적 생성량에서 누적 지출량을 뺀 값입니다. 가치 회전 = 365.25 × 해당 기간에 지출된 sats ÷ 해당 기간의 일별 마감 스톡 합계.
- **F11** (critical, segment 180): “만들어지고 지출된 모든 출력” can mean only outputs satisfying both conditions. The stock reconstruction uses all output creations and all output spendings, so it also includes outputs created but not yet spent.  
  Proposed fix: 블록 0~979,414(2026년 12월 9일)에 기록된 모든 출력의 생성 및 지출 내역을 바탕으로 재구성한 스톡
- **F12** (critical, segment 183): “2026년의 모든 수치는 보지 않았습니다” can mean that not all 2026 figures were seen, leaving open that some were. The English says none of them had been seen before P009c.  
  Proposed fix: P009c 이전에 구간별 연간 회전(2014–2025년)은 살펴봤지만, 10,000 BTC 이상 코인을 제외한 회전은 살펴보지 않았으며 2026년 수치도 하나도 살펴보지 않았습니다.
- **F13** (major, segment 277): In “가치 가중 지출 시 평균 나이,” the placement of “가치 가중” makes it sound as if spending rather than the mean age is weighted. The method weights each spent coin’s age by its value.  
  Proposed fix: 척도: 크기 구간별로 지출 시점의 코인 나이(일)를 코인 금액으로 가중평균한 뒤, 이를 2014–2025년 전체를 합친 트랜잭션 종류 구성(입력이 하나인 단순 트랜잭션, 단순, 다중 입력, 일괄, 통합, 인스크립션, 기타)으로 표준화한 값.
- **F14** (major, segment 292): “각 크기의 스톡 대비 코인 크기별 회전” can read as turnover divided by stock. The English describes one normalization: spending relative to the stock of that size band.  
  Proposed fix: 우리가 검토한 연구 가운데, 비트코인의 역사 전체에 걸쳐 코인 크기 구간별로 보유량 대비 지출 빈도(회전)를 측정한 연구는 찾지 못했습니다.
- **F15** (critical, segment 293): “화폐 유통속도가 높다는 사실을 발견했습니다” presents the cited finding as an established fact about monetary velocity. The English reports a finding about the velocity of coins held by wealthier clustered agents.  
  Proposed fix: <a href="https://arxiv.org/abs/2201.13416">Campajola, D'Errico and Tessone</a>은 다른 네 개 블록체인에서 클러스터링으로 추정한 주체 가운데 보유 자산이 더 많은 주체의 코인 유통속도가 더 높다는 결과를 얻었습니다.
- **F16** (major, segment 316): “만들어지고 지출된 코인과 sats” sounds like the table reports only coins that were both created and spent. The English lists creation and spending as separate daily quantities, in both coin counts and sats.  
  Proposed fix: (생성량과 지출량 각각의 코인 수 및 sats 금액, 지출된 코인의 나이 합계, 2009-01-03~2026-12-09)
- **F17** (major, segment 352): “단서” reads as a clue in this list. The revision log says that no caveat about the findings or their interpretation changed.  
  Proposed fix: 아니요. 글의 표현만 바뀌었으며, 수치, 발견, 해석상 유의 사항, 차트는 바뀌지 않았습니다.

## Could not verify

- Whether the rendered chart shows a 2026 share and mean age for coins of 10,000 BTC or more. The English alt text in segments 80 and 85 gives both, while segment 236 says the page shows neither. The Korean follows the English in all three segments.
