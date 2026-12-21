# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2eface5bd8e88a9ad7a564884ef1fec8f6b321200ec891f3d9f6799a04cf6365`; 15670 tokens in, 6032 out; about $0.05.

## Verdict

Only after the fixes below. The standalone title and description need to make clear what is recorded before testing, the verification instructions must distinguish evidence from proof, and the cited study title must not imply that the observed movements were payments.

## Findings

- **F1** (major, segment 1): As a standalone title, “검정에 타임스탬프를 찍는” can sound as if the test itself is timestamped when it is run. The English refers to the authors’ own tests as specified before they see the results.  
  Proposed fix: 우리 연구에서 결과를 보기 전에 검정 계획에 타임스탬프를 찍는 이유
- **F2** (major, segment 2): “확인 실행” leaves a standalone reader guessing what is being run, and “검정을 기록하고” can be read as logging tests rather than writing down how they will be conducted.  
  Proposed fix: 각 연구에서 결과를 확인하기 위한 검정을 실시하기 전에 검정 계획을 문서로 남겨 비트코인 블록체인에 타임스탬프를 찍는 이유, 그 타임스탬프가 무엇을 증명하는지, 그리고 우리가 어떤 점에서 이 절차를 지키지 못했는지 설명합니다.
- **F3** (major, segment 4): The repeated heading “검정에 타임스탬프를 찍는 이유” has the same ambiguity as the page title about whether the test or its written plan is timestamped.  
  Proposed fix: 우리 연구에서 결과를 보기 전에 검정 계획에 타임스탬프를 찍는 이유
- **F4** (critical, segment 25): “그것을 증명하는지” says that the block proves the fingerprint. The English says that the second command identifies which block attests to the fingerprint.  
  Proposed fix: 첫 번째 명령은 지문을 출력하고, 두 번째 명령은 그 지문을 뒷받침하는 비트코인 블록이 어느 것인지 확인합니다.
- **F5** (major, segment 36): “누구나 비트코인으로 확인할 수 있습니다” leaves out what is being checked and can make Bitcoin sound like a verification tool rather than the record against which the material is checked.  
  Proposed fix: 누구나 이를 비트코인 블록체인 기록과 대조해 확인할 수 있습니다.
- **F6** (critical, segment 37): In the cited title, “작은 코인은 더 자주 쓰인다” can be read as a finding about using bitcoin to pay. “Spent” means the coins were moved, not necessarily paid to anyone. This is also the first use of “코인” on the page, and neither term is glossed.  
  Proposed fix: <b>2026년 12월 13일 업데이트:</b> 우리의 두 번째 연구 <a href="/research/small-bitcoin-coins-are-spent-more-often/">On Bitcoin, small coins are spent more often</a> [비트코인에서는 작은 코인이 더 자주 지출됩니다]는 이 기준을 충족하지 못했습니다. 여기서 ‘코인’은 크기와 관계없이 따로 구분되는 비트코인 조각 하나를 뜻합니다. ‘지출됐다’는 말은 코인이 옮겨졌다는 뜻이며, 반드시 누군가에게 지급됐다는 뜻은 아닙니다.
- **F7** (major, segment 51): “본문” can be read as limiting CC BY 4.0 to the main body, whereas the English applies it to the note’s text and lists a separate license for code.  
  Proposed fix: 이 노트의 텍스트는 <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, 코드는 MIT입니다. <a href="/licence/">자세히</a>
- **F8** (major, segment 55): The translated title in brackets repeats “검정에 타임스탬프를 찍는,” which can be read as timestamping the test itself. It should match the corrected page title.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [우리 연구에서 결과를 보기 전에 검정 계획에 타임스탬프를 찍는 이유]. 방법론 노트. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- The linked studies’ Korean page titles were not supplied, so the bracketed titles in segments 36 and 37 could not be checked against those pages.
