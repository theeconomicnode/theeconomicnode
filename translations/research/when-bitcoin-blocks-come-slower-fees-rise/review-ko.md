# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d2657dfd06e6b0aef098f6d0a5fd0f44ace7a1738e231f7d9e7d84cb020243b1`; 42716 tokens in, 13806 out; about $0.11.

## Verdict

Only after the fixes below. The Korean translation sometimes obscures what was measured—how often blocks were produced and what transactions offered per unit of space—and sometimes makes tentative explanations or unresolved results sound firmer than the English.

## Findings

- **F1** (major, segment 1): “비트코인 블록이 느리게 나올 때” drops the opening statement that Bitcoin sometimes ran slow and introduces “블록” without explaining it in the standalone title.  
  Proposed fix: 비트코인의 트랜잭션 묶음이 뜸하게 나올 때가 있었습니다. 그럴 때 수수료도 올랐을까요?
- **F2** (critical, segment 2): “블록이 느릴 때” drops the explanation that blocks are batches of transactions; “가장 싼 공간에서 가장 컸습니다” leaves unstated what was greatest; and “블록이 꽉 찬 정도와 큰 채굴자의 영향은 확정되지 않았습니다” blurs the unresolved question of whether either factor mattered.  
  Proposed fix: 2016–2024년 비트코인에서는 트랜잭션 묶음인 블록이 더 뜸하게 나오면 공간 한 단위당 수수료가 올랐고, 더 자주 나오면 내렸습니다. 변화 폭은 수수료가 가장 낮은 블록 공간에서 가장 컸습니다. 블록이 꽉 찬 정도나 대형 채굴자의 비중이 그 변화에 영향을 주었는지는 확정되지 않았습니다.
- **F3** (major, segment 4): “비트코인 블록이 느리게 나올 때” replaces the two-part headline with a single question and drops the statement that Bitcoin sometimes ran slow.  
  Proposed fix: 비트코인의 트랜잭션 묶음이 뜸하게 나올 때가 있었습니다. 그럴 때 수수료도 올랐을까요?
- **F4** (major, segment 7): “들어가기 위한 시세” leaves a reader to guess what gets into a block and what sets the price. The English is asking about the going rate for getting a transaction included.  
  Proposed fix: 그래서 간단한 질문을 던졌습니다. 블록이 더 뜸하게 나왔을 때, 트랜잭션을 블록에 넣는 데 드는 공간 한 단위당 수수료는 어떻게 달라졌을까요?
- **F5** (major, segment 10): “블록이 느릴수록” can suggest that individual blocks were slow. The finding compares two-week periods in which blocks came at different rates.  
  Proposed fix: <b>2016년부터 2024년까지 두 주 단위로 비교한 결과, 비트코인 블록이 더 뜸하게 나온 기간에는 수수료가 더 높았고, 가장 낮은 수수료가 가장 크게 올랐습니다.</b>
- **F6** (critical, segment 14): “가장 싼 십분의 일 공간은 약 79% … 더 높았습니다” makes the space itself the quantity that was higher. The percentages describe fee rates.  
  Proposed fix: <b>가장 싼 쪽의 수수료가 가장 많이 올랐습니다.</b> 블록 공간의 가장 싼 십분의 일에서는 수수료율이 약 79% 더 높았고, 가장 비싼 쪽에서는 16% 더 높았습니다. 각 <a href="#evidence">구간</a>의 하한도 영보다 높습니다.
- **F7** (major, segment 16): “공간을 줄였을 수도 있습니다” can mean miners made blocks smaller. The hypothesis is that miners might have withheld some available space.  
  Proposed fix: 비트코인의 트랜잭션 묶음인 블록을 추가하는 채굴자가 수수료를 올리려고 쓸 수 있는 블록 공간의 일부를 내주지 않았을 수도 있습니다.
- **F8** (major, segment 23): In the standalone chart title, “비트코인이 10% 느리게 돌아갔을 때” can read as a 10% slowdown in the network or in transaction processing. The comparison is based on 10% fewer blocks per day.  
  Proposed fix: 비트코인의 하루 블록 수가 10% 적었던 기간에는 중간 수준의 수수료가 약 36% 더 높았습니다
