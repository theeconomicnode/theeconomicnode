# Translation review: /zh/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `12736ab4d2044789bcd14d2ad0626a41cc59b5f5640fdb8791c28951873ea16f`; 9911 tokens in, 2615 out; about $0.02.

## Verdict

Only after the fixes below. Segment 29 narrows the public-company example and changes the scope of the disclosure about whose activity the authors never link to on-chain records.

## Findings

- **F1** (major, segment 29): “上市公司” specifies an exchange-listed company, whereas “a public company” does not require an exchange listing.  
  Proposed fix: 例如，公众公司自行披露的信息可以告诉我们该公司持有什么。
- **F2** (critical, segment 29): “以私人身份行事的个人” adds an acting-capacity condition to the rule for private individuals. “私营公司” distinguishes private-sector companies from state-owned companies, whereas “private companies” here contrasts with public companies; a private-sector company can itself be public.  
  Proposed fix: 对于个人或非公众公司，我们从不建立这种关联。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish coin counts from bitcoin amounts, movement from payment, and a possible improvement in detection from a guaranteed one.

- **F3** (major, segment 5): “一枚单独的比特币” can be read as one whole bitcoin. A coin here is a separately recorded piece of bitcoin of any size.  
  Proposed fix: 币（单独记录的一份比特币，金额不限）
- **F4** (major, segment 6): “被花费” is not glossed at first use. Readers may take the question to be about purchases or payments, which the public record cannot establish.  
  Proposed fix: “比特币被花费的频率有多高？”这里的“花费”指比特币在区块链上被转移，不一定是支付给他人。这个问题可以从记录中得到回答。
- **F5** (major, segment 30): “比特币的花费比以前更多还是更少？” can be read as asking whether a larger or smaller amount of bitcoin was spent. The surrounding text specifies that the study measures frequency.  
  Proposed fix: [比特币被花费的频率比以前更高还是更低？]
- **F6** (critical, segment 35): “在每个季度开始时测量” makes the start of each quarter sound like when the researchers performed the measurement. It defines which coins already existed at each snapshot.  
  Proposed fix: 然后重建了整条链，对每个季度初已存在且金额至少为 1,000 sats 的每一枚币进行测量。
- **F7** (major, segment 35): “随金额大小而缩放的比特币整额检验” does not clearly say what scales, and “整额” can be read as a whole-unit amount rather than a round amount. The reviewed text uses “圆整金额” for the same concept.  
  Proposed fix: 要检验比特币金额是否圆整，并让判定标准随金额大小调整，就需要该研究所提取的数据中没有的信息，因此这部分问题要等到之后的扫描才能检验。
- **F8** (major, segment 38): “整额研究” and “按美元计是否为整额” can suggest a study of whole-dollar amounts rather than round amounts. Use “圆整金额,” as in the reviewed text.  
  Proposed fix: 关于圆整金额的研究考察的是，金额换算成美元后是否为圆整金额，因此用外部来源提供的每日收盘价为每个输出估值
- **F9** (critical, segment 42): “整美元金额” means an amount in whole dollars, which is not the same as a round dollar amount. “支付可能会被漏掉” also risks suggesting that the payment itself is missing, rather than that its roundness goes undetected. The later uses of “整额” should use the same term as the reviewed text.  
  Proposed fix: Use “因此，当日内价格波动较大时，即使一笔支付输入的是圆整的美元金额，也可能无法识别出其美元金额是圆整的。” Replace “按美元计为整额” with “按美元计为圆整金额” and “按比特币计为整额” with “按比特币计为圆整金额”.
- **F10** (critical, segment 42): “则可以区分” presents separation as achievable given finer-grained prices, whereas “could” says only that those prices might allow the two effects to be separated fully.  
  Proposed fix: 仅凭每日价格无法完全区分两者；如果有每小时或每个区块的价格，就有可能完全区分两者。
- **F11** (major, segment 55): “比特币的花费比以前更多还是更少？” can be read as a question about how much bitcoin was spent, rather than how often it was spent.  
  Proposed fix: [比特币被花费的频率比以前更高还是更低？]
- **F12** (major, segment 70): The citation gives only “哪些比特币问题可以由公开记录来回答？” and omits the exact English title required for citations of The Economic Node's own pages.  
  Proposed fix: The Economic Node (2026). Which Bitcoin questions can the public record answer? [哪些比特币问题可以由公开记录来回答？]. 方法说明. https://theeconomicnode.com/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/
