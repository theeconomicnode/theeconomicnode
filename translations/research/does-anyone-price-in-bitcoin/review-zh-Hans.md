# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `6a9976bac199651d1fe7fb546422768b2cc25781ad08f643329de479e7a4fd01`; 34348 tokens in, 8901 out; about $0.08.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it makes the annual and volatility-group comparisons unambiguous and corrects the wording about the fixed-step effect, the review process and the source of the checks.

## Findings

- **F1** (critical, segment 19): “美元占比每年在 1.7% 到 5.1% 之间变动” can be read as a range of fluctuations within each year. The English gives the range across annual shares of outputs classified as round in dollars, not a share of dollars.  
  Proposed fix: 按美元计为整额的年度占比在 1.7% 到 5.1% 之间波动，平均略高于 2015–19 年。
- **F2** (major, segment 41): “这一步长在小额支付中所占比例越来越大” can be read as saying the step accounts for a growing fraction of small payments. The English compares the value of the fixed step with the value of a small payment.  
  Proposed fix: 随着比特币价格上涨，这一步长折算成美元后，相当于一笔小额支付金额中越来越大的比例。
- **F3** (critical, segment 43): “在波动较大的日期也略高（2.8%，平静日为 1.9%）” makes the percentages sound like results for broadly defined volatile and calm days. The figures refer to the two extreme groups: the calmest and most volatile days.  
  Proposed fix: 比特币整额占比也随波动幅度略有上升，从波动最小一组的 1.9% 升至波动最大一组的 2.8%。
- **F4** (major, segment 156): “并不对应任何定价” substitutes the act or practice of setting prices for a price itself. The limitation is that these mechanisms can produce a round-dollar output even when it does not correspond to a price.  
  Proposed fix: 以法币输入金额的钱包和“买入价值 X 美元的比特币”式的提现，都能在没有对应价格的情况下产生按美元计为整额的输出。
- **F5** (major, segment 266): “另一个 AI 红队” implies that a first AI red team already conducted the technical-artefact review. The English identifies the AI red-team review as a separate step without identifying the first reviewer as an AI red team.  
  Proposed fix: 一次技术材料审查逐行检查了程序生成的结果；随后另行开展了 AI 红队审查，对照方案、代码和程序生成的结果核查页面草稿。
- **F6** (major, segment 266): “2024 年的美元占比（1.7%）” does not identify what the percentage measures and can be read as the share denominated in dollars. Both percentages in this passage refer to the estimated share of outputs that are round in dollars.  
  Proposed fix: 2024 年按美元计为整额的净占比为 1.7%，是近年来最低的。仅按平静日计算，这一占比为 2.2%，仍然偏低，因此价格波动最多只能解释其中一部分。
- **F7** (major, segment 269): “金额写到 satoshi 这一精度” can be read as merely recording the amounts at satoshi resolution. The reported shares concern outputs whose amounts actually use the final satoshi place, not every output that can be expressed in satoshis.  
  Proposed fix: 金额精确表示时须用到 satoshi 位的输出占比，从 2012 年的约 40% 升至该研究所考察的最近几年的 70% 以上（所有年份合计为 60.1%）。
- **F8** (major, segment 302): “一项修订检验” can be read as a test that was revised. The English refers to a check specified in the amendment, a distinction that matters for tracing where each number comes from.  
  Proposed fix: 本页的每个数字都对应一项冻结检验、一项修订中规定的检验，或一项已标明为探索性的计算。

## Could not verify

- The rendered charts, downloadable files and linked pages were not supplied; their translated labels and contents could not be checked beyond the text provided.
- Whether “reviews” in segment 277 is the literal directory name or a descriptive label; no directory listing was supplied.
