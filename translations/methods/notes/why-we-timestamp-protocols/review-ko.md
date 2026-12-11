# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `de294e19b688e7bf5b5e6c6ad9ea4556a25fd1f29505f76a527d22e2b70325e0`; 7175 tokens in, 8333 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between freezing a document and establishing how the researchers behaved, make clear that an amendment must also be timestamped before the confirming results are examined, and state the scope of the text licence without narrowing it.

## Findings

- **F1** (minor, segment 1): “검정에” leaves out “our” and makes the standalone title sound like it is about tests in general.  
  Proposed fix: 결과를 보기 전에 우리가 사용할 검정에 타임스탬프를 찍는 이유
- **F2** (minor, segment 4): “검정에” again leaves out “our.” Use the same wording as in segment 1.  
  Proposed fix: 결과를 보기 전에 우리가 사용할 검정에 타임스탬프를 찍는 이유
- **F3** (major, segment 9): The lists “연도별, 출력 크기별, 하루 중 시간대별, script 유형별로” and “분석 구간, 임계값, 비교 집단을” can be read as criteria used together. The English presents alternatives in both lists.  
  Proposed fix: 비트코인 원장은 방대합니다. 연도별, 출력 크기별, 하루 중 시간대별 또는 script 유형별로 나누어 보면 무언가는 놀라워 보이기 마련입니다. 결과가 드러난 뒤에 검정을 고르면, 의도하지 않더라도 패턴이 가장 강해 보이는 분석 구간, 임계값 또는 비교 집단을 고르기 쉽습니다. 각각의 선택은 그 자체로는 정당화할 수 있지만, 모이면 잡음을 "발견"으로 바꿀 수 있습니다.
- **F4** (minor, segment 10): “발표된 결과 가운데 상당수가 재현되지 않자” suggests that a substantial share failed to replicate and casts the adoption as a direct response. The English says many published results failed to replicate and places the adoption after those failures.  
  Proposed fix: 심리학에서는 발표된 결과가 다수 재현되지 않은 뒤 사전 등록을 널리 도입했습니다.
- **F5** (minor, segment 19): “공개 프로토콜” can mean a protocol whose specifications are public. “개방형 프로토콜” conveys the technical sense of “open protocol.”  
  Proposed fix: 우리는 파일이 특정 시점에 존재했음을 증명하는 개방형 프로토콜인 <a href="https://opentimestamps.org/">OpenTimestamps</a>를 사용합니다.
- **F6** (minor, segment 20): “글자 하나” can be read as one letter. “A single character” also covers characters such as punctuation and spaces.  
  Proposed fix: 문자 하나만 바꿔도 해시가 완전히 달라지며, 해시로는 내용을 전혀 알 수 없습니다.
- **F7** (critical, segment 25): “그것을 증명하는지” makes the block sound as though it proves the fingerprint itself. The English says the block attests to the fingerprint, and the command confirms which block provides that evidence.  
  Proposed fix: 첫 번째 명령은 지문을 출력하고, 두 번째 명령은 그 지문을 뒷받침하는 비트코인 블록이 어느 것인지 확인합니다.
- **F8** (minor, segment 27): “별도 고지 없이” introduces the idea of a separate notice. “Silent changes” are changes made without telling anyone, regardless of how notice might have been given.  
  Proposed fix: 또한 알리지 않고 한 변경도 드러납니다.
- **F9** (critical, segment 29): “우리가 실제로 어떻게 행동했는지까지 증명하지는 않습니다” substitutes a claim about what the timestamp proves for the source’s contrast between what it fixes and what it does not fix. “까지” can also suggest that it proves something less about the researchers’ behaviour.  
  Proposed fix: 타임스탬프가 고정하는 것은 문서이지, 우리의 행동이 아닙니다.
- **F10** (minor, segment 30): “결과가 잘 나온 프로토콜” interprets “the one that worked” as the protocol that produced good results. The English does not specify what counted as success.  
  Proposed fix: 누군가 여러 프로토콜에 타임스탬프를 찍고 그중 성공한 것 하나만 공개할 수도 있습니다.
- **F11** (critical, segment 33): In “확인 결과를 살펴보기 전에 … 수정안을 작성하고, 그 수정안에 별도의 타임스탬프를 찍습니다,” the deadline can be read as applying only to writing the amendment. The English requires the dated amendment with its own timestamp to be in place before the confirming results are examined.  
  Proposed fix: 수정은 새 수정안으로 남깁니다. 수정안을 작성해 날짜를 명시하고 별도의 타임스탬프를 찍는 일은 모두 확인 결과를 살펴보기 전에 마칩니다.
- **F12** (minor, segment 35): “확인 결과를 하나도 살펴보기 전” uses “하나도” without the negative predicate it normally takes. State plainly that both writing and timestamping took place before any confirming result was examined.  
  Proposed fix: 이 수정안은 별도 파일로 작성해 따로 타임스탬프를 찍었습니다. 두 작업 모두 확인 결과를 전혀 살펴보지 않은 상태에서 이루어졌습니다.
- **F13** (major, segment 36): “그 시점은 첫 연구가 발표될 때입니다” introduces “that time” without a clear antecedent. “That happens” refers to the outside checking and comparison just described.  
  Proposed fix: 첫 연구가 발표되면 이러한 대조와 비교가 이루어집니다.
- **F14** (minor, segment 37): The link text “우리의 연구 방법” names the methods but drops the explanatory sense of “how our methods work.”  
  Proposed fix: 모든 연구가 거치는 전체 과정은 <a href="/methods/">우리의 연구 방법이 어떻게 적용되는지 설명하는 페이지</a>를 참고하십시오.
- **F15** (minor, segment 38): “발표되었습니다. 누구나 … 확인할 수 있습니다” leaves “now” and the causal link in “so anyone can check” implicit. The title gloss “비트코인으로 가격을 매기는” is also less precise than explicitly stating that the price is denominated in bitcoin.  
  Proposed fix: <b>2026년 12월 10일 업데이트:</b> 우리의 첫 연구 <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [비트코인 단위로 가격을 매기는 사람이 있는가?]가 이제 확인 프로토콜, 수정안, 두 증명 파일과 함께 발표되었으므로, 누구나 이 자료들을 비트코인과 대조해 확인할 수 있습니다.
- **F16** (minor, segment 40): “2000년 일월~2월” mixes a spelled-out month with a numeric month in the same January–February range. Use numeric month labels consistently.  
  Proposed fix: 2000년 1월~2월
- **F17** (critical, segment 52): “본문” can restrict the CC BY 4.0 notice to the body text, excluding other textual material. The English labels all text, in contrast to the code.  
  Proposed fix: 텍스트는 <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, 노트에 포함된 코드는 MIT입니다. <a href="/licence/">자세히</a>
- **F18** (minor, segment 56): The bracketed Korean title again leaves out “our.” Match the corrected title while leaving the English title unchanged.  
  Proposed fix: Why we timestamp our tests before looking at the results [결과를 보기 전에 우리가 사용할 검정에 타임스탬프를 찍는 이유].

## Could not verify

- The two OpenTimestamps commands introduced in segment 24 are not included in the supplied segments, so their preservation in the translation could not be checked.
