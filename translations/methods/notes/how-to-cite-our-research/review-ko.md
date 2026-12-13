# Translation review: /ko/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `e5e8f6fb30e9bcb2c052f840361daf0ae6b3764ac354580984bbb90e514104c1`; 7466 tokens in, 5071 out; about $0.03.

## Verdict

Only after the fixes below. The Korean repeatedly describes copy-ready citations as quotations, and the citation-key example can make readers mistake the study number for part of the version.

## Findings

- **F1** (major, segment 2): “준비된 인용문” means ready-made quotations, not ready-to-copy citations. “번호가 붙은 발견” also leaves implicit that a reader can cite one individual finding.  
  Proposed fix: 비트코인 연구에 대해 쓰시나요? 연구 전체나 그 데이터, 또는 번호가 붙은 발견 하나를 인용하는 방법을 안내합니다. 바로 복사할 수 있는 인용 표기, BibTeX·RIS 파일, 발견별 링크도 제공합니다.
- **F2** (major, segment 5): “바로 복사할 수 있는 인용문” suggests that the study supplies excerpts to quote, rather than citation text for the study, its data and each numbered finding.  
  Proposed fix: 모든 연구에는 연구 전체, 해당 연구의 데이터, 번호가 붙은 각 발견에 대한 인용 표기가 마련되어 있어 바로 복사할 수 있습니다.
- **F3** (major, segment 9): “우리가 생성하는 모든 인용문” says that the version is named in every generated quotation. The English says it is named in every generated citation.  
  Proposed fix: 그래서 우리가 만드는 모든 인용 표기에는 버전을 명시하며, 여러분도 인용할 때 버전을 밝혀야 합니다.
- **F4** (major, segment 11): “준비된 인용문” makes the heading promise ready-made quotations rather than citations.  
  Proposed fix: 모든 연구 페이지에서 바로 복사할 수 있는 인용 표기
- **F5** (major, segment 12): “세 가지 스타일 … 의 인용문” and “인용문을 복사하는 버튼” describe three versions of a quotation and a button to copy it. Plain, APA and Chicago are citation styles.  
  Proposed fix: 본문 뒤의 접힌 <b>Cite this study</b> [이 연구 인용하기] 섹션에는 세 가지 형식(기본 형식, APA, Chicago)의 인용 표기와 이를 복사하는 버튼, 그리고 두 개의 파일이 있습니다.
- **F6** (critical, segment 16): “버전 1.0이면 1과 v10” makes both key components sound as though they follow from the version. In this example, “1” identifies the study and “v10” identifies version 1.0.  
  Proposed fix: 키에는 연구 번호와 버전이 들어 있습니다(이 예에서 연구 번호는 1이고, 버전 1.0은 v10으로 표기합니다).
- **F7** (major, segment 23): “사전 확인 설계 없이” can be read as saying there was no design for a preliminary check. The distinction is that no design for confirming the finding had been worked out beforehand.  
  Proposed fix: <b>탐색적</b> 발견은 확인을 위한 설계를 미리 마련하지 않은 상태에서 관찰하거나 조사한 것입니다.
- **F8** (major, segment 24): “그 발견을 재연하거나” reads as reenacting the finding, not scientifically replicating it. Replication is one of the reasons the finding’s status can change.  
  Proposed fix: 상태는 현재의 평가이며, 이후 연구가 그 발견을 재현하거나, 단서를 달거나, 반박하면 바뀝니다.
- **F9** (major, segment 25): “준비된 인용문” describes another quotation. The file contains the finding verbatim and, separately, a ready-made citation for it.  
  Proposed fix: 각 연구의 팩트 파일 <code>/data/&lt;study&gt;/facts.json</code>에는 모든 발견의 원문이 각각의 라벨, 상태, 링크, 바로 복사할 수 있는 인용 표기와 함께 들어 있으며, 연구의 "보여 주지 않는 것" 문장도 들어 있습니다.
- **F10** (major, segment 30): “인용문에 있는” places the stable versioned address in a quotation rather than in the citation. “데이터 다운로드” can also read as the act of downloading, rather than the downloadable data that are archived.  
  Proposed fix: 그전까지는 인용 표기에 포함된 버전별 웹 주소가 안정적인 참조처입니다. DOI와 별개로, 발표된 각 연구의 페이지, 연구 자료 페이지, 다운로드용 데이터, 코드 파일은 발표 후 <a href="https://web.archive.org/">Internet Archive</a>에 저장되고, 공개 저장소는 <a href="https://www.softwareheritage.org/">Software Heritage</a>로 보내집니다.
- **F11** (major, segment 33): “적대적 검토” can suggest hostility rather than a review designed to challenge the research. The unstated subject of “학술지의 동료 심사가 아니며” also leaves it unclear whether the disclaimer refers to those checks or to the studies themselves.  
  Proposed fix: <b>동료 심사를 거쳤다고 말하기.</b> 우리 연구는 미리 정해 둔 프로토콜에 따라 검정되며, 데이터와 코드와 함께 발표되고, 연구의 주장과 근거에 반론을 제기하는 방식의 검토를 거칩니다. 이런 검토는 학술지의 동료 심사가 아니므로, 인용할 때 동료 심사를 거친 것처럼 암시해서는 안 됩니다.
- **F12** (major, segment 34): “잔돈” can mean small denominations or small amounts. Here “change” means transaction outputs that return funds to the sender, regardless of their size.  
  Proposed fix: 우리 지표는 트랜잭션 출력을 세며, 여기에는 보내는 쪽에 돌아가는 거스름돈과 일괄 이체가 포함됩니다.

## Could not verify

- The BibTeX example, dataset citation entry, five-line Python example and its output are referenced but not included in the supplied segments, so their preservation could not be checked.
