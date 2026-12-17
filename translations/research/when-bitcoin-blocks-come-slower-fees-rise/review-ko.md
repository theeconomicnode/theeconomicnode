# Translation review: /ko/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `77ba606f654e41efdc98b128ff74c6c8339df212a1132f52c676a9d840db3683`; 28062 tokens in, 8103 out; about $0.07.

## Verdict

Only after the fixes below. The Korean needs to preserve the distinction between miners withholding some block space and miners offering none, make the fee-rate measurements explicit, and retain the timing and evidentiary limits of the tests.

## Findings

- **F1** (major, segment 2): The standalone description omits “Bitcoin.” Also, “블록 포화와 풀 집중도의 영향은 미해결입니다” does not specify that the open question is whether either condition strengthens the observed response.  
  Proposed fix: 2016~2024년 비트코인 수수료율은 블록 생성 속도가 느려질 때 오르고 빨라질 때 내렸으며, 수수료율이 낮은 쪽에서 변화가 가장 컸습니다. 블록이 꽉 찼을 때나 채굴이 소수의 마이닝 풀에 집중됐을 때 이 반응이 더 강해지는지는 아직 결론이 나지 않았습니다.
- **F2** (major, segment 13): “개별 풀이 블록 공간을 내놓지 않고 있을” can be read as individual pools offering no space. The limitation concerns pools withholding available capacity, even if they still include transactions.  
  Proposed fix: 개별 마이닝 풀이 사용 가능한 블록 공간을 일부러 덜 제공할 가능성도 배제하지 않습니다.
- **F3** (major, segment 63): “채굴자가 공간을 내놓지 않는 시장” can suggest a market in which miners supply no space, rather than one in which they restrict supply. That distinction matters to the explanation of why the cheapest transactions would be affected first.  
  Proposed fix: 채굴자가 블록 공간 공급을 일부러 줄이는 시장에서도 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받기 때문입니다.
- **F4** (major, segment 67): “수수료를 올리려고 공간을 내놓지 않는다면” can be read as withholding all capacity, rather than limiting the amount of space supplied to raise fees.  
  Proposed fix: 채굴자가 수수료를 올리려고 블록 공간 공급을 줄인다면
- **F5** (critical, segment 86): In “수수료가 대부분 지갑들이 흔히 내는 가장 낮은 수준에 머물렀습니다,” “대부분” reads as modifying “지갑들이,” adding a claim about most wallets. In English, “mostly” describes how often middle-of-market fees sat at the floor.  
  Proposed fix: 2025년과 2026년에는 시장 중간의 수수료가 지갑이 흔히 내는 최저 수준에 대체로 머물렀습니다.
- **F6** (major, segment 91): “채굴자나 풀이 공간을 내놓지 않는 것” can suggest that miners or pools offer no space. The alternative explanation is that they offer less space than they could.  
  Proposed fix: 채굴자나 마이닝 풀이 블록 공간 공급을 일부러 줄여도 수수료가 오르고 수수료율이 가장 낮은 트랜잭션이 먼저 영향을 받을 수 있습니다.
- **F7** (major, segment 106): “큰 트랜잭션일수록 총액을 더 많이 냅니다” can be read as saying that a transaction transferring more bitcoin pays a greater total amount. The comparison concerns the block space used and the total fee paid.  
  Proposed fix: 수수료율이 같으면 블록 공간을 더 많이 쓰는 트랜잭션이 총수수료를 더 많이 냅니다.
- **F8** (major, segment 109): “채굴자가 공간을 내놓지 않는다” can be read as offering no space. The question is whether miners deliberately limit the amount of space they offer.  
  Proposed fix: 이 연구는 채굴자가 블록 공간 공급을 일부러 줄인다는 것을 보여 주나요?
