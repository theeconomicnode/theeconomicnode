# Translation review: /zh/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4cd6de5459f8246b2b2ad9c329e8f5bb0679861efc455c86f3e7fd16deec1c4d`; 6577 tokens in, 4004 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify when batching occurs, keep the effect of composition on averages direction-neutral, avoid overstating what transaction shape and wallet behavior establish, and make the limitations heading unambiguous.

## Findings

- **F1** (major, segment 12): “一项同时向许多客户付款的服务” reads as a type of service offering. The English describes what a service provider can do when it pays many customers at once.  
  Proposed fix: 服务商一次向许多客户付款时（例如处理提现时），可以把几十个或几百个输出放进同一笔交易，以节省手续费。
- **F2** (major, segment 16): “构成变化会推动平均值” can suggest that composition pushes averages upward. The English says composition changes averages without specifying a direction.  
  Proposed fix: 为什么重要：构成变化会改变平均值
- **F3** (major, segment 26): “缩小每组交易的构成范围” adds a claim about the composition of every group. “Shape narrows the mix” says that using shape narrows the mix under consideration, not that every group has a narrower mix.  
  Proposed fix: 按形态划分可以缩小所考察的交易类型范围，但不能据此确定交易的目的。
- **F4** (critical, segment 29): “现代钱包会刻意使其失效” says modern wallets make the rules fail. “Work to defeat them” describes an effort, not its successful outcome.  
  Proposed fix: 现代钱包会设法让这些规则失效
- **F5** (major, segment 34): The section title “它没有表明什么” can read as a statement that the study showed nothing. The English names the limits of what the study shows.  
  Proposed fix: “本研究未说明的内容”

## Could not verify

- The table body and Python script referred to in the text were not included, so their translation could not be checked.
