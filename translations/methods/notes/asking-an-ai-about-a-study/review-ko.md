# Translation review: /ko/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8f30f3dd003589c961b8381413391cc986a90e59fcad6e4b6dd991873fc6de94`; 7945 tokens in, 3618 out; about $0.03.

## Verdict

Only after the fixes below. The translation narrows the assistant examples, obscures the scope of the browsing limitation, adds an unsupported language qualifier to the word count, and can be read as narrowing the text licence.

## Findings

- **F1** (major, segment 5): “ChatGPT, Claude 또는 자신의 컴퓨터에서 실행되는 AI 어시스턴트와 함께” presents three alternatives without preserving “such as,” which makes clear that these are examples, not a complete list.  
  Proposed fix: 우리 연구라면 어느 것이든 AI 어시스턴트와 함께 차근차근 이야기해 볼 수 있습니다. 예를 들어 ChatGPT, Claude 또는 자신의 컴퓨터에서 실행하는 어시스턴트를 이용할 수 있습니다.
- **F2** (major, segment 24): “웹을 탐색할 수 없는, 무료 도구로 로컬에서 실행하는 오픈 웨이트 모델” can read as selecting only the local models that cannot browse. The English includes open-weight models run locally with free tools and states separately that these models cannot browse.  
  Proposed fix: 가장 범용적인 방법은 모든 어시스턴트에서 작동합니다. 무료 도구로 로컬에서 실행하는 오픈 웨이트 모델은 웹을 탐색할 수 없지만, 이 방법을 사용할 수 있습니다. 사용 방법은 다음과 같습니다.
- **F3** (critical, segment 28): “영어로 약 1,800단어” makes the count specific to English. The source gives an approximate word count for study #1’s file without specifying a language.  
  Proposed fix: 연구 #1의 파일은 약 1,800단어 분량으로, 현재의 어떤 모델이든 다룰 수 있을 만큼 작습니다.
- **F4** (major, segment 59): “본문” can limit CC BY 4.0 to the main body of the note. The English distinguishes the note’s text from its code without restricting the text licence to the body.  
  Proposed fix: 텍스트: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. 노트에 포함된 코드: MIT. <a href="/licence/">자세히</a>

## Could not verify

- The example answer referenced in segments 44–45 and the Python script body were not supplied, so their translation and the example’s correspondence to the stated output could not be checked.
