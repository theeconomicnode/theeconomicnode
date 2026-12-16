# Translation review: /ja/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `bd25b94752a8e0f99cf40f6d50588a948329e9840f5383037973061004ed6128`; 6828 tokens in, 3134 out; about $0.02.

## Verdict

Only after the fixes below. The translation makes the main chart’s finding less specific than the English and obscures how the note is classified and where readers can find the embed controls.

## Findings

- **F1** (critical, segment 32): 「切りのよい金額の出力に関する指標が低下している」 says that an unspecified indicator related to those outputs fell. The English identifies what became less common: amounts that are round in bitcoin.  
  Proposed fix: この研究のメイングラフは、ビットコインで表したときに切りのよい金額が以前ほど見られなくなっていることを示していますが、
- **F2** (major, segment 7): 「結果の種類も持たず」 reads as another statement that the note has no results, rather than the separate statement that no result type is assigned to it.  
  Proposed fix: 結果は報告せず、結果区分も付与されておらず、研究としても数えません。
- **F3** (major, segment 9): 「研究ページで再利用できる各グラフ」 can be read as charts that can be reused on the study page. The English locates the charts and their controls on the study page; it does not say that the charts are reused there.  
  Proposed fix: 研究ページでは、再利用できる各グラフの下に、折りたたまれた <b>Embed this chart</b>［このグラフを埋め込む］という操作欄があり、次の項目が用意されています。
- **F4** (major, segment 16): 「どんな大きさに拡大しても」 limits the no-blurring statement to enlargement. The English applies it to resizing in either direction.  
  Proposed fix: どんな大きさに拡大・縮小してもぼやけません。

## Could not verify

- Segment 32 does not specify whether the decline is measured as a count or a share; the underlying chart was not supplied.
- The rendered controls, credit band, and embedded examples referenced in the text were not supplied for comparison.
