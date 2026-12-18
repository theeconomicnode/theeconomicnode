# Translation review: /zh/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f7b622df567c6660e37d811b474a562fab1df0f2cbe23fe16650414d24b4b21b`; 37207 tokens in, 9610 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish individual coins from arbitrary bitcoin amounts in the headline and summaries, preserve the strength of the cited evidence, and clarify several numerical references and validation limits.

## Findings

- **F1** (major, segment 1): “小额比特币” can mean any small amount of bitcoin. The finding concerns individual coins classified by their own amounts, not small transfers or payments.  
  Proposed fix: 比特币的小额输出更常转移，但比特币整体转移得更少
- **F2** (major, segment 2): “小额比特币（低于 0.01 BTC）” does not make clear that the cutoff applies to each coin, not to the amount moved in a transaction.  
  Proposed fix: 与 2013-16 年的同币龄输出相比，单个金额低于 0.01 BTC 的比特币输出现在更常被花费。比特币整体被花费得更少；这一降幅有多少仅由币龄构成变老所致，目前尚无定论。
- **F3** (major, segment 4): “小额比特币” again leaves the unit of observation unclear: the headline refers to small individual coins, not arbitrary small amounts.  
  Proposed fix: 比特币的小额输出更常转移，但比特币整体转移得更少
- **F4** (major, segment 8): “小额比特币被花费的频率” can be read as the frequency of small-value spending. The comparison is between individual small coins and historical coins of the same age.  
  Proposed fix: <b>比特币的小额输出比过去同币龄的输出更常被花费，而比特币整体被花费得更少；这一降幅有多少仅由币龄构成变老所致，目前尚无定论。</b>
- **F5** (major, segment 22): “但这部分是因为币变老了” reads as attributing an unspecified ‘part’ to aging. The English says aging partly explains the decline in spending frequency just reported.  
  Proposed fix: 但这一降幅有一部分是因为币龄构成变老了。
- **F6** (critical, segment 61): In “年率会从 0.79 降到 0.60，约为实际降幅的 54%”, the percentage can attach to the resulting rate. The 54% is the modeled decline as a share of the observed decline, not the rate of 0.60.  
  Proposed fix: 那么年率会从 0.79 降到 0.60；这一降幅约为实际降幅的 54%。
- **F7** (critical, segment 100): “截至各期初累计创建的全部比特币” adds an explicit date cutoff to the comparison. The English says “all the bitcoin ever created” without specifying that cutoff in this sentence.  
  Proposed fix: 因此，从 2010 年起，每个期初总量都仍计入 352,633 BTC 已不复存在的比特币，使期初总量超过了已创建的比特币总量。
- **F8** (critical, segment 124): “研究表明” presents the cited work as showing the conclusion. The English “suggests” is more tentative.  
  Proposed fix: 将币追踪至交易所的研究提示，链上的大部分转移可能属于这类情况：
- **F9** (major, segment 154): “不识别任何地址、交易或持有者” reads as a claim about what the researchers identify during analysis. In context, the English is describing what the published results disclose.  
  Proposed fix: 公布的结果不会指明任何具体地址、交易或持有者。
- **F10** (critical, segment 178): “F 后期 ÷ 前期” leaves the denominator unclear. H2 divides the later value of F by the earlier value of F; it does not divide by a time period.  
  Proposed fix: H2：后期的 F ÷ 前期的 F 为 0.82（0.68–0.99；门槛 0.75）
- **F11** (major, segment 178): “用四个季度的自助法区块” can be read as bootstrapping just four quarters in total. The sensitivity check uses four consecutive quarters in each resampling block.  
  Proposed fix: 而在自助法重抽样中以连续四个季度为一组时，下限降至 0.042（尚无定论）。
- **F12** (critical, segment 183): “存量总额没有在每个季度起点与发行量进行核对” can imply that the check was not performed at those times. The limitation is that each quarter-start stock total had not been checked against issuance for that point in time.  
  Proposed fix: 发布前，未将各季度的期初存量总额与截至该季度起点的发行量核对；发布后进行的这项核对发现，加载程序漏扣了 2009 年发生的花费。
- **F13** (critical, segment 184): “其他设定和区间……并不是新的历史数据” says that specifications and intervals are not themselves historical data. The disclosure is that those were the only new elements of the run: it did not use new historical data.  
  Proposed fix: 本次运行新增的是替代设定和区间，并未使用新的历史数据。

## Could not verify

- Segment 100: The placement of “more than all the bitcoin ever created” leaves its attachment open in isolation. The fix follows segments 178, 228 and 289 in applying the comparison to the stock totals, not to the 352,633 BTC alone.
- Segment 193: The English syntax appears to assign the 0.74-to-0.54 change to switching from exact dating to the bin-start proxy. The translation follows the correction history, which assigns 0.74 to the proxy and 0.54 to exact quarter starts. The intended reading of this sentence needs confirmation.
- Segment 305: It is unclear which alternatives “the ones never tested” refers to, because the preceding wording describes the alternatives as already run and recorded. The translation preserves that ambiguity.
