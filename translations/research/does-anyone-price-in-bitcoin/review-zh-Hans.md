# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `b05fb717b699d0c5e3d294253e72de4eadb6000c87994902e12e42d18e546767`; 35715 tokens in, 8707 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between entering an amount in dollars and paying in dollars, avoid adding claims about the research process, and state precisely what the crossover year and cited volume figures refer to.

## Findings

- **F1** (major, segment 52): “以美元输入的付款” blurs the distinction between entering the amount in dollars and making the payment in dollars. It also replaces the fixed term “支付” with “付款”.  
  Proposed fix: 价格波动越大，蓝色柱子越短，部分原因是日内价格波动会使输入金额时以美元为单位的支付更容易漏计。
- **F2** (critical, segment 72): “与代币协议相关活动的时间相吻合” presents a match with the dates of actual token-related activity. The English says only that the timing fits a token-protocol explanation; these data cannot identify token outputs.  
  Proposed fix: 从时间上看，这与代币协议这一可能解释相符，但这些数据无法识别哪些输出是代币输出。
- **F3** (major, segment 95): “每周都会……并将本研究标记为待重新评估” reads as saying that the study is flagged anew every week. The English describes the functions of the weekly check without explicitly saying a flag is raised every week.  
  Proposed fix: 我们设有一项每周检查，用较新的区块数据与这些数字作比较，并标记本研究以供重新评估。
- **F4** (major, segment 110): “（两者可同时成立）” inserts a substantive clarification about overlapping classifications into the technical summary. The English discusses that overlap elsewhere but does not state it in this segment.  
  Proposed fix: 利用从 0 到 979,414 的每个区块，我们对 1,000 sats 及以上的输出（不含 OP_RETURN 和 coinbase 输出，仅限有价格的日期）进行分类，判定其是否按美元或按比特币计为整额。
- **F5** (critical, segment 114): “没有重跑” adds an unqualified claim that there was no rerun. The English says the tests were run once at this stage; it does not rule out the later audit reruns disclosed in segment 281.  
  Proposed fix: 随后，我们将各项检验运行了一次。
- **F6** (critical, segment 127): “美元的持续领先都始于 2025 年” changes “Dollars first lead in 2025” to the start of a lasting lead. Other segments support that reading, but this segment's English does not state the qualification and also reports an earlier calm-day lead.  
  Proposed fix: 无论按全部日期还是仅按平静日统计，美元均于 2025 年首次领先；在平静日，美元在 2020–22 年也曾领先，2023–24 年则为“持平”。
- **F7** (major, segment 148): “在网格之上” does not clearly refer to the minimum amount needed to pass the test. The point is that, beyond the 10,000-sat cutoff, size alone does not determine whether an output is an exact multiple.  
  Proposed fix: 超过这一门槛后，输出金额是否恰为 10,000 sats 的整数倍，取决于金额的分布，而不仅仅取决于金额大小。
- **F8** (major, segment 242): “从 2025 年起首次在此后每一年都领先” obscures what is being dated. The English identifies 2025 as the start of an uninterrupted lead, not as the first year in which dollars ever led.  
  Proposed fix: 若采用除合并交易外的所有形态，无论按全部日期统计（3.66% 对 2.34%）还是仅按平静日统计（4.74% 对 2.30%），美元都从 2025 年起年年领先，且未触发构成标记。
- **F9** (critical, segment 265): “约 90% 的链上转账金额” and “在具有经济意义的转账金额中，约 75%” leave it unclear whether the percentages refer to aggregate volume or to individual transfers. Both English figures refer to aggregate volume, with the second using only economically meaningful volume as its denominator.  
  Proposed fix: 发现，链上转账总额中约 90% 与具有经济意义的交易无关；在具有经济意义的转账总额中，约 75% 与交易所或类似中介有关。

## Could not verify

- Segment 127: whether the authors intended “first lead” to mean “first sustained lead.” The same sentence reports an earlier calm-day lead, while segments 64 and 241 explicitly define 2025 as the start of the lasting lead.
