# Translation review: /zh/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2d93d241a579091747db26e1c458b3a29f4cf66d4bab7527cfd75713a50008cf`; 18691 tokens in, 10926 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to distinguish individual pieces of bitcoin from balances and on-chain movements from payments. It also needs to restore explicit units, clarify the test criteria and sample split, and make the chart text understandable on its own.

## Findings

- **F1** (major, segment 1): “较大的比特币币” is not intelligible as a standalone title: the doubled noun does not convey that size is the amount in an individual piece of bitcoin.  
  Proposed fix: 标准调查示例：比特币中金额较大的币与多密钥锁
- **F2** (major, segment 2): “比特币币如何按大小被锁定” makes the description sound as if coins are locked according to a size rule. The client asks what kinds of locks are used on coins of different amounts.  
  Proposed fix: 标准调查报告示例：客户想知道，比特币中不同金额的币所用的锁有何不同。证据来自我们已发表的一项公共区块链研究。
- **F3** (major, segment 5): “较大的比特币币” obscures what is being compared in the page heading. The question is about the amount in each separate piece of bitcoin, not about larger units of currency.  
  Proposed fix: 比特币中，金额较大的币（单独记录的一份比特币）是否更常显示出多密钥锁？
- **F4** (major, segment 6): At its first use, “被花费” has no gloss distinguishing an on-chain movement from a payment. That distinction determines what the report measures.  
  Proposed fix: 这份客户报告示例说明，币的金额与它在花费时（即在区块链上被移动，不一定是支付）显示的锁有何关系，以及这种关系如何随时间变化。
- **F5** (critical, segment 7): “不是批准的印章” translates the idiom literally and obscures the disclosure that the research is not an endorsement.  
  Proposed fix: 这是一项研究，不构成背书。
- **F6** (major, segment 8): “衡量的是币被花费时的情况” makes unspecified circumstances the object of measurement. The English identifies the coins themselves as the units observed when spent.  
  Proposed fix: 因此，本报告以花费时的币为衡量对象，并不衡量个人或机构如何保护自己持有的比特币。
- **F7** (major, segment 9): “查看调查规模” can be read as a link to the size of the research sample rather than to the available commissioned-investigation tiers.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">阅读原始研究</a> · <a href="/work-with-us/#sizes">查看委托调查档次</a>
- **F8** (major, segment 10): “一位示意客户” does not clearly identify the client as one created for the sample report.  
  Proposed fix: The Economic Node 为本示例中的虚构客户编写 · 报告日期 2026年12月24日
- **F9** (critical, segment 13): “10.6 个点” does not explicitly preserve the percentage-point unit. “币类型” also suggests a category of coin rather than a recording format, and “这不是对其使用下降的实测” obscures the distinction between the measured gap and actual use.  
  Proposed fix: <strong>2. 最近一个时期的差距缩小了。</strong>差距从 2020–22 年的 19.6 个百分点降至 2023–25 年的 10.6 个百分点。较新的币记录格式可以使部分多密钥锁无法从记录中识别，因此，实测到的是差距缩小，而不是多密钥锁的使用减少。
- **F10** (major, segment 14): “按比特币大小看” does not identify the grouping variable. The contrast is between the amount in each coin measured in bitcoin and the value of that same coin measured in dollars.  
  Proposed fix: 按币所含的比特币数额分组时，超过 1 比特币的各组，占比没有明显进一步上升。
- **F11** (major, segment 15): “单枚币花费中” can read as spending or cost per coin. The denominator is coins spent on their own, counted individually.  
  Proposed fix: 关键比较：在单独花费的币中，显示出多密钥锁的占比。极小额币指不足 0.01 比特币的币；中等金额的币指 0.1 至 1 比特币的币。
- **F12** (major, segment 20): “在比特币上” is a literal rendering that leaves a standalone chart title unclear about where the coins and locks were observed.  
  Proposed fix: 比特币区块链的记录显示：三个时期里，中等金额的币都比极小额币更常显示出列有多个密钥的锁
- **F13** (major, segment 22): “单独花费的比特币币” makes the standalone alt text unclear about whether it counts individual pieces, whole bitcoins, or payments. “币类型” also makes the limitation sound as though it concerns a kind of coin rather than how a coin is recorded.  
  Proposed fix: 条形图：比特币区块链上，单独花费的币中显示出多密钥锁的比例。一枚币是一份单独记录的比特币；花费指在区块链上移动，不一定是支付。极小额币（不足 0.01 比特币）：2017 至 2019 年为 5.0%，2020 至 2022 年为 4.1%，2023 至 2025 年为 0.5%。中等金额的币（0.1 至 1 比特币）在这三个时期分别为 21.0%、23.7% 和 11.1%。2023 至 2025 年，一种较新的币记录格式可能使部分锁无法从记录中识别。
