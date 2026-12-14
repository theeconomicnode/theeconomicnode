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
