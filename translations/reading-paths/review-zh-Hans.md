# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a16fcb0d4428f411024238c1c8eac5bfa06482d23ab0ae047195c2261d3e8d1f`; 16089 tokens in, 6876 out; about $0.05.

## Verdict

Only after the fixes below. The main publication blocker is that several passages describe recorded bitcoin movements in language that readers could take to mean purchases or expenditures. Some titles and summaries also blur what was measured.

## Findings

- **F1** (major, segment 2): In the standalone description, “被花掉” suggests ordinary spending and does not tell readers that the studies count transfers that need not be payments.  
  Proposed fix: 刚来这里？不妨从一个简单的货币问题开始，例如：比特币是被花费（即在区块链上转移，不一定是支付），还是被留存？看看我们的研究发现了什么，又有哪些问题是这些研究无法回答的。
- **F2** (major, segment 8): “被花掉” can mean spending on a purchase. At this first visible use, the link does not explain that a transfer need not be a payment.  
  Proposed fix: <a href="#spent">比特币是被花费（即在区块链上转移，不一定是支付），还是被留存？</a>
- **F3** (major, segment 12): “成本与费用” uses the generic “费用” where the topic label refers specifically to transaction fees. This blurs the distinction between costs and fees.  
  Proposed fix: Replace the visible button label “成本与费用” with “成本与手续费”, leaving the tag and its attributes unchanged.
- **F4** (major, segment 16): “每项研究都独立于其他研究” can be read as a claim of methodological independence. The English says that each study stands on its own, so readers need not treat the suggested order as a chain of evidence.  
  Proposed fix: 每项研究都可以单独阅读。
- **F5** (major, segment 18): “被花掉” makes the heading sound like a question about purchases. Use the same wording as the link that points to it.  
  Proposed fix: 比特币是被花费（即在区块链上转移，不一定是支付），还是被留存？
- **F6** (major, segment 19): At the first use of “币”, the translation does not explain that one coin is a separate piece of bitcoin of any size. “每枚币包含多少比特币” is not enough to tell a newcomer what is being counted.  
  Proposed fix: 我们看不到人，只能看到币（每枚币是一份单独记录的比特币，金额可大可小）：它们多久转移一次，以及每枚币包含多少比特币。
- **F7** (major, segment 21): “整额档位” can suggest tiers or bands. The comparison is between amounts that are round in dollars and amounts that match the main round values in bitcoin, not between amounts that fall into different bands.  
  Proposed fix: 比特币网络上记录的小额金额，如今以美元计恰好是整额的情况，比恰好等于比特币主要整额数值的情况更常见，主要是因为后者已少见得多。
- **F8** (major, segment 24): “大额币周转更快” suggests economic turnover. The title reports how quickly coins move, without establishing that they changed hands.  
  Proposed fix: Replace the bracketed translation with “［在比特币网络上，大额币转移得更快，但差距已缩小］”.
- **F9** (critical, segment 25): “被花掉的频率” makes the finding sound like a comparison of expenditure rather than recorded transfers relative to the amount of bitcoin in each group.  
  Proposed fix: 按两类币各自所含的比特币总量衡量，大额币中的比特币被花费（即转移）的频率远高于小额币中的比特币，但与 2014–19 年间相比，这一差距已大幅缩小。
- **F10** (major, segment 26): “币被花掉的频率” misdescribes the study as comparing ordinary spending rather than how often coins are moved.  
  Proposed fix: <b>为什么列入此路径：</b>它比较不同金额的币被花费（即转移）的频率。
- **F11** (major, segment 28): “小额币移动更多” can be read as a larger amount moving rather than more frequent movement. “整体存量” adds a stock label where the English plainly says bitcoin overall.  
  Proposed fix: Replace the bracketed translation with “［比特币：小额币转移得更频繁，比特币整体转移得更少］”.
- **F12** (critical, segment 29): “被花掉” recasts both measured movements as ordinary spending. “币更老，尚无定论” should say that the analysis has not determined how much of the change is due simply to coins having existed longer.  
  Proposed fix: 在比特币网络上，小额币如今比过去已存在同样久的币更常被花费（即转移），而比特币整体被花费得更少；其中有多少只是因为币已存在更久，尚未弄清。
- **F13** (major, segment 30): “现有比特币整体的花费频率” reads like expenditure rather than the frequency at which existing bitcoin is moved. “币整体变老了” obscures the question about how long those coins have existed.  
  Proposed fix: <b>为什么列入此路径：</b>它考察现有比特币整体被花费（即转移）的频率，并探讨这一变化是否只是因为币已存在更久。
- **F14** (major, segment 36): The cross-reference repeats “被花掉”, suggesting ordinary spending. Its link text must match the corrected heading.  
  Proposed fix: 其发现与局限已概述于<a href="#spent">比特币是被花费（即在区块链上转移，不一定是支付），还是被留存？</a>。
- **F15** (major, segment 48): “小额币移动更多” can be read as a larger amount moving rather than more frequent movement. “整体存量” adds a stock label where the English plainly says bitcoin overall.  
  Proposed fix: Replace the bracketed translation with “［比特币：小额币转移得更频繁，比特币整体转移得更少］”.
- **F16** (major, segment 49): “被花掉” and “每次花费” suggest purchases or expenses. The stated connection to fees is that a recorded transfer incurs a fee, not that each movement was a purchase.  
  Proposed fix: <b>为什么列入此路径：</b>它显示小额币被花费（即转移）的频率。每次这样的转移都要支付手续费，但这项研究并未衡量手续费。
- **F17** (major, segment 50): The cross-reference repeats “被花掉”, suggesting ordinary spending. Its link text must match the corrected heading.  
  Proposed fix: 其发现与局限已概述于<a href="#spent">比特币是被花费（即在区块链上转移，不一定是支付），还是被留存？</a>。
- **F18** (major, segment 55): “记录的时间也几乎没有被推移” is unclear: “时间推移” normally means the passage of time, not a shift in the recorded block times.  
  Proposed fix: 区块生成没有实质性放缓，区块上记录的时间也几乎没有出现人为造成的偏移。

## Could not verify

- Whether the bracketed Chinese study titles match the titles on the linked study pages; those pages were not supplied.
- Whether the translated attributes in segments 13–15 replace the English tooltip text shown inside the HTML in segment 12 when the page is rendered.
