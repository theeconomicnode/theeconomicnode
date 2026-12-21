# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `99922d5d4572be4d4ca1dcd409d356427c738b6d886ac6097ba30492ddabd022`; 38455 tokens in, 13295 out; about $0.10.

## Verdict

Only after the fixes below. The main estimates are carried over, but some standalone texts turn a comparison from 2016–2024 into a general rule, some wording obscures what was measured, and the formal outcome labels do not consistently follow the glossary.

## Findings

- **F1** (major, segment 1): “出块” introduces unexplained Bitcoin shorthand into a standalone title. The English asks about a slowdown without requiring the reader to know that shorthand.  
  Proposed fix: 比特币生成交易区块的速度有时会放慢。那时手续费上涨了吗？
- **F2** (critical, segment 2): “费率最低的交易，费率变化最大” makes individual transactions the unit of comparison. The finding is about changes at the low end of the fee-rate distribution. “仍未解决” also leaves it unclear what is unknown about fullness and concentration.  
  Proposed fix: 2016 年至 2024 年，比特币生成区块较慢时，手续费费率上升；生成区块较快时，费率下降。较低的费率变化最大。区块有多满、出块有多集中在少数矿池手中，是否会改变这一关系，尚未弄清。
- **F3** (major, segment 4): “出块” introduces the same unexplained shorthand as the page title.  
  Proposed fix: 比特币生成交易区块的速度有时会放慢。那时手续费上涨了吗？
- **F4** (major, segment 5): “航班” normally means a flight, and “船上一个位置的通行价格” obscures the comparison with the going price of a place on the ferry.  
  Proposed fix: 设想有一艘渡轮，计划每天开行固定数量的班次，但并不总能做到。班次较少时，上船的票价会更高吗？比特币也有类似的机制。
- **F5** (major, segment 7): “进入区块的通行价格” sounds like a set access toll, rather than the going price for getting a transaction included.  
  Proposed fix: 所以我们提出了一个简单的问题：区块生成得较慢时，把一笔交易纳入区块的行情有什么变化？
- **F6** (major, segment 10): “手续费市场的便宜一端上升最多” does not plainly say what rose. The reusable finding sentence should identify the lower fee rates themselves.  
  Proposed fix: <b>2016 至 2024 年，比特币每天生成的区块较少时，手续费费率更高，原本较低的费率涨幅最大。</b>
- **F7** (critical, segment 16): “它没有表明什么：原因” can be read as saying the results did not show much at all. The English identifies a specific limit: the results do not explain why the pattern occurred.  
  Proposed fix: <b>这些结果没有说明的是：</b>原因。我们无法据此判断任何矿工的意图，也不能排除有些矿工保留部分区块空间不供使用。
- **F8** (critical, segment 24): “每天少出 10% 的区块时……约高 36%” reads on its own as a general rule. The English past tense scopes it to the comparison studied.  
  Proposed fix: 2016–2024 年，比特币每日区块数少 10% 时，典型手续费费率约高 36%
- **F9** (major, segment 26): “便宜一端”和“昂贵一端” leave the two outer categories unclear in standalone alt text: they are the low and high ends of the fee-rate distribution.  
  Proposed fix: 低费率端 +79%（46% 至 104%），中间即典型手续费费率 +36%（21% 至 46%），高费率端 +16%（8% 至 24%）。
- **F10** (major, segment 27): “便宜一端” does not name what is low in this chart category.  
  Proposed fix: 低费率端
- **F11** (major, segment 29): “昂贵一端” does not name what is high in this chart category.  
  Proposed fix: 高费率端
- **F12** (major, segment 30): “数据留有余地的范围” is an opaque literal rendering. The thin lines show the range of estimates the data leave open.  
  Proposed fix: 条形从零开始。细线表示数据仍容许的估计范围（95% 区间）。
- **F13** (major, segment 31): “便宜一端”和“昂贵一端” leave the two outer fee-rate categories unclear in this copy of the standalone alt text.  
  Proposed fix: 低费率端 +79%（46% 至 104%），中间即典型手续费费率 +36%（21% 至 46%），高费率端 +16%（8% 至 24%）。
- **F14** (major, segment 32): “便宜一端” does not name what is low in this chart category.  
  Proposed fix: 低费率端
