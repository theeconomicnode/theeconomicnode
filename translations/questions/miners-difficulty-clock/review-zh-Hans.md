# Translation review: /zh/questions/miners-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ebc3a130d4e19cc914ef473e793c4a35a31faa3cedffe842ff3d41db2cf0ddb5`; 11844 tokens in, 3585 out; about $0.03.

## Verdict

Only after the fixes below. The description is not ready to publish: its English source ends mid-sentence, and the translation supplies two limitations that cannot be verified against it.

## Findings

- **F1** (major, segment 1): “会操纵……吗” can ask whether miners will manipulate the adjustment or are able to do so. The English asks whether they actually do.  
  Proposed fix: 比特币矿工是否操纵难度调整？
- **F2** (critical, segment 2): The English ends at “This cannot rule out is”. The translation supplies “无法排除个别的减速，也无法排除某一个矿工单独行动”, but neither limitation can be verified against the incomplete sentence.  
  Proposed fix: Hold the description until the complete English sentence is available. Then replace “这无法排除个别的减速，也无法排除某一个矿工单独行动。” with a translation of the restored sentence.
- **F3** (major, segment 2): In this standalone description, “寻找区块” can sound like looking for existing blocks, and “减速，就平均而言” leaves the reader to infer what slowed and how the average qualifies the finding.  
  Proposed fix: 比特币每两周调整一次挖出新区块的难度。从 235 个周期的平均情况看，我们没有发现出块速度有足以产生影响的下降。
- **F4** (major, segment 5): As in the title, “会操纵……吗” can ask about future behavior or ability rather than whether miners actually manipulate the adjustment.  
  Proposed fix: 比特币矿工是否操纵难度调整？
- **F5** (critical, segment 6): “一枚独立的比特币” reads as one whole bitcoin. The English defines one separate piece of bitcoin, regardless of its amount.  
  Proposed fix: Replace “一枚独立的比特币” with “一份独立的比特币”.
- **F6** (major, segment 6): “被花费” lacks the required first-use gloss, so a general reader can take it to mean that the bitcoin was used to pay someone.  
  Proposed fix: Replace the second sentence with “币是尚未花费的一份独立的比特币（这里的‘花费’指转移，不一定是支付）。”
- **F7** (major, segment 8): “寻找区块的难度” can sound like the difficulty of locating blocks that already exist. The sentence refers to the difficulty of mining new blocks.  
  Proposed fix: 比特币每两周调整一次挖出新区块的难度。
- **F8** (major, segment 9): “它没有确立什么” can be read as saying the study established nothing. The English heading introduces the specific conclusions the study does not establish.  
  Proposed fix: 这项研究没有确立的结论
- **F9** (major, segment 10): “一段时期……高于这一门槛” makes the time period itself sound like the quantity above the threshold. It was the result for that period in one half of the data; the period was not tested separately.  
  Proposed fix: 2018 年至 2021 年这段时期的结果在其中一半数据中超过了这一门槛，但研究没有单独检验这段时期。
- **F10** (major, segment 12): “可能改变了结果” can be read as saying that a miner or group may have changed the study’s result. “Could still have changed things” leaves the possible effect unspecified.  
  Proposed fix: 单个矿工或某个矿工群体仍有可能造成过影响，而这些数据无法显示任何一个矿工群体采取了什么行动。
- **F11** (critical, segment 13): In the translated study title, “可以一起让它变慢” states an ability. The English “could slow it down together” presents a possibility, which the glossary renders with “可能”.  
  Proposed fix: Replace only the bracketed translation with [比特币矿工可能联手让它变慢。他们这么做了吗？].

## Could not verify

- Segment 2: The intended ending of the English description and whether it supports either limitation supplied in the translation.
- Segment 8: Whether “about 74 seconds” is meant as an average across the tested periods or as a description of each tested period. The translation preserves the English wording, and the supplied text does not resolve the distinction.

## Minimal-diff review, 2026-12-28

