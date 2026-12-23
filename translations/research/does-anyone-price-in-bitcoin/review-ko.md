# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `505a1529eb187c36cde00759202593099490099aaca30bacb941f946785f159e`; 51904 tokens in, 15467 out; about $0.26.

## Verdict

Only after the fixes below. The translation needs to distinguish exact multiples from amount thresholds, preserve the limits of the statistical conclusions, and make the standalone findings and chart text clear about what was counted.

## Findings

- **F1** (major, segment 2): The standalone description uses “동결한 예측을 … 블록으로 검정했습니다,” which makes a straightforward test of predictions sound like unexplained technical procedure.  
  Proposed fix: 소액의 비트코인 금액은 요즘 달러로 딱 떨어질까요, 비트코인으로 딱 떨어질까요? 데이터를 열어 보기 전에 예측을 확정해 두고, 2010년부터의 모든 블록을 분석해 그 예측이 맞는지 살펴봤습니다.
- **F2** (critical, segment 5): “증거가 아니라” says the amounts are not evidence at all. The English says they are a clue but do not constitute proof.  
  Proposed fix: 딱 떨어지는 금액은 새로운 화폐가 어떻게 사람들이 셈하는 단위가 되는가라는 경제학의 오래된 물음에 답하는 데 단서가 되지만, 그 자체로 답을 입증하지는 못합니다.
- **F3** (critical, segment 8): “딱 떨어지는 달러 값” omits the explicit whole-dollar qualification. “소액 코인” also leaves the standalone finding without a first-use explanation of what a coin is.  
  Proposed fix: <b>2025년에 비트코인 코인(기록에서 별개로 구분되는 비트코인 조각) 중 100달러 미만인 것은 센트가 붙지 않는 정수 달러 금액인 경우가 많았지만, 비트코인으로 딱 떨어지는 경우도 그만큼 많았습니다.</b>
- **F4** (critical, segment 11): “성긴 비트코인 간격보다는 많았지만, 촘촘한 비트코인 간격과는 비슷했습니다” compares a frequency with intervals and weakens “did just as well” to “was similar.”  
  Proposed fix: 2025년의 소액 비트코인 코인(100달러 미만)은 달러로 딱 떨어지는 경우가 많았습니다. 큰 비트코인 단위의 배수로 딱 떨어진 경우보다는 많았지만, 더 작은 비트코인 단위의 배수로 딱 떨어진 경우는 그만큼 많았습니다.
- **F5** (major, segment 12): “촘촘한 비트코인 간격은 뒤처지지 않았습니다” makes the interval, rather than the frequency of amounts fitting it, the subject of the comparison.  
  Proposed fix: 지난해 소액 비트코인 코인 가운데 달러로 딱 떨어진 경우는 큰 비트코인 단위의 배수로 딱 떨어진 경우의 약 두 배였습니다. 더 작은 비트코인 단위의 배수로 딱 떨어진 경우는 달러로 딱 떨어진 경우보다 적지 않았습니다.
- **F6** (critical, segment 13): “열 달러어치 간격에서는” does not clearly attach the step to the bitcoin measure, and “소액의 5.6%” can be read as a share of the total bitcoin value rather than a share of the recorded amounts.  
  Proposed fix: 2025년에는 달러로 딱 떨어지는 경우가 10달러어치에 해당하는 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았습니다. 1달러어치에 해당하는 비트코인 단위의 배수로 딱 떨어지는 경우는 소액 기록 건수의 5.6%였으며, 달러로 딱 떨어지는 경우보다 적지 않았습니다.
- **F7** (major, segment 14): “대액 코인” does not identify bitcoin in this standalone text, and “촘촘한 간격보다는 많지 않았습니다” leaves the reader comparing a number of cases with an interval.  
  Proposed fix: 대액 비트코인 코인에서는 반대였습니다. 2025년의 소액 비트코인 코인(100달러 미만)은 달러로 딱 떨어지는 경우가 큰 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았지만, 더 작은 비트코인 단위의 배수로 딱 떨어지는 경우보다는 많지 않았습니다.