- **F9** (major, segment 24): “평소 수수료” suggests a customary charge, rather than the typical fee measured in each period.  
  Proposed fix: 트랜잭션은 다음 블록, 즉 트랜잭션 묶음을 기다립니다. 블록이 더 뜸하게 나온 기간에는 중간 수준의 수수료가 더 높았습니다.
- **F10** (major, segment 35): “가격 변동을 감안해 맞춘 추정치” can sound as if the numbers were adjusted to fit a desired result. The English says they are estimates from a fitted model that accounts for price movements.  
  Proposed fix: 이 수치는 가격 변동을 감안한 모형에서 얻은 추정치입니다.
- **F11** (major, segment 48): “적게 내고 … 많이 냅니다” changes offers into fees actually paid. “블록 전체에 걸친 대표값” can also be read as a value across the space within one block, rather than a typical value across blocks.  
  Proposed fix: 어떤 트랜잭션은 공간 한 단위당 낮은 수수료를 제시하고, 어떤 트랜잭션은 높은 수수료를 제시합니다. 싼 쪽의 수수료율은 훨씬 더 크게 움직였습니다. 블록이 10% 느리게 나왔을 때 싼 쪽은 약 79% 더 높았고, 비싼 쪽은 약 16% 더 높았습니다. 여기서 싼 쪽이란 블록 공간의 가장 싼 십분의 일을 가르는 수수료율을 뜻합니다. 평균이 아니라 경계값이며, 블록마다 구한 경계값의 대표값을 사용했습니다.
- **F12** (critical, segment 49): “가장 낮은 제안이 먼저 밀려나고 … 수수료율이 올라갈 수 있습니다” moves the hedge. The English says the lowest offers may be left out first; the increase follows if that happens.  
  Proposed fix: 공간이 부족하면 가장 낮은 수수료를 제시한 트랜잭션이 먼저 밀려날 수 있습니다. 그런 경우에는 아무도 입찰가를 바꾸지 않아도 블록에 포함된 트랜잭션의 수수료율 수준이 높아집니다.
- **F13** (major, segment 51): “비트코인이 느리게 돌아간” can describe poor network performance rather than the comparison used to select the 124 periods: fewer blocks per day.  
  Proposed fix: 비트코인의 하루 블록 수가 줄어든 두 주 단위 기간 124개 중 78개에서 중간 수준의 수수료가 올랐습니다
- **F14** (major, segment 52): “비트코인의 두 주를 그 직전 두 주와 비교” reads as a comparison of weeks themselves. The points compare Bitcoin measurements from one period with those from the preceding period.  
  Proposed fix: 각 점은 2016–2024년 비트코인 데이터에서 두 주 동안의 수치를 그 직전 두 주의 수치와 비교한 결과입니다
- **F15** (major, segment 82): “하루 블록 수가 10% 적을 때 약 36% 더 높습니다” puts the historical estimate in the present tense and can read as a general rule.  
  Proposed fix: 주황색 선은 가격 변동을 감안한 별도의 추정치를 나타냅니다. 하루 블록 수가 10% 적었던 기간에는 대표 수수료율이 약 36% 더 높았다는 추정입니다.
- **F16** (major, segment 87): “누가 들어갈지” suggests that people are selected, rather than transactions. “공간을 줄이는 것” also blurs withholding available space with making blocks smaller, and “가격 급변 때의 활동 폭증” adds intensity to the example.  
  Proposed fix: 입찰, 블록에 넣을 트랜잭션의 선별, 쓸 수 있는 블록 공간의 일부를 내주지 않는 것은 모두 가능한 메커니즘이지만, 어느 것도 관찰되지 않았습니다. 그러나 다른 요인도 같은 결과를 낳을 수 있습니다. 채굴자나 마이닝 풀이 쓸 수 있는 블록 공간의 일부를 내주지 않는 경우에도 수수료가 오르고 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 수 있습니다. 가격이 오르내리는 동안 활동이 일시적으로 늘어나는 경우처럼 채굴과 수요를 함께 움직이는 요인도 둘을 이어 줄 수 있습니다.
