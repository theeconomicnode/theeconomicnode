# Translation review: /zh/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0d5597d7287a4ee683649c2db0253cbfd839f3a1dd02e35a6da663cb1e7d5e65`; 8369 tokens in, 4455 out; about $0.03.

## Verdict

Only after the fixes below. The translation should distinguish transaction shape from the underlying activity, make clear that the heuristics select outputs presumed to represent payments, and identify which outputs are counted in each share.

## Findings

- **F1** (major, segment 26): “而不是对其用途的标注” reduces “not a label for what it was” to a statement about purpose. The English first distinguishes structural class from the kind of activity that actually occurred, then separately says that shape cannot identify purpose.  
  Proposed fix: 交易形态是按结构划分的类别，并不标明这笔交易实际涉及哪类活动。
- **F2** (major, segment 28): “金额为整额的输出是支付” equates an output with a payment. The rule assumes that the round amount is the amount paid and the non-round amount is change; it does not establish that a payment occurred.  
  Proposed fix: 另一条被广泛描述的规则假定，整额输出中的金额是支付金额，非整额输出中的金额是找零金额（<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>）。
- **F3** (major, segment 29): “按金额是否为整额来挑选支付” reads as selecting a payment from among known payments. The rule actually selects which output to treat as representing a payment based on whether its amount is round.  
  Proposed fix: 一项研究如果要问金额是按比特币计为整额还是按美元计为整额，就不能用金额是否为整额来判定哪个输出代表支付；否则规则本身就会决定结果。
- **F4** (major, segment 37): “每种形态在全部输出中的份额” leaves the numerator unclear and can make shape sound like a property of the output itself. The script reports the share of counted outputs that come from transactions of each shape.  
  Proposed fix: 下面的脚本只使用 Python 标准库，打印每种形态的交易所产生的输出占全部计入统计的输出的比例，以及在该形态的交易所产生的输出中，金额恰好为10,000 sats整数倍的比例：

## Could not verify

- The table's data rows and the script itself were not included in the supplied segments, so their presentation and the script's reported behavior could not be verified.
