# Translation review: /zh/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6ba72c661b34028d1fc12c01b63b0a54a1ca3bfb3d22f83f49276456ec1caf8e`; 22770 tokens in, 8072 out; about $0.06.

## Verdict

Only after the fixes below. The translation changes how some measures are calculated or interpreted, most notably by putting the turnover average at the wrong step, presenting a chance check as ruling out chance, and labelling measures of round amounts as rounding operations.

## Findings

- **F1** (major, segment 22): “比特币区块变慢” can mean that blocks themselves propagate more slowly. The title refers to blocks arriving less often.  
  Proposed fix: [比特币出块速度放慢时，手续费上升]
- **F2** (major, segment 52): “比特币区块变慢” can mean slower block propagation rather than slower block arrivals.  
  Proposed fix: [比特币出块速度放慢时，手续费上升]
- **F3** (critical, segment 101): “再对各年取平均” puts the across-year average after the division, implying an average of annual ratios. The formula puts the across-year average in the denominator.  
  Proposed fix: 分子是按年计的已花费币数。分母是该规模段各年未花费币的日均数量，再对这些年度日均值取平均。
- **F4** (major, segment 120): “挖矿重置” suggests that mining itself is reset, rather than its difficulty. “他们这样做” also leaves unclear what miners are tempted to do.  
  Proposed fix: [比特币的挖矿难度重设给了矿工利用这一机制的诱因，但没有迹象表明他们付诸行动]
- **F5** (major, segment 133): “挖矿重置” obscures that the reset affects mining difficulty, and “他们这样做” does not identify the action the title refers to.  
  Proposed fix: [比特币的挖矿难度重设给了矿工利用这一机制的诱因，但没有迹象表明他们付诸行动]
- **F6** (critical, segment 142): “用来排除偶然性的对照” says the comparison rules out chance. The English says it is a check against chance, not that it can exclude chance.  
  Proposed fix: 取最后 144 个区块所用时间的自然对数，减去根据此前五天的数据拟合的直线在最后一天的取值，再减去用同样方法算出的周期中段某一天的差值（以此为对照，检验差异是否可能出于偶然）。
- **F7** (major, segment 148): “挖矿重置” obscures that the reset affects mining difficulty, and “他们这样做” does not identify the action the title refers to.  
  Proposed fix: [比特币的挖矿难度重设给了矿工利用这一机制的诱因，但没有迹象表明他们付诸行动]
- **F8** (critical, segment 154): “向前推” can mean moving a time earlier in Chinese, which reverses the direction measured here: a later recorded timestamp relative to the baseline.  
  Proposed fix: 最后一个区块记录的时间，比没有这种偏移时本应记录的时间晚了多少。
- **F9** (critical, segment 156): “以每个周期的秒数计” can be read as using the length of the difficulty period in seconds. The measure reports a timestamp shift in seconds for each period.  
  Proposed fix: 每个难度周期分别计算偏移量，以秒为单位。根据最后一个区块与其相邻区块之间的间隔得出，并与该周期内其他区块的同一数值作比较。
- **F10** (major, segment 162): “挖矿重置” obscures that the reset affects mining difficulty, and “他们这样做” does not identify the action the title refers to.  
  Proposed fix: [比特币的挖矿难度重设给了矿工利用这一机制的诱因，但没有迹象表明他们付诸行动]
- **F11** (major, segment 181): “按比特币取整” describes rounding amounts. The measure counts amounts that are already exact multiples of 1,000 sats.  
  Proposed fix: 按比特币计的整额占比（1,000 sats）
- **F12** (major, segment 182): The link label “按比特币取整” names a rounding operation rather than the share of amounts that already meet the criterion.  
  Proposed fix: 链接到按比特币计的整额占比（1,000 sats）
- **F13** (major, segment 195): “按比特币取整” describes rounding amounts. The measure counts amounts that are already exact multiples of 10,000 sats.  
  Proposed fix: 按比特币计的整额占比（10,000 sats）
