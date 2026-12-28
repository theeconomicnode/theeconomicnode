# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `01927c418d4702dfeee770a1798066cad743857612d46ebde7c41f9ba1658723`; 14900 tokens in, 6694 out; about $0.10.

Segments reviewed this round: [5, 25, 48, 91, 121, 141, 215, 226, 273, 281] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve what the percentages measure, keep modeled results separate from observed results, and avoid adding a comparison that the English does not specify.

## Findings

- **F1** (major, segment 5): “大到有意义的放慢” and “大到有意义的所标时间推后” obscure the point that neither measured change was large enough to matter. “有意义” can also be read as a statement about statistical significance rather than practical size.  
  Proposed fix: 从全网平均来看，无论是出块放缓，还是区块所标时间推后，我们都没有发现幅度大到足以产生实质影响的变化。
- **F2** (critical, segment 25): “区块出现得比平常慢了 1.4%” can be read as a 1.4% decrease in the block production rate. As segment 273 specifies, the 1.4% refers to an increase in elapsed time.  
  Proposed fix: 比特币用区块成批记录交易；在 14 天周期的最后一天，出块用时比平常长 1.4%。
- **F3** (critical, segment 48): “以附近区块所标的时间为参照” adds a specific comparison for the 32–131 seconds. The English says the blocks ran behind but does not say that the range is a direct comparison with the recorded times of nearby blocks.  
  Proposed fix: 比特币两周周期末尾的区块所标时间偏晚 32 至 131 秒
- **F4** (critical, segment 121): “已排除所设定的效应” turns the result label “ruled out” into a claim that a specified effect was ruled out. The English gives thresholds and then reports a classification; it does not say the measured effects were absent.  
  Proposed fix: 结果（确认）：H1 D1 = 0.0155（95% 区间 −0.0074 至 0.0386），慢 1.6%，判为“排除”；H2 D2 = 74 秒（18 至 132 秒），判为“排除”。探索：H1 −0.0080，H2 −48 秒；若按同一规则解读，两项都会判为“排除”。
- **F5** (critical, segment 215): “发现在 2026 年的条件下没有空档，只有在再经历数次减半之后才会出现” can be read as an empirical finding about 2026 followed by a prediction. Both results are conditional outputs of the model.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç and Akar</a> 对依赖手续费的挖矿空档会在何时出现进行建模。模型在 2026 年的条件下没有出现这类空档，只有在设定再经历数次减半的情景下才出现这类空档。
- **F6** (major, segment 215): “共识清理” replaces the cited proposal’s English title, which the glossary requires retaining.  
  Proposed fix: <a href="https://bips.dev/54">Consensus Cleanup 提案（BIP 54）</a>
- **F7** (major, segment 215): “旨在防范” gives the proposal a broader, weaker aim than “proposed to close”: the proposed restriction is intended to close off this attack, not merely guard against it. The study does not test whether it would do so.  
  Proposed fix: 这项限制旨在堵住掌握多数算力的矿工可利用的时间扭曲攻击途径；本研究没有检验这项限制能否堵住该途径。
- **F8** (major, segment 215): “两项指标” treats the two levers as measurements. The English refers to two ways miners could affect timing, not to the statistics used to measure them.  
  Proposed fix: 我们直接检验了周期边界处的两种可能操作：放慢出块，以及推后区块所标的时间。
- **F9** (major, segment 226): “共识清理” replaces the cited proposal’s English title, which the glossary requires retaining.  
  Proposed fix: <a href="https://bips.dev/54">Consensus Cleanup（BIP 54）</a>
- **F10** (critical, segment 273): “没有明显放缓到足以产生实质影响的程度” adds “明显” and can mean it was not clear whether the slowdown reached the threshold. The English heading says there was no slowdown large enough to matter.  
  Proposed fix: <b>比特币难度重置前，出块没有放缓到足以产生实质影响的程度。</b>