- **F8** (critical, segment 15): “증거가 아니라” denies evidentiary value rather than proof, and “그와 비슷했습니다” weakens “matched them.” The standalone comparison also needs to name the cases being compared, not just the intervals.  
  Proposed fix: 단서는 되지만 입증하는 것은 아닙니다. 2025년의 소액 비트코인 코인(100달러 미만)은 달러로 딱 떨어지는 경우가 큰 비트코인 단위의 배수로 딱 떨어지는 경우보다 많았습니다. 더 작은 비트코인 단위의 배수로 딱 떨어지는 경우는 달러로 딱 떨어지는 경우만큼 많았습니다.
- **F9** (critical, segment 22): “금액은 소액의 21.5%에서 6.7%로 줄었습니다” can be read as a decline in the value of the amounts or their share of total value. The percentages are shares of recorded amounts.  
  Proposed fix: 소액 기록 중 비트코인으로 딱 떨어진 비율은 21.5%에서 6.7%로 줄었습니다
- **F10** (major, segment 23): “촘촘한 비트코인 간격에 맞는” does not tell a standalone reader that the chart counts amounts that are multiples of a small bitcoin unit.  
  Proposed fix: 소액 비트코인 코인 중 작은 비트코인 단위의 배수로 딱 떨어지는 비율: 연도별 수치와 초기·최근 기간의 평균
- **F11** (critical, segment 24): “0.0001 비트코인 단위는 31%에서 0.9%로 떨어집니다” makes the fixed unit, not the share of amounts fitting it, what declined. The bare “0.0001선” also lacks a clear referent in standalone alt text.  
  Proposed fix: 로그 눈금의 선 그래프입니다. 0.00001 비트코인의 배수로 딱 떨어지는 비율은 2014년 37%에서 2026년 2.5%로 줄었습니다. 같은 기간 0.0001 비트코인의 배수로 딱 떨어지는 비율은 31%에서 0.9%로 줄었습니다. 달러로 딱 떨어지는 비율은 뚜렷한 추세 없이 1.7%와 5.1% 사이에 머물렀습니다. 이 비율은 2021–22년에 0.0001 비트코인 기준의 비율보다 높았다가 2023–24년에 낮아졌고, 2025년과 2026년에 다시 앞섰습니다.
- **F12** (critical, segment 25): “약 10달러 단위 … 약 1달러 단위” can be mistaken for dollar rounding. “비트코인 금액은 … 낮은 곳에서 끝납니다” makes the amounts themselves, rather than their shares, decline.  
  Proposed fix: <b>읽는 방법:</b> 두 주황색 선은 각각 약 10달러어치 비트코인 단위의 배수(실선)와 약 1달러어치 비트코인 단위의 배수(파선)로 딱 떨어지는 금액의 비율입니다. 두 비율 모두 처음보다 훨씬 낮아졌습니다. 2025년에는 달러로 딱 떨어진 비율(파란 선, 3.9%)이 주황색 실선(2.0%)보다 높고 주황색 파선(5.6%)보다 낮았습니다. 21.5%와 6.7%는 파선에 표시된 연도별 비율을 기간별로 평균한 값입니다. 2026년은 일부 기간만 집계했습니다.
- **F13** (major, segment 27): “2026년 12월 10일의 주 실행” is a machine-like rendering of “main run” that obscures which analysis supplied the chart.  
  Proposed fix: 출처: The Economic Node가 2026년 12월 10일에 실시한 본 분석.