- **F14** (major, segment 196): The link label “按比特币取整” names a rounding operation rather than the share of amounts that already meet the criterion.  
  Proposed fix: 链接到按比特币计的整额占比（10,000 sats）
- **F15** (major, segment 209): “按美元取整” describes rounding amounts in dollars. The measure instead estimates the share already near round dollar amounts, after subtracting a chance baseline.  
  Proposed fix: 接近美元整额的占比（扣除偶然符合的部分）
- **F16** (major, segment 210): The link label “按美元取整” names a rounding operation rather than a share adjusted for chance.  
  Proposed fix: 链接到接近美元整额的占比（扣除偶然符合的部分）
- **F17** (critical, segment 212): “只计超出偶然所能产生的部分” can imply a share greater than chance could possibly produce. The measure subtracts an estimate of what chance would produce; it does not establish that the excess could not occur by chance.  
  Proposed fix: 金额接近美元整额的币所占的比例，扣除预计仅凭偶然就会符合的比例。
- **F18** (critical, segment 214): “1、2、2.5 或 5 × 10ⁿ 美元……中的某一点” can be read as applying the power-of-ten multiplier only to 5, changing which values qualify. “就计入” also fails to distinguish qualifying as near-round from inclusion in the total.  
  Proposed fix: 整额基准值为 1、2、2.5 或 5 分别乘以 10ⁿ 所得到的美元金额，从 $0.50 起。若某个币按当日收盘价计算的价值与任一基准值相差不超过 1%，就记为接近整额。用距整额基准值 3–5% 的币所占比例的一半估计偶然符合的比例，并将其扣除。低于 $0.50 的币仍计入总数，但不记为接近整额。
- **F19** (major, segment 237): “主要的整齐金额数字使用这类交易” can be read as saying that the round reference amounts themselves are derived from these transactions. The English says the main statistics on round amounts use this class of transaction.  
  Proposed fix: 关于整额的主要统计数据以这类交易为基础。
- **F20** (major, segment 241): “简单交易可以是一笔支付” equates a transaction with a payment. The English distinguishes the on-chain transaction from the activity it can carry.  
  Proposed fix: 一笔简单交易可以用于支付、提现，或在同一个人自己的钱包之间转移比特币。
- **F21** (major, segment 267): “挖矿重置” obscures that the reset affects mining difficulty, and “他们这样做” does not identify the action the title refers to.  
  Proposed fix: [比特币的挖矿难度重设给了矿工利用这一机制的诱因，但没有迹象表明他们付诸行动]
- **F22** (critical, segment 289): “将在一年内被花费” reads as a forecast. The English uses a hypothetical annual equivalent to explain the value 0.4, not to predict future spending.  
  Proposed fix: 数值为 0.4，表示按这一速度折算，相当于一年内花费这些币所含比特币的 40%。
- **F23** (major, segment 307): “比特币区块变慢” can mean slower block propagation rather than slower block arrivals.  
  Proposed fix: [比特币出块速度放慢时，手续费上升]
- **F24** (major, segment 314): “以及” presents the low, middle and high groups together. The English presents them as alternatives, depending on the percentile selected.  
  Proposed fix: 在一个为期两周的周期内，按手续费率选取最低的十分之一、居中的交易或最高的十分之一，看相应交易为区块空间支付的价格。
- **F25** (major, segment 322): “比特币区块变慢” can mean slower block propagation rather than slower block arrivals.  
  Proposed fix: [比特币出块速度放慢时，手续费上升]
- **F26** (major, segment 329): “该段所持有的数量” leaves open whether the denominator is a count of coins, as in the count-turnover entry. This measure uses the amount of bitcoin held.  
  Proposed fix: 相对于一个规模段持有的比特币总量，该段的比特币在一年内被花费的频率。

## Could not verify

Nothing listed.
