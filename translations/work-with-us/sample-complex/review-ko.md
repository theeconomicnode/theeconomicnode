# Translation review: /ko/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ced3de3995e241894939cad3df668fca3f8552256dbe5bfde94db6cfc139e7b3`; 24624 tokens in, 10810 out; about $0.08.

## Verdict

Only after the fixes below. The Korean version misstates the total number of reproduced files, several statistical comparisons, and the cutoff in one limitation. It also weakens the repeated finding that almost all of the excess was below $3,000. The chart text and several technical passages need wording that makes clear what was counted, compared, or left open.

## Findings

- **F1** (major, segment 5): The first use of “체인” is not glossed. In the sample’s disclosure, readers unfamiliar with Bitcoin may not know what kind of analysis was not performed.  
  Proposed fix: 고객과 의뢰 내용은 가상이며, 이 샘플을 위해 체인(비트코인 블록체인)을 새로 분석하도록 의뢰하지도, 그런 분석을 수행하지도 않았습니다.
- **F2** (major, segment 7): “더 가깝게 맞춰지나요?” can suggest that the amounts are adjusted to match dollar values. The question is about how closely the recorded amounts line up, not how anyone set them.  
  Proposed fix: 비트코인 금액은 다른 통화의 딱 떨어지는 금액보다 달러로 딱 떨어지는 금액에 더 가까운가요?
- **F3** (critical, segment 14): “딱 떨어지는 유로, 엔, 파운드, 위안 금액보다는 훨씬 더 흔했습니다” compares the raw frequency of round figures across currencies. The English compares how much more common round figures were than nearby amounts within each currency.  
  Proposed fix: 2020년부터 2026년 11월까지 10,000달러 미만의 비트코인 금액을 보면, 딱 떨어지는 달러 금액은 그에 가까운 금액보다 더 흔했습니다. 가까운 금액에 비해 딱 떨어지는 금액이 더 흔한 정도는 유로, 엔, 파운드, 위안보다 달러에서 훨씬 컸습니다.
- **F4** (major, segment 14): “저희의 이전 연구를 되풀이한 것” suggests that the earlier study itself was redone. The English says the result repeats the earlier finding on the same blockchain, which is why it is not new evidence.  
  Proposed fix: 10,000달러 미만의 결과는 같은 체인을 분석한 저희의 이전 연구에서 나온 결과와 같으므로, 새로운 증거가 아니라 일관성 점검입니다.
- **F5** (critical, segment 17): “표 11개, 차트, 결과 파일” assigns 11 to the tables alone. The tables, charts, and results file total 11 files, as segment 142 makes explicit.  
  Proposed fix: 공개된 일별 건수에 동결된 코드를 다시 실행한 결과, 표와 차트, 결과 파일을 합쳐 11개 파일 모두 공개본과 바이트 단위로 일치했습니다.
- **F6** (major, segment 18): “읽을 수 있는 칸” sounds like visually readable cells. The qualification concerns which comparison results can be interpreted, not whether the table is legible.  
  Proposed fix: 유로, 엔, 파운드, 위안에 같은 측정법을 적용했을 때는 패턴이 거의 없거나 전혀 나타나지 않았습니다. 인위적으로 만든 환율과 비교한 결과 중 해석할 수 있는 것에서는 2023년부터 2026년 11월까지의 유로만 근소한 차이로 두드러졌습니다.
- **F7** (critical, segment 18): “대부분” means most, weakening “almost all.”  
  Proposed fix: 달러 초과분은 거의 전부 3,000달러 미만의 금액에서 나타났습니다.
- **F8** (major, segment 20): In standalone alt text, “달러 초과분” can sound like surplus dollars, and “적격 출력에 대한 퍼센트” does not tell a general reader what is being counted or what it is compared with.  
  Proposed fix: 2020년부터 2026년 11월까지 비트코인 금액을 달러로 환산했을 때, 딱 떨어지는 달러 금액 부근에 분석 대상 출력이 주변 금액에서 예상한 것보다 얼마나 더 많았는지 보여 줍니다. 수치는 분석 대상 출력 수 대비 백분율입니다. 3,000달러 미만: 2.81. 3,000~10,000달러: 1.06. 10,000~30,000달러: 1.18(합의한 범위 밖). 30,000달러 이상: 0.04. 10,000달러 미만 전체는 2.72이고 추정 구간은 2.57~2.88입니다.
- **F9** (major, segment 27): “금액 크기별 달러 초과분, 적격 출력에 대한 퍼센트” reads as an unexplained label when the caption is reused. It can be read as a surplus of dollars rather than an excess count relative to nearby amounts.  
  Proposed fix: 비트코인 금액을 달러로 환산했을 때, 딱 떨어지는 달러 금액 부근에 분석 대상 출력이 주변 금액에서 예상한 것보다 얼마나 더 많았는지 금액대별로 보여 줍니다. 수치는 분석 대상 출력 수 대비 백분율이며, 영은 패턴이 없다는 뜻입니다.
