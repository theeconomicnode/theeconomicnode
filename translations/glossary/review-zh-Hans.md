# Translation review: /zh/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5445ce072085e2f6610c23e3e98362f5390c5dde09c70c4778cc4e8d44e1d654`; 22821 tokens in, 7623 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to clarify how the turnover and slowdown measures are calculated, when the test rules are fixed, and what the mining study did not observe.

## Findings

- **F1** (major, segment 1): “TEN 操作性定义” can be read as “ten operational definitions” rather than as The Economic Node’s operational definitions. The page lists 24 entries.  
  Proposed fix: TEN 的操作性定义
- **F2** (major, segment 4): “TEN 操作性定义” can be read as a count rather than as a heading identifying whose definitions these are.  
  Proposed fix: TEN 的操作性定义
- **F3** (major, segment 101): “除以……再对这些年度日均值取平均” puts the cross-year averaging after the division. The formula uses the average of the yearly daily means as the denominator.  
  Proposed fix: 分子是每年被用掉的币数。分母的计算方法是：先按年计算该规模段未花费币数的日均值，再对各年的日均值取平均。
- **F4** (critical, segment 120): “没有迹象表明他们会借此行事” reads as a statement about what miners might do, rather than a lack of evidence that they act on the incentive. “挖矿重置” also leaves unclear that it is the mining difficulty that resets.  
  Proposed fix: Replace the bracketed translation with [比特币挖矿难度重设对矿工有诱惑力。未见他们付诸行动的迹象]
- **F5** (major, segment 129): “在确认运行之前” can mean ‘before confirming execution.’ The English says the rules and effect threshold are fixed before the confirmatory test is run.  
  Proposed fix: Replace “都在确认运行之前确定” with “都在开展确认性检验之前确定”.
- **F6** (critical, segment 133): “没有迹象表明他们会借此行事” shifts the lack of observed action toward a claim about what miners might do. “挖矿重置” does not identify difficulty as what resets.  
  Proposed fix: Replace the bracketed translation with [比特币挖矿难度重设对矿工有诱惑力。未见他们付诸行动的迹象]
- **F7** (major, segment 142): “穿过之前五天数据的一条直线所对应的值” suggests that the line passes through the observations and does not say where to evaluate it. The formula uses the line fitted to the preceding five days, evaluated on the last day.  
  Proposed fix: 最后 144 个区块所用时间的自然对数，减去根据此前五天的数据拟合出的直线在最后一天的取值，再减去用同样方法为周期中段某一天算出的差值（用作对照，检查结果是否可能由偶然因素造成）。
- **F8** (critical, segment 148): “没有迹象表明他们会借此行事” shifts the lack of observed action toward a claim about what miners might do. “挖矿重置” does not identify difficulty as what resets.  
  Proposed fix: Replace the bracketed translation with [比特币挖矿难度重设对矿工有诱惑力。未见他们付诸行动的迹象]
- **F9** (critical, segment 162): “没有迹象表明他们会借此行事” shifts the lack of observed action toward a claim about what miners might do. “挖矿重置” does not identify difficulty as what resets.  
  Proposed fix: Replace the bracketed translation with [比特币挖矿难度重设对矿工有诱惑力。未见他们付诸行动的迹象]
- **F10** (major, segment 263): “在确认运行之前” can mean ‘before confirming execution.’ The threshold must be written into the frozen protocol before the confirmatory test is run.  
  Proposed fix: 在开展确认性检验之前，将这一门槛写入冻结方案。
- **F11** (critical, segment 267): “没有迹象表明他们会借此行事” shifts the lack of observed action toward a claim about what miners might do. “挖矿重置” does not identify difficulty as what resets.  
  Proposed fix: Replace the bracketed translation with [比特币挖矿难度重设对矿工有诱惑力。未见他们付诸行动的迹象]

## Could not verify

Nothing listed.
