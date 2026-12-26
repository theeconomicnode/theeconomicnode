# Translation review: /ko/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `936380fc01a9e47755a2762329dbd04c0b968476afef995e370908877ff35a2e`; 18446 tokens in, 10174 out; about $0.07.

## Verdict

Only after the fixes below. The Korean changes who reviews the research, blurs what a timestamp proves and when a null result is inconclusive, and turns a limit on what coin movements can reveal into a claim that ownership did not change.

## Findings

- **F1** (major, segment 2): In the standalone description, “AI 검토자가 깨뜨리려 시도하며” leaves readers guessing what is being broken and reads as literal destruction rather than an attempt to find flaws. “연구 결과” also replaces the fixed term for “findings,” “발견,” and “미리” adds timing not stated in this description.  
  Proposed fix: 비트코인 연구에서 얻은 발견을 검증하는 방법을 설명합니다. 검증마다 계획을 적어 타임스탬프를 찍고, AI 검토자는 연구의 허점을 찾으려 합니다. 데이터와 코드, 비판과 정정도 공개합니다.
- **F2** (critical, segment 5): “그 계획의 증명” can be read as proof that the plan was sound. The record proves that the plan already existed; “타임스탬프” names the time record, not a proof of the plan’s validity.  
  Proposed fix: <b>결과를 보기 전에 검증 방법을 정합니다.</b> 연구를 실행하기 전에 무엇을 측정할지, 어떤 결과가 나오면 우리가 틀렸음이 입증되는지 적어 둡니다. 각 연구는 그 계획이 이미 존재했음을 입증하는 증거를 연구 실행 전에 비트코인의 공개 기록에도 남겼는지(즉, 타임스탬프를 찍었는지) 밝힙니다.
- **F3** (critical, segment 6): “다른 사람들이” says people conduct the review, contradicting the explicit disclosure that the reviewers are AI models, not people. “연구를 깨뜨리려” also reads as damaging the study rather than looking for flaws.  
  Proposed fix: <b>별도의 검토자가 연구의 허점을 찾으려 합니다.</b> 각 연구를 이렇게 검토하는 것은 사람이 아니라 AI 모델입니다. 검토자가 제기한 비판과 우리의 답변은 연구와 함께 공개합니다.
- **F4** (major, segment 7): “모든 숫자 뒤에 있는 코드” is a literal spatial rendering that obscures the reproducibility claim: the downloadable code is what was used to produce every reported number.  
  Proposed fix: <b>직접 확인할 수 있습니다.</b> 요약 데이터와 모든 수치를 산출하는 데 사용한 코드를 무료로 내려받을 수 있으며, 우리가 고친 오류는 빠짐없이 공개 목록에 올립니다.
- **F5** (major, segment 11): “그 질문을 반박해 봅니다” treats the question as a claim to refute. The step is to look first for reasons not to pursue the question.  
  Proposed fix: <b>다룰 만한 질문을 고르고,</b> 그 질문을 연구할 필요가 없다는 논거부터 찾아봅니다.
- **F6** (critical, segment 12): “계획의 증명을 비트코인에 기록합니다” can imply that Bitcoin records proof that the plan is valid, rather than evidence that it existed.  
  Proposed fix: <b>검증을 실행하기 전에 그 방법을 적어 두고,</b> 그 계획이 이미 존재했음을 입증할 증거를 비트코인의 공개 기록에 남깁니다.
- **F7** (major, segment 13): “그 결과를 다른 합리적인 선택들과 대조해” compares a result with choices. The check is whether the result holds when other reasonable choices are used.  
  Proposed fix: <b>적어 둔 대로 검증을 실행하고,</b> 다른 합리적인 선택을 했을 때도 결과가 유지되는지 확인합니다.
- **F8** (major, segment 14): “AI 검토자들이 깨뜨리려 시도하고” neither names the object nor makes clear that the reviewers try to find flaws in the study. “다시 만듭니다” in the heading likewise leaves unclear what is rebuilt.  
  Proposed fix: <b>연구에 대한 이의 제기를 요청하고 결과를 재현합니다.</b> AI 검토자들은 연구의 허점을 찾으려 합니다. 우리는 검토자들이 제기한 비판과 우리의 답변을 공개하고, 공개된 데이터로 모든 차트를 다시 만듭니다.
- **F9** (major, segment 17): “연구가 더하겠다고 주장하는 것” makes the contents entry sound like a promise of a future contribution. The section is about what a study claims it contributes.  
  Proposed fix: <a href="#adds">연구가 무엇을 더한다고 주장하는가</a>
- **F10** (major, segment 19): Quoted on its own, “그렇지만” reads as “however” and does not clearly preserve the explicit affirmative part of “yes, but.” This obscures the distinction between an affirmative answer and a qualified one.  
  Proposed fix: “그렇다”, “그렇다. 다만…”, “아니다”, “아무것도 없다” 모두 해당합니다.
