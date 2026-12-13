# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `fd8be853a944c2864222edb4b5eb5ba0287ee202dc5d29b9089cf7277d97799f`; 32580 tokens in, 12691 out; about $0.10.

## Verdict

Only after the fixes below. The translation sometimes substitutes spending frequency for the share of bitcoin spent, misidentifies the comparison used in the small-coin test, and changes or obscures several qualifications about what the evidence establishes.

## Findings

- **F1** (major, segment 1): “小额比特币” reads as small amounts of the currency in general. “Small bitcoin coins” refers to individual spendable pieces, the units being compared.  
  Proposed fix: 小额比特币输出更常被花费
- **F2** (major, segment 4): “小额比特币” obscures the contrast between small individual coins in the first clause and spending from the existing stock of bitcoin in the second.  
  Proposed fix: 小额比特币输出更常被花费，而从现有比特币存量中发生的花费已经放缓
- **F3** (critical, segment 12): “仅币龄变老一项就能解释” states explanatory ability directly; “would explain” gives the result of a hypothetical comparison that changes only the age mix.  
  Proposed fix: 如果只有币龄构成发生变化，模型会解释约一半的放缓，但估计区间为 39% 至 96%。
- **F4** (major, segment 17): “人们在囤积比特币” adds a suggestion of hoarding or accumulation to CryptoSlate’s interpretation that people were holding on to bitcoin they already had.  
  Proposed fix: 并将其解读为人们继续持有手中的比特币。
- **F5** (critical, segment 37): “另外两种大小中较大者” picks the class with the larger coins. The comparison is with whichever of the two other classes has the higher residual, as specified in segment 193.  
  Proposed fix: 小额币的残差比另外两类中较高的残差每年高 +0.22，区间为 +0.14 至 +0.33
- **F6** (major, segment 55): “3–12 月” can be read as March through December rather than an age of three to twelve months.  
  Proposed fix: 3–12 个月 23%
- **F7** (major, segment 60): “币龄保持不变” says that the coins’ ages do not change. The second comparison holds the distribution of ages fixed, not individual coin ages.  
  Proposed fix: <b>第二，币龄构成保持不变：</b>
- **F8** (critical, segment 62): “占这些币的比例” does not identify a BTC-denominated denominator and can be read as a fraction of the number of coins. The figure divides bitcoin spent by the amount of bitcoin in the existing coins.  
  Proposed fix: 每年从现有币中花费的比特币占这些币所含比特币总量的比例，2012 至 2026 年
- **F9** (major, segment 73): “币龄保持不变” describes ages as fixed, whereas the black line fixes the 2013–16 age mix. “各币龄的花费发生变化” also leaves out that what can vary is how often coins at each age are spent.  
  Proposed fix: 黑色线是第二种比较，即固定币龄构成：保留2013–16年的币龄构成，让各币龄的币被花费的频率可以变化。
- **F10** (critical, segment 76): “这个区间远低于一半” says the interval is well below half. Only its lower end is well below half; the interval also extends above half, which is why the answer remains unresolved.  
  Proposed fix: 这个区间的下限远低于一半，因此仍<b>无定论</b>。
- **F11** (critical, segment 78): “同龄的币也被花费得更少了” can be read as an established decline in the amount spent. The English says the results are consistent with a decline in spending frequency for coins of the same age.  
  Proposed fix: 结果与两种解释都相符：一是币龄增长，二是相同币龄下的花费频率下降。但现有证据无法确定两者各解释了多少。
- **F12** (critical, segment 81): “这里的放缓指……占这些币的比例” equates the slowdown with the spending share itself and leaves the denominator open to a coin-count reading. It is the decline in the annual share of bitcoin value spent from existing coins.  
  Proposed fix: 这里的放缓指以下比例的下降：每年从现有币中花费的比特币金额，占这些币所含比特币总金额的比例
- **F13** (major, segment 83): “前 3 个月” can be read as the first three months of a calendar period. The label identifies a group of coins under three months old.  
  Proposed fix: 币龄不足 3 个月的币单独成组
- **F14** (major, segment 84): “前 6 个月” can be read as the first six months of a calendar period. The label identifies a group of coins under six months old.  
  Proposed fix: 币龄不足 6 个月的币单独成组
