# Translation review: /zh/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `10439eec41cf9cad06f77f18a59e4d81bacd3636a941e0dbddaf28b811f62fab`; 6536 tokens in, 5988 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish round amounts from integer amounts, preserve the population behind the reported percentages, and clarify what the measurement does and does not establish.

## Findings

- **F1** (major, segment 9): “商品或服务易手” suggests a transfer of ownership even for services. The English says the chain cannot tell whether goods were delivered or services were provided.  
  Proposed fix: 也不记录是否有商品交付或服务提供。
- **F2** (major, segment 24): “整美元输出” reads as outputs worth an exact whole number of dollars. “Round-dollar outputs” does not specify that exact whole-dollar criterion.  
  Proposed fix: 将“整美元输出”改为“折合美元后金额圆整的输出”。
- **F3** (critical, segment 25): “在所有美元规模下” can read as saying the stated percentages hold in every dollar amount band. The English reports one percentage per transaction shape, pooling all amount bands.  
  Proposed fix: 在同一张表的2025年数据中，把按美元金额划分的各档合在一起统计，简单交易中有4.5%的输出金额恰好是10,000 sats的整数倍，批量交易中为3.8%，合并交易中为2.7%。
- **F4** (major, segment 26): “形态能缩小构成的范围” leaves unclear what is narrowed. The point is that selecting by shape restricts the mix of transactions under analysis without identifying their purpose.  
  Proposed fix: 按交易形态筛选，可以把分析限定在结构相近的一组交易中，但不能确定交易的用途。
- **F5** (major, segment 28): “整数金额” turns the heuristic's distinction between round and non-round amounts into a test of whether the amount is an integer.  
  Proposed fix: 另一条被广泛描述的规则假定，金额圆整的输出是支付，金额不圆整的输出是找零（<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>）。
- **F6** (critical, segment 29): “在比特币上取整还是在美元上取整” describes an act of rounding rather than an observed property of the amount in each denomination. “是否为整数” again substitutes an integer test for roundness.  
  Proposed fix: 如果一项研究要考察金额是按比特币计时圆整，还是按美元计时圆整，就不能用金额是否圆整来判断哪个输出代表支付；否则，规则本身就会决定结果。
- **F7** (critical, segment 29): “推高美元份额，也可能推高比特币份额” makes the effect upward. “Shift” does not specify a direction. The shares are roundness measures, not shares of the currencies themselves.  
  Proposed fix: 因此，第1项研究计入所有输出，包括找零，并明确说明，找零可能改变按美元计时金额圆整的输出占比，也可能改变按比特币计时金额圆整的输出占比，而这些数据无法把找零输出与其他输出区分开来。
- **F8** (major, segment 30): “这个指标在2013年和2025年是相同的” can be read as saying the measured values were identical. The English says the same measure was used in both years.  
  Proposed fix: 作为回报，2013年和2025年采用的是同一统计口径，其中也没有暗含任何人的假设。
- **F9** (major, segment 35): “与以美元选定的金额相一致” reads as a match to particular amounts. The English says the observations are consistent with a possible behaviour: choosing amounts in dollars.  
  Proposed fix: 有关行为的解释（例如“与‘金额是按美元选定的’这一解释相符”）会明确标为解释，并与实际计数的内容分开。
- **F10** (major, segment 37): “美元规模类别” obscures what is grouped. The file bins outputs by their amounts expressed in dollars.  
  Proposed fix: 该文件按 UTC 日期、交易形态和输出的美元金额档统计输出数量。

## Could not verify

- The supplied segments do not define the exact criterion for a round-dollar output.
- The table's data rows and the script body were not supplied.
