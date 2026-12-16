# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `40286f42e78084a5c3795e3a25a1ccbf6a1a820b257808f08a2f8460852d508e`; 25751 tokens in, 14008 out; about $0.10.

## Verdict

Only after the fixes below. The Korean sometimes describes blocks as arriving late rather than being produced at a lower rate, and several passages change the strength of the evidence or misstate what a statistic measures. The causal wording in the conclusion and the description of the 2025–26 results are particularly important to correct before publication.

## Findings

- **F1** (major, segment 1): “블록이 늦게 오면” can mean that individual blocks arrive late. The title is about a lower rate of block production.  
  Proposed fix: 비트코인 블록 생성 속도가 느려지면 수수료가 오릅니다
- **F2** (major, segment 2): “늦게 올 때 … 빨리 올 때” describes lateness or promptness rather than a change in block production rate. “블록 포화와 풀 집중도의 영향” also leaves unclear what effect is unresolved: whether these factors change the fee-rate response.  
  Proposed fix: 2016~2024년 비트코인 수수료율은 블록 생성 속도가 느려질 때 오르고 빨라질 때 내렸으며, 수수료율이 낮은 쪽에서 변화가 가장 컸습니다. 블록이 찬 정도와 마이닝 풀 집중도에 따라 이 반응이 달라지는지는 아직 결론이 나지 않았습니다.
- **F3** (major, segment 4): “블록이 늦게 오면” can describe late arrivals rather than a lower block production rate.  
  Proposed fix: 비트코인 블록 생성 속도가 느려지면 수수료가 오릅니다
- **F4** (major, segment 7): “평소보다 늦게 올 때 … 빨리 올 때” can be read as blocks arriving later or earlier than expected. The comparison is between rates of block production.  
  Proposed fix: <b>2016년부터 2024년까지 비트코인 수수료율은 블록 생성 속도가 평소보다 느릴 때 오르고 빠를 때 내렸으며, 수수료율이 가장 낮은 트랜잭션에서 변화가 가장 컸습니다.</b>
- **F5** (critical, segment 10): “블록이 10% 늦게 왔을 때” can mean that blocks took 10% longer to arrive, which is not the same as the 10% drop in blocks per day specified in the parenthesis.  
  Proposed fix: 블록 생성 속도가 10% 낮았을 때(하루 블록 수가 10% 적었을 때)
- **F6** (major, segment 11): “트랜잭션이 가장 크게 움직였다” makes the transactions themselves sound as though they moved. The percentages describe changes in fee rates.  
  Proposed fix: <b>수수료율이 가장 낮은 트랜잭션에서 변화가 가장 컸습니다:</b> 시장의 낮은 쪽에서는 수수료율이 약 79% 높았고(<dfn>95% 구간</dfn>: 46%~104%), 높은 쪽에서는 약 16% 높았습니다(<dfn>95% 구간</dfn>: 8%~24%).
- **F7** (major, segment 26): “의도보다 빨리 왔고” obscures the benchmark. The points above or below the line represent periods with a production rate above or below the protocol target.  
  Proposed fix: 점선 위에서는 블록 생성 속도가 목표보다 빨랐고, 점선 아래에서는 목표보다 느렸습니다.
- **F8** (major, segment 27): “블록과 수수료율을 셉니다” says the study counts fee rates. The source line identifies what the statistics describe, not how the rates are calculated.  
  Proposed fix: 이 통계는 사람이 아니라 블록과 수수료율에 관한 것입니다.
- **F9** (major, segment 28): “블록이 늦게 오면” can mean that individual blocks arrive late rather than that the rate of block production falls.  
  Proposed fix: 블록 생성 속도가 느려지면 수수료가 오릅니다
- **F10** (critical, segment 30): “블록이 10% 늦게 왔을 때” can refer to a 10% increase in waiting time. The 10% refers to a decrease in blocks per day.  
  Proposed fix: 2016년부터 2024년까지 하루 블록 수가 10% 적었을 때, 대표 수수료율(중앙값)은 약 36% 높았고 범위는 21%~46%였습니다.
- **F11** (major, segment 33): “블록이 빨리 오면 … 늦게 오면” reads as a general condition about arrival times. The chart describes observed changes between consecutive periods.  
  Proposed fix: 2016년부터 2024년까지 연속된 난이도 기간 241쌍의 산점도입니다. 앞 기간보다 하루 블록 수가 늘었을 때는 수수료율 중앙값이 내렸고, 줄었을 때는 올랐습니다.
