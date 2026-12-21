# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `add7812cbfd93199541d10a878ccdbd4afa89d181abadd1d3f9f89b47620a20c`; 16180 tokens in, 6915 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish on-chain movement from purchases, preserve the comparison between coins of the same age, and avoid turning period-specific findings into general claims or implying that deliberate manipulation was observed.

## Findings

- **F1** (major, segment 2): In the standalone description, “被花费” can mean spent on purchases. This first use needs the glossary's distinction between a transfer and a payment.  
  Proposed fix: 初次来访？可以先从一个关于货币的简单问题开始，例如，比特币是被花费（即被转移，不一定用于支付），还是被存下来？再看看我们的研究发现了什么，以及这些研究无法说明什么。
- **F2** (major, segment 8): “被花费” is the first visible use in the page body. Without a gloss, the question can read as asking about purchases rather than transfers.  
  Proposed fix: <a href="#spent">比特币是被花费（即被转移，不一定用于支付），还是被存下来？</a>
- **F3** (major, segment 16): “每项研究都可以单独阅读” says only that each study can be read separately. In context, “stands on its own” also says that the studies do not form a chain of evidence.  
  Proposed fix: 每项研究都独立成立。
- **F4** (major, segment 18): As a reusable question heading, “被花费” can be read as referring to purchases. Use the same clarified question as in the navigation and cross-references.  
  Proposed fix: 比特币是被花费（即被转移，不一定用于支付），还是被存下来？
- **F5** (major, segment 19): The added gloss “币在链上被移动” explains one technical meaning with another unexplained term, “链上”. The spending gloss belongs at the first use of “花费”, not here.  
  Proposed fix: Remove “这里的‘花费’指币在链上被移动，不一定是支付。” once the gloss is in the question; retain the first-use definition of “币”.
- **F6** (critical, segment 21): “恰好等于比特币主要整额数值” describes exact matches to particular values. The English comparison is with amounts that are round in Bitcoin's main round units.  
  Proposed fix: 如今，比特币网络上记录的小额金额中，以美元计为整额的情况，比按比特币的主要整额单位计为整额的情况更常见，主要是因为以比特币计的整额已比过去少见得多。
- **F7** (major, segment 24): “大额币周转更快” can suggest financial turnover or a change of hands. The title refers to how often coins move on the network.  
  Proposed fix: ［在比特币网络上，大额币转移得比小额币更频繁，但差距已缩小］
- **F8** (major, segment 28): “比特币的花费” in the standalone title can mean expenditure or the cost of using Bitcoin, rather than bitcoin being moved.  
  Proposed fix: ［比特币如今被花费（即被转移）的情况，比过去更多还是更少？］
- **F9** (critical, segment 29): “过去同龄的币” can be read as coins from the same creation cohort. The finding compares today's small coins with coins observed in the past at the same time since creation.  
  Proposed fix: 在比特币网络上，如今的小额币比过去已存在同样长时间的币更常被花费，而比特币整体被花费得更少；其中有多少只是因为币存在的时间更长，尚未弄清。
- **F10** (major, segment 36): The linked question uses “被花费” without the transfer gloss and would no longer match the corrected heading it names.  
  Proposed fix: 其发现与局限已概述于<a href="#spent">比特币是被花费（即被转移，不一定用于支付），还是被存下来？</a>。
- **F11** (major, segment 37): “哪一种在比特币中最常见” can sound as though dollars, euros or yen circulate inside Bitcoin. The title asks which currency leaves the most visible trace in Bitcoin's records.  
  Proposed fix: ［美元、欧元还是日元：哪种货币的痕迹在比特币网络记录的金额中最常见？］
- **F12** (critical, segment 44): “比特币有时会变慢” reads as a general tendency. “Sometimes ran slow” refers to what happened in the past.  
  Proposed fix: ［比特币网络曾出现运行较慢的情况。那些时候，手续费上涨了吗？］
- **F13** (major, segment 45): “手续费市场中价格最低的一端” introduces an unspecified price. The comparison concerns the low end of the fee-rate market, not transaction values or other prices.  
  Proposed fix: 从 2016 年到 2024 年，比特币网络每天生成的区块较少时，手续费率较高，涨幅最大的是费率最低的那部分交易。
- **F14** (major, segment 46): “最便宜的交易涨幅最大” leaves it unclear whether the rise was in transaction values, fees or fee rates. The English carries “fee rates” through to the comparison.  
  Proposed fix: <b>为什么列入此路径：</b>研究显示，区块生成比平常慢时，手续费率上升，其中费率最低的交易的费率涨幅最大。
- **F15** (major, segment 47): “扣留区块空间” sounds as if miners can seize or retain the space. The limitation is that the aggregate figures might not reveal one group deliberately leaving block space unused.  
  Proposed fix: <b>它没有说明的：</b>不能据此断定矿工从未成群地故意留下部分区块空间不用；即使有一个群体这样做，也可能不会体现在这些汇总数据中。
- **F16** (major, segment 48): “比特币的花费” can be read as expenditure or usage costs, especially in the path about fees. The title is about bitcoin being moved.  
  Proposed fix: ［比特币如今被花费（即被转移）的情况，比过去更多还是更少？］
- **F17** (major, segment 50): The linked question uses “被花费” without the transfer gloss and would no longer match the corrected heading it names.  
  Proposed fix: 其发现与局限已概述于<a href="#spent">比特币是被花费（即被转移，不一定用于支付），还是被存下来？</a>。
- **F18** (major, segment 54): “对比特币规则作弊” is not natural Chinese and obscures what the question asks: whether anyone takes advantage of Bitcoin's rules to earn more.  
  Proposed fix: ［有人为了多赚钱而钻比特币规则的空子吗？我们查过了。］
- **F19** (critical, segment 55): “几乎没有被人为拨动” adds a claim about human agency. The English reports that there was barely any shift in the recorded times without attributing the measured shift to deliberate action.  
  Proposed fix: 区块生成没有实质性放缓，记录的时间也几乎没有偏移。
- **F20** (critical, segment 58): “比特币有时会变慢” turns a past observation into a general tendency. The repeated title should retain the same past framing as in segment 44.  
  Proposed fix: ［比特币网络曾出现运行较慢的情况。那些时候，手续费上涨了吗？］

## Could not verify

- Whether the translated bracketed titles match the approved titles on the linked study pages, which were not supplied.
- Whether the separately translated tooltip strings in segments 13–15 replace the English title attributes in segment 12 on the published page.
