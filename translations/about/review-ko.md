# Translation review: /ko/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ef1bdb4f679c7f230b0084f4f4f3a3ce8c354f4e8bdb7e51db96aaf3af96f21c`; 15494 tokens in, 6829 out; about $0.10.

## Verdict

Only after the fixes below. The Korean needs to preserve the stated timing of client disclosures and clarify who makes design decisions, what the timestamp proves, and what is already running. The scope of the founder’s early-stage investment experience also needs clarification before that sentence is finalized.

## Findings

- **F1** (major, segment 16): “자신에게 올라온 설계 결정도 내립니다” can read as though completed design decisions are passed up to the founder. The English says the founder makes the decisions on design matters referred to them.  
  Proposed fix: 창립자 겸 연구 책임자가 저희가 발행하는 내용에 책임을 지며, 판단을 요청받은 연구 설계 사안에 대해서도 직접 결정합니다.
- **F2** (major, segment 18): “비트코인과 기술 기업의 초기 단계 투자자” can readily be read as investing in bitcoin itself and in technology companies. If “Bitcoin” modifies “companies” in the English, that reading obscures the founder’s experience investing in Bitcoin companies.  
  Proposed fix: If “companies” applies to both sectors, use “비트코인 관련 기업과 기술 기업에 초기 단계에서 투자한 경험도 있습니다.” If it means bitcoin itself plus technology companies, use “비트코인에 초기부터 투자했고 기술 기업에도 초기 단계에서 투자한 경험이 있습니다.”
- **F3** (critical, segment 19): “의뢰를 수락하기 전에” commits to disclosure before the request is accepted. The English says before the engagement, without specifying acceptance as the deadline.  
  Proposed fix: 연구와 관련된 이해관계는 해당 연구 페이지에서 독자에게 공개하고, 고객에게는 해당 업무가 시작되기 전에 공개합니다.
- **F4** (major, segment 20): “후원자와 고객” can be read as referring only to sponsors or donors and clients, particularly after “용도에 제한이 없는 후원.” The English restriction applies to all funders, including grantmakers and institutional funders.  
  Proposed fix: 자금 제공자와 고객은 질문을 제안하거나 조사에 자금을 댈 수 있지만, 어떤 경우에도 방법, 발견, 발행을 통제하지 않습니다.
- **F5** (major, segment 24): “실행 전에 고정한 검정” reads as referring specifically to statistical hypothesis tests. The English heading refers more broadly to the tests in each study’s test plan.  
  Proposed fix: <b>실행 전에 고정한 테스트.</b>
- **F6** (major, segment 24): “그 계획의 날짜가 적힌 증명” can mean proof bearing the date of the plan itself. The English refers to a dated proof and what it shows about when the proof was recorded on the ledger.  
  Proposed fix: 그 계획에 대한 증명을 날짜와 함께 비트코인의 공개 원장에도 남긴 경우(타임스탬프), 그 증명으로 언제 원장에 남겼는지 확인할 수 있습니다.
- **F7** (major, segment 24): “검증 방법” leaves readers guessing what the methods page shows them how to verify. In context, “verify one” refers to an individual timestamp.  
  Proposed fix: 개별 타임스탬프를 검증하는 방법은 <a href="/methods/">저희의 방법</a>에서 설명합니다.
- **F8** (major, segment 27): Bare “지문” ordinarily means a person’s fingerprint. In this verification instruction, it needs to be clear that the fingerprints identify the files.  
  Proposed fix: 각 연구의 데이터, 코드, 프로토콜은 파일을 식별하는 디지털 지문과 함께 나열되고 저희 공개 키로 서명되어 있어
- **F9** (major, segment 47): “실제로 보여 준 것” can mean something was merely presented, rather than shown to work. This blurs the distinction between what has been built and what has been demonstrated.  
  Proposed fix: 저희는 설계된 것, 구축된 것, 실제로 작동함을 보여 준 것을 구분합니다.
- **F10** (major, segment 47): “잠긴 테스트 계획은 현재 운영되고 있습니다” makes the plans themselves sound as though they are being administered. The operational claim is that testing under locked plans is already running.  
  Proposed fix: 풀 노드는 현재 가동 중이며, 데이터 스캔과 고정된 계획에 따른 테스트도 현재 진행 중입니다.

## Could not verify

- Segment 18: The English does not unambiguously establish whether “Bitcoin and technology companies” means two categories of companies or bitcoin itself plus technology companies.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should make clear what was fixed before the analysis, what readers can verify, and which public record and prior work the project relies on.

- **F11** (major, segment 24): The heading uses “검정,” which can imply a formal statistical test or certification. The English heading refers more broadly to the tests in each study’s plan, called “테스트” in the next sentence.  
  Proposed fix: <b>분석 실행 전에 확정한 테스트.</b>
- **F12** (major, segment 24): “검증 방법” drops the object of “verify one,” so readers may think the linked methods explain how to verify the study or its results rather than a timestamp.  
  Proposed fix: 타임스탬프를 검증하는 방법은 <a href="/methods/">저희의 방법</a>에서 설명합니다.
- **F13** (major, segment 37): “공개 기록” leaves the source unspecified. “Its public record” identifies Bitcoin’s own public record as the evidence used to test the claims.  
  Proposed fix: 공개 기록과 대조해 → 비트코인의 공개 기록과 대조해
- **F14** (major, segment 37): “앞선 연구” limits the attribution commitment to prior research. “Earlier work” also covers other work the project uses.  
  Proposed fix: 사용한 데이터와 앞선 작업의 출처를 밝힙니다.
