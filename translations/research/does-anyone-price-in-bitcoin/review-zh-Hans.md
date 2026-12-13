# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `07056c2966c1f5f86749e75415e0011cf01349a039e8c2bb5df9081e76301209`; 35784 tokens in, 9451 out; about $0.08.

## Verdict

Only after the fixes below. The translation should make clear which outputs the reported shares are calculated over, what the 10,000-sat comparison measures, and which claims are observations rather than explanations.

## Findings

- **F1** (major, segment 11): “金额恰为 1,000 sats 整数倍的输出占比” introduces an unqualified group of outputs. The English carries forward the small amounts in simple transactions from the preceding bullet; the Chinese can be read as giving the share across all outputs.  
  Proposed fix: 简单交易中的小额金额，恰为 1,000 sats 整数倍的占比在 2015–19 年平均为 21.5%，在 2022–26 年平均为 6.7%。
- **F2** (critical, segment 16): “简单交易中按各判据计为整额的小额输出……占比” can make all outputs in simple transactions sound like the denominator. The chart uses only outputs under $100 in simple transactions as its denominator.  
  Proposed fix: 简单交易的小额输出（低于 100 美元）中，符合各项整额判据的占比，按年列示，2014–2026 年（2026 年截至12月9日）
- **F3** (critical, segment 72): “与代币协议相关活动的时间相吻合” presents a match with a timeline of token activity. The English says the timing fits token protocols as a possible explanation, not that the study established a timing match.  
  Proposed fix: 跃升的时间与代币协议活动这一可能解释相符，但这些数据无法识别哪些是代币输出。
- **F4** (major, segment 91): “只公布总数” can read as saying the study releases only a grand total. “Publish totals only” distinguishes aggregate counts, which can be grouped, from individual output records.  
  Proposed fix: 不会。我们按金额和日期统计符合条件的输出，只公布汇总计数。不识别任何地址、个人或公司。
- **F5** (critical, segment 115): “没有重跑” adds an unqualified denial of rerunning the tests. The English says the tests were run once at that stage; it does not deny the later verification rerun disclosed in segment 282.  
  Proposed fix: 随后，我们只运行了一次这些检验。
- **F6** (critical, segment 119): “结论仅限于与 10,000 sats 的比较” makes 10,000 sats sound like the quantity being compared. The claim is limited to comparing the dollar-round share with the share of outputs that are exact multiples of 10,000 sats.  
  Proposed fix: 美元领先的结论仅限于将美元整额占比与恰为 10,000 sats 整数倍的输出占比进行比较；每次报告这项比较时，都并列给出 1,000 sats 判据的结果。
- **F7** (major, segment 149): “在网格之上” can be read as ‘on the grid,’ which would mean the amount is already an exact multiple. The English refers to amounts above the minimum step, whether or not they are exact multiples.  
  Proposed fix: 对于高于 10,000 sats 这一步长的金额，是否恰为其整数倍取决于金额的分布，而不只取决于金额大小。

## Could not verify

- In segment 99, the supplied material does not show whether the link text is the official title of the site's methods note or descriptive wording. The glossary's English-title requirement applies if it is the title.
- In segment 128, a literal reading of “first lead in 2025” conflicts with the earlier leads stated in the same sentence. Segments 64 and 242 support the translation's reading that 2025 was the start of the sustained lead.