- **F12** (major, segment 35): “블록이 느림” drops the comparison and can sound like an absolute label about the speed of individual blocks.  
  Proposed fix: 블록 생성 속도 감소
- **F13** (major, segment 36): “블록이 빠름” drops the comparison and can sound like an absolute label about the speed of individual blocks.  
  Proposed fix: 블록 생성 속도 증가
- **F14** (major, segment 38): “적합한 관계” means a suitable relationship, not a relationship estimated by fitting a model.  
  Proposed fix: 주황색 선: 모형으로 추정한 관계. 그래프 범위를 벗어난 3쌍은 가장자리에 표시했습니다.
- **F15** (major, segment 39): “블록이 빨리 오면 … 늦게 오면” reads as a general condition about arrival times instead of an observation about changes between consecutive periods.  
  Proposed fix: 2016년부터 2024년까지 연속된 난이도 기간 241쌍의 산점도입니다. 앞 기간보다 하루 블록 수가 늘었을 때는 수수료율 중앙값이 내렸고, 줄었을 때는 올랐습니다.
- **F16** (major, segment 41): “블록이 느림” describes an absolute state rather than a lower rate of block production.  
  Proposed fix: 블록 생성 속도 감소
- **F17** (major, segment 42): “블록이 빠름” describes an absolute state rather than a higher rate of block production.  
  Proposed fix: 블록 생성 속도 증가
- **F18** (major, segment 44): “적합한 관계” means a suitable relationship, not a relationship estimated by fitting a model.  
  Proposed fix: 주황색 선: 모형으로 추정한 관계. 그래프 범위를 벗어난 3쌍은 가장자리에 표시했습니다.
- **F19** (major, segment 45): “블록이 느릴수록 수수료가 높았다” can read as an unqualified monotonic claim rather than the overall association shown by the scatter. “적합한 관계” does not clearly identify a model fit.  
  Proposed fix: 점들은 대체로 왼쪽 위에서 오른쪽 아래로 분포합니다. 블록 생성 속도가 낮을 때 수수료가 높은 경향이 있었다는 뜻입니다. 선은 비트코인 가격을 고려한 모형으로 추정한 관계를 나타냅니다.
- **F20** (major, segment 46): “블록과 수수료율을 셉니다” says the study counts fee rates. The source line identifies what the statistics describe.  
  Proposed fix: 이 통계는 사람이 아니라 블록과 수수료율에 관한 것입니다.
- **F21** (major, segment 48): “트랜잭션이 가장 크게 움직였다” attributes the movement to transactions rather than their fee rates.  
  Proposed fix: 수수료율이 가장 낮은 트랜잭션에서 변화가 가장 컸습니다
- **F22** (major, segment 49): “블록 공간 중 가장 싼 십분의 일이 낸 수수료율” makes the space sound like the payer and obscures that the tenths are defined by shares of block space, not by counts of transactions.  
  Proposed fix: 우리는 세 지점에서 반응을 측정했습니다. 낮은 쪽은 각 블록의 공간 중 비용이 가장 낮은 십분의 일에 대해 지불된 수수료율이고, 높은 쪽은 비용이 가장 높은 십분의 일에 대해 지불된 수수료율입니다. 그 사이의 가운데 지점도 측정했습니다.
- **F23** (critical, segment 50): “블록이 10% 늦게 올 때” can mean a 10% longer wait. The estimate is for 10% fewer blocks per day.  
  Proposed fix: 하루 블록 수가 10% 적었을 때
- **F24** (critical, segment 50): “검정을 어떤 방식으로 돌려도” implies the gap holds no matter how the test is run. The English limits the claim to the versions the researchers actually ran.  
  Proposed fix: 싼 쪽과 비싼 쪽의 격차는 실제로 실시한 모든 검정 방식에서 유지되었습니다.
- **F25** (critical, segment 61): “블록이 1% 빨리 올 때” can refer to a 1% shorter wait. The estimate is for a 1% increase in blocks per day.  
  Proposed fix: <b>읽는 법:</b> 각 점은 하루 블록 수가 1% 늘 때 수수료율이 얼마나 바뀌는지에 대한 추정치이며, 그 범위도 함께 표시했습니다.
