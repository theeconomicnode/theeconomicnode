# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `397306159fb55e54781ff9848ea82e7546b12ad6f66d0514efc7560a382aac07`; 6265 tokens in, 3023 out; about $0.02.

## Verdict

Only after the fixes below. The translation changes what the source says about the table columns and how it defines and measures round amounts.

## Findings

- **F1** (critical, segment 17): “有两类列需要注意” says two types of columns, whereas the English says “Two columns.” The explanation that follows does not clearly identify two individual columns, but the translation should not resolve that ambiguity by changing what is counted.  
  Proposed fix: 有两列需要特别留意：
- **F2** (critical, segment 18): “按其最大的整数单位计一次” describes the unit itself as an integer. The rule is to count an output under the largest round unit that divides its amount exactly, not merely under the largest integer unit.  
  Proposed fix: <code>btc_round_*</code> 各列互斥：每个输出只计一次，计入能整除其金额的最大圆整单位所对应的列。计算“10,000 sats 的倍数”时，将 10,000 sats 这一档及以上各列的计数相加；计算“1,000 sats 的倍数”时，再加上 <code>btc_round_1000</code> 列的计数。
- **F3** (critical, segment 19): “美元取整经过了偶然因素校正” makes it sound as though the amounts are rounded and then corrected, rather than the measured share being adjusted. “整美元数字” also suggests any whole-dollar amount, not a round dollar figure.  
  Proposed fix: 计算按美元计价的金额接近圆整值的占比时，要校正偶然因素：净占比为 <code>(usd_near − usd_bg / 2) / n</code>，因为有些金额只是碰巧接近以美元计价的圆整值。
- **F4** (critical, segment 22): “有3.9%是整美元金额” reports that 3.9% were exact whole-dollar amounts. The finding concerns proximity to round dollar figures, after adjusting for chance, as defined in segment 19.  
  Proposed fix: 按美元计价，金额接近圆整值的占比为 3.9%（扣除偶然因素后）
- **F5** (major, segment 29): “如果你更喜欢笔记本” can be read as a preference for laptop hardware, especially after the reference to a laptop in segment 26. The English is offering an interactive notebook as an alternative to the standalone examples.  
  Proposed fix: 如果你更喜欢用交互式笔记本，该研究的完整复现也以 <a href="https://jupyter.org/">Jupyter</a> 笔记本的形式发布，链接见数据集的 README。

## Could not verify

- In segment 17, the English says “Two columns,” but segments 18–19 describe a family of columns and a calculation using multiple columns. The intended two individual columns cannot be identified from the supplied text.
- The Python, DuckDB SQL, and R example blocks were not supplied, so any text or comments in those blocks could not be compared.
