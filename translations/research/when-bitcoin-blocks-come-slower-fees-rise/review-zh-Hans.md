# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b2640c9b75618061af5d8f815414134e0d312901d12959840d6c87f47aa7e8fc`; 26797 tokens in, 8416 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs corrections to the regression specification, the description of when the hypotheses were set, and the wording of several statistical results and decision rules.

## Findings

- **F1** (major, segment 95): “同时推动挖矿和需求” suggests that a confounding factor increases both mining and demand. “Moves mining and demand together” does not specify an upward direction.  
  Proposed fix: 同时影响挖矿和交易需求
- **F2** (critical, segment 135): “Δlog 手续费<sub>q</sub>” can be read as the log change in the total fee. The English equation uses “fee” as shorthand for the q-th percentile fee rate defined immediately before it.  
  Proposed fix: Δlog 手续费费率<sub>q</sub>
- **F3** (critical, segment 135): In “正式分析仍使用这批历史数据，设定了四个假设及其判定规则,” the formal analysis reads as the subject of “设定了.” The English assigns the four hypotheses and decision rules to the frozen P020 protocol, not to the formal analysis.  
  Proposed fix: P020 方案设定了四个假设及其判定规则。该方案在对同一批数据进行三轮探索后冻结，正式分析仍使用这批历史数据；
- **F4** (critical, segment 140): “满载程度对斜率的相对影响区间” frames the interval as measuring the effect of fullness on the slope. The English refers to the interval for a relative difference between the fuller and slacker groups’ slopes, not an identified causal effect.  
  Proposed fix: 较满组与较空组的斜率之差占中位手续费费率回归斜率绝对值的比例区间
- **F5** (critical, segment 152): “以中位手续费费率的回归斜率为基准表示” does not say that −49% and its interval are a ratio. The English says “as a share,” and the H2 rule in segment 164 specifies the absolute value of the median slope as the denominator.  
  Proposed fix: 较满周期组的斜率减去较空周期组的斜率，所得差值占中位手续费费率回归斜率绝对值的比例：-49%（-144% 至 +14%）。
- **F6** (critical, segment 161): “则被否定” can read as saying the hypothesis is disproved. “Contradicted” is the test’s classification for a result in the opposite direction, not a claim of conclusive disproof.  
  Proposed fix: 下界 &gt; 0 则判为“结果与假设相矛盾”
- **F7** (critical, segment 167): “两个边界各自属于……之一” explicitly allows a mixed pair: one opposite-direction result and one no-material-interaction result. The English “both are opposite or no material interaction” does not unambiguously say whether that combination qualifies. This affects the overall decision rule.  
  Proposed fix: 在核对 P020 的规则前，保留原文的范围：只有两种情景的判定均为方向相反或无实质性交互时，总体才判为“不支持”；否则仍无定论。
- **F8** (major, segment 185): “优先级违规” can be read as a breach of a formal rule or of the Bitcoin protocol. The cited observation concerns departures from the priority order in which transactions would be included.  
  Proposed fix: 交易纳入区块的顺序偏离优先顺序的情况
- **F9** (major, segment 231): “承载标题数字的发现” says the number appears in the title. “Headline number” means the key figure in the finding; the supplied English title contains no number.  
  Proposed fix: 写明关键数字的发现

## Could not verify

- Whether P020 classifies a mixed pair of one opposite-direction result and one no-material-interaction result as overall “not supported.” The full protocol is not included, and the English summary in segment 167 is ambiguous on that point.
