# Translation review: /ko/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `ae113b3fd58ff102e297d6d7d981299ea28866f77e012cb349917b42ee9f59b2`; 6838 tokens in, 3431 out; about $0.02.

## Verdict

Only after the fixes below. The translation preserves the reported findings and numerical references, but it should clarify what readers can investigate with the data and exactly which payments the table cannot observe.

## Findings

- **F1** (major, segment 2): “자신만의 질문을 시험해 볼 수 있습니다” reads as testing the questions themselves. The English invites readers to use the data to investigate questions of their own.  
  Proposed fix: 데이터를 내려받고, 발표된 발견을 몇 줄로 재현하고, 자신이 궁금한 점도 이 데이터로 살펴볼 수 있습니다.
- **F2** (major, segment 5): “자신만의 질문을 시험해 보고 싶으신가요?” asks whether readers want to test a question, rather than investigate a question they chose themselves.  
  Proposed fix: 연구의 근거가 된 수치를 직접 살펴보거나, 자신이 궁금한 점을 데이터로 알아보고 싶으신가요?
- **F3** (major, segment 34): “Lightning이나 수탁 지불은 볼 수 없습니다” can be read as excluding Lightning as a whole. In the English, “payments” applies to both Lightning and custodial services. The closing “그것을 바탕으로” also leaves it unclear that the limitations apply to anything built from the data.  
  Proposed fix: <b>데이터를 재사용할 때도 같은 한계가 적용됩니다.</b> 이 표는 거스름돈 출력을 포함해 출력 건수를 세고, 일별 종가로 각 출력의 가치를 환산합니다. 이 표로는 Lightning을 통한 지불이나 수탁 서비스를 통한 지불을 관측할 수 없습니다. 연구의 "보여 주지 않는 것" 섹션에 명시된 모든 한계는 이 데이터로 만드는 모든 것에 적용됩니다.

## Could not verify

- The Python, DuckDB SQL, and R code blocks were not included, so I could not check that they were preserved unchanged.
