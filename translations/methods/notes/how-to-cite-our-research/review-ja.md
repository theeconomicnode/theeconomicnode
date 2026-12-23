# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `95dc7ea69c09ce92a55f42d2967e1018a9ee6a0201057c4cfe1936316b6faab2`; 9966 tokens in, 3067 out; about $0.03.

## Verdict

Only after the fixes below. The translation should distinguish the observed decline in round bitcoin amounts from a decline in rounding activity and clarify the instructions for citing and locating research materials.

## Findings

- **F1** (major, segment 17): 「このファイルを参考文献に加え」 reads as an instruction to list the .bib file itself as a reference, rather than to use it as the bibliography data source.  
  Proposed fix: このファイルを BibTeX の参考文献データとして指定し、<code>\cite{economicnode1v10}</code> で引用してください。
- **F2** (critical, segment 23): 「ビットコインの端数丸めの減少」 describes a decline in the act of rounding off fractions. The finding concerns how often amounts are round in bitcoin terms, not whether anyone rounded them.  
  Proposed fix: その研究では、ビットコイン建てで切りのよい金額が見られる頻度の低下が番号付きの知見の一つで、<a href="/research/does-anyone-price-in-bitcoin/#finding-F2">専用のリンク</a>があります。
- **F3** (major, segment 30): 「正確なバージョン用」 suggests a correct or accurate version rather than one specific version. 「継続中の作業として」 suggests that the study is unfinished, rather than that the citation refers to the study as a whole across versions.  
  Proposed fix: 一つは特定のバージョンを指す DOI で、もう一つは常に最新版に行き着く「全バージョン」の DOI です。主張が特定の数字に左右されるとき（ほとんどの場合そうです）は、バージョン DOI を引用してください。全バージョン DOI は、個別のバージョンではなく、版を重ねていく研究全体を指すときだけ使ってください。
- **F4** (major, segment 31): 「データのダウンロード」 names the act of downloading, not the downloadable research material that is saved to the Internet Archive.  
  Proposed fix: 「データのダウンロード」を「ダウンロード用のデータ」に置き換えてください。

## Could not verify

- The BibTeX and dataset citation examples and the Python snippet and its output are not included in the supplied segments.
- The supplied text does not show which label the live Japanese study pages use for “Cite this study.”
