# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a983811119246f7be13f2e00ca012a4da7b9f9d23aca8ec216b1542aecc00acd`; 23393 tokens in, 10970 out; about $0.16.

Segments reviewed this round: [1, 4, 8, 11, 12, 13, 14, 15, 21, 23, 24, 25, 31, 32, 33, 40, 43, 48, 50, 53, 55, 61, 63, 66, 79, 82, 83, 87, 90, 95, 96, 101, 108, 131, 134, 136, 137, 140, 174, 182, 185, 188, 191, 243, 266, 269, 275, 277, 281, 284, 287, 290, 297, 298, 299, 301, 304, 309] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish fixed bitcoin increments from dollar-equivalent amounts, preserve the scope and status of several results, and state the study’s limitations without changing what the evidence can show.

## Findings

- **F1** (major, segment 11): “约值十美元的比特币单位” and “约值一美元的比特币单位” identify the two steps by their dollar values without making clear that the steps are fixed in bitcoin, not recalculated in dollars.  
  Proposed fix: 2025 年，小额币（价值低于 100 美元的单独一份比特币）折合美元后常为整额。这比金额恰为较大固定比特币单位（0.0001 比特币）整数倍的情形更常见，但采用较小的固定单位（0.00001 比特币）时，比特币整额同样常见。
- **F2** (major, segment 12): “频率，约为金额恰为约值十美元的比特币单位整数倍的两倍” grammatically compares a frequency with an amount. The two frequencies being compared should be explicit, and the bitcoin steps should be identifiable as fixed amounts.  
  Proposed fix: 在去年的小额币（价值较小的单独一份比特币）中，按美元计为整额的情形，约为金额恰为 0.0001 比特币整数倍的情形的两倍。金额恰为较小单位 0.00001 比特币整数倍的情形，则不比美元整额少见。
- **F3** (critical, segment 13): “相当于十美元” and “相当于一美元” make the increments sound pegged to exact dollar values. The 5.6% refers to multiples of a fixed bitcoin amount, not to multiples of whatever amount of bitcoin was worth exactly one dollar.  
  Proposed fix: 2025 年，按美元计为整额的占比，高于金额恰为 0.0001 比特币（约合十美元）整数倍的占比。小额金额中，5.6% 恰为 0.00001 比特币（约合一美元）的整数倍；按美元计为整额的占比并未超过这一比例。
- **F4** (major, segment 14): “大额币按比特币计为整额比按美元计为整额更常见” loses the specific reversal: the coarser bitcoin measure, which trailed dollars among small coins, led among large coins. The first sentence does not identify which bitcoin measure it means.  
  Proposed fix: 大额币的情况相反：即使采用较大的固定比特币单位，按比特币计为整额也比按美元计为整额更常见。2025 年，在小额币（价值低于 100 美元的单独一份比特币）中，美元整额的占比高于金额恰为 0.0001 比特币整数倍的占比，却不高于金额恰为 0.00001 比特币整数倍的占比。
- **F5** (major, segment 15): In “若改看约值一美元的比特币单位，两者同样常见”, “两者” could refer to the two bitcoin steps. The English compares the finer bitcoin step with dollar rounding.  
  Proposed fix: 若改用较小的固定单位 0.00001 比特币，金额恰为该单位整数倍的情形与美元整额同样常见。
- **F6** (critical, segment 21): “采用相当于一美元的比特币单位” makes the finer step sound dollar-pegged. “没有人用比特币计算” also obscures the point: bitcoin is the unit in which someone counts amounts, not a tool for doing calculations.  
  Proposed fix: 如果你听说没有人以比特币为单位计算金额，也不能凭整额下定论：以固定的 0.00001 比特币（约合一美元）为单位时，按比特币计为整额的占比仍高于按美元计为整额的占比。
- **F7** (critical, segment 23): The standalone chart text replaces “fine bitcoin steps” with “约值一美元的比特币单位”. Across the years shown, the fixed step did not consistently have that dollar value. This changes what the yearly shares appear to measure.  
  Proposed fix: 小额币（每枚为单独一份比特币）中，金额恰为 0.00001 比特币整数倍的占比：各年的数据，以及早期和近年各自的年均占比
- **F8** (critical, segment 31): “相当于十美元的比特币单位” can be read as a unit pegged to exactly ten dollars. The 10.9% is the share that fit a fixed bitcoin step.  
  Proposed fix: 大额金额中，10.9% 恰为 0.0001 比特币（约合十美元）的整数倍，0.4% 按美元计为整额
- **F9** (critical, segment 32): “相当于一美元的比特币单位” can be read as a unit pegged to exactly one dollar. The 12.2% is the share that fit a fixed bitcoin step.  
  Proposed fix: 2025 年按金额大小比较美元整额与比特币整额的占比；大额金额中，12.2% 恰为 0.00001 比特币（约合一美元）的整数倍
- **F10** (major, segment 40): “有一笔或两笔金额的交易，而不是……” does not clearly state that the three-or-more-input case is excluded even though it meets the one-amount condition. “有” also leaves it unclear whether the amounts are inputs or amounts the transaction produces.  
  Proposed fix: 简单交易是指产生一笔或两笔金额的交易，但将三个或更多输入合并为一笔金额的交易不计在内。
