# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `98b377b12bbc6c7a751ccaddc76e4d3c1f3e7a50d5a93d38684b8e02957f7c4a`; 7844 tokens in, 4755 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to make clear what the rounding result compares, what changes a finding’s status, and what the project commits to correcting.

## Findings

- **F1** (critical, segment 22): 「ビットコイン建ての切りのよさの低下」 reads as a decrease in how round the amounts are, rather than a decline in how often round bitcoin amounts occur.  
  Proposed fix: 研究#1では、ビットコイン建てで切りのよい金額が以前ほど見られなくなったことが知見 F2 で、<a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a> にあります。
- **F2** (critical, segment 24): 「追試したり」 makes conducting a replication test sufficient, whereas the English says the later study replicates the finding. 「否定」 and 「否定したり」 can imply dismissal or definitive refutation rather than evidence that contradicts the finding.  
  Proposed fix: 知見の<b>状態</b>（支持、限定付き、相反する結果あり、など）は、研究のバージョンとは別のものです。［中略］状態は現在の評価であり、後続研究でその知見が再現されたり、知見が当てはまる条件が限定されたり、その知見に反する結果が得られたりすると変わります。
- **F3** (major, segment 24): 「それを変えた後の研究」 can mean studies conducted after the status changed. The English says the page and file identify each later study that caused a change.  
  Proposed fix: ページとファクトファイルには、現在の状態と、状態の変更につながった後続研究が一つずつ明記されています。
- **F4** (major, segment 30): 「データのダウンロード」 reads as the act of downloading or a download feature, rather than the downloadable data being archived.  
  Proposed fix: 「データのダウンロード」を「ダウンロード用データ」に置き換えます。
- **F5** (critical, segment 32): In 「10,000 sats刻みよりもドル建てで切りがよいことのほうが多い」, the first 「よりも」 can attach to 「切りがよい」, making this a comparison of how round the same outputs are. The English compares frequencies: round-dollar amounts are more frequent than multiples of 10,000 sats, but not more frequent than multiples of 1,000 sats.  
  Proposed fix: 研究#1では、少額の出力（アウトプット）のうち、ドル建てで切りのよい金額の割合は、10,000 satsの倍数に当たる金額の割合より高いものの、1,000 satsの倍数に当たる金額の割合を上回ってはいません。
- **F6** (major, segment 33): 「対抗的なレビュー」 can sound like a competing review. Here, “adversarial” means the reviewers deliberately challenge the research to look for weaknesses.  
  Proposed fix: 私たちの研究は、事前に固定したプロトコルに照らして検定し、データとコードとともに公開し、研究の主張を疑い、弱点を探すレビューで点検しています。
- **F7** (critical, segment 36): 「ほかの訂正と同じように対応します」 promises only to handle the issue. The English says citation errors and omissions are fixed in the same way as other errors.  
  Proposed fix: 引用方法の誤りや不足も、ほかの不備と同じように修正します。

## Could not verify

- The citation examples introduced in segments 15 and 19 and the Python snippet and its output introduced in segments 25–26 were not provided.
