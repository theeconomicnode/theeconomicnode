# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6e5f9419da7cd6d0955e37efaf5a3f34f3fcfec4e1a3daf374f9cbc1c4d1db15`; 24772 tokens in, 12017 out; about $0.17.

Segments reviewed this round: [1, 2, 4, 5, 7, 8, 12, 15, 16, 25, 26, 27, 33, 39, 52, 54, 55, 56, 61, 79, 88, 95, 97, 99, 102, 105, 106, 120, 122, 123, 126, 130, 136, 139, 142, 145, 154, 155, 156, 160, 161, 186, 297, 299, 301, 304, 305, 310, 311, 329, 330, 332, 333, 344, 348, 349, 364, 368, 369, 373, 397, 414] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to make clear what is counted per 100 amounts, what the comparison rates produced, and which checks were not run before it can be published as a labelled translation.

## Findings

- **F1** (major, segment 2): “比特币交易中的整额金额……主要指向美元” can read as a claim about amounts already round in bitcoin units. The standalone description needs to make clear that the pattern appears when the amounts are expressed in different currencies.  
  Proposed fix: 在 2020 年至 2026 年约十亿笔比特币交易中，金额换算后呈整额的规律主要指向美元；未检测到日元、英镑或人民币的整额规律。
- **F2** (major, segment 7): “我们清楚地找到了美元” sounds like the researchers found dollars themselves. “旁边的金额所预期” also obscures that nearby amounts were used to estimate the expected count.  
  Proposed fix: 美元的整额规律很明显：在低于 10,000 美元的金额中，每 100 笔里落在美元整额上的笔数，比根据邻近金额估算的预期笔数约多 2.7 笔。
- **F3** (major, segment 16): “整额笔数超出预期的很少” can mean that few counts exceeded expectations. The English says the size of the excess was small or zero.  
  Proposed fix: 日元、英镑和人民币的整额笔数则只比预期多出一点，或没有多出。
- **F4** (major, segment 26): “整额笔数比偶然预期多多少” leaves the comparison opaque in a standalone chart subtitle: it is against how many round amounts would occur by chance alone.  
  Proposed fix: 按货币比较：比特币金额换算后呈整额的笔数，比单凭偶然会出现的笔数多多少（2023 年至 2026 年 11 月）
- **F5** (major, segment 39): “略高于用虚构汇率得出的结果” turns the English's statement about the euro standing out slightly against the comparison results into a statement about the direction of the difference. The distinction matters because the next sentence is about whether the yuan stands out, not simply whether its number is higher.  
  Proposed fix: 与用虚构汇率得出的结果相比，欧元的 0.19 略为突出。人民币的 0.15 则不突出：用它的 16 个虚构汇率得出的结果中，有 3 个达到或超过这一数值。
- **F6** (major, segment 52): “世界第三和第四大交易货币” can be read as a ranking of currencies used to make transactions. The cited ranking is by how much the currencies themselves are traded.  
  Proposed fix: 尽管按全球外汇交易量排名，日元和英镑分别位列第三和第四，仅次于美元和欧元
- **F7** (major, segment 55): “比偶然预期多多少” leaves a cold reader to infer what the comparison count is. The English says it is the number that would occur by chance.  
  Proposed fix: 按金额大小比较：比特币金额换算成美元后呈整额的笔数，比单凭偶然会出现的笔数多多少（2020 年至 2026 年 11 月）
- **F8** (critical, segment 56): “每 100 笔落在美元整额上的笔数” can make the 100 refer to amounts already at round dollar figures. The denominator is all amounts in each size band.  
  Proposed fix: 条形图，2020 年至 2026 年 11 月。按各档比特币金额中的每 100 笔计算，落在美元整额上的笔数比单凭偶然会出现的笔数多出：低于 3,000 美元，2.81 笔；3,000 至 10,000 美元，1.06 笔；10,000 至 30,000 美元，1.18 笔；30,000 美元及以上，0.04 笔。