- **F26** (major, segment 62): “블록과 수수료율을 셉니다” incorrectly describes the fee rates as counts.  
  Proposed fix: 이 통계는 사람이 아니라 블록과 수수료율에 관한 것입니다.
- **F27** (major, segment 65): “같은 역사에 비추어 확인” is an opaque rendering of the disclosure that the final rules were applied to the same, already explored data.  
  Proposed fix: 최종 검정 규칙을 정하기 전에 이미 같은 기간의 데이터를 탐색했습니다. 최종 검정에서는 그 규칙을 이미 탐색한 데이터에 적용했습니다. 이전에 보지 않은 데이터로 실시한 독립 검정은 아니었습니다. 실제로 표본 밖에서 하는 첫 점검에는 2027년 데이터를 사용합니다.
- **F28** (critical, segment 66): “정의를 조금만 바꿔도 방향이 뒤집히므로” generalizes from one slightly different definition to minor changes in the definition generally.  
  Proposed fix: "꽉 찬" 블록에 대해 조금 다른 정의를 적용한 경우에는 추정치의 방향이 뒤집혔으므로
- **F29** (critical, segment 67): “반응은 오히려 더 약했습니다” turns the qualified direction of the estimates (“if anything”) into a categorical finding.  
  Proposed fix: 두 방식 모두에서 추정치는 공간 제한 가설이 예측한 방향과 반대였습니다. 추정치의 방향만 보면 채굴이 더 집중된 경우에 반응이 오히려 더 약한 쪽이었습니다.
- **F30** (critical, segment 67): “해마다 높아졌습니다” says concentration increased every year. The source describes an increase over the years, not an uninterrupted annual increase.  
  Proposed fix: 집중도는 2023–24년의 낮은 수수료 같은 다른 변화와 함께 여러 해에 걸쳐 높아졌습니다.
- **F31** (critical, segment 82): “높게 잡은 값은 완전히 … 낮게 잡은 값은 영을 가로지르므로” attributes the positions relative to zero to the values themselves. It is their uncertainty intervals that lie wholly to one side or cross zero.  
  Proposed fix: 집중도의 경우 미리 정한 규칙에 따라 두 측정 방식의 결과가 일치해야 했습니다. 집중도를 높게 잡는 방식의 추정 구간은 전부 영의 오른쪽에 있습니다(반응이 더 약하다는 뜻으로, 공간 제한 가설의 예측과 반대입니다). 하지만 집중도를 낮게 잡는 방식의 추정 구간은 영을 가로지르므로 이 질문도 아직 결론이 나지 않았습니다.
- **F32** (major, segment 83): “블록과 수수료율을 셉니다” incorrectly describes the fee rates as counts.  
  Proposed fix: 이 통계는 사람이 아니라 블록과 수수료율에 관한 것입니다.
- **F33** (critical, segment 84): “풀이 결코 공간을 내놓지 않는 일이 없다는 것을 보여 줄 수도 없으며” can be parsed as saying the study cannot rule out pools that never make space available. The limitation is that the study cannot establish that pools never withhold space.  
  Proposed fix: 이 결과로는 마이닝 풀이 블록 공간 공급을 일부러 줄이는 일이 전혀 없다고 할 수 없습니다. 개별 풀이 그렇게 하더라도 그 행동이 이 집계에 반드시 드러나는 것은 아닙니다.
- **F34** (critical, segment 86): “가격이 이 하한에 묶여 있으니” presents the floor as the reason for the flat response, which the source explicitly says the analysis does not establish. “별도의 기술” can also be read as a separate technique rather than a descriptive account.  
  Proposed fix: 가격이 이 하한에 머물렀던 이 기간에는 수수료 중앙값이 블록 생성 속도에 뚜렷하게 반응하지 않았습니다(기간 26쌍, 1% 변화당 약 0%의 반응). 추정치는 불확실하며(대략 −1~+1), 26쌍 중 24쌍은 2025년에 해당합니다. 이 결과는 수수료가 반응할 수 없었다거나 하한 때문에 반응이 거의 없었다는 뜻이 아닙니다. 이 두 해의 결과는 별도로 기술하며 어느 쪽의 증거로도 사용하지 않습니다.