- **F17** (critical, segment 88): “연구 기간 중간보다” reads as a comparison with the chronological midpoint. The threshold is the median share of full blocks across the periods studied. “줄어든 공간” also drops the distinction between ordinary scarcity and deliberate withholding.  
  Proposed fix: 일반적인 희소성과 블록 공간을 일부러 내주지 않는 경우를 구별하려고 두 가지 예측을 검정했습니다. 블록이 더 꽉 찼을 때, 즉 꽉 찬 블록의 비율이 연구 대상 기간들의 중앙값보다 높았을 때 효과가 더 강했을까요? 소수의 큰 마이닝 풀이 블록 대부분을 찾았을 때 더 강했을까요? 데이터로는 어느 쪽도 확정되지 않았습니다. 따라서 채굴자가 공간 공급을 제한했는지, 제한했다면 그 이유가 무엇인지는 여전히 알 수 없습니다.
- **F18** (major, segment 97): “아무도 본 적 없는 2027년” attaches the disclosure to the calendar year itself. What has not been seen is the data for the planned check.  
  Proposed fix: 아직 아무도 살펴보지 않은 2027년 데이터를 대상으로 계획한 점검은 실행하지 않았습니다. 규칙은 그 데이터를 보기 전에 정해 둘 것입니다.
- **F19** (major, segment 102): “그 위의 트랜잭션은 무엇을 제시할까요?” leaves both the comparison and what is being offered unclear. The question concerns the rates offered by transactions above the fee-rate floor.  
  Proposed fix: 수수료율이 하한(관찰된 가장 낮은 수수료율)에 머물 때, 블록 공간은 얼마나 쓰이지 않으며 하한보다 높은 수수료율을 제시한 트랜잭션은 얼마를 제시할까요?
- **F20** (critical, segment 110): “제한이 수수료를 더 민감하게 만든다는 예측” turns the conditional consequence of restricting space into a categorical statement inside the prediction.  
  Proposed fix: 블록 공간 공급을 제한한다면 채굴이 집중된 상황에서 수수료가 블록 공급 변화에 더 민감하게 반응할 것이라는 예측을 검정했지만, 결과는 미해결이었습니다.
- **F21** (major, segment 114): “요약만 공개합니다” adds an exclusivity claim. The English says the study publishes summaries for each period, then separately specifies what it does not identify.  
  Proposed fix: 아닙니다. 두 주 단위로 기간별 요약을 공개합니다. 주소, 트랜잭션, 사람은 식별하지 않으며 마이닝 풀의 이름도 밝히지 않습니다.
- **F22** (major, segment 130): “높이 979,892” does not explicitly name the reference as block height, and the first use of “coinbase” lacks the required gloss.  
  Proposed fix: 블록 높이 979,892까지의 모든 블록에 대한 블록별 통계(getblockstats 수수료율 백분위수: Bitcoin Core는 채굴 보상을 받는 첫 트랜잭션인 coinbase를 제외한 블록 무게를 기준으로 계산합니다; 블록 무게; coinbase 태그)를 바탕으로 2,016개 블록으로 이루어진 완전한 난이도 기간을 구성합니다.
- **F23** (critical, segment 133): “넘어야 하는” requires going strictly beyond the threshold. The English definition says the effect had to reach it.  
  Proposed fix: “기준”은 효과가 판정에 반영되려면 도달해야 하는 크기입니다.
- **F24** (critical, segment 139): “더 큰 변화를 뜻하는 것은 아닙니다” can be read as ruling out a larger change, whereas “need not” says it does not necessarily follow. “확정된 블록에서 빠지면” can also imply removal after confirmation rather than a transaction not being included in a confirmed block.  
  Proposed fix: 다만 기준값이 낮은 쪽의 변화율이 더 크더라도, sat/vB나 총 수수료로 본 변화가 반드시 더 큰 것은 아닙니다. 수수료가 낮은 트랜잭션이 확정 블록에 포함되지 않으면 아무도 입찰가를 바꾸지 않아도 블록의 p10이 오를 수 있으므로, 입찰과 선별 모두 가능한 메커니즘입니다.
