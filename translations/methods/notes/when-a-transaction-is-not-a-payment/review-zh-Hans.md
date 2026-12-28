# Translation review: /zh/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `6b591ebd2e2ba4ce812ee2010c46bc53672c71a9974aebdb47b674e922961acc`; 6579 tokens in, 4195 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between recorded amounts and spendable outputs, make clear what grouping by transaction shape does, and state the methodological limitations without implying more than the English does.

## Findings

- **F1** (major, segment 9): “一笔被锁定在某个花费条件……之下的比特币” drops the explicit term “金额” from the definition of an output and makes it sound as though the output is the bitcoin itself rather than an amount subject to a spending condition.  
  Proposed fix: 每个输出都是一笔受特定花费条件约束的比特币金额，通常需要相应的密钥才能花费。
- **F2** (major, segment 11): “一枚100,000 sats的币” makes “coin” sound like a denominated coin or one whole bitcoin. Here it means a spendable output worth 100,000 sats.  
  Proposed fix: 要用一笔金额为100,000 sats的可花费输出支付30,000 sats，钱包会创建两个输出：30,000给收款人，剩余部分扣除手续费后转回自己的钱包。
- **F3** (major, segment 13): “许多小额币” can be read as small-denomination coins or low-value cryptocurrencies. The objects being consolidated are small bitcoin outputs held by the wallet.  
  Proposed fix: <b>合并。</b>持有许多小额可花费输出的钱包可以把它们合并成一个较大金额的输出，通常在手续费较低时进行。许多输入，一个输出，没有支付。
- **F4** (major, segment 26): “缩小所考察的交易类型范围” says that grouping by shape restricts which types of transactions are examined. The English says that it narrows the mix within a group, without identifying the purpose of any transaction.  
  Proposed fix: 按形态分组可以缩小每组所含交易的范围，但不能据此确定某笔交易的用途。
- **F5** (critical, segment 29): “这本身就会引入一种趋势” does not make clear that this trend would be introduced into the measures only if the heuristics were used. It can be read as saying that changing error rates introduce a trend even in the measures that do not use those rules.  
  Proposed fix: 第一，它们只是猜测：现代钱包会设法让这些规则失效，而且随着钱包软件的变化，这些规则的错误率也会随时间改变。如果在指标中采用这些规则，就会额外引入一种趋势。
- **F6** (major, segment 34): “本研究未说明的内容” reads as material the authors did not explain, rather than what the study's evidence does not show. This obscures the function of the section as a statement of limitations.  
  Proposed fix: 每项研究的“本研究不能说明什么”一节都会说明链上无法观察到哪些内容，并在相关情况下指出找零和链下支付也无法从链上识别。

## Could not verify

- The table's data rows and the Python script body were not supplied, so those portions of the page could not be compared.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 4, 5, 6, 8, 9, 17, 19, 27, 31, 39, 42, 43, 49, 50, 53, 58] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation generally preserves the distinction between transactions and payments, but it adds a refund implication, weakens the wording of a measurement limitation, and turns a conditional methodological consequence into an unqualified statement.

- **F7** (major, segment 2): “把钱退回给发送者” suggests a refund or reversal. The English describes money going back to the sender as part of the same transaction.  
  Proposed fix: 把钱转回发送者自己
- **F8** (major, segment 2): “你自己的币” leaves “币” unexplained in the standalone description. A general reader may take it to mean currency rather than separate pieces of bitcoin.  
  Proposed fix: 或只是转移你自己的币（每枚币都是一份独立的比特币）。
- **F9** (major, segment 6): “未经拆分” adds a claim about the bitcoin’s history. “In one piece” describes how the $100 worth of bitcoin is held at the start of the example, not whether it was previously split.  
  Proposed fix: <b>例如：</b>你持有一份价值 100 美元的比特币，并向一家商店支付 30 美元。
- **F10** (major, segment 9): “继承了这一差距” can read as a numerical gap. The English says that every measure built from the record shares the record’s limitation: it does not directly identify payments or people.  
  Proposed fix: 基于这份记录构建的每项指标都受同一局限约束：记录中列出的是输出和交易，并不直接表明哪些是支付、涉及哪些人。因此，在别人可能说“支付”或“人”的地方，我们的研究使用“输出”和“交易”。
- **F11** (major, segment 17): “闪电网络（Lightning）” gives the Chinese and English names but does not explain the term for a reader encountering it here for the first time.  
  Proposed fix: 还有一些支付根本不在链上：通过闪电网络（Lightning，一种比特币链下支付网络）或在托管账户内部完成的支付，在链上只能通过为这些支付提供资金或进行结算的交易间接看到。
- **F12** (major, segment 19): “这些模式的组合并不是恒定的” can suggest that the set of patterns changes. The English is about changes in their relative shares.  
  Proposed fix: 这些模式各自所占的比例并不固定。
- **F13** (major, segment 19): “创币（coinbase）交易” can make the eligibility rule sound as if it excludes only transactions that create new bitcoin. The rule excludes outputs in the special transaction used to claim the block reward.  
  Proposed fix: 也不属于 coinbase 交易（即区块中用于领取区块补贴和手续费的交易）
- **F14** (critical, segment 31): “这本身就会引入一种趋势” presents the trend as a consequence without stating the condition. The English says that the changing error rates would introduce a trend if the measures used those rules.  
  Proposed fix: 而且这些规则的错误率会随着钱包软件的变化而变化。如果采用这些规则，错误率的变化本身就会给指标引入额外的趋势。
- **F15** (major, segment 31): “按金额是否为整额来挑选支付” can suggest choosing among known payments. The rule being rejected uses roundness to decide which output to classify as the payment.  
  Proposed fix: 就不能用金额是否为整额来判定哪笔输出对应支付；否则规则本身就会决定结果。
- **F16** (major, segment 31): In “数据无法把它分离出来”, “它” can refer to the immediately preceding share. The limitation concerns separating change from other outputs.  
  Proposed fix: 而仅凭这些数据无法把找零与其他输出区分开来。
- **F17** (major, segment 58): The citation replaces “Why isn&#x27;t every Bitcoin transaction a payment?” with the Chinese title. A citation to a The Economic Node page must retain the exact English title and add the translation in square brackets.  
  Proposed fix: The Economic Node (2026). Why isn&#x27;t every Bitcoin transaction a payment? [为什么并非每笔比特币交易都是支付？]. 方法说明. https://theeconomicnode.com/methods/notes/when-a-transaction-is-not-a-payment/