- **F35** (major, segment 91): “가격이 크게 출렁이는” adds a requirement that the price swing be large. The source gives activity surging during a price swing as an example without qualifying the size of the swing.  
  Proposed fix: 가격이 변동할 때 활동이 급증하는 경우처럼 채굴과 수요를 함께 움직이는 요인이 둘 사이의 연관성을 만들어 낼 수도 있습니다.
- **F36** (major, segment 92): “결과는 제한과 반대 방향” makes the comparison with restriction itself rather than with the direction predicted by the restriction hypothesis.  
  Proposed fix: 집중도 검정은 결론이 나지 않았습니다. 시간의 흐름을 고려한 민감도 점검에서는 공간 제한 가설이 예측한 방향과 반대되는 결과가 나왔습니다.
- **F37** (critical, segment 94): “블록이 조금 느려지자 수수료율이 크게 올랐고” implies that a slowdown triggered the rise. “Went with” reports an association without establishing why it occurred.  
  Proposed fix: 블록 생성 속도가 다소 낮아졌을 때 수수료율이 크게 오르는 양상이 함께 나타났고, 수수료율 상승률은 시장의 낮은 쪽에서 가장 컸습니다.
- **F38** (major, segment 97): “공간을 내놓지 않을 수 있다” can sound like a possibility that miners offer no space, rather than a claim that they can restrict supply to raise fees. “용량 제한의 운영상 예측” makes the testable implication sound like an operational forecast.  
  Proposed fix: Use “채굴자는 블록 공간 공급을 제한해 수수료를 높일 수 있다고 주장합니다” for the cited claim, and “용량 제한 가설에서 도출한 검정 가능한 예측 하나(풀 집중도가 높을수록 반응이 더 강하다는 예측)” for what the study tested.
- **F39** (major, segment 100): “수수료 하한이 작동할 때” can mean whenever the floor is in force. “Binds” means the floor is actually constraining prevailing fees.  
  Proposed fix: 수수료가 하한에 묶여 있을 때 블록 공간은 얼마나 쓰이지 않고 남으며, 누가 하한보다 높은 수수료를 낼까요?
- **F40** (major, segment 103): “더 많이 낼 각오를 하세요” tells readers to brace themselves and adds an emotive directive. The English states an expectation about fees.  
  Proposed fix: 블록 생성 속도가 느린 상태가 이어질 때 비트코인을 보내면, 특히 평소에 최소 수수료를 낸다면, 수수료를 더 많이 낼 것으로 예상할 수 있습니다.
- **F41** (critical, segment 131): “Δlog 수수료” makes the dependent variable look like the log change in a fee amount. The preceding definition makes it the log change in the specified fee-rate measure.  
  Proposed fix: 연속된 기간에 대해 Δlog 수수료율<sub>q</sub> = a + b·Δlog(블록/일) + c·(BTC 가격 로그 수익률)을 OLS로 추정했습니다(2016–2024년, 241쌍).
- **F42** (major, segment 131): “블록당 8쌍” can be mistaken for 8 pairs per Bitcoin block in a paragraph that also describes on-chain blocks. It refers to the length of a resampling block.  
  Proposed fix: 구간은 순환 이동 블록 부트스트랩으로 산출했습니다(재표본추출용 블록 하나당 8쌍, 재표본추출 2,000회, 백분위수 방식).
- **F43** (critical, segment 131): “기술적” means technical; it does not label the 2025–26 result as descriptive rather than confirmatory.  
  Proposed fix: 2025–26년(수수료 하한, 기술적 서술만 제공, 26쌍): 수수료율 중앙값의 기울기 +0.00.
- **F44** (critical, segment 133): “싼 쪽 결과(H1b)로 한정한 관계” can imply that the supported relationship is confined to the cheap end. H1b qualifies the general relationship by identifying where the response is stronger.  
  Proposed fix: 미리 정한 해석 규칙(H3가 미해결이면 결론의 범위를 관계와 블록이 찬 정도로 좁히고, H2와 H1b의 결과를 반영함)에 따라, H2가 뒷받침되지 않았으므로 블록이 찬 정도에 관한 문장은 뺍니다. 결론은 블록 공급과 수수료율의 관계이며, 사전에 지정한 H1b가 뒷받침되었으므로 수수료율이 낮은 쪽에서 반응이 더 강하다는 점을 덧붙입니다.
