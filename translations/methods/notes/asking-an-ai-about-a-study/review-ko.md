# Translation review: /ko/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `29f28b6d14f107a77b1d49e6c79babda5ef7cf2c728546dd6e81f2437f45372a`; 7718 tokens in, 3760 out; about $0.03.

## Verdict

Only after the fixes below. The description turns a safeguard into an assurance, the assistant rules narrow the ban on financial advice, and several examples change or obscure what readers are meant to ask or check.

## Findings

- **F1** (critical, segment 2): "답변은 연구에 충실하게 유지됩니다" assures readers that the answers will stay faithful to the study. The English presents keeping answers faithful as part of how readers should use the AI, not as a guaranteed outcome.  
  Proposed fix: 답변이 연구 내용에 충실하도록 하면서, AI에게 비트코인 연구를 자신에게 맞는 방식으로 설명해 달라고 하고, 질문하고, 연구 데이터를 탐색하고, 나만의 발견을 찾아보세요.
- **F2** (major, segment 5): "나만의 패턴" suggests patterns personal to the reader. The English asks readers to look for patterns in the data themselves.  
  Proposed fix: 데이터를 자세히 살피고, 그 안에서 직접 패턴을 찾아보세요.
- **F3** (major, segment 12): "다른 계산 방식" means a different calculation method in general. The English specifically proposes a different way of counting.  
  Proposed fix: 다른 집계 방식
- **F4** (critical, segment 18): "투자 조언은 하지 않을 것" bans only investment advice. "No financial advice" is broader.  
  Proposed fix: 재정 관련 조언은 하지 않을 것.
- **F5** (major, segment 28): "어떤 서비스가 계속 운영되는지" can refer to whether a service remains in operation at all. "Staying online" is about whether it remains available to access, including during temporary outages.  
  Proposed fix: 파일이 질문과 함께 전달되므로, 답변은 모델이 무엇을 기억하는지, 웹을 탐색할 수 있는지, 어떤 서비스가 계속 접속 가능한 상태인지에 좌우되지 않습니다.
- **F6** (major, segment 28): "영어로 약 1,800단어" adds an unsupported language qualifier. The English gives the approximate length of study #1's file without specifying a language.  
  Proposed fix: 연구 #1의 파일은 약 1,800단어 분량으로, 현재의 어떤 모델이든 다룰 수 있을 만큼 작습니다.
- **F7** (major, segment 33): "작은 가게 주인" makes the example specifically about a shopkeeper. A "small-business owner" need not own a shop, and the narrower role can change the explanation the prompt elicits.  
  Proposed fix: "내가 비트코인으로 대금을 받는 소규모 사업주라고 생각하고 이 연구를 설명해 줘."
- **F8** (major, segment 38): "무엇을 열어 두었고" is a literal rendering that does not clearly ask which questions the study leaves unanswered. The second half should ask what data would answer those questions.  
  Proposed fix: "이 연구에서 아직 답하지 못한 질문은 뭐고, 어떤 데이터가 있으면 그 질문에 답할 수 있어?"
- **F9** (major, segment 39): "예측, 조언, 사람들이 '실제로' 의도하는 것처럼" does not clearly identify three kinds of requests that go beyond the study. "그런 부분을 자신의 것으로" also obscures that the assistant must label its own guesses as guesses.  
  Proposed fix: 어시스턴트에게 예측이나 조언을 요청하거나 사람들이 "실제로" 무엇을 의도하는지 묻는 등 연구 범위를 벗어나는 질문을 하면, 어시스턴트가 자신의 추측으로 빈틈을 메울 가능성이 가장 큽니다. 파일은 그런 추측이 어시스턴트 자신의 것임을 밝히라고 지시합니다. 그렇게 하는지 확인하세요.

## Could not verify

- The Python script referred to in segment 43 and the example answer referred to in segments 44–45 were not supplied, so their translated presentation and the example's sentence references could not be checked.
