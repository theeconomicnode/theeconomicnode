# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `6699d267bb13abdb8b48e30c66eee37623a752750b327753f5477d006b1fdd3c`; 34027 tokens in, 11632 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish spending frequency from the amount of bitcoin spent, preserve the qualifications on the findings, and correct several references to the study’s methods and review record before it can be published as a labelled translation.

## Findings

- **F1** (major, segment 1): “小额币流动更多” can read as a greater amount of bitcoin moving in small coins. The small-coin finding is about how often those coins move, not how much bitcoin they move.  
  Proposed fix: 小额币更常移动，而比特币整体流动放缓
- **F2** (major, segment 4): “小额币流动更多” can read as an increase in the amount moved rather than in how often small coins move.  
  Proposed fix: 小额币更常移动，而比特币整体流动放缓
- **F3** (major, segment 37): “四个季度而不是两个季度的区块” can be read as referring to Bitcoin blocks. The comparison is between runs of four consecutive quarters and runs of two consecutive quarters when calculating the interval.  
  Proposed fix: 如果计算区间时以连续四个季度而不是连续两个季度为一组，下限将是 0.042，结果就无法判定。
- **F4** (major, segment 56): “3 月” reads as March in a chart label; “3m” is a duration of three months.  
  Proposed fix: 不足 3 个月 15%
- **F5** (critical, segment 62): “这些币比特币总值” can be read as the aggregate market value of those coins. The denominator is the amount of bitcoin contained in the existing coins.  
  Proposed fix: 每年从现有币中花费的比特币占这些币所含比特币总量的比例，2012 至 2026 年
- **F6** (critical, segment 78): “同龄的币被花费的频率也降低了” reads as a second factual finding. The English presents lower spending at the same age as an explanation consistent with the results, not as a separately established finding here.  
  Proposed fix: 结果与两种解释都相符：一是币变老了，二是在相同币龄下，币被花费的频率比过去低。但证据无法确定两种因素各能解释多少。
- **F7** (critical, segment 81): “占这些币比特币总值的比例” can suggest a market-value denominator. The slowdown is in the share of the existing coins’ bitcoin amount that is spent each year.  
  Proposed fix: 这里的放缓指每年从现有币中花费的比特币占这些币所含比特币总量的比例下降
- **F8** (critical, segment 87): “占这些币比特币总值的比例” can suggest a market-value denominator rather than the amount of bitcoin in the existing coins.  
  Proposed fix: 这里的放缓指每年从现有币中花费的比特币占这些币所含比特币总量的比例下降
- **F9** (critical, segment 99): “352,633 个已被花费的比特币” drops the point that the spent coins no longer existed as coins in the starting stock. It also blurs the distinction between the number of coins and their bitcoin amount.  
  Proposed fix: 2009 年已被花费的币从未从期初总量中扣除，因此从 2010 年起，每个期初总量仍计入了这些已不复存在的币，合计 352,633 BTC；这些总量因而超过了截至各期初累计创建的全部比特币。
- **F10** (critical, segment 100): “更常被花费” states a frequency finding. Here “are spent more” refers to a higher share of the bitcoin in older coins being spent, not to a higher frequency of spending per coin.  
  Proposed fix: 老币中被花费的比特币占比比过去高
- **F11** (critical, segment 101): “老币被花费的比例” can mean the proportion of old coins that are spent. The 2% and 22% describe the share of bitcoin held in those coins that is spent.  
  Proposed fix: 还有一个现象，仅作描述，不属于检验：老币所含比特币中，被花费的比例比过去高。
- **F12** (critical, segment 102): “更常被花费” changes the chart heading from a bitcoin-amount result to a spending-frequency result.  
  Proposed fix: 老币中被花费的比特币占比比过去高
- **F13** (major, segment 113): “3 月” reads as March in a chart label; “3m” denotes three months of coin age.  
  Proposed fix: 不足 3 个月
- **F14** (critical, segment 123): “研究显示” strengthens “work … suggests” into a more definite claim about the nature of most on-chain movement.  
  Proposed fix: 将币追踪至交易所的研究提示，链上的大部分转移可能属于这一类：
- **F15** (major, segment 155): The link replaces the English title of the project’s own study instead of retaining it with a bracketed translation. Also, “在同样币龄下，小额币更常被花费” can read as a comparison with larger coins, whereas the finding referred to here compares small coins with same-age coins in the past.  
  Proposed fix: <b>提供背景：</b><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [大额比特币流动更快，但差距已经缩小]</a>。研究 #9 按币的大小衡量周转率，以各大小组的存量为基准；本研究把现有存量的币龄与各币龄的花费区分开来，发现小额币比过去同币龄的币更常被花费。
- **F16** (major, segment 159): The citation replaces the English title of the project’s own study with Chinese only, contrary to the fixed citation convention.  
  Proposed fix: <span class="muted">相关研究：<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [大额比特币流动更快，但差距已经缩小]</a>。</span>
- **F17** (major, segment 176): “对先前已探索数据的预先设定检查” does not use the fixed label for the research classification. The glossary distinguishes this type of check from a held-out confirmation.  
  Proposed fix: 类别：预先设定检验（对已探索过的数据），而不是使用留出数据的确认。
