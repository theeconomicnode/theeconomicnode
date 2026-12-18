# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `46fe231608b76d2ed3fd8c35d24741193176aab0b9a71fae9ff0d7b4df708f98`; 8934 tokens in, 10543 out; about $0.06.

## Verdict

Only after the fixes below. Several passages blur the distinction between what the blockchain measures and what can be inferred from it. Others obscure the comparison being made, the quantity that changed, or the limits of a study.

## Findings

- **F1** (major, segment 1): “比特币研究阅读路径” adds “Bitcoin research” to the title, making it sound like a general reading guide to Bitcoin research rather than the label “Reading paths.”  
  Proposed fix: 阅读路径
- **F2** (critical, segment 6): “每项研究都独立成立” can be read as saying each study's conclusions are independently established. The English says only that the studies stand alone and do not depend on one another.  
  Proposed fix: 每项研究都是独立的，彼此互不依赖。
- **F3** (major, segment 13): “计价” asks what currency people use to price things. “Count in” asks what currency they use to reckon amounts, a distinction the page explicitly makes when it says the study does not show how goods and services are priced.  
  Proposed fix: <a href="#dollars">人们用比特币还是美元来算金额？</a>
- **F4** (major, segment 16): “币的大小” leaves it unclear whether size means monetary amount or data size. The comparison concerns the amount in each coin.  
  Proposed fix: 但币移动的频率和每个币所含的金额能说明很多问题。
- **F5** (major, segment 17): “小额比特币币动得更多” duplicates “币” and leaves “动得更多” open to a reading about how much the coins move rather than how often.  
  Proposed fix: ［比特币的小额币移动得更频繁；比特币整体移动得更少］
- **F6** (major, segment 18): “小额比特币币” is malformed, and “币变旧了” suggests deterioration rather than an increase in coin age. The comparison is with coins at the same age in the past.  
  Proposed fix: 如今，小额币被花费的频率高于过去处于同一币龄的币，而比特币整体被花费的频率下降了；其中有多少仅仅是由于币龄增加，仍无定论。
- **F7** (major, segment 19): “币是否只是变老了” does not clearly identify coin age as the variable the study considers as a possible explanation.  
  Proposed fix: <b>为什么列入此路径：</b>它考察已存在的比特币总体上被花费的频率，并探讨是否只是币龄增加了。
- **F8** (major, segment 21): “大额比特币币动得更快” is malformed and makes the object of the comparison hard to parse: large coins, not a different kind of bitcoin.  
  Proposed fix: ［比特币的大额币移动得更快，但差距已经缩小］
- **F9** (critical, segment 22): “就持有量而言” can read as a comparison about holdings. The English says the spending comparison is relative to the amount held.  
  Proposed fix: 按单位持有量计算，大额币中的比特币被花费的频率远高于小额币中的比特币，但自 2014–19 年以来，这一差距已大幅缩小。
- **F10** (major, segment 23): “不同大小的币” does not make clear that the coins differ in monetary amount, not data size.  
  Proposed fix: <b>为什么列入此路径：</b>它比较不同金额的币被花费的频率。
- **F11** (major, segment 26): “按美元为整额的情况比按比特币主要整额单位的更常见” obscures what is being compared. The same kind of recorded amounts are classified by whether they are round when expressed in each set of units; the text is not saying they were set in dollars or bitcoin.  
  Proposed fix: 比特币网络上记录的小额金额中，如今以美元计为整额的情况，比以比特币的主要整额单位计为整额的情况更常见。这主要是因为以比特币计为整额的金额已少见得多。
- **F12** (major, segment 27): “按美元为整额，还是按比特币为整额” is hard to parse and can sound like a choice of how to set the amount. The study classifies amounts as recorded.  
  Proposed fix: <b>为什么列入此路径：</b>它考察记录下来的金额，看这些金额是以美元计为整额，还是以比特币计为整额。
- **F13** (major, segment 29): “计价” turns a question about which currency people reckon amounts in into a question about which currency they use to price things.  
  Proposed fix: 人们用比特币还是美元来算金额？
- **F14** (critical, segment 30): “金额如何被取整” suggests the blockchain reveals an actual rounding operation. In context, the chain shows patterns in the recorded amounts, not how someone arrived at those amounts.  
  Proposed fix: 即使用比特币支付，人们也可能在心里用美元来算。区块链显示的是金额呈现出的整额模式。