- **F15** (major, segment 34): “昂贵一端” does not name what is high in this chart category.  
  Proposed fix: 高费率端
- **F16** (major, segment 35): “留有余地的范围” does not tell the reader that the thin lines show uncertainty around the estimates.  
  Proposed fix: 细线表示估计值的不确定范围（95% 区间）。
- **F17** (major, segment 36): “便宜一端”和“昂贵一端” do not identify the plotted fee-rate categories clearly when the chart explanation is reused.  
  Proposed fix: 低费率端的手续费费率约高 79%，高费率端约高 16%。
- **F18** (critical, segment 49): “昂贵一端约为 16%” can make 16% the fee-rate level instead of how much higher the fee rate was. “最便宜的十分之一空间处” also obscures that the low-end measure is the fee rate at a cutoff, not a rate for the whole lowest tenth.  
  Proposed fix: 低费率端的变化大得多：出块慢 10% 时，低费率端的手续费费率约高 79%，高费率端则约高 16%。这里的低费率端指每个区块内按费率从低到高排列时，最低十分之一空间的分界点所对应的手续费费率。
- **F19** (critical, segment 52): “比特币出块较慢时，手续费更高” reads as a standing rule when the chart title is reused. The English describes what happened in the study period.  
  Proposed fix: 2016–2024 年，比特币生成区块较慢时，手续费更高
- **F20** (critical, segment 54): “每日区块数越少，典型手续费费率越高” sounds like a general comparison of absolute levels. The scatterplot compares changes from one period to the next and shows their overall association.  
  Proposed fix: 散点整体呈右上方向的趋势：与前一个两周周期相比，每日区块数较少时，典型手续费费率较高。
- **F21** (critical, segment 69): “每日区块数越少，典型手续费费率越高” repeats the shift from a period-to-period association to a general comparison of absolute levels.  
  Proposed fix: 散点整体呈右上方向的趋势：与前一个两周周期相比，每日区块数较少时，典型手续费费率较高。
- **F22** (critical, segment 85): “变化，均以对数计” can be read as taking the logarithm of each change. The recorded changes are differences between the two periods’ log values.  
  Proposed fix: 文件 <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/outputs/pairs.csv">pairs.csv</a> 列出了每对周期的每日区块数，以及低端十分位点、中位数和高端十分位点的手续费费率的变化；各项变化均为两个周期相应数值的对数之差。
- **F23** (major, segment 107): The first use of “sats” gives no gloss. A reader reaching the FAQ cannot identify the unit from this answer.  
  Proposed fix: 一笔交易为其使用的每单位区块空间所出的手续费，以每虚拟字节的 sats 计（一个 sat 是一个比特币的一亿分之一）。手续费费率相同时，占用区块空间较多的交易支付的总手续费更高。
- **F24** (major, segment 109): “把节奏拉回每天 144 个附近” says the adjustment brings the pace back near the target. “Towards” states the direction of adjustment, not that the pace reaches the target’s vicinity.  
  Proposed fix: 难度每 2,016 个区块调整一次，使出块速度向每天 144 个的目标回归
- **F25** (major, segment 110): “有意” makes intent an explicit part of the question. The English asks whether miners withhold space; the answer separately says the study does not measure intentions.  
  Proposed fix: 这是否表明矿工保留了部分区块空间不供使用？
- **F26** (critical, segment 117): In “我们已经探索过同样这些年份，并且不会再改动”, the no-change commitment is left attached to the exploration clause rather than explicitly to the test. The next sentence also substitutes “事先设定的检查” for the glossary term.  
  Proposed fix: 我们先探索了同一批年份的数据，随后在运行前不久确定了检验；这项检验不会再改动。因此，这是对已探索过的数据进行的预先设定检验，而不是盲测。
- **F27** (major, segment 131): “截至高度” drops the fixed term “区块高度”. In “不含（coinbase，即……）” the exclusion is buried in a malformed parenthetical, making it harder to tell which transaction is excluded from the fee-rate percentiles.  
  Proposed fix: 基于截至区块高度 979,892 的每个区块的逐区块统计（getblockstats 手续费费率百分位数，由 Bitcoin Core 按区块内各笔交易的权重计算，不包括 coinbase 交易，即区块中用于领取区块奖励的第一笔交易；区块权重；coinbase 标签）
