# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `2c26c94223ed97bc8f74f96c0a78f95ec952e65eea2cd44baf809b0cf3ceb34b`; 35644 tokens in, 8462 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish transaction outputs from newly issued coins, make clear that the cited percentages refer to transfer value rather than transaction counts, and correct the wording of two revision-log entries.

## Findings

- **F1** (major, segment 60): “交易创建的币” can read as newly minted coins. The sentence is about transaction outputs, including change, not bitcoin issuance.  
  Proposed fix: 我们统计的是交易生成的输出，其中包括找零输出。
- **F2** (major, segment 262): “统计有多少金额” can be read as totaling monetary value. The English says the prior work did not count how many outputs met each rounding criterion.  
  Proposed fix: 在我们读过的研究中，没有一项覆盖比特币的整个历史，并在同一批链上输出中按金额档并列统计按美元计为整额的输出数量和按比特币计为整额的输出数量。
- **F3** (critical, segment 265): “比特币不能充当记账单位” can imply that bitcoin is incapable of serving as a unit of account. The English attributes to Yermack a judgment, based on observed prices, that it fails to serve that role.  
  Proposed fix: 根据价格数据，认为比特币未能发挥记账单位的作用
- **F4** (critical, segment 265): “约 90% 的链上交易量” and “约 75% 的真实交易量” can be read as percentages of transaction counts. The English refers to the value transferred, with the second percentage taken over economically meaningful volume.  
  Proposed fix: 发现，约 90% 的链上转账金额与具有经济意义的交易无关；在具有经济意义的转账金额中，约 75% 与交易所或类似中介有关。
- **F5** (major, segment 265): “从交易所提取的固定美元金额” reads as a withdrawal of US dollars. The example is a bitcoin withdrawal whose amount is specified in dollars.  
  Proposed fix: 一笔按美元计为整额的链上小额金额，可能对应的是按指定美元金额从交易所提取的比特币，而不是一个价格。
- **F6** (major, segment 337): “稳定币整美元金额” suggests whole-dollar amounts. The English describes the removed paper as being about round-dollar amounts, which is not the same as all whole-dollar amounts.  
  Proposed fix: 关于稳定币金额中美元整额现象的论文
- **F7** (major, segment 341): “该说明现改为将在以后的版本中加入” blurs the distinction between the note already on the page and the retrospective statement that is still pending.  
  Proposed fix: 1.1 版只增加了文献，因此效应大小说明现已改为注明：事后说明将在以后的版本中补充。

## Could not verify

- The supplied segments do not establish whether internal link labels reproduce official page titles or are descriptive link text.
