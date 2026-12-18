# Translation review: /zh/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2cc03e2b5e4681a218ec71ca33b70e11f833ed9806f8cbfb7e50f088ac9d6508`; 35772 tokens in, 9310 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish the coins studied from outputs generally, make clear that annual turnover is a rate for a whole size band, and state the H2 decision rule as a ratio rather than an absolute difference. Several passages also need clarification to preserve the study’s methodological limits.

## Findings

- **F1** (major, segment 1): “金额较大的比特币输出” broadens “big bitcoin coins” to transaction outputs generally. The study defines a coin as an eligible spendable output, not just any output.  
  Proposed fix: 在比特币中，大额币周转更快，但差距已缩小
- **F2** (major, segment 2): “比特币输出” and “大额输出” make the question and finding sound as though they cover outputs generally rather than the coins defined in the study.  
  Proposed fix: 在比特币中，币的金额能预测其移动频率吗？2014–2025 年，大额币的周转快得多，但差距已从约 54 倍缩小到 2023–25 年的 6.5 倍。
- **F3** (major, segment 4): “金额较大的比特币输出” replaces the study’s defined unit, “coin,” with the broader category of transaction outputs.  
  Proposed fix: 在比特币中，大额币周转更快，但差距已缩小
- **F4** (critical, segment 13): “100 BTC 及以上的币每年被花费 18 次” reads as a repeat-spending count for the coins themselves. The 18, 17 and 74 are annual turnover rates for the entire band, relative to the amount it holds.  
  Proposed fix: <b>迄今未回到此前的高位：</b>按 2026 年截至12月8日的数据折算，100 BTC 及以上一档的年周转率为 18 次，接近 2023–25 年（17），远低于 2020–22 年（74）。
- **F5** (critical, segment 76): In “2014–19 年的每年 44 次、2020–22 年的 74 次，降到 17 次,” only 44 is explicitly marked as annual. The other figures can be read as period totals, although all three are annual turnover rates for the band.  
  Proposed fix: 而最大的金额档，即 100 BTC 及以上一档，年周转率从 2014–19 年的 44 次、2020–22 年的 74 次，降至 2023–25 年的 17 次。
- **F6** (critical, segment 142): “个人持有者” narrows “individual holders” to private individuals, as opposed to institutions. The English leaves open whether the change reflects the behavior of holders considered individually, regardless of who they are.  
  Proposed fix: 但这项拆解无法说明是谁造成了这两种变化，因此仍无法判断这一变化是否反映了单个持有者的行为。
- **F7** (major, segment 144): “持有较多币的实体” can be read as referring to entities with a larger number of transaction outputs, because that is how this page defines “币.” The cited study’s comparison is between entities with larger and smaller holdings, not between output counts.  
  Proposed fix: 发现，在根据数据推定的实体中，持币量较大的实体，其所持的币流转得更快。
- **F8** (critical, segment 231): “在各时期之间相差 ≥ 2” states an absolute difference and can imply a condition on every pair of periods. H2 instead requires the lower bound of the 95% interval for the largest period ratio divided by the smallest to be at least 2.  
  Proposed fix: H2 时期依赖性：用 b1–b8 的 ln 周转率拟合斜率，再将斜率乘以 7 后取 exp，得到各时期最大金额档与最小金额档的拟合周转率之比。各时期比值的最大值除以最小值，其 95% 区间下界须 ≥ 2。
- **F9** (major, segment 242): “只能对齐到截止日期之前的十一月” blurs the distinction between the last month through which the figures could be aligned and the study’s later cutoff, which the figures could not match.  
  Proposed fix: 2026 年的 10,000+ BTC 数据只能对齐到 11 月底，无法对齐至分析截止日，因此本页不列出这些币在 2026 年的花费占比或币龄。
- **F10** (critical, segment 248): “每个档位和每个 UTC 日累计创建减去花费” can be read as net creation within each day. The stock is the running balance as of each UTC day, not that day’s net flow.  
  Proposed fix: <b>存量：</b>对每个档位，按截至各 UTC 日的累计创建量减去累计花费量计算，分别以币数和 sats 数表示。
- **F11** (major, segment 283): “标准化为……交易类型构成” reads as though mean age is converted into a transaction mix. The pooled mix is the common reference used to standardize the mean ages.  
  Proposed fix: 测量：按金额档计算被花费时的价值加权平均币龄（天），并以合并 2014–2025 年数据所得的交易类型构成为共同基准，对各档进行标准化（简单单输入、简单、多输入、批量、合并、铭文、其他）。
- **F12** (major, segment 296): “这只是花费一侧” can be read as the sender’s side of a transaction. The limitation is that the check analyzes spent coins only, not the stock used to calculate turnover.  
  Proposed fix: 这里只分析被花费的币，不分析存量；本研究的主要指标是周转（流量 ÷ 存量），这里没有重新计算该指标。

## Could not verify

- The rendered charts and any table cells not included in the segment list; only the supplied captions, labels and values could be checked.
