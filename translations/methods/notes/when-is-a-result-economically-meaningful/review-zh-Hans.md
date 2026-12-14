# Translation review: /zh/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `02d9f725fe03b72c5dfc6d7b50ed7de336c16923669c39bf7ed1c816174dbeea`; 6426 tokens in, 6555 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish the twofold threshold from the differences it is applied to, identify the reported ratios correctly, and make clear when a negative result is informative.

## Findings

- **F1** (major, segment 2): “固定有意义的最小效应以及检验能发现什么” makes it sound as though the studies set what the test is capable of detecting. They set the meaningful-effect threshold and specify what the test can detect.  
  Proposed fix: 为什么仅有统计上真实的结果还不够：我们的研究如何在查看数据之前，确定有意义的最小效应，并明确检验能够检出什么。
- **F2** (major, segment 10): “实质性地确立我们还不理解的东西” suggests establishing the unknown things themselves. The English means establishing where the limits of our understanding lie.  
  Proposed fix: 它必须实质性地增进我们的理解，或实质性地明确我们的理解还有哪些空白（<a href="/methods/">我们的方法如何运作</a>）。
- **F3** (major, segment 14): “它所检验的每个结果” reads as each result produced by the test. Here “outcome” is what the design measures, and detection capability is specified for each such measure.  
  Proposed fix: 这种设计对每项受检指标能检出什么。检测能力取决于研究设计和受检指标，因此要逐项检验，用合适的形式说明（区间、界限，或已经观察到的效应大小），而不是用一个可跨研究比较的单一门槛来表示。
- **F4** (major, segment 17): The citation replaces “Big bitcoin coins move faster, but the gap has narrowed” with “大额比特币流动更快，但差距已经缩小”. Citations to the project's own pages must retain the English title and add the translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [大额比特币流动更快，但差距已经缩小]
- **F5** (critical, segment 17): “定为大小差距及时期之间变化的2 倍” makes the threshold twice the gap and twice the change. The threshold is a factor of 2, applied separately to the turnover gap between coin-size groups and to the change in that gap across periods.  
  Proposed fix: 它的分时期检验将有经济意义的效应门槛设为<b>2 倍</b>。这一门槛既适用于不同金额档的币之间的周转比值，也适用于这一比值在不同时期之间的变化。
- **F6** (critical, segment 19): “最高与最低时期” does not say what is highest or lowest, and “差异为 8.3” can be read as a subtraction. The comparison is between the periods with the highest and lowest fitted turnover ratios, and 8.3 is the factor between those ratios.  
  Proposed fix: 检验以区间下限为准，判断拟合周转比值最高的时期，其比值是否至少为最低时期的 2 倍。最高时期的比值是最低时期的 8.3 倍，区间为 5.9 至 11.3 倍。
- **F7** (major, segment 20): “该检验被报告为未得到支持” can be read as a judgment about the validity of the test rather than the proposed halving of turnover. “向上取整” also suggests rounding to an integer, whereas the rule is not to count a near miss as meeting the threshold after the fact.  
  Proposed fix: 这是一个很大的效应，也很接近门槛，但门槛是 50%，因此报告为：周转至少减半的说法未得到该检验的支持。差一点达标的结果，事后也绝不会按达标处理。
- **F8** (critical, segment 24): “大小比值” reads as ratios of coin amounts, not turnover ratios between coin-size groups. “检验失败” can mean that the test malfunctioned; the point is that not finding an effect that met the threshold would itself have been informative.  
  Proposed fix: 方案指出，探索中观察到的效应（不同金额档之间的周转比值，范围从约 8 到 100 以上）远高于 2 倍的门槛。因此，如果当时没有检出达到门槛的效应，那样的结果也本可提供信息。
- **F9** (major, segment 25): “存量是有界的，而不是精确的” presents boundedness and exactness as properties of the stock. The limitation is on what the study can establish: it knows the bounds, not the exact stock.  
  Proposed fix: 在研究 #9 中，金额最大的那些币的存量只能确定上下界，无法确定确切数值。
- **F10** (major, segment 29): “如何判断一个效应的大小” can be read as how to estimate the size of an effect. The note explains how to judge whether an effect of a given size is economically meaningful.  
  Proposed fix: 本说明解释如何评判一个效应是否大到具有经济意义。

## Could not verify

- In segment 19, the English does not unambiguously show whether “about” qualifies only 54 or all three fitted ratios. The Chinese qualifies only 54. If all three are approximate, use “拟合周转比值分别约为 54（2014–19 年）、38（2020–22 年）和 6.5（2023–25 年）”.
