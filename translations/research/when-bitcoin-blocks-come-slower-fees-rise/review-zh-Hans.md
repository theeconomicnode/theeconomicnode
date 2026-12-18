# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `44aff95c2246be2677ca8639a2a93042971b17f98697af41294e39df282890a7`; 26841 tokens in, 7559 out; about $0.06.

## Verdict

Only after the fixes below. The main findings and limitations are preserved overall, but several passages leave the direction or denominator of an estimate unclear, and one makes a decision rule more explicit than the English warrants.

## Findings

- **F1** (major, segment 8): “区块来得慢 10%” can be read as a 10% longer interval between blocks. The headline estimate refers to 10% fewer blocks per day, as segment 11 specifies.  
  Proposed fix: <b>2016 至 2024 年间，每日区块数减少 10% 时，典型手续费费率约高 36%，其中费率最低的交易变化最大。</b>
- **F2** (major, segment 94): “原本出价（费率）最低的人” refers to those who bid least. The English refers to those who were paying least; an offered bid and a fee rate actually paid are not interchangeable.  
  Proposed fix: 价格上涨，其中原本支付费率最低的人面临的涨幅最大。
- **F3** (major, segment 135): “由 Bitcoin Core 按区块权重计算” can read as weighting whole blocks when calculating percentiles. Bitcoin Core calculates the percentiles within each block over the weight occupied by its transactions, excluding coinbase.  
  Proposed fix: getblockstats 手续费费率百分位数，由 Bitcoin Core 在每个区块内按各笔交易所占权重计算，不计 coinbase
- **F4** (critical, segment 150): “每日区块数每变化一个对数点，……变化 -2.89 个对数点” leaves the direction of the change in block supply unspecified. The negative slope describes the fee-rate change per one-log-point increase in daily block count; a decrease has the opposite fitted response.  
  Proposed fix: 2016–2024 年，在控制价格收益率后，相邻难度周期之间，每日区块数每增加一个对数点，区块中位数手续费费率的估计变动为 -2.89 个对数点（-3.62 至 -1.82）。
- **F5** (critical, segment 152): “回归斜率绝对值” adds an absolute value to the denominator. This English segment says “the median slope,” not its absolute value. Segment 164 explicitly specifies an absolute value for H2, so the discrepancy should not be silently resolved in the translation.  
  Proposed fix: 较满周期组的斜率减去较空周期组的斜率，所得差值占中位手续费费率回归斜率的比例：-49%（-144% 至 +14%）。
- **F6** (critical, segment 167): “两个边界各自属于……之一” explicitly assigns a mixed case—one bound opposite and the other with no material interaction—to “not supported.” The English “both are opposite or no material interaction” does not unambiguously resolve that case.  
  Proposed fix: 只有两个边界的判定均为“方向相反”或“无实质性交互”时，总体才判为“不支持”；否则仍未解决。
- **F7** (major, segment 175): “相对于基准斜率” introduces an undefined baseline. “Fullness share” refers to the defined H2 measure in segment 164, not a ratio to a baseline that could be read as the slacker group's slope.  
  Proposed fix: 较满组与较空组的斜率之差占中位手续费费率回归斜率绝对值的比例为 -29% 至 -68%
- **F8** (major, segment 185): “交易纳入顺序偏离优先级” narrows “priority violations” to a problem with ordering. The English does not limit the cited finding to sequence; it can also cover higher-priority transactions being passed over.  
  Proposed fix: 未按交易优先级纳入交易的情况

## Could not verify

- Whether “median slope” in segment 152 is intentionally signed or is shorthand for the absolute-value denominator specified in segment 164.
- How the frozen P020 rule classifies a mixed case in segment 167 where one bound is opposite and the other shows no material interaction.
