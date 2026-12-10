# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `ce2232938219e0a1c9388151f3209641fa0f0f7a6b6b576427d12260fd201b13`; 7072 tokens in, 8083 out; about $0.05.

## Verdict

Only after the fixes below. The translation changes when the clinical-trial registration requirement applies, turns reported statistical results into results obtained, and gives the wrong issue period for a reference. It also needs more precise wording for several protocol safeguards and for what the timestamp establishes.

## Findings

- **F1** (minor, segment 1): “검정에 타임스탬프를 찍는 이유” reads as a general explanation rather than an explanation of why the project timestamps its own tests.  
  Proposed fix: 우리가 결과를 보기 전에 검정에 타임스탬프를 찍는 이유
- **F2** (major, segment 2): “비트코인에 타임스탬프를 찍는” makes Bitcoin sound like what gets timestamped. The written tests are timestamped using Bitcoin.  
  Proposed fix: 확인 데이터를 살펴보기 전에 각 연구의 검정을 기록하고 비트코인을 이용해 그 기록에 타임스탬프를 찍는 이유
- **F3** (minor, segment 2): “증명하지 못하는 것” says what the procedure cannot prove, whereas the English says what it does not prove.  
  Proposed fix: 그리고 이 절차가 무엇을 증명하고 무엇을 증명하지 않는지 설명합니다.
- **F4** (minor, segment 4): “검정에 타임스탬프를 찍는 이유” omits the project's first-person perspective, as in the page title.  
  Proposed fix: 우리가 결과를 보기 전에 검정에 타임스탬프를 찍는 이유
- **F5** (minor, segment 9): “스크립트” departs from the glossary, which requires “script” to remain unchanged.  
  Proposed fix: script 유형별로
- **F6** (major, segment 9): “결과가 보이는 상태에서” describes the state in which the tests are selected, rather than making clear that the results became visible before the selection.  
  Proposed fix: 결과가 드러난 뒤에 검정을 고르면
- **F7** (minor, segment 9): “기간” restricts “window” to a time period; the English does not specify that the analysis window is defined by time.  
  Proposed fix: 패턴이 가장 강해 보이는 분석 구간, 임계값, 비교 집단을 고르기 쉽습니다.
- **F8** (minor, segment 10): “합격·불합격 규칙” sounds like rules for passing an examination, rather than criteria for deciding whether a research test passes.  
  Proposed fix: 가설, 정의, 검정, 검정의 통과 여부를 판정하는 규칙을 고정하는 것입니다.
- **F9** (critical, segment 10): “환자를 모집하기 전에” moves the registration deadline to before recruitment. The English places it before patients are enrolled in the trial.  
  Proposed fix: 주요 의학 학술지들은 2005년부터 환자를 임상시험에 등록하기 전에 해당 시험을 등록하도록 요구해 왔습니다 [2].
- **F10** (critical, segment 10): “36%만이 유의한 결과를 얻었습니다” says the replications obtained significant results. The English “did” repeats “had reported significant results.”  
  Proposed fix: 원래 연구의 97%는 유의한 결과를 보고했지만 재현 연구에서는 36%만이 유의한 결과를 보고했습니다 [3, 4].
- **F11** (major, segment 14): “정확한 데이터” can mean accurate data rather than an exact specification of the data to be used. “관측값” likewise suggests a measured value rather than what counts as one observation.  
  Proposed fix: 사용할 데이터의 정확한 명세: 블록 범위, 무엇을 하나의 관측으로 간주할지, 무엇을 제외할지
- **F12** (major, segment 15): “동시에 수행할 때의 보정” can imply that the correction is needed only when the tests run at the same time. It applies to running multiple tests together, even if they run sequentially.  
  Proposed fix: 검정, 임계값, 그리고 여러 검정을 함께 수행하는 데 따른 보정
- **F13** (minor, segment 26): “증명하지 못하는 것” frames the heading as what the timestamp cannot prove, rather than what it does not prove.  
  Proposed fix: 타임스탬프가 증명하는 것과 증명하지 않는 것
- **F14** (minor, segment 27): “몰래 한 변경” implies deliberate concealment. A “silent” change is one made without notice, whether or not concealment was intended.  
  Proposed fix: 또한 별도 고지 없이 이루어진 변경도 드러납니다.
- **F15** (minor, segment 28): “증명하지 못하는” changes “does not prove” to “cannot prove,” and “우리는 증명한다고 주장하지 않습니다” leaves it unclear whether the claim would be about what the authors prove or what the timestamp proves.  
  Proposed fix: 타임스탬프가 증명하지 않는 것이 세 가지 있으며, 우리는 타임스탬프가 이를 증명한다고 주장하지 않습니다.
