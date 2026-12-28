# Translation review: /zh/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b96f4b5b9d58aa3e097b9bf1bef9bc036774aad1dd78b3695e418905ea6e241f`; 15861 tokens in, 9361 out; about $0.06.

## Verdict

Only after the fixes below. The translation makes the main result sound like an absence of any slowdown, leaves several measurements open to the wrong reading, and obscures some of the report’s methodological limits. The title, description, and chart text also need clearer wording where they are read on their own.

## Findings

- **F1** (major, segment 1): “难度重置” can suggest restoring a default setting. The standalone title does not tell readers that this is an adjustment to Bitcoin’s mining difficulty.  
  Proposed fix: 聚焦分析示例：矿工与比特币挖矿难度调整
- **F2** (major, segment 2): “难度重置之前是否会放慢” leaves both the adjustment and what slows down unclear in the standalone description.  
  Proposed fix: 聚焦分析报告示例：客户询问，比特币矿工在挖矿难度调整前是否会放慢出块速度，如果会，会放慢多少。证据来自我们自己发表的研究。
- **F3** (major, segment 5): “委托一个研究问题” makes the question itself sound like the object being commissioned. “底层研究” obscures that the report draws on an actual study, and “查看规模” does not say that the link leads to options for the size of an engagement.  
  Proposed fix: 这是 The Economic Node 的一份聚焦分析报告示例，展示客户委托我们研究某个问题后会收到什么。客户和委托项目均为虚构；报告所依据的研究及其发现都是真实的。<a href="/work-with-us/">查看委托规模选项及合作流程</a>。
- **F4** (major, segment 7): “矿工作为一个行业” treats miners themselves as the industry, rather than framing the incentive at the industry level. “放慢” leaves the activity unspecified, and “难度重置” can be mistaken for a return to a default.  
  Proposed fix: 从整个挖矿行业来看，矿工似乎有动机在挖矿难度调整前放慢出块速度。他们有没有这样做？如果有，放慢了多少？
- **F5** (major, segment 9): “示意客户” does not clearly identify the client as fictional, making the attribution easy to mistake for a real commission.  
  Proposed fix: 由 The Economic Node 为虚构客户编制 · 报告日期 2026年12月24日
- **F6** (critical, segment 14): “没有发现放慢的迹象” says there was no sign of any slowdown. The size qualification applies to both the slowdown and the shift in recorded times in the context of the report.  
  Proposed fix: 从全网平均来看，我们没有发现迹象表明，出块速度的放缓或区块记录时间的推迟达到了具有实际意义的幅度。这并不表明从未有任何矿工或群体这样做过。
- **F7** (major, segment 18): “重置之前” loses the restriction to just before the adjustment. “较慢的一段会让所有矿工的挖矿变得更容易” can also suggest that mining gets easier during the slowdown, rather than after the next difficulty adjustment.  
  Proposed fix: 简而言之：问题在于，矿工是否会在每两周一次的挖矿难度调整前不久一起放慢出块速度。这个动机确实存在，因为如果一个周期内出块较慢，下次难度调整后，所有矿工挖矿都会变得更容易。
- **F8** (critical, segment 18): “最后一天的平均速度” can be read as an average within one day rather than a result averaged across the tested periods. “每段最后一个区块……晚 74 秒” can read as exactly 74 seconds in every period. The English wording is ambiguous on the latter point in isolation; segment 43 explicitly identifies 74 seconds as the average.  
  Proposed fix: 在我们检验的 235 个周期中，平均来看，各周期最后一天的出块速度比此前五天慢 1.6%（已扣除在各周期中段按同样方式算出的差异）；各周期最后一个区块的记录时间平均比根据该区块前后间隔得出的预期时间晚 74 秒（已扣除各周期其他区块按同样方法算出的平均值）。我们事先把 5% 和 600 秒分别设为具有实际意义的最小幅度。
- **F9** (major, segment 19): The alt text opens with the unexplained “效应大小”, then refers to “最后一天的速度” without saying what moved or what period ended. The 5% and 600-second comparisons are not identified as thresholds.  
  Proposed fix: 比特币挖矿难度调整前的两项结果，与事先设定的门槛相比：周期最后一天的出块速度慢 1.6%（区间为 −0.7% 至 +3.9%，门槛为 5%）；周期最后一个区块的记录时间比预期晚 74 秒（区间为 18 至 132 秒，门槛为 600 秒）。
- **F10** (major, segment 20): “最后一天的速度” does not identify the measured pace as block production or say what the last day belongs to.  
  Proposed fix: 比特币出块速度：难度调整周期最后一天与此前五天的比较
- **F11** (major, segment 23): “最后一个区块的记录时间，偏移” reads as two disconnected labels. It does not make clear that the chart shows the difference between a recorded time and an expected time.  
  Proposed fix: 比特币难度调整周期最后一个区块的记录时间与预期相差多少
- **F12** (major, segment 31): “使下一次难度重置更容易” says the reset itself would be easier to perform. The English is compressed here; segment 18 identifies mining as what would become easier.  
  Proposed fix: <strong>问题。</strong>在每个两周周期接近结束时，是否出现了会使下一次难度调整后的挖矿变得更容易的出块放缓或区块记录时间偏晚？如果有，幅度有多大？检验针对的是全网平均情况，而不是任何单个矿工。
