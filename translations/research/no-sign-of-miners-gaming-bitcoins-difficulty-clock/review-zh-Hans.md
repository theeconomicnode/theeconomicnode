# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1d327196bea37a563d1018c27ae5421c5492d79240b7aa270a50958b28c62146`; 37187 tokens in, 13338 out; about $0.10.

## Verdict

Only after the fixes below. The translation preserves the study’s broad conclusion, but several passages change the scope of the no-effect finding, obscure what was measured, or blur the distinction between a descriptive result and a formal test.

## Findings

- **F1** (critical, segment 5): “也没有发现对记录时间的推动” says no timestamp shift was found at all. In English, “big enough to matter” qualifies both the slowdown and the timestamp shift. “重置前” also drops “just before.”  
  Proposed fix: 比特币矿工一直面临一种诱惑：如果他们都在每两周一次的难度重置即将到来时放慢挖矿，之后挖矿对他们每个人都会更容易。我们检验了他们是否这样做。无论是出块放慢，还是区块记录时间推后，我们都没有发现幅度大到足以产生实质影响的情况。
- **F2** (major, segment 6): “上一个两周用了多长时间” sounds like measuring how long a fixed two weeks lasted. “让区块看起来更慢” also obscures that blocks appear to have been produced more slowly.  
  Proposed fix: 大约每两周，比特币就会根据上一轮出块实际用了多长时间，调高或调低挖矿难度。矿工可以关掉机器来拉长这段时间，也可以在最后一个区块里写入较晚的时间，让出块看起来更慢。
- **F3** (major, segment 11): In the standalone finding, “推动了记录的时间” does not say which records are meant or that the recorded times were moved later.  
  Proposed fix: <b>在比特币 2009 年至 2026 年的两周难度周期中，我们检验了其中一半，没有发现实质性迹象表明矿工曾集体放慢出块或推后区块记录的时间，以降低挖矿难度。</b>
- **F4** (critical, segment 14): “把长 5% 定为有意义的最小放慢幅度” leaves the reference for 5% unclear. The threshold is 5% longer in elapsed time than expected, not a 5% drop in the block production rate.  
  Proposed fix: 我们事先设定，用时比预期长 5%，才达到有实质意义的最小放慢幅度。
- **F5** (major, segment 15): “2018 年至 2021 年在受检周期中慢了 5.1%” makes the span of years, rather than last-day block production within that span, the thing that was slower.  
  Proposed fix: 单看 2018 年至 2021 年，在受检的周期中，重置前最后一天的出块比趋势慢了 5.1%。
- **F6** (major, segment 16): “时钟推动” and “它本来应有的位置” obscure the measured comparison: the time written in the final block versus the estimated timestamp without the shift.  
  Proposed fix: <b>我们没有发现幅度大到足以产生实质影响的时间戳推后。</b>各周期最后一个区块记载的时间，平均比我们估计的无此偏移时的时间晚 74 秒，约为有实质意义的 600 秒的八分之一。
- **F7** (major, segment 19): “对所有矿工取平均” can be read as averaging measurements for individual miners. The study uses an aggregate for the whole network.  
  Proposed fix: 下文解释为什么这么小的痕迹出人意料，以及全网平均值可能掩盖什么。
- **F8** (critical, segment 23): In “放慢了出块，或把记录的时间推后到有意义的程度,” the threshold reads as applying only to the timestamp shift. The English applies it to both measured effects.  
  Proposed fix: 在我们检验的两周周期中，从全网平均结果来看，没有迹象表明矿工集体放慢了出块或推后了区块记录的时间，且幅度大到足以产生实质影响。
- **F9** (major, segment 24): “比特币矿工整体上有所克制” frames the finding in terms of self-restraint and loses the specific action and collective comparison: whether miners slowed their mining together.  
  Proposed fix: 在横跨十七年的受检周期中，从全网平均结果来看，我们没有发现比特币矿工集体放慢挖矿的实质性迹象。
