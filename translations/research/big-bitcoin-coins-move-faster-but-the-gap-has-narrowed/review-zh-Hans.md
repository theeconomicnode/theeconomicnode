# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8df3b4e503669382731625781420993c1676af54e7358c51667e29b92b85b065`; 15343 tokens in, 5926 out; about $0.09.

Segments reviewed this round: [137, 138, 140, 231, 292, 298, 317, 342, 358, 361, 366, 380, 394, 425, 429, 453, 454, 460] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to make clear what the sample fraction and spending shares refer to, distinguish the amount of bitcoin moved from the number of times coins moved, and preserve the scope of the comparison in the cited study.

## Findings

- **F1** (critical, segment 137): “1/100 探索样本之外” can be read as excluding one hundredth of the exploration sample. The exploration sample itself was drawn at a rate of one in 100; the construction check read the eligible transactions outside that sample.  
  Proposed fix: 除按 1/100 的比例抽取的探索样本外，构造检查读取了区块 276,000–931,000 中的每一笔非 coinbase 交易（1,251,096,310 笔交易）。
- **F2** (major, segment 298): “就被花费时的币龄做过检验” reads as if coin age itself was what the check tested. The English says the check considered age at spending when examining the gap.  
  Proposed fix: 在检验中考虑花费时的币龄（构造检查）：差距从 13.9 倍缩小到 4.78 倍，但仍然存在
- **F3** (major, segment 317): “按输出大小划分” can mean the serialized size of a transaction output. Here the dashboards group spending by the bitcoin amount of the output.  
  Proposed fix: 商业数据看板也会显示按输出金额划分的花费。
- **F4** (major, segment 317): “在通过聚类划分的主体中” can read as if known actors were sorted into groups. The actors in the cited finding were themselves identified through clustering.  
  Proposed fix: 在通过聚类识别出的主体中，较富有的主体的资金周转率更高。
- **F5** (critical, segment 358): “10,000 BTC 及以上的币占……全部比特币的 54%” makes the coins themselves the numerator. The 54% and 5% both refer to the share of the bitcoin moved, not the share or stock of coins in that size group.  
  Proposed fix: 在这三年里，从 100 BTC 及以上的币中花费的比特币，有 54% 来自 10,000 BTC 及以上的币；2014–19 年这一比例为 5%。
- **F6** (major, segment 361): In standalone alt text, “比特币的币” does not tell a general reader what a coin represents and can sound as if Bitcoin has several currencies. The distinction is between separate pieces of bitcoin and people.  
  Proposed fix: 图中比较的是一份份独立记录的比特币（币），而不是人。
- **F7** (major, segment 366): In standalone alt text, “比特币的币” does not tell a general reader what a coin represents and can sound as if Bitcoin has several currencies. The distinction is between separate pieces of bitcoin and people.  
  Proposed fix: 图中比较的是一份份独立记录的比特币（币），而不是人。
- **F8** (critical, segment 380): “这些币占了该档所花费比特币的一半以上” leaves “该档” open to being read as the very largest size band. The denominator is all bitcoin moved from coins of 100 BTC or more, not just the very largest coins.  
  Proposed fix: 所以，从 100 BTC 及以上的币中花费的比特币，有一半以上来自这些超大额币，但数据不足以认定：扣除这些币所对应的花费量和存量后，该时期的花费率会下降至少一半。
- **F9** (critical, segment 425): “持有的币越多，所持币的周转速度就越快” turns a comparison between estimated entities into a graded rule. It also shifts the action from the entities moving coins to the coins' turnover.  
  Proposed fix: 发现，在估算识别出的实体中，持有的币枚数较多的实体移动这些币的速度较快。
- **F10** (critical, segment 429): “以各档币所含的比特币量为分母，计算各档的花费频率” specifies the denominator but can leave readers counting spend events in the numerator. The study measures the amount of bitcoin moved relative to the amount in each size band.  
  Proposed fix: 在我们审阅的研究中，没有发现对 2014 至 2025 年各金额档花费率的这类测量：以每档花费的比特币量除以该档币所含的比特币量。
- **F11** (major, segment 453): “协议” and “协议文件夹” can be read as referring to Bitcoin network protocols. These are the documented plans for the three research checks.  
  Proposed fix: <b>检验方案：</b>最初的检验（P09）、构造检查（P009b）和分时期检验（P009c）及其清单和时间戳证明，见<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#protocol">检验方案文件夹</a>。

## Could not verify

- Segment 292: The preceding sentence is not included, so I could not verify that “使差距收窄” is the effect referred to by “So could.”
- The excerpts do not establish where first uses occur on the page, so I could not verify the required first-use glosses for terms such as “coinbase,” “币,” “花费,” and “链.”
