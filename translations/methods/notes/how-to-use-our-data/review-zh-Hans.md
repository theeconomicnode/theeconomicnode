# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `765f6a99d14fc6f0d4ca02245b0c15031c5f1073cd7889d73b78227414906573`; 8318 tokens in, 1379 out; about $0.02.

## Verdict

Only after the fix below. The translation of F1 makes the 3.9% figure sound like a share of outputs with exactly round dollar amounts, rather than a chance-adjusted share of outputs near round dollar amounts.

## Findings

- **F1** (critical, segment 22): “有3.9%按美元计为整额（扣除偶然因素后）” reads as exact dollar roundness. The English uses “round in dollars (net of chance)” for the near-round measure defined in segment 19.  
  Proposed fix: 按美元计，金额接近整额的输出在扣除偶然因素后的净份额为3.9%

## Could not verify

- The runnable code examples are not included in the supplied segments, so their preservation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [1, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 16, 29, 41, 44, 47, 50, 53, 54, 62] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish amounts near a round dollar value from exact round amounts, make the spreadsheet calculation unambiguous, and preserve the scope of the data limitations.

- **F2** (major, segment 6): “把三列相加” tells readers to add the three columns together. The worked example requires a separate total for each column before the final calculation.  
  Proposed fix: 分别对三列求和，再做一次简单的计算
- **F3** (critical, segment 13): “按美元计为整额” reads as exact round dollar amounts. The 3.9% is the share near round dollar amounts after correcting for chance, as the supplied calculation notes explain.  
  Proposed fix: 你应该得到 3.9%，即这些币中按美元计接近整额的比例（已校正偶然因素）；这就是研究报告的数值。
- **F4** (major, segment 14): “对写一点代码很有把握” raises the threshold from being comfortable using a little code to being very confident about writing it.  
  Proposed fix: 用一点代码没问题，或者想请 AI 代劳？
- **F5** (critical, segment 29): “有3.9%按美元计为整额” makes the quoted finding sound as though it counts exact round dollar amounts, rather than amounts near a round dollar value after correcting for chance.  
  Proposed fix: 有3.9%按美元计接近整额（扣除偶然因素后）
- **F6** (critical, segment 44): “任何分析或制作的其他内容” narrows “anything you build from it” to analyses and content. The study’s limitations also apply to other work built from the data, such as tools.  
  Proposed fix: 都适用于你基于这些数据开展的任何工作。
- **F7** (major, segment 50): “重复使用我们研究成果” reads as using the study’s results repeatedly. The label describes a guide to putting the published research and its data to new uses.  
  Proposed fix: <span class="badge b-guide">指南</span> 关于如何再利用我们发布的研究及其数据的指南，而非实证发现
- **F8** (major, segment 62): The citation replaces “Can you download the numbers behind a study?” with the Chinese title alone. Citations to The Economic Node’s own pages must retain the exact English title and put the translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you download the numbers behind a study? [你可以下载一项研究背后的数字吗？]. 指南. https://theeconomicnode.com/methods/notes/how-to-use-our-data/
