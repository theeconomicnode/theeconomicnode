# Translation review: /ko/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `73f0e09806073dfb3d507e2223812fa4c89f4dbc76e622cb04beda3ee505cd2d`; 9594 tokens in, 3253 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear that each study publishes its own data, distinguish what the study did not test from what it did not analyze, and clarify that the copied prompt—not the website button—is used in the assistant.

## Findings

- **F1** (major, segment 11): “자유롭게 쓸 수 있는 데이터를 공개합니다” says that each study publishes freely usable data, but does not specify that each study publishes its own data.  
  Proposed fix: 각 연구는 해당 연구의 데이터를 자유롭게 사용할 수 있도록 공개합니다.
- **F2** (major, segment 12): “연구에서 분석해 보지 않은 것” means something the study did not analyze. The English says something the study did not test, which can include something the study explored without testing.  
  Proposed fix: 다른 연도, 다른 지불 규모, 다른 집계 방식 등 연구에서 검정하지 않은 것을 살펴봐 달라고 요청해 보세요.
- **F3** (major, segment 31): “<b>Copy prompt</b>는 웹 링크를 열 수 있는 모든 어시스턴트에서 작동합니다” suggests that the button itself operates inside the assistant. The English means that the prompt copied from the study page can be used with any assistant that can open web links.  
  Proposed fix: <b>Copy prompt</b>로 복사한 프롬프트는 웹 링크를 열 수 있는 모든 어시스턴트에서 사용할 수 있습니다.

## Could not verify

- The Python script introduced in segment 43 and the example answer referred to in segments 44–45 were not included, so their preservation could not be checked.