- **F25** (major, segment 141): “확정된 수수료율” makes it sound as though the rates themselves were confirmed. The alternatives can change the mix of rates among transactions included in confirmed blocks.  
  Proposed fix: 지갑의 기본 수수료 설정과 재설정, 거래소의 일괄 처리와 서비스 수요, 수수료 올리기와 패키지 선택, SegWit 같은 프로토콜 변경은 블록에 포함되어 확정된 트랜잭션의 수수료율 분포나 블록에 담을 수 있는 양을 바꿀 수 있으며, 그중 일부는 주로 싼 쪽에 영향을 줍니다.
- **F26** (major, segment 142): “순위가 부족한 표본” reads as a defect in an ordering. “Rank-deficient” refers to the rank of the regression design matrix in a bootstrap draw.  
  Proposed fix: 2,000회 재표본추출을 다시 실행하고 블록 길이와 블록 포화 기준을 바꾼 경우도 점검한 결과, 추정값이 정의되지 않거나 회귀 설계행렬의 랭크가 부족한 재표본은 없었습니다. 따라서 프로토콜의 미정의 재표본 2.5% 규칙은 적용되지 않았으며, 바뀐 결과 유형도 없습니다.
- **F27** (major, segment 145): The first use of “체인” is unglossed. A reader unfamiliar with Bitcoin cannot tell which record the observation counts from.  
  Proposed fix: 관찰은 체인(비트코인의 공개 거래 기록인 블록체인)에 나타난 것을 세고
- **F28** (major, segment 153): “실제 경계가 아닙니다” does not say what the scenarios fail to bound. The distinction is that the two assignments do not bound true mining concentration.  
  Proposed fix: 두 방식은 블록을 채굴자에게 배정하는 시나리오일 뿐, 실제 채굴 집중도의 하한과 상한을 뜻하지 않습니다.
- **F29** (major, segment 154): “아무도 본 적 없는 2027년” attaches the disclosure to the year rather than the unseen data.  
  Proposed fix: 아직 아무도 살펴보지 않은 2027년 데이터를 대상으로 계획한 점검은 실행하지 않았습니다. 규칙은 그 데이터를 보기 전에 정해 둘 것입니다.
- **F30** (major, segment 164): “가상 바이트당 sats 단위” introduces “sats” without the required first-use gloss. The definition appears only later.  
  Proposed fix: 가상 바이트당 sats 단위이며, sat 하나는 비트코인의 일억분의 일입니다
- **F31** (major, segment 183): “가중치” can mean a statistical weight rather than the block weight defined in segment 159. “분석 기간 내 꽉 찬 블록 비율의 중앙값” also leaves the level of aggregation unclear: it is the median of the period-level shares.  
  Proposed fix: 무게가 ≥ 3,998,000 WU인 블록을 꽉 찬 것으로 보고, 분석 대상 난이도 기간별로 구한 꽉 찬 블록 비율의 중앙값을 기준으로 두 집단을 나눕니다.
- **F32** (major, segment 197): “혼잡, 가격, SegWit 도입과 함께 추정” suggests the authors jointly estimated those quantities with fee rates. They estimated fee rates in relation to those variables.  
  Proposed fix: <a href="https://www.bankofcanada.ca/2022/01/staff-working-paper-2022-2/">Brown, Chiu and Koeppl (Bank of Canada, 2022)</a>은 혼잡도, 가격, SegWit 도입을 설명 변수로 삼아 2016–2021년의 일별 수수료율을 추정했습니다. 실효 블록 크기가 1% 더 클 때 수수료가 약 7.7% 더 낮다는 결과를 얻었습니다.
- **F33** (major, segment 198): “공간을 줄일 수 있다” can suggest a change in block size rather than withholding available space. “운영상 예측” makes the prediction sound like an operational forecast rather than an observable implication of the restriction hypothesis.  
  Proposed fix: <a href="https://bpb-us-e2.wpmucdn.com/sites.utdallas.edu/dist/8/1090/files/2025/08/Market-Power-and-the-Bitcoin-Protocol.pdf">Lehar and Parlour</a>는 채굴자가 수수료를 올리려고 쓸 수 있는 블록 공간의 일부를 내주지 않을 수 있다고 주장합니다. 이 연구는 2016년부터 2024년까지 조건을 충족하는 두 주 단위 기간 쌍을 대상으로 수수료 시장의 세 지점에서 공급–수수료 관계를 측정했습니다. 또 블록 공간 공급 제한 가설에서 자료로 검정할 수 있는 예측 하나, 즉 마이닝 풀 집중도가 높을수록 반응이 더 강하다는 예측을 두 가지 할당 시나리오에서 검정했지만, 이 질문은 미해결로 남았습니다.