- **F11** (critical, segment 61): “无论哪种整额更常见” attaches “either way” to which rounding measure leads. The English limitation is that the result is not evidence for pricing in either currency.  
  Proposed fix: 因此，我们不把这一结果视为用美元定价或用比特币定价的证据。
- **F12** (critical, segment 79): “美元占比”“10,000 sats 占比” and “1,000 sats 占比” can be read as shares of dollar amounts or shares of outputs equal to exactly 10,000 or 1,000 sats. These results compare the net dollar-round share with shares whose amounts are exact multiples of the stated increments.  
  Proposed fix: 将结果段中的“美元占比”改为“美元整额净占比”；首次出现的“10,000 sats 占比”和“1,000 sats 占比”分别改为“金额恰为 10,000 sats 整数倍的输出占比”和“金额恰为 1,000 sats 整数倍的输出占比”，后续可简称为“按 10,000 sats 判据计算的占比”和“按 1,000 sats 判据计算的占比”。
- **F13** (critical, segment 87): “10,000 sats 占比” and “1,000 sats 占比” obscure that the shares count exact multiples, not just outputs of those exact amounts. “而不是排除逐个识别出的垃圾输出” can also suggest that spam outputs were identified individually but not excluded; the check excludes a date window without identifying outputs as spam.  
  Proposed fix: <b>成立（预先设定检验）：</b>简单交易中的小额输出里，2025 年和 2026 年按美元计为整额的净占比高于金额恰为 10,000 sats 整数倍的占比。金额恰为 1,000 sats 整数倍的占比从 2015–19 年到 2022–26 年下降。排除 2015 年 7 月至 9 月的数据（只按日期排除，并未识别哪些输出属于垃圾输出），或将比较起点设在 2016 年，这一下降依然存在。按 10,000 sats 判据计算的占比也下降了（描述性结果，不是检验）。大额输出按比特币计为整额的频率远高于按美元计为整额的频率。
- **F14** (critical, segment 90): “无法判断哪一方领先” drops the reported tie classification for 2023–24. “Tied” here can be retained without asserting exact numerical equality.  
  Proposed fix: 在平静日，简单交易中美元整额占比在 2020–22 年也领先，2023–24 年则判为持平。
- **F15** (critical, segment 96): “而不是排除逐个识别出的垃圾输出” can imply that individual spam outputs had already been identified. The exclusion was by date, not based on identifying spam.  
  Proposed fix: （只按日期排除，并未识别哪些输出属于垃圾输出）
- **F16** (major, segment 108): “这些数据无法识别它们” appears to refer to the token protocols themselves. The limitation relevant to this check is that the data cannot identify which outputs are token outputs.  
  Proposed fix: 小额输出数量上升的时间与代币协议相符，但凭这些数据无法识别哪些是代币输出。
- **F17** (critical, segment 131): After “未发布的内容：”, the translation states only that the authors cannot relicense the files. It does not directly disclose, as the English does, that the two price files themselves are not published.  
  Proposed fix: <b>未发布的内容：</b>两份价格文件。我们无权为这两份文件重新授予许可；<a href="/research/does-anyone-price-in-bitcoin/materials/#data">数据说明</a>介绍了如何重建它们。
- **F18** (critical, segment 134): “金额超出该网格后” makes the rule sound as if it applies past the upper end of a grid. The comparison is with the minimum eligible bitcoin amount: once an output reaches one full step, size alone does not determine whether it is an exact multiple.  
  Proposed fix: 金额达到 10,000 sats 后，是否恰为该单位的整数倍取决于金额的分布，而不只取决于金额大小；因此，大额输出并不会仅因金额大就更容易通过。
- **F19** (critical, segment 137): “扣除 0.01%” and “扣除 0.1%” can mean reducing the shares by those relative percentages. The adjustment subtracts those amounts directly from the respective shares, in percentage points.  
  Proposed fix: 方案按均匀随机分布的假设校正比特币整额占比：按 10,000 sats 判据计算的占比减去 0.01 个百分点，按 1,000 sats 判据计算的占比减去 0.1 个百分点。
- **F20** (critical, segment 174): “而不是排除逐个识别出的垃圾输出” can imply that individual spam outputs had already been identified. The exclusion was a calendar window only.  
  Proposed fix: （只按日期排除，并未识别哪些输出属于垃圾输出）
- **F21** (critical, segment 182): “与主要结果并列说明” replaces the specific disclosure that the 1,000-sat result appears next to the headline. A main result and a headline are not the same reference.  
  Proposed fix: 1,000 sats 判据的结果在标题旁一并说明
- **F22** (major, segment 185): “另一个独立的 AI 红队” implies that the first, technical-artefact review was also performed by an AI red team. The English identifies only the second review that way.  
  Proposed fix: 一次技术材料审查逐行核查了运行结果，随后，一个独立的 AI 红队对照方案、代码和运行结果审查了页面草稿。
