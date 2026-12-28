# Translation review: /ko/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e784bb1fe06ccf9dc6a88842dee32f63d8fd0cef73f634f92719eb5522b14aaa`; 12598 tokens in, 3234 out; about $0.03.

## Verdict

Only after the fixes below. The Korean should identify whose public key to use, make clear that the list must pass signature verification, and correct two passages that could mislead readers about the procedure.

## Findings

- **F1** (major, segment 2): “공개 서명 키로” drops “our,” leaving the standalone description unclear about whose key to use. “데이터, 코드, 프로토콜 파일” can also read as a joint list rather than three alternative file types.  
  Proposed fix: The Economic Node의 공개 서명 키로, 연구의 데이터 파일, 코드 파일 또는 프로토콜 파일이 실제로 The Economic Node에서 제공된 것이며 변경되지 않았는지 확인하는 방법입니다.
- **F2** (major, segment 5): “대부분의 독자는 필요하지 않습니다” can mean that most readers are unnecessary. The English says that most readers will never need the procedure.  
  Proposed fix: 컴퓨터 명령을 몇 개 입력해야 하며, 대부분의 독자는 이 절차를 사용할 일이 없을 것입니다.
- **F3** (critical, segment 7): “검증되는 목록” can mean a list that is being checked or can be checked. The English makes successful signature verification a condition for concluding that the file came from The Economic Node unchanged.  
  Proposed fix: 목록이 서명 검증을 통과하고 파일의 지문이 그 목록에 있으면, 그 파일은 우리에게서 나온 것이며 변경되지 않았습니다.
- **F4** (major, segment 9): “아래 확인이 읽는 형식의 키” is a literal rendering that obscures the practical distinction: this is the key in the format read by the verification command below.  
  Proposed fix: (아래 검증 명령에서 읽을 수 있는 형식의 키)

## Could not verify

- The standalone command lines introduced in segments 14 and 15 were not supplied, so their preservation and the reference to the command in segment 12 could not be checked.

## Minimal-diff review, 2026-12-28

Segments [7] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 7 is faithful enough to publish as a labelled translation.

None.