- **F15** (critical, segment 87): “这里的放缓指……占这些币的比例” equates the slowdown with the spending share itself and leaves the denominator open to a coin-count reading. It is the decline in a BTC-denominated share.  
  Proposed fix: 这里的放缓指以下比例的下降：每年从现有币中花费的比特币金额，占这些币所含比特币总金额的比例
- **F16** (major, segment 89): “前 3 个月” can be read as calendar months rather than the age of the coins in this group.  
  Proposed fix: 币龄不足 3 个月的币单独成组
- **F17** (major, segment 90): “前 6 个月” can be read as calendar months rather than the age of the coins in this group.  
  Proposed fix: 币龄不足 6 个月的币单独成组
- **F18** (major, segment 93): In “三个不同的起始期和三种最小币额，差别很小”, the last phrase can describe the thresholds themselves. The thresholds have little effect on the estimates, as segment 174 clarifies.  
  Proposed fix: 每个点代表一次检验运行（采用三个不同的基期和三种最低币额门槛；最低币额门槛对结果的影响很小）。
- **F19** (critical, segment 98): “误差约一周” gives an error of about a week rather than the approximate limit on dating precision expressed by “to within about a week”.  
  Proposed fix: 首次运行只能粗略确定每枚币的创建时间，偏差最多约为一周。
- **F20** (major, segment 98): “连同它们很快发生的花费，被当作在期初就已存在” makes it sound as though the spending itself was dated to the start of the period. The coins were wrongly included in the starting stock, and their subsequent spending was counted.  
  Proposed fix: 一些在三个月期开始后不久创建的币被当作期初就已存在的币，它们随后很快发生的花费也被计入。
- **F21** (critical, segment 99): “352,633 个已不存在的比特币，比历来创造的全部比特币还多” makes the excess refer to the 352,633 bitcoin. The English is compressed, but segments 167, 217 and 278 clarify that it was each inflated stock total that exceeded cumulative issuance.  
  Proposed fix: 因此，从 2010 年起，每个期初总量都多计了 352,633 个比特币，它们对应的是已经花费、不再存在于存量中的币；这使各期初总量超过了截至当时累计创建的全部比特币。
- **F22** (critical, segment 100): “更常被花费” makes the heading a claim about spending frequency. The descriptive result in this section is about the share of bitcoin value spent.  
  Proposed fix: 老币所含比特币中，被花费的比例高于过去
- **F23** (critical, segment 101): “老币比过去更常被花费” describes the frequency of spend events, but the figures that follow measure the annual share of bitcoin value spent.  
  Proposed fix: 还有一个模式，仅作描述，不属于检验结果：老币所含比特币中，每年被花费的比例比过去更高。
- **F24** (critical, segment 102): “更常被花费” substitutes the frequency of spend events for the share of bitcoin value spent in the chart heading.  
  Proposed fix: 老币所含比特币中，被花费的比例高于过去
- **F25** (major, segment 103): “下一条” does not specify which direction on the chart gives a tenfold increase. The English explicitly compares each gridline with the one below it.  
  Proposed fix: （每条网格线对应的数值都是其下方相邻网格线的十倍）
- **F26** (major, segment 114): “3–12 月” can be read as March through December. This is an age range in months.  
  Proposed fix: 3–12 个月
- **F27** (critical, segment 123): “研究表明” is stronger than “work … suggests”. It presents the interpretation that most movement is of this kind as more firmly established than the English does.  
  Proposed fix: 将币追踪至交易所的研究提示，链上的大部分转移可能属于这一类：
- **F28** (major, segment 123): “从未被花费” describes past history, which also applies to unspent outputs that may yet move. “Never spent” describes how lost coins continue to look in the data as they age without being spent.  
  Proposed fix: 丢失的币仍计入统计，看起来就像币龄很高、永远不会被花费的币；我们无法把它们区分出来。
- **F29** (critical, segment 167): In “花费的价值 ÷ 该价值”, “该价值” points back to the amount spent, which would divide the numerator by itself. The denominator is the starting stock’s value within the age band.  
  Proposed fix: 按币龄段计算现有存量的季度花费速度：4 × 该季度内从期初已有输出中花费的比特币金额 ÷ 该币龄段期初全部输出所含的比特币总金额。
