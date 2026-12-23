# Translation review: /ko/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `163ec0a9ef5c4aa0783eab41c4322fcec94d99e549e8e9d0dc239e5aafe5a9a3`; 26977 tokens in, 11577 out; about $0.17.

Segments reviewed this round: [5, 6, 7, 15, 16, 17, 23, 24, 27, 33, 39, 43, 53, 56, 61, 66, 69, 76, 79, 80, 90, 95, 102, 118, 120, 122, 125, 126, 130, 131, 133, 134, 135, 139, 141, 145, 148, 155, 158, 169, 173, 186, 193, 199, 296, 297, 299, 300, 301, 304, 312, 315, 318, 329, 349, 364, 365, 366, 369, 370, 373, 397] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The supplied Korean segments need corrections to the comparison units, the interpretation of several results, and the scope of some methodological limitations before they can be published as a labelled translation.

## Findings

- **F1** (major, segment 6): “이런 거래가 수백만 건” makes the examples explicitly a count of transactions. The English refers back to examples like the recorded amount in the preceding paragraph; the study counts amounts, not transactions.  
  Proposed fix: 앞과 같은 사례가 수백만 건 있다고 상상해 보십시오. 그런 사례를 모아 보면 50달러나 100유로처럼 특정 통화로 딱 떨어지는 금액이 기록에 지문과 비슷한 작은 흔적을 남길 수 있습니다.
- **F2** (major, segment 23): “우연으로 예상되는 수를 넘어 딱 떨어진 금액” can read as if individual amounts exceeded an expected value. The English compares counts and says that the dollar accounted for most of the excess across the five currencies.  
  Proposed fix: 한 가지 단서가 있습니다. 2020년부터 2026년 11월까지 달러, 유로, 엔, 파운드, 위안에서 딱 떨어지는 금액의 개수를 우연만으로 예상되는 개수와 비교했더니, 전체 초과분의 대부분은 달러로 딱 떨어지는 금액에서 나왔습니다.
- **F3** (major, segment 27): The standalone alt text defines the plotted values as “예상되는 수를 넘는 … 초과분”, a count above expectation, then gives two negative values. It needs to identify the values as differences that can be positive or negative.  
  Proposed fix: 막대 차트입니다. 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 비교했습니다. 딱 떨어지는 금액의 실제 개수에서 주변 금액을 바탕으로 예상한 개수를 뺀 차이는 금액 100개당 달러 2.57개, 유로 0.19개, 위안 0.15개(차이가 너무 작아 확신할 수 없음), 엔 −0.01개, 파운드 −0.09개입니다. 엔과 파운드에서는 예상보다 많이 나타나지 않았습니다.
- **F4** (major, segment 33): The standalone alt text defines the plotted values as “예상되는 수를 넘는 … 초과분”, a count above expectation, then gives two negative values. It needs to identify the values as differences that can be positive or negative.  
  Proposed fix: 막대 차트입니다. 2023년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 비교했습니다. 딱 떨어지는 금액의 실제 개수에서 주변 금액을 바탕으로 예상한 개수를 뺀 차이는 금액 100개당 달러 2.57개, 유로 0.19개, 위안 0.15개(차이가 너무 작아 확신할 수 없음), 엔 −0.01개, 파운드 −0.09개입니다. 엔과 파운드에서는 예상보다 많이 나타나지 않았습니다.
- **F5** (major, segment 39): “가상의 환율과 견주면” appears to compare 0.19 with exchange rates themselves, not with the estimates produced using those rates. “3개가 그만큼 나왔기” can also be read as three exact matches rather than three estimates at least as large.  
  Proposed fix: 유로의 0.19는 가상의 환율을 적용해 얻은 값들과 견주면 조금 눈에 띕니다. 위안의 0.15는 그렇지 않습니다. 위안에 적용한 가상의 환율 16개 중 3개에서 0.15 이상의 값이 나왔습니다.
- **F6** (major, segment 43): “2020년~2026년 십일월” makes the compact period label look like a full-year range followed by a detached month. It also spells out the numeric month instead of marking November clearly as the end of the pooled period.  
  Proposed fix: 2020년부터 2026년 11월까지(기간 통합)
- **F7** (major, segment 56): In this standalone alt text, “금액 규모별로 100개당 … 더 많은 수” makes it hard to tell that each value is the difference from the expected count per 100 amounts within that particular size group.  
  Proposed fix: 2020년부터 2026년 11월까지의 비트코인 금액을 규모별로 나눈 막대 차트입니다. 각 규모에서 금액 100개당 달러로 딱 떨어지는 금액이 우연만으로 예상되는 것보다 얼마나 많았는지 보여 줍니다. 3,000달러 미만은 2.81개, 3,000~10,000달러는 1.06개, 10,000~30,000달러는 1.18개, 30,000달러 이상은 0.04개입니다.