- **F14** (critical, segment 30): “1퍼센트포인트도 오르지 않았습니다” does not clearly state the positive increase asserted by “rose by less than 1.” The next sentence also leaves “0.7” without its unit and makes the currencies, rather than their shares, rise or fall.  
  Proposed fix: 두 번째 놀라운 점은 장기적인 격차 변화가 수치상 대부분 비트코인으로 딱 떨어지는 금액의 비율이 낮아진 데서 비롯됐다는 것입니다. 2015–19년과 2022–26년의 연간 비율 평균을 비교하면, 더 큰 비트코인 단위의 배수로 딱 떨어지는 비율은 약 13퍼센트포인트 떨어졌고 달러로 딱 떨어지는 비율은 1퍼센트포인트 미만 올랐습니다. 2024년에서 2025년으로 넘어갈 때는 두 비율이 모두 움직였습니다. 달러 비율은 2.3퍼센트포인트 올랐고 비트코인 비율은 0.7퍼센트포인트 떨어졌으므로, 이때 격차 변화의 약 4분의 3은 달러 비율의 상승에서 비롯됐습니다. 이 수치는 변화를 보여 줄 뿐, 두 비율이 왜 움직였는지는 알려 주지 않습니다.
- **F15** (major, segment 31): “열 달러어치 비트코인 간격” does not explain the multiple-based bitcoin criterion in a standalone chart title.  
  Proposed fix: 대액 중 10달러어치 비트코인 단위의 배수로 딱 떨어진 비율은 10.9%, 달러로 딱 떨어진 비율은 0.4%였습니다
- **F16** (critical, segment 32): “대액의 한 달러어치 간격은 12.2%” assigns the percentage to the interval and omits that this is the bitcoin criterion.  
  Proposed fix: 2025년 금액 규모별로 달러 또는 비트코인으로 딱 떨어진 비율. 대액 중 1달러어치 비트코인 단위의 배수로 딱 떨어진 비율은 12.2%였습니다.
- **F17** (major, segment 33): “주황 실선” identifies a line in a bar chart and can point readers to the wrong graphic. “더 옅은 막대는 0.00001” also leaves the unit and criterion unstated.  
  Proposed fix: <b>읽는 방법:</b> 각 금액 구간에서 파란색 막대(달러로 딱 떨어진 비율)와 주황색 막대를 비교하십시오. 진한 주황색 막대는 0.0001 비트코인(약 10달러어치)의 배수로 딱 떨어진 비율이고, 옅은 주황색 막대는 0.00001 비트코인의 배수로 딱 떨어진 비율입니다. 달러가 앞선 것은 100달러 미만 구간에서 진한 주황색 막대와 비교했을 때뿐입니다.
- **F18** (major, segment 35): “주 실행” does not clearly identify the main analysis in this standalone source note.  
  Proposed fix: 출처: The Economic Node의 본 분석.
- **F19** (major, segment 37): “기계적인 이유로 어긋나고” can suggest that the measures are malfunctioning or inconsistent. The point is that the way they are constructed could make their readings diverge without a behavioral explanation.  
  Proposed fix: 두 지표의 차이는 사람들의 행동 때문이 아니라 측정 방식 자체 때문에 달라지고 있을 수 있습니다.
- **F20** (critical, segment 38): “검증하지 못했습니다” can imply a verification attempt that failed. “Remains untested” says the effect has not been tested.  
  Proposed fix: 고정 간격의 효과는 아직 검정하지 않았습니다.
- **F21** (critical, segment 40): “50달러의 1% 이내인 금액” can be read as an amount no greater than 1% of $50, rather than within 1% of the target. “금액 하나는 해당하지 않습니다” attaches the final exclusion to an amount instead of the transaction.  
  Proposed fix: 50달러를 예로 들면, 그날의 종가로 환산한 금액이 50달러에서 1% 이내로 벗어나면 달러로 딱 떨어진다고 셉니다. 단순 트랜잭션은 금액을 하나 또는 둘 만들어 내는 트랜잭션입니다. 다만 입력이 셋 이상이고 금액을 하나만 만들어 내는 트랜잭션은 제외합니다.
