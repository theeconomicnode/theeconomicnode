# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d8ea530ee6319ff6ab0e4c1185cbcc184c2f0400b711abf6d6411a9f55940f2e`; 14696 tokens in, 8450 out; about $0.11.

Segments reviewed this round: [9, 12, 84, 101, 105, 192, 195, 201, 239, 240, 246, 252, 270, 278, 299, 300, 302] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation changes the strength of the 37%–60% finding, adds a causal question to the methods comparison, and supplies details about statistical comparisons and chart units that the English does not establish.

## Findings

- **F1** (critical, segment 101): The Chinese translation of the linked title omits “In 2014–25.” The period is visible in English but is missing from the Chinese title.  
  Proposed fix: Replace the bracketed translation with “[2014–25年，所含比特币数额较大的币被花费得更多，但近来差距缩小]”.
- **F2** (major, segment 101): “比过去同龄的币” explicitly supplies a past comparison group. This sentence of the English specifies that age is the same but does not name the comparison group.  
  Proposed fix: “本研究把现有币的币龄与各币龄的花费情况分开考察，发现币龄相同时，小额币更常被花费。”
- **F3** (critical, segment 105): The Chinese translation of the linked title omits “In 2014–25.”  
  Proposed fix: Replace the bracketed translation with “[2014–25年，所含比特币数额较大的币被花费得更多，但近来差距缩小]”.
- **F4** (major, segment 105): “被转移的比特币比以前更多” reads as an increase in the absolute amount transferred. “The rise in how much the smallest coin sizes move” does not specify whether the measure is an absolute amount or a share.  
  Proposed fix: “2022年之后，所含比特币数额最小的几组币在链上转移得更多。这与小额币被花费的频率高于按币龄推算的频率，是同一种变化吗？”
- **F5** (critical, segment 192): “花费速度为何长期下降” turns the application of age standardization to a measured long-run decline into an investigation of why it happened.  
  Proposed fix: “在我们读过的研究中，没有一项将基于参照的币龄标准化用于分析各季度期初已存在的合格输出的花费速度长期下降这一现象；该方法来自 <a href="https://doi.org/10.1080/01621459.1955.10501299">Kitagawa（1955）</a>。”
- **F6** (major, segment 192): “输出创建时间归定方式” limits “dating” to the assignment of output creation dates. The English does not identify which dates are assigned.  
  Proposed fix: Replace “结果对币龄分组和输出创建时间归定方式的敏感性” with “结果对币龄分组方式和日期判定方法的敏感性”.
- **F7** (critical, segment 201): “按每枚币每年的花费次数计” and “残差” specify a metric the English parenthesis does not name. “残差较高者” also resolves the ambiguous “larger of the other two” as the group with the higher residual rather than the larger coin-size group.  
  Proposed fix: Remove “按每枚币每年的花费次数计” and both uses of “残差”. Confirm the comparator before publication: if it is the higher result, use “（按年计，小额币的结果比另外两组中结果较高的一组高 +0.22，区间 +0.14 至 +0.33）”; if it is the larger coin-size group, use “（按年计，小额币的结果比另外两组中每枚币所含比特币数额较大的一组高 +0.22，区间 +0.14 至 +0.33）”.
- **F8** (critical, segment 201): “结果也就无法判定” says the result would be impossible to determine. “The result would have been unsettled” says that the alternative calculation would have left it unsettled.  
  Proposed fix: Replace “结果也就无法判定” with “结果也就仍未确定”.
- **F9** (critical, segment 239): “可能与……有关” weakens “may explain” to a possible association. “其中 37% 至 60%” also leaves it unclear whether the percentage refers to the decline or to the share transferred.  
  Proposed fix: “比特币每年被转移的比例下降，币未被转移的时间整体变长可能解释降幅的 37% 至 60%”
- **F10** (major, segment 240): “现有比特币年花费率” introduces a technical-sounding measure in a standalone subtitle. A reader cannot tell whether it means the share of bitcoin transferred, how often coins move, or how much people spend.  
  Proposed fix: “用 27 种方式按币未被转移的时间分组，估算比特币每年被转移的比例下降，有多大一部分可能由这些时间整体变长来解释。”
- **F11** (critical, segment 270): “纵轴每格增加十个百分点” commits to additive ten-percentage-point steps. “Jumps by ten at each gridline” does not explicitly say whether the steps are additive or tenfold; the two readings give materially different scales.  
  Proposed fix: Check the chart scale. If each step is tenfold, use “纵轴每往上一条网格线，刻度值就是下一条网格线的十倍”; retain “纵轴每格增加十个百分点” only if the gridlines are in fact ten percentage points apart.
- **F12** (critical, segment 278): “纵轴每格增加十个百分点” commits to additive ten-percentage-point steps. “Jumps by ten at each gridline” does not explicitly say whether the steps are additive or tenfold; the two readings give materially different scales.  
  Proposed fix: Check the chart scale. If each step is tenfold, use “纵轴每往上一条网格线，刻度值就是下一条网格线的十倍”; retain “纵轴每格增加十个百分点” only if the gridlines are in fact ten percentage points apart.
- **F13** (critical, segment 300): “仅币龄构成的变化” drops the direction of the change in both the estimate and the description of the dashed line. The English attributes the modeled effect specifically to the stock containing older coins, not to just any change in its age mix.  
  Proposed fix: “假如各币龄的币仍像2013–16年那样频繁地被花费，那么仅现有币的币龄整体变长就会解释约一半的降幅（范围 39% 至 96%）。橙色线是实际发生的情况。灰色虚线是第一种比较：在这一假设下，现有币的币龄整体变长时，每年会有多大比例的比特币被花费。”

## Could not verify

- Whether the axis in segments 270 and 278 uses additive or tenfold steps; the chart was not supplied.
- Whether “larger of the other two” in segment 201 refers to the larger coin-size group or to the group with the higher result, and whether the comparison is specifically between residuals.
- Whether the linked study’s measure in segment 105 is an absolute amount or a share, and which dates “dating” refers to in segment 192.
- Whether glossary terms are glossed at their first use on the full page; only selected segments were supplied.
