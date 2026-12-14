# Translation review: /ko/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `6628dddbf5c524826bf2d9f824ad3e52ddb17ab4497d9ee3c7e99ade895e85fd`; 6727 tokens in, 5214 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish the chance-adjusted share of outputs near round dollar amounts from exact dollar roundness, clarify which columns to sum, and preserve the instructions for exploratory analysis and reporting discrepancies.

## Findings

- **F1** (major, segment 18): “가장 큰 딱 떨어지는 단위” does not clearly say that the unit must divide the individual output amount. “10,000 이상 열들의 합” also leaves unclear whether 10,000 refers to the units represented by the columns or to the counts in them.  
  Proposed fix: <code>btc_round_*</code> 열들은 상호 배타적입니다. 각 출력은 그 금액이 나누어떨어지는 집계 단위 중 가장 큰 단위에 해당하는 열에서 한 번만 셉니다. "10,000 sats의 배수"는 10,000 sats 이상의 단위에 해당하는 열의 건수를 합한 것이고, "1,000 sats의 배수"는 여기에 <code>btc_round_1000</code> 열의 건수를 더한 것입니다.
- **F2** (critical, segment 19): “달러 기준 딱 떨어짐은 우연에 대해 보정합니다” makes exact dollar roundness sound like the quantity being corrected. The correction applies to the share of outputs near round dollar amounts, not just exact matches.  
  Proposed fix: 달러 기준으로 딱 떨어지는 금액에 가까운 출력의 비중을 구할 때는 우연의 영향을 보정합니다. 일부 금액은 우연히 그런 값에 가까워지기 때문에 순비중은 <code>(usd_near − usd_bg / 2) / n</code>입니다.
- **F3** (critical, segment 22): “3.9%는 달러 기준으로 딱 떨어졌고” presents 3.9% as a share of exact matches. F1 uses the chance-adjusted share near round dollar amounts defined above.  
  Proposed fix: 연구 #1의 발견 F1은 다음과 같습니다. "2025년 단순 트랜잭션의 소액 출력(100달러 미만) 중 달러 기준으로 딱 떨어지는 금액에 가까운 출력의 비중은 우연에 의한 비중을 빼면 3.9%였고, 10,000 sats의 배수인 출력의 비중은 2.0%였다." 발견 N1은 5.6%가 1,000 sats의 배수였다고 덧붙입니다. 아래의 각 예제는 이 세 숫자를 모두 재현합니다.
- **F4** (major, segment 33): “새로운 구분” can read as a new classification rather than a new slice of the data, obscuring the scope of the caution. “확인 실행” also does not clearly identify the run as the analysis used for confirmation.  
  Proposed fix: <b>데이터를 새 기준으로 나누어 살펴보는 것은 탐색적 분석입니다.</b> 연구의 검정은 확인 분석을 실행하기 전에 정해 두었습니다.
- **F5** (major, segment 36): “결과를 재현했는데 다른 답이 나왔다면” says the result was successfully reproduced even though the answer differed. The reporting condition is that recalculating the result yields a different answer.  
  Proposed fix: 데이터에서 문제를 발견하거나, 결과를 다시 계산했는데 다른 답이 나왔다면 <a href="/challenge/">알려 주세요</a>.

## Could not verify

- The runnable examples referred to in the text were not supplied, so their code and reported outputs could not be checked from the segments.
