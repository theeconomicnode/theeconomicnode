# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `d8cf74af5f3810f58302ff24c8f7f1f0bf9b34273d6667da278e1f2ec2767d23`; 6030 tokens in, 6590 out; about $0.04.

## Verdict

Only after the fixes below. The Korean needs corrections to the scope of the tests, the timing of protocol decisions, and the wording of what the timestamp does and does not establish.

## Findings

- **F1** (minor, segment 1): “검정에” leaves out “our,” making the title read as a general explanation rather than an account of the project’s own tests.  
  Proposed fix: 결과를 보기 전에 우리가 사용할 검정에 타임스탬프를 찍는 이유
- **F2** (major, segment 2): In “각 연구의 검정을 확인 데이터를 살펴보기 전에 기록하고 비트코인에 타임스탬프를 찍는,” the two adjacent objects impede parsing, and “비트코인에” can make Bitcoin sound like the thing being timestamped. The tests are written down and that record is timestamped using Bitcoin, both before the confirming data is examined.  
  Proposed fix: 확인 데이터를 살펴보기 전에 각 연구의 검정을 기록하고 그 기록에 비트코인 블록체인을 이용해 타임스탬프를 찍는 이유
- **F3** (critical, segment 2): “증명하지 못하는 것” states what the procedure cannot prove; the English states what it does not prove.  
  Proposed fix: 그리고 이 절차가 무엇을 증명하고 무엇을 증명하지 않는지.
- **F4** (minor, segment 4): “우리가” identifies who does the timestamping, but “검정” does not explicitly retain “our tests.” Use the same corrected title as in segment 1.  
  Proposed fix: 결과를 보기 전에 우리가 사용할 검정에 타임스탬프를 찍는 이유
- **F5** (major, segment 5): “그것을 어떻게 판정할지” can refer to the immediately preceding “데이터,” whereas it is the result that will be judged.  
  Proposed fix: 그 결과를 어떻게 판정할지를 정확히 기록하고
- **F6** (major, segment 9): “스크립트 유형별” translates the fixed term “script,” which the glossary requires leaving unchanged.  
  Proposed fix: script 유형별
- **F7** (major, segment 9): “결과가 보이는 상태에서” describes a state but does not explicitly preserve the sequence in “after the results are visible.” The English also does not require that anyone actually looked.  
  Proposed fix: 결과를 볼 수 있게 된 뒤에 검정을 고르면
- **F8** (minor, segment 9): “기간” restricts “window” to a time period, although the English does not specify how the window is defined.  
  Proposed fix: 분석 구간
- **F9** (minor, segment 10): “발표된 많은 결과” can include results presented but not published; “같은 원칙” recasts the “same idea” as a principle.  
  Proposed fix: 임상시험은 수십 년 동안 사전에 등록되어 왔고, 심리학계에서는 게재된 많은 결과가 재현되지 않은 뒤 사전 등록을 널리 도입했습니다. 우리는 같은 접근법을 비트코인 데이터에 적용합니다.
- **F10** (major, segment 13): “그리고 서로 경쟁하는 설명들” makes the competing explanations a separate list item rather than explicitly retaining “including.”  
  Proposed fix: 질문과 가설(서로 경쟁하는 설명 포함)
- **F11** (minor, segment 17): “거기서 보인 것은” is an awkward place reference to a dataset; the point is what was observed in the separate data.  
  Proposed fix: 초기 탐색은 별도의 데이터로 수행하며, 그 데이터에서 관찰한 것은 모두 발견이 아니라 후보 관찰로 다룹니다.
- **F12** (minor, segment 22): “우리 해시” is an awkward literal possessive that leaves the referent unclear: the hash is the one computed from the project’s protocol file.  
  Proposed fix: 작은 증명 파일(<code>.ots</code>)이 우리 프로토콜 파일의 해시에서 그 트랜잭션까지의 경로를 기록합니다.
- **F13** (critical, segment 26): “증명하지 못하는 것” describes inability rather than what the timestamp does not prove.  
  Proposed fix: 타임스탬프가 증명하는 것과 증명하지 않는 것