- **F45** (major, segment 133): “동결된 동일 역사 분석 하나” does not clearly communicate that this was one frozen analysis of the same data used during exploration.  
  Proposed fix: 탐색에 사용한 것과 같은 데이터를 대상으로 동결된 분석(P020)을 한 차례 실행했습니다. 블라인드 검정도, 따로 남겨 둔 데이터로 하는 확인도 아닙니다.
- **F46** (critical, segment 134): “2025–26년은 기술적” can be read as calling those years or their analysis technical. The label limits their role to description, outside the test window.  
  Proposed fix: 검정 기간은 2016–2024년이며, 2025–26년 결과는 별도로 기술만 함
- **F47** (critical, segment 136): “2027년의 어떤 기간을 검토하기 전에” can mean before examining some period. The commitment applies before any 2027 period is examined.  
  Proposed fix: 2027년 데이터에서 단 한 기간도 검토하기 전에, 단일 연도용 실행 스크립트와 최소 적격 표본 요건, 해석 규칙에 버전을 부여하고 테스트한 뒤 타임스탬프를 찍을 예정입니다.
- **F48** (critical, segment 139): “큰 변화를 뜻하지는 않습니다” can be read as saying the absolute change is not larger. The limitation is that a larger percentage does not necessarily mean a larger absolute change.  
  Proposed fix: 기준이 낮은 쪽에서 변화율이 더 크더라도, sat/vB 단위로 본 변화나 총수수료의 변화가 반드시 더 큰 것은 아닙니다.
- **F49** (major, segment 139): “확정 블록에서 빠지면” can sound as though transactions are removed from already confirmed blocks. The selection mechanism is that low-fee transactions are not included in the first place.  
  Proposed fix: 아무도 입찰가를 바꾸지 않아도 수수료가 낮은 트랜잭션이 블록에 포함되지 않으면 그 블록의 p10이 오를 수 있으므로, 입찰과 선별은 모두 가능한 메커니즘입니다.
- **F50** (major, segment 141): “확정된 수수료율” says or suggests that the fee rates themselves are confirmed. The source refers to the mix of fee rates among transactions included in confirmed blocks.  
  Proposed fix: 확정된 트랜잭션의 수수료율 구성이나 블록 하나에 담기는 양을 바꿀 수 있으며
- **F51** (major, segment 142): “계수 부족인 추출” can mean draws with too few coefficients, rather than resamples in which the regression design matrix lacks full rank.  
  Proposed fix: 2,000회의 재표본추출과 블록 길이 및 블록이 찬 정도의 기준을 바꾼 경우를 재현한 감사에서, 추정치가 정의되지 않거나 회귀 설계행렬의 랭크가 부족한 재표본은 발견되지 않았습니다.
- **F52** (critical, segment 160): “꽉 찬 블록 비율 중앙값(≥ 3,998,000 WU)” attaches a weight threshold to a median proportion. The weight cutoff defines a full block; the median share of such blocks is the separate cutoff used to split periods.  
  Proposed fix: H2: 기울기(더 꽉 찬 기간) − 기울기(덜 찬 기간)를 |수수료율 중앙값의 기울기|로 나눈 값입니다. 가중치가 ≥ 3,998,000 WU인 블록을 꽉 찬 것으로 보고, 분석 기간 내 꽉 찬 블록 비율의 중앙값을 기준으로 두 집단을 나눕니다. 상한이 ≤ −25%이면 뒷받침됨으로 판정합니다. 다른 판정 범주는 프로토콜을 참고하십시오.
- **F53** (critical, segment 163): “둘 다 반대이거나 실질적 상호작용이 없을 때” leaves the second condition outside the scope of “둘 다” on a natural reading. The rule bases the overall decision on the classifications for both concentration scenarios.  
  Proposed fix: 두 시나리오가 모두 실질적인 크기로 공간 제한 가설의 예측 방향을 뒷받침할 때만 전체를 "부합"으로 판정합니다. 두 시나리오 모두에서 "예측과 반대" 또는 "실질적 상호작용 없음"에 해당하는 판정이 나올 때만 전체를 "뒷받침되지 않음"으로 판정합니다. 그 밖에는 미해결입니다.