- **F28** (major, segment 131): The H2 result and the two unresolved H3 classifications use “仍未解决” rather than the glossary’s formal outcome label.  
  Proposed fix: 将 H2 的 <b>仍未解决</b> 改为 <b>无定论</b>；将 H3 下界情景的“仍未解决”改为“无定论”，并将“总体<b>仍未解决</b>”改为“总体<b>无定论</b>”。
- **F29** (major, segment 133): “区块满载” can be read as a binary state rather than how full the blocks are. The parenthetical “H3 未解决” also substitutes a different label for the formal classification used by the reading rule.  
  Proposed fix: 将“区块满载或矿池集中度是否改变这一反应，仍未解决”改为“区块的满载程度或矿池集中度是否改变这一反应，尚未弄清”；将“H3 未解决：收窄到关系和满载”改为“H3 为无定论：将结论范围缩小到这一关系和区块满载程度”。
- **F30** (major, segment 134): The definition of the outcome classes says “仍未解决” rather than the fixed label “无定论”. “要被计入” also makes the effect-size threshold sound like a data-inclusion rule.  
  Proposed fix: 我们的用词：“得到支持”“无定论”和“未得到支持”是方案在运行前设定的结果类别。“门槛”是效应要被视为有实质意义所必须达到的幅度。
- **F31** (major, segment 137): “非盲测，也非留出数据” compares the test with a type of data rather than saying it was not a confirmation on held-out data. “探索会话” suggests a conversation or software session, not a round of exploratory analysis.  
  Proposed fix: <b>并非盲测，也不是使用留出数据的确认：</b>H1、H1b、满载划分以及两种集中度交互项的点估计，都已在对同一批区块进行的第 3 轮探索中看到。
- **F32** (major, segment 144): “H2 仍未解决” does not use the formal result label, which matters here because the paragraph distinguishes an exploratory direction from the test outcome.  
  Proposed fix: 但 H2 的判定为“无定论”
- **F33** (major, segment 146): At the first use of “chain”, “链上” leaves the reader to infer which record is being counted and omits the required first-use gloss.  
  Proposed fix: 观察统计比特币区块链（简称“链”）上记录的内容
- **F34** (major, segment 149): “尚未解决” replaces the formal classification label in the finding header.  
  Proposed fix: <b>无定论</b>
- **F35** (major, segment 150): “尚未解决” replaces the formal classification label both in the finding header and in the overall decision.  
  Proposed fix: 将标题中的 <b>尚未解决</b> 改为 <b>无定论</b>；句末改为“按事先确定的规则，总体判定为无定论”。
- **F36** (major, segment 152): “三次探索会话” suggests conversations rather than rounds of data exploration, and “事先设定的检查” does not identify the named test type in the glossary.  
  Proposed fix: 在研究文件中，这是方案 P020。该方案在对同一批区块进行了三轮探索之后、唯一一次运行之前不久确定，因此这是对已探索过的数据进行的预先设定检验，而不是盲测。
- **F37** (major, segment 166): “仍未解决” replaces the formal H2 decision label.  
  Proposed fix: <b>无定论</b>
- **F38** (critical, segment 167): “两者都是实质性的限制方向” attaches materiality to the direction rather than the size of the estimated interaction. It obscures the decision rule. The fallback classification also needs the fixed label.  
  Proposed fix: 将“只有两者都是实质性的限制方向时总体才为‘一致’”改为“只有两个情景的交互效应均达到实质性门槛，且方向均与限制供给的预测相符时，总体才判为‘相符’”；将“否则仍未解决”改为“否则判为‘无定论’”。
- **F39** (major, segment 168): “仍未解决” replaces the formal decision for the lower-bound scenario.  
  Proposed fix: 集中度下界情景：+44%（-13% 至 +148%），无定论。集中度上界情景：+28%（+12% 至 +199%），方向相反
- **F40** (major, segment 169): “仍未解决” replaces the formal overall H3 decision label.  
  Proposed fix: <b>无定论</b>
- **F41** (major, segment 212): “区块节奏……发生漂移” sounds like an unexplained technical process in the standalone chart title. The English describes block production varying from one two-week period to the next.  
  Proposed fix: 比特币的出块速度在相邻的两周周期之间有所波动
