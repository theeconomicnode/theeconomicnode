# Translation review: /ko/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `efdda4731270c9a5943ad9000b898756543aa7e6160247ef8c69efe54ab44857`; 10000 tokens in, 4405 out; about $0.03.

## Verdict

Only after the fixes below. The translation preserves the page’s main disclosures and research distinctions, but it changes a time threshold, blurs what two example prompts ask the assistant to do, and leaves some references open to misreading.

## Findings

- **F1** (critical, segment 8): “일 분 안에 해 볼 수 있습니다” says the task can be done within a minute, which can include exactly one minute. “Under a minute” sets a strict upper bound.  
  Proposed fix: 1분이 채 걸리지 않습니다. 아무 연구나 열어 보세요.
- **F2** (major, segment 15): “무엇이 결론을 바꿀 수 있어?” asks what could change the conclusion. The English asks what would change it, not what might do so.  
  Proposed fix: "어떤 경우에 결론이 달라지는 거야?"
- **F3** (major, segment 17): “다른 연도, 다른 출력 크기, 다른 집계 방식을 찾아 달라고” makes the years, output sizes and counting methods themselves sound like things to find. The English asks the assistant to explore something the study did not test, using those as examples.  
  Proposed fix: 연구에서 시험하지 않은 사항을 살펴봐 달라고 요청해 보세요. 예를 들어 다른 연도나 다른 크기의 출력을 분석하거나 다른 집계 방식을 적용해 달라고 할 수 있습니다.
- **F4** (major, segment 25): “예를 들어 …과 페이지의 해당 위치로 가는 링크입니다” puts the link inside the example and leaves it unclear whether every finding has a link. The English lists a link to each finding as part of the file.  
  Proposed fix: <b>각 발견과 그 라벨</b>(예: "발견 1 [확증적; 관찰; 뒷받침됨; 해당 검정 포함]") 및 연구 페이지에서 각 발견으로 연결되는 링크.
- **F5** (major, segment 47): “비트코인 금액 반올림 연구” reads as a study of rounding amounts by applying an arithmetic operation. In context, the study measures whether amounts are already round.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/#finding-F1">비트코인 금액이 딱 떨어지는지 분석한 연구의 발견 1</a>
- **F6** (major, segment 58): “우리 연구를 사용하는 방법” omits “reusing” from the publication label. The English identifies the guide as being about putting already published research to further use.  
  Proposed fix: <span class="badge b-guide">안내서</span> 우리 연구를 재사용하는 방법을 안내하며, 실증적 발견은 아님

## Could not verify

- The Python script and sample answer referred to in segments 48–50 were not supplied, so the script and the references to the sample’s first and second sentences could not be checked against those materials.