- **F10** (critical, segment 27): “대부분” weakens “almost all” to “most.”  
  Proposed fix: 초과분은 거의 전부 3,000달러 미만의 금액에서 나타났습니다.
- **F11** (major, segment 31): “더 가깝게 맞춰지나요?” again suggests adjustment toward a target rather than a comparison of recorded amounts.  
  Proposed fix: <strong>질문.</strong> 비트코인 금액은 다른 통화의 딱 떨어지는 금액보다 달러로 딱 떨어지는 금액에 더 가까운가요? 저희는 이 질문을 다음과 같이 해석합니다. 딱 떨어지는 달러 금액은 그에 가까운 금액보다 더 흔하게 나타나나요? 딱 떨어지는 유로, 엔, 파운드, 위안 금액에서도 같은 현상이 나타나나요?
- **F12** (major, segment 32): In “공개 블록체인, …가 읽은 것으로, 2026년 12월 19일에 발행되었고,” the sentence structure makes it unclear what was published on that date and what comes with the protocol, code, and data. Both refer to the study, not the blockchain.  
  Proposed fix: <strong>근거.</strong> 근거는 저희가 공개 연구에서 읽은 공개 블록체인 데이터입니다. 해당 연구 “Do Bitcoin amounts match round dollar figures, like $50?” [비트코인 금액은 50달러처럼 딱 떨어지는 달러 금액과 일치할까요?]는 2026년 12월 19일에 발행되었으며, 동결된 프로토콜과 코드, 데이터가 함께 제공됩니다.
- **F13** (critical, segment 34): “전체 적격 출력으로 나눈 것” does not specify that the denominator is a count. As an output was defined as an amount, readers could take the denominator to be the combined value of those outputs.  
  Proposed fix: 3~5% 떨어진 구간을 바탕으로 예측한 출력 수를 뺀 뒤, 전체 적격 출력의 개수로 나눈 값입니다.
- **F14** (major, segment 35): “고객의 첫 질문에는 크기 제한이 없었을 수 있습니다” reads as uncertainty about this fictional client’s past question. The English describes a general possibility before a client and researcher agree on a scope.  
  Proposed fix: 고객이 처음 의뢰하는 질문에는 금액 범위가 정해져 있지 않을 수도 있습니다.
- **F15** (major, segment 56): “1,000 sats” is the first use of the unit, but the required gloss is missing. Readers cannot place the eligibility threshold without it.  
  Proposed fix: 출력은 트랜잭션이 만드는 금액으로, 보낸 사람에게 돌아가는 거스름돈도 포함합니다. 분석에는 1,000 sats 이상인 출력 중 OP_RETURN(데이터) 출력이 아닌 것만 포함했습니다. 1 sat은 비트코인의 일억분의 일입니다.
- **F16** (critical, segment 66): “출력과 0.001 BTC의 배수” puts numeric multiples alongside outputs as things being excluded. The rule excludes outputs whose amounts are multiples of 0.001 BTC, as well as outputs near a round dollar amount.  
  Proposed fix: 딱 떨어지는 달러 금액의 5% 이내에 있거나 금액이 0.001 BTC의 배수인 출력은 집계에서 제외하고, 배경 구간에서도 이에 해당하는 부분을 제외합니다. 달러 분석에는 적격 출력을 모두 사용합니다.
- **F17** (major, segment 70): “일괄 처리” on its own can mean generic batch processing, including how the researchers processed the data. Here it refers to grouping multiple payments in one Bitcoin transaction.  
  Proposed fix: 연구에서는 거래소, 지불 서비스, 여러 지불을 한 트랜잭션에 묶는 일괄 처리를 따로 구분하지 않았습니다.
- **F18** (major, segment 72): “그곳에 알려진 인공적 오차” makes the reason for excluding this result hard to identify. The English says the method itself produces a known artefact in the euro result for that period.  
  Proposed fix: 2020~2022년 유로 결과는 보고하지만 해석하지 않습니다. 해당 결과에는 이 방법 때문에 생기는 것으로 알려진 왜곡이 남기 때문입니다.
- **F19** (critical, segment 75): “순 방향은 확립되지 않았습니다” can be read as saying that a forward direction was not established. The limitation is that the overall effect on the estimates is not known to be upward or downward.  
  Proposed fix: 집계에서는 일부 출력을 제외하되 분모에는 포함하면 다른 통화의 추정치가 높아질 수도 낮아질 수도 있으며, 전체적으로 어느 쪽으로 달라지는지는 확립되지 않았습니다.