- **F22** (critical, segment 44): “금액이 줄어들 것입니다” can be read as a forecast that the amounts themselves will shrink. The English gives the hypothetical effect of a possible past shift on the frequency of on-chain bitcoin rounding.  
  Proposed fix: 작은 비트코인 단위로 셈하는 사람들이 수수료가 오르면서 소액 지불을 그쪽으로 옮겼을 수 있습니다. 그렇게 옮겼다면 온체인에서 비트코인으로 딱 떨어지는 비율이 낮아졌을 것입니다.
- **F23** (critical, segment 53): “0.0001 비트코인으로 딱 떨어졌고” can read as exactly 0.0001 bitcoin rather than an exact multiple. “0.00001의 배수” leaves the second unit implicit in a finding that compares the two thresholds.  
  Proposed fix: 2025년에 단순 트랜잭션의 소액 출력 가운데 금액이 정확히 0.0001 비트코인의 배수인 것은 2.0%였고, 달러로 딱 떨어진 것은 3.9%였습니다. 0.00001 비트코인의 배수까지 세면 비트코인으로 딱 떨어지는 비율은 5.6%로, 2015–19년의 연평균 약 21%보다 낮았습니다.
- **F24** (critical, segment 55): “달러 금액 … 의 1% 이내인 출력” can be read as a cutoff at 1% of the target instead of a band around it. The distinction between initially counting outputs near a target and subtracting the chance count should also be explicit.  
  Proposed fix: 출력 금액을 그날의 종가로 환산했을 때, 딱 떨어지는 달러 기준 금액((1, 2, 2.5, 5 중 하나) × 10ⁿ달러)과의 차이가 그 기준 금액의 1% 이내인 출력을 셉니다. 그 수에서 우연히 같은 구간에 들어올 것으로 예상되는 출력 수를 뺍니다.
- **F25** (major, segment 61): “대액 단순 출력” can be read as a type of output rather than a large output from a simple transaction. “격자보다 작아질 수” suggests an output shrinks, rather than its amount being too small to meet the criterion.  
  Proposed fix: “대액 단순 출력의 약 11%”를 “단순 트랜잭션에서 나온 대액 출력의 약 11%”로, “소액 출력은 0.0001 격자보다 작아질 수 있지만 대액은 그렇지 않으며”를 “소액 출력의 금액은 0.0001 비트코인 미만일 수 있지만 대액 출력은 그렇지 않으며”로 바꿉니다.
- **F26** (critical, segment 79): “가격이 있는 날의 OP_RETURN과 코인베이스 출력 제외” attaches the price-day condition only to the excluded outputs. It applies to the entire eligible population. The first uses of “sats” and “코인베이스” also lack the required glosses.  
  Proposed fix: 블록 0부터 979,414까지의 모든 블록을 살펴보고, 가격이 있는 날에 기록된 1,000 sats 이상의 출력을 대상으로 금액이 달러와 비트코인 각각으로 딱 떨어지는지 분류합니다. sat 하나는 비트코인 하나의 일억분의 일입니다. OP_RETURN 출력과 코인베이스 출력(블록 보상을 배정하는 트랜잭션에서 나온 출력)은 제외합니다.
- **F27** (major, segment 83): “표본 구간” and bare “구간” can be read as ranges of sampled data or dates, rather than statistical uncertainty intervals.  
  Proposed fix: 연간 비율은 집계 대상 출력 전체를 센 값이므로 표본추출 오차를 나타내는 구간을 제시하지 않습니다. 통계적 불확실성 구간은 평온한 날 비교에만 제시합니다.
- **F28** (critical, segment 87): “식별된 스팸이 아닙니다” can imply the excluded period was found not to contain spam. The English says the exclusion is by calendar dates, not by identifying spam. “기술일 뿐” also obscures that the 10,000-sat decline is descriptive, not a test result.  
  Proposed fix: 1,000 sats 비율은 2015–19년보다 2022–26년에 낮았습니다. 2015년 7월~9월을 통째로 제외해도(스팸 출력을 식별해 제외한 것이 아니라 달력상의 기간을 뺀 것입니다), 비교를 2016년부터 시작해도 감소는 유지됩니다. 10,000 sats 비율도 떨어졌습니다(관측된 변화를 설명한 것이며 검정 결과는 아닙니다).