- **F11** (critical, segment 281): “出块没有出现……时间也没有出现” states that the changes did not occur. The English confines the claim to what the network-wide average timing showed over the tested periods.  
  Proposed fix: 在这 235 个受检周期中，全网的平均时间数据未显示有经济意义的出块放缓或时间戳推后。
- **F12** (critical, segment 281): “以附近区块所标的时间为参照” adds a specific benchmark for the 74 seconds that the English does not state. “影响” also risks implying an identified causal effect even though the cause is unknown.  
  Proposed fix: 唯一可测得的偏差是，各周期最后一个区块所标的时间平均偏晚 74 秒，约为门槛的八分之一。我们尚未确定原因。

## Could not verify

- The exact benchmark intended by “behind” in segment 48 is not stated in that segment’s English.
- Page-wide first-use glosses cannot be verified from the follow-up excerpts.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The two chart descriptions and the related-study note should specify that the slowdown concerns how quickly new Bitcoin blocks were produced.

- **F13** (major, segment 27): “区块（比特币的支付批次）……略有放慢” can read as a slowdown in processing payments. Read on its own, the description does not make clear that the 1.4% refers to how quickly new blocks were produced.  
  Proposed fix: 比特币用区块成批记录支付。每个两周周期临近结束时，新区块产生得略慢：平均而言，第 14 天出块比平时慢 1.4%，是 14 天中出块最慢的一天。虚线只用来提供一个幅度上的参照。
- **F14** (major, segment 33): “区块（比特币的支付批次）……略有放慢” can read as a slowdown in processing payments. Read on its own, the description does not make clear that the 1.4% refers to how quickly new blocks were produced.  
  Proposed fix: 比特币用区块成批记录支付。每个两周周期临近结束时，新区块产生得略慢：平均而言，第 14 天出块比平时慢 1.4%，是 14 天中出块最慢的一天。虚线只用来提供一个幅度上的参照。
- **F15** (major, segment 106): “检验难度重置时是否出现减慢和时间戳偏移” leaves unspecified what slowed. The study tested whether block production slowed at the reset, not whether the reset itself slowed.  
  Proposed fix: Replace “这里检验难度重置时是否出现减慢和时间戳偏移” with “本研究检验难度重置时出块是否放慢、时间戳是否偏移”。

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The main publication risks are confusing when blocks appeared with the times recorded on them, obscuring the comparisons behind several percentages, and making some chart thresholds unclear when read on their own.

- **F16** (major, segment 2): In the standalone description, “放慢或区块时间偏晚” leaves the first measure unnamed and can make the second sound like blocks appeared late. The English distinguishes slower block production from later times written on blocks.  
  Proposed fix: 在比特币 2009-2026 年间的 235 个两周周期中，我们没有发现新区块出现的节奏平均慢到有意义的程度，也没有发现区块所标时间平均晚到有意义的程度。无法排除小幅或个别的影响。
- **F17** (major, segment 15): “最后一天只比此前几天所预示的慢” leaves what ran slower unstated in a standalone summary. “同类比较” also asserts that the mid-period check was a comparison of the same kind, which the English does not say.  
  Proposed fix: 在我们检验的两周周期中，按周期中段的检验结果调整后，比特币新区块在最后一天出现的节奏平均只比根据此前几天推算的节奏慢 1.6%。慢 5% 才算有意义。
- **F18** (major, segment 27): “区块……是 14 天中最慢的一天” makes the blocks, rather than day 14, the subject of the ranking. “对照大小” does not tell a standalone reader what the dashed line helps them gauge.  
  Proposed fix: 在所检验的两周周期中，比特币新区块（每个区块包含一批交易）在第 14 天平均比平常出现得慢 1.4%；这一天是 14 天中区块出现得最慢的一天。虚线只供读者估量放慢的幅度。