Segments [2, 6, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description should make clear that the finding applies to the average, not to each period. The other fixes clarify what was added, who would run the proposed test, what the commissioned analysis uses, and which publication the date refers to.

- **F12** (critical, segment 2): “在 235 个周期中，我们没有发现……减速，就平均而言” leaves the averaging qualifier dangling. A standalone reader could take the main clause to mean that no individual period showed a slowdown large enough to matter, whereas the English finding applies to the average.  
  Proposed fix: 比特币每两周调整一次寻找区块的难度。我们考察了 235 个这样的周期；平均来看，没有发现幅度大到足以产生影响的放缓。
- **F13** (major, segment 6): “一批比特币交易，大约每十分钟添加一次” can be read as saying that transactions are added to a block every ten minutes. The English says that a block is what gets added.  
  Proposed fix: 区块是一批比特币交易，大约每十分钟新增一个区块。
- **F14** (major, segment 13): “想……来检验这个问题吗？” can sound like an invitation for the reader to run the test. The English asks whether the reader wants the test done. “用数据的另一种切分” also obscures the option of slicing the data differently.  
  Proposed fix: 您希望我们换一个时段，或换一种方式划分数据，再检验一次这个问题吗？
- **F15** (major, segment 14): “针对比特币公开区块链做只回答一个问题的分析” makes the blockchain itself the subject of the analysis rather than the source of the records used. “只回答一个问题” also frames the scope as an answer delivered rather than a question examined.  
  Proposed fix: 我们利用比特币公开区块链上的数据开展分析，每项分析聚焦一个问题。每项“聚焦分析”围绕一个问题，采用一种明确说明的方法，交付时附上简短的方法说明、数据和代码。
- **F16** (critical, segment 16): “写成，2026 年 12 月 17 日” makes the date read as the date this page was written. In the English citation, the date follows the study title and identifies the cited study.  
  Proposed fix: 本文根据研究 <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [比特币的矿工有可能一起让它变慢。他们这样做了吗？]（2026 年 12 月 17 日）写成。

## Minimal-diff review, 2026-12-28

Segments [2, 6, 8, 13, 14, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish a slowdown large enough to matter from one shown to have downstream effects, and to clarify what the follow-up analysis can test and what it promises to deliver.

- **F17** (major, segment 2): “寻找区块” can read as looking up existing blocks. In the standalone description, the English refers to how hard it is to mine new blocks.  
  Proposed fix: 比特币每两周调整一次挖出新区块的难度。
- **F18** (critical, segment 2): “足以产生影响” implies the study looked for a slowdown large enough to cause some further effect. “Big enough to matter” refers to the size of the slowdown itself.  
  Proposed fix: 从这 235 个周期的平均结果看，我们没有发现大到值得关注的放缓。
- **F19** (major, segment 8): “寻找区块的难度” can be mistaken for the difficulty of locating blocks already on the blockchain, rather than the difficulty of mining new blocks.  
  Proposed fix: 比特币每两周调整一次挖出新区块的难度。
- **F20** (critical, segment 8): “足以产生影响” and “算作有影响的 600 秒” make 600 seconds sound like the point at which downstream effects occur. The English says it is the cutoff the researchers set for what would count as a meaningful slowdown.  
  Proposed fix: 综合这 235 个周期，从全网平均结果看，没有发现大到值得关注的放缓。平均而言，在受检验的那一半数据中，一个周期最后一个区块的时间戳比预期晚了约 74 秒。这远低于我们设定的 600 秒门槛；我们用这一门槛判断放缓幅度是否值得关注。这并不度量时钟误差。
- **F21** (major, segment 13): “另一种数据划分方式” suggests repartitioning the dataset. “A different cut of the data” can also mean selecting a different subset, without dividing the whole dataset into groups.  
  Proposed fix: 想用另一个时期的数据，或按不同条件选取数据，再做一次同样的检验吗？
- **F22** (major, segment 14): “每次只回答一个问题” makes answering the question sound like a promised outcome. “One-question analyses” describes the scope of each analysis, not whether it yields an answer.  
  Proposed fix: 我们使用比特币公开区块链上的数据开展分析，每次只研究一个问题。
