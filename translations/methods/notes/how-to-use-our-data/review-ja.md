# Translation review: /ja/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `e99a8a520613f38ec7f0aace8f5a9f17dc600bd5dff6afe16d8b236501d437bd`; 7112 tokens in, 2578 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to state exactly what the 2.0% measures and clarify what is available as a notebook and what CC0 does not require.

## Findings

- **F1** (critical, segment 22): 「2.0%が10,000 sats単位で切りがよかった」 does not clearly say that the original amounts were exact multiples of 10,000 sats. It can be read as referring to amounts rounded in increments of 10,000 sats.  
  Proposed fix: 2.0%の金額が10,000 satsの倍数でした。
- **F2** (major, segment 29): 「研究全体を再現する Jupyter ノートブックとして公開しており」 leaves the object of 「公開」 unstated and drops “also.” It can read as saying that the study itself was published as a notebook, rather than that a full reproduction is available as an additional resource.  
  Proposed fix: ノートブックで作業したい場合は、研究全体の再現手順を収めた <a href="https://jupyter.org/">Jupyter</a> ノートブックも公開しており、データセットの README からアクセスできます。
- **F3** (major, segment 36): 「引用は必須ではありません」 can mean that quoting is optional. The English specifically says that there is no obligation to cite the source. The same distinction applies to 「データセットとそのバージョンを引用すれば」 and 「引用ファイル」.  
  Proposed fix: CC0 なので出典の明記は必須ではありません。データを基に作ったものを公開する場合、データセットとそのバージョンを出典として明記すれば、読者は使用したデータを正確に特定できます。各研究ページの出典表記用ファイルには、データセットの項目が別に設けられています。

## Could not verify

Nothing listed.
