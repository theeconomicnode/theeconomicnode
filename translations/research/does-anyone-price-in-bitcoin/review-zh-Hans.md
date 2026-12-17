# Translation review: /zh/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a758e79663b1997ab88f757201997b3474f3896e641bf50d425efd45c20c1481`; 38513 tokens in, 10838 out; about $0.09.

## Verdict

Only after the fixes below. The main findings and limitations are generally preserved, but the translation leaves the denominator of the first chart ambiguous, blurs several other numerical references, and mislabels parts of the revision record.

## Findings

- **F1** (critical, segment 16): “简单交易中按各判据计为整额的小额输出……占比” can be read as the share of all simple-transaction outputs that are both small and round. The denominator is small outputs only.  
  Proposed fix: 简单交易的小额输出（低于 100 美元）中，按各判据计为整额的占比，按年份列示，2014–2026 年（2026 年截至12月9日）
- **F2** (major, segment 28): “2025 日历年” does not naturally identify the full calendar year 2025, and “154.5 百万个” is a machine-like rendering of the output count. State the period and write the count in grouped digits.  
  Proposed fix: 来源：The Economic Node，主分析运行。2025 年全年；简单交易中的输出共 154,500,000 个。
- **F3** (major, segment 33): “还有什么可以解释” can read as “What else can be explained?” The heading asks what else could explain the observed pattern.  
  Proposed fix: <b>还有哪些可能的解释：</b>
- **F4** (major, segment 91): “只公布总数” can imply that only a grand total is published. The disclosure is that published figures are aggregated, rather than reported output by output.  
  Proposed fix: 我们统计符合条件的输出的金额和日期，只公布汇总统计。
- **F5** (major, segment 95): “更新的区块数据” can mean revised data for the same blocks. The weekly check uses newer blocks.  
  Proposed fix: 每周检查会将这些数字与较新区块的数据作比较，并将本研究标记为待重新评估。
- **F6** (critical, segment 148): In “低于 10,000 sats 的输出（价格为 100,000 美元时约 10 美元）”, the parenthesis appears to give the value of the below-threshold outputs. The approximate $10 value refers to the 10,000-sat cutoff itself.  
  Proposed fix: 低于 10,000 sats 的输出根本无法通过检验；当比特币价格为 100,000 美元时，这一门槛约合 10 美元。随着价格上涨，越来越多的小额输出低于这一门槛。
- **F7** (major, segment 155): “平静日的区间” can refer to the price-range bands used to select calm days. The source means statistical intervals for the calm-day comparison, obtained by resampling days.  
  Proposed fix: 平静日比较的统计区间通过按日重抽样得出，不涵盖价格来源、时点或设定方面的误差。
- **F8** (major, segment 255): “60.0 百万个” is a machine-like quantity expression in mainland Chinese. The annual cap should be immediately readable, particularly because the next clause prorates it for 2026.  
  Proposed fix: （每年 60,000,000 个，2026 年按 343 天折算）
- **F9** (major, segment 263): “约 1.28 十亿个” is not a natural or readily readable expression of the cited study’s sample size in mainland Chinese.  
  Proposed fix: 该研究统计了截至区块 613,999 的约 1,280,000,000 个非零输出的小数精度。
- **F10** (critical, segment 265): “约 90% 的链上转账金额” and “在具有经济意义的转账金额中，约 75%” can be read as percentages of individual transfer records. Both percentages refer to aggregate transfer volume, with different denominators.  
  Proposed fix: 链上转账总金额的约 90% 与具有经济意义的交易无关；在与具有经济意义的交易相关的链上转账总金额中，约 75% 与交易所或类似中介有关。
- **F11** (major, segment 266): In the comparison by size, “大额输出按比特币计为整额的情况多得多” can suggest a larger raw count. “Far more often” refers to frequency within a group, not the number of qualifying outputs.  
  Proposed fix: 按金额档比较也是一项新的测量：大额输出按比特币计为整额的比例高得多，不过这种差异可能部分源于固定的 sats 步长。
- **F12** (major, segment 345): “30 个英文单词” adds a language restriction to the stated house rule. The source says “30 words or fewer” without specifying English in the rule.  
  Proposed fix: &quot;一句话概括发现&quot;缩短为一句通俗的话，最多 30 个词（适用于所有研究的本站规则）；
- **F13** (major, segment 353): “随机区间” suggests that the bands were randomly selected. The chance bands are fixed bands used to estimate the chance baseline.  
  Proposed fix: （平静日、交易形态、1,000 sats 判据、偶然基线区间校正和 sats 整额占比校正、针对代币输出的敏感性分析）
- **F14** (major, segment 353): “每个已读来源现在也注明” makes it sound as though the cited sources themselves now describe their relationship to this study. This is a change to the study page’s discussion of those sources.  
  Proposed fix: 本页现在也逐一说明本研究的结果与所读各来源的关系（发布检查 29，显示在研究索引中）。
- **F15** (major, segment 354): “本页或其输出中” does not clearly distinguish published analysis files from Bitcoin transaction outputs, the term “输出” used throughout the study.  
  Proposed fix: 该表只是重述已在本页或本研究的结果文件中发布的结果。

## Could not verify

- The rendered charts, copyable CSV data, full tables (including the table described in segment 353), and citation text are not included in the supplied segments.
- The supplied text does not establish whether the link wording in segment 99 is the destination page’s official title or descriptive link text.
- Segment 353’s English calls the alternatives already run and recorded while also saying some were never tested. Without the table, it is not possible to tell which distinction the authors intended; the translation preserves the ambiguity.
