# Translation review: /ko/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `402ebb1eafa598d9e9ec0157b8f42bff065a40383080e95f044eb0afcf5c9fd3`; 13116 tokens in, 4907 out; about $0.04.

## Verdict

Only after the fixes below. The title and heading can be read as instructions to write research, the data description does not clearly attach the 200-at-a-time limit to rows alone, and several passages blur what the connection provides.

## Findings

- **F1** (major, segment 1): “우리 연구 쓰기” can mean writing the research. The standalone title is about using existing research in an AI tool.  
  Proposed fix: AI 도구에서 우리 연구 활용하기
- **F2** (major, segment 2): “Claude, ChatGPT, 코딩 어시스턴트를” can read as a list of tools to connect together rather than alternatives. “출처로 밝히십시오” also leaves unclear what to cite.  
  Proposed fix: Claude, ChatGPT 또는 코딩 어시스턴트를 우리 비트코인 경제 연구에 연결하십시오. 연구를 검색하고, 발견을 그 한계와 함께 인용하며, 해당 연구를 출처로 밝힐 수 있습니다.
- **F3** (major, segment 3): “우리 연구 쓰기” can be read as writing research rather than using research that has already been published.  
  Proposed fix: AI 도구에서 우리 연구 활용하기
- **F4** (major, segment 5): “이 페이지의 나머지는 … 설정입니다” makes the rest of the page sound like a configuration itself rather than instructions for setting up the connection.  
  Proposed fix: 이 페이지의 나머지 부분에서는 AI 도구를 우리 연구 전체에 연결하려는 분들을 위해 설정 방법을 안내합니다.
- **F5** (major, segment 17): “차분한 날” sounds like a description of mood rather than a named category used as a research measure.  
  Proposed fix: “어떤 날을 ‘잠잠한 날’로 정의하며, 어떤 연구에서 그 척도를 쓰나요?”
- **F6** (major, segment 18): “작은 코인” is the first use of “코인” on the page, but it omits the required explanation. Readers may take it to mean a minor cryptocurrency rather than a separate piece of bitcoin.  
  Proposed fix: “작은 코인(비트코인의 개별 조각)을 다룬 연구에 사용된 데이터에서 2025년에 해당하는 행을 보여 주세요.”
- **F7** (major, segment 19): “더 느린 블록” makes the blocks themselves sound slow. The comparison concerns how far apart blocks were produced. “BibTeX 인용” should ask for a citation record, not a quotation.  
  Proposed fix: “블록이 더 긴 간격으로 생성됐을 때의 수수료를 다룬 연구의 BibTeX 인용 정보를 주세요.”
- **F8** (major, segment 20): “그들의 연구는 그것에 어떻게 응답하나요?” leaves “그것” unclear: it could refer to mining rather than to the outside papers.  
  Proposed fix: “채굴에 관한 외부 논문 중 어떤 것을 읽었고, 자체 연구에서는 그 논문들에 어떻게 답하나요?”
- **F9** (major, segment 22): “미리 정했는지, 탐색적인지” does not clearly identify the test as what was set in advance or exploratory. The bare “보여 주지 않는 것, 한계” also does not clearly refer back to each study.  
  Proposed fix: <b>연구와 발견</b>: 각 연구의 질문, 한 문장으로 정리한 발견, 모든 개별 발견과 각각을 어떻게 시험했는지(시험 방법을 미리 정했는지, 탐색적으로 시험했는지), 그리고 각 연구가 보여 주지 않는 점과 그 한계를 제공합니다.
- **F10** (major, segment 23): “각 숫자 뒤의 정확한 정의” can suggest a definition placed after each number. The English means the definition used for each published figure.  
  Proposed fix: <b>척도</b>: 발표된 각 수치에 적용된 정확한 정의를 우리 <a href="/methods/measures/">척도 페이지</a>에서 가져옵니다.
- **F11** (critical, segment 24): “모든 열 … 과 행 자체를 한 번에 200개씩” allows the batch size to apply to both columns and rows. The English says that only rows are returned 200 at a time. The placement of “무료로 재사용 가능, CC0” also makes it appear to qualify only the columns rather than the open data.  
  Proposed fix: <b>데이터</b>: 각 연구의 <a href="/data/">공개 데이터</a>(무료로 재사용 가능, CC0)의 모든 열을 제공하며, 실제 데이터 행은 한 번에 200개씩 제공합니다.
- **F12** (major, segment 25): The label “인용” can be read as quotations from the research. This item provides bibliographic citation information in three formats.  
  Proposed fix: <b>인용 정보</b>: 일반 텍스트, BibTeX, RIS 형식으로 제공하며 DOI가 포함됩니다.
- **F13** (major, segment 26): “전문을 읽은 작업에 대한 노트” makes the written works sound like tasks. “색인과 … 노트” also presents the notes as separate from the index rather than included in it.  
  Proposed fix: <b>외부 연구</b>: 우리가 전문을 읽은 문헌에 대한 노트가 포함된 <a href="/research-index/">비트코인 경제학 연구 색인</a>을 제공합니다.

## Could not verify

- Whether the Korean study pages use “Ask your AI” as the displayed button label in segment 5.
- Whether “calm day” already has an established Korean label on the measures or study pages referenced by segment 17.

## Minimal-diff review, 2026-12-28

Segments [24] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The translation should make clear that free reuse under CC0 applies to the open data as a whole, including the rows.

- **F14** (major, segment 24): Placing “(무료로 재사용 가능, CC0)” after “모든 열” makes the notice appear to apply only to the columns. In the English, it modifies “open data,” so it covers the rows as well.  
  Proposed fix: <b>데이터</b>: 각 연구의 <a href="/data/">공개 데이터</a>(무료로 재사용 가능, CC0)에 포함된 모든 열을 제공하며, 행 자체도 한 번에 200개씩 제공합니다.
