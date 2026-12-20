# Translation review: /ja/research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `c63e0074b540eb2f15ce62576f008497b805e723a9875a278a2dba7daa9c741c`; 9854 tokens in, 2465 out; about $0.02.

## Verdict

Only after the fixes below. The standalone description needs a plain-language explanation of transaction costs, and the methods-note criteria need to make clear that a protocol, data and code are separately optional.

## Findings

- **F1** (major, segment 2): 「トランザクションコスト」 leaves the cost being studied unclear to a general reader seeing the description on its own. The English phrase is understandable without knowing specialist Bitcoin vocabulary.  
  Proposed fix: ビットコインの通貨構造、経済行動、取引にかかる費用（トランザクションコスト）、利用の変化に関する実証研究を、知見・データ・コードとともに閲覧できます。
- **F2** (major, segment 26): 「プロトコル、データ、コードを含むのは」 can read as a condition on including all three together. The English says that a note may include any of these items, but only if the note itself says so.  
  Proposed fix: プロトコル、データ、コードのいずれについても、ノート自体にその旨が明記されている場合に限り、含めます。

## Could not verify

Nothing listed.
