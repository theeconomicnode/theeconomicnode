# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `16259feaee2f07275d4239c3f1e765f55332cc6b1f77327b24e50850814cb97b`; 6433 tokens in, 5611 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes the stated limits on timestamp precision, narrows the scope of evidence labelling and the data-release disclosure, and leaves some numerical references unclear.

## Findings

- **F1** (major, segment 11): “脚本类型” translates the fixed technical term “script”, which must remain in English. “比特币的数额” also departs from the glossary’s “金额” in the distinction between data carriers and outputs carrying value.  
  Proposed fix: 每个输出所带的花费条件属于哪种类型（即其 script 类型），由此可知哪些输出承载的是数据，而非一定金额的比特币；
- **F2** (major, segment 14): The linked citation gives only “大额比特币流动更快，但差距已经缩小”. Citations of the project’s own pages must retain the English title and give the translation in square brackets.  
  Proposed fix: 研究 #9，<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [大额比特币流动更快，但差距已经缩小]，正是这样做的。
- **F3** (critical, segment 14): In “它先核对……；在区块 979,414，它达到……99.9996%”, the first “它” refers to the study, but the second must refer to the rebuilt stock. The translation leaves the numerator of the reported percentage unclear.  
  Proposed fix: 在运行任何检验之前，该研究先核对重建的存量是否与协议发行的比特币相符；在区块高度 979,414，重建的存量相当于协议已发行比特币的 99.9996%。
- **F4** (critical, segment 16): “前十一个区块的中位数” does not identify the timestamps as the values whose median is taken, and “不超过网络时间两个小时以上” obscures the inclusive two-hour upper bound relative to network time.  
  Proposed fix: （晚于前十一个区块的时间戳的中位数，且最多比网络时间早两个小时）
- **F5** (critical, segment 16): “日内规律” specifically means patterns within a day. The English says daily patterns are generally usable; it does not specifically endorse analysis of within-day timing.  
  Proposed fix: 按日观察到的规律通常可用，但时间戳的精度不足以支持关于确切时刻的论断。
- **F6** (major, segment 17): In “看到它们（它的内存池）”, the parenthetical no longer clearly identifies the mempool as the node’s set of transactions waiting for confirmation.  
  Proposed fix: <b>未确认交易。</b>节点只能在交易留在其内存池中等待确认时看到这些交易，而且不保存这些交易的历史记录。过去的排队情况，以及被替换或从未确认的手续费出价，都不在区块链中。
- **F7** (major, segment 20): “批量” on its own means a batch or bulk quantity; it does not name the practice of batching payments into a transaction.  
  Proposed fix: 找零、将多笔支付放在同一笔交易中处理、合并以及在自己的钱包之间转账，都会产生不付给任何人的输出
- **F8** (major, segment 20): The cross-reference gives only “当一笔交易不是一次支付”, omitting the English title of the project’s own note.  
  Proposed fix: （<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [当一笔交易不是一次支付]）
- **F9** (major, segment 21): “很可能由同一方控制” narrows the heuristic to control by a single party. The English speaks of coins likely to be controlled together without specifying a single party.  
  Proposed fix: 经验法则可以把很可能处于同一控制权之下的币归为一组
- **F10** (critical, segment 25): “以美元计是否为整数” replaces roundness in dollars with a whole-dollar test. Being a whole number of dollars does not in itself make an amount round.  
  Proposed fix: 为了判断一个金额按美元计是否为整额
- **F11** (major, segment 25): The linked citation gives only “有人用比特币定价吗？”, omitting the English title of the project’s own study.  
  Proposed fix: 研究 #1，<a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [有人用比特币定价吗？]，用外部来源的每日收盘价为每个输出估值。
- **F12** (critical, segment 26): “每项重要结论” restricts evidence labelling to important conclusions. The English applies the rule to every material claim, whether or not it is a conclusion.  
  Proposed fix: 我们的研究会为每项重要论断标注其依据：<b>节点数据</b>、<b>代理指标</b>或<b>外部数据集</b>（<a href="/methods/">我们的方法如何运作</a>）。
- **F13** (major, segment 28): “托管账户（例如交易所）” makes an exchange itself an example of an account. The example is a custodial account held at an exchange.  
  Proposed fix: <b>链下支付。</b>通过闪电网络或在托管账户（例如交易所账户）内进行的支付，只能通过为这些支付提供资金或进行结算的交易看到。
- **F14** (major, segment 32): “我们从节点发布的内容” makes the node sound like the publication channel rather than the source of the content.  
  Proposed fix: 我们发布哪些来自节点的内容
- **F15** (critical, segment 33): “不含单笔金额” can be read as excluding only individual transaction amounts. The English excludes all individual amounts, including individual output amounts.  
  Proposed fix: 其中不含地址、交易标识符，也不含任何未经汇总的金额。
- **F16** (critical, segment 33): “按每个 UTC 日、交易形态和美元大小类别各占一行” can be read as one row per category on each separate dimension. The English means one row per combination of all three, with the size class based on the dollar amount.  
  Proposed fix: 例如，研究 #1 的每日表格中，UTC 日期、交易形态和美元金额档的每一种组合各占一行，其 <a href="/data/does-anyone-price-in-bitcoin/v1/README.md">README</a> 说明了每一列。
- **F17** (major, segment 35): “它所运行的机器” can read as the machine that something operates, rather than the host machine on which the relevant software runs. The disclosure is about the host machine.  
  Proposed fix: 本说明不详细介绍我们的数据提取过程，也完全不介绍相关软件运行所在的机器。

## Could not verify

- Segment 25 does not specify the study’s criterion for a dollar amount to count as round; no threshold can be inferred from this excerpt.
- In segment 35, the English does not unambiguously identify whether “it runs on” refers to the full node or the data-extraction software.