- **F11** (major, segment 23): “질문을 반박해 봅니다” suggests trying to refute a claim. The three questions that follow explain that the team first tries to find reasons not to pursue the research question.  
  Proposed fix: <b>이의 제기.</b> 작업을 시작하기 전에 먼저 그 질문을 연구할 필요가 없다는 논거를 찾아봅니다. 잘못된 질문인가, 흥미롭지 않은가, 이미 다른 곳에서 답이 나왔는가?
- **F12** (major, segment 24): “무엇을 언제 찾았는지” can mean what was found and when, rather than what was searched for and when. “확장할지, 갱신할지, 깊이 파고들지, 차별화할지” also loses the reference to the earlier work and makes “differ” sound like a goal of making the study stand out.  
  Proposed fix: 무엇을 검색했는지와 검색한 시점을 기록합니다. 비슷한 연구가 있다는 것은 쓸모 있는 연구를 버릴 이유가 아닙니다. 유사한 선행 연구를 살펴본 결과에 따라, 우리 연구가 그 연구를 확장하는지, 갱신하는지, 더 깊이 살펴보는지, 아니면 그 연구와 다른지를 판단합니다.
- **F13** (critical, segment 26): “의미 있는 효과를 검증이 탐지하지 못한다면” can mean that this run failed to detect an effect. The rule applies when the test lacks the ability to detect an effect of an economically meaningful size, not whenever it happens to find none.  
  Proposed fix: 검증이 경제적으로 의미 있는 크기의 효과를 탐지할 수 없다면, 영(null) 결과는 “판단할 수 없었다”로 보고하며 “효과 없음”으로는 절대 보고하지 않습니다.
- **F14** (critical, segment 26): “그 날짜에 존재했음” says the plan existed on that date. The timestamp establishes a latest possible date: the plan already existed by then.  
  Proposed fix: 그러면 누구나 그 날짜까지 계획이 이미 존재했음을, 즉 결과가 나오기 전에 계획이 존재했음을 확인할 수 있습니다.
- **F15** (major, segment 28): “각 발견을 다시 실행합니다” makes the finding, rather than the analysis that produced it, the thing that is rerun. “핵심 결과를 약하게 만들더라도” refers to weakening the result itself, not to having to make a weaker claim in the headline.  
  Proposed fix: <b>다른 선택에서도 유지되는 발견.</b> 다른 분석 기간, 표본, 측정 방법, 데이터 합산 방법, 결측 데이터 처리 방법 등 당시 합리적으로 택할 수 있었던 다른 선택을 적용해 각 발견을 다시 검증합니다. 연구는 각 경우에 발견이 유지되는지, 약해지는지, 성립하지 않는지를 밝힙니다. 그 때문에 제목에 담긴 주장을 약하게 표현해야 하더라도 마찬가지입니다.
- **F16** (major, segment 30): “다른 개발사의 AI 모델” specifies a different company. The disclosure says the model is from a separate developer, without limiting that developer to a company.  
  Proposed fix: 각 연구는 별도의 개발 주체가 만든 AI 모델의 검토를 받습니다. 이 모델은 우리가 공개하는 버전의 데이터, 코드, 추론을 확인합니다.
- **F17** (major, segment 33): In “결과를 선행 연구와 전부 비교하고,” the scope of “전부” is unclear and can suggest comparison with all prior research. The English specifies that the study compares its full results with earlier work.  
  Proposed fix: <b>기여 점검.</b> 연구 결과 전체를 선행 연구와 비교하고, 이 연구가 무엇을 더하는지에 관한 설명을 결과와 출처가 뒷받침하는 범위로 줄입니다.
- **F18** (major, segment 34): “공개할 만큼 유익하지 않음” frames the decision as one about general usefulness. “Not informative enough to publish” is about whether the result tells us enough to warrant publication.  
  Proposed fix: “공개할 만큼 충분한 정보를 주지 못함”도 정당한 결과입니다.
- **F19** (major, segment 36): “다른 개발사의 AI 모델” again narrows “a separate developer” to a company.  
  Proposed fix: 별도의 개발 주체가 만든 AI 모델이 우리의 데이터, 코드, 추론에 이의를 제기합니다.