- **F34** (major, segment 221): “실제 두 주 기간들이 … 위로도 아래로도 움직였음” makes the periods themselves the quantity moving above and below the line. The line plots blocks per day in each period.  
  Proposed fix: 비트코인의 규칙은 하루 144개 블록(트랜잭션 묶음)을 꾸준히 만드는 것을 목표로 합니다. 선은 실제 하루 블록 수가 두 주 단위로 보았을 때 그 목표를 크게 웃돈 기간도, 크게 밑돈 기간도 있었음을 보여 줍니다.
- **F35** (major, segment 223): “실제 두 주 기간들이 … 움직였음” misidentifies what is above or below the target: it is the daily block count, not the periods.  
  Proposed fix: 비트코인의 규칙은 하루 144개 블록(트랜잭션 묶음)을 꾸준히 만드는 것을 목표로 합니다. 선은 실제 하루 블록 수가 두 주 단위로 보았을 때 그 목표를 크게 웃돈 기간도, 크게 밑돈 기간도 있었음을 보여 줍니다.
- **F36** (major, segment 233): “적게 내고 … 많이 냅니다” changes rates offered by transactions into amounts actually paid.  
  Proposed fix: 어떤 트랜잭션은 공간 한 단위당 낮은 수수료를 제시하고, 어떤 트랜잭션은 높은 수수료를 제시합니다.
- **F37** (critical, segment 235): “먼저 밀려나고 … 수수료율이 올라갑니다” drops the “may” from the proposed selection mechanism. The English does not say that the lowest offers are always pushed out when space is short.  
  Proposed fix: 공간이 부족하면 수수료를 가장 낮게 제시한 트랜잭션이 먼저 밀려날 수 있습니다. 그런 경우에는 아무도 입찰가를 바꾸지 않아도 블록에 포함된 트랜잭션의 수수료율 수준이 높아집니다.
- **F38** (critical, segment 238): “입증하지 못했습니다” and “입증되지 않음” introduce a proof standard where the English says the result was not established.  
  Proposed fix: 데이터로는 이를 확정할 수 없었습니다. 추정치가 너무 불확실해 차이가 전혀 없을 가능성을 배제할 수 없고, “꽉 찬” 블록의 정의를 조금 바꾸면 추정치의 방향이 뒤집힙니다. 따라서 여기서는 방향을 보고하지 않습니다: <b>확정되지 않음</b>.
- **F39** (critical, segment 239): “반응은 오히려 더 약했습니다” states that the response was weaker. “If anything” qualifies that direction as a tentative reading of the estimates.  
  Proposed fix: 두 방식 모두 추정치는 공간 공급 제한 가설이 예측한 방향과 반대로 나왔습니다. 추정치만 보면, 채굴이 더 집중된 곳에서는 오히려 반응이 더 약한 쪽으로 기울었습니다.
- **F40** (major, segment 240): “수수료가 더 많이 오르는 것은 뚜렷하지 않았습니다” can presuppose that fees rose more and leave only the visibility of the increase in doubt. The chart title leaves the difference itself unresolved.  
  Proposed fix: 비트코인 블록이 더 꽉 찼을 때 수수료가 더 많이 올랐는지는 분명하지 않았습니다
- **F41** (major, segment 241): “더 높은 수수료를 뜻하는 것은 뚜렷하지 않았습니다” is a machine-like construction that can be read as assuming the relationship. The caption says it was unclear whether fuller blocks meant higher fees.  
  Proposed fix: 블록은 비트코인의 트랜잭션 묶음입니다. 블록이 더 꽉 찼을 때 수수료가 더 높았는지는 분명하지 않았습니다.
