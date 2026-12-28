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
