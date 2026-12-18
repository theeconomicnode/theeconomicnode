# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f3d87368492208dce2353ed69df4160d4f7f70147fc584a3473615e8f262c375`; 28638 tokens in, 11121 out; about $0.08.

## Verdict

Only after the fixes below. The Korean sometimes changes what a result measures or how it should be read. In particular, it can make the transaction itself sound like the thing that changed, confuse the slope for the median fee rate with a median of slopes, and make an open question about miner behavior sound as if restriction had already been established.

## Findings

- **F1** (major, segment 2): The standalone description omits “Bitcoin” before “수수료율.” It also calls the two open questions “블록 포화와 풀 집중도의 영향,” without making clear that the question is whether they strengthen the reported response.  
  Proposed fix: 2016년부터 2024년까지 비트코인 수수료율은 블록 생성 속도가 느려질 때 오르고 빨라질 때 내렸으며, 수수료율이 낮은 쪽에서 변화가 가장 컸습니다. 블록 포화나 마이닝 풀 집중도가 이 반응을 더 강하게 만드는지는 아직 결론이 나지 않았습니다.
- **F2** (major, segment 5): “들어가는 값” can mean an input value. The question is about the price of getting a transaction included in a block.  
  Proposed fix: 공급되는 블록 공간이 줄면, 트랜잭션을 블록에 넣는 데 드는 가격은 어떻게 될까요?
- **F3** (critical, segment 8): “트랜잭션이 가장 크게 움직였습니다” makes the transactions themselves the thing that moved. The finding concerns the change in fee rates at the low end.  
  Proposed fix: <b>2016년부터 2024년까지 하루 블록 수가 10% 적었을 때 대표 수수료율은 약 36% 높았고, 수수료율이 가장 낮은 트랜잭션에서 수수료율 변화가 가장 컸습니다.</b>
- **F4** (major, segment 15): “2016–2024년 역사의 서로 다른 구간을 재표본추출” reads as resampling stretches of history itself, rather than blocks of historical data.  
  Proposed fix: 이 범위는 2016–2024년 데이터에서 서로 다른 구간을 재표본추출할 때 각 추정치가 얼마나 달라지는지를 보여 줍니다.
- **F5** (major, segment 19): In “트랜잭션을 고릅니다. 이것이 <b>수수료율</b>입니다,” “이것이” can point to the selection process rather than to the fee per unit of space.  
  Proposed fix: 각 블록에 담을 수 있는 양은 제한되어 있으며, 채굴자는 주로 사용한 공간 한 단위당 수수료를 가장 많이 내는 트랜잭션을 고릅니다. 이 단위 공간당 수수료가 <b>수수료율</b>입니다.
- **F6** (critical, segment 50): “비용이 가장 낮은 십분의 일” and “비용이 가장 높은 십분의 일” can be read as ranking by total cost. The tenths refer to each block’s space ranked by the fee rate paid for that space.  
  Proposed fix: 우리는 세 지점에서 반응을 측정했습니다. 수수료율이 낮은 쪽(각 블록에서 가장 낮은 수수료율로 사용된 공간 십분의 일에 해당하는 수수료율), 가운데, 수수료율이 높은 쪽(각 블록에서 가장 높은 수수료율로 사용된 공간 십분의 일에 해당하는 수수료율)입니다.
- **F7** (critical, segment 51): “싼 쪽과 비싼 쪽의 격차” can be read as the gap between fee levels. What held across the test variants was the difference in how strongly the two ends responded.  
  Proposed fix: 수수료율이 낮은 쪽과 높은 쪽의 반응 차이는 우리가 실시한 모든 검정 방식에서 유지되었습니다.
- **F8** (major, segment 71): The colon in “음영 구역: 더 꽉 찬 블록, 집중도 하한과 상한” makes the three estimates sound like labels for the shaded zone. The zone is a separate chart feature.  
  Proposed fix: 블록이 더 꽉 찬 경우와 집중도 하한·상한 시나리오의 추정치 및 95% 구간을 평소 수수료 반응에 대한 비율로 나타낸 점 그래프입니다. -25%~+25% 구간에는 음영을 표시했습니다. 어느 추정 구간도 해당 질문에 결론을 내리지 못합니다.
- **F9** (major, segment 77): The colon in “음영 구역: 더 꽉 찬 블록, 집중도 하한과 상한” makes the three estimates sound like labels for the shaded zone. The zone is a separate chart feature.  
  Proposed fix: 블록이 더 꽉 찬 경우와 집중도 하한·상한 시나리오의 추정치 및 95% 구간을 평소 수수료 반응에 대한 비율로 나타낸 점 그래프입니다. -25%~+25% 구간에는 음영을 표시했습니다. 어느 추정 구간도 해당 질문에 결론을 내리지 못합니다.