- **F9** (critical, segment 61): “每 100 笔落在美元整额上的笔数” can make the 100 refer to amounts already at round dollar figures. The denominator is all amounts in each size band.  
  Proposed fix: 条形图，2020 年至 2026 年 11 月。按各档比特币金额中的每 100 笔计算，落在美元整额上的笔数比单凭偶然会出现的笔数多出：低于 3,000 美元，2.81 笔；3,000 至 10,000 美元，1.06 笔；10,000 至 30,000 美元，1.18 笔；30,000 美元及以上，0.04 笔。
- **F10** (major, segment 79): In “这样它们就不会直接继承美元的整额性”, “它们” can refer to the amounts just set aside. The point is to prevent the dollar pattern from carrying over into the results for the other currencies.  
  Proposed fix: 在统计欧元、日元、英镑和人民币的整额时，我们先把按美元或比特币计也呈整额的金额放在一边，以免美元的整额规律直接反映在这些货币的结果里。
- **F11** (critical, segment 97): “在……四个日元单元格……中……范围的上端” can be read as one interval pooled across the four cells. The stated upper bound applies to each period-and-size combination.  
  Proposed fix: 我们检验了四种组合（两个时期、两个金额档）。在每种组合中，按每 100 笔金额计算，日元整额超出预期的笔数，其 95% 区间上限均不超过 0.09 笔。
- **F12** (major, segment 102): “以此为基础” can point to the current study as the basis, reversing the relationship. “美元整额的额外占比……重复了该研究的测量” then makes the measured share, rather than the current study, the agent of the remeasurement.  
  Proposed fix: <b>本研究基于：</b><a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [有什么是用比特币定价的，还是全部以美元定价？]。本研究将第一项研究对美元整额和比特币整额的比较扩展到五种国家货币，并用改进后的估计方法重新测量美元整额的额外占比，以检验结果是否一致。
- **F13** (major, segment 106): “以美元整额创建” can imply that the coins were denominated in dollars when created; the question is about their amounts when expressed in dollars. “更早” can also be read as an earlier date rather than a shorter time from creation to spending.  
  Proposed fix: 生成时按美元计为整额的币（每枚是单独的一份比特币），是否比生成时按美元计并非整额的币更快被花费（即被转移，不一定用于支付）？
- **F14** (major, segment 106): “见” directs readers to the linked study as if it answers the question, although this is a link between studies that has yet to be tested. The translated title also says bare “币” and makes “被花费得更多” sound like a greater amount was spent rather than that large coins were spent more often.  
  Proposed fix: <span class="muted">相关研究：<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [比特币的大额币更常被花费，但差距缩小了]。</span>
- **F15** (critical, segment 120): “美元减去欧元、日元、英镑和人民币带符号之和” and “美元（低于 3k 美元）减去（30k 美元及以上）” do not identify the quantities being subtracted. These are differences between excess shares, not between currency amounts or size thresholds. “抽样小于或等于零” likewise attaches the comparison to the draw instead of its result.  
  Proposed fix: H2 美元的额外占比减去欧元、日元、英镑和人民币各自额外占比的带符号之和 = 2.48 个百分点（95% 区间 2.27 至 2.68），H3 低于 3k 美元档的美元额外占比减去 30k 美元及以上档的美元额外占比 = 2.77 个百分点（95% 区间 2.59 至 2.94）；三项检验均没有任何一次重抽样所得的统计量小于或等于零，所以每个 p = 1/10,001。
- **F16** (critical, segment 145): “这些直方图只保存在我们的机器上，所以没有进行” adds a reason for not running the comparison. The English discloses both that the required histograms stay on the authors' machine and that the recomputation was not run, without asserting that one caused the other.  
  Proposed fix: 并列重算需要用到保留在我们机器上的逐输出直方图；我们没有进行这项重算。