- **F8** (major, segment 61): In this standalone alt text, “금액 규모별로 100개당 … 더 많은 수” makes it hard to tell that each value is the difference from the expected count per 100 amounts within that particular size group.  
  Proposed fix: 2020년부터 2026년 11월까지의 비트코인 금액을 규모별로 나눈 막대 차트입니다. 각 규모에서 금액 100개당 달러로 딱 떨어지는 금액이 우연만으로 예상되는 것보다 얼마나 많았는지 보여 줍니다. 3,000달러 미만은 2.81개, 3,000~10,000달러는 1.06개, 10,000~30,000달러는 1.18개, 30,000달러 이상은 0.04개입니다.
- **F9** (major, segment 102): “달러 수준” can mean the level or value of the dollar itself. Here it means the estimated excess of round-dollar amounts, remeasured for consistency.  
  Proposed fix: 달러로 딱 떨어지는 금액의 초과분은 추정량을 다듬어 다시 측정했습니다. 이는 결과의 일관성을 점검하기 위한 것입니다.
- **F10** (critical, segment 120): “알려진 인공적 편향” calls the known estimator artefact a bias. The English identifies a known effect of the method and does not classify it as bias here.  
  Proposed fix: 2020–22년의 유로는 그 구간에서 측정 방법 자체가 만들어 내는 효과가 알려져 있어 해석하지 않습니다.
- **F11** (major, segment 126): “달러 수준” can mean the value of the dollar, and “같은 체인 … 에서 … 에 발표된” can attach the blockchain to publication rather than to the repeated measurement. H1 repeats an earlier measure on the same blockchain; it does not say the earlier result was published on-chain.  
  Proposed fix: <b>이전 연구와 겹치는 부분:</b> 달러로 딱 떨어지는 금액의 초과분(H1)은 <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [비트코인으로 가격이 매겨진 것이 있을까, 아니면 모두 달러일까?]에 발표된 측정을 같은 체인(비트코인 블록체인)에서 되풀이한 것입니다. 이번에는 추정량을 다듬고 단순 트랜잭션 대신 모든 출력을 대상으로 했으므로, 이는 새로운 증거가 아니라 일관성을 점검한 것입니다.
- **F12** (major, segment 135): “플라시보 통화 16개를 모두 … 웃돌았습니다” can sound like a comparison with 16 other currencies rather than with 16 estimates produced using invented comparison rates.  
  Proposed fix: 2023–26년 10,000달러 미만의 유로 추정치는 0.19퍼센트포인트(0.12~0.27)로, 가상의 비교 환율 16개에서 나온 추정치를 모두 웃돌았고 0.1퍼센트포인트 하한도 넘었습니다.
- **F13** (major, segment 141): The heading “달러 제외” suggests the dollar itself is excluded, rather than that dollar-round amounts are set aside when measuring the other currencies. “등가 부근” also obscures the concrete example that the euro and dollar were nearly equal in value.  
  Proposed fix: <b>다른 통화의 계산에서 달러로 딱 떨어지는 금액 빼기.</b> … 이는 2022년 유로와 달러의 가치가 거의 같았던 때처럼, 달러에 대한 환율이 딱 떨어지는 비율에 가까울 때 가장 중요합니다.
- **F14** (major, segment 145): “근접 구간이 … 경계에 걸칠 수” limits the bin-edge qualification to the near band; the English says “a band”. Also, “구간도 그에 맞게 가립니다” can sound like hiding data rather than excluding the affected portions of the measurement bands.  
  Proposed fix: “근접 구간이 규모 구간의 경계에 걸칠 수 있으므로”를 “계산에 쓰는 구간이 규모 구간의 경계에 걸칠 수 있으므로”로 바꾸고, “구간도 그에 맞게 가립니다”를 “계산에 쓰는 구간에서도 그에 해당하는 부분을 제외합니다”로 바꿉니다.
- **F15** (major, segment 155): “금액이 몇 개인지 물었습니다” reads as if the researchers asked someone for a count. In context, “we asked how many” describes checking the converted amounts themselves.  
  Proposed fix: 그런 다음 20, 50, 100, 250처럼 딱 떨어지는 숫자에서 1% 이내에 들어오는 금액이 몇 개인지 살펴보았습니다.
- **F16** (critical, segment 158): “유로 가격 책정이 없는 합성 데이터” can mean synthetic data in which the euro itself has no price. The limitation is that the method can produce an apparent euro excess even when nothing is priced in euros.  
  Proposed fix: 2020–22년 유로 결과는 해석할 수 없다고 미리 밝혀 두었습니다. 가격을 유로로 매긴 경우가 전혀 없는 합성 데이터에서도 이 방법을 쓰면 그 구간에 최대 0.18퍼센트포인트의 초과분이 나타나기 때문입니다.
