# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `bbaee23e656de411b15cac74e0ec5c5765ea8e5340723e5c8a54a9ce3bfd4920`; 38461 tokens in, 9621 out; about $0.09.

## Verdict

Only after the fixes below. Several passages confuse amounts that look round with an act of rounding, obscure what a chart percentage measures, or blur the distinction between research findings and issues raised in review.

## Findings

- **F1** (major, segment 5): “看起来是按哪种单位取整” suggests that someone rounded the amounts. The English asks which currency makes the recorded amounts look round, not whether anyone rounded them.  
  Proposed fix: 那么，如今网络上记录的金额，用美元表示时看起来是整额，还是用比特币表示时看起来是整额？
- **F2** (critical, segment 17): “按各判据计为整额的小额输出……占比” can read as a share of all outputs in simple transactions. The denominator is small outputs in simple transactions. “各判据” also introduces an unexplained reference in a standalone chart subtitle.  
  Proposed fix: 2014–2026 年，简单交易中低于 100 美元的小额输出里，金额为整额的比例，按年统计（2026 年截至12月9日）
- **F3** (major, segment 21): “主运行” is an opaque software calque in a standalone source line. It does not clearly identify the principal analysis as the source of the chart.  
  Proposed fix: 来源：The Economic Node，2026年12月10日的主要分析结果。2026 年仅涵盖1月1日至12月9日。
- **F4** (major, segment 24): “不是支付或发送者的标签” obscures the classification boundary: transaction shape tells readers how the transaction is structured, not whether it represents a payment or who sent it.  
  Proposed fix: 这种分类只依据交易结构，不判断交易是否包含支付，也不识别发送者：
- **F5** (major, segment 29): “主运行” does not clearly identify the principal analysis as the source of the chart.  
  Proposed fix: 来源：The Economic Node，主要分析结果。2025 年全年；简单交易中的输出共 154.5 百万个。
- **F6** (major, segment 39): “平静日” reads like an unexplained category label in the standalone title. It does not tell readers that the relevant condition is low volatility in Bitcoin's price.  
  Proposed fix: 比特币价格波动最小的日子，链上金额按美元计为整额的比例最高
- **F7** (major, segment 66): “仅按平静日统计” uses an unexplained category label in a standalone chart title. It should make clear what is calm, while preserving that “all days” means a pooled comparison, not a lead on every individual day.  
  Proposed fix: 自 2025 年起，无论按全部日期统计，还是只统计比特币价格波动较小的日子，美元整额占比都领先
- **F8** (major, segment 72): “主运行” obscures the source of the chart, and “2026 年为部分年份” does not clearly say that the data cover only part of that year.  
  Proposed fix: 来源：The Economic Node，2026年12月10日的主要分析和平静日检验结果。*2026 年数据仅涵盖1月1日至12月9日。
- **F9** (major, segment 81): “定期支付” implies payments made on a regular schedule. “Recurring payments” also includes payments that recur at irregular intervals.  
  Proposed fix: 重复发生的支付，其金额是以美元计保持不变，还是以 sats 计保持不变？
- **F10** (critical, segment 83): “取整测量几乎不支持” makes the measure sound like it observes an act of rounding and shifts “gives that little support” toward virtually no support.  
  Proposed fix: 如果你听说现在的价格是用比特币定的，这项衡量金额是否为整额的指标对这种说法的支持很弱。
- **F11** (major, segment 86): “链上小额输出很少提供……迹象” reads as a statement about how often individual outputs signal use as a unit of account. The English describes how little evidence the aggregate measure provides.  
  Proposed fix: 单看这一项指标，链上小额输出的整体情况并未显示出多少比特币被用作记账单位的迹象。
- **F12** (major, segment 99): “比特币金额以哪种货币取整？” asks which currency is used to perform a rounding operation. The cited title asks which currencies the amounts are round in. The English title is also missing, contrary to the glossary rule for citing the project's own pages.  
  Proposed fix: <b>在此基础上的研究：</b><a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to? [比特币金额按哪些货币计为整额？]</a>。
- **F13** (major, segment 120): “与 10,000 sats 的比较” can be read as a comparison with the amount 10,000 sats itself. The limitation concerns a comparison of shares using exact multiples of 10,000 sats as the Bitcoin criterion.  
  Proposed fix: 美元领先的结论仅限于以 10,000 sats 的整数倍判定比特币整额时的比较，而且每次都并列说明 1,000 sats 判据的结果。
- **F14** (major, segment 274): “每项发现” uses the label for the study's research findings where the English refers to issues raised by reviewers. It also drops the folder name “reviews”.  
  Proposed fix: 我们已回应一次 AI 红队审查和两轮外部 AI 审查（AI 审查，不是同行评审）；审查发现的每个问题及我们的回应都在 reviews 文件夹中。
