# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a03b43b738f15088f8c8c2c5b8509ecd2b5063c0a605a376027aa9d6f9603803`; 14913 tokens in, 7582 out; about $0.11.

Segments reviewed this round: [6, 23, 76, 95, 106, 132, 135, 141, 148, 152, 193, 199, 299, 300, 312, 315, 365, 366, 370, 395] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation still obscures what some rates count and what they use as a denominator, makes the full-data euro result ambiguous, and omits the date range from a translated study title.

## Findings

- **F1** (major, segment 76): “发送者使用的货币” can mean the currency actually sent. The English contrasts the tool’s default currency with the sender’s own default unit.  
  Proposed fix: 因此，一笔按美元计为整额的金额，可能反映的是工具默认采用的货币单位，而不是发送者惯用的货币单位。
- **F2** (critical, segment 95): “美元能兑换的外币金额” leaves the dollar quantity unspecified. The examples are exchange rates per dollar, not just foreign-currency amounts near round figures.  
  Proposed fix: 许多看似信号的现象，是因为每美元可兑换的外币金额接近整额，例如每美元约合 20 墨西哥比索或 1 瑞士法郎。
- **F3** (critical, segment 106): “在研究所涵盖的年份里” drops the cited study title’s explicit 2014–25 period.  
  Proposed fix: <span class="muted">相关研究：<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 年，比特币中的大额币更常被花费，但近来差距有所缩小]。</span>
- **F4** (critical, segment 132): “在整额低于 3,000 美元这一档” can make the bin sound restricted to round amounts. Both rates use all counted amounts in their respective size bins as the denominator.  
  Proposed fix: 美元整额的额外占比，在低于 3,000 美元的金额档内为 2.81%，在 30,000 美元及以上的金额档内为 0.04%（相差 2.77 个百分点，2.59 至 2.94 个百分点）；两个比率均以各自金额档内统计的全部金额为分母。
- **F5** (major, segment 135): “安慰剂货币” reads like a type of currency rather than a set of comparison currencies, and “没有任何单元格符合该规则” refers to spreadsheet cells rather than the groups evaluated.  
  Proposed fix: 高于用作对照的全部 16 种货币各自的估计值，也高于 0.1 个百分点的下限；日元、英镑和人民币均无任何分组符合该规则。
- **F6** (critical, segment 299): “欧元的额外占比” can be read as a share of euro use rather than the excess share of bitcoin amounts that were round in euros. After the sentence about the stricter measure, “这一结果成立” also leaves it unclear whether the full-data result met the rule or reproduced that stricter check.  
  Proposed fix: <b>2023–26 年的欧元：</b>在低于 10,000 美元的比特币金额中，按欧元计为整额的金额，其额外占比符合特征判定规则（高于零、高于全部 16 项对照估计值，且至少达到下限）。在 1% 样本上探索时，该指标的一个更严格的版本（只计算背景清晰的整额位置）得出的欧元估计值落在对照估计值的范围内，所以我们原先预期欧元可能无法满足该规则。在完整数据中，欧元满足了该规则，其整额金额的额外占比约为美元相应数值的十三分之一。这是描述性的次要结果，不是确认性检验；更严格的版本没有在确认数据上重新运行。
- **F7** (critical, segment 312): In standalone alt text, “每 100 笔” and especially the abbreviated “每百笔” can be read as counts of transactions. The chart counts bitcoin amounts. “美元整额一线” also does not clearly identify the plotted line.  
  Proposed fix: 图表按年显示 2020 年至 2026 年 11 月期间低于 10,000 美元的比特币金额。代表美元整额的线每年都明显高于零：每 100 个这样的金额中，按美元计为整额的比偶然预期多 1.9 至 3.2 个。欧元整额按同样方式计算，每百个金额中超出偶然预期的个数始终低于 0.4；2020 年至 2022 年的欧元估计值太不稳定，不能采信。
- **F8** (critical, segment 315): In standalone alt text, “每 100 笔” and especially the abbreviated “每百笔” can be read as counts of transactions. The chart counts bitcoin amounts. “美元整额一线” also does not clearly identify the plotted line.  
  Proposed fix: 图表按年显示 2020 年至 2026 年 11 月期间低于 10,000 美元的比特币金额。代表美元整额的线每年都明显高于零：每 100 个这样的金额中，按美元计为整额的比偶然预期多 1.9 至 3.2 个。欧元整额按同样方式计算，每百个金额中超出偶然预期的个数始终低于 0.4；2020 年至 2022 年的欧元估计值太不稳定，不能采信。
- **F9** (critical, segment 365): “是该比率的 38%” leaves the reference rate implicit, and “是 42%” can be read as an absolute rate. Both are percentages of the rate in the under-$3,000 bin. “全部超出偶然预期的笔数” also fails to distinguish clearly between the sum of the excess counts and the total count of round amounts.  
  Proposed fix: 该比率在低于 3,000 美元的金额档内最高；3,000 至 10,000 美元档和 10,000 至 30,000 美元档的比率，分别是最低金额档比率的 38% 和 42%；超过 30,000 美元时则接近零。把各档比偶然预期多出的金额个数加总，其中 97% 来自最低金额档。30,000 美元及以上一档的 0.04 是以该档内统计的全部金额为分母算出的比率，不是大额整额金额的个数。
- **F10** (major, segment 370): “发送者使用的货币” can mean the currency actually sent rather than the sender’s default unit.  
  Proposed fix: 因此，一笔按美元计为整额的金额，可能反映的是工具默认采用的货币单位，而不是发送者惯用的货币单位。
- **F11** (major, segment 370): “不同的钱包时代” is an opaque literal translation, and “交易类型的构成” narrows the general mix of transactions to a breakdown by type.  
  Proposed fix: 在钱包演变的不同阶段，手续费水平和交易构成也可能不同；这一点我们也没有检验。

## Could not verify

- Whether the supplied segments contain the first use of each loanword on the page, since the intervening segments were not supplied.