- **F10** (critical, segment 96): “어떤 채굴자가 … 제한했는지, 그리고 왜 제한했는지” can be read as asking which miner restricted space and why, presupposing that someone did. “공급 제한과 반대 방향” also obscures that the extra check pointed against the restriction hypothesis’s prediction.  
  Proposed fix: 집중도 검정은 결론이 나지 않았고, 시간의 흐름을 감안한 추가 점검은 블록 공간 공급 제한 가설의 예측과 반대 방향을 가리켰습니다. 따라서 아직 답이 나오지 않은 질문은 블록 공간 공급을 제한한 채굴자가 있었는지, 있었다면 그 이유가 무엇인지입니다.
- **F11** (major, segment 98): “시장의 낮은 쪽” does not say what is low and can be read as a lower level of activity or demand. The largest percentage increase occurred at the low-fee-rate end.  
  Proposed fix: 수수료율의 퍼센트 상승폭은 수수료율이 낮은 쪽에서 가장 컸습니다.
- **F12** (critical, segment 135): “블록 무게에 대해 계산함” does not clearly say that block weight is the basis used to calculate the fee-rate percentiles. It can be read as referring to percentiles of block weight itself.  
  Proposed fix: 블록 높이 979,892까지의 모든 블록에서 얻은 블록별 통계(getblockstats의 수수료율 백분위수—Bitcoin Core가 coinbase를 제외한 블록 가중치를 기준으로 계산—및 블록 가중치와 coinbase 태그)를 바탕으로 2,016개 블록으로 이루어진 완전한 난이도 기간을 구성합니다.
- **F13** (critical, segment 135): “H1 중앙값 기울기” can denote the median of several slopes. H1 is the slope for the median fee rate.  
  Proposed fix: H1 수수료율 중앙값의 기울기 -2.89(95%: -3.62~-1.82; 기준: 상한 &lt; −0.5): <b>뒷받침됨</b>.
- **F14** (critical, segment 135): “기술적 서술만 제공” can mean that only a technical account is provided. “Descriptive” limits the evidentiary role of the 2025–26 analysis; it does not characterize the prose as technical.  
  Proposed fix: 2025–26년(수수료 하한, 기술 통계로만 제시, 26쌍): 수수료율 중앙값의 기울기 +0.00.
- **F15** (critical, segment 140): “싼 쪽 빼기 비싼 쪽의 기울기 차이와 상대적 블록 포화의 구간” can make the cheap-minus-dear point estimate sound new, although it had already been seen. Both new items are intervals, and the second concerns the relative slope difference associated with fullness, not a range of fullness values.  
  Proposed fix: 이번 실행에서 새로 나온 것은 부트스트랩 구간, 고정된 블록 포화 구분 기준, 수수료율이 낮은 쪽과 높은 쪽의 기울기 차이에 대한 구간, 블록 포화에 따른 상대적 기울기 차이에 대한 구간, 그리고 민감도 분석입니다.
- **F16** (major, segment 143): “기준이 낮은 쪽” can suggest a lower decision threshold. The comparison is between percentage changes from different starting fee rates.  
  Proposed fix: 출발점인 수수료율이 더 낮은 쪽에서 변화율이 더 크더라도, sat/vB로 표시한 변화폭이나 총수수료의 변화폭이 반드시 더 큰 것은 아닙니다.
- **F17** (critical, segment 144): “중앙값 기울기에 대한 비율” can mean that the denominator is a median of slopes. The denominator is the slope for the median fee rate.  
  Proposed fix: H2와 H3은 수수료율 중앙값의 기울기에 대한 비율로 표시합니다.
- **F18** (critical, segment 146): “역사의 특정 구간(약 16주 블록)” and “블록 길이” can be read as referring to Bitcoin blocks. The roughly 16-week units are chunks of historical data used for bootstrap resampling, and the block-length variants vary those chunks.  
  Proposed fix: 구간은 추정치가 과거 데이터의 특정 구간(재표본추출에 쓰는 약 16주 길이의 묶음)에 얼마나 좌우되는지를 보여 줍니다. 적격한 모든 기간이 포함되어 있으므로 모집단 표본추출 구간이 아닙니다. 재표본추출은 같은 과거 데이터를 탐색한 뒤 모형과 기준을 고른 점도 바로잡지 않습니다. 2,000회의 재표본추출과 재표본추출 묶음의 길이 및 블록 포화 기준을 달리한 경우를 재현한 감사에서, 추정치가 정의되지 않거나 회귀 설계행렬의 랭크가 부족한 재표본은 발견되지 않았습니다. 따라서 프로토콜의 미정의 재표본에 관한 2.5% 규칙은 적용되지 않았고, 판정은 바뀌지 않았습니다.
