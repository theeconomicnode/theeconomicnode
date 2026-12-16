# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `865edb5cebc83b06fefa049261bc6356020f0525710bfec5b019c7bea1dea56b`; 6539 tokens in, 3761 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear that the record starts with Bitcoin’s first-ever block, distinguish what the node knows from what a transaction does, and preserve the distinctions between outputs and payments, coin age and ownership, and data limitations and shortcomings of the research.

## Findings

- **F1** (critical, segment 9): “自 2009 年第一个区块以来” can read as starting with the first block of 2009. The English identifies 2009 as the year of Bitcoin’s first-ever block and says the full node downloads every block from that point.  
  Proposed fix: 全节点从比特币在 2009 年产生的首个区块开始，下载每个区块，并按照协议规则校验其中的每一笔交易。
- **F2** (major, segment 10): After “它知道” in segment 9, “它花费了……它创建了……” can make the node sound like the actor. The transaction spends and creates the outputs; the node knows which outputs they are and their exact amounts. “并附有” can also suggest that both sets of amounts are attached to the transaction itself.  
  Proposed fix: 该交易花费了哪些较早的输出（即该交易的输入）、创建了哪些新输出，以及这些输出各自以 satoshi 计的精确金额；
- **F3** (major, segment 14): “每枚币的币龄和大小” leaves “大小” open to being read as data size, the sense used for transaction size in segment 13. Here it means the amount of bitcoin in each unspent output.  
  Proposed fix: 以及每枚未花费币的币龄和金额
- **F4** (major, segment 20): “一个输出不是一次支付” reads as a categorical statement that an output cannot be a payment. The point is that an output and a payment are not equivalent: some outputs do not pay anyone. The bare “合并” also leaves unclear what is being consolidated, especially immediately after the description of payment batching.  
  Proposed fix: <b>支付。</b>输出不等同于支付。找零、将多笔支付放在同一笔交易中处理、归并未花费输出以及在自己的钱包之间转账，都会产生不付给任何人的输出（<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [当一笔交易不是一次支付]）。
- **F5** (major, segment 22): In “一枚币可以在自己的钱包之间移动,” “自己的” grammatically points to the coin. The example depends on both wallets belonging to the same holder: the coin’s age can reset without a sale.  
  Proposed fix: 某人持有比特币多长时间则是另一回事：持有者可以在自己的钱包之间转移一枚币，即使没有任何人卖出，这枚币的币龄也会归零。
- **F6** (major, segment 31): “本研究未能说明的事项” suggests things the study failed to explain. “What it doesn’t show” identifies what the evidence cannot establish, consistent with the preceding distinction between limits of the data and lack of effort.  
  Proposed fix: 每项研究的“本研究无法说明什么”一节，都会列出与其结果相关的局限。

## Could not verify

- In segment 35, the English does not specify whether “the machine it runs on” refers to the machine running the full node or the one running the data extraction.
