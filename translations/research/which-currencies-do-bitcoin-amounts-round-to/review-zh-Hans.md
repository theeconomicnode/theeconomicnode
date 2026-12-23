# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `23eb2d1189189b74833f5396c3d38f70a8c30f2c7e107deaa896c0410922957f`; 15551 tokens in, 8284 out; about $0.11.

Segments reviewed this round: [6, 23, 76, 95, 106, 122, 132, 135, 141, 148, 152, 160, 193, 199, 299, 300, 312, 315, 330, 347, 365, 366, 370, 395] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. Several passages change what was measured, what a test required, or what the evidence can establish. The corrections also restore the cited study’s date range and make the chart alt text clear about what is counted per 100 amounts.

## Findings

- **F1** (major, segment 6): “最初是按哪种货币设定的” makes the limitation about how someone originally set the amount. The English says only that a single amount cannot identify its currency. “我们找的有五种” also leaves unclear that the authors looked for a separate mark for each currency.  
  Proposed fix: 仅凭一笔金额，无法确定它对应哪种货币。但记录是公开的，任何人都可以去找这种印记。我们找了五种货币各自的印记：美元、欧元、日元、英镑和人民币。
- **F2** (major, segment 23): “用哪种货币单位表示金额” asks how people express amounts, not which unit they use to work them out. The distinction matters here because the preceding sentence already states how amounts are recorded.  
  Proposed fix: 所以，人们用哪种货币单位来计算金额，这个关于任何货币的基本问题，只能从线索中推断。
- **F3** (major, segment 76): “发送者惯用的货币” introduces a claim about the sender’s habitual currency use. The English does not say that the sender habitually uses a particular currency.  
  Proposed fix: 所以，一笔按美元计为整额的金额，可能反映的是工具默认使用的货币，而不是发送者使用的货币。
- **F4** (major, segment 95): “把它近期的规律放回了” implies that the stricter check moved the pattern back into a range it had previously occupied. The English reports where the stricter check placed the recent pattern, not a return to that range.  
  Proposed fix: 后来在探索阶段进行的一项更严格的检验显示，欧元近期的模式落在偶然波动会产生的范围内。
- **F5** (critical, segment 106): “被转移到另一个地址” narrows the definition of spending to transfers to a different address. The English does not exclude spending that sends bitcoin back to the same address.  
  Proposed fix: 被花费（即在比特币区块链上被转移，不一定是支付）
- **F6** (critical, segment 106): The bracketed translation replaces the cited study’s explicit “2014–25” with “在研究所涵盖的年份里”. A reader of the Chinese title no longer sees the period.  
  Proposed fix: [2014–25 年，比特币中的大额币更常被花费，但近来差距有所缩小]
- **F7** (critical, segment 132): “均以相应档内所有符合条件的输出为分母” adds an explicit eligibility-based denominator definition. The English states only that the two figures are rates within their respective size bins.  
  Proposed fix: 这两个数值都是各自金额档内的比率。
- **F8** (critical, segment 135): “16 个对照汇率” makes the 16 refer to individual exchange rates. The English counts placebo currencies, whose estimates are the comparators.  
  Proposed fix: 高于全部 16 种安慰剂货币各自的估计值，也高于 0.1 个百分点的下限
- **F9** (major, segment 141): “美元兑另一种货币的汇率接近整数” narrows the caveat to integer rates quoted in one direction. The English refers more generally to a rate near a round ratio to the dollar.  
  Proposed fix: 当某种货币与美元的兑换比例接近一个简单比值时，这一点尤为重要，例如欧元在 2022 年与美元接近平价时。
- **F10** (critical, segment 148): “当天的收盘价和汇率” specifies closing prices, a timing convention not stated in “the day’s rates”.  
  Proposed fix: 每个金额至少为 1,000 sats 且不属于数据（OP_RETURN）输出的输出，均按当天的汇率换算，并按换算结果落入的整额附近区间计数。
- **F11** (critical, segment 152): “用你自己的价格和汇率文件” can be read as allowing independently chosen input files. The English says to use your own copy of the price and rate files, not substitute different inputs.  
  Proposed fix: 所以，可以用研究包重建分析；如果您有这些价格和汇率文件的副本，也可以在全节点上重新运行提取过程。