- **F17** (major, segment 186): “실제 추정치 이상인 플라시보 수” leaves it unclear what about each placebo is as large as the observed estimate. The column counts comparison rates whose resulting estimates meet that threshold.  
  Proposed fix: 실제 환율을 적용한 추정치 이상의 값이 나온 가상 환율 수
- **F18** (critical, segment 193): “알려진 인공적 편향” labels the estimator artefact a bias, a stronger and more specific diagnosis than the English gives as the reason for not interpreting the result.  
  Proposed fix: 해석하지 않음(추정 방법 자체가 만들어 내는 것으로 알려진 효과 때문이며, 프로토콜에 명시됨)
- **F19** (critical, segment 199): “알려진 인공적 편향” labels the estimator artefact a bias, a stronger and more specific diagnosis than the English gives as the reason for not interpreting the result.  
  Proposed fix: 해석하지 않음(추정 방법 자체가 만들어 내는 것으로 알려진 효과 때문이며, 프로토콜에 명시됨)
- **F20** (critical, segment 296): “이 구간들에 걸친 다중 검정 보정” points back to the 95% intervals. The English says no multiple-testing correction was applied across the table cells, which are combinations of currency, period and size.  
  Proposed fix: 표의 통화·기간·규모 조합 전체에 대해 다중 검정 보정을 하지 않았습니다. 이 결과는 관찰된 양상을 보여 주는 데 그칩니다.
- **F21** (major, segment 297): “3개가 그만큼 크므로” can be read as three estimates of exactly the same size. The count is of placebo estimates at least as large as the yuan estimate, which is why the result is classified as not detected.  
  Proposed fix: 그러나 가상의 비교 환율 16개 중 3개에서 위안 추정치 이상의 값이 나왔으므로(가상의 비교 환율에서 나온 값의 범위는 −0.262~0.394), “감지되지 않음”으로 판단합니다.
- **F22** (major, segment 299): “측정을 더 엄격하게 한 판” does not clearly identify a stricter version of the measure, and “유지되지 않을 수도” leaves unclear what was not expected to hold: whether the euro would meet the signature rule.  
  Proposed fix: 1% 표본을 탐색할 때 더 엄격한 측정 방식(뚜렷한 비교 기준을 얻을 수 있는 딱 떨어지는 지점만 세는 방식)을 적용했더니 유로의 추정치가 가상의 비교 환율에서 나온 값의 범위 안에 들어갔습니다. 그래서 유로가 신호 규칙을 충족하지 못할 수도 있다고 예상했습니다. … 더 엄격한 측정 방식은 확인 데이터에 다시 적용하지 않았습니다.
- **F23** (major, segment 312): The standalone alt text drops the fact that the dollar and euro series are lines. It also gives the euro's “0.4 아래” without clearly carrying over the per-100 unit or saying what the excess is above.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 연도별로 보여 주는 차트입니다. 달러 선은 딱 떨어지는 금액이 예상보다 금액 100개당 1.9~3.2개 더 많아 해마다 뚜렷이 0 위에 있습니다. 유로 선은 금액 100개당 0.4개 미만이며, 2020~2022년의 점은 불안정해 신뢰하기 어렵습니다.
- **F24** (major, segment 315): The standalone alt text drops the fact that the dollar and euro series are lines. It also gives the euro's “0.4 아래” without clearly carrying over the per-100 unit or saying what the excess is above.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 연도별로 보여 주는 차트입니다. 달러 선은 딱 떨어지는 금액이 예상보다 금액 100개당 1.9~3.2개 더 많아 해마다 뚜렷이 0 위에 있습니다. 유로 선은 금액 100개당 0.4개 미만이며, 2020~2022년의 점은 불안정해 신뢰하기 어렵습니다.
- **F25** (major, segment 329): “군집 분류” conflates clustering with classification, and “딱 떨어지는 금액의 정도” leaves it unclear whether the stablecoin study measured the size of the amounts or how often they were round. “검색이 철저하지는 않았으므로” also suggests a lack of care rather than a search that was not exhaustive.  
  Proposed fix: “군집 분류의 경험적 방법”을 “군집화에 쓰는 경험칙”으로, “달러 토큰에서 달러로 딱 떨어지는 금액의 정도를 측정했으며”를 “달러 토큰에서 달러로 딱 떨어지는 금액이 얼마나 자주 나타나는지 측정했으며”로 바꿉니다. 마지막 문장은 “관련 문헌을 빠짐없이 조사한 것은 아니므로, 이 연구가 최초라고 주장하지 않습니다.”로 바꿉니다.
