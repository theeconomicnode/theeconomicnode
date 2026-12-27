# Translation review: /zh/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `429d63112b62c238de04af6541fd760b370176cfb8f851326e59c9398c0dcd9e`; 16507 tokens in, 7587 out; about $0.11.

## Verdict

Only after the fixes below. The Chinese translation changes what counts as a round amount, obscures the distinction between the number of coins and the amount of bitcoin, and alters the scope or strength of several claims.

## Findings

- **F1** (major, segment 2): In the standalone description, “被花费” can be read as being used to pay for something. The explanation in segment 19 does not travel with the description.  
  Proposed fix: 刚来这里？可以从一个关于货币的简单问题开始：比如，比特币是被花费（即在区块链上移动，不一定是支付），还是被存下来？看看我们的研究发现了什么，又有哪些问题是研究无法回答的。
- **F2** (major, segment 8): “被花费” is the first use of the term in the visible page text, but the explanation comes later. A reader choosing a question can mistake it for a question about purchases.  
  Proposed fix: <a href="#spent">比特币是被花费还是被存下来？</a>（这里的“花费”指在区块链上移动，不一定是支付。）
- **F3** (critical, segment 21): “以比特币计也同样常常是整数” changes round bitcoin amounts into whole numbers of BTC, excluding round fractional BTC values.  
  Proposed fix: 2025 年，价值低于 100 美元的小额币，其金额按美元计常常是整美元数；按比特币计，金额呈整齐数值的情况也同样常见。
- **F4** (major, segment 22): “以美元计为整额，还是以比特币计为整额” suggests a test for whole currency units rather than for round values in either unit.  
  Proposed fix: <b>为什么列入此路径：</b>它考察金额是如何写出的：按美元计是整齐的数值，还是按比特币计是整齐的数值。
- **F5** (critical, segment 24): The Chinese title replaces the exact study period “2014–25” with “在多年间” and leaves “被花费得更多” open to a reading about the total amount spent rather than how often the coins moved.  
  Proposed fix: Replace the bracketed translation with: ［2014–25 年，比特币中的大额币更常被花费，但近来差距缩小了］
- **F6** (critical, segment 25): “比特币数量相同” can mean the same number of coins. The comparison is for equal amounts of bitcoin, not equal coin counts.  
  Proposed fix: 近来差距已经缩小，但在这十二年里，按相同的比特币数额比较，大额币比小额币更常被花费。
- **F7** (major, segment 28): “比特币的花费” can mean expenditure on or in bitcoin. The title asks whether bitcoin itself was spent more or less than before.  
  Proposed fix: Replace the bracketed translation with: ［与以前相比，比特币被花费得更多了，还是更少了？］
- **F8** (major, segment 29): “小额比特币币” is a malformed name for the coins being compared. “原因尚无定论” also uses the glossary’s result-label wording in prose instead of simply saying that the reason is not known.  
  Proposed fix: 近来，比特币中的小额币比 2013–16 年存在时间相同的币更常被花费，尽管被花费的比特币总额更少；原因尚未弄清。
- **F9** (major, segment 30): “这是否只是因为” makes the frequency measurement itself the thing to be explained. The English separately says that the study measures frequency and asks whether coins simply got older.  
  Proposed fix: <b>为什么列入此路径：</b>它考察现有比特币整体被花费的频率，并探讨币是否只是存在得更久了。
- **F10** (major, segment 33): “整额” can be read as a whole-unit amount even though 0.001 BTC is an example of a round value. “谁在想什么” also introduces the question of who it was, rather than just what anyone was thinking.  
  Proposed fix: 人们倾向于用自己算账时采用的货币选取数值整齐的金额。像 50 美元这样的整齐数值，换成比特币就显得别扭；0.001 BTC 换成美元也显得别扭。数值整齐的金额可以提示它是以什么单位设定的，但不能证明任何人当时在想什么，也不能证明任何东西的价格。
- **F11** (major, segment 35): “以美元计为整额的频率，以及以比特币计为整额的频率” can make both measurements sound like counts of whole-unit values.  
  Proposed fix: <b>为什么列入此路径：</b>它衡量金额按美元计呈整齐数值的频率，以及按比特币计呈整齐数值的频率。