- **F12** (major, segment 193): “虚假信号” identifies the estimator artefact as a false signal. The English gives the known artefact as the reason not to interpret the value, without specifying its form.  
  Proposed fix: 不作解读（估计方法造成的已知伪象，见方案）
- **F13** (major, segment 199): “虚假信号” identifies the estimator artefact as a false signal. The English gives the known artefact as the reason not to interpret the value, without specifying its form.  
  Proposed fix: 不作解读（估计方法造成的已知伪象，见方案）
- **F14** (critical, segment 299): “区间完全高于零” adds a whole-interval requirement that “above zero” does not specify. “零基准” also makes the 16 comparison results sound like fixed zero baselines, even though they are distinct from the zero threshold.  
  Proposed fix: 满足特征规则（高于零、高于全部 16 项对照估计值，且至少达到下限）
- **F15** (critical, segment 299): “在探索样本之外、用于正式分析的数据中” replaces “on the full data” with an explicitly restricted sample definition. This sentence does not specify that exclusion.  
  Proposed fix: 在完整数据中，这一结果成立，约为美元水平的十三分之一。
- **F16** (major, segment 300): “高于全部零基准” can be read as comparison with fixed zero values rather than with the estimates from the null comparisons.  
  Proposed fix: 高于全部对照估计值，但略低于 0.1 个百分点的下限，因此不判定为特征。
- **F17** (major, segment 312): In standalone alt text, “高于预期” leaves the reference unclear, and “低于 0.4 笔” gives the euro figure as a count unless the reader reconstructs its denominator from “同一尺度”. Both lines use the same per-100 scale for amounts in the chart.  
  Proposed fix: 图表按年显示 2020 年至 2026 年 11 月期间低于 10,000 美元的比特币金额。美元整额一线每年都明显高于零：每 100 笔这类金额中，按美元计为整额的比偶然预期多 1.9 至 3.2 笔。按同样方式计算，欧元整额与偶然预期的差值始终低于每 100 笔 0.4 笔；2020 年至 2022 年的欧元估计值太不稳定，不能采信。
- **F18** (major, segment 315): In standalone alt text, “高于预期” leaves the reference unclear, and “低于 0.4 笔” gives the euro figure as a count unless the reader reconstructs its denominator from “同一尺度”. Both lines use the same per-100 scale for amounts in the chart.  
  Proposed fix: 图表按年显示 2020 年至 2026 年 11 月期间低于 10,000 美元的比特币金额。美元整额一线每年都明显高于零：每 100 笔这类金额中，按美元计为整额的比偶然预期多 1.9 至 3.2 笔。按同样方式计算，欧元整额与偶然预期的差值始终低于每 100 笔 0.4 笔；2020 年至 2022 年的欧元估计值太不稳定，不能采信。
- **F19** (critical, segment 365): “30,000 美元以上” conventionally includes exactly 30,000 in formal Chinese. The English first says “above $30,000” and then uses the inclusive “from $30,000 up” for the 0.04 figure.  
  Proposed fix: 超过 30,000 美元时则接近零。
- **F20** (major, segment 365): “97% 在最小的范围” can refer to the narrowest interval. The English attributes 97% of the excess count to the lowest amount range.  
  Proposed fix: 全部超出偶然预期的笔数中，97% 来自最低金额档。
- **F21** (major, segment 366): “产生虚假的欧元整额信号” says the method produces a false euro-round signal. The English says a known method artefact makes those years’ euro values uninterpretable.  
  Proposed fix: 欧元在 2020 至 2022 年的数值以空心点标出，不能解读，因为所用方法在这些年份的欧元结果中会留下已知的伪象。
- **F22** (major, segment 370): “发送者惯用的货币” introduces habitual currency use where the English contrasts the tool’s currency with the sender’s.  
  Proposed fix: 所以，一笔按美元计为整额的金额，可能反映的是工具默认使用的货币，而不是发送者使用的货币。
- **F23** (critical, segment 395): “均不改变” reports that the checks did not change the outcome. “None can change” states a procedural limit: the exploratory checks cannot change it.  
  Proposed fix: ；这些检验都不能改变研究结果。

## Could not verify

- The chart legend was not provided, so the precise referent of the isolated label “Real” in segment 347 could not be verified.
- The linked study’s Chinese title was not provided separately, so its exact match to the bracketed title in segment 106 could not be verified.