- **F18** (major, segment 178): “抽取2020–22年时间段” and “只抽取三个指定时间段” can mean selecting entire windows. The bootstrap draws are made within the windows.  
  Proposed fix: 主代码还在同一个设定了随机种子的循环中，对2020–22年这一时间段内的季度进行重抽样（外部审查发现 3）；只在三个指定时间段内进行重抽样的核查，使 v1 的区间变动不到 0.01。
- **F19** (major, segment 179): “2009 年的加载程序错误” dates the loader error to 2009. The error concerns spending that occurred in 2009, not a loader operating in that year.  
  Proposed fix: 这项在发布后进行的核对发现，加载程序漏扣了 2009 年发生的花费。
- **F20** (critical, segment 185): “输出每年被花费的次数……多 +0.18 次” can read as a total count difference for the group or as repeated spending of an individual output. The finding is an annual rate difference per output.  
  Proposed fix: 2023–25年，低于 0.01 BTC 的输出与2013–16年同龄的输出相比，花费频率之差为每个输出每年 +0.18 次（+0.10 至 +0.28）；与另外两个大小类别中残差较高者的差距为 +0.22（+0.14 至 +0.33）。
- **F21** (critical, segment 187): “预测了……价值流通速度下降的 0.54” can be read as a predicted fall of 0.54 in velocity. The figure is the share of the fall predicted by ageing alone.  
  Proposed fix: 2016–17年到2023–25年价值流通速度的降幅中，仅由币龄变老预测的占比为 0.54（0.39–0.96）；门槛（下限至少 0.5）既未达到也未被否定；在 27 种设定中有 12 种达到或超过一半。
- **F22** (critical, segment 189): “1,000 个区块区段” can be read as 1,000 bins. The approximation dates an output to the start of its own bin, which spans 1,000 blocks.  
  Proposed fix: 从把输出的创建时间近似记为其所在区段的起点（每个区段包含 1,000 个区块），改为精确统计每个季度起点已存在的输出，使放缓中归因于币龄变老的占比从 0.74（得到支持）变为 0.54（未解决）：价值结果的经济学解读取决于这一测量选择。
- **F23** (major, segment 213): “第一个季度单列” can refer to the first calendar quarter. The specification instead puts coins less than three months old in their own age band.  
  Proposed fix: 币龄段 {币龄不足三个月的币单列（主要：不足 3 个月、3–12 个月、1–2、2–4、4–8、8+ 年）；
- **F24** (critical, segment 216): “1,000 个区块区段” leaves it unclear whether 1,000 counts blocks or bins. The creation sub-bin comes from splitting a bin of 1,000 blocks at quarter starts.  
  Proposed fix: <b>币龄：</b>在每个季度起点测量，自该输出所在创建子区段的起点算起，以每年 365.25 天计。创建子区段由每段包含 1,000 个区块的区段在季度起点处切分而成。
- **F25** (critical, segment 226): “约 75% 的真实交易量” can be read as excluding fabricated or erroneous data. “Real volume” here means economically meaningful on-chain volume, the subset distinguished in the preceding clause.  
  Proposed fix: 与具有经济意义的交易相关的链上转移量中，约 75% 与交易所或类似中介机构有关
- **F26** (major, segment 241): “仅以更窄的主张形式可发布” adds “可发布” and specifies that the claims are what must be narrowed, neither of which is explicit in the quoted verdict “only in narrower form.”  
  Proposed fix: 已完成（2026年12月13日）：“仅限范围更窄的版本”，17 项发现；回应已公布
- **F27** (major, segment 245): “2009 年的加载程序错误” suggests an error dating to 2009 rather than an error in how the loader handled spending from 2009.  
  Proposed fix: 已完成（2026年12月13日）：两项审查都发现加载程序漏扣了 2009 年的花费；分别提出 9 项和 6 项发现；回应已公布；已在版本 2.1 中更正
- **F28** (major, segment 277): “对先前已探索数据的预先设定检查” replaces the fixed research classification that this log entry explicitly records.  
  Proposed fix: 结果现在标注为预先设定检验（对已探索过的数据），而不是使用留出数据的确认；
- **F29** (critical, segment 285): “四季度的自助法区块” can refer to bootstrap blocks from the fourth calendar quarter. The alternative that makes H3 unresolved uses blocks four quarters long.  
  Proposed fix: 页面现在说明 H3 只是勉强通过；若自助法以连续四个季度为一组，H3 将无法判定；
- **F30** (major, segment 293): “30 个英文单词” adds an English-only qualification to the stated house limit of 30 words.  
  Proposed fix: &quot;一句话概括发现&quot;缩短为一句不超过 30 个词的浅白句子（适用于所有研究的本站规则）；
- **F31** (major, segment 297): The quoted new headline repeats “小额币流动更多,” which can be read as a claim about the amount moved rather than how often small coins move. The log should quote the corrected headline used in segments 1 and 4.  
  Proposed fix: 缩短为“小额币更常移动，而比特币整体流动放缓”

## Could not verify

- In segment 99, “more than all the bitcoin ever created” has an ambiguous attachment in isolation. Segments 174, 224 and 285 support the reading that the inflated totals, not the 352,633 BTC alone, exceeded issuance.
- In segment 189, the local wording “instead of” leaves the direction of the comparison unclear. The surrounding segments establish that 0.74 came from the bin-start proxy and 0.54 from the exact quarter-start data.