- **F29** (critical, segment 90): “통합을 제외한 모든 형태에서” can imply that each shape separately gave 2025; the secondary result is for a pooled group. “동률” also reads as equality, whereas the study's operational label means the comparison did not resolve which side led.  
  Proposed fix: 주된 집단인 단순 트랜잭션과 통합을 제외한 모든 형태를 합친 집단 모두에서 우위가 바뀐 해는 2025년이었습니다. 평온한 날의 단순 트랜잭션에서는 2020–22년에도 달러가 앞섰고, 2023–24년에는 어느 쪽이 앞섰는지 판정할 수 없었습니다.
- **F30** (critical, segment 95): “1,000 sats로 딱 떨어지는” can make the reader take 1,000 sats as the amount rather than the divisor used in the finding.  
  Proposed fix: 단순 트랜잭션의 소액 출력 가운데 금액이 정확히 1,000 sats의 배수인 비율은 연도별 비율을 평균했을 때 2015–19년에 21.5%, 2022–26년에 6.7%였습니다(2026년은 일부 기간만 집계).
- **F31** (critical, segment 96): “달력상의 구간이며 식별된 스팸이 아닙니다” can suggest that the excluded period was identified as non-spam. The limitation is that the exclusion did not identify individual spam outputs.  
  Proposed fix: 2015년 7월~9월을 통째로 제외해도(스팸 출력을 식별해 제외한 것이 아니라 달력상의 기간을 뺀 것입니다), 비교를 2016년부터 시작해도 감소는 유지됩니다.
- **F32** (major, segment 101): “수탁, 거래소, 재무 부서의 이동” can read as movement of custodians, exchanges or departments, rather than movements of funds in those operations.  
  Proposed fix: 대액 출력이 비트코인으로 딱 떨어지는 데에는 수탁 업무, 거래소 운영, 자금 관리 과정에서 이루어지는 자금 이동 등이 영향을 주었을 수 있습니다. 여기서는 어느 요인도 식별하지 않았으며, 이 패턴은 가격 책정의 증거가 아닙니다.
- **F33** (critical, segment 104): “금액이 줄어들 것입니다” can be read as a forecast of smaller amounts. The English states a hypothetical reduction in on-chain bitcoin rounding if the possible past shift occurred.  
  Proposed fix: sats로 셈하는 사람들이 수수료가 오르면서 소액 지불을 그쪽으로 옮겼을 수 있습니다. 그렇게 옮겼다면 온체인에서 비트코인으로 딱 떨어지는 비율이 낮아졌을 것입니다. 이는 가설이지 발견이 아닙니다.
- **F34** (critical, segment 108): “2022년 수준을 넘는 모든 출력” can sound like a cutoff on individual output amounts. It refers to the excess number of outputs over the 2022 count. “상한이 아닙니다” also narrows the disclaimer to an upper bound when the English says the check does not bound the true effect.  
  Proposed fix: 소액 출력 수가 2022년 수준을 넘어선 초과분은 모두 비트코인으로 딱 떨어지지 않는다고 가정해도 감소는 유지됩니다. 2015–19년에는 21.5%, 2022–26년에는 8.7%였습니다. 이는 하나의 가정 아래에서 한 점검이며, 실제 토큰 효과의 상한이나 하한을 제시하지는 않습니다(<a href="#evidence">방법과 전체 결과</a> 참조).
- **F35** (critical, segment 134): “더 많은 소액 출력이 그 격자 아래로 내려갔습니다” can imply that output amounts fell in sats as the price rose. “격자 위에서는” can also mean already on a grid point, making the test for exact multiples circular.  
  Proposed fix: 가격이 오르면서 소액으로 분류된 출력 가운데 10,000 sats 미만인 출력이 더 많아졌습니다. 10,000 sats 이상인 출력이 정확한 배수에 해당하는지는 금액의 크기만이 아니라 금액이 어떻게 분포하는지에 달려 있으므로, 대액 출력이 크기만으로 더 쉽게 통과하는 것은 아닙니다.