- **F15** (major, segment 32): “按美元为整额的情况比按比特币主要整额单位的更常见” obscures the comparison between roundness in dollars and roundness in bitcoin's main round units. These are ways of examining recorded amounts, not claims about how they were set.  
  Proposed fix: 比特币网络上记录的小额金额中，如今以美元计为整额的情况，比以比特币的主要整额单位计为整额的情况更常见。这主要是因为以比特币计为整额的金额已少见得多。
- **F16** (major, segment 37): “直接的检验尚未完成” suggests a direct test has already started. “Still to come” does not say whether work on the test is underway.  
  Proposed fix: 这一问题仍有待直接检验。
- **F17** (critical, segment 39): “最便宜的交易变动最大” leaves readers to guess what changed. It was the fee rate, not the transactions themselves or their movement.  
  Proposed fix: 2016 年至 2024 年间，区块生成慢 10% 时，典型手续费率约高 36%，其中手续费率变动最大的是最便宜的一类交易。
- **F18** (critical, segment 40): “最便宜的交易最明显” describes what was most noticeable. The English says the increase in fee rates was largest for the cheapest transactions.  
  Proposed fix: <b>为什么列入此路径：</b>它显示，区块生成比平常慢时，手续费率会上升，其中最便宜的一类交易的手续费率涨幅最大。
- **F19** (major, segment 41): “扣留空间” can suggest keeping space for later. The limitation concerns whether pools deliberately leave some block space unused and whether that would be visible in the aggregate figures.  
  Proposed fix: <b>它没有说明的：</b>这项研究无法表明矿池从不故意让部分区块空间空着；即使有单个矿池这样做，也不一定会反映在这些汇总数字中。
- **F20** (major, segment 42): “小额比特币币动得更多” duplicates “币” and does not clearly say that the small coins move more often.  
  Proposed fix: ［比特币的小额币移动得更频繁；比特币整体移动得更少］
- **F21** (major, segment 43): “小额比特币币” is malformed, and “币变旧了” suggests deterioration rather than an increase in coin age. The comparison is with coins at the same age in the past.  
  Proposed fix: 如今，小额币被花费的频率高于过去处于同一币龄的币，而比特币整体被花费的频率下降了；其中有多少仅仅是由于币龄增加，仍无定论。
- **F22** (major, segment 49): “没有迹象表明他们这样做” has no clear antecedent in the translated title. “Act on it” means acting on the incentive created by the mining reset.  
  Proposed fix: ［比特币的挖矿难度重置给矿工提供了钻空子的诱因。没有迹象表明矿工因此采取了行动］
- **F23** (critical, segment 50): “区块并没有明显变慢” can mean there was no noticeable slowdown, rather than no meaningful slowdown in block generation. “记录的时间也几乎没有被推动” does not clearly convey the finding that the recorded times barely shifted.  
  Proposed fix: 在对 2009 年以来 235 个为期两周的时段进行的分析中，我们没有发现矿工联手这样做的迹象：难度重置前，区块生成没有实质性放缓，记录的时间也几乎没有偏移。
- **F24** (major, segment 51): “联手扭曲两周一次的难度重置” can sound as though the miners altered the reset rule itself. The test is whether they acted together to manipulate the reset.  
  Proposed fix: <b>为什么列入此路径：</b>它检验矿工是否联手操纵两周周期的难度重置。
- **F25** (critical, segment 54): “最便宜的交易变动最大” leaves readers to guess what changed. It was the fee rate, not the transactions themselves or their movement.  
  Proposed fix: 2016 年至 2024 年间，区块生成慢 10% 时，典型手续费率约高 36%，其中手续费率变动最大的是最便宜的一类交易。
- **F26** (major, segment 56): “扣留空间” can suggest keeping space for later. The limitation concerns whether pools deliberately leave some block space unused and whether that would be visible in the aggregate figures.  
  Proposed fix: <b>它没有说明的：</b>这项研究无法表明矿池从不故意让部分区块空间空着；即使有单个矿池这样做，也不一定会反映在这些汇总数字中。
- **F27** (major, segment 59): “拿一项研究来凑” suggests inserting a study as filler rather than stretching it to answer a question it cannot answer. “路径会随之增加” can mean that the number of paths increases; the English says an existing path grows.  
  Proposed fix: 一条路径只列出我们已发表的内容。如果回答一个问题还需要更多证据，我们会直接说明，而不会牵强地用一项研究来回答。有新研究发表时，路径中的研究清单会扩充。

## Could not verify

Nothing listed.