- **F14** (minor, segment 27): “이 문서의 바로 이 버전” introduces versioning where the English emphasizes the exact document, and “결과보다 먼저 고정된” leaves the timing comparison implicit in Korean.  
  Proposed fix: 이 문서가 정확히 이 형태로 늦어도 특정 시점에는 존재했음을 증명합니다. 연구 결과가 그 시점 이전에는 존재할 수 없었다면, 검정은 연구 결과가 나오기 전에 고정된 것입니다.
- **F15** (minor, segment 30): “모든 프로토콜을 공개했다는 것” omits “we” from a limitation specifically about the project’s own disclosure.  
  Proposed fix: <b>우리가 모든 프로토콜을 공개했다는 것.</b>
- **F16** (major, segment 30): “효과가 있었던 하나” can read as a protocol that produced a real-world effect. The concern is selective release of the protocol that yielded a result meeting its test criteria.  
  Proposed fix: 여러 프로토콜에 타임스탬프를 찍은 뒤 검정 기준을 충족하는 결과가 나온 프로토콜 하나만 공개할 수도 있습니다.
- **F17** (minor, segment 31): “검정이 좋은 검정이었다는 것” is a mechanical repetition that obscures the straightforward point about test quality.  
  Proposed fix: <b>검정이 적절했다는 것.</b>
- **F18** (minor, segment 33): “작성된 그대로는 계산할 수 없는 정의” sounds as though the definition itself is what must be computed. The example is a definition that cannot be applied as written to calculate the quantity it defines.  
  Proposed fix: 예를 들어, 문서에 적힌 정의대로는 값을 계산할 수 없는 경우가 있습니다.
- **F19** (critical, segment 33): In “자체 타임스탬프가 있는 새로운 수정안으로, 확인 결과를 살펴보기 전에 작성합니다,” the deadline clearly modifies drafting but not timestamping. The English places the new, dated amendment with its own timestamp before examination of the confirming results.  
  Proposed fix: 수정이 필요하면 확인 결과를 살펴보기 전에 날짜를 적은 새 수정안을 작성하고, 그 수정안에 별도로 타임스탬프를 찍습니다.
- **F20** (minor, segment 35): “한 프로토콜은 이미 수정안이 필요했으며” and “어떤 확인 결과도 살펴보기 전이었습니다” are awkward calques. The latter should make clear that the separate amendment was written and timestamped before anyone on the project examined any confirming result.  
  Proposed fix: 그중 프로토콜 하나에 이미 수정이 필요해, 수정안을 별도 파일로 작성하고 그 파일에 따로 타임스탬프를 찍었습니다. 이 두 작업 역시 확인 결과를 하나라도 살펴보기 전에 이루어졌습니다.
- **F21** (major, segment 36): “진술과 모든 이탈 사항의 목록” reads as two separate deliverables. The English calls for a statement that says whether the protocol was followed exactly and lists any deviations.  
  Proposed fix: 각 연구에는 프로토콜, 증명 파일, 그리고 프로토콜을 정확히 따랐는지 밝히고 따르지 않은 부분이 있다면 모두 열거하는 진술이 포함됩니다.
- **F22** (minor, segment 37): “우리의 방법이 작동하는 방식” is a mechanical calque that can sound like a description of a tool, rather than how the project conducts its research.  
  Proposed fix: 각 연구가 거치는 전체 과정은 <a href="/methods/">우리가 연구를 진행하는 방식</a>을 참고하십시오.
- **F23** (minor, segment 50): The Korean title in brackets omits “our” and should match the corrected page title. The English title and URL must remain unchanged.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [결과를 보기 전에 우리가 사용할 검정에 타임스탬프를 찍는 이유]. 방법론 노트. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- Segments 24–25 refer to two OpenTimestamps commands, but the command lines themselves were not supplied, so their preservation could not be checked.
- In segment 36, “That happens with the first study” could refer to the opportunity for outside verification or to the checks actually taking place. The Korean selects the opportunity reading; the English does not settle the distinction.
