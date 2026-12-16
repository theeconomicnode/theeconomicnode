# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `371f8c7f40e7a83967ef35740c6cc48ccad23c8b858157d34237f77ed76db035`; 34156 tokens in, 8190 out; about $0.08.

## Verdict

Only after the fixes below. The translation preserves the main results overall, but several passages blur what was measured, what remained unresolved, or what the review established.

## Findings

- **F1** (major, segment 1): “比特币整体流动放缓” can mean that transfers became slower. The headline says bitcoin as a whole moves less, not that individual transfers take longer.  
  Proposed fix: 小额币更常转移，而比特币整体转移得更少
- **F2** (major, segment 4): “比特币整体流动放缓” blurs the distinction between less movement and slower transfers.  
  Proposed fix: 小额币更常转移，而比特币整体转移得更少
- **F3** (critical, segment 19): “这些币的十分之一” and “它们的 40%” can be read as fractions of the number of coins. Both fractions refer to the amount of bitcoin in those coins.  
  Proposed fix: 例如，如果一个季度内花费的比特币占这些币所含比特币总量的十分之一，年率就是 0.4：按这个速度，一年内花费的比特币将相当于这笔总量的 40%。
- **F4** (major, segment 25): “币自 2018 年起高于零” and “较大的币接近零或低于零” attach the comparison with zero to the coins rather than to their count residuals. This is standalone chart alt text.  
  Proposed fix: 按币的大小划分的计数残差折线图，2014 至 2026 年：低于 0.01 BTC 的币这一组的计数残差自 2018 年起高于零，2023–25年约为 +0.18；较大币额组的计数残差接近零或低于零。
- **F5** (major, segment 30): “币自 2018 年起高于零” and “较大的币接近零或低于零” attach the comparison with zero to the coins rather than to their count residuals.  
  Proposed fix: 按币的大小划分的计数残差折线图，2014 至 2026 年：低于 0.01 BTC 的币这一组的计数残差自 2018 年起高于零，2023–25年约为 +0.18；较大币额组的计数残差接近零或低于零。
- **F6** (critical, segment 123): “研究提示，链上的大部分转移可能属于这一类” adds “可能” inside an already hedged claim. The English says the work suggests that most movement is of this kind, not merely that it could be.  
  Proposed fix: 将币追踪至交易所的研究提示，链上的大部分转移属于这一类：
- **F7** (major, segment 132): “这一结论缩减为一个尚未解决的‘约一半’” conflates the revised estimate with its evidentiary status. The estimated share fell to about half, and the evidence did not settle the question.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计降至约一半，但这一占比究竟有多大，仍无定论。
- **F8** (major, segment 148): “占比……并变为未解决” makes “unresolved” sound like a change in the share itself. The share is an estimate; what became unresolved was the conclusion.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计从约四分之三降至约一半，但这一占比究竟有多大，仍无定论。
- **F9** (major, segment 174): “一项外部审查（发现 11）” can be read as a count of what the review found. The English points to the review’s numbered finding 11.  
  Proposed fix: 一项外部审查的第 11 项发现表明
- **F10** (critical, segment 176): “H3 通过只说明” adds an exclusivity claim. The English states what passing shows and separately explains that the threshold was not independent; it does not say this is the only thing passing shows.  
  Proposed fix: 因此，H3 通过说明，估计值仍高于在已知这些探索性估计的情况下选定的门槛；该门槛并不独立于这些估计。
- **F11** (major, segment 178): “外部审查发现 3” can be read as “the outside review found three,” rather than as a reference to a numbered review finding.  
  Proposed fix: （见外部审查的第 3 项发现）
- **F12** (critical, segment 187): “门槛……既未达到也未被否定” makes it sound as if the threshold itself might be refuted. The point is that the evidence neither meets the support criterion nor rules out a share of at least half.  
  Proposed fix: 区间下限未达到 0.5，因而未满足支持条件；但该区间也不能排除占比达到或超过一半。
- **F13** (major, segment 218): “按……的时间……对其进行缩放” does not say how the timestamp is used and can be read as scaling the quarter itself. The timestamp is the cutoff for the exposure period used to scale the spending rate.  
  Proposed fix: <b>最后一个季度：</b>冻结的检验以最后一个 1,000 个区块区段的时间（2026年12月6日）为暴露期终点，据此换算花费率，尽管花费统计到12月11日；上文的图表和 2026 年这一行使用12月11日（版本 2.1）。2026 年仅作描述。
- **F14** (critical, segment 224): “暴露期比其花费早三天结束” can be read as saying that spending itself stopped three days later. This disclosure compares the cutoff used for exposure with the cutoff used to count spending.  
  Proposed fix: 最后一个季度的暴露期截止时间比花费统计的截止时间早三天
- **F15** (major, segment 226): “定年方式” suggests determining a year or an age. Here “dating” means how creation times are assigned, which affects whether an output belongs in quarter-start stock.  
  Proposed fix: 本研究的贡献在于这一应用、结果对币龄分组和输出创建时间归定方式的敏感性，以及单独的计数结果。
- **F16** (major, segment 244): “Claude 代理” can be read as a representative or proxy. The audit trail discloses that the separate red-team check was performed by an AI agent that had not participated in the study.  
  Proposed fix: 另行进行的一项红队检查（由未参与本研究的 Claude AI 智能体执行）
- **F17** (major, segment 257): “价值花费速度” does not clearly identify value as the basis for measuring velocity. This is the name of the amount-based measure, in contrast with the count-based one.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">现有存量的花费速度（按比特币金额计）</a> <span class="muted">（版本 1）</span>
- **F18** (major, segment 258): “计数花费速度” does not clearly identify what is counted. The measure uses the number of outputs, not the amount of bitcoin.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">现有存量的花费速度（按输出个数计）</a> <span class="muted">（版本 1）</span>
- **F19** (major, segment 269): “区段起点定年方式” suggests assigning a year. The error came from assigning coins’ creation times to the starts of their bins, which could place them on the wrong side of a quarter boundary.  
  Proposed fix: 一项外部审查发现，首次运行把币的创建时间近似记为所在区段的起点，导致一些在季度开始后才创建的币被计入期初存量
- **F20** (major, segment 277): “对先前已探索数据的预先设定检查” changes the fixed name of the research classification used in segment 176. “检查” can read as a routine audit rather than the specified statistical check.  
  Proposed fix: 结果现在标注为预先设定检验（对已探索过的数据），而不是使用留出数据的确认
- **F21** (major, segment 297): The quoted new headline uses “比特币整体流动放缓,” which can mean slower transfers rather than less movement. The quoted title should match the corrected headline.  
  Proposed fix: “小额币更常转移，而比特币整体转移得更少”

## Could not verify

- Segment 99: “more than all the bitcoin ever created” has an ambiguous attachment in English. The translation takes it to describe the starting totals, not the 352,633 BTC; segments 174, 224 and 285 support that reading.
- Segment 189: the English construction “at the start of their 1,000-block bin instead of exactly at quarter starts” points in the opposite direction from “from 0.74 … to 0.54.” The translation’s assignment of 0.74 to the proxy and 0.54 to the exact scan agrees with segments 195–196 and 270.
- The supplied English associates block 979,718 with December 9 in segment 177 and December 11 in segment 211; segment 285 says the data end on December 11, not December 9. The translation follows each supplied segment, but the block date cannot be independently verified from the material given.