- **F26** (major, segment 349): “실제 환율의 추정치” can be read as an estimate of the real exchange rate. The label counts invented rates that produced a rounding estimate at least as large as the one produced using the real rate.  
  Proposed fix: 실제 환율을 적용한 추정치 이상의 값이 나온 가상 환율 수
- **F27** (critical, segment 364): “가려낼 수 있는 패턴이 아닙니다” sounds as if the yuan pattern is inherently undetectable. The English says this study could not distinguish it. “3개가 그만큼 나왔습니다” also leaves open whether the three estimates were exact matches rather than at least as large.  
  Proposed fix: 위안의 0.15%에서는 패턴을 가려낼 수 없었습니다(가상의 환율 16개 중 3개에서 0.15% 이상의 값이 나왔습니다).
- **F28** (major, segment 366): “금액은 매년 우연을 웃돌았습니다” and “우연으로 기대되는 것을 넘어 딱 떨어진 비중” do not distinguish the amounts themselves from the measured difference between the observed and expected shares.  
  Proposed fix: <b>달러로 딱 떨어지는 금액은 해마다 예상보다 많았습니다.</b> 점 하나는 한 해에 딱 떨어진 금액의 실제 비중에서 우연만으로 예상한 비중을 뺀 값입니다.
- **F29** (critical, segment 369): “지출(옮겨졌다는 뜻)” imports the glossary definition of an on-chain spend into a sentence that specifically distinguishes movements from actual spending. It reverses the point of the limitation.  
  Proposed fix: 소액이라고 해서 반드시 실제 지불에 쓰인 것은 아닙니다. 거스름돈, 출금, 같은 사람이 소유한 지갑 사이의 이체도 포함됩니다.
- **F30** (critical, segment 369): “30,000달러 이상” includes amounts of exactly $30,000. This sentence in the English says “above $30,000”.  
  Proposed fix: <span data-ten-own>30,000달러</span>를 초과하는 금액에서 달러 패턴이 거의 나타나지 않는다고 해서, 그 금액이 어떤 단위로 정해졌는지 알 수 있는 것은 아닙니다.
- **F31** (major, segment 370): “데이터가 보여 주지 않는 방향으로 바꿀 수 있습니다” can imply a shift in an unobserved direction rather than that the data do not establish which way the amounts may shift. “지갑 시대” is also an unexplained calque that obscures the periods being compared.  
  Proposed fix: 거스름돈, 수수료 공제, 일괄 처리, 거래소 출금 규칙에 따라 어떤 금액이 나타나는지가 달라질 수 있지만, 변화의 방향은 데이터로 알 수 없습니다. 우리는 그런 서비스를 따로 분리하지 않았습니다. 사용되는 지갑이 달랐던 시기마다 수수료 수준과 트랜잭션 구성이 달랐을 수도 있으며, 이 역시 검정하지 않았습니다.
- **F32** (critical, segment 373): “탐색 표본 밖 데이터의 99%” means 99% of the data outside the discovery sample. The English means the remaining 99% of the full data, all of it outside the discovery sample.  
  Proposed fix: 탐색 표본을 제외하고 남은 전체 데이터의 99%에, 데이터를 살펴보기 전에 정한 규칙을 적용했더니 2023~2026년 유로 추정치는 가상의 환율을 적용한 결과와 구별됐지만, 그 차이는 작았습니다. 더 엄격한 측정 방식은 이 데이터에 다시 적용하지 않았습니다.
- **F33** (major, segment 397): “이 증명은 … 비트코인 블록 979,624에 기록되었습니다” says the proof itself was recorded in the block. The English says the block attests to the proof, not that it contains the proof.  
  Proposed fix: 이 증명의 타임스탬프는 비트코인 블록 979,624로 확인되며, 그 시점은 단 한 번의 확인 실행 약 세 시간 전입니다.
- **F1@r1** (major, segment 2): The standalone description leaves “트랜잭션” unexplained and “달러를 가리킵니다” makes a finding from a completed period read like a current generalization.  
  Proposed fix: 2020년부터 2026년까지 비트코인 트랜잭션(공개 장부에 기록되는 거래 단위) 약 십억 건을 살펴본 결과, 딱 떨어지는 금액이 몰리는 양상은 주로 미국 달러에서 나타났습니다. 엔, 파운드, 위안에서는 그런 패턴이 감지되지 않았습니다.

## Could not verify

- The supplied segments do not include the destination heading for “방법과 전체 결과” in segment 80, so an exact match to the Korean heading could not be checked.
- The omitted segments were outside this follow-up. Page-wide first-use glosses and terminology consistency with those segments could not be rechecked.
- The material does not identify every segment reused independently or provide the rendered charts, so standalone checks were limited to the identifiable labels and chart text supplied.