- **F15** (major, segment 288): “25 项发现” can be read as 25 research findings. The number counts issues raised by the AI red team.  
  Proposed fix: 已完成（2026年12月10日）：审查发现 25 个问题，均已回应（见“研究材料、代码和数据”）
- **F16** (major, segment 290): “15 项发现” can be read as 15 research findings. The number counts issues raised in the first outside AI review.  
  Proposed fix: 已完成（2026年12月10日）：审查发现 15 个问题，均已回应（见“研究材料、代码和数据”）
- **F17** (major, segment 292): “12 项发现” can be read as 12 research findings. The number counts issues raised in the second outside AI review.  
  Proposed fix: 已完成（2026年12月10日）：审查发现 12 个问题，均已回应（见“研究材料、代码和数据”）
- **F18** (major, segment 301): “25 项发现” and “每项发现” use the research-finding label for issues raised in review, obscuring both what the count refers to and what the authors responded to.  
  Proposed fix: <b>审查：</b><a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">技术材料审查、AI 红队审查（发现 25 个问题）和两轮外部 AI 审查</a>，均未经编辑，并附有我们对审查发现的每个问题的回应。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-20

Segments [5, 11, 17, 21, 24, 29, 39, 66, 72, 81, 83, 84, 87, 100, 106, 108, 121, 275, 289, 291, 293, 302] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation changes how the study sample and low-volatility days are defined, and makes the protocol’s reason for assigning the narrower outcome more specific than the English does.

- **F19** (critical, segment 11): “只支付一到两笔金额” defines simple transactions by the number of payments. The English counts amounts paid out, including amounts that are not payments, such as change.  
  Proposed fix: 简单交易（只转出一笔或两笔金额的交易）
- **F20** (critical, segment 39): “比特币价格波动最小的日子” narrows the finding to the days with the very lowest volatility. The English says “calm days,” not the least volatile days.  
  Proposed fix: 在比特币价格波动较小的日子，链上金额按美元计为整额的占比最高
- **F21** (major, segment 72): “平静日检验” reads like an unexplained study label. In a chart source note read on its own, it does not tell readers what was calm.  
  Proposed fix: 来源：The Economic Node，2026年12月10日的主要分析及针对比特币价格波动较小日期的检验。*2026 年数据仅涵盖1月1日至12月9日。
- **F22** (major, segment 84): “人们用来计数的单位” suggests a unit for counting things. The English asks how a new currency becomes the unit people use to reckon monetary amounts.  
  Proposed fix: 如果你不使用比特币，更大的问题是：一种新货币怎样成为人们算账时使用的单位？
- **F23** (major, segment 87): “多少比特币被用作记账单位” can be read as asking how much bitcoin was used. “多少” should qualify the evidence, not the quantity of bitcoin.  
  Proposed fix: 单看这一项指标，比特币账本中的小额链上输出很少显现出以比特币为记账单位的迹象。
- **F24** (critical, segment 121): “美元领先的预测未通过检验” adds a specific prediction to the protocol’s outcome criterion. The English says only that the finer bitcoin test did not hold. “美元领先的结论” also replaces the source’s broader reference to “the claim.”  
  Proposed fix: <b>为什么是“范围更窄”：</b>当主要比较中的反超和占比下降均成立，但采用更细的比特币整额判据的检验未得到预期结果时，方案的结果表给出这一标签。该主张仅限于以 10,000 sats 整数倍判定比特币整额时的比较，且每次陈述这一主张时都同时列出 1,000 sats 判据的结果。
- **F25** (major, segment 275): “审查提出的每个问题” can be read as every question or problem raised, rather than every review finding. That changes the scope of what readers are told is in the folder.  
  Proposed fix: 每项审查发现及我们的回应都在 reviews 文件夹中。
- **F26** (major, segment 289): “审查提出 25 个问题” can be read as a count of questions posed or problems raised. The 25 are review findings.  
  Proposed fix: 已完成（2026年12月10日）：共 25 项审查发现，均已逐项回应（见“研究材料、代码和数据”）
- **F27** (major, segment 291): “审查提出 15 个问题” can be read as a count of questions posed or problems raised. The 15 are review findings.  
  Proposed fix: 已完成（2026年12月10日）：共 15 项审查发现，均已逐项回应（见“研究材料、代码和数据”）
- **F28** (major, segment 293): “审查提出 12 个问题” can be read as a count of questions posed or problems raised. The 12 are review findings.  
  Proposed fix: 已完成（2026年12月10日）：共 12 项审查发现，均已逐项回应（见“研究材料、代码和数据”）
- **F29** (major, segment 302): “提出 25 个问题” and “审查提出的每个问题” refer to questions or problems, while the English counts 25 red-team findings and states that a response is included for every finding.  
  Proposed fix: <b>审查：</b><a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">技术材料审查、AI 红队审查（25 项发现）和两轮外部 AI 审查</a>，均未经编辑，并附有我们对每项审查发现的回应。