- **F13** (major, segment 32): “公共区块链，由我们自己已发表的研究解读” turns the study’s reading of blockchain records into an interpretation of the blockchain. This blurs where the data came from and how they were obtained.  
  Proposed fix: <strong>证据。</strong>证据来自我们自己已发表的研究从公共区块链读取的数据。该研究附有冻结的方案、代码和数据。在实际的委托项目中，我们会与客户约定范围，并确定依据公开数据能查明什么。
- **F14** (critical, segment 34): “一天为 144 个区块” can be read as a fact about calendar days rather than the study’s definition. “进入……的间隔与离开它的间隔” does not clearly identify the two block-to-block gaps used in the calculation.  
  Proposed fix: <strong>度量。</strong>比较周期最后一天的出块速度与此前五天的趋势（这里按每 144 个区块计为一天），再扣除在周期中段按同样方式算出的差异。另一项指标是根据区块间隔估算的周期最后一个区块的记录时间偏移，单位为秒：用前一个区块到最后一个区块的间隔减去最后一个区块到下一个区块的间隔，取差值的一半，再减去该周期其他区块按同样方法算出的平均值。
- **F15** (major, segment 36): “在被检验的数据运行之前就固定了检验” makes the data sound like what was run and obscures that the tests and thresholds were fixed before the analysis was run on those data.  
  Proposed fix: <strong>查看了冻结的方案</strong>。方案在使用待检验的数据运行分析之前，就确定了检验方法和具有实际意义的最小效应：最后一天的出块速度慢 5%，或最后一个区块的记录时间偏移 600 秒。
- **F16** (critical, segment 43): “减去该段其他区块上同一度量” does not say that the subtraction uses the average over the other blocks, as defined in segments 18 and 34. The heading’s “对记录时间的推动” also makes a measured time shift sound like an action.  
  Proposed fix: <strong>区块记录时间的推迟未达到具有实际意义的幅度。</strong>各周期最后一个区块的记录时间，平均比根据该区块前后间隔得出的预期时间晚 74 秒（已扣除各周期其他区块按同样方法算出的平均值），区间为 18 至 132 秒。我们设定的 600 秒远在该区间之外。
- **F17** (major, segment 52): “另一半是在规则冻结之前运行的” makes the data subset sound like what was run. The point is that this half was analyzed before the rules were frozen.  
  Proposed fix: 另一半数据是在规则冻结前分析的。这里只列作对照，不作为证据。
- **F18** (major, segment 53): “有一组年份在最后一天看起来较慢” can be read as referring to the last day of a year or group of years. The 5.1% and 0.8% refer to last-day block production across the sampled periods in that year group, using the same adjustment as before.  
  Proposed fix: <strong>有一组年份的周期最后一天似乎出块较慢。</strong>2018 至 2021 年，按同样的方法扣除周期中段的对照差异后，用于检验的一半周期（49 个）最后一天的出块速度平均慢了 5.1%，另一半平均慢了 0.8%。我们没有单独检验这一组年份，所以这个数值没有区间，也不是一项发现。只有这一组年份中用于检验的那一半超过了 5% 的门槛。
- **F19** (major, segment 54): “被检验的一半偏晚” does not say that the recorded times were later, and “一段末尾的挖矿软件” makes the software sound specific to the end of a period rather than describing when it could produce the shift.  
  Proposed fix: 用于检验的那一半周期中，最后一个区块的记录时间平均偏晚 74 秒；另一半则偏早。在周期末尾，即使没有人调整时钟，挖矿软件或矿池惯例也可能造成小幅偏移。
- **F20** (major, segment 58): “已发表的数据包” narrows the published package to data alone. The distinction is between rerunning the published analysis with its code and data and independently reconstructing the data from the blockchain.  
  Proposed fix: 我们使用已发表的代码和数据重新运行了分析，并未直接从区块链独立重建所用数据。在客户委托项目中，我们会随报告交付代码和提取的数据，并说明哪些问题无法用区块链数据回答。
- **F21** (critical, segment 62): “比网络时钟最多提前约两小时” can be read as a timestamp up to about two hours earlier. The English refers to a timestamp ahead of the network clock, meaning later than the time it shows.  
  Proposed fix: 精确的时间。区块中记录的时间可以晚于网络时钟显示的时间，最多约两小时；一天起止处的误差不一定会相互抵消。
- **F22** (major, segment 64): “一项在事先设定的、沿相同的段追踪……” is syntactically broken and can make the follow-up test sound as though it has already been set. The English proposes a test whose design would be set in advance.  
  Proposed fix: 可以事先设定一项检验，在同一组难度调整周期中分别追踪各个矿池。这需要知道每个区块是由哪个矿池挖出的，而本报告没有使用这类数据。矿池不是单个矿工，所以矿池层面的模式仍需谨慎解读。
- **F23** (critical, segment 68): “把区块的时间写错” suggests an accidental error. The limitation concerns a proposed attack involving deliberate misdating, and whether a proposed rule change would stop it.  
  Proposed fix: 本报告没有检验所提出的攻击，即掌握多数算力的矿工故意在区块中填入不准确的时间；也没有检验拟议的规则变更能否阻止这种攻击。

## Could not verify

- The chart image was not supplied, so I could not verify whether “Bar” in segment 29 is horizontal, as “横条” specifies.
