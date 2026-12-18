# Translation review: /zh/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d6aa426eac4e984beda109583dae8ca15a93b180fb4a4e49dae999beb457c87c`; 9887 tokens in, 4359 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes the scope of two research limitations and introduces ambiguity about what the framework names and what the blockchain can show.

## Findings

- **F1** (major, segment 2): “任何声称以链上数据为依据的说法” restricts the framework to claims explicitly presented as based on on-chain data. The English says “any on-chain claim” and does not require that explicit assertion.  
  Proposed fix: 以及如何用这套分类检视任何涉及链上数据的说法。
- **F2** (major, segment 5): In “归入四类局限之一，我们称之为可观测边界”, “之” can refer to the single category assigned to the question. In context, “observability boundary” names the four kinds of limit collectively.  
  Proposed fix: 在设计一项研究之前，我们会判断其研究问题属于四类局限中的哪一类。我们把这四类局限统称为“可观测边界”。
- **F3** (major, segment 15): “无法从链上改变” can be read as saying that something cannot be changed on the blockchain. “Not from the chain” says that blockchain data cannot overcome this information limit.  
  Proposed fix: 仅凭链上数据无法克服这一局限。
- **F4** (critical, segment 28): “这项测量并不能说明任何关于人的情况” narrows the disclosure to the measurement. The English says that the study says nothing about people.  
  Proposed fix: 并明确说明，这项研究并不能说明任何关于人的情况。
- **F5** (critical, segment 29): “上市公司” and “非上市公司” make exchange listing the dividing line. A public company need not be listed, so “非上市公司” broadens the category to which the no-linking policy applies. “个人” also drops the private-capacity qualifier in “private individuals”.  
  Proposed fix: 外部证据有时可以提供补充。例如，一家公众公司自行披露的信息可以告诉我们它持有什么。但要将这类证据与特定的链上活动联系起来，需要独立的证据支持，而且这种关联未必能建立。对于以私人身份行事的个人或非公众公司，我们从不做这种关联。
- **F6** (major, segment 30): “本研究无法说明什么” changes the section label from what the study does not show to what it cannot show.  
  Proposed fix: 在研究的“本研究未表明的事项”一节说明这一局限
- **F7** (major, segment 46): “老币正在被花费” adds a live or ongoing implication. The English identifies recorded spends of old coins as observable without saying that they are happening now.  
  Proposed fix: 链上可以看到币龄较高的币被花费（可观测）。

## Could not verify

Nothing listed.