- **F36** (critical, segment 137): “1,000 sats 금액이 달러를 앞선 … 우위를 0.03포인트로” can be read as comparing amounts of exactly 1,000 sats to dollars. The 0.03 is a percentage-point gap between two shares.  
  Proposed fix: 어떤 결과도 뒤집지는 않지만, 2026년에 1,000 sats의 배수로 딱 떨어진 비율이 달러로 딱 떨어진 비율을 앞선 차이는 0.03퍼센트포인트로 줄어듭니다.
- **F37** (critical, segment 174): “식별된 스팸이 아닙니다” can imply the excluded dates were determined not to contain spam. A1 excludes a calendar window without identifying spam outputs.  
  Proposed fix: T5는 2015년 7월~9월을 통째로 제외해도(스팸 출력을 식별해 제외한 것이 아니라 달력상의 기간을 뺀 것입니다), 비교를 2016년부터 시작해도 성립합니다.
- **F38** (critical, segment 181): “2025년, 모든 날, 평온한 날, 매우 평온한 날” lists a year and three groups without stating the finding: each group gave the same year.  
  Proposed fix: C1 유형(구현된 규칙 기준): 모든 날, 평온한 날, 매우 평온한 날에서 모두 2025년
- **F39** (critical, segment 182): “금액을 10,000 sats 이상으로 셀 때” changes the size of the rounding step into a minimum amount cutoff. “기술일 뿐” also fails to convey clearly that the decline is descriptive only.  
  Proposed fix: 달러의 우위는 비트코인 금액이 딱 떨어지는지 판정하는 간격을 10,000 sats 이상으로 잡을 때만 유지됩니다. 1,000 sats 결과는 대표 수치 옆에 밝히며, 감소는 유지됩니다. 상품이나 서비스가 달러로 가격이 매겨진다는 것을 보여 주는 결과는 여기에 없습니다. 10,000 sats 기준 비율의 감소(2015–19년 16.24%, 2022–26년 2.99%)는 동결된 검정의 결과가 아니라 관측된 변화를 설명한 것입니다. 이 페이지의 큰 비트코인 단위를 사용한 계산과 그 밖의 추가 계산은 관측 결과를 설명하거나 탐색하기 위한 것이며 결과 유형을 정하지 않습니다.
- **F40** (major, segment 185): “기술적 인공물 검토가 출력을” confuses the technical artefacts and run outputs with physical artefacts and potentially with Bitcoin transaction outputs. “그것들이 어디에 있는지” makes the CoinJoin caveat sound like a question of physical location rather than where those outputs fall in the measurement.  
  Proposed fix: 기술 산출물 검토에서는 실행 결과를 한 줄씩 점검했고, 이어서 별도의 AI 레드팀이 프로토콜과 코드, 실행 결과를 기준으로 페이지 초안을 검토했습니다. […] 코인조인 출력이 영향을 주었을 가능성도 있지만, 그 출력이 어느 집계 범주에 들어가는지는 알 수 없습니다.
- **F41** (major, segment 188): “성긴 비트코인 간격보다 … 코인이 … 몇 개 더 많았는가” compares coins with an interval, rather than comparing two frequencies per 100 small bitcoin coins.  
  Proposed fix: 해마다 소액 비트코인 코인 100개당, 달러로 딱 떨어진 경우가 큰 비트코인 단위의 배수로 딱 떨어진 경우보다 몇 개 더 많았는지를 보여 줍니다.
- **F42** (critical, segment 191): “결론을 내리기 어려워” weakens the formal inconclusive result to a judgment that a conclusion is difficult. The chart cross-reference must also match the corrected title in segment 22.  
  Proposed fix: 평온한 날에는 2020–22년에 달러가 앞섰고 2023–24년에는 어느 쪽이 앞섰는지 판정할 수 없었습니다. 따라서 우위가 시작된 해를 정하는 규칙에 따르면 관찰된 기간 내에서 달러의 지속적인 우위는 2025년부터였습니다. […] 본문의 차트 “소액 기록 중 비트코인으로 딱 떨어진 비율은 21.5%에서 6.7%로 줄었습니다”를 보십시오.
