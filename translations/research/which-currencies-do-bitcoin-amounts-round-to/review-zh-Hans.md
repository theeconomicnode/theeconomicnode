# Translation review: /zh/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2578857258f1f7d25f4ab0a8b1093394a76d29557654ce3b0a1dbaed84ac4a86`; 44124 tokens in, 12258 out; about $0.21.

## Verdict

Only after the fixes below. The translation should not be published as a labelled translation until it distinguishes excess counts from raw counts and amounts, preserves the scope of the data and the cited study, and states the methodological limitations without changing what was excluded or what the checks establish.

## Findings

- **F1** (major, segment 6): “加在一起” immediately after “数百万笔这样的金额” suggests adding up the bitcoin amounts themselves. The fingerprint comes from looking at many amounts together, not from summing their values. “它的货币” also obscures the distinction between the recorded bitcoin amount and the currency it may have been set in.  
  Proposed fix: 把这些记录放在一起看，50 美元或 100 欧元这类以某种货币计的整额，可能会在记录里留下一点印记，有点像指纹。仅凭一笔金额，无法判断它最初是按哪种货币设定的。
- **F2** (major, segment 23): “人们用哪种单位计数” suggests counting items. The question is which monetary unit people use to express amounts.  
  Proposed fix: 所以，人们用哪种货币单位表示金额，是关于任何货币的一个基本问题，而这里我们只能从线索中判断。
- **F3** (major, segment 76): “发送者的货币” loses the comparison between the tool’s default currency and the currency the sender would normally use. It can instead suggest a currency associated with the sender by ownership or nationality.  
  Proposed fix: 所以，一笔按美元计为整额的金额，可能反映的是工具默认使用的货币，而非发送者惯用的货币。
- **F4** (major, segment 95): “美元的某个整倍数” turns a round exchange-rate ratio into an integer-multiple requirement. The issue is whether the amount of foreign currency per dollar is close to a round figure.  
  Proposed fix: 许多看似存在的信号，是因为 1 美元能兑换的外币金额恰好接近整额，例如约 20 墨西哥比索或约 1 瑞士法郎。
- **F5** (major, segment 106): “更快被花费” can describe transfer speed rather than a shorter time from creation to spending. “被转移到另一个地址” adds an address-change requirement that the English and the glossary do not impose.  
  Proposed fix: 按美元计为整额的币（币是一份单独的比特币），从生成到被花费（即被转移，不一定用于支付）的时间，是否比按美元计并非整额的币更短？
- **F6** (critical, segment 106): The bracketed Chinese title “大额的币被花费得更多，但近来差距有所缩小” omits the cited study’s 2014–25 period and can read as a greater volume spent rather than more frequent spending.  
  Proposed fix: <span class="muted">相关研究：<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 年，比特币大额币更常被花费，但近来差距有所缩小]。</span>
- **F7** (major, segment 122): “把美元与其他四种货币带符号之和相比” reads as summing currencies themselves, rather than summing their signed excess estimates.  
  Proposed fix: H2 比较的是美元的额外占比与其他四种货币的额外占比按正负号相加所得的总和（英镑的估计值为负，这使 H2 更容易通过），所以它不是四项独立的两两检验；五种货币的排序是描述性的。
- **F8** (critical, segment 132): “在低于 3,000 美元的整额金额中为 2.81%” makes the denominator sound like only the round amounts. Both rates use all eligible outputs in the respective size bin.  
  Proposed fix: 美元整额的额外占比，在整额低于 3,000 美元这一档为 2.81%，在 30,000 美元及以上这一档为 0.04%（相差 2.77 个百分点，2.59 至 2.94）；两个比率均以相应档内所有符合条件的输出为分母。
- **F9** (major, segment 135): “低于 10,000 美元的欧元为 0.19 个百分点，高于全部 16 个安慰剂” leaves the number attached to the currency itself and compares it to the controls rather than to the estimates obtained using those controls.  
  Proposed fix: 描述性次要结果：2023–26 年，在低于 10,000 美元的比特币金额中，欧元整额的额外占比为 0.19 个百分点（0.12 至 0.27），高于用全部 16 个对照汇率分别得出的估计值，也高于 0.1 个百分点的下限；日元、英镑和人民币没有任何单元格符合该规则。
- **F10** (critical, segment 141): “某个汇率与美元之间接近整数比例” compares an exchange rate with a currency and narrows the limitation to integer ratios. The limitation concerns exchange rates at which one dollar converts to close to a round amount in the other currency.  
  Proposed fix: 当 1 美元能兑换的另一种货币的金额接近整额时，这一点最重要，例如 2022 年欧元与美元接近平价时。
- **F11** (critical, segment 148): “并计入每个整额周围的区间” says each eligible output is counted in every round amount’s bands, rather than in the bands it actually falls into.  
  Proposed fix: 每个至少 1,000 sats 且不是数据（OP_RETURN）输出的输出，都按当天的收盘价和汇率换算，并按换算结果实际落入的整额附近区间计数。
- **F12** (critical, segment 152): “每个输出的直方图” says the collector produced a separate histogram for each output. The disclosure is that the histograms built from individual outputs were not published.  
  Proposed fix: <b>未公布的内容：</b>采集程序生成的、按单个输出统计的直方图，以及分析中实际使用的价格和汇率文件。因此，可以用研究包重建分析；也可以在全节点上使用自行取得的价格和汇率文件副本，重新运行数据提取。
