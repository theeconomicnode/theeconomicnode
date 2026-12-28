# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `61c686fb786c374904605d58054fa0718d2b2de234bfb2bbf26696eec4f4c53b`; 7621 tokens in, 3351 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows the disclosure about what has not yet been demonstrated and can overstate how many other protocols were timestamped late.

## Findings

- **F1** (critical, segment 36): “尚未在已发表的研究中得到展示” limits “Not yet demonstrated” to what has been shown in published studies. The disclosure is that outsiders have not yet been able to perform the checks at all, not merely that the checks have not been demonstrated in a publication.  
  Proposed fix: <b>尚未得到外部验证：</b>
- **F2** (major, segment 39): “自12月10日以来冻结的其他几份方案” can be read as referring to the entire remaining set of protocols frozen since December 10. The English says several other protocols were timestamped late, without saying whether that was all of them.  
  Proposed fix: 自12月10日以来冻结的方案中，还有几份也是在各自的检验结束后才加盖时间戳的。

## Could not verify

- Segment 9: The English does not specify whether “output size” means the amount of a transaction output or its serialized size. “输出大小” leaves that distinction open as well.
- Segments 24–25: The two OpenTimestamps commands are referred to but not included in the supplied segments, so their preservation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 12, 19, 24, 38, 39, 42, 45, 51, 52, 55, 60] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The revised segments need clearer wording for what is fixed before the results, what the confirmation run does, how the proof file is updated, and what readers can check. The cited study title must also distinguish movement on the Bitcoin ledger from spending on purchases, and the methods-note citation must retain its English title.

- **F3** (major, segment 1): In the standalone title, “确定检验” can read as deciding to conduct a test, rather than settling in advance how the tests will be done.  
  Proposed fix: 为什么我们要在看到结果之前就定好怎么检验？
- **F4** (major, segment 4): “确定检验” repeats the title’s ambiguity about what is decided before the results are seen.  
  Proposed fix: 为什么我们要在看到结果之前就定好怎么检验？
- **F5** (major, segment 19): “用于确认结果的检验” suggests a check of results that already exist. The English names the confirmation run itself, which the description calls “确认检验”.  
  Proposed fix: 确认检验按书面方案执行，且只执行一次。理想情况下，这次检验使用此前无人查看过的数据。
- **F6** (major, segment 24): “证明文件就会更新为通往该区块的路径” says the proof file is replaced by, or becomes, the path. The English says the path is added to the file.  
  Proposed fix: 交易一旦进入区块，就会把通往该区块的路径补充到证明文件中，证明也就完整了。
- **F7** (major, segment 38): “关于方案是否被严格遵循、列出任何偏差的说明” does not clearly make the statement responsible for listing deviations. “对照比特币进行核查” also leaves the reference for that check unclear: readers check the materials against Bitcoin’s record, not against the currency.  
  Proposed fix: <b>现已可供核查：</b>每项已发表的研究都附有方案、证明文件和一份说明。说明会交代方案是否得到严格遵循，并列出所有偏差（如有），以便任何人对照比特币账本核查这些材料。
- **F8** (major, segment 39): In the translated study title, “比特币的花费” can mean expenses or purchases paid for in bitcoin. Here “spent” means moved on the ledger, not necessarily paid to anyone.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [比特币的花费（即在比特币账本上转移，不一定是支付）比以前多了，还是少了？]
- **F9** (major, segment 60): The citation replaces “Why do we fix our tests before we see the results?” with a Chinese-only title. The glossary requires the exact English title of an Economic Node page, followed by its translation in square brackets.  
  Proposed fix: The Economic Node (2026). Why do we fix our tests before we see the results? [为什么我们要在看到结果之前就定好怎么检验？]. 方法说明. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/