- **F19** (critical, segment 150): “하루 블록 수의 로그 포인트당” does not make clear that -2.89 relates two changes between consecutive periods, rather than the fee rate to the level of daily block supply.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">F1</a> · 관찰 · <b>뒷받침됨</b></span><br>2016–2024년에는 가격 수익률을 통제했을 때, 연속된 난이도 기간 사이에서 하루 블록 수의 로그값이 한 포인트 증가할 때마다 블록별 수수료율 중앙값은 -2.89 로그 포인트 변했습니다(-3.62~-1.82).
- **F20** (critical, segment 152): “중앙값 기울기 대비” can be read as using the median of the slopes as the denominator, rather than the slope for the median fee rate.  
  Proposed fix: 더 꽉 찬 기간의 기울기에서 덜 찬 기간의 기울기를 뺀 값이 수수료율 중앙값의 기울기에서 차지하는 비율: -49%(-144%~+14%).
- **F21** (critical, segment 167): “두 시나리오가 모두 … 예측 방향을 뒷받침할 때” replaces a condition on two predefined classifications with a general statement about what the scenarios support. The overall label requires both scenarios to fall in the class for a response of material size in the predicted direction.  
  Proposed fix: 두 시나리오의 판정이 모두 ‘공간 제한 가설의 예측과 같은 방향이며 실질적 크기임’에 해당할 때만 전체를 "부합"으로 판정합니다.
- **F22** (critical, segment 172): “중앙값 기울기” leaves it unclear whether the interval is for a median of slopes or for the slope of the median fee rate. The English refers to the latter.  
  Proposed fix: 수수료율 중앙값의 기울기 -3.56~-2.22
- **F23** (critical, segment 175): “중앙값 기울기” can denote the median of the slopes obtained by dropping years. The range is for the slope of the median fee rate across those runs.  
  Proposed fix: 수수료율 중앙값의 기울기 -2.41~-3.11
- **F24** (critical, segment 179): “블록 가중치의 10번째, 50번째, 90번째 백분위” can be read as percentiles of a distribution of block weights. These are within-block fee-rate percentiles calculated using weight, with the coinbase excluded.  
  Proposed fix: <b>수수료율:</b> getblockstats 수수료율 백분위수(Bitcoin Core가 coinbase를 제외한 블록 가중치를 기준으로 계산한 10번째, 50번째, 90번째 수수료율 백분위수, 단위는 sat/vB).
- **F25** (critical, segment 181): “분석 기간 중앙값” does not specify the variable whose median sets the split and can be read as the midpoint of the analysis window. The threshold is the median of the full-block shares across the analysis window.  
  Proposed fix: 더 꽉 찬 기간과 덜 찬 기간은 분석 기간에 속하는 난이도 기간별 꽉 찬 블록 비율의 중앙값(0.095)을 기준으로 구분합니다.
- **F26** (critical, segment 182): “공동 지배 아래의 풀” can imply pools jointly controlled by several parties. The limitation is that separate pool labels can belong to multiple pools controlled by the same actor.  
  Proposed fix: 어느 시나리오도 잘못 표기된 태그나 동일한 주체가 지배하는 여러 풀을 고려하지 않습니다.
- **F27** (critical, segment 185): “우리의 중앙값 기울기 2.9” can be read as a median of slopes. The comparison with Buterin uses the estimated slope for the median fee rate.  
  Proposed fix: 수수료율 중앙값을 대상으로 추정한 우리의 기울기 2.9(탄력성 약 0.35에 해당)는 그 범위보다 가파릅니다.
- **F28** (major, segment 185): “캐나다 은행” can be read as an unspecified Canadian bank rather than the named central bank. “일일 수수료율을 … 채택에 대해 추정” also obscures the role of congestion, price and SegWit adoption in the cited analysis.  
  Proposed fix: <a href="https://www.bankofcanada.ca/2022/01/staff-working-paper-2022-2/">Brown, Chiu and Koeppl (Bank of Canada, 2022)</a>은 혼잡도, 가격, SegWit 채택을 설명 변수로 사용해 2016–2021년의 일일 수수료율을 추정했으며, 유효 블록 크기가 1% 클 때 수수료가 약 7.7% 낮다는 결과를 얻었습니다.
- **F29** (major, segment 211): “이를 사용하는 모든 연구와 함께 … 실려 있습니다” can make it sound as though the studies themselves are reproduced on the measures page. The page lists the definitions and the studies that use each one.  
  Proposed fix: 공통으로 사용하는 정의입니다. <a href="/methods/measures/">지표 페이지</a>에는 각 정의와 그 정의를 사용하는 모든 연구의 목록이 실려 있습니다.

## Could not verify

- The rendered charts and linked materials were not supplied, so I could check the translated labels, descriptions and link targets as written, but not their correspondence to the live visuals or linked contents.