- **F17** (major, segment 145): “距美元整额 5% 以内的输出和 0.001 BTC 的整数倍被剔除” treats the second exclusion as an exclusion of numbers, rather than outputs whose amounts are integer multiples of 0.001 BTC.  
  Proposed fix: <b>干净池：</b>对非美元货币，排除与美元整额相差不超过 5% 的输出，以及金额为 0.001 BTC 整数倍的输出，并相应屏蔽区间中的相关部分。
- **F18** (major, segment 154): “一个零碎的 sats 数” can suggest fractional sats. The English says the number of sats is usually not round, not that a sat is split.  
  Proposed fix: 通常是一个不呈整额的 sats 数
- **F19** (critical, segment 154): “不必与发送者的汇率一致” sounds as though matching the sender's rate is optional. The limitation is that the study's closing price may differ from the rate the sender actually used.  
  Proposed fix: （本研究采用的每日收盘价与发送者所用的汇率不一定相同）
- **F20** (major, segment 155): “把每一种货币与十六个虚构汇率相比” and “欧元胜过全部十六个汇率” compare currencies or estimates directly with exchange rates. The comparison is between the estimated excess at the real rate and the estimates obtained using the invented rates.  
  Proposed fix: 然后，我们把每种货币按真实汇率得出的额外占比，与按十六个虚构汇率得出的结果作比较。这些虚构汇率的波动与真实汇率完全相同，但换算后，整额会出现在不同的位置。在检验的各组中，只有 2023 年至 2026 年、低于 10,000 美元这一档的欧元结果，超过了全部十六个对照结果和 0.1 个百分点的下限，而且只略微超过。
- **F21** (major, segment 297): “估计值高于全部 16 个安慰剂” and “16 个安慰剂全都更大” leave the comparison against the invented rates themselves. The decision rule compares estimates with estimates obtained using those rates.  
  Proposed fix: 将“它的估计值高于全部 16 个安慰剂”改为“它的估计值高于用全部 16 个安慰剂汇率分别得出的估计值”；将“16 个安慰剂全都更大”改为“用全部 16 个安慰剂汇率得出的估计值都更高”。
- **F22** (major, segment 299): “它在低于 10,000 美元时” makes the threshold appear to apply to the euro itself. “高于全部 16 个零基准” also fails to identify that the comparison is with the results obtained at those rates.  
  Proposed fix: <b>2023–26 年的欧元：</b>在低于 10,000 美元的比特币金额中，欧元的额外占比满足特征判定规则（区间完全高于零，估计值高于全部 16 个零基准的估计值，且至少达到下限）。
- **F23** (major, segment 301): “低于 10,000 美元的人民币” attaches the threshold to the yuan rather than to the Bitcoin amounts. “它与安慰剂无法区分” then makes the yuan itself, rather than its estimated excess, indistinguishable from the controls.  
  Proposed fix: <b>人民币，2023–26 年，低于 10,000 美元的比特币金额：</b>额外占比为 0.15 个百分点；16 个零基准的估计值中有三个达到或超过该值，因此无法将这一结果与对照结果区分开。
- **F24** (major, segment 304): “超过全部 16 个安慰剂” and “欧元超过了它的安慰剂” obscure what exceeded what. The limitation concerns estimates exceeding the control results, not currencies exceeding exchange rates.  
  Proposed fix: 将“超过全部 16 个安慰剂本身并不是显著性检验”改为“估计值高于全部 16 个安慰剂汇率得出的结果，本身并不构成显著性检验”；将“同年份 10,000 美元及以上的欧元超过了它的安慰剂”改为“同一时期，在 10,000 美元及以上的比特币金额中，欧元的估计值高于其安慰剂汇率得出的结果”。
- **F25** (major, segment 330): “把每种货币与美元整额的金额区分开” compares currencies with amounts. The methodological point is to distinguish the rounding pattern for a currency from the pattern due to dollar-round amounts.  
  Proposed fix: 本研究对 2020 年至 2026 年的数据做了这项检验，并将各币种的整额规律与按美元计为整额的金额所造成的规律区分开。
