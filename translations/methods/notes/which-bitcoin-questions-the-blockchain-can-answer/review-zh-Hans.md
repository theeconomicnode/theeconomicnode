# Translation review: /zh/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `ec3e3a510009739a3323ce64313f977ea40b9468746f329ba1123e0de6d1883a`; 8318 tokens in, 4796 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes the scope of the claims covered by the method and of the authors’ disclosure about whom they never link to on-chain activity. Two passages also obscure how the note explains and labels its limitations.

## Findings

- **F1** (major, segment 2): “任何有关链上数据的说法” means any claim about on-chain data. The English also covers claims that invoke on-chain data as evidence for something else, such as what people are doing.  
  Proposed fix: 以及如何用这套分类判断任何声称以链上数据为依据的说法。
- **F2** (major, segment 28): In “某个链上指标看起来能回答它们”, “它们” points to “有些局限”, making it sound as if the metric answers the limitations themselves. The point is that the metric appears to answer questions that those limitations put out of reach.  
  Proposed fix: 有些局限很容易被忽略，因为链上指标看似能回答受这些局限约束的问题。
- **F3** (critical, segment 29): “个人或私人公司” changes the scope of the prohibition. “个人” drops the qualifier “private”, while “私人公司” can be read as a privately owned company rather than a non-public company. The relevant distinction is public versus non-public company status, not state versus private ownership.  
  Proposed fix: 外部证据有时可以补充这一点。例如，一家公众公司自身披露的信息可以告诉我们它持有什么。但要把这类证据与特定的链上活动联系起来，需要独立的证据支持，而且这种关联未必能建立。对于以私人身份行事的个人或非公众公司，我们从不做这种关联。
- **F4** (major, segment 30): The section label “它没有表明什么” can read as “it didn't show anything”, rather than naming the specific things the study does not show.  
  Proposed fix: 在研究的“本研究未能说明的内容”一节说明这一局限

## Could not verify

Nothing listed.