- **F30** (major, segment 167): “352,633 BTC 已花费的币” does not clearly distinguish the amount in BTC from the outputs that carried it. “冻结的输出” then uses the transaction-output term for the frozen computational result.  
  Proposed fix: 版本 2.1：冻结的加载程序从未扣除 2009 年发生的花费，因此，从 2010 年起，每个已公布的存量仍计入了已花费输出所含的 352,633 BTC，因而超过了计划发行量；扣除这部分金额后，加载程序修正版配套结果为 H1 0.542（0.389–0.955）、H2 0.815（0.673–0.986）、H3(a) +0.128（0.052–0.213），各项检验的判定均未改变；冻结版的运行结果按发布时的原样保留。
- **F31** (critical, segment 167): “95% 季度区块自助法 0.39–0.96” attaches 95% to the bootstrap method rather than identifying 0.39–0.96 as the 95% interval it produced.  
  Proposed fix: H1 占比 0.54（按季度分块进行自助抽样得到的 95% 区间为 0.39–0.96；门槛为下限 ≥ 0.5）
- **F32** (critical, segment 167): “与其他大小中较大者的差距” names the larger coin-size class instead of whichever other class has the higher residual.  
  Proposed fix: 低于 0.01 BTC 的输出为 +0.18，比另外两类中较高的残差高 +0.22（+0.14 至 +0.33）
- **F33** (major, segment 169): “好坏参半” implies a division into good and bad results, potentially in equal parts. The English “Mixed” labels one narrowly supported result and two unresolved results, not good and bad outcomes.  
  Proposed fix: 结果不一：
- **F34** (critical, segment 169): “使用保留数据的确认” can mean confirmation with data that were kept or archived. “Held-out” means data set aside from exploration, a distinction that limits the status of this check.  
  Proposed fix: 类别：对先前已探索数据的预先设定检查，并非使用未参与探索的留出数据进行确认。
- **F35** (critical, segment 178): “另外两个大小类别中较大者” makes the gap a comparison with the largest coin-size class. The test definition in segment 193 identifies the comparator as the higher of the two other classes’ residuals.  
  Proposed fix: 比另外两个大小类别中较高的残差高 +0.22（+0.14 至 +0.33）。
- **F36** (critical, segment 182): “把输出的日期定在……区段的起点……使……从 0.74……变为 0.54” makes the proxy appear to cause the drop. The English “instead of” construction is easy to read in that direction, but the correction record explicitly assigns 0.74 to the proxy and 0.54 to the exact quarter-start data. “币龄变老的占比” also fails to name the decline of which this is a share.  
  Proposed fix: 用输出所在的 1,000 个区块区段的起点近似其创建时间时，币龄增长解释的降幅占比为 0.74（得到支持）；改用精确的季度起点数据后，该占比降至 0.54（尚无定论）：
- **F37** (major, segment 204): “冻结的输出把暴露期截至12月6日” makes the date appear to be a property of an output rather than the cutoff used to compute the frozen run’s results.  
  Proposed fix: 冻结版的运行结果按截至12月6日的暴露期计算，得出的数字为 0.66、0.63、0.92 和 +0.04；
- **F38** (major, segment 210): In “借用下一个更年轻币龄段的风险率（主要基期中为 8+ 年）”, the parenthesis can identify the supposedly younger donor band as 8+ years. The 8+ band is the low-stock band that borrows the rate.  
  Proposed fix: 在基期存量中占比不足 0.5% 的币龄段，采用紧邻的较低币龄段的风险率；在主要基期中，需要借用风险率的是 8+ 年币龄段。
- **F39** (major, segment 216): “发现 11：季度起点归属” does not say what is being assigned to what. The review finding concerns which outputs belong in the starting stock.  
  Proposed fix: （17 项审查发现；第 11 项涉及哪些输出应计入季度期初存量）
- **F40** (major, segment 217): “另一项针对修正后数据、扫描代码和重新运行的独立红队检查” makes the scope apply only to the red-team check rather than to both checks, and “独立” can imply an independence claim beyond “separate”.  
  Proposed fix: 针对修正后的数据、扫描代码和重新运行情况开展了两项检查：一项是外部 AI 方法审查，另一项是另行开展的红队检查。两项检查均发现