- **F26** (major, segment 332): “按欧元换算时的整额现象” is an abstract label in a standalone title and leaves readers guessing what was converted. The result compares the round amounts found using the real euro rate with those found at the 16 invented rates.  
  Proposed fix: 比特币金额换算成欧元后呈现的整额规律，比用 16 种虚构汇率中的任何一种换算时都更明显
- **F27** (major, segment 333): “整额笔数比偶然预期多多少” is opaque on its own. The subtitle should say in ordinary language that the dots show how many more round amounts were found than would occur by chance.  
  Proposed fix: 比特币金额换算后呈整额的笔数，比单凭偶然会出现的笔数多多少：大点表示真实货币的结果，小点表示虚构汇率的结果（2023 年至 2026 年 11 月）
- **F28** (major, segment 344): “人民币的 0.15% 在其虚构汇率的分布之内” puts a percentage inside a distribution of exchange rates. The comparison is with the range of excess estimates obtained using those rates; the same issue carries over to the yen.  
  Proposed fix: 人民币的 0.15% 落在用其虚构汇率得出的结果范围内（其中有三个结果达到或超过该值），日元的 -0.01% 也落在其对照结果范围内；英镑的 -0.09% 则低于用其全部 16 个虚构汇率得出的结果。
- **F29** (critical, segment 364): “每 100 笔落在美元整额上的笔数” can make the 100 refer to amounts already at round dollar figures. The comparison is per 100 amounts under $10,000, whether round or not.  
  Proposed fix: 2.57% 的意思是：在每 100 笔低于 10,000 美元的金额中，落在美元整额上的笔数比单凭偶然会出现的笔数约多 2.6 笔。
- **F30** (major, segment 364): “这里显示的是 2023 年至 2026 年 11 月这五种货币，也就是每一种都能衡量的年份” collapses the currencies, the period and what was measured. The English says results are shown for all five currencies over the period in which each currency's pattern can be measured.  
  Proposed fix: 这里列出了五种货币在 2023 年至 2026 年 11 月的结果；在这段时期内，五种货币的整额现象都可以衡量。在这段时期内，美元的额外占比约为欧元的 13 倍。
- **F31** (major, segment 368): “人们用哪种货币计数” sounds like counting items or coins. The unit-of-account question is which currency people use to express monetary values.  
  Proposed fix: 人们用哪种货币来表示金额，是货币经济学核心的记账单位问题。
- **F32** (critical, segment 369): “小额金额不一定是花费” reuses the page's term for coins being moved, obscuring the limitation that a movement need not be economic spending. “30,000 美元以上” also ordinarily includes exactly $30,000, whereas “above” excludes it.  
  Proposed fix: 小额金额不一定对应实际支出，其中还包括找零、提款和同一个人自己钱包之间的转账。在超过 <span data-ten-own>30,000 美元</span> 的金额中，几乎看不到美元整额规律，但这并不能说明这些金额是以什么单位设定的。
- **F33** (major, segment 373): “欧元起初看起来很大”, “把近期的欧元放回” and “欧元确实从它的虚构汇率中突出出来” make the currency itself the object of the comparisons. The English refers first to an apparent excess, then to where its estimate falls relative to control results.  
  Proposed fix: 将前两处分别改为“在探索 1/100 样本时，欧元整额的额外占比起初看起来很大”和“随后，用更严格的版本计算时，欧元近期的整额结果落在偶然可能产生的范围内”；将第三处改为“在探索样本之外的 99% 数据中，按查看数据前就已固定的规则衡量，2023 年至 2026 年的欧元整额结果确实比用虚构汇率得出的结果更突出，但只略为突出”。

## Could not verify

- The excerpts do not establish every term's first occurrence on the page, so page-wide first-use gloss compliance could not be checked.
- The linked pages were not supplied, so their published Chinese titles could not be checked against the bracketed translations in the citations.