- **F54** (critical, segment 168): “절대값” means mathematical absolute value, which cannot have the negative values shown. Here “absolute” distinguishes the unscaled slope difference from the difference expressed as a share of the slope.  
  Proposed fix: 블록이 찬 정도에 따른 기울기 차이 -2.82~0.01(비율로 환산하지 않은 차이)
- **F55** (critical, segment 171): “블록 포화 비율 -29%~-68%” makes the numbers look like shares of full blocks. They are the H2 slope differences expressed relative to the magnitude of the median fee-rate slope.  
  Proposed fix: 블록이 찬 정도에 따른 기울기 차이의 |수수료율 중앙값의 기울기| 대비 비율 -29%~-68%
- **F56** (critical, segment 172): “기술적” labels these results as technical rather than descriptive, losing the restriction on how they are used.  
  Proposed fix: <b>2025–26년(수수료 하한, 결과는 별도로 기술만 함):</b>
- **F57** (critical, segment 175): “블록 무게의 10번째, 50번째, 90번째 백분위수” can be read as percentiles of a distribution of whole-block weights. The percentiles are fee rates within each block, using transaction weight and excluding coinbase.  
  Proposed fix: <b>수수료율:</b> getblockstats 수수료율 백분위수(Bitcoin Core에서 coinbase를 제외한 블록 내 트랜잭션 가중치를 기준으로 산출한 수수료율의 10번째, 50번째, 90번째 백분위수, sat/vB).
- **F58** (critical, segment 178): “수수료 결과를 보기 전에 커밋한” says the list was committed before the results were viewed. The English says it was committed before any fee result existed.  
  Proposed fix: 풀이 직접 적어 넣는 coinbase 태그를, 수수료 관련 결과가 하나라도 나오기 전에 커밋한 풀 목록과 대조합니다.
- **F59** (major, segment 179): “하루 사용 블록 무게” obscures what is excluded from interpretation: the weight actually used per day as a proposed measure of supply.  
  Proposed fix: <b>해석에서 제외:</b> 하루 동안 실제로 사용된 블록 가중치를 공급 지표로 삼는 방법(이 지표는 수요에 좌우되므로 공급을 판단하는 데 유용하지 않습니다). 이 방법은 탐색 과정에서 기록했습니다.
- **F60** (major, segment 181): “공급과 수수료의 반응이 집중도와 함께 강해진다” can mean that both supply and fees respond more strongly. The prediction is specifically that fees respond more strongly to changes in supply as concentration rises.  
  Proposed fix: 우리는 그 메커니즘에서 나오는 예측 하나, 즉 풀 집중도가 높을수록 블록 공급 변화에 대한 수수료의 반응이 더 강해진다는 예측을 검정했으며, 그 검정은 결론이 나지 않았습니다.
- **F61** (major, segment 181): “캐나다 은행” does not clearly identify Bank of Canada and can be read as a generic Canadian bank. Preserve the institution's name as given in the citation.  
  Proposed fix: <a href="https://www.bankofcanada.ca/2022/01/staff-working-paper-2022-2/">Brown, Chiu and Koeppl (Bank of Canada, 2022)</a>
- **F62** (major, segment 182): “공간을 내놓지 않을 수 있다” can sound like a possibility that miners offer no space rather than a claim about their ability to restrict supply to raise fees. “운영상 예측” makes the testable implication sound like an operational forecast.  
  Proposed fix: Use “채굴자는 블록 공간 공급을 제한해 수수료를 높일 수 있다고 주장합니다” for the cited claim, and “용량 제한 가설에서 도출한 검정 가능한 예측 하나(풀 집중도가 높을수록 반응이 더 강하다는 예측)” for what the study tested.
- **F63** (major, segment 209): “블록들의 중앙값” can sound like the median of the blocks themselves. The measure takes the median of the block-level fee-rate percentile values.  
  Proposed fix: <a href="/methods/measures/#period-fee-rate-percentile">기간 수수료율 백분위수(블록별 백분위수 값의 중앙값)</a> <span class="muted">(버전 1)</span>

## Could not verify

- The rendered charts and linked materials were not supplied, so their contents could not be checked against the translated captions and descriptions.
- The destination page for segment 120 was not supplied, so I could not verify whether its link text is a formal page title subject to the glossary’s bilingual citation rule or merely a description.
- Segment 163 does not explicitly say whether one “opposite” classification and one “no material interaction” classification suffice for the overall “not supported” result. The protocol would settle that mixed case.