- **F41** (major, segment 217): “352,633 BTC（2,887 个输出）已花费的币” blurs the distinction between the amount and the number of spent outputs. The following “冻结的输出” refers to the computational result, not to those transaction outputs.  
  Proposed fix: 因此，从 2010 年起，每个已公布的存量仍计入了 2,887 个已花费输出所含的 352,633 BTC，因而超过了计划发行量。冻结版的运行结果保持不变；加载程序修正版的配套数据和运行结果与之并列公布：
- **F42** (critical, segment 217): “没有任何结论改变” broadens “no verdict changed” from the formal test determinations to all conclusions.  
  Proposed fix: 各项检验的判定均未改变。
- **F43** (major, segment 219): “概率如何随币龄下降” can make “下降” describe the coin’s age. The English says the probability of spending falls as the coin gets older.  
  Proposed fix: 估计了币被花费的概率如何随币龄增长而下降。
- **F44** (major, segment 219): “符合条件的季度起点输出” can be read as outputs created at the quarter start. The eligible set is outputs already in existence at that point.  
  Proposed fix: 在我们读过的研究中，没有一项运用基于参照的币龄标准化，来分析每个季度开始时已存在且符合条件的输出的流通速度为何长期下降；
- **F45** (major, segment 234): “仅在更窄的形式下” does not communicate the outside review’s publication verdict: publishable only with claims of narrower scope.  
  Proposed fix: 已完成（2026年12月13日）：“仅可按范围更窄的版本发表”，17 项审查发现；回应已公布
- **F46** (major, segment 237): “独立的红队检查” can attribute formal independence to the check. The English says it was conducted separately and specifies that the Claude agent had not participated in the study.  
  Proposed fix: 一项外部 AI 审查（OpenAI）和一项另行开展的红队检查（由未参与本研究的 Claude 代理进行）
- **F47** (major, segment 243): The single “输出” in “单个输出” is a transaction output. The later “修正后的输出”, “其输出” and “首次运行总量和输出” are computational results. Using the same bare term obscures what is and is not published.  
  Proposed fix: 、修正后的运行结果、加载程序修正版配套数据（已扣除 2009 年的花费；版本 2.1）及其运行结果、原样保留的首次运行总量和运行结果，以及每张图表所依据的年度序列。
- **F48** (critical, segment 263): “币龄变老占比” can be read as the share of coins that aged. The figures are the share of the slowdown attributed to ageing.  
  Proposed fix: 币龄增长解释的降幅占比：0.74，得到支持 -&gt; 0.54，尚无定论；
- **F49** (critical, segment 270): “使用保留数据的确认” does not distinguish data deliberately left out of the exploratory analysis from data merely kept on record. This sentence documents that precise limitation.  
  Proposed fix: 结果现在标注为对先前已探索数据的预先设定检查，而非使用未参与探索的留出数据进行确认；
- **F50** (major, segment 278): “一项方法审查和一项针对……的红队检查” makes the listed review scope attach only to the red-team check. Both checks covered the corrected data, scan code and rerun.  
  Proposed fix: 针对修正后的数据、扫描代码和重新运行情况开展的两项检查（一项方法审查和一项红队检查）均发现
- **F51** (major, segment 278): “352,633 BTC 已花费的币” leaves the amount and the spent outputs poorly distinguished, and “冻结的输出” then refers to an analysis result, not a transaction output.  
  Proposed fix: 因此，从 2010 年起，每个已公布的存量仍计入了已花费输出所含的 352,633 BTC，因而超过了计划发行量。冻结版的运行结果保持不变，加载程序修正版的配套结果与之并列公布
- **F52** (critical, segment 278): “没有任何结论改变” and “保留冻结的结论” replace the narrower formal test verdicts with conclusions in general.  
  Proposed fix: 将“没有任何结论改变”改为“各项检验的判定均未改变”，将“保留冻结的结论”改为“保留按冻结规则作出的判定”。
- **F53** (critical, segment 279): “没有任何结论改变” makes a broader claim than “No verdict changed”. This entry explicitly changes how the strength of the H3 result is described without changing its formal status.  
  Proposed fix: 否。各项检验的判定均未改变。
- **F54** (critical, segment 283): “没有任何数字、检验或结论改变” broadens the last part of the statement. The English says no formal verdict changed, not that no conclusion of any kind changed.  
  Proposed fix: 否。数字、检验和各项检验的判定均未改变。

## Could not verify

- The plotted marks and any numerical table cells or citation text not included in the numbered segments could not be checked; only the supplied captions, labels and surrounding text were available.