- **F20** (major, segment 77): “달러 패턴은 … 유지됩니다” suggests that the pattern persists over time. Here “holds” states the result for amounts in the specified range.  
  Proposed fix: <strong>10,000달러 미만에서 달러 패턴이 나타났습니다.</strong>
- **F21** (critical, segment 86): “달러에서 다른 네 통화를 뺀 값” reads as subtraction of currencies. H2 subtracts the signed sum of the other four excess estimates from the dollar excess.  
  Proposed fix: H2: 10,000달러 미만에서 달러 초과분에서 다른 네 통화의 초과분을 부호 그대로 합한 값을 뺀 차이
- **F22** (critical, segment 89): “3,000달러 미만의 달러에서 30,000달러 이상을 뺀 값” reads as subtraction of dollar amounts or cutoffs. H3 subtracts the dollar excess in the higher band from the dollar excess in the lower band.  
  Proposed fix: H3: 3,000달러 미만의 달러 초과분에서 30,000달러 이상의 달러 초과분을 뺀 값
- **F23** (major, segment 92): “영에 닿은 추출” makes the resampled draw itself sound like the quantity compared with zero. The comparison is with the test estimate calculated from each draw.  
  Proposed fix: 어느 시험에서도 재표집으로 얻은 추정치가 영에 이른 적은 없었습니다.
- **F24** (critical, segment 93): “달러의 가까운 건수” does not identify what was counted, and “추가 딱 떨어지는 달러 금액의 약 97%” can be read as a share of monetary value. The figures are counts above expectation, and 97% is a share of those excess counts.  
  Proposed fix: 딱 떨어지는 달러 금액 부근의 관측 건수에서 예상 건수를 뺀 값은 가장 작은 구간에서 55.4백만 건, 나머지 세 구간을 합쳐서는 약 1.7백만 건입니다. 따라서 추정 초과 건수의 약 97%가 3,000달러 미만에 해당합니다. 이 97%는 전체 비트코인 금액의 건수가 아니라 추정 초과 건수에서 차지하는 비중입니다.
- **F25** (critical, segment 93): “패턴의 대부분” again weakens “almost all” to “most.”  
  Proposed fix: 따라서 이 패턴은 거의 전부 3,000달러 미만에서 나타나며, 30,000달러 이상에서는 초과분이 영에 가깝습니다.
- **F26** (critical, segment 97): “추정치가 16개 플라세보 모두보다 크고, 0.1퍼센트포인트 이상일 때” leaves the compared quantity and the threshold’s subject unclear. The rule compares the observed excess estimate with the excess estimates under the 16 placebo rates, and the observed estimate must meet the floor.  
  Proposed fix: 보조 비교 결과는 추정 구간 전체가 영보다 높고, 초과분 추정치가 가상 환율 16개에서 각각 얻은 추정치보다 모두 크며, 그 초과분 추정치가 0.1퍼센트포인트 이상일 때만 신호로 분류합니다.
- **F27** (critical, segment 102): “같은 크기의 플라세보” counts only exact ties. “As large” includes placebo estimates that equal or exceed the observed estimate.  
  Proposed fix: 관측 추정치 이상인 플라세보 수
- **F28** (critical, segment 119): “상한이 하한을 넘음” sounds like the interval’s upper bound exceeds its own lower bound. The floor is the separate minimum for classifying a result as a signature.  
  Proposed fix: 감지되지 않음(추정 구간의 상한은 신호 판정에 필요한 최소 기준을 넘음)
- **F29** (critical, segment 131): “상한이 하한을 넘음” again confuses the signature threshold with the lower end of the interval.  
  Proposed fix: 감지되지 않음(추정 구간의 상한은 신호 판정에 필요한 최소 기준을 넘음)
- **F30** (critical, segment 136): “기술적인 것으로” means technical, not descriptive. The English limits the evidentiary status of these comparisons and says they were not corrected across cells.  
  Proposed fix: 연구는 이 항목들을 관측 결과를 요약하는 용도로만 제시했으며, 여러 항목을 함께 비교하는 데 따른 보정은 하지 않았습니다.
- **F31** (critical, segment 137): “3개가 같은 크기” reports three exact ties. The English says three placebo estimates met or exceeded the yuan estimate, which is why the signal was not counted as detected.  
  Proposed fix: 위안의 추정 구간은 영보다 높지만, 플라세보 16개 중 3개에서 나온 추정치가 위안의 추정치 이상이므로 신호가 감지되지 않은 것으로 해석합니다.
- **F32** (critical, segment 138): “이는 기술적인 것이며” describes the checks as technical rather than descriptive. The point is that these checks summarize results and cannot change the study’s outcome.  
  Proposed fix: 이 점검은 결과를 기술하기 위한 것이며 연구의 결과 판정을 바꿀 수 없습니다.
