# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `af3067f76bae375611dc9938553b462f151e4db35563b81b3969070d55d7bfbd`; 6078 tokens in, 6822 out; about $0.04.

## Verdict

아래 수정 사항을 반영한 뒤에만 번역본으로 표시해 게시할 수 있습니다. 특히 타임스탬프로 입증할 수 없는 사항, 선택적 공개의 가능성, 수정안 작성과 타임스탬프의 시점을 원문과 일치시켜야 합니다.

## Findings

- **F1** (minor, segment 1): ‘우리가 사용할 검정’은 원문의 ‘our tests’에 향후 사용한다는 뜻을 덧붙입니다.  
  Proposed fix: 결과를 보기 전에 우리가 검정에 타임스탬프를 찍는 이유
- **F2** (minor, segment 2): ‘비트코인 블록체인으로’는 비트코인을 타임스탬프를 찍는 수단으로 표현합니다. 원문의 ‘on Bitcoin’은 타임스탬프가 어디에 기록되는지를 나타냅니다.  
  Proposed fix: 확인 데이터를 살펴보기 전에 각 연구의 검정을 문서에 기록하고 비트코인상에서 그 기록에 타임스탬프를 찍는 이유, 그리고 이것이 증명하는 것과 증명하지 않는 것.
- **F3** (minor, segment 4): ‘우리가 사용할 검정’은 1번과 마찬가지로 ‘our tests’에 향후 사용한다는 뜻을 덧붙입니다.  
  Proposed fix: 결과를 보기 전에 우리가 검정에 타임스탬프를 찍는 이유
- **F4** (minor, segment 9): ‘분석 구간, 임계값, 비교 집단을 고르기’는 세 가지를 모두 고른다는 뜻으로 읽힐 수 있습니다. 원문은 ‘or’로 선택지를 제시합니다.  
  Proposed fix: 패턴이 가장 강해 보이는 분석 구간, 임계값 또는 비교 집단을 고르기 쉽습니다.
- **F5** (major, segment 14): ‘정확한 데이터’는 오류가 없는 데이터를 뜻하는 것으로 읽힙니다. ‘the exact data’는 어떤 데이터를 사용할지 구체적으로 지정한다는 뜻입니다.  
  Proposed fix: 사용할 데이터의 구체적 범위: 블록 범위, 무엇을 하나의 관찰로 볼지, 무엇을 제외할지
- **F6** (minor, segment 25): ‘그것을 증명하는지’는 블록이 지문 자체의 정확성을 증명하는 것처럼 읽힐 수 있습니다. ‘attests to it’은 블록이 그 지문에 대한 증거가 된다는 뜻입니다.  
  Proposed fix: 첫 번째 명령은 지문을 출력하고, 두 번째 명령은 그 지문의 존재를 뒷받침하는 비트코인 블록이 어느 것인지 확인합니다.
- **F7** (critical, segment 28): ‘우리도 그렇다고 주장하지 않습니다’의 ‘그렇다’는 바로 앞의 ‘증명하지 않으며’를 가리키는 것으로 읽힐 수 있습니다. 원문은 타임스탬프가 세 가지 사항을 증명한다고 주장하지 않는다는 뜻입니다.  
  Proposed fix: 타임스탬프는 다음 세 가지를 증명하지 않습니다. 우리도 타임스탬프가 이를 증명한다고 주장하지 않습니다.
- **F8** (critical, segment 30): ‘검정 기준을 충족하는 결과가 나온’은 ‘the one that worked’를 공식 검정 기준을 충족한 경우로 한정합니다. 원문은 선택적 공개의 가능성을 그런 경우로 한정하지 않습니다.  
  Proposed fix: 누군가 여러 프로토콜에 타임스탬프를 찍고 그중 결과가 잘 나온 것 하나만 공개할 수도 있습니다.
- **F9** (minor, segment 33): ‘값을 계산할 수 없는’은 원문에 없는 계산 대상인 ‘값’을 덧붙입니다.  
  Proposed fix: 예를 들어, 문서에 적힌 정의대로는 계산할 수 없는 경우가 있습니다.
- **F10** (critical, segment 33): ‘확인 결과를 살펴보기 전에 … 수정안을 작성하고, 그 수정안에 별도로 타임스탬프를 찍습니다’는 작성에만 시점 제한이 걸리는 것으로 읽힐 수 있습니다. 원문에서는 자체 타임스탬프를 갖춘 수정안이 결과 검토 전에 마련됩니다.  
  Proposed fix: 수정할 때는 날짜를 명시한 새 수정안을 작성하고 그 수정안에 별도로 타임스탬프를 찍습니다. 두 작업 모두 확인 결과를 살펴보기 전에 마칩니다.
- **F11** (minor, segment 35): ‘이미 수정이 필요해’는 일반적인 수정이 필요했다는 뜻입니다. 원문은 정해진 절차에 따른 ‘수정안’이 이미 필요했다고 명시합니다.  
  Proposed fix: 그중 프로토콜 하나에는 이미 수정안이 필요했습니다. 그 수정안은 별도 파일로 작성하고 해당 파일에 따로 타임스탬프를 찍었습니다.
- **F12** (minor, segment 37): ‘우리가 연구를 진행하는 방식’은 링크가 가리키는 내용을 연구 진행 전반으로 넓힙니다. 원문의 ‘how our methods work’는 연구 방법이 어떻게 적용되는지에 초점을 둡니다.  
  Proposed fix: 각 연구가 거치는 전체 과정은 <a href="/methods/">우리의 연구 방법이 어떻게 적용되는지 설명하는 페이지</a>를 참고하십시오.
- **F13** (major, segment 46): ‘본문’은 제목이나 기타 텍스트를 제외한 본문만 CC BY 4.0의 적용 대상이라는 뜻으로 읽힐 수 있습니다. 원문은 ‘Text’라고 하며 적용 범위를 본문으로 한정하지 않습니다.  
  Proposed fix: 텍스트: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; 이 노트의 코드: MIT. <a href="/licence/">자세히</a>
- **F14** (minor, segment 50): 대괄호 안의 번역 제목에도 1번과 마찬가지로 원문에 없는 ‘사용할’이 들어 있습니다.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [결과를 보기 전에 우리가 검정에 타임스탬프를 찍는 이유]. 방법론 노트. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- 24–25번에서 언급하는 OpenTimestamps 명령 두 개는 제공된 세그먼트에 없어 명령문 자체가 그대로 유지되었는지 확인할 수 없습니다.
- 36번의 ‘That happens with the first study’에서 ‘That’이 외부 대조·비교가 실제로 이루어진다는 뜻인지, 첫 연구 발표와 함께 가능해진다는 뜻인지는 원문만으로 확정할 수 없습니다. 번역은 후자를 택했습니다.
