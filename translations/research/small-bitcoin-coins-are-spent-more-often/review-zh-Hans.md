# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `17e61c411498c024e2cd3bc0fa9f59da1bc051116587755b257c9362e75e2241`; 36609 tokens in, 10220 out; about $0.09.

## Verdict

Only after the fixes below. In particular, the translation needs to preserve the change in the aging result’s formal status, distinguish amounts moved on-chain from transaction counts or trading volume, and make clear which age grouping the shaded intervals represent.

## Findings

- **F1** (major, segment 86): “阴影：95% 区间，主要定义” leaves “主要定义” unattached. The shaded interval applies to the study’s main age grouping, not to all three rows.  
  Proposed fix: 点：三个基期。阴影：主要币龄分组方式下的 95% 区间。
- **F2** (major, segment 92): “阴影：95% 区间，主要定义” does not tell readers which of the chart’s age groupings the interval applies to.  
  Proposed fix: 点：三个基期。阴影：主要币龄分组方式下的 95% 区间。
- **F3** (major, segment 95): “分组方式对新币影响最大” reads as an effect on newly created coins themselves. The English says the grouping choice matters most when grouping younger coins, as reflected in the estimate.  
  Proposed fix: 对估计值影响最大的是币龄较短的币如何分组。
- **F4** (critical, segment 98): “但这一占比究竟有多大，仍无定论” presents continuing uncertainty about the exact share. “The result became unresolved” reports a change in the test verdict after the correction.  
  Proposed fix: 当我们精确统计每个期间开始时存在哪些币之后，这一占比估计降至约一半，而币龄变老是否解释了至少一半的放缓，变得无法判定。
- **F5** (critical, segment 104): “2022–25年约 22%” adds an approximation to 22%; this chart description explicitly qualifies 2% but gives 22% without a qualifier.  
  Proposed fix: 币龄四至八年的币：2013–16年每年约 2%，2022–25年每年 22%。
- **F6** (critical, segment 112): “2022–25年约 22%” adds an approximation to 22%; this chart description explicitly qualifies 2% but gives 22% without a qualifier.  
  Proposed fix: 币龄四至八年的币：2013–16年每年约 2%，2022–25年每年 22%。
- **F7** (major, segment 123): “约 90% 的链上交易量” can be read as a share of the number of transactions or as trading volume. The estimate concerns the amount of bitcoin moved on-chain.  
  Proposed fix: 比特币在链上转移的总金额中，约 90% 与具有经济意义的交易无关。
- **F8** (critical, segment 132): “这一占比究竟有多大，仍无定论” makes the correction sound as though it left the precision of the estimate unsettled. In the English, the correction changed the result from support for aging explaining most of the slowdown to an unresolved result.  
  Proposed fix: 第一次运行显示，放缓主要来自币变老；精确统计每个期初存在哪些币之后，币龄变老所解释的占比估计降至约一半，是否至少解释了一半也变得无法判定。
- **F9** (critical, segment 148): “这一占比究竟有多大，仍无定论” replaces the change in the result’s status with continuing uncertainty about the exact share.  
  Proposed fix: 精确统计每个期初存在哪些币之后，由币龄变老解释的占比估计从约四分之三降至约一半，是否至少解释了一半也变得无法判定。
- **F10** (major, segment 159): “周转上升” leaves open whether the increase was in turnover volume or in the turnover rate. The linked study measures turnover relative to the stock in each size class.  
  Proposed fix: 2022 年之后最小几档币的周转率上升，与小额币的花费频率高于其币龄所预测的水平，是同一个变化吗？
- **F11** (major, segment 209): “（报告）” reads as a noun naming a report, rather than as a status label saying the figures for this window are reported.  
  Proposed fix: 2020–22年（已报告）
- **F12** (major, segment 217): “基期风险率和构成汇总了各基期季度的存量和花费” makes the rates and mix sound like summaries of the quarterly figures. The English specifies that the underlying stock and spends are pooled across quarters to compute the reference parameters.  
  Proposed fix: 先汇总基期各季度的存量和花费，再计算基期风险率和币龄构成。
- **F13** (major, segment 226): “约 90% 的链上交易量” and “具有经济意义的交易量中约 75%” can be read as percentages of transaction counts. The first denominator is the total amount moved on-chain; the second is the amount tied to economically meaningful transactions.  
  Proposed fix: 链上转移的比特币总金额中，约 90% 与具有经济意义的交易无关；与这类交易有关的转移金额中，约 75% 与交易所或类似中介有关
- **F14** (major, segment 289): “大部分链上交易量” can be read as referring to the number of transactions. The cited estimate is about the amount moved on-chain.  
  Proposed fix: &quot;区块链无法告诉我们的事&quot;中的一句话现在引用了他们的估计：链上转移的比特币总金额中，大部分与具有经济意义的交易无关。
- **F15** (major, segment 301): “每个已读来源现在也说明了本研究的结果与它的关系” says the cited sources themselves now explain their relationship to this study. The change is to this study’s discussion of those sources.  
  Proposed fix: 本文现在也逐一说明本研究的结果与每项已读文献的关系（发布检查 29，显示在研究索引中）。

## Could not verify

- In segment 99, the English leaves the referent of “more than all the bitcoin ever created” ambiguous. The translation applies it to each starting total, which is consistent with segments 174, 224 and 285.
- In segment 189, the English wording makes the direction of the method change unclear. The translation assigns 0.74 to the bin-start proxy and 0.54 to the exact quarter-start count, which is consistent with segments 194–196 and 270.
- The supplied material does not establish whether the link text in segment 163 is the linked page’s official title or descriptive navigation text. The glossary’s bilingual-title rule applies if it is the official title.
