# Translation review: /ko/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `42fa5de12e76880ad86fba60e35ee1152e8e9c9470fd09e7dfe0628577d1c164`; 8035 tokens in, 3772 out; about $0.03.

## Verdict

Only after the fixes below. The translation narrows what readers are invited to explore and which unsupported attributions the study page takes precedence over. The caveats about the prefill links and the number checker also need clarification.

## Findings

- **F1** (major, segment 12): "연구가 검정하지 않은 것" narrows "something the study didn't test" to something not subjected to a formal statistical test. The English also covers periods, payment sizes and counting methods the study did not examine.  
  Proposed fix: 다른 연도, 다른 지불 규모, 다른 집계 방식 등 연구에서 분석해 보지 않은 것을 살펴봐 달라고 요청해 보세요.
- **F2** (major, segment 31): "공식 기능도 아니어서" presents the links' unofficial status as the reason they may change or stop working. The English states both facts without asserting that causal link.  
  Proposed fix: 프롬프트를 미리 채워 주는 이 링크는 어느 서비스에서도 공식 기능이 아니며, 변경되거나 작동을 멈출 수 있습니다.
- **F3** (major, segment 46): "정당한 숫자" does not clearly convey the false-positive caveat: the checker can flag a valid study number simply because it is written in a different format.  
  Proposed fix: 연구에 실제로 나오는 수치도 표기 형식이 다르면 경고 대상으로 표시될 수 있습니다.
- **F4** (major, segment 50): "우리가 발표한 내용인 것처럼" covers only statements the assistant presents as having been published by the authors. The English covers anything the assistant attributes to the authors that the study does not say.  
  Proposed fix: 어시스턴트가 연구에 나오지 않는 내용을 우리가 말한 것처럼 설명한다면, 연구에 적힌 내용이 맞습니다.

## Could not verify

- The Python script and the two-sentence example answer referred to in segments 43–46 were not supplied, so their preservation in the translation could not be checked.
