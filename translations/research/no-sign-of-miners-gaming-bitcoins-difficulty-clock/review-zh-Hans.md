# Translation review: /zh/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `255d1b689fcc5b47d1d24901e5134642b85ac4c9dc085699222019db47fbbb39`; 17621 tokens in, 6652 out; about $0.10.

Segments reviewed this round: [1, 4, 5, 25, 48, 91, 99, 101, 103, 107, 121, 123, 127, 141, 150, 215, 221, 226, 246, 273, 274, 281, 283] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The reviewed segments need clearer wording about when miners would slow down, what the block-timing figures measure, and which claims are hypothetical rather than observed.

## Findings

- **F1** (critical, segment 5): “在每两周一次的调整临近前” puts the slowdown before the adjustment draws near, rather than immediately before the adjustment itself. That boundary is central to the hypothesis.  
  Proposed fix: 如果所有矿工都在每两周一次的难度调整前夕放慢挖矿速度，那么调整后每位矿工挖矿都会更容易。
- **F2** (major, segment 25): “比特币成批记录交易的节奏” can be read as how often transactions are batched. The 1.4% describes how slowly the blocks that record those batches came.  
  Proposed fix: 在 14 天中的最后一天，用来成批记录交易的比特币区块出现得比平常慢了 1.4%。
- **F3** (critical, segment 48): “比预期晚 32 至 131 秒” introduces an expected arrival time as the reference. The estimate compares recorded block times with nearby recorded times, not with an expected arrival time.  
  Proposed fix: 以附近区块所标的时间为参照，比特币两周周期末尾的区块所标时间偏晚 32 至 131 秒。
- **F4** (major, segment 91): “在网络时钟所示的时刻之后，最多超前约两小时” gives conflicting cues: “之后” means later, but “超前” can be read as earlier. The roughly two-hour limit applies to timestamps set later than the network clock.  
  Proposed fix: <b>精确的时间。</b>区块所标的时间可以比网络时钟显示的时间晚最多约两小时，也可能比该时刻早。这个容许范围不是测得的误差，一天起点和终点的误差也不一定相互抵消。
- **F5** (major, segment 121): “各周期的均值” can mean a separate mean for each period, whereas the estimates average the period-level values across periods. “95% 区间是对周期做的百分位自助法” also presents the interval as the method rather than its output.  
  Proposed fix: 估计值是将各周期的度量值取平均所得；95% 区间通过以周期为单位进行百分位自助重抽样得到（10,000 次重抽样，种子 19）。
- **F6** (major, segment 141): “在网络时钟所示的时刻之后，最多超前约两小时” gives conflicting cues about the direction of the offset. The roughly two-hour limit applies to timestamps set later than the network clock.  
  Proposed fix: <b>精确的时间。</b>区块所标的时间可以比网络时钟显示的时间晚最多约两小时，也可能比该时刻早。这个容许范围不是测得的误差，一天起点和终点的误差也不一定相互抵消。
- **F7** (critical, segment 215): “足够大的矿工可以通过……而获利” presents the strategy as a way to earn a profit rather than a possibility in the model. “足够大” also leaves unclear that the relevant size is computing power.  
  Proposed fix: <a href="https://arxiv.org/abs/1902.03899">Goren and Spiegelman</a> 在一个模型中表明，算力足够大的矿工若在每个周期内停机一段时间以降低下一周期的挖矿难度，可能从中获利
- **F8** (major, segment 226): “通常情况下仍可” makes the proposed rule sound as though it would allow the shift only in unspecified circumstances. The English says an ordinary two-hour shift of a single block would remain allowed.  
  Proposed fix: 如果提案获采纳，普通的单区块时间戳推后两小时的做法仍在规则允许范围内。
- **F9** (major, segment 273): The chart heading “重置之前没有有意义的放慢” leaves “重置” and “放慢” without clear referents for a standalone reader: it does not say what is adjusted or what did not slow down.  
  Proposed fix: <b>比特币难度调整前，出块没有明显放缓到足以产生实质影响的程度。</b>
- **F10** (critical, segment 273): “重置前的集体放慢往往会抬高最后一个点” can read as a recurring observed pattern. The English states what would tend to happen if miners slowed down together.  
  Proposed fix: 如果矿工在难度调整前集体放慢出块，最后一个点一般会更高，不过拟合直线也用到了这个点，因此会抵消一部分升幅。
- **F11** (critical, segment 281): “全网平均时间” sounds like an average clock reading rather than network-wide block timing. “所标的时间平均晚 74 秒” also leaves the 74 seconds open to being read as a measured delay against actual time, rather than an estimate based on nearby recorded times.  
  Proposed fix: 在 235 个受检周期中，从全网平均来看，出块没有出现有经济意义的放缓，区块所标的时间也没有出现有经济意义的推后。唯一可测得的影响是，以附近区块所标的时间为参照，各周期最后一个区块所标的时间估计平均偏晚 74 秒，约为门槛的八分之一。我们尚未找出原因。

## Could not verify

- The supplied excerpts do not establish first-use glossary compliance across the page or whether the chart annotations are reused or marked page-only.