- **F14** (major, segment 26): The standalone caption uses “比特币币” and “单独花费的币” without making the count or the meaning of spending clear to a cold reader. “币类型” again substitutes a coin category for a format.  
  Proposed fix: 比特币中，极小额币很少显示出列有多个密钥的锁。2017 至 2025 年，中等金额的币更常显示这类锁。2023–25 年，一种较新的币记录格式可能使部分锁无法从记录中识别。图中统计的是币的枚数，不是人数或财富；只计入截至 2025年12月17日在区块链上单独花费（即移动，不一定是支付）的币。
- **F15** (major, segment 29): “较大的比特币币” obscures the comparison in the client's question, and “密钥安排” does not clearly convey a key configuration.  
  Proposed fix: “比特币中，金额较大的币是否更常采用更复杂的密钥配置？这一情况如何随时间变化？”
- **F16** (major, segment 31): “单枚币花费中” can be read as a cost per coin, obscuring the population in the scoped question.  
  Proposed fix: 在单独花费的币中，显示出多密钥锁的比例如何因币的金额而异？这个比例又如何从一个时期变到下一个时期？
- **F17** (major, segment 33): “由我们自己已发表的研究解读” describes an interpretation of the blockchain rather than identifying the public records read by the study as the evidence.  
  Proposed fix: 我们已发表的研究（2026年12月22日）所读取的比特币公共区块链记录
- **F18** (major, segment 41): “按比特币大小” does not clearly say that the cutoffs refer to the quantity of bitcoin in each coin.  
  Proposed fix: 按每枚币所含的比特币数额分为六组（单位：比特币）：不足 0.01、0.01 至 0.1、0.1 至 1、1 至 10、10 至 100，以及 100 或以上
- **F19** (major, segment 46): “每一笔所显示的锁” can be read as the lock shown by each transaction or payment. The classification is of individual coins when spent on their own.  
  Proposed fix: <strong>扫描公共区块链，并对单独花费的币进行分类</strong>，依据是每枚币的金额、所属时期，以及它在花费时显示的锁。
- **F20** (major, segment 50): “中等大小的币” is used in a heading without naming Bitcoin, leaving the subject unanchored when the heading is read on its own.  
  Proposed fix: 比特币中，中等金额的币显示多密钥锁的比例更高
- **F21** (major, segment 51): “第一项检验……成立” makes the test itself sound valid or established. The result was that the prediction tested held in each period.  
  Proposed fix: 在这三个时期，研究第一项检验所考察的预期均成立。
- **F22** (major, segment 52): The standalone table title “单枚币花费中……按币的大小和时期” leaves readers to infer what is counted and can be read as spending per coin.  
  Proposed fix: 比特币中单独花费的币显示多密钥锁的比例，按币的金额和时期分列
- **F23** (major, segment 58): “更大的分组” could mean groups with more observations, rather than groups of coins containing more bitcoin. “数字分量很轻” also obscures the evidential limitation from the small count.  
  Proposed fix: 超过 1 比特币后，这一模式没有明显延续。1 至 10 比特币这一组的占比与中等金额组接近，再往上、币的金额更高的各组，占比总体较低。这些结果不能确立占比会随币的金额进一步稳定上升。100 比特币或以上这一组的花费次数很少，因此该组数值的参考价值有限。
- **F24** (critical, segment 60): “19.6 个点”和“10.6 个点” leave the percentage-point unit implicit. “币类型” also obscures why the measured shares are lower bounds: Taproot can change how a lock appears in the record.  
  Proposed fix: 中等金额的币与极小额币之间的占比差距，从 2020–22 年的 19.6 个百分点降至 2023–25 年的 10.6 个百分点，因为两组的占比都下降了。Taproot 是一种较新的币记录格式，可以使使用多密钥锁的花费在记录中看起来像使用单密钥锁的花费，因此 2023–25 年的占比是下限。不能把差距缩小解读为实测到多密钥锁的使用减少。
- **F25** (major, segment 63): “单枚币花费中” in the table title is unclear about the denominator, and the title does not name Bitcoin.  
  Proposed fix: 比特币中单独花费的币显示多密钥锁的比例，按每枚币当天的美元价值分列
- **F26** (critical, segment 72): “把至少 2 的比值设为最小的重要幅度” blurs the threshold. The study set 2 as the minimum ratio that would count as meaningful.  
  Proposed fix: 研究事先规定，比值至少达到 2 才算有实际意义。
- **F27** (critical, segment 73): “16.0 个点” does not explicitly identify the unit for the gaps and their intervals as percentage points.  
  Proposed fix: <strong>差距的区间（单位：百分点）。</strong>2017–19 年的差距为 16.0（95% 区间为 13.2 至 18.5），2020–22 年为 19.6（18.8 至 20.6），2023–25 年为 10.6（9.6 至 11.5）。
- **F28** (critical, segment 75): “最后这一数字 0.30” points readers toward the last number in the list, which is 0.79. The interval belongs to the 2020–22 ratio of 0.30 for the last size group.  
  Proposed fix: 在 2020–22 年，100 比特币或以上这一组的比值为 0.30，区间为 0.21 至 0.42。