- **F23** (major, segment 185): “按日划分层次” sounds like stratification by calendar date, not grouping days by how much the price moved. “钱包所用价格与区块纳入之间的时间差” also leaves the event ending the lag unclear: it is the transaction’s inclusion in a block.  
  Proposed fix: 将“按日划分层次并不能识别其中有多少可由波动来解释”改为“按日内价格波幅对日期分组，也无法确定这一低占比有多少可归因于波动”；将“钱包所用价格与区块纳入之间的时间差”改为“从钱包取价到相关交易被纳入区块的时间差”。
- **F24** (critical, segment 188): The standalone chart title uses “约值十美元” as the definition of the coarse bitcoin step across all years. The comparison is with a fixed bitcoin increment, whose dollar value varied over time.  
  Proposed fix: 逐年比较：每 100 枚小额币中，按美元计为整额的比金额恰为 0.0001 比特币整数倍的多多少枚
- **F25** (critical, segment 191): “2025 年全部日期里比特币领先” can be read as a lead on every individual day. “On all days” refers to the result calculated over all days together, as opposed to the calm-day subset.  
  Proposed fix: 按 1,000 sats 判据汇总 2025 年全部日期的数据时，比特币整额占比领先（未单独检验平静日）。
- **F26** (critical, segment 243): “最后一个观察年份，即2026年12月8日” equates a year with a date rather than naming the observation cutoff. “2021 年的天数太少” sounds like the whole year had too few days, not that too few days met the very-calm criterion. “无法判断哪一方领先” also drops the tie classification used for 2023–24.  
  Proposed fix: 将“持续”句改为“‘持续’只指领先延续到观察期最后一年（数据截至 2026 年 12 月 8 日），并不说明此后年份的情况。”将“2021 年的天数太少无法判断”改为“2021 年符合极平静日条件的天数太少，无法判断”；将“2023–24 年这两个无法判断哪一方领先的年份”改为“2023–24 年这两个判为持平的年份”。
- **F27** (critical, segment 266): “但不高于 1,000 sats 占比” follows “无论是全部日期还是平静日”, which can make the finer comparison sound like a result for both groups. The calm-day check did not test the finer increment.  
  Proposed fix: 简单交易中的小额输出里，2025 年和截至目前的 2026 年，无论汇总全部日期，还是只看平静日，美元整额净占比都高于金额恰为 10,000 sats 整数倍的占比。按全部日期统计时，美元整额净占比不高于金额恰为 1,000 sats 整数倍的占比；平静日只检验了 10,000 sats 判据。
- **F28** (major, segment 266): “扣除偶然因素” suggests removing random influences generally, rather than subtracting the share expected by chance. “比特币整额逐渐减少” can likewise be read as a decline in the count or amount of bitcoin, rather than in the share that fit the bitcoin increment.  
  Proposed fix: 将“在美元一侧扣除偶然因素”改为“从美元整额占比中扣除随机情况下预期的占比”；将“长期的算术变化大部分来自比特币整额逐渐减少”改为“两种整额占比之差的长期变化，主要来自比特币整额占比下降”。
- **F29** (critical, segment 277): “波动最小的日子” assigns the 5.5% to the least volatile days, rather than to the calm-day group. The study distinguishes calm days from a narrower very-calm group.  
  Proposed fix: 小额金额按美元计为整额的占比：价格波动较小的日子为 5.5%，价格波动最大的日子为 1.2%
- **F30** (critical, segment 297): “处于某个美元整额数字 1% 以内” can be read as having a value no greater than 1% of the target. The test measures the difference from the target, in either direction.  
  Proposed fix: 蓝线统计按当日价格折算后、与某个美元整额相差不超过 1% 的输出，再减去随机情况下预计会落入该区间的输出数量。
- **F31** (critical, segment 298): “相当于十美元的比特币单位” can be read as a unit pegged to exactly ten dollars. The 10.9% refers to a fixed bitcoin step.  
  Proposed fix: <b>大额金额中，10.9% 恰为 0.0001 比特币（约合十美元）的整数倍，0.4% 按美元计为整额</b>
- **F32** (major, segment 304): “人们用比特币计算” does not clearly say that people might use bitcoin as the unit in which they count amounts. “比十年前更少” can also be read as a lower count rather than a lower frequency.  
  Proposed fix: 链上的小额金额很少恰为 10,000 sats 的整数倍，这种情形比十年前更少见。但仅凭整额不能确认价格是用比特币定的，也不能排除人们以比特币为单位计算金额：按更细的 1,000 sats 判据，按比特币计为整额的占比仍高于按美元计为整额的占比。

## Could not verify

- The question answered by “No.” in segment 63 was not supplied, so I could not verify whether “不会” is the right form of negation.
- The exact Chinese headings and chart title referenced in segments 108, 191, 269 and 299 were not supplied as destination text, so I could not verify exact wording matches.
- In segment 134, the English does not explicitly distinguish a minimum dollar target from a minimum eligible output value in the phrase “a floor of $0.50 for the smallest targets”. I could not verify that distinction from the supplied material.