- **F43** (critical, segment 243): “동률인 두 해” says the shares were equal. These are the two years in which the bootstrap rule could not determine which side led.  
  Proposed fix: 그리고 어느 쪽이 앞섰는지 판정할 수 없었던 두 해인 2023–24년은 우리가 왜곡을 의심하는 해입니다.
- **F44** (major, segment 244): “기록하고 로그에 남겼지만” describes logging twice and omits that the choice was committed before the run. “표에서 ‘동률’” refers to a label not used in the Korean table, which says “우열 판정 불가.”  
  Proposed fix: 이 선택은 실행 전에 확정해 코드에 반영하고 로그에 남겼지만, 동결된 문안에는 없습니다. […] 표에서 “우열 판정 불가”는 부트스트랩 규칙에 따라 결론을 내릴 수 없다는 뜻이지, 비율이 같다는 뜻은 아닙니다.
- **F45** (critical, segment 266): “평온한 날(성긴 격자에 대한 평온한 날 점검만) 모두 … 1,000 sats 비율보다는 높지 않습니다” can be read as claiming a 1,000-sat result on calm days. The English explicitly limits that check to the coarser grid.  
  Proposed fix: 새 결과의 범위는 좁습니다. 단순 트랜잭션의 소액 출력에서는 2025년과 2026년의 집계 기간에 달러로 딱 떨어지는 순비율이 10,000 sats의 배수인 비율보다 높았습니다. 모든 날을 집계했을 때와 평온한 날만 집계했을 때 모두 그랬습니다. 다만 평온한 날 점검은 10,000 sats 기준으로만 했습니다. 모든 날을 집계했을 때 달러 순비율은 1,000 sats의 배수인 비율보다 높지 않았습니다.
- **F46** (critical, segment 269): “1,000 sats … 로 딱 떨어지는” can be read as amounts equal to 1,000 sats. “소액은 100달러 미만이며 단순 트랜잭션 … 을 말합니다” makes the term ‘small amount’ refer to a transaction, rather than to an amount in that transaction.  
  Proposed fix: 비트코인 네트워크에 기록된 소액 가운데 정확히 1,000 sats(sat 하나는 비트코인 하나의 일억분의 일)의 배수인 금액의 비율은 2015–19년에 평균 21.5%, 2022–26년에 6.7%였습니다. […] 여기서 소액은 단순 트랜잭션(금액을 하나나 둘 내보내는 트랜잭션)에 기록된 100달러 미만의 금액을 뜻합니다.
- **F47** (critical, segment 275): “두 가지 점검으로 둘을 구별할 수 있습니다” states the distinction as an available capability. The English makes it conditional on performing two checks, one of which the current data cannot support.  
  Proposed fix: 두 가지 점검을 모두 하면 두 이유를 구별할 수 있을 것입니다.
- **F48** (major, segment 277): “가장 거친 날” does not identify price volatility in a standalone chart title and can read like a description of the day itself.  
  Proposed fix: 소액 중 달러로 딱 떨어진 비율은 비트코인 가격 변동이 작은 날 5.5%, 변동이 가장 큰 날 1.2%였습니다
- **F49** (major, segment 291): “달러 금액이 놓친다” makes dollar amounts the agents of missing something. The proposed detection effect is that the study misses some dollar-round amounts when prices swing.  
  Proposed fix: 이는 가격이 출렁일 때 달러로 딱 떨어지는 금액 중 일부가 집계에서 빠진다는 설명과 부합합니다. 하지만 이 점검으로는 그러한 탐지 효과와 활동 구성의 차이를 구분할 수 없습니다. 주황색 막대도 조금 높아지기 때문입니다.
