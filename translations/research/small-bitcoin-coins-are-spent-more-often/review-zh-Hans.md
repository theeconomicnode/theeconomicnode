# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1c40174b1a2b8391a6a7e24211abda3ee3b2c4bbfe5654b9a24605d2725df588`; 18268 tokens in, 9102 out; about $0.13.

Segments reviewed this round: [1, 9, 12, 15, 21, 35, 47, 49, 51, 54, 56, 59, 63, 84, 85, 101, 105, 118, 132, 175, 192, 195, 201, 205, 222, 232, 239, 240, 246, 252, 266, 268, 270, 278, 299, 300, 302, 307, 310] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs corrections where it blurs the difference between how often individual coins moved and how much bitcoin moved, makes a hypothetical result sound prospective, or changes what a chart label or comparison refers to.

## Findings

- **F1** (critical, segment 9): “2013–16年自创建以来经过同样长时间的币” can attach 2013–16 to coin creation. The comparison is with spending observed in 2013–16 for coins that were the same age at the time.  
  Proposed fix: <b>近来，小额币被花费（即被转移）的频率，比2013–16年同龄的币当时被花费的频率更高，尽管被花费的比特币总量反而更少；原因尚未弄清。</b>
- **F2** (critical, segment 12): “2013–16年自创建以来经过同样长时间的币” leaves it unclear whether 2013–16 dates the creation of the comparison coins or their observed spending. The English dates the spending.  
  Proposed fix: 近来，小额币被花费（即被转移）的频率，比2013–16年同龄的币当时被花费的频率更高，尽管被花费的比特币总量更少；原因尚未弄清。
- **F3** (major, segment 84): “之后的几个月” can mean the few months immediately following the first weeks. The comparison is with later months within the coin’s first year, not necessarily the next few months.  
  Proposed fix: 在币创建后的第一年内，花费是否从最初几周转向了这一年中较晚的月份？
- **F4** (major, segment 101): The Chinese title in brackets omits “In 2014–25.” The dates remain in the English title, but not in its Chinese rendering.  
  Proposed fix: [2014–25年，大额币被花费得更多，但近来差距缩小]
- **F5** (critical, segment 101): “各自移动了多少” does not tell the reader whether the earlier study measured bitcoin value or movement frequency. “币龄相同时，小额币更常被花费” also invites a comparison with larger coins at the same age, rather than with same-age coins in the earlier period.  
  Proposed fix: 该研究衡量各数额组的币所含比特币有多少被转移；本研究把现有币的币龄与各币龄的花费情况分开考察，发现小额币比过去同龄的币更常被花费。
- **F6** (critical, segment 105): “最小的几组币移动得更多” can mean those coins moved more frequently, collapsing the distinction the question asks about: how much bitcoin moved versus how often individual coins were spent.  
  Proposed fix: 2022年之后，数额最小的几组币中，被转移的比特币比以前更多；这和小额币被花费的频率高于按币龄推算的频率，是同一种变化吗？
- **F7** (major, segment 105): The Chinese title in brackets omits the 2014–25 scope of the cited study.  
  Proposed fix: [2014–25年，大额币被花费得更多，但近来差距缩小]
- **F8** (major, segment 192): “被花费的价值” can be read as the market value of the coins. Here “spent value” means the amount of bitcoin spent in each age band.  
  Proposed fix: <a href="https://arxiv.org/abs/2607.03124">Open Bitcoin Metrics</a> 按币龄段公布被花费的比特币数额。
- **F9** (major, segment 192): “合格输出的流通速度长期下降” uses the same Chinese name as the broader velocity metric in segment 195, which the study explicitly does not check. Here the measure is the spending velocity of eligible outputs already present at the start of each quarter.  
  Proposed fix: 在我们读过的研究中，没有一项把基于参照的币龄标准化用于分析各季度期初已存在的合格输出的花费速度为何长期下降；该方法来自 <a href="https://doi.org/10.1080/01621459.1955.10501299">Kitagawa（1955）</a>。
- **F10** (major, segment 195): “比特币易手的频率越来越低” makes bitcoin the subject of an ownership action. Keep the ownership sense of “changing hands,” since this is the reported claim the paragraph contrasts with measured coin movement, but put the action with people.  
  Proposed fix: 你可能读到过，人们转手比特币的频率越来越低。