- **F10** (major, segment 25): The standalone title “比特币区块……放慢” does not clearly identify what was slower: the rate at which blocks were produced.  
  Proposed fix: 比特币在挖矿难度重置前并未出块慢到足以产生实质影响
- **F11** (critical, segment 39): “矿工整体上放慢，会把这个点抬向” does not clearly mark the slowdown as hypothetical. The English explains what the point would look like if miners slowed together, not what they did.  
  Proposed fix: 如果矿工集体放慢出块，最后一个点就会更接近 5% 处的虚线；虚线仅供比较幅度。
- **F12** (major, segment 47): In the standalone chart title, “每个时代” sounds like a claim about historical eras rather than the time groups displayed, and “重置” leaves what was reset unstated.  
  Proposed fix: 各时段内，比特币难度重置前最后一个区块的记录时间都只略微偏晚
- **F13** (major, segment 48): “按时代分列” gives the standalone chart text an unexplained period label. “被往后推了多少秒” also reads as a measured act of changing the timestamp rather than the amount by which the recorded time was later.  
  Proposed fix: 按时段分组，显示比特币各难度周期最后一个区块的记录时间平均偏晚多少秒。虚线标出 600 秒，也就是我们事先设定的最小有实质意义的偏晚幅度。
- **F14** (major, segment 49): “各时代最后一个时间戳” can mean the single last timestamp of each era. Each column actually averages the last-block timestamps’ shifts across the difficulty periods in that group.  
  Proposed fix: 开头改为：比特币难度重置：柱状图，按时段显示各难度周期最后一个区块的时间戳平均偏晚多少秒：
- **F15** (major, segment 60): “各时代最后一个时间戳” can mean the single last timestamp of each era, rather than the final timestamp of each difficulty period, averaged by time group.  
  Proposed fix: 开头改为：比特币难度重置：柱状图，按时段显示各难度周期最后一个区块的时间戳平均偏晚多少秒：
- **F16** (major, segment 75): “受检半” is an opaque column label. It should identify the half of the difficulty periods used for the test.  
  Proposed fix: 受检的那一半周期：时间戳偏移（秒）
- **F17** (major, segment 76): “探索半” is an opaque column label. The figures in seconds come from the half of the difficulty periods used for exploration.  
  Proposed fix: 用于探索的那一半周期（秒；48、68、50 和 69 个周期）
- **F18** (major, segment 84): “进入……最后一个区块的间隔” and “离开它的间隔” do not identify the endpoints of the two measured time gaps.  
  Proposed fix: 在时钟检验中，我们比较了两个时间间隔：从前一个区块到周期最后一个区块，以及从最后一个区块到后一个区块。
- **F19** (critical, segment 89): “低于……5% 和 600 秒的影响” leaves the two thresholds attached to a single unspecified effect. The percentage applies to the slowdown measure and the seconds to the timestamp shift.  
  Proposed fix: <b>小幅或孤立的影响。</b>这项检验无法排除单个矿工或矿池的孤立操纵，也无法排除低于相应预设门槛的影响：出块用时增幅小于 5%，或时间戳平均偏晚不到 600 秒。
- **F20** (critical, segment 102): “以后用更新的区块重新运行，会……” can read as a promise to rerun the study. The English states what would happen if there were a later rerun.  
  Proposed fix: 如果今后用更新的区块重新运行分析，结果会以注明日期的更新另行报告；如果结果有变，则会发布新版本，并保留本版本。
- **F21** (major, segment 106): “当区块……变慢” obscures the block production rate. In the cited title, “比特币有时会变慢” also turns the historical “sometimes ran slow” into a general tendency.  
  Proposed fix: 当周期末的出块因矿工无法控制的原因而放慢时，手续费是否会像其他出块放慢之后那样上升？<span class="muted">参见 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [比特币曾有出块较慢的时候。那时手续费上涨了吗？]。</span>
