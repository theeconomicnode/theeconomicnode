# Translation review: /zh/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3f34ea9ade5b922b35f3170e84ee0c677b616c00c9d7cafb6a57ee2cf8dc3e11`; 8126 tokens in, 4129 out; about $0.03.

## Verdict

Publish as a labelled translation only after the fixes below. The translation should distinguish the full node’s complete record from the data read for each study, make clear that the day boundary is a time rather than a place, and preserve the distinction between what a study does not show and what it does not discuss.

## Findings

- **F1** (major, segment 5): In “从我们自己的比特币全节点读取的数据出发：一份完整的区块链副本”, the phrase after the colon reads as a description of the data used in each study. The complete, validated blockchain copy is what the full node holds; the studies read data from it.  
  Proposed fix: 我们的每一项研究都以从我们自己的比特币全节点读取的数据为起点。该节点保存着一份按照比特币规则校验过的完整区块链副本。
- **F2** (major, segment 16): “接近日界” can be read as geographic proximity to the date line. The limitation concerns activity occurring close to the time when one day ends and the next begins.  
  Proposed fix: 在两天交界时刻前后发生的活动，也可能被归到相邻的一天。
- **F3** (major, segment 31): “本研究未说明的内容” reads as topics the study did not explain or discuss. “What it doesn't show” refers to what the evidence does not establish.  
  Proposed fix: 每项研究的“本研究的结果不能说明什么”一节都会列出与该研究结果相关的局限。

## Could not verify

- Segment 35: The English does not make clear whether the final “it” refers to the full node or to the data-extraction system.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 33, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish individual coins from whole bitcoins and transaction amounts, preserve the limits of what the record shows, and state the daily table’s row structure unambiguously.

- **F4** (critical, segment 5): “一枚单独的比特币” reads as one whole bitcoin. A coin here is a separate piece of bitcoin of any size, not a unit of 1 BTC.  
  Proposed fix: 所以我们写的是币（单独记录的一份比特币，数额可大可小）和交易，而不是人。
- **F5** (major, segment 16): In the translated study title, “周转更快” suggests economic turnover. The English says the coins moved faster, without implying that they changed owners or were used for payments.  
  Proposed fix: Replace the bracketed translation after the unchanged link with “[在比特币网络上，大额币转移得更快，但差距已缩小]”.
- **F6** (critical, segment 16): “核实重建的存量与协议发行的比特币相符” presents agreement as verified before giving the measured comparison. The English reports the check and quantifies how closely the rebuilt stock matched issuance.  
  Proposed fix: 在运行任何检验之前，该研究先将重建的比特币存量与协议发行的比特币总量作了核对；在区块高度 979,414，前者相当于后者的 99.9996%。
- **F7** (major, segment 24): In “一枚币可以在自己的钱包之间转移”, “自己的” attaches to “一枚币”, as if the coin owned the wallets. The point is that the same person can move a coin between their own wallets without a sale.  
  Proposed fix: 某人持有比特币多长时间则是另一回事：同一个人可以把一枚币从自己的一个钱包转到自己的另一个钱包。即使没有任何人卖出比特币，这样的转移也会使这枚币的币龄归零。
- **F8** (critical, segment 35): “不含任何单笔金额” can be read as excluding only amounts for individual transactions or payments. The disclosure excludes all individual, unaggregated amounts.  
  Proposed fix: 其中不含地址、交易标识符，也不含任何未经汇总的单项金额。
- **F9** (critical, segment 35): “每个 UTC 日期、交易形态和美元金额档各占一行” suggests that each of the three dimensions gets a separate row. There is one row per combination of all three.  
  Proposed fix: 的每日表格中，UTC 日期、交易形态和美元金额档的每一种组合对应一行
- **F10** (major, segment 38): “周转更快” again suggests economic turnover rather than recorded movement of coins.  
  Proposed fix: Replace the bracketed translation after the unchanged link with “[在比特币网络上，大额币转移得更快，但差距已缩小]”.
- **F11** (major, segment 38): “每一笔未花费的比特币金额” can make the reader think that the study reconstructed amounts for individual transactions or payments. It reconstructed the amount of bitcoin in each unspent piece.  
  Proposed fix: 该研究根据比特币的公开记录，逐一重建了各份未花费比特币的数额，并说明了这份记录无法提供哪些信息。
- **F12** (major, segment 53): The citation replaces the original title with “我们的数据来自哪里，又有哪些是它无法显示的？”. The glossary requires the exact English title followed by the Chinese title in square brackets.  
  Proposed fix: The Economic Node (2026). Where does our data come from, and what can&#x27;t it show? [我们的数据来自哪里，又有哪些是它无法显示的？]. 方法说明. https://theeconomicnode.com/methods/notes/what-a-full-node-can-and-cannot-tell-us/
