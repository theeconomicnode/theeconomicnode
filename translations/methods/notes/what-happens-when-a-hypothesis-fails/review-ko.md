# Translation review: /ko/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `19e989cb6ae2842f6b9d429dbc10658dddcb5aef1fdf4817e0372d1de5e8671e`; 6610 tokens in, 4563 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to make clear that the observed result, not the prediction itself, went in the opposite direction; that the rounding comparisons concern frequency; and that prior exploratory observations are disclosed in the follow-up protocol. The correction-file paragraph also adds a sentence with an unclear referent.

## Findings

- **F1** (major, segment 15): “반대로 나온 예측” can be read as a prediction that went against another prediction. The English refers to a prediction whose observed result went in the opposite direction.  
  Proposed fix: 결과가 예측과 반대로 나온 사례
- **F2** (major, segment 20): “달러로 딱 떨어지는 금액이 앞섭니다” makes it sound as though the dollar amounts are larger. “비트코인이 여전히 앞섭니다” likewise leaves the basis of comparison unstated. The findings compare how often small outputs meet the respective rounding criteria.  
  Proposed fix: 10,000 sats의 정확한 배수를 기준으로 하면, 2025년 소액 출력에서는 달러로 딱 떨어지는 경우가 비트코인으로 딱 떨어지는 경우보다 더 많습니다. 더 세밀한 비트코인 기준인 1,000 sats의 배수를 적용하면, 비트코인으로 딱 떨어지는 경우가 여전히 더 많습니다.
- **F3** (major, segment 24): The added sentence “이것은 재실행이 아닙니다” leaves “이것” open to interpretation. The English applies the no-rerun qualification specifically to the separate correction file, and the preceding Korean sentence already says this.  
  Proposed fix: 마지막 문장 “이것은 재실행이 아닙니다.”를 삭제합니다.
- **F4** (major, segment 25): “실행 전에 동결하고 탐색에서 이미 본 것을 밝히며” says that prior exploratory observations are disclosed, but leaves open where. The English specifies that the protocol itself records them and is frozen before the test is run.  
  Proposed fix: 새 질문은 별도의 프로토콜에 따라 검정합니다. 이 프로토콜에는 탐색에서 이미 본 내용을 명시하며, 검정을 실행하기 전에 프로토콜을 동결합니다. 이 검정은 원래 검정이 아니라 후속 검정으로 보고합니다.

## Could not verify

Nothing listed.