- **F42** (major, segment 226): “最便宜的十分之一所付的手续费费率” makes a portion of the block space the grammatical payer, rather than identifying the rate paid for using that space.  
  Proposed fix: 我们在三个点上测量反应：低费率端（使用每个区块中费率最低的十分之一空间时所支付的手续费费率）、中间，以及高费率端（使用费率最高的十分之一空间时所支付的费率）。
- **F43** (critical, segment 232): “反应即使有差别也是更弱” implies that any real difference must be a weaker response. The English only says the estimates lean weaker; the next sentence explicitly says a stronger response remains possible on one measure. The final bold text is also a formal outcome label.  
  Proposed fix: 将“挖矿越集中，反应即使有差别也是更弱”改为“从估计值看，挖矿更集中时，反应反而偏弱”；将 <b>仍未解决</b> 改为 <b>无定论</b>。
- **F44** (major, segment 235): “集中度下界与上界” can be read as limits on true concentration rather than two assignment scenarios. “没有一个区间能解决其问题” does not clearly convey that none of the intervals settles the corresponding question.  
  Proposed fix: 三个点分别表示区块更满、集中度下界情景和集中度上界情景；各区间均不足以对相应问题给出定论。
- **F45** (major, segment 241): This copy of the alt text repeats “集中度下界与上界” without identifying them as scenarios and the opaque “没有一个区间能解决其问题”.  
  Proposed fix: 三个点分别表示区块更满、集中度下界情景和集中度上界情景；各区间均不足以对相应问题给出定论。
- **F46** (critical, segment 254): “集中度（低）” can make the following interval look like a result for periods with low concentration. It belongs to the lower concentration assignment scenario.  
  Proposed fix: 集中度（下界情景）
- **F47** (critical, segment 256): “集中度（高）” can make the following interval look like a result for periods with high concentration. It belongs to the upper concentration assignment scenario.  
  Proposed fix: 集中度（上界情景）
- **F48** (critical, segment 260): “从不有意扣留” narrows the limitation to deliberate withholding. The English first says the study cannot tell what anyone intended, then separately says it cannot show that pools never withhold space.  
  Proposed fix: 这些结果无法表明矿池从不保留区块空间而不供使用；即使有一家矿池这样做，也未必会在这些汇总数据中显现。
- **F49** (critical, segment 264): “区块越慢，手续费越高” presents a general rule and can suggest the blocks themselves move more slowly. The chart note summarizes an association between a slower pace of block production and higher fees in the observed comparisons.  
  Proposed fix: <b>出块较慢的时期，手续费较高。</b>
- **F50** (major, segment 290): “三次会话” suggests three conversations rather than three rounds of exploratory analysis.  
  Proposed fix: 三轮探索（供给冲击；控制变量和单位；区块满载程度和矿池集中度）
- **F51** (major, segment 294): “每个区块至 979,892” does not clearly say that 979,892 is the inclusive block-height cutoff for collection.  
  Proposed fix: 使用冻结的采集代码收集逐区块统计（涵盖截至区块高度 979,892 的每个区块）
- **F52** (critical, segment 296): “经四次修订后设定” makes four a count of successive revision events and puts them before the protocol was set. The English counts four amendments included in the protocol as set.  
  Proposed fix: 设定方案 P020，纳入四项修订；通过内部提交冻结后，运行一次
- **F53** (major, segment 297): “H2、H3 仍未解决” substitutes prose for the formal outcome labels in the record of the run.  
  Proposed fix: 已完成（2026年12月13日）：H1、H1b 得到支持；H2、H3 无定论

## Could not verify

- Segments 141, 149 and 150 refer to a share of the slope without explicitly saying whether the denominator is signed. The detailed definitions in 131, 164 and 167 use absolute values, so the explicit absolute values in 149 and 150 were not treated as translation errors.
- In segment 167, the English does not unambiguously say whether one opposite-direction result and one no-material-interaction result together count as “not supported”. The supplied material does not include the full protocol rule, so the fix does not change that part of the decision rule.
- Segment 278 gives 2.9 without a minus sign, whereas the regression result elsewhere is negative. The comparison appears to use the magnitude, but the translation follows the number as supplied.
- The rendered charts, linked files and any headings outside the supplied segments were not available for comparison.
