# Translation review: /ko/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9b39141fe0a3b47b398720dcb81386a288433abe6adf09d31063d63edbf927a1`; 6412 tokens in, 4337 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify what the project studies, what readers can verify, when conflicts are disclosed to clients, and what the custom data service provides.

## Findings

- **F1** (major, segment 4): “실증적 비트코인 경제학을 연구합니다” makes empirical Bitcoin economics sound like the subject being studied. The English says the project practises that discipline to study Bitcoin itself.  
  Proposed fix: The Economic Node는 실증적 비트코인 경제학 연구를 수행합니다. 이는 비트코인의 관찰 가능한 역사, 구조, 작동 양상을 바탕으로 비트코인을 통화·경제 시스템으로 연구하는 것입니다.
- **F2** (major, segment 25): “저희의 주장을 확인하는 방법” sounds like a guide to checking the project's research claims. The heading introduces ways to verify how the project actually operates.  
  Proposed fix: 저희가 일하는 방식을 확인하는 방법
- **F3** (major, segment 27): “타임스탬프 증명을 검증하는 방법” specifies that the object of verification is the timestamp proof. The English “verify one” does not unambiguously identify that object.  
  Proposed fix: 검증 방법은 <a href="/methods/">저희의 방법</a>에서 설명합니다.
- **F4** (critical, segment 34): “업무를 맡기 전에 고객에게” can read as the project disclosing an interest before delegating work. The disclosure commitment is tied to the start of the engagement with the client.  
  Proposed fix: 연구와 관련된 이해관계는 해당 연구 페이지에서 독자에게 공개하고, 고객과의 업무가 시작되기 전에 해당 고객에게도 공개합니다.
- **F5** (major, segment 36): “측정 지표로 만든 맞춤형 데이터(일회성 추출, 또는 유지·문서화되는 피드)” can suggest newly derived data. The English offers a selection from the project's measures, either as a one-off extract or as a maintained and documented feed.  
  Proposed fix: 또한 조직이 자체적으로 사용할 수 있도록 The Economic Node의 측정 지표에서 필요한 데이터를 추려 일회성 추출본이나 지속적으로 관리되고 문서화되는 데이터 피드 형태로 마련할 수 있습니다.

## Could not verify

- Segment 27: The supplied text does not settle what “one” refers to in “verify one.” The linked methods page was not provided.
