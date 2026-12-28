# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `11be29cfacd8125c70c626fb4d3ba02a0bfa4623c91c7fb5c000343c791bf8c4`; 13348 tokens in, 4889 out; about $0.08.

Segments reviewed this round: [76, 95, 106, 132, 135, 299, 312, 315, 365, 370] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation introduces a claim about the sender’s habitual currency, blurs some of the distinctions between counts and amounts, and makes the role of the placebo comparisons less clear.

## Findings

- **F1** (major, segment 76): “发送者惯用的货币单位” introduces habitual currency use. The English contrasts the tool’s default currency with the sender’s, without saying what currency the sender habitually uses.  
  Proposed fix: 所以，某个按美元计为整额的金额，可能反映的是工具默认采用的货币，而不是发送者默认采用的货币。
- **F2** (major, segment 95): “欧元看起来仍然最强” can be read as a claim about the strength of the euro itself. What still looked strongest after the correction was the euro signal.  
  Proposed fix: 校正这一点后，欧元的信号看起来仍然最强。
- **F3** (critical, segment 132): “以各自金额档内统计的全部金额为分母” can mean dividing by the sum of the bitcoin amounts. The denominator for each rate is the number of amounts counted in that size bin.  
  Proposed fix: 这两个比率的分母分别是各自金额档内纳入统计的金额个数。
- **F4** (major, segment 135): “用作对照” drops the specific role of the 16 currencies: they are placebo comparisons, not simply other currencies used for comparison.  
  Proposed fix: 高于全部 16 种安慰剂对照货币各自的估计值，也高于 0.1 个百分点的下限
- **F5** (major, segment 299): “对照估计值” does not distinguish the null benchmarks in the rule from the placebo range used in exploration. Both phrases currently read as generic comparisons.  
  Proposed fix: 将“高于全部 16 项对照估计值”改为“高于用作零效应参照的全部 16 个对照值”；将“落在对照估计值的范围内”改为“落在安慰剂对照值的范围内”。
- **F6** (major, segment 299): “背景清晰的整额位置” can sound like a description of a chart. The English describes which round points the stricter measure counted: those whose background level could be clearly judged.  
  Proposed fix: （只统计能清楚判断其背景水平的整额点）
- **F7** (major, segment 312): In the standalone alt text, “欧元整额按同样方式计算” leaves the plotted quantity implicit, and “超出偶然预期的个数” can imply that the euro values were always above zero. The English gives only an upper bound for the euro line.  
  Proposed fix: 按欧元计为整额的情况与偶然预期相比，每 100 个这样的金额中，两者的个数之差始终低于 0.4；2020 年至 2022 年的欧元估计值不够可靠。
- **F8** (major, segment 315): In the standalone alt text, “欧元整额按同样方式计算” leaves the plotted quantity implicit, and “超出偶然预期的个数” can imply that the euro values were always above zero. The English gives only an upper bound for the euro line.  
  Proposed fix: 按欧元计为整额的情况与偶然预期相比，每 100 个这样的金额中，两者的个数之差始终低于 0.4；2020 年至 2022 年的欧元估计值不够可靠。
- **F9** (major, segment 365): “笔数” and “金额笔数” suggest counts of transactions or payments. The bars count amounts, and the denominator is the number of amounts counted in the same size range.  
  Proposed fix: 图中每个条形表示：在该金额档内，按美元计为整额的金额比偶然预期多出多少个，再用这个差值除以该档内纳入统计的金额个数。
- **F10** (critical, segment 365): “0.04 是……算出的比率” can be read as a decimal proportion of 0.04 (4%). The figure refers to 0.04 per 100 amounts in the $30,000-and-up range, as specified in segment 132.  
  Proposed fix: 图中 30,000 美元及以上一档的 0.04，表示该档每 100 个金额中，按美元计为整额的比偶然预期多 0.04 个，并不是大额整额金额的个数。
- **F11** (major, segment 370): “发送者惯用的货币单位” introduces habitual currency use rather than keeping the comparison between the tool’s default currency and the sender’s.  
  Proposed fix: 所以，某个按美元计为整额的金额，可能反映的是工具默认采用的货币，而不是发送者默认采用的货币。
- **F12** (major, segment 370): “批量处理” could mean generic data processing rather than combining transfers in one Bitcoin transaction, and “交易所的提款规则” can suggest withdrawing cash rather than bitcoin from an exchange.  
  Proposed fix: 找零、扣除手续费、批量转账（将多笔转账合在一笔交易中）以及交易所的提币规则，都可能改变哪些金额会出现，但数据没有显示这些变化的方向。

## Could not verify

Nothing listed.