- **F22** (critical, segment 119): “两者都会判为已排除” can read as a formal classification of the exploration results. “Both would read ruled out” says what the classification would be if the same rule were applied to that half.  
  Proposed fix: 探索数据：H1 −0.0080，H2 −48 秒；如果套用同一判定规则，两项结果均对应“已排除”。
- **F23** (major, segment 130): “链上显示的情况” uses the abbreviated term without identifying the chain. This is the first use of the short form in the supplied segments, and the glossary requires a first-use gloss.  
  Proposed fix: 观察是对比特币区块链（由区块相连而成的公开记录，简称“链”）上显示的情况进行计数
- **F24** (critical, segment 133): “对……不成立的证据” presents the result as evidence that the effects do not exist. The English refers to evidence against effects of the specified economically meaningful sizes.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">发现 3</a> · 分类 · <b>得到支持</b></span><br>研究结果：H1 已排除；H2 已排除（有证据表明，平均影响未达到各自预先设定的经济意义门槛）。
- **F25** (critical, segment 134): “不存在” reads as a categorical claim of absence rather than the study’s interpretation of what it found. The status “未解决” also does not use the glossary label for “Unresolved,” and the prose should describe the question as not yet settled.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">发现 4</a> · 解读 · <b>无定论</b></span><br>未见围绕难度时钟的、具有经济意义的系统性协调；各矿池的行为是否相互抵消，从而掩盖了更小或孤立的影响，尚未弄清。
- **F26** (major, segment 136): “进入以新难度挖出的第一个区块的间隔” obscures the boundary gap included in window 14.  
  Proposed fix: 窗口 14 结束于下一个周期的第一个区块，因此包含从本周期最后一个区块到下一个周期首个以新难度挖出的区块之间的时间间隔。
- **F27** (major, segment 139): “这个问题提出之前” changes the documented milestone from filing the research question to first asking it.  
  Proposed fix: 区块表是在这个研究问题登记之前，为我们关于手续费和区块供应的研究收集的。
- **F28** (critical, segment 142): “高度能被 2,016 整除再减一” can be read as saying the last block’s own height is divisible by 2,016. Its height is one less than a multiple of 2,016.  
  Proposed fix: 一个周期最后一个区块（其区块高度比 2,016 的整数倍少一）
- **F29** (major, segment 145): “提出” dates when the question was raised, not when it was filed, which is the event in the English timeline.  
  Proposed fix: 这个研究问题于 2026 年 12 月 14 日登记。按时间顺序：
- **F30** (critical, segment 201): “比最后一天的其余部分快 0.6%，这是与周期中段同一度量相比的结果” first states 0.6% as a direct within-day difference. The comparison with the middle of the period is part of what that number measures.  
  Proposed fix: <b>最后两小时：</b>以周期中段按同样方式得出的差异为基准，周期最后 12 个区块相对于最后一天的其余区块，出块快 0.6%（范围 −5.7% 至 +4.8%；描述性）。
- **F31** (critical, segment 217): “两项检验……没有达到有意义的程度” says the tests themselves failed to reach a meaningful level. The chart’s finding is that the measured effects fell well short of their thresholds.  
  Proposed fix: 比特币难度重置的两项检验结果都远低于各自有实质意义的门槛
- **F32** (major, segment 219): In the alt text, “最后一天变慢” does not name block production as the measured quantity, and “时间戳被推后” reads as an observed action rather than an estimate of how late the timestamp was.  
  Proposed fix: 确认数据的结果：最后一天出块慢 +1.6%（−0.7% 至 +3.9%）；最后一个区块的时间戳估计偏晚 +74 秒（+18 至 +132 秒）。
- **F33** (major, segment 221): “最后一天的区块变慢” does not name the measured quantity: the time required to produce blocks on the last day.  
  Proposed fix: <tspan font-weight="650">最后一天出块放慢幅度（主检验）：</tspan> +1.6%（−0.7% 至 +3.9%）
