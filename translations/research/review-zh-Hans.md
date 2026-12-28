# Translation review: /zh/research/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1428c35a69c7a87fedbea354724e689d152c9ccbaa2a40afc9b7975e642fa9c8`; 12462 tokens in, 2766 out; about $0.03.

## Verdict

Only after the fixes below. The translation blurs the distinction between null results and missing results, leaves the rule for pre-run timestamps ambiguous, and does not clearly preserve the commitments about earlier versions and reproducible tables.

## Findings

- **F1** (major, segment 2): “用途变化” narrows “changing use” to changes in what Bitcoin is used for. The English also covers changes in how or how much Bitcoin is used.  
  Proposed fix: 浏览关于比特币的货币结构、经济行为、交易成本以及使用情况变化的实证研究，并查看研究发现、数据和代码。
- **F2** (major, segment 4): “彼此互不依赖” can be read as claiming that the studies themselves are independent. In context, “none needs the others” means that readers do not have to read other studies first.  
  Proposed fix: 任选感兴趣的一项即可，无需先阅读其他研究。
- **F3** (critical, segment 4): “没有发现结果” sounds as if no result was obtained, rather than a result that found nothing. “结果不如预期” suggests a disappointing outcome rather than a finding more limited than the authors expected.  
  Proposed fix: 按时间从新到旧排列；未发现所检验的现象，或所得发现比我们预期更有限的研究结果，也会一并列出。
- **F4** (major, segment 20): “早期版本” can mean only the initial versions. “Earlier versions” promises that all prior versions remain online unchanged at their own addresses.  
  Proposed fix: 以往各版本仍原样保留在网上，各有自己的地址；
- **F5** (critical, segment 21): “若有，则是运行前打下的比特币时间戳” leaves it unclear whether the condition is having any Bitcoin timestamp or specifically having one made before the run. Only a pre-run timestamp qualifies; otherwise the evidence is the internal record.  
  Proposed fix: <b>方法及其冻结的方案。</b>列出各项检验及其通过或不通过的规则，并附上说明这些检验和规则何时确定的证据：如有在运行前加盖的比特币时间戳，就用该时间戳；否则用我们的内部记录。研究会说明使用的是哪一种证据。
- **F6** (major, segment 23): “每张图表” can be read as referring only to charts. The English explicitly says that the code rebuilds every chart and every table.  
  Proposed fix: <b>数据与代码。</b>汇总数据集，以及用于重建每张图和每张表的代码。
- **F7** (major, segment 29): “公开方案登记册” uses the same term as the publication register in segment 6, obscuring the distinction between that index and the separate protocol ledger. The glossary specifies “账本” for “ledger”.  
  Proposed fix: 我们的公开方案账本

## Could not verify

Nothing listed.