- **F9** (critical, segment 116): In “별도의 실행 스크립트와 그 기간을 보기 전에 정한 규칙,” the timing condition applies only to the rules. The English, read with segment 136, also commits to preparing the dedicated runner before the 2027 periods are examined.  
  Proposed fix: 2027년 기간을 대상으로 하는 검정의 전용 실행 스크립트와 규칙은 해당 기간의 데이터를 살펴보기 전에 확정합니다. 이 검정은 날짜를 명시한 새 버전으로 발표하고, 이 버전은 그대로 보존합니다.
- **F10** (major, segment 136): “싼 쪽 빼기 비싼 쪽 및 상대적 블록 포화의 구간” can be read as intervals for fee levels or fullness itself. These intervals concern contrasts between estimated slopes.  
  Proposed fix: 수수료율이 낮은 쪽과 높은 쪽의 기울기 차이에 대한 구간, 그리고 블록 포화에 따른 기울기 차이를 중앙값 기울기 대비 비율로 나타낸 추정치의 구간
- **F11** (major, segment 139): “수수료가 낮은 트랜잭션이 블록에 포함되지 않으면” drops “confirmed” and obscures the change in the mix of transactions included in confirmed blocks. The mechanism does not require low-fee transactions to disappear altogether.  
  Proposed fix: 아무도 입찰가를 바꾸지 않아도 확정된 블록에 포함되는 저수수료 트랜잭션이 줄면 블록의 p10이 오를 수 있으므로, 입찰과 선별은 모두 가능한 메커니즘입니다.
- **F12** (critical, segment 141): “가격 재조정” can be read as a change in the bitcoin price rather than fee repricing. More importantly, “그중 일부는 주로 싼 쪽에 작용합니다” states an effect as fact, while the English presents it as an untested possibility.  
  Proposed fix: 지갑의 기본 수수료 설정과 수수료 재조정, 거래소의 일괄 처리와 서비스 수요, 수수료 올리기(fee-bumping)와 패키지 선택, 그리고 SegWit 같은 프로토콜 변경은 확정된 트랜잭션의 수수료율 구성이나 블록 하나에 담기는 양을 바꿀 수 있습니다. 이러한 요인 중 일부는 주로 수수료율이 낮은 쪽에 영향을 줄 수 있습니다.
- **F13** (major, segment 146): “블록 중앙값 수수료율” does not clearly identify the period-level median of block medians, and “하루 블록 수의 로그 포인트당” does not make clear that the coefficient is for a change between consecutive periods.  
  Proposed fix: 2016–2024년에는 연속된 난이도 기간 사이에 하루 블록 수가 로그 척도에서 변할 때, 그 변화의 로그 포인트당 기간별 수수료율 중앙값(블록별 중앙값을 다시 중앙값으로 요약한 값)이 -2.89 로그 포인트 변했습니다(-3.62~-1.82). 가격 수익률을 통제한 값입니다.
- **F14** (critical, segment 172): “기술적” reads as “technical” and does not preserve the qualification that the 2025–26 analysis is descriptive only.  
  Proposed fix: <b>2025–26년(수수료 하한, 기술 통계로만 제시):</b>
- **F15** (critical, segment 175): “트랜잭션 가중치를 기준으로 산출한 수수료율의 10번째, 50번째, 90번째 백분위수” can be read as calculating fee rates from transaction weights and then taking ordinary percentiles across transactions. The percentile positions are defined by cumulative block weight. “그 블록들의 중앙값” also leaves unclear which block-level value is aggregated.  
  Proposed fix: <b>수수료율:</b> getblockstats 수수료율 백분위수(Bitcoin Core에서 coinbase를 제외하고 수수료율 순으로 누적한 블록 가중치의 10번째, 50번째, 90번째 백분위에 해당하는 수수료율, 단위는 sat/vB). 트랜잭션이 두 개 미만인 블록은 제외합니다. 각 백분위에 대한 기간 값은 그 기간에 포함된 블록들의 해당 백분위수 수수료율을 구한 뒤 그 중앙값을 취한 것입니다.

## Could not verify

- Segment 163: Without the full P020 decision rule, the English does not establish whether a mixed pair—one bound classified as opposite and the other as having no material interaction—counts as “not supported.” The Korean permits that reading.