- **F16** (minor, segment 29): “우리의 행동을 고정하지는 않습니다” is an awkward literal rendering of the contrast between fixing a document and constraining conduct.  
  Proposed fix: 타임스탬프가 고정하는 것은 문서이지, 우리가 어떻게 행동하는지까지 정해 주는 것은 아닙니다.
- **F17** (major, segment 30): “성공한 하나” can be read as the one protocol that was successfully timestamped. In context, “the one that worked” is the protocol whose tests yielded a passing result.  
  Proposed fix: 누군가 여러 프로토콜에 타임스탬프를 찍고 그중 검정을 통과한 결과가 나온 프로토콜 하나만 공개할 수도 있습니다.
- **F18** (minor, segment 31): “검정이 좋은 검정이었다는 것” is an awkward repetition in Korean.  
  Proposed fix: <b>검정이 적절했다는 것.</b>
- **F19** (major, segment 33): “새로운 날짜별 수정안” suggests amendments organized by date. “A new, dated amendment” requires the new amendment itself to bear a date, in addition to having its own timestamp.  
  Proposed fix: 수정이 필요하면 확인 결과를 살펴보기 전에 날짜를 명시한 새 수정안을 작성하고, 그 수정안에 별도의 타임스탬프를 찍습니다.
- **F20** (major, segment 33): “탐색적 분석으로 다시 분류합니다” says the analysis is reclassified but does not explicitly say its label is changed, as “relabelled” requires.  
  Proposed fix: 결과를 본 뒤에 이루어진 변경은 모두 기록하고, 영향을 받은 분석의 표기를 ‘탐색적 분석’으로 바꿉니다.
- **F21** (major, segment 36): “그 결과가 통과해야 했던 검정” can imply that the published result was required to pass. The point is that outsiders can compare it with the tests set up to determine whether it passed.  
  Proposed fix: 발표된 결과를 그 결과가 통과하는지 확인하기 위해 마련한 검정과 비교해 볼 수 없었습니다.
- **F22** (minor, segment 36): “설명과 모든 이탈 사항의 목록” presents the statement and list as separate items. The English specifies that the statement itself lists any deviations.  
  Proposed fix: 각 연구에는 프로토콜, 증명 파일, 그리고 프로토콜을 정확히 따랐는지 밝히고 프로토콜과 다르게 진행한 사항이 있으면 모두 열거하는 설명이 포함됩니다.
- **F23** (minor, segment 37): “우리의 연구 방법” names the methods but drops the link text's emphasis on how those methods are applied.  
  Proposed fix: 모든 연구가 거치는 전체 과정은 <a href="/methods/">우리가 연구 방법을 적용하는 방식</a>을 참고하십시오.
- **F24** (minor, segment 38): “누군가 비트코인으로 가격을 매기는가?” can sound like a question about an unspecified individual. The English asks whether anyone at all prices in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [비트코인으로 가격을 매기는 사람이 있습니까?]
- **F25** (minor, segment 38): “이를” can refer to the study itself. The items readers can check against Bitcoin are the protocol, the amendment and the two proof files.  
  Proposed fix: 누구나 확인 프로토콜, 수정안, 두 증명 파일을 비트코인과 대조해 확인할 수 있습니다.
- **F26** (critical, segment 40): “2000년 2월(January–February 합병호)” gives February as the issue date and adds an unsupported claim that it was a combined issue. The cited period is January–February 2000.  
  Proposed fix: <i>NLM Technical Bulletin</i>, 2000년 1~2월.
- **F27** (critical, segment 41): “참가자 모집을 시작한” applies the cutoff to the start of recruitment, not to the start of enrolling participants.  
  Proposed fix: 이 요건은 2005년 7월 1일 당일이나 그 이후에 참가자 등록을 시작한 임상시험에 적용됩니다.
- **F28** (minor, segment 56): The bracketed Korean title omits the project's first-person perspective and should match the corrections in segments 1 and 4.  
  Proposed fix: Why we timestamp our tests before looking at the results [우리가 결과를 보기 전에 검정에 타임스탬프를 찍는 이유]

## Could not verify

- The two OpenTimestamps commands mentioned in segments 24–25 are not included, so their preservation could not be checked.
- In segment 36, “That happens with the first study” could refer to the checks themselves or to the opportunity to perform them. The Korean chooses the latter; the English does not unambiguously settle the reference.