- **F20** (critical, segment 40): “움직이는 사람” suggests physical movement by a person, while the example is about a possible transfer between owners. “사람이 바뀐 것이 아니라” then suggests that ownership did not change, rather than that the study measures coin movements and does not report changes of ownership. The first use of “코인” also lacks the required gloss that it is a separate piece of bitcoin.  
  Proposed fix: <b>코인(비트코인의 개별 조각)이 이동했다고 해서 소유자가 바뀌었다는 뜻은 아닙니다.</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [비트코인에서 금액이 큰 코인이 더 빨리 이동하지만 그 격차는 줄었다]는 코인이 얼마나 자주 지출되는지 셉니다. 여기서 지출됐다는 것은 옮겨졌다는 뜻입니다. 코인은 같은 소유자의 지갑 사이에서도 이동할 수 있으므로, 이 연구가 보고하는 것은 코인의 이동이지 소유자 변경이 아닙니다.
- **F21** (major, segment 41): “비트코인 블록이 느려지면” can be read as blocks themselves moving or processing more slowly. The title is about blocks arriving at longer intervals.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [비트코인 블록이 나오는 간격이 길어지면 수수료가 오른다]
- **F22** (major, segment 43): “특정 시점에 있습니다” makes an output sound as though it exists at a particular instant, rather than saying when the amount is recorded. “기술적” is readily read as “technical,” not “descriptive,” and “스크립트” changes the glossary term “script,” which must remain unchanged.  
  Proposed fix: 비트코인의 공개 원장은 <b>출력</b>을 기록합니다. 출력은 특정 시점에 비트코인 네트워크에 기록되는 금액이며, 각 금액은 하나의 조건(script)으로 잠겨 있습니다. 출력은 지불도, 사람도, 구매도 아닙니다. 각 연구는 무엇을 세는지, 그 측정으로 무엇을 보여 줄 수 있고 무엇을 보여 줄 수 없는지, 그리고 발견이 서술적(무슨 일이 일어났는가), 예측적(그다음에 어떤 일이 일어나는 경향이 있는가), 인과적(무엇이 그 일을 일으키는가) 중 어느 유형인지 밝힙니다.
- **F23** (major, segment 49): “상장 기업” specifies exchange-listed companies, a narrower category than “public companies.” This changes which companies the disclosure says may be named.  
  Proposed fix: 공개 기업은 해당 기업이 직접 공개한 자료에 근거해 이름을 밝힐 수 있습니다.
- **F24** (major, segment 50): “연구가 더하겠다고 주장하는 것” changes a claim about the study’s contribution into a claim about what it will contribute later.  
  Proposed fix: 연구가 무엇을 더한다고 주장하는가
- **F25** (major, segment 55): “어떻게 찾았는지” can be read as how the team found the sources it lists, rather than how the search was conducted. The disclosure covers the search procedure, not just successful searches.  
  Proposed fix: 각 연구는 어디에서, 어떤 검색어로, 언제 검색했는지 공개하고, 검색에서 찾았지만 전문을 구하지 못한 관련 연구를 나열합니다.
- **F26** (major, segment 57): “그 연구가 다룬 작업” reads as tasks carried out in the study, not the sources the study examined or drew on. The distinction is between the works the study engaged with and a complete review of the field.  
  Proposed fix: 연구의 출처 목록에는 해당 연구에서 검토하거나 활용한 자료가 실립니다. 이 목록은 분야 전체를 빠짐없이 검토한 결과가 아닙니다.
- **F27** (major, segment 59): “새 문헌이 해석에 영향을 줄 때” can require an actual effect on the interpretation, whereas “bears on” also covers new literature relevant to the interpretation. “문구, 표현” collapses wording and presentation into two terms for phrasing, leaving out presentation changes.  
  Proposed fix: 발견, 공개된 수치, 차트 또는 해석이 바뀌거나 해석과 관련된 새 문헌이 나올 때마다 연구의 <b>새 버전</b>을 공개합니다. 문구, 제시 방식 또는 링크만 바뀌면 버전 번호는 그대로 유지합니다.
- **F28** (major, segment 62): “어떤 연구든 AI와 대화해 보는 것” does not clearly say that the study is the topic of the conversation. “모두” can also point to the two participation options just mentioned, rather than the guides and methods notes listed in the register.  
  Proposed fix: 참여하고 싶다면 가장 쉬운 두 가지 방법은 <a href="/methods/notes/asking-an-ai-about-a-study/">어떤 연구에 대해서든 AI와 대화해 보는 것</a>과, 무언가 틀렸거나 불완전해 보일 때 <a href="/challenge/">우리 연구에 이의를 제기하는 것</a>입니다. 가이드와 방법론 노트는 모두 <a href="/research/#methods-notes">연구 등록부</a>에도 올라 있습니다.

## Could not verify

- Whether the links in segment 8 use official destination-page titles or descriptive link text; the destination pages were not supplied.
- Whether the result labels in segment 35 match the wording on the Korean glossary page.
- Whether “이전 연구에 무엇을 더하는가” in segment 51 matches the heading used on the Korean study pages, and whether “마지막 개정” in segment 59 matches their displayed revision label.
