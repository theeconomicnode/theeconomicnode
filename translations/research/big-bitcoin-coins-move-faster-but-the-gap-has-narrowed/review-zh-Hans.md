# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `77313298bc0fe6e7fad0598d4e403a567379865f0459c397f25a3541be1f3847`; 36886 tokens in, 7972 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish differences in turnover from differences in coin amounts, state the peak-period result as a bound on the change in turnover after exclusion, and preserve the claim that rebuilt files are byte-for-byte identical.

## Findings

- **F1** (major, segment 18): “它们来自所发送的任意金额，再加上找零” can read as though change is added to the amount sent to determine a coin’s size. The English treats sent amounts and change as separate sources of coin sizes.  
  Proposed fix: 币的金额不像钞票面额那样固定：每枚新币的金额就是交易中实际发送或退回作为找零的金额。
- **F2** (major, segment 53): “大小差距” and “拟合得到的大小差距” read as gaps in coin amounts. The finding and the 6-to-11-fold comparison concern gaps in turnover between size bands.  
  Proposed fix: Replace “大小差距在最后一个时期急剧缩小” with “各金额档之间的周转率差距在最后一个时期急剧缩小”, and “各时期拟合得到的大小差距中” with “各时期拟合得到的周转率差距中”.
- **F3** (major, segment 76): “大小差距并不是这个系统的固定特征” names a gap in coin amounts rather than the turnover gap that the preceding sentences quantify.  
  Proposed fix: 所以，各金额档之间的周转率差距并不是这个系统的固定特征。
- **F4** (critical, segment 93): “它们占该时期花费率的至少一半” treats the coins’ contribution as an additive share of the original rate. The English refers to the fall in turnover when both their spending and their holdings are removed.  
  Proposed fix: 所以，这些币占该档所花费比特币总量的一半以上，但数据无法证实，同时剔除这些币的花费量和持有量后，该档在这一时期的周转率会下降至少一半。
- **F5** (major, segment 146): “把大小差距报告为……一个数字” leaves the measure unclear and can be read as reporting a difference in coin amounts. The figure summarized the difference in turnover by coin size.  
  Proposed fix: 我们最初用一个数字概括 2014 至 2025 年各金额档之间的周转率差距。
- **F6** (major, segment 147): “表明大小差距……大幅缩小” can be read as a finding that coin amounts became more similar. The study found that turnover rates across the size bands became more similar.  
  Proposed fix: 表明各金额档之间的周转率差距在 2023–25 年大幅缩小
- **F7** (major, segment 165): “来自事先固定的代码运行” can attach “事先固定” to the runs rather than to the code. The English says the published figures come from running code that was fixed in advance.  
  Proposed fix: 公布的数字是运行事先固定的代码得出的。
- **F8** (major, segment 244): “每日表格得出 44.70” says the daily table yields the figure but drops the claim that it reproduces that result.  
  Proposed fix: 按天记录创建时间的每日表格复现了 44.70 这一结果。
- **F9** (major, segment 298): “表明大小差距……大幅缩小” names a gap in coin amounts rather than the gap in turnover across size bands.  
  Proposed fix: 表明各金额档之间的周转率差距在 2023–25 年大幅缩小
- **F10** (critical, segment 374): “都能逐字节重新生成” can describe how files are generated without saying that the rebuilt files match the published files. “Rebuilds byte for byte” claims exact reproducibility.  
  Proposed fix: 所有输出文件重新构建后，都与对应的发布文件逐字节一致。

## Could not verify

- Segment 242: “outside review” could mean an external review or that the check was outside the scope of review. “外部审查” selects the first reading. If the authors mean the second, use “运行后的界限检查（未纳入审查）”.
- Text embedded in chart images and content on linked pages or in linked files were not supplied for comparison.