- **F19** (major, segment 33): “区块……是 14 天中最慢的一天” makes the blocks, rather than day 14, the subject of the ranking. “对照大小” does not tell a standalone reader what the dashed line helps them gauge.  
  Proposed fix: 在所检验的两周周期中，比特币新区块（每个区块包含一批交易）在第 14 天平均比平常出现得慢 1.4%；这一天是 14 天中区块出现得最慢的一天。虚线只供读者估量放慢的幅度。
- **F20** (critical, segment 46): “每一天都在该周期趋势的约 1.5% 以内” can be read as saying each day's value was at most about 1.5% of the trend. The percentage is the deviation from the trend.  
  Proposed fix: 逐日来看，两周的走势几乎是平的：每天的数值与该周期趋势线的偏差都在约 1.5% 以内。
- **F21** (major, segment 46): “重置前的放慢往往会抬高最后一天” does not say what would rise and can read as a generalization about observed slowdowns rather than what a slowdown would tend to do.  
  Proposed fix: 如果重置前新区块出现得更慢，最后一天的区块间隔往往会拉长，不过拟合出的趋势直线会吸收一部分升幅。
- **F22** (major, segment 48): “比特币最后一个区块” can read as the last block on the network, rather than the last block of each tested two-week period.  
  Proposed fix: 在所检验的两周周期中，比特币每个周期的最后一个区块所标时间平均比预期略晚
- **F23** (major, segment 49): “区块比预期晚的平均秒数” can be read as a delay in the block appearing. The English is compressed here, but the surrounding chart text identifies the measure as the time written on the block.  
  Proposed fix: 在所检验的两周周期中，按年份分组显示各周期最后一个区块所标时间比预期晚的平均秒数
- **F24** (major, segment 50): “显示什么会有影响” leaves it unclear whether the line marks a factor that has an effect or a size of delay that would matter. It marks the latter.  
  Proposed fix: 600 秒处的虚线标出区块所标时间要比预期晚多少才算有意义。
- **F25** (major, segment 61): “显示什么会有影响” leaves it unclear whether the line marks a factor that has an effect or a size of delay that would matter. It marks the latter.  
  Proposed fix: 600 秒处的虚线标出区块所标时间要比预期晚多少才算有意义。
- **F26** (major, segment 72): “事先设定的大小” does not identify the dashed line as the benchmark, and “受检那一半中某一组年份的平均时间戳偏移” does not clearly tell readers what each bar averages.  
  Proposed fix: <b>如何解读：</b>每根柱子都远低于我们事先设定的 600 秒门槛，图中以虚线标出。每根柱子对应检验数据中的一组年份，表示该组各周期最后一个区块所标时间平均比预期晚多少秒；各年份组没有单独检验，另一半数据得出的数值不同（2022–26 年为 −12 秒）。“比预期晚”是与附近区块所标的时间相比，不是与真实时间相比。年份范围是大致的，因为周期按区块高度分组。
- **F27** (critical, segment 211): “受检那一半的最后一天平均超额为慢 5.1%” can attach “最后一天” to the tested half as a whole and does not clearly say what the 5.1% measures. It is an average of the last-day slowdown across the 49 tested periods in this era.  
  Proposed fix: 按 H1 度量，在用于检验的那一半数据中，这一时期各周期的最后一天平均比趋势慢 5.1%（49 个周期）。
- **F28** (major, segment 211): “时期、探索半和最后 12 个区块的比较” can read as one comparison among three unlike things, obscuring which comparisons are descriptive rather than robustness tests.  
  Proposed fix: 这里按时期进行的比较、使用另一半探索数据进行的比较，以及针对最后 12 个区块的比较，都是描述性的，不是稳健性检验。
- **F29** (major, segment 232): “离大到有影响的程度（100%）有多近” does not clearly establish that 100% represents the threshold for an effect large enough to matter, rather than the size of the effect itself.  
  Proposed fix: 以有意义的最小影响为 100%，分别显示两半数据中各项结果离这一门槛有多近
