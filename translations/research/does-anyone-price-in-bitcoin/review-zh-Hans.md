# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9d0562a1e3c75fd868c62790722c1fdb87d9e91d9594438cc17119eb75cd7236`; 35997 tokens in, 9062 out; about $0.08.

## Verdict

Only after the fixes below. The headline should describe a decline in frequency, not imply a decline in the absolute number of outputs. The translation also needs to distinguish the last step toward the dollar lead from the last observed change, and to make clear that the study did not observe shop prices rather than ruling out that any measured amount was a price.

## Findings

- **F1** (critical, segment 7): “这些比特币整额已经变得少得多” can mean that the absolute number fell. “Have become much rarer” refers to how often those amounts occur.  
  Proposed fix: 主要是因为按这些比特币单位计为整额的情况已少见得多。
- **F2** (major, segment 28): “154.5 百万个” uses an English-style multiplier construction that makes the sample size unnecessarily hard to read in Chinese.  
  Proposed fix: 2025 日历年；简单交易中的输出共 154,500,000 个。
- **F3** (critical, segment 30): “从 2024 年到 2025 年的最后一次变化” reads as the last observed change. “The last step” is the step that brought dollars into the lead, not a claim that the figures did not change after 2025.  
  Proposed fix: 从 2024 年到 2025 年，美元取得领先的最后一步来自两项占比的变化：美元整额占比上升 2.3 个百分点，比特币整额占比下降 0.7 个百分点。
- **F4** (major, segment 34): “一笔输入为恰好 50 美元的支付” can be read as describing a transaction input. The example is about someone entering a payment amount in dollars before the study values the output at the daily close.  
  Proposed fix: 比特币价格在一天内波动时，即使付款人输入的支付金额恰好是 50 美元，按当天收盘价折算后的输出金额也可能落在我们的 ±1% 区间之外，因而未被计入。
- **F5** (major, segment 52): “以美元输入的付款” blurs the distinction between the currency used to enter the amount and the currency of the payment. It also uses “付款” instead of the fixed term “支付”.  
  Proposed fix: 价格波动越大，蓝色柱子越短，部分原因是日内价格波动越大，输入金额时以美元为单位的支付就越容易漏计。
- **F6** (critical, segment 62): “而不是 50 美元的价格” can read as a categorical exclusion. The English presents buying bitcoin and using a wallet with dollar entry as possible explanations, not as grounds for ruling out a $50 price.  
  Proposed fix: 一个 50 美元的整额未必反映 50 美元的定价：它也可能来自一笔价值 50 美元的比特币买入操作，或来自支持以美元输入金额的钱包。
- **F7** (critical, segment 76): “2024–25 年的最后一次变动” implies that the gap did not change after that period. The English is referring to the final step in the shift to a dollar lead.  
  Proposed fix: 美元在 2024–25 年间转为领先，这最后一步来自两项占比的变化。
- **F8** (critical, segment 82): “这不是任何商店的要价” can be read as saying that none of the observed amounts was a shop price. The limitation is that the study shows how amounts appear on-chain, not what shops charge.  
  Proposed fix: 我们能展示的是金额在链上如何记录，而不是任何商店的实际要价；本研究也不说明比特币作为投资的任何问题。
- **F9** (major, segment 95): “更新的区块数据” can mean updated data for the original blocks. The weekly comparison uses newer blocks, while the published run stays fixed.  
  Proposed fix: 每周都有一项检查，将这些数字与较新区块的数据作比较，并将本研究标记为待重新评估。
- **F10** (major, segment 119): “与 10,000 sats 的比较” names the amount itself as the comparator. The claim is limited to the comparison against the share of outputs whose amounts are exact multiples of 10,000 sats.  
  Proposed fix: 美元领先的结论仅适用于将美元整额占比与恰为 10,000 sats 整数倍的输出占比进行比较时；每处都并列给出按 1,000 sats 判据得出的结果。
- **F11** (major, segment 256): “每年 60.0 百万个” makes the annual cap hard to parse in Chinese. The cap is 60 million outputs per year, prorated for 2026.  
  Proposed fix: （每年 60,000,000 个，2026 年按 343 天折算）
- **F12** (major, segment 264): “约 1.28 十亿个” makes the cited study’s sample size hard to parse. The approximation applies to the number of non-zero outputs through block 613,999.  
  Proposed fix: 它统计了截至区块 613,999 的约 1,280,000,000 个非零输出的小数精度。

## Could not verify

- The supplied segments do not include the rendered charts, downloadable CSVs, or linked research materials, so their contents were not checked.
