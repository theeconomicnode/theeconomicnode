# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `fe9f53cdca5abf932850e605b3d2a27ddeb2a17edb47380bc22c9548340c85c9`; 8132 tokens in, 4865 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish an unassigned result type from the absence of results, preserve the scope of the test-design disclosure, and make clear when a sentence describes an interpretation or an assessment of a finding.

## Findings

- **F1** (major, segment 7): 「結果の種類も持たず」 reads as another statement about the absence of results. “Carries no result type” separately says that the note is not assigned a result-type classification.  
  Proposed fix: 結果は報告しておらず、結果の種別も付与されていません。研究としても数えません。
- **F2** (critical, segment 23): 「検証の手順を設計したかどうか」 narrows the disclosure to whether the test procedure was designed before the relevant data were examined. The English refers to the test design as a whole, not just its procedure.  
  Proposed fix: その検証自体を関連データの確認前に設計したかどうかは、別に記載しています。
- **F3** (major, segment 23): 「解釈を検証した結果であるかのように引用する」 can be read as referring to the result of testing the interpretation. The English says that the interpretation itself is cited as though it were a tested result.  
  Proposed fix: 解釈的な知見を、検証を経た結果であるかのように引用するのは、慎重に行われた研究が誤って引用される最もよくあるパターンです。
- **F4** (critical, segment 24): 「相反する結果あり」 says that conflicting results exist. As a status label, “contradicted” records the assessment that later results contradict the finding itself.  
  Proposed fix: 知見の<b>状態</b>（支持、限定付き、後続研究の結果と矛盾する、など）は、研究のバージョンとは別のものです。

## Could not verify

- The BibTeX example introduced in segment 15, the dataset citation entry introduced in segment 19, and the Python snippet and its output introduced in segments 25–26 were not supplied.