- **F11** (critical, segment 201): “下限将是 0.042” reads prospectively. The English gives the result of a counterfactual calculation for the completed test, not a prediction about a future calculation.  
  Proposed fix: 如果当时以连续四个季度而不是连续两个季度为一组来计算区间，下限就会是 0.042，结果也就尚未弄清。
- **F12** (critical, segment 239): “被花费的比特币数额降幅” makes the 37% to 60% a share of a fall in the absolute amount spent. The chart concerns the fall in spending relative to the existing stock.  
  Proposed fix: 现有比特币每年被转移的比例有所下降，其中 37% 至 60% 可能与未转移时间变长有关
- **F13** (critical, segment 240): “27 种设定” drops that the 27 alternatives are groupings, and “比特币花费降幅” leaves the standalone subtitle open to an absolute-amount reading.  
  Proposed fix: 按 27 种方式划分币龄，估算未转移时间变长可能解释现有比特币年花费率降幅的多大比例。
- **F14** (major, segment 246): “比较基期” can be mistaken for the reference period used to set spending rates. The label identifies three starting periods for the comparison.  
  Proposed fix: 点：以三个不同时段为起点的结果。阴影：主要币龄分组方式下的 95% 区间。
- **F15** (major, segment 252): “比较基期” can be mistaken for the reference period used to set spending rates. The label identifies three starting periods for the comparison.  
  Proposed fix: 点：以三个不同时段为起点的结果。阴影：主要币龄分组方式下的 95% 区间。
- **F16** (critical, segment 270): “相差十倍” specifies a tenfold multiplier, whereas “jumps by ten” reads as a ten-unit step. The translation also adds “约” to the 22% figure, which the English does not separately qualify.  
  Proposed fix: 折线图，涵盖三个时期。按币未被花费的时长分组，显示各组所含比特币中每年被花费的比例。纵轴每格增加 10 个百分点。对于四至八年未被花费的币，2013–16年每年约为 2%，2022–25年每年为 22%。
- **F17** (critical, segment 278): “相差十倍” specifies a tenfold multiplier, whereas “jumps by ten” reads as a ten-unit step. The translation also adds “约” to the 22% figure, which the English does not separately qualify.  
  Proposed fix: 折线图，涵盖三个时期。按币未被花费的时长分组，显示各组所含比特币中每年被花费的比例。纵轴每格增加 10 个百分点。对于四至八年未被花费的币，2013–16年每年约为 2%，2022–25年每年为 22%。
- **F18** (critical, segment 299): “低于零表示更少” does not say what is lower and can be read as a smaller amount of bitcoin. The chart shows a lower spending frequency for coins of the same age.  
  Proposed fix: 低于零表示该组的币被花费的频率低于2013–16年同龄的币。
- **F19** (major, segment 300): “就按实际币龄构成算出花费速度” reads as an instruction for calculating the line. The caption should say what the line represents: the spending velocity that would have resulted from the change in age mix alone, under the stated condition.  
  Proposed fix: 灰色虚线是第一种比较：如果各币龄的币仍按2013–16年的频率被花费，仅币龄构成的变化会带来怎样的花费速度。
- **F20** (critical, segment 302): “这两种解释都相符” presents older coins and less spending at each age as two separately compatible explanations. The English says the results are consistent with both contributing and that the evidence does not settle their relative shares.  
  Proposed fix: 就被转移的比特币数额而言，结果与币龄增长和各币龄的花费减少共同造成降幅的解释相符，但证据尚不能确定两者各能解释多少降幅。

## Could not verify

- The supplied excerpts do not establish where each required first-use gloss appears, including the gloss for 币 as a separate piece of bitcoin.
- The exact linked Chinese headings for “Methods and full results” and “Validation limits” are not supplied, so their wording in segments 59 and 118 cannot be checked against the headings themselves.
- In segments 118 and 201, the English does not unambiguously establish whether “larger” means the larger coin-size group or the higher residual among the other two groups. The Chinese chooses the higher residual; the test definition or results table is needed to verify the comparator for +0.22.
- The chart is not supplied for segments 270 and 278. The proposed axis wording follows the ordinary additive reading of “jumps by ten”; the rendered axis would establish whether the English intended a tenfold step instead.