- **F34** (major, segment 223): “最后一天的区块变慢” reads as a finding of a slowdown, although the negative estimate in this row is for the same signed measure and points in the other direction.  
  Proposed fix: <tspan font-weight="650">最后一天出块放慢幅度（数据的另一半）：</tspan> −0.8%（−3.0% 至 +1.5%）
- **F35** (major, segment 225): The repeated alt text leaves block production unstated in “最后一天变慢” and presents the estimated timestamp shift as an observed action in “时间戳被推后.”  
  Proposed fix: 确认数据的结果：最后一天出块慢 +1.6%（−0.7% 至 +3.9%）；最后一个区块的时间戳估计偏晚 +74 秒（+18 至 +132 秒）。
- **F36** (major, segment 227): “最后一天的区块变慢” describes blocks as slowing instead of naming the block production measure.  
  Proposed fix: 最后一天出块放慢幅度
- **F37** (major, segment 231): “最后一天的区块变慢” reads as asserting a slowdown, rather than labeling the signed block production measure for the exploration half.  
  Proposed fix: 最后一天出块放慢幅度
- **F38** (major, segment 235): “该检验为‘已排除’” can mean the test itself was excluded. “Ruled out” is the outcome assigned to the specified effect.  
  Proposed fix: 当整个区间都在虚线左侧时，该项检验的结果归为“已排除”。
- **F39** (major, segment 242): The table label “最后一天变慢” leaves out what was measured and can read as the day itself becoming slower.  
  Proposed fix: 最后一天出块放慢幅度
- **F40** (major, segment 248): The repeated label “最后一天变慢” neither identifies block production nor makes clear that it names a measure that can be negative.  
  Proposed fix: 最后一天出块放慢幅度
- **F41** (critical, segment 262): “已考虑到周期内算力的增长” suggests growth was observed and accounted for, whereas the trend line allows for possible growth. The placement of “+1.4%” also makes it look like the amount by which the fitted line was pulled up, rather than the last day’s deviation from that line.  
  Proposed fix: 用全部十四天的数据拟合一条趋势线，以容纳周期内算力可能出现的增长。……这条曲线是描述性的，衡量的不是检验中的同一指标：图中，最后一天的用时比按全部十四天拟合的趋势线高 1.4%，而最后一天的数据本身也会拉高这条线；检验则先将最后一天与此前五天的趋势相比，再减去在周期中段用同样方法得到的差值，结果为 +1.6%。
- **F42** (critical, segment 263): “较早的那一半” can be read as the chronologically earlier periods. The comparison is with the alternating half explored first, not with an earlier historical sample.  
  Proposed fix: 这些时段的划分事先已有说明，但并未分别做检验；先用于探索的那一半周期，在各时段得出了不同的数值。
- **F43** (critical, segment 268): “能把这些解释区分开的是” states the ability as a fact and drops the hypothetical framing of the proposed comparison.  
  Proposed fix: 如果把每个矿池在每次重置前后的出块数量和时间戳，同其他节点独立记录的区块到达时间作比较，就有办法区分这些解释。这可能发现全网平均值掩盖的行为，但不能证明矿工的意图。
- **F44** (major, segment 273): “比特币矿工整体上有所克制” substitutes self-restraint for the measured question of whether miners collectively slowed their mining.  
  Proposed fix: 在横跨十七年的受检周期中，从全网平均结果来看，我们没有发现比特币矿工集体放慢挖矿的实质性迹象。
- **F45** (major, segment 284): “使币面临被攻击的风险” leaves “币” unglossed on its first supplied use. A reader can take it to mean a currency, rather than separate pieces of bitcoin.  
  Proposed fix: 这种策略会使币（即一份份独立的比特币，大小不限）面临被攻击的风险

## Could not verify

- The rendered page order and which charts are shared outside the article were not supplied. First-use and standalone checks are based on the numbered segments and their labels.
- The approved Chinese title of the linked study in segment 106 and the published Chinese labels on the linked measures page were not supplied, so exact cross-page matches could not be checked.
