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

Segments [2, 3, 5, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 211, 218, 232, 269, 276] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The main publication blockers are wording that blurs recorded block times with actual block timing, turns conditional benchmarks into categorical cutoffs, or obscures what the charts and subgroup results measure.

- **F16** (major, segment 2): In the standalone description, “放慢或区块时间偏晚” does not distinguish slower block production from later times written on blocks. The latter can read as another reference to actual block timing.  
  Proposed fix: 我们检验了 2009 年至 2026 年间比特币的 235 个两周周期。平均而言，无论是出块放缓还是区块所标时间偏晚，我们都没有发现幅度大到足以产生实质影响的情况。无法排除小幅或个别的影响。
- **F17** (critical, segment 15): “5% 才算有影响” adds an exclusivity claim: it says that only at 5% would the slowdown count. The English says that a slowdown of 5% would have mattered.  
  Proposed fix: 如果放缓幅度达到 5%，就会被视为具有实质影响。
- **F18** (critical, segment 16): “600 秒才算有意义” turns the stated conditional benchmark into an exclusive cutoff. The English says that the authors had said a shift of 600 seconds would matter.  
  Proposed fix: 而我们事先说过，如果所标时间比预期晚 600 秒，就会被视为具有实质影响。
- **F19** (major, segment 27): “比特币的区块……是 14 天中最慢的一天” makes the blocks, rather than day 14, the grammatical subject of “最慢的一天.” “对照大小” also leaves an alt-text reader unsure what the dashed line is for.  
  Proposed fix: 在我们检验的两周周期中，比特币第 14 天的出块用时平均比平常长 1.4%（每个区块是一批交易）；这是 14 天中出块最慢的一天。虚线仅供参照，帮助读者了解差幅。
- **F20** (major, segment 33): “比特币的区块……是 14 天中最慢的一天” makes the blocks, rather than day 14, the grammatical subject of “最慢的一天.” “对照大小” also leaves an alt-text reader unsure what the dashed line is for.  
  Proposed fix: 在我们检验的两周周期中，比特币第 14 天的出块用时平均比平常长 1.4%（每个区块是一批交易）；这是 14 天中出块最慢的一天。虚线仅供参照，帮助读者了解差幅。
- **F21** (major, segment 46): “重置前的放慢往往会抬高最后一天” does not say what would be higher and can sound like a statement about what usually happened. The English describes how a hypothetical slowdown would tend to affect the last day's plotted value.  
  Proposed fix: 如果重置前出块放缓，最后一天的数据点通常会更高，不过表示趋势的直线会吸收这部分升幅中的一部分。
- **F22** (major, segment 48): “比特币最后一个区块” can mean one final Bitcoin block. The chart averages the recorded-time deviations of the last block of each tested period.  
  Proposed fix: 在所检验的比特币两周周期中，每个周期最后一个区块所标的时间平均略晚
- **F23** (critical, segment 49): “区块比预期晚的平均秒数” makes the block itself late, which reads as an arrival or production delay. The chart measures how much later than expected the time written on that block was.  
  Proposed fix: 在所检验的两周周期中，每个周期最后一个区块所标时间比预期晚的平均秒数，按年份区间分组显示
- **F24** (major, segment 50): “虚线显示什么会有影响” is too vague for standalone alt text: it does not say that the line marks the size of the recorded-time deviation that would matter.  
  Proposed fix: 600 秒处的虚线标出判定所标时间的偏差是否具有实质影响的门槛。
- **F25** (major, segment 61): “虚线显示什么会有影响” is too vague for standalone alt text: it does not say that the line marks the size of the recorded-time deviation that would matter.  
  Proposed fix: 600 秒处的虚线标出判定所标时间的偏差是否具有实质影响的门槛。
- **F26** (major, segment 72): “附近的记录时间” can be read as nearby times at which records were made. The limitation is that the comparison uses times written on nearby blocks, not true time.  
  Proposed fix: “比预期晚”是以邻近区块所标的时间为参照来衡量的，不是以真实时间为参照。
- **F27** (major, segment 211): “受检那一半的最后一天平均超额为慢 5.1%” reads as though the tested half itself had one last day, and “超额为慢” obscures the measured excess. The 5.1% is an average across the last days of the 49 periods in this subgroup.  
  Proposed fix: 在受检的那一半数据中，按 H1 指标衡量，这一时期各周期的最后一天平均偏慢 5.1%（49 个周期）。
- **F28** (major, segment 211): “时期、探索半和最后 12 个区块的比较” can sound like a comparison between three unlike things. The English identifies three sets of comparisons and says that each is descriptive, not a robustness test.  
  Proposed fix: 这里按时期作的比较、用那一半探索数据作的比较，以及涉及最后 12 个区块的比较，都只是描述性的，不是稳健性检验。
- **F29** (critical, segment 218): “第一个区块的时间……上一个周期最后一个区块” leaves the proposed limit sounding like a constraint on when the blocks actually occur. The English explicitly refers to the times assigned to the blocks.  
  Proposed fix: 若获采纳，就会限制一个周期第一个区块所标的时间最多能比上一周期最后一个区块所标的时间早多少
- **F30** (major, segment 232): “分别显示数据的两半” says that the display shows the two halves of the data themselves. It actually shows each result's proximity to the threshold, with that threshold represented as 100%, separately for each half.  
  Proposed fix: 以具有实质影响的门槛为 100%，分别显示两半数据中的各项结果有多接近这一门槛
- **F31** (major, segment 269): “重置之前没有有意义的变慢” reads like a calque. In particular, “有意义的变慢” can mean that the slowdown was not meaningful in a general sense, rather than that block production did not slow enough to have a material effect.  
  Proposed fix: 比特币难度重置前，出块没有放缓到足以产生实质影响的程度

## Minimal-diff review, 2027-01-01

Segments [296, 297] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Both labels should make clear that the reference point is the first time the test was run, not the first in a series of operational checks.

- **F32** (major, segment 296): “首次运行检验” can read as “the first operational check,” obscuring that the timestamp is compared with the time when the test was first run.  
  Proposed fix: 时间戳与检验首次执行时间的比较
- **F33** (major, segment 297): “在首次运行检验之前” can read as “before the first operational check” rather than “before the test was first run.”  
  Proposed fix: 在检验首次执行之前