- **F29** (critical, segment 76): “极小额币将达到 18.4%，中等大小的币为 15.9%” leaves the measured quantity unstated and does not clearly keep both percentages conditional. “每一笔” can suggest payments, and “−2.6 个点” does not give the explicit unit.  
  Proposed fix: 如果 2023–25 年每次显示为单密钥的 Taproot 花费实际上都隐藏了一个多密钥锁，那么极小额币组的占比就会达到 18.4%，中等金额组的占比则会达到 15.9%。两组占比之差为 −2.6 个百分点，区间为 −8.1 至 2.4 个百分点，其中包含两组没有差异的情形。
- **F30** (major, segment 78): “一枚币不等于一份持有” does not communicate the distinction between one coin and an owner's aggregate holdings.  
  Proposed fix: 一枚币不能代表某个所有者持有的比特币总量。
- **F31** (major, segment 80): “锁的书面模式” sounds like a written description of the lock rather than its structure as recorded on the blockchain.  
  Proposed fix: 我们读取的是币在花费时显示在区块链记录中的锁结构，而不是查明有多少个密钥实际参与了签名，或判断锁有多安全。
- **F32** (critical, segment 81): “全部比特币” drops “held,” obscuring the specific limitation that the measured shares do not describe all bitcoin holdings. The heading also uses “币” without naming Bitcoin.  
  Proposed fix: <strong>比特币中从未被花费的币。</strong>研究只统计被花费的币，因此这些占比并不是针对全部持有的比特币计算的。
- **F33** (major, segment 82): “多选一” does not make clear that the pattern requires one of several keys, and “Taproot 脚本” translates the fixed Bitcoin term “script.”  
  Proposed fix: 分类器把列有多把密钥但只需其中一把的模式计为多密钥，并漏掉了一种 Taproot script。
- **F34** (critical, segment 82): “100 比特币以上” can include exactly 100 bitcoin, whereas this segment's English says “above 100 bitcoin.”  
  Proposed fix: 金额超过 100 比特币的这一组花费次数很少，因此该组单项数值的参考价值有限。
- **F35** (critical, segment 82): “在其余的 100 份中的 99 份上” can mean 99 observations out of another 100 remaining after exploration. It is the remaining 99 out of each original 100. “验证性检验” also blurs the contrast between confirmation on that split and validation on a later period.  
  Proposed fix: 探索性分析使用每年样本中每 100 份取 1 份的数据。随后，确认性检验使用每 100 份中余下的 99 份。这是在同一时期内划分样本，并不是用较晚时期的数据进行验证（研究的证据类别 C）。
- **F36** (critical, segment 87): “没有任何……出现 50% 或更多的上升” reads like a reported result rather than a criterion fixed before the analysis. It also makes the size itself, rather than the measured share for a size group, the quantity that rises.  
  Proposed fix: <strong>分析前定下的检验标准。</strong>中等金额组的占比必须至少是极小额币组的两倍，且区间必须整体高于代表无差异的值。此外，金额超过 1 比特币的任何一组，其占比较中等金额组的增幅均须低于 50%。书面方案的时间戳记录日期为 2026年12月19日，早于分析运行。研究于 2026年12月22日发表。
- **F37** (major, segment 88): “冻结的扫描” and “用冻结的扫描” suggest a scan that stopped, rather than a scan performed with a fixed procedure. “统计花费” alone can also sound like totaling amounts spent.  
  Proposed fix: <strong>按已冻结的流程扫描。</strong>按已冻结的扫描流程，从公共区块链统计 2013年1月1日至 2025年12月17日的花费次数，并按币的金额分为六组、按时间分为四个时期。
- **F38** (critical, segment 89): “留出的其余 100 份中的 99 份” gives the held-out share the wrong reference population. The 99 are what remains of each original 100 after the one observation for exploration is removed.  
  Proposed fix: 每 100 份样本中取 1 份用于探索，余下的 99 份另行保留，用于检验。
- **F39** (critical, segment 94): “无法重新运行这些区间” obscures the reproducibility limitation: the intervals cannot be recalculated from the package alone because the per-day counts are unpublished.  
  Proposed fix: 扫描生成的每日计数未公开，因此仅凭数据包无法重新计算这些区间。有了代码和全节点，就可以根据区块链记录重新执行完整的扫描。
- **F40** (major, segment 98): “查看规模以及合作如何进行” leaves “规模” without a referent and does not identify the engagement as commissioned work.  
  Proposed fix: 不构成投资、法律、会计或安全方面的建议。<a href="/work-with-us/">查看委托调查档次及委托流程</a>。

## Could not verify

- Whether “above 100 bitcoin” in segment 82 is intended to name the same group as “100 bitcoin or more” in segments 41, 58 and 75. The proposed fix preserves the strict comparison as written in segment 82.