- **F42** (major, segment 254): “높은 쪽 측정” and “낮은 쪽 측정” sound like the larger and smaller observed estimates. They refer to the upper- and lower-bound assignment scenarios. “열려 있습니다” also leaves the unresolved status implicit.  
  Proposed fix: 블록이 꽉 찬 정도의 경우 구간이 영을 가로지르므로 결과는 확정되지 않았습니다. 집중도의 경우, 미리 정한 규칙에 따르면 두 측정 결과가 일치하고 효과가 충분히 크며 예측한 방향이어야 합니다. 상한 시나리오의 구간은 영의 오른쪽에만 있습니다. 이는 반응이 더 약해지는 쪽으로, 공간 공급 제한 가설의 예측과 반대입니다. 반면 하한 시나리오의 구간은 영을 가로지르므로 이 질문도 확정되지 않았습니다.
- **F43** (critical, segment 257): “평소 반응 대비 수수료 반응의 변화” can mean a change relative to the usual response without specifying that the change is divided by the usual response. The heading defines the denominator of the percentages.  
  Proposed fix: 수수료 반응의 변화량을 평소 반응에 대한 비율로 표시
- **F44** (critical, segment 269): “하한이 작용했음” does not convey the specific limitation that the counts do not show the floor actually constrained the fee rate. “평평한 결과” also obscures the reference to the near-zero response.  
  Proposed fix: 어느 집계도 하한이 실제로 수수료율을 제약했다는 것을 보여 주지 않습니다. 수수료가 블록 공급 변화에 반응할 수 없었다거나, 반응이 거의 없었던 이유가 하한이었다는 것도 보여 주지 않습니다.
- **F45** (major, segment 271): “느린 블록” can mean individual blocks were slow, and “원래의 개수” does not identify the raw counts as counts made without the price adjustment. That distinction separates the descriptive counts from the fitted line.  
  Proposed fix: <b>블록이 뜸하게 나온 기간에는 수수료가 더 높았습니다.</b> 마지막 문장은 “가격 변동을 감안하지 않고 점을 센 집계는 동결된 검정을 실행한 뒤 데이터를 설명하기 위해 추가한 것이며, 새 검정이 아닙니다.”로 바꿉니다.
- **F46** (critical, segment 273): “블록이 조금 느려지면 수수료율이 크게 올랐고” reads as an if–then response. The English leads with a historical association, not a causal or general rule.  
  Proposed fix: 연구 대상 기간에는 블록이 다소 뜸하게 나온 때에 수수료율이 크게 올랐으며, 상승률은 시장의 싼 쪽에서 가장 컸습니다.
- **F47** (major, segment 274): “누가 들어갈지의 선별” implies people were selected, while “공간을 줄이는 것” does not distinguish withholding usable space from making blocks smaller.  
  Proposed fix: 입찰, 블록에 넣을 트랜잭션의 선별, 쓸 수 있는 블록 공간의 일부를 내주지 않는 것은 모두 가능한 메커니즘이지만, 어느 것도 관찰되지 않았습니다.
- **F48** (major, segment 275): “가격 급변 때의 활동 폭증” turns an illustrative burst of activity during a price swing into a more extreme example requiring a sudden price move and an explosion in activity.  
  Proposed fix: 가격이 오르내리는 동안 활동이 일시적으로 늘어나는 경우처럼, 채굴과 수요를 함께 움직이는 요인도 둘을 이어 줄 수 있습니다.
- **F49** (major, segment 276): “공간 제한과 반대 방향” makes the comparison sound as though it is with the act of restricting space. The check pointed in the opposite direction from the prediction of the restriction hypothesis.  
  Proposed fix: 집중도에 대한 검정 결과는 미해결이었습니다. 공급 × 연도 항을 추가한 점검은 공간 공급 제한 가설이 예측한 방향과 반대되는 결과를 보였습니다. 이 항을 추가해도 시간 효과가 없어지는 것은 아닙니다.

## Could not verify

- The supplied segments do not include the canonical headings or titles on linked pages, so cross-page wording could not be checked against those destinations.
- In segment 186, the English alone does not settle whether a mixed pair of H3 classifications—one opposite and one with no material interaction—qualifies as “not supported.” The full protocol was not supplied.
