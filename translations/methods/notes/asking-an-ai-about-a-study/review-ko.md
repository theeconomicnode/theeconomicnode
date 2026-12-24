# Translation review: /ko/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7e0a459bb7c05143d37f1a60ccbed53558cdc9a0d4ce56bb8da52e2dd3f46e01`; 17266 tokens in, 5853 out; about $0.09.

## Verdict

Only after the fixes below. The Korean changes the privacy assurance, weakens a question about what would change a conclusion, and obscures which study the file length refers to. Several instructions and the formal citation also need correction before publication as a labelled translation.

## Findings

- **F1** (major, segment 1): “우리 연구를” can mean the publisher’s research as a whole. The standalone title asks whether an AI can explain one individual study.  
  Proposed fix: AI에게 우리 연구 중 하나를 설명해 달라고 할 수 있을까요?
- **F2** (major, segment 4): “우리 연구를” drops “one of” and can refer to the research program rather than a single study.  
  Proposed fix: AI에게 우리 연구 중 하나를 설명해 달라고 할 수 있을까요?
- **F3** (critical, segment 5): “볼 수 없습니다” says the publisher cannot see the questions, implying a technical inability. “We never see your questions” says what happens, not what is technically possible.  
  Proposed fix: 우리가 여러분의 질문을 보는 일은 없습니다.
- **F4** (major, segment 8): “우리의 연구가 아니며” can be read as a statement about who did the research. The English distinguishes this guide from the publisher’s studies.  
  Proposed fix: 이 페이지는 우리가 발표한 연구 중 하나가 아니며, 새로운 발견을 보고하지 않습니다.
- **F5** (major, segment 17): “무엇이 결론을 바꿀 수 있어?” asks what could possibly change the conclusion. “What would change the conclusion?” asks under what conditions it would actually change.  
  Proposed fix: “어떤 경우에 결론이 달라질까요?”
- **F6** (major, segment 18): “자유롭게 사용할 수 있도록” can imply unrestricted reuse without making clear that the data can be used at no cost.  
  Proposed fix: 각 연구는 해당 연구의 데이터를 무료로 사용할 수 있도록 공개합니다.
- **F7** (major, segment 19): “다른 연도, 다른 출력 크기, 다른 집계 방식을 찾아 달라고” tells readers to ask the assistant to find a year, size or counting method. The English tells them to investigate something the study did not test, using those as examples. “출력 크기” can also be mistaken for the size of the output in bytes rather than its amount.  
  Proposed fix: 연구에서 검토하지 않은 것을 살펴보라고 요청해 보세요. 예를 들어 다른 연도의 데이터를 살펴보거나, 출력 금액을 달리해 보거나, 다른 집계 방식을 적용해 보라고 할 수 있습니다.
- **F8** (major, segment 27): “예를 들어 …과 페이지의 해당 위치로 가는 링크입니다” makes the link sound like part of the example. The English says the file includes a link for every finding.  
  Proposed fix: <b>모든 발견과 각 발견의 라벨</b>(예: “발견 1 [확증적; 관찰; 뒷받침됨; 검정 포함]”), 그리고 연구 페이지에서 각 발견으로 연결되는 링크.
- **F9** (critical, segment 35): “이 연구의 파일은 약 1,800단어로” leaves the word count attached to an unclear “this study” in a note that is not itself a study. “That study” refers to the study used as the example.  
  Proposed fix: 앞서 예로 든 연구의 파일은 약 1,800단어로, 현재의 어떤 모델이든 다룰 수 있을 만큼 작습니다.
- **F10** (major, segment 44): “큰 출력” does not tell the reader that the outputs are large in bitcoin amount; it can be read as referring to data size.  
  Proposed fix: “금액이 큰 출력에 관한 발견을 설명하고, 그 발견과 관련해 가장 중요한 한계도 알려 줘.”
- **F11** (major, segment 49): “비트코인 금액 반올림 연구” suggests that the amounts were rounded as part of the analysis. The linked example concerns whether recorded amounts already came out to round figures.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/#finding-F1">비트코인 금액이 어느 통화 기준으로 딱 떨어지는지 살펴본 연구의 발견 1</a>
- **F12** (major, segment 73): The formal citation replaces the English page title with “AI에게 우리 연구를 설명해 달라고 할 수 있을까요?” The glossary requires the exact English title followed by its translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you ask an AI to explain one of our studies? [AI에게 우리 연구 중 하나를 설명해 달라고 할 수 있을까요?]. 안내서. https://theeconomicnode.com/methods/notes/asking-an-ai-about-a-study/

## Could not verify

- The live button labels and the linked study’s exact terminology for output size are not shown in the supplied material.
- The Python script and the example answer referenced in segments 50–52 were not supplied, so their translation and the match between the example and the printed result could not be checked.
