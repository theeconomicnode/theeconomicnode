# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `5ff91ad5ffc7f52d53abeca25bc49e5f2e44da5f36f6cfdfbacbad887ffe8dca`; 6096 tokens in, 8146 out; about $0.05.

## Verdict

아래 수정 사항을 반영한 뒤에만 번역본임을 명시해 게시할 수 있습니다. 특히 원장 데이터를 나누는 시간 단위와 프로토콜 작성·타임스탬프의 시점이 원문과 같은 범위를 가리키도록 고쳐야 합니다.

## Findings

- **F1** (minor, segment 1): ‘우리가 사용할 검정’은 ‘our tests’에 없는 미래의 사용 계획을 덧붙입니다.  
  Proposed fix: 결과를 보기 전에 우리의 검정에 타임스탬프를 찍는 이유
- **F2** (major, segment 2): ‘비트코인 블록체인으로’는 비트코인을 타임스탬프를 찍는 수단으로 표현합니다. ‘on Bitcoin’은 타임스탬프가 기록되는 곳을 가리킵니다.  
  Proposed fix: 확인 데이터를 살펴보기 전에 각 연구의 검정을 문서로 기록하고 비트코인상에서 그 기록에 타임스탬프를 찍는 이유, 그리고 그렇게 하는 것이 증명하는 것과 증명하지 않는 것.
- **F3** (minor, segment 4): ‘우리가 사용할 검정’은 ‘our tests’에 없는 미래의 사용 계획을 덧붙입니다.  
  Proposed fix: 결과를 보기 전에 우리의 검정에 타임스탬프를 찍는 이유
- **F4** (critical, segment 9): ‘하루 중 시간대별’은 ‘by hour of the day’의 한 시간 단위를 명시하지 않아 오전·오후처럼 더 넓은 구간도 포함하는 것으로 읽힙니다. 또한 나열에 ‘or’에 해당하는 말이 없어 네 기준을 모두 함께 적용하는 것으로 읽힐 수 있습니다.  
  Proposed fix: 연도별, 출력 크기별, 하루 중 한 시간 단위 구간별 또는 script 유형별로 원장을 나누면 무언가는 놀라워 보이기 마련입니다.
- **F5** (major, segment 9): ‘분석 구간, 임계값, 비교 집단을 고르기’는 세 가지를 함께 고르는 것으로 읽힐 수 있습니다. 원문은 ‘the window, threshold or comparison group’으로 각각을 선택 가능한 항목으로 제시합니다.  
  Proposed fix: 결과를 볼 수 있게 된 뒤에 검정을 고르면, 의도하지 않더라도 패턴이 가장 강해 보이게 하는 분석 구간이나 임계값 또는 비교 집단을 고르기 쉽습니다.
- **F6** (major, segment 14): ‘사용할 데이터의 구체적 범위’는 ‘the exact data’를 범위의 문제로 좁히고 정확히 명시한다는 뜻을 약화합니다. 원문은 블록 범위뿐 아니라 관찰로 인정하는 기준과 제외 기준도 정합니다.  
  Proposed fix: 정확히 어떤 데이터를 사용할지: 블록 범위, 무엇을 하나의 관찰로 볼지, 무엇을 제외할지
- **F7** (minor, segment 33): ‘값을 계산할 수 없는 경우’는 원문에 없는 ‘값’을 계산 대상으로 명시합니다. 원문의 예는 문서에 적힌 대로 계산으로 구현할 수 없는 정의입니다.  
  Proposed fix: 예를 들어, 문서에 적힌 대로는 계산으로 구현할 수 없는 정의가 있을 수 있습니다.
- **F8** (critical, segment 35): ‘확인 데이터를 살펴보기 전인 2026년 12월에’는 12월 전체가 확인 데이터를 검토하기 전이었다는 뜻으로 읽힐 수 있습니다. 원문은 그달에 이루어진 작성과 타임스탬프 작업이 해당 연구의 확인 데이터 검토보다 앞섰다고만 밝힙니다.  
  Proposed fix: <b>완료:</b> 첫 연구들의 확인 프로토콜은 2026년 12월에 작성되었고 같은 달에 타임스탬프가 찍혔습니다. 두 작업 모두 해당 연구의 확인 데이터를 살펴보기 전에 이루어졌습니다.
- **F9** (minor, segment 35): ‘프로토콜 하나에 이미 수정이 필요해’는 일반적인 수정의 필요성을 말합니다. 원문은 ‘an amendment’가 필요했다고 하며, 이 용어의 지정 번역은 ‘수정안’입니다.  
  Proposed fix: 그중 한 프로토콜에는 이미 수정안이 필요했고, 그 수정안을 별도 파일로 작성해 그 파일에 따로 타임스탬프를 찍었습니다.
- **F10** (critical, segment 36): ‘이는 첫 연구와 함께 가능해집니다’는 ‘That happens with the first study’를 가능 여부로만 해석합니다. 원문은 ‘That’이 검증·비교 자체인지 그 기회인지를 다시 명시하지 않고, 그 시점을 첫 연구에 연결합니다.  
  Proposed fix: 이는 첫 연구가 발표될 때 이루어집니다.
- **F11** (minor, segment 37): ‘우리가 연구를 진행하는 방식’은 연구 수행 전반을 가리킵니다. ‘how our methods work’의 링크 문구는 연구 방법이 어떻게 작동하는지에 초점을 둡니다.  
  Proposed fix: 각 연구가 거치는 전체 과정을 보려면 <a href="/methods/">우리 연구 방법이 어떻게 작동하는지 설명한 페이지</a>를 참고하십시오.
- **F12** (minor, segment 50): 인용 제목의 번역에서 ‘우리가 사용할 검정’은 ‘our tests’에 없는 미래의 사용 계획을 덧붙입니다.  
  Proposed fix: [결과를 보기 전에 우리의 검정에 타임스탬프를 찍는 이유]

## Could not verify

- 24–25번에서 언급하는 두 OpenTimestamps 명령 자체는 제공되지 않아 명령 표기와 순서를 대조할 수 없었습니다.
