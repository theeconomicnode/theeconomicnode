# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `a03ebde71422496464820cf3b237c90ffd19a5fb8673dacc89e40021a6b97b69`; 7150 tokens in, 8004 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what a timestamp establishes and what it cannot establish, avoid narrowing the example of selective publication to tests that formally passed, and clarify the wording about what readers can check when the first study appears.

## Findings

- **F1** (minor, segment 1): “결과를 보기 전에 검정에 타임스탬프를 찍는 이유” can read as a general explanation; “we timestamp our tests” identifies the authors’ own practice.  
  Proposed fix: 우리가 결과를 보기 전에 검정에 타임스탬프를 찍는 이유
- **F2** (major, segment 2): “비트코인을 이용해” says Bitcoin is used, but does not say the timestamp is recorded on Bitcoin.  
  Proposed fix: 확인 데이터를 살펴보기 전에 각 연구의 검정을 기록하고 비트코인 블록체인에서 그 기록에 타임스탬프를 찍는 이유, 그리고 그것이 증명하는 것과 증명하지 않는 것.
- **F3** (minor, segment 4): As in segment 1, the title leaves the authors’ role unstated, so it can read as a general explanation rather than an account of their own practice.  
  Proposed fix: 우리가 결과를 보기 전에 검정에 타임스탬프를 찍는 이유
- **F4** (minor, segment 9): “분석 구간, 임계값, 비교 집단을” can read as a list of choices made together. The English “window, threshold or comparison group” presents these as alternatives.  
  Proposed fix: 패턴이 가장 강해 보이는 분석 구간, 임계값 또는 비교 집단을 고르기 쉽습니다.
- **F5** (major, segment 10): “검정의 통과 여부” can mean whether the tests themselves pass. The English says to fix pass/fail rules without making the tests the things being judged.  
  Proposed fix: 확인 데이터를 살펴보기 전에 가설, 정의, 검정, 통과 여부를 판정하는 규칙을 고정하는 것입니다.
- **F6** (critical, segment 29): “우리가 어떻게 행동하는지까지 정해 주는 것은 아닙니다” says a timestamp does not dictate how the authors behave. The limitation is that it fixes the document but does not establish what they actually did.  
  Proposed fix: 타임스탬프는 문서를 고정할 뿐, 우리가 실제로 어떻게 행동했는지까지 증명하지는 않습니다.
- **F7** (minor, segment 29): “그 기록은 우리 자신의 기록입니다” reads tautologically and obscures the point that the log is kept by the authors themselves.  
  Proposed fix: 우리는 탐색 데이터와 확인 데이터를 분리하고 무엇을 언제 살펴봤는지 기록하지만, 그 기록은 우리가 자체적으로 남긴 것입니다.
- **F8** (critical, segment 30): “검정을 통과한 결과가 나온 프로토콜” narrows “the one that worked” to a protocol whose results formally passed a test. The English gives a broader example of selective publication.  
  Proposed fix: 누군가 여러 프로토콜에 타임스탬프를 찍고 그중 결과가 잘 나온 프로토콜 하나만 공개할 수도 있습니다.
- **F9** (minor, segment 35): “확인 결과를 하나도 살펴보기 전” uses “하나도” without the negative predicate it normally requires, making the timing condition awkward to parse.  
  Proposed fix: 이 역시 확인 결과를 하나라도 살펴보기 전에 이루어졌습니다.
- **F10** (major, segment 36): “그 결과가 통과하는지 판정하기 위해 정해 둔 검정” describes tests set up to determine whether the result passes. “The tests it was meant to pass” identifies the tests the result was supposed to pass.  
  Proposed fix: 발표된 결과를 그 결과가 통과해야 했던 검정과 비교해 볼 수 없었습니다.
- **F11** (major, segment 36): “가능해집니다” explicitly says checking becomes possible. “That happens with the first study” leaves open whether “that” refers to outside checking itself or to the opportunity to check.  
  Proposed fix: 그 시점은 첫 연구가 발표될 때입니다.
- **F12** (minor, segment 37): “우리의 연구 방법” names the methods but drops “how our methods work,” which tells readers what the linked page explains.  
  Proposed fix: 모든 연구가 거치는 전체 과정을 보려면 <a href="/methods/">우리의 연구 방법이 어떻게 적용되는지</a> 살펴보십시오.
- **F13** (minor, segment 38): “발표되었습니다. 누구나 … 확인할 수 있습니다” leaves implicit both “now” and the causal link expressed by “so”: publication with the accompanying files is what makes checking possible.  
  Proposed fix: <b>2026년 12월 10일 업데이트:</b> 우리의 첫 연구 <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [비트코인으로 가격을 매기는 사람이 있는가?]가 이제 확인 프로토콜, 수정안, 두 증명 파일과 함께 발표되어, 누구나 이 자료들을 비트코인과 대조해 확인할 수 있습니다.
- **F14** (minor, segment 40): “2000년 일월~2월” mixes a spelled-out month with a numeric month in the same range, contrary to the Korean date format.  
  Proposed fix: 2000년 1월~2월
- **F15** (minor, segment 56): The Korean title repeats the title in segments 1 and 4 without identifying the authors as the ones timestamping the tests. Update the bracketed translation to match the corrected title.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [우리가 결과를 보기 전에 검정에 타임스탬프를 찍는 이유]. 방법론 노트. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their preservation in the translation could not be checked.