- **F33** (major, segment 138): “다시 실행하면” frames an actual rerun as a hypothetical. The English reports a completed rerun and the values it produced.  
  Proposed fix: 같은 동결 코드를 사용해 종료일을 2026년 12월 13일로 옮겨 다시 실행한 결과(2,539일), H1은 2.72, H2는 2.47, H3은 2.76이었습니다. 각 값의 변화는 기존 값의 0.4% 미만이었습니다.
- **F34** (major, segment 139): The finding sentence and “far less common” are left in English, although they are not titles or fixed labels. A Korean reader cannot independently see what wording was checked against the numbers.  
  Proposed fix: <strong>표현 점검.</strong> 연구의 발견 문장은 다음과 같습니다. “2020년 이후 10,000달러 미만의 비트코인 금액에서는 딱 떨어지는 달러 금액이 그에 가까운 금액보다 더 흔했고, 딱 떨어지는 유로, 엔, 파운드, 위안 금액은 훨씬 드물었습니다.” 위 수치는 이 문장과 일치합니다. 연구에서 설명하듯, “훨씬 드물었습니다”는 추정치를 비교한 표현이지 각 통화가 얼마나 쓰이는지 순위를 매긴 것이 아닙니다.
- **F35** (major, segment 141): “결과 등급” suggests a grade or rating. The program printed the study’s outcome classification.  
  Proposed fix: 실행 결과로 연구의 결과 분류가 출력되었습니다.
- **F36** (critical, segment 145): “움직일 것이라고” leaves the change sounding like a future event. The English gives a conditional upper bound on how far the edges would move if the bands were recomputed using literal percentages.  
  Proposed fix: 연구에 따르면, 퍼센트를 문자 그대로 적용해 구간을 다시 계산할 경우 바깥 경계가 이동하는 폭은 딱 떨어지는 금액의 사분의 일 퍼센트를 넘지 않을 것입니다.
- **F37** (major, segment 148): “누가 무엇으로 생각하는지” and “어떤 상품이 무엇으로 가격이 매겨졌는지” obscure the reference to currencies. The second clause can also sound as if the question is which goods were priced.  
  Proposed fix: 사람들이 어디에 사는지, 어느 통화를 기준으로 생각하는지, 상품 가격이 어느 통화로 매겨졌는지는 알 수 없습니다.
- **F38** (critical, segment 150): “30,000달러 이상” includes the cutoff, whereas “above $30,000” excludes it. “달러 패턴이 드물다” also suggests an infrequent occurrence rather than a pattern that is nearly absent, and “무엇으로” obscures the reference to denomination.  
  Proposed fix: 30,000달러를 초과하는 금액이 어느 통화를 기준으로 정해졌는지는 알 수 없습니다. 이 범위에서 달러 패턴이 거의 나타나지 않는다는 사실만으로는 그 통화를 판단할 수 없습니다.
- **F39** (major, segment 152): “더 시험할 수 있는 것” asks what else can be tested. The heading asks what would let the researchers test the question further.  
  Proposed fix: 7. 이 질문을 더 검증하려면
- **F40** (major, segment 153): “지갑들의 금액” can be read as wallet balances, not amounts created by wallets. “기본값과 함께 달라질 것입니다” can also imply that changing defaults would change users and services, rather than that these differ across the wallets being compared.  
  Proposed fix: 두 요인을 구분하려면 기본 통화가 서로 다른 지갑에서 생성된 금액을 비교해야 합니다. 그렇게 비교하더라도 지갑의 기본 통화뿐 아니라 사용자와 서비스도 서로 다를 것입니다.
- **F41** (major, segment 154): “더 작은 단계” does not convey that the study proposes a more limited follow-up than the wallet comparison. “결제 서비스에서 얼마나 오는지” also leaves unclear what share the follow-up would estimate.  
  Proposed fix: 이 보고서의 질문에는 범위가 더 좁은 후속 검증도 도움이 될 것입니다. 연구가 다음 검증 과제로 제시한 것은 딱 떨어지는 달러 금액이 달러 환율의 등락을 따라 나타나는지, 그리고 달러 패턴이 달러로 청구된 금액을 환산하는 지불 서비스에서 어느 정도 비롯되는지입니다.
- **F42** (critical, segment 159): “동료 검토” can mean an informal check by colleagues. The disclosure specifically rules out formal peer review, for which the glossary gives “동료 심사.”  
  Proposed fix: 이 연구는 외부 AI 검토를 받았으며, 동료 심사를 받은 것은 아닙니다.

## Could not verify

- Whether the cited study has an existing published Korean title or an approved Korean rendering of its exact outcome label; neither was supplied.