- **F50** (critical, segment 296): The repeated chart title “금액은 소액의 21.5%에서 6.7%로 줄었습니다” leaves the percentages open to a reading as shares of total value instead of shares of recorded amounts.  
  Proposed fix: <b>소액 기록 중 비트코인으로 딱 떨어진 비율은 21.5%에서 6.7%로 줄었습니다</b>
- **F51** (major, segment 297): “달러 금액의 1% 이내인 출력에서 … 수를 뺀” obscures both the distance from the target and the subtraction of one count from another. “데이터를 … 기록한 작은 코인” makes the coins do the recording, and “작은 수를 늘려” suggests the values were inflated rather than displayed on a stretched scale.  
  Proposed fix: 파란 선은 그날의 가격으로 환산한 금액이 딱 떨어지는 달러 기준 금액에서 1% 이내로 벗어나는 출력의 수에서, 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 뺀 값입니다. 2023년의 비트코인 쪽 비율은 <dfn>인스크립션</dfn> 출력(비트코인에 기록된 이미지 등의 데이터를 담은 작은 코인)의 영향을 받았을 수 있으며, 이는 이 데이터로 검정할 수 없는 가설입니다. […] 작은 값도 구분할 수 있도록 눈금 간격을 조정해 세 선이 모두 보이게 했습니다.
- **F52** (major, segment 298): The repeated chart title “열 달러어치 비트코인 간격” does not explain the bitcoin multiple in standalone use.  
  Proposed fix: <b>대액 중 10달러어치 비트코인 단위의 배수로 딱 떨어진 비율은 10.9%, 달러로 딱 떨어진 비율은 0.4%였습니다</b>
- **F53** (major, segment 299): “주황 실선” describes a line rather than a bar; “10,000 sats로 딱 떨어지는” can be read as the amount itself rather than the divisor.  
  Proposed fix: 진한 주황색 막대는 금액이 정확히 10,000 sats의 배수인 비율이고, 더 옅은 주황색 막대는 1,000 sats의 배수까지 포함한 비율입니다.
- **F54** (critical, segment 303): “1퍼센트포인트도 오르지 않았습니다” does not unambiguously report the positive increase; “달러는 … 올랐고 비트코인은 … 떨어졌습니다” can sound like currency prices moved, and “0.7” has no explicit unit.  
  Proposed fix: 장기적인 격차 변화는 수치상 대부분 비트코인으로 딱 떨어지는 금액의 비율이 낮아진 데서 비롯됐습니다. 2015–19년과 2022–26년의 연간 비율 평균을 비교하면, 10,000 sats 기준 비율은 약 13퍼센트포인트 떨어졌고 달러 비율은 1퍼센트포인트 미만 올랐습니다. 2024년에서 2025년으로 넘어갈 때는 두 비율이 모두 움직였습니다. 달러 비율은 2.3퍼센트포인트 올랐고 비트코인 비율은 0.7퍼센트포인트 떨어졌습니다.
- **F55** (major, segment 308): “격차 변화의 산술 대부분” is a literal calque that obscures the numerical contribution. “어느 쪽도” can then refer to the two shares, whereas the English says neither comparison explains why a share moved.  
  Proposed fix: 십 년에 걸친 격차 변화는 수치상 대부분 비트코인으로 딱 떨어지는 금액의 비율이 낮아진 데서 비롯됐습니다. 마지막 2024–25년에는 두 비율의 변화가 모두 격차 변화에 기여했습니다. 어느 비교도 각 비율이 왜 바뀌었는지는 알려 주지 않습니다.

## Could not verify

- Segment 187 faithfully says “지불” because the English says “payments”; segments 188 and 191 describe the chart in terms of coins or outputs. The supplied text does not establish which label the chart is intended to carry.
- Segment 260 says “all shapes,” while segment 259 describes a pool that excludes consolidations. The supplied text does not independently establish which population produced the figures in segment 260.
- The rendered charts and linked pages were not supplied. Visual correspondence and wording at destinations outside the supplied segments could not be checked.
