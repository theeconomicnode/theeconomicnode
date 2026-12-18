# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ca2f687651e569356baed8aecf649ff6b65705ed9b60aa98c3a830b379e4b439`; 8121 tokens in, 4196 out; about $0.03.

## Verdict

Only after the fixes below. The translation blurs the scope of the node’s record, weakens what the stock check established, and risks misrepresenting what counts as a round dollar amount. It also changes a section heading from what the study does not show to what it cannot show.

## Findings

- **F1** (major, segment 5): “为一个经济体提供了异常完整的记录” can read as providing a record to an economy rather than documenting one. “一份异常狭窄的记录” does not make clear that it is the scope of the record that is unusually narrow.  
  Proposed fix: 由此得到的是一份关于一个经济体的记录，完整程度非同寻常，但涵盖的范围也格外有限。
- **F2** (critical, segment 14): “核对……是否……相符” says the study checked whether the figures agreed. The English says it checked that they agreed; the reported 99.9996% shows what that agreement amounted to, not exact equality.  
  Proposed fix: 在运行任何检验之前，该研究先核实了重建的存量与协议发行的比特币总量相符；在区块高度 979,414，重建的存量相当于协议已发行比特币的 99.9996%。
- **F3** (critical, segment 25): “按美元计是否为整额” and “以美元计的整额” can be read as referring to any whole-dollar amount. The English refers to round dollar amounts, not merely amounts with no cents.  
  Proposed fix: 将“按美元计是否为整额”改为“按美元计是否为圆整金额”，并将末句改为“在价格波动很大的日子里，使用每日收盘价会漏判一些按美元计的圆整金额。”
- **F4** (major, segment 31): “本研究无法说明什么” labels the section as what the study cannot show, rather than what it does not show.  
  Proposed fix: 将小节标题改为“本研究未说明的内容”。

## Could not verify

- In segment 35, the English does not unambiguously identify whether “the machine it runs on” refers to the full node’s host or the machine used for data extraction.
