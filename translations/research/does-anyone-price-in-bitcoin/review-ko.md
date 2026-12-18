# Translation review: /ko/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `53bb5253b4cef37f0762daa8f8387392335d6b09147eca9fb2fb90045f087e42`; 41869 tokens in, 9487 out; about $0.09.

## Verdict

Only after the fixes below. The main finding needs a clearer comparison between the two rounding measures, and the translation needs to preserve several distinctions about what was measured, what cannot be inferred, and what the authors promised.

## Findings

- **F1** (major, segment 8): “비트코인의 주요 딱 떨어지는 단위보다 달러로 딱 떨어지는 경우가 더 많으며” compares a frequency with units. The finding compares how often the same amounts meet the dollar criterion and how often they meet the main bitcoin criterion.  
  Proposed fix: <b>이제 비트코인 네트워크에 기록된 소액은 비트코인의 주요 단위를 기준으로 딱 떨어지는 경우보다 달러로 딱 떨어지는 경우가 더 많으며, 주된 이유는 비트코인으로 딱 떨어지는 금액이 훨씬 드물어졌기 때문입니다.</b>
- **F2** (major, segment 13): “어느 쪽에서 금액이 더 자주 딱 떨어지는지를 보여 줄 뿐” reduces the measured difference to which side leads. The English says the data show the difference in rounding, including its size, but not its cause.  
  Proposed fix: 데이터는 두 통화로 딱 떨어지는 금액의 비율이 얼마나 다른지를 보여 줄 뿐, 그 차이가 생긴 이유는 알려 주지 않습니다.
- **F3** (major, segment 19): “그날 가격으로 딱 떨어지는 달러 금액” makes the day's price sound as though it determines the round dollar figures. The price is used to convert each output amount before comparing it with those figures.  
  Proposed fix: 파란 선은 그날 가격으로 달러로 환산한 금액이 딱 떨어지는 달러 금액의 1% 이내인 출력을 센 뒤, 우연히 그 범위에 들어올 것으로 예상되는 출력 수를 뺀 값을 나타냅니다.
- **F4** (major, segment 40): “고가와 저가 사이에서 가격이 얼마나 움직였는지” can be read as movement within the day's price range. The chart groups days by the gap between the daily high and low.  
  Proposed fix: 2025년 단순 트랜잭션의 소액 출력(100달러 미만) 중 각 통화로 딱 떨어지는 비율, 일일 고가와 저가의 차이(가격 변동폭) 구간별
- **F5** (major, segment 58): “누군가 머릿속에 둔 통화” means a currency someone has in mind, not the currency they use as a mental unit for thinking about amounts. That distinction is part of the study's limitation.  
  Proposed fix: 금액이 어느 통화로 딱 떨어지는지만으로는 어떤 금액이 가격인지, 사람들이 어느 통화를 기준으로 금액을 생각하는지, 화폐가 어느 발전 단계에 있는지 알 수 없습니다.
- **F6** (major, segment 80): “비트코인 판정 기준” drops what the proposed test would determine: whether an amount is round in bitcoin.  
  Proposed fix: 금액 규모에 따라 비트코인으로 딱 떨어지는지를 판정하는 기준을 조정해 검정해도 같은 양상이 나올까요?
- **F7** (critical, segment 116): “반드시 추가하겠습니다” adds an emphatic guarantee. The English says the statement will be added in a later version without that added emphasis.  
  Proposed fix: 이 연구에 대한 그 설명은 아직 작성되지 않았으며, 이후 버전에 추가할 예정입니다.
- **F8** (major, segment 258): “단순 트랜잭션 집단이 텅 비었을” suggests that no simple transactions remained. The check addresses whether exchanges switching to batches drained outputs from the simple-transaction group.  
  Proposed fix: 거래소가 배치 트랜잭션으로 전환하면서 단순 트랜잭션 집단에서 출력이 대거 빠져나갔을 가능성을 고려해, 통합을 제외한 모든 형태를 합친 것
- **F9** (major, segment 355): “공개된 분석 자료” refers broadly to published analysis materials, including possible inputs. The revision log specifically identifies the study's outputs as the other place where the results had already been published.  
  Proposed fix: 이 표는 이 페이지나 이 연구의 분석 산출물에 이미 공개된 결과를 다시 정리한 것입니다.

## Could not verify

- The rendered charts, downloadable CSVs, and linked materials were not supplied. Their contents and any text not included in the numbered segments could not be checked.
