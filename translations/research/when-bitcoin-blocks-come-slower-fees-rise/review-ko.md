# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `37907f46be37aede320f277f19c64d36cf294aaac8d8610e37f3f51b98643f66`; 28819 tokens in, 9716 out; about $0.08.

## Verdict

Only after the fixes below. The translation preserves the main findings and their qualifications, but several passages leave the measured quantity, the decision rule, or the commitment to retain the current version open to misreading.

## Findings

- **F1** (major, segment 2): “낮은 쪽” does not identify the low-fee-rate end of the market. “반응을 키우는지는 미해결입니다” also adds a directional qualification to the English description’s unqualified “Fullness and pool concentration: unresolved.”  
  Proposed fix: 2016년부터 2024년까지 비트코인 수수료율은 블록 생성 속도가 느릴 때 오르고 빠를 때 내렸으며, 수수료율이 낮은 쪽에서 변화가 가장 컸습니다. 블록 포화와 마이닝 풀 집중도: 미해결.
- **F2** (major, segment 29): “블록이 늦게 오면” can mean that an individual block arrives late. The finding concerns a lower rate of block production, not a block arriving later than expected.  
  Proposed fix: 블록 생성 속도가 느려지면 수수료가 오릅니다
- **F3** (major, segment 71): “더 꽉 찬 블록, 집중도 하한과 상한의 추정치” makes the plotted estimates sound like estimates of fullness or concentration themselves. The chart plots changes in the fee response under those conditions, relative to the usual response.  
  Proposed fix: 평소 수수료 반응 대비 반응 변화의 추정치와 95% 구간을 보여 주는 점 그래프입니다. 항목은 블록이 더 꽉 찬 경우와 집중도 하한 및 상한 시나리오입니다. -25%~+25% 구간에는 음영을 표시했습니다. 어느 구간으로도 해당 질문에 결론을 내릴 수 없습니다.
- **F4** (major, segment 77): “더 꽉 찬 블록, 집중도 하한과 상한의 추정치” again identifies fullness or concentration as the estimated quantities, rather than the changes in the fee response associated with them.  
  Proposed fix: 평소 수수료 반응 대비 반응 변화의 추정치와 95% 구간을 보여 주는 점 그래프입니다. 항목은 블록이 더 꽉 찬 경우와 집중도 하한 및 상한 시나리오입니다. -25%~+25% 구간에는 음영을 표시했습니다. 어느 구간으로도 해당 질문에 결론을 내릴 수 없습니다.
- **F5** (major, segment 101): “용량 제한 가설” can be read as a hypothesis about the protocol’s block-size limit. The prediction being tested concerns miners withholding block space, as described in the preceding sentence.  
  Proposed fix: Replace “용량 제한 가설에서 도출한 검정 가능한 예측 하나” with “채굴자가 블록 공간 공급을 제한한다는 가설에서 도출한 검정 가능한 예측 하나”.
- **F6** (major, segment 103): “블록이 늦게 올 때” can make the 2027 test sound like a test of late individual blocks, rather than a test of whether fees still rise when the block arrival rate falls.  
  Proposed fix: 아직 아무도 본 적 없는 2027년의 기간별 데이터로 검정해도, 블록 생성 속도가 느려질 때 수수료가 여전히 오를까요?
- **F7** (major, segment 120): In “이 검정은 날짜가 붙은 새 버전으로 발표하고, 이 버전은 그대로 남깁니다,” the second “이 버전” can refer to the newly mentioned version. The English promises to retain the current version.  
  Proposed fix: 2027년 검정은 날짜를 명시한 새 버전으로 발표하고, 현재 버전은 그대로 보존합니다.
- **F8** (major, segment 135): “동일 역사 분석” is an opaque calque. It does not clearly convey the methodological limitation that P020 used the same historical data that had already been explored.  
  Proposed fix: 프로토콜 P020은 세 차례 탐색에 사용한 데이터를 다시 분석하는 프로토콜로, 그 탐색을 마친 뒤 동결되었습니다. 네 가지 가설과 각 가설의 판정 규칙을 정합니다.
- **F9** (major, segment 167): “음수 = 제한 예측” does not say that a negative estimate is in the direction predicted by the restriction hypothesis. A negative sign is not itself a prediction that miners restricted space.  
  Proposed fix: Replace “각 집중도 경계별(음수 = 제한 예측)” with “집중도 하한·상한 시나리오 각각에 대해 산출(음수는 블록 공간 공급 제한 가설이 예측하는 방향)”.
- **F10** (critical, segment 180): “수수료 백분위수가 영인” can make the zero-value exclusion rule refer to a percentile of total fees. Here “fee percentile” refers to the fee-rate percentiles defined in segment 179.  
  Proposed fix: 가격 수익률이 없거나 수수료율 백분위수 값이 0인 쌍은 제외합니다.
- **F11** (major, segment 185): In “기울기 2.9 …는 그 범위보다 가파르며, 두 사례가 아니라 아홉 해의 모든 난이도 기간에 걸쳐, 싼 쪽과 비싼 쪽을 따로 측정했습니다,” the nine-year coverage attaches to the separate measurement of the cheap and dear ends. The English explicitly says the median slope was measured over that longer span as well.  
  Proposed fix: 수수료율 중앙값에 대한 기울기 2.9(탄력성 약 0.35에 해당)는 그 범위보다 가파릅니다. 이 기울기는 두 사례가 아니라 아홉 해의 모든 난이도 기간에 걸쳐 추정했으며, 수수료율이 낮은 쪽과 높은 쪽의 반응도 각각 측정했습니다.
- **F12** (major, segment 186): “용량 제한 가설” can suggest a hypothesis about the protocol’s block-size limit, rather than the hypothesis that miners withhold block space.  
  Proposed fix: Replace “용량 제한 가설에서 도출한 검정 가능한 예측 하나” with “채굴자가 블록 공간 공급을 제한한다는 가설에서 도출한 검정 가능한 예측 하나”.
- **F13** (major, segment 205): “수수료 백분위수” can identify the published columns as percentiles of total fees. The measure defined in segment 179 and linked in segment 213 is a fee-rate percentile.  
  Proposed fix: Replace “수수료 백분위수” with “수수료율 백분위수”.

## Could not verify

- Segment 167: The English alone does not establish whether one concentration scenario classified as “opposite” and the other as “no material interaction” together qualify as “not supported.” The Korean allows that combination; the protocol text was not supplied to verify it.
