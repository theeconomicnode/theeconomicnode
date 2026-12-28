# Translation review: /ja/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f1c3730d9837562f11ec8b81f44cc8dc002c65a13dea29bf91289b4441c0674f`; 8381 tokens in, 2025 out; about $0.02.

## Verdict

Only after the fix below. The Japanese wording can make readers mistake a decline in the occurrence of outputs with round bitcoin amounts for a decline in the amounts themselves.

## Findings

- **F1** (critical, segment 32): 「ビットコイン建てで切りのよい金額が少なくなっている」 can be read as saying that the amounts themselves are getting smaller. The chart shows that outputs with amounts that are round when expressed in bitcoin are becoming less common; it does not establish what currency was used to set prices.  
  Proposed fix: この研究のメイングラフは、ビットコインで表すと切りのよい金額になる出力（アウトプット）が以前ほど見られなくなっていることを示していますが、［以下、引用はそのまま］。同じセグメントの末尾では「支払いではなく出力として記述してください」とし、「（アウトプット）」は初出だけに付けてください。

## Could not verify

- The supplied text does not specify whether the decline in segment 32 is measured as a count or a share.
- The chart artwork, credit band, and referenced code examples were not included in the supplied segments.

## Minimal-diff review, 2026-12-28

Segments [1, 3, 4, 5, 6, 8, 9, 10, 29, 38, 41, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish permission to reuse from price, identify the attribution readers must keep, and preserve the guide’s publication label and references to the study’s main chart.

- **F2** (major, segment 5): 「無料で使えます」 emphasizes price rather than permission to use the charts anywhere, whereas the page description uses 「自由に使えます」. 「私たちの出典表記」 can also be read as a citation supplied by the authors rather than credit identifying them as the source.  
  Proposed fix: はい。私たちのグラフは、印刷物を含め、どこでも自由に使えます。私たちを提供元として示すクレジットはすでに画像に入っているので、そのまま残してください。どのグラフの下でも、<b>Embed this chart</b>［このグラフを埋め込む］を開くとダウンロードできます。
- **F3** (major, segment 6): 「その研究の主要なグラフ」 can mean one of the study’s important charts. The English points to the specific main chart, called 「メイングラフ」 elsewhere in the guide.  
  Proposed fix: その研究のメイングラフ
- **F4** (major, segment 8): 「研究ではなく」 says broadly that the page is not research. The English disclosure is specifically that the page is not one of The Economic Node’s studies.  
  Proposed fix: <b>このページについて：</b>私たちが公開しているものの使い方を示すページです。私たちの研究の一つではなく、新しい知見を報告するものでもありません。
- **F5** (major, segment 9): In the license sentence, 「無料で使えます」 foregrounds lack of cost rather than the permission granted by CC BY 4.0, and 「出典を示せば」 can be read as asking only for a source reference rather than attribution. The surrounding instructions call the embedded attribution 「クレジット」.  
  Proposed fix: すべてのグラフは、<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> のもとで自由に使えます（クレジットを明記すれば再利用できます）。
- **F6** (major, segment 29): 「その研究の主要なグラフ」 does not clearly identify the specific downloadable main chart referred to elsewhere as 「メイングラフ」.  
  Proposed fix: その研究のメイングラフ
- **F7** (major, segment 41): 「研究の使い方」 could describe how to apply the research itself. The standalone label identifies a guide to reusing published research material.  
  Proposed fix: <span class="badge b-guide">ガイド</span> 私たちの研究の再利用ガイドであり、実証的な知見ではありません