- **F13** (critical, segment 160): “冻结的汇率文件中四种汇率都有” reads as a condition on the file as a whole. The protocol wording matters because eligibility was determined separately for each day.  
  Proposed fix: 但它对分析日的规则是：冻结的汇率文件中，只要当天的四种汇率齐全，就纳入该日。由于该文件在周末和节假日沿用最近一次公布的汇率，所有日期都符合这条规则。
- **F14** (major, segment 193): “方案中已知的估计方法伪影” does not clearly say why the row is not interpreted. The estimation method produces a known spurious signal, and the protocol records that limitation.  
  Proposed fix: 不解读（估计方法会产生已知的虚假信号，方案中已有说明）
- **F15** (major, segment 199): “方案中已知的估计方法伪影” does not clearly say why the row is not interpreted. The estimation method produces a known spurious signal, and the protocol records that limitation.  
  Proposed fix: 不解读（估计方法会产生已知的虚假信号，方案中已有说明）
- **F16** (critical, segment 299): “在全部数据上它成立” reads as including the 1% discovery sample. In context, “full data” contrasts with the exploratory sample and refers to the formal analysis data outside that sample, as specified in segments 373 and 403.  
  Proposed fix: 在探索样本之外、用于正式分析的数据中，欧元结果满足特征规则，额外占比约为美元的十三分之一。
- **F17** (major, segment 300): “10,000 美元及以上的欧元” makes the cutoff sound like a value of euros. It applies to the Bitcoin amounts in the euro analysis.  
  Proposed fix: <b>2023–26 年、比特币金额在 10,000 美元及以上时的欧元结果：</b>欧元整额的额外占比为 0.099 个百分点，高于用所有对照汇率得出的估计值，但略低于 0.1 个百分点的下限，因此不判为特征。
- **F18** (critical, segment 312): In the standalone alt text, “美元整额的线……为每 100 笔中 1.9 至 3.2 笔” reads as the raw number of round-dollar amounts, not the number above the expected count. The euro’s 0.4 uses the same excess-count scale.  
  Proposed fix: 图表按年展示 2020 年至 2026 年 11 月低于 10,000 美元的比特币金额。美元整额的笔数每年都明显高于预期，每 100 笔多出 1.9 至 3.2 笔。欧元整额每 100 笔多出的笔数始终低于 0.4 笔，且 2020 年至 2022 年的欧元数据点不够可靠，不能作为依据。
- **F19** (critical, segment 315): The duplicate alt text likewise makes “每 100 笔中 1.9 至 3.2 笔” sound like a raw count of round-dollar amounts rather than an excess over the expected count.  
  Proposed fix: 图表按年展示 2020 年至 2026 年 11 月低于 10,000 美元的比特币金额。美元整额的笔数每年都明显高于预期，每 100 笔多出 1.9 至 3.2 笔。欧元整额每 100 笔多出的笔数始终低于 0.4 笔，且 2020 年至 2022 年的欧元数据点不够可靠，不能作为依据。
- **F20** (critical, segment 330): “将各币种的整额规律与按美元计为整额的金额所造成的规律区分开” claims that the study disentangled patterns by cause. The English describes setting dollar-round amounts aside in the comparison, not establishing what caused the patterns.  
  Proposed fix: 本研究补充了覆盖 2020 年至 2026 年的这项检验；在统计其他货币的整额笔数时，先排除按美元计为整额的金额。
- **F21** (major, segment 347): “真实值” can mean the true statistical value rather than an estimate. The column contrasts results obtained using actual exchange rates with results obtained using invented rates.  
  Proposed fix: 按实际汇率得出的估计值
- **F22** (critical, segment 365): “落在美元整额上的金额比偶然预期多出多少，以……全部金额的占比计” can be read as a change in monetary value or a share of bitcoin by value. The bars divide excess counts by counts of all amounts in each size range.  
  Proposed fix: 每根条表示：该金额档内，落在美元整额上的笔数比偶然预期多出多少，再除以该档内统计的全部金额笔数。
- **F23** (major, segment 366): “对欧元留有一个已知的伪影” obscures a key chart limitation: the method itself is known to produce a spurious euro signal in those years.  
  Proposed fix: 2020 年至 2022 年的欧元结果用空心点表示，不能解读，因为已知这种方法会在这些年份产生虚假的欧元整额信号。
- **F24** (major, segment 370): As in segment 76, “发送者的货币” loses the comparison with the currency the sender would normally use and can suggest the sender’s national currency instead.  
  Proposed fix: 所以，一笔按美元计为整额的金额，可能反映的是工具默认使用的货币，而非发送者惯用的货币。
- **F25** (critical, segment 395): “没有一项能改变研究结果” can be read as saying that none of the exploratory checks changes any numerical result. The restriction is that none changes the formal outcome classification.  
  Proposed fix: 这些探索性检验均不改变按事先确定的规则判定的研究结果类别。

## Could not verify

- Segment 46: The English parenthetical is ambiguous about whether “not readable for the euro” applies only to 2020–22 or also to the pooled 0.22% estimate. The Chinese chooses the former.
- Segments 334 and 339: The English alt text does not explicitly say whose controls have a maximum of 0.06 per 100. The table appears to make this the euro’s control maximum, not a common maximum across currencies; the intended scope should be confirmed before editing either alt text.
- The canonical Chinese titles of linked house pages and headings on other pages were not supplied, so exact matches to those titles and headings could not be checked.
