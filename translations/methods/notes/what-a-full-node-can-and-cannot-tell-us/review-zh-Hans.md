# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bf0c19d8228f3ce0b88713c4a9f516d13a154bf61cfcc1abe3190925772e9de5`; 8115 tokens in, 2767 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make clear that exact amounts are recorded for both spent and newly created outputs, and that the price study looks for round dollar amounts, not simply amounts with no cents.

## Findings

- **F1** (major, segment 10): “这些输出各自” can be read as referring only to the immediately preceding “新输出”. The English gives exact amounts for both the earlier outputs spent and the new outputs created.  
  Proposed fix: 该交易花费了哪些较早的输出（即该交易的输入）、创建了哪些新输出，以及被花费和新创建的每个输出以 satoshi 计的精确金额；
- **F2** (major, segment 25): “按美元计是否为整额” and “以美元计的整额” can be read as referring to any amount with no cents. The English refers to round dollar amounts, not merely whole-dollar amounts.  
  Proposed fix: 将“为了判断一个金额按美元计是否为整额”改为“为了判断一个金额换算成美元后是否为圆整数”，并将“会漏掉一些以美元计的整额”改为“会漏掉一些按美元计为圆整数的金额”。

## Could not verify

- Segment 35: The second “it” in “the machine it runs on” could refer to the full node or to the data-extraction process. The supplied text does not resolve the reference.
