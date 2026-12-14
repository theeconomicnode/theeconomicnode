# Translation review: /ja/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `3d48c05ef5c381d33937a55faefcb2311d5ea59cd21d7753933b17fa8efb8df4`; 6819 tokens in, 3253 out; about $0.02.

## Verdict

Only after the fixes below. Clarify how the image is embedded, what the licence requires, and what makes a copy fixed. Describe the chart’s decline without implying an absolute count that the English does not specify.

## Findings

- **F1** (major, segment 11): 「同じ画像を自分のページからリンクする」reads as adding a click-through link to the image. In context, these controls let readers display the same hosted image on their own page.  
  Proposed fix: <b>Copy image URL</b> と <b>Copy HTML embed code</b>：同じ画像を URL で参照し、自分のページに表示するためのものです。
- **F2** (major, segment 17): 「これはライセンスが求める表示」can imply that the licence requires this particular band. The English identifies the requirement as attribution, which the band provides.  
  Proposed fix: クレジット帯は切り取らないでください。この帯にはライセンスが求める出典表示があり、読者がグラフに伴う限界を確認する手がかりにもなります。
- **F3** (major, segment 30): 「変わってはいけないコピー」describes a copy that must not change, rather than one that cannot change when the hosted image is updated.  
  Proposed fix: アーカイブ、論文、印刷配布資料などに、公開元で画像が更新されても変わらないコピーが必要な場合は、SVG をダウンロードするか、バージョン付きの知見カードを使ってください。
- **F4** (critical, segment 32): 「以前より少なく現れる」can be read as saying that the number of outputs with bitcoin-round amounts fell. The English says the measure fell without specifying whether it is a count or a share.  
  Proposed fix: 研究#1のメイングラフは、ビットコイン単位で切りのよい金額の出力に関する指標が低下していることを示していますが、

## Could not verify

- The exact measure behind the decline in segment 32 cannot be determined from the supplied segments.
- The rendered control labels, SVG credit-band text, and code examples and output introduced by the prose were not supplied.
