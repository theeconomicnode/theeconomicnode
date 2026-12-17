# Translation review: /zh/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1c6815514c687f0a7e3dc54efb33a481254672969e28f76fd9c51203e12689d0`; 26277 tokens in, 7608 out; about $0.06.

## Verdict

Only after the fixes below. The summary can be read as referring to exchanges rather than transactions, and several technical passages need to identify the quantities or decision rules more precisely. Confirm the rule for mixed H3 classifications against P020 before publication.

## Findings

- **F1** (major, segment 7): “费率最低的交易所对应的费率变化最大” can be read as referring to the exchanges with the lowest rates. The English refers to the lowest-fee transactions, not exchanges.  
  Proposed fix: 手续费费率最低的那部分交易，费率变化最大。
- **F2** (critical, segment 110): “就越会增强” can read as a prediction that restriction is more likely to increase sensitivity. The prediction tested is about the magnitude of the fee response when mining is more concentrated, under the restriction hypothesis.  
  Proposed fix: 我们检验了这样一项预测：如果矿工限制区块空间供给，那么在挖矿更集中的情况下，手续费对供给变化的反应会更强。
- **F3** (critical, segment 131): “满载差异占 |斜率| 的比例” makes −49% sound like a difference in block fullness divided by a slope. The numerator is the difference between the slopes for fuller and slacker periods.  
  Proposed fix: H2 较满周期组的斜率减去较空周期组的斜率，所得差值占 |中位手续费费率的回归斜率| 的比例为 -49%（-144% 至 +14%）：<b>仍未解决</b>。
- **F4** (critical, segment 131): “集中度交互项在 HHI 四分位距上的变化” describes a change in the interaction term itself. The reported percentages measure the change in the supply slope associated with an increase of one HHI interquartile range.  
  Proposed fix: H3 集中度交互作用：HHI 增加一个四分位距时，供给斜率的变化占 |斜率| 的比例：
- **F5** (major, segment 146): “已控制价格收益” does not clearly identify the control as a price return rather than an absolute gain. This finding should name the same rate variable as the methods.  
  Proposed fix: 已控制比特币价格收益率。
- **F6** (critical, segment 160): “较满周期组与较空周期组的斜率之差” does not explicitly specify the subtraction order. The English defines fuller minus slacker, and the sign determines how the estimate is classified.  
  Proposed fix: H2：用较满周期组的斜率减去较空周期组的斜率，所得差值占 |中位手续费费率的回归斜率| 的比例。
- **F7** (critical, segment 163): “只有两者都相反或都无实质性交互” requires the two scenarios to have the same classification. The English “both are opposite or no material interaction” can also mean that each scenario may independently fall into either class. Those readings give different decisions for a mixed pair.  
  Proposed fix: If P020 allows the mixed pair, use: 只有两个情景各自的判定都属于“方向相反”或“无实质性交互”这两类之一时，总体才判为“不支持”；否则仍未解决。 If P020 requires matching classifications, retain the current wording.
- **F8** (major, segment 176): “缺少价格收益率” and “价格收益和协变量” use different terms for the same price-return variable. The latter can be read as an absolute gain rather than a rate.  
  Proposed fix: 价格收益率和协变量均取第二个周期的值。

## Could not verify

- Segment 163: the P020 protocol text was not supplied, so I could not verify the overall classification when one concentration scenario is classified as opposite in direction and the other as having no material interaction.
