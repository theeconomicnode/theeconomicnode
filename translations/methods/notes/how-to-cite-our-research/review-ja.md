# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `535652df5e16750e10cdabc31510b25b8918f4a96e37af0e96bc4aae115efe4e`; 8139 tokens in, 2917 out; about $0.02.

## Verdict

Only after the fixes below. The translation overstates BibTeX compatibility and blurs distinctions about when data were examined, what a finding’s status means, and how transfers are batched.

## Findings

- **F1** (critical, segment 13): 「ほとんどの文献管理ソフト」 suggests nearly all reference software, which is stronger than “most reference software.”  
  Proposed fix: <b>BibTeX</b>（<code>cite.bib</code>）：LaTeX と大半の文献管理ソフト向け。
- **F2** (critical, segment 23): 「関連データの確認前」 can mean before the data were checked or verified. The separate disclosure is about whether the test was designed before the relevant data were examined at all.  
  Proposed fix: 関連データを調べる前にその検証を設計したかどうかは、別に記載しています。
- **F3** (major, segment 24): The status label 「矛盾」 can suggest that the finding is internally inconsistent. “Contradicted” means that later evidence goes against the finding.  
  Proposed fix: 知見の<b>状態</b>（支持された、留保が付いた、反する結果が得られた、など）は、研究のバージョンとは別のものです。
- **F4** (major, segment 34): 「バッチによる送金」 can be read as transfers carried out by a batch job. “Batched transfers” refers to transfers grouped in the same transaction, a distinction that matters when explaining what the output count measures.  
  Proposed fix: 私たちの指標が数えているのはトランザクションの出力であり、お釣りや、同じトランザクションにまとめられた送金も含まれます。

## Could not verify

- The example citation entries introduced in segments 15 and 19, and the Python snippet and its output introduced in segments 25 and 26, were not included.
