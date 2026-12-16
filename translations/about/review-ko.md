# Translation review: /ko/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `699f0574ddcb961a7339618484ee95389b75a7c772303595d92eb21b05945682`; 6382 tokens in, 7176 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the boundary between evidence and inference, state who performs the separate AI reviews, and restore the exact experience threshold and conflict-of-interest disclosures.

## Findings

- **F1** (critical, segment 7): In “저희가 그렇게 말하기 전에,” “그렇게” points back to what the Bitcoin evidence might suggest for economics more widely. The English instead identifies a separate class of claims that the project cannot make without evidence from other monetary systems.  
  Proposed fix: 모든 연구는 세 가지를 구분합니다. 비트코인에서 얻은 증거가 입증하는 것, 그 증거가 더 넓은 경제학적 맥락에서 시사할 수 있는 것, 그리고 다른 통화 시스템의 증거가 있어야 비로소 말할 수 있는 것입니다.
- **F2** (major, segment 9): “누구도 관리하지 않는 상태에서 화폐를 통해 협력” makes money a means of cooperating in general. Here the English says that people coordinate the operation of money itself without anyone in charge.  
  Proposed fix: 2009년부터 비트코인은 전 세계 사람들이 총괄하는 주체 없이 화폐 운용을 서로 조율할 수 있게 해 주었고, 그 원장의 모든 트랜잭션은 공개되어 있고 타임스탬프가 찍혀 있으며 저희 자체 풀 노드에서 확인할 수 있습니다.
- **F3** (major, segment 10): “중앙 권위” reads as abstract authority rather than a rule-setting body, and “화폐를 조직하는지” suggests organizing the currency itself rather than how people arrange and manage their money.  
  Proposed fix: 규칙을 정하는 중앙 기관이 없을 때 사람들이 돈을 어떻게 저축하고 쓰고 관리하는지, 그리고 그것이 화폐 자체에 대해 무엇을 말해 주는지 살펴볼 수 있는 드문 기회입니다.
- **F4** (major, segment 15): “검증은 확인 실행 전에 고정하고” says that verification in general is fixed, whereas the English says that the tests are fixed. The next clause also leaves unclear that those tests are what the separate AI reviewers challenge.  
  Proposed fix: <b>확인 가능한 방법</b><span>확인을 위한 실행 전에 테스트를 확정하고, 이후 별도의 AI 검토자들이 그 테스트에 이의를 제기합니다.</span>
- **F5** (major, segment 19): “저희가 아닌 것” reads as “things that are not us.” The heading introduces activities and services the project does not provide.  
  Proposed fix: 저희가 하지 않는 일
- **F6** (critical, segment 24): “검토에는 별개의 두 번째 개발사의 AI 시스템도 참여합니다” says that those systems also participate in reviews. The English credits systems from the separate developer with conducting reviews, not merely taking part.  
  Proposed fix: 연구 작업의 대부분(분석, 코드, 초안 작성, 재현, 검토)은 AI 시스템이 수행하며, 별개의 두 번째 개발 주체가 만든 AI 시스템이 검토를 수행합니다.
- **F7** (major, segment 25): “저희를 확인하는 방법” can read as instructions for checking the project's identity. The section explains how readers can check the project's claims about its work.  
  Proposed fix: 저희의 주장을 확인하는 방법
- **F8** (major, segment 27): “실행 전에 고정한 검증” refers to verification in general, not to the tests fixed before the run. Use the same term here as in segment 15.  
  Proposed fix: <b>실행 전에 확정한 테스트.</b> 각 연구의 프로토콜은 확인을 위한 실행 전에 고정되며 연구와 함께 발행됩니다.
- **F9** (major, segment 27): “하나를 검증하는 방법” leaves readers without a clear object to verify. The English “one” is not explicit either, though the context points to a protocol timestamp or its proof.  
  Proposed fix: If “one” means a timestamp: <a href="/methods/">저희의 방법</a>에서는 프로토콜의 타임스탬프를 검증하는 방법을 설명합니다. If it means the proof: <a href="/methods/">저희의 방법</a>에서는 타임스탬프 증명을 검증하는 방법을 설명합니다.
- **F10** (critical, segment 33): “십 년 이상” means ten years or more and includes exactly ten years. The English says more than ten years.  
  Proposed fix: 십 년이 넘는 온체인 연구 경험
- **F11** (critical, segment 34): “비트코인과 비트코인 관련 기업에 대한 투자를 보유” can describe investments in both, obscuring the distinct disclosure that the founder holds bitcoin itself.  
  Proposed fix: 창립자는 비트코인을 보유하고 있으며, 비트코인 관련 기업에 대한 투자 자산도 보유하고 있습니다.
- **F12** (critical, segment 34): “연구는 그러한 기업을 평가하지 않습니다” states the general practice but does not explicitly preserve the no-exceptions commitment in “never assess those companies.”  
  Proposed fix: 어떤 연구에서도 해당 기업을 평가하지 않습니다.
- **F13** (critical, segment 35): “통제하지는 않습니다” states that funders and clients do not exercise control but leaves implicit the categorical “never” in the editorial independence guarantee.  
  Proposed fix: 후원자와 고객은 질문을 제안하거나 조사에 자금을 댈 수 있지만, 어떤 경우에도 연구 방법, 발견 또는 발행을 통제하지 않습니다.
- **F14** (major, segment 36): “그 업무와 관련된 제안” points specifically to the professional engagements just listed. “Proposals relevant to its work” refers more broadly to the project's work.  
  Proposed fix: 프로젝트의 활동과 관련된 제안을 환영합니다.
- **F15** (major, segment 36): In “조직이 자체적으로 사용할 수 있도록 자체 측정 지표의,” the second “자체” can refer to the client organisation. The English says that The Economic Node prepares extracts or feeds of its own measures for the organisation to use.  
  Proposed fix: 또한 조직이 자체적으로 사용할 수 있도록 The Economic Node의 측정 지표를 맞춤형 데이터로 제공할 수 있습니다. 일회성 데이터 추출본이나 지속적으로 관리하고 문서화하는 데이터 피드 형태로 제공할 수 있습니다.

## Could not verify

- Segment 27: The supplied text does not establish whether “one” refers to a protocol timestamp or to its proof.
- Segment 33: “Bitcoin and technology companies” could mean Bitcoin itself and technology companies, or Bitcoin companies and technology companies. The Korean permits both readings as well.