- **F12** (major, segment 37): “整美元数” makes the title sound as though the study tests all whole-dollar amounts, rather than round dollar figures such as $50. The Chinese title also spells out the digit-written example as “五十美元”.  
  Proposed fix: Replace the bracketed translation with: ［比特币金额换算成美元后，会落在 50 美元这样的整齐数值上吗？］
- **F13** (critical, segment 38): “整美元数” and “整欧元、整日元、整英镑和整人民币” change the comparison from round figures to whole currency units. That changes which amounts the finding is about.  
  Proposed fix: 2020 年以来，价值低于 10,000 美元的比特币金额，按美元计落在整齐数值上的情况比落在相邻数值上的更常见；按欧元、日元、英镑或人民币计落在整齐数值上的情况则少得多。
- **F14** (critical, segment 44): “比特币有时会变慢” reads as a general claim about what Bitcoin sometimes does. The English title refers to past slowdowns and asks what happened to fees on those occasions.  
  Proposed fix: Replace the bracketed translation with: ［比特币网络曾有过运行较慢的时候。那时手续费涨了吗？］
- **F15** (major, segment 45): “区块变慢” can be read as individual blocks taking longer to process. The finding concerns blocks arriving less often and the accompanying higher fees.  
  Proposed fix: 2016 至 2024 年间，区块出得较慢时，手续费较高，其中最低的手续费涨幅最大。
- **F16** (major, segment 46): “最便宜的交易涨幅最大” leaves it unclear what rose most: the cost of those transactions or their fee rates. The English specifies fee rates, for which the glossary gives “手续费费率”.  
  Proposed fix: <b>为什么列入此路径：</b>它显示，区块出得比平常慢时，手续费费率上升，其中手续费最低的交易费率涨幅最大。
- **F17** (major, segment 47): “扣留区块空间” suggests seizing or reserving space rather than deliberately leaving capacity unused. The limitation is that one group's behavior might not be visible in the aggregate figures.  
  Proposed fix: <b>它没有说明的：</b>它无法说明各矿工群体从未故意让区块空间闲置；如果只有一个群体这样做，汇总数据中可能看不出来。
- **F18** (major, segment 48): “比特币的花费” can mean expenditure on or in bitcoin. The title asks whether bitcoin itself was spent more or less than before.  
  Proposed fix: Replace the bracketed translation with: ［与以前相比，比特币被花费得更多了，还是更少了？］
- **F19** (critical, segment 54): “可以联手拖慢它” turns “could” into a flat statement of ability, and “它” leaves the Chinese title unclear about what might have slowed.  
  Proposed fix: Replace the bracketed translation with: ［比特币矿工如果联手，就有可能拖慢比特币网络。他们当时这样做了吗？］
- **F20** (critical, segment 55): “区块时间” can itself mean the time written on a block, obscuring the distinction between actual block timing and recorded times. “显示……均没有” also reads as an assertion of absence rather than a report of what the network-wide average revealed.  
  Proposed fix: 在比特币网络的 235 个为期两周的时段里，从全网平均结果看，无论是区块实际出现的时间，还是区块上记录的时间，都未显现出幅度大到足以视为有意义的规律。
- **F21** (critical, segment 57): “小于我们事先设定的重要程度的影响” makes the preset threshold a degree of importance. The English says it was an effect-size threshold and that smaller effects cannot be ruled out.  
  Proposed fix: <b>它没有说明的：</b>它无法排除单个矿工或一组矿工单独行动的可能，也无法排除幅度小于我们事先认定为有意义的阈值的影响。
- **F22** (critical, segment 58): “比特币有时会变慢” reads as a general claim about what Bitcoin sometimes does. The English title refers to past slowdowns and asks what happened to fees on those occasions.  
  Proposed fix: Replace the bracketed translation with: ［比特币网络曾有过运行较慢的时候。那时手续费涨了吗？］

## Could not verify

- Whether the cited titles and repeated section labels match the exact wording on the destination pages, which were not supplied.
- Whether the rendered buttons use the Chinese tooltips from segments 13–15 in place of the English title attributes shown in segment 12.
