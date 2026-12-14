# Translation review: /zh/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `20d7a9ce902fc7cf3e15fea742996923fc5957d6f28fd47d15e29ea5c7a9d2ed`; 8189 tokens in, 5511 out; about $0.04.

## Verdict

Only after the fixes below. The translation is not ready to publish as a labelled translation: it blurs what the study counts as a round amount, overstates what finer-grained prices could establish, and changes how the note distinguishes documented limits from suspected ones.

## Findings

- **F1** (major, segment 2): “用它检验任何链上说法” presents the framework as a way to test a claim. The English says to apply the framework to a claim, which means identifying the limits it faces, not testing whether it is true.  
  Proposed fix: 以及如何用这套分类方法判断任何链上说法涉及哪些局限。
- **F2** (major, segment 15): “需要独立的支持” can read as a need for outside help or endorsement. The requirement is independent evidence supporting the link to particular on-chain activity.  
  Proposed fix: 外部来源可能提供补充证据，但要把这些证据与特定的链上活动联系起来，需要独立的证据支持，而且这种关联未必能建立。
- **F3** (critical, segment 28): “不涉及任何关于人的结论” says only that the study does not draw conclusions about people. The English limitation is that the measurement itself says nothing about people.  
  Proposed fix: 测量的是现有币被花费的频率，并明确说明，这项测量并不能说明任何关于人的情况。
- **F4** (major, segment 29): “需要独立的支持” leaves it unclear that the association between the outside evidence and particular on-chain activity must have independent evidentiary support.  
  Proposed fix: 但要把这类证据与特定的链上活动联系起来，需要独立的证据支持，而这种关联未必能建立。对于个人或私人公司，我们绝不建立这种关联。
- **F5** (major, segment 33): “比特币整额检验” can be read as a test for whole numbers of BTC. The English refers to round amounts denominated in bitcoin, with the test scaling with the size of the amount.  
  Proposed fix: 检验以比特币计的金额是否圆整时，检验方法要随金额大小调整，而所需数据不在该研究提取的数据中，因此问题的这一部分要等到后续扫描才能检验。
- **F6** (major, segment 36): “按美元计是否为整额” can suggest a test for whole dollars rather than round dollar amounts. “平静日检查” also leaves it unclear that calm refers to price volatility, not the level of on-chain activity.  
  Proposed fix: 第1项研究问的是金额以美元计是否圆整，因此用外部来源提供的每日收盘价为每个输出估值；针对价格波动较小日期的检验则使用一家交易所的每日最高价和最低价。
- **F7** (major, segment 38): “把每一项依赖它的说法标注为……外部数据集” can be read as classifying the claim itself as a dataset. The label identifies what the claim relies on.  
  Proposed fix: 并给每一项以外部数据为依据的说法加上<b>外部数据集</b>标签。该标签与<b>节点数据</b>和<b>代理指标</b>（用于推断行为的间接测量指标）并列。
- **F8** (critical, segment 40): “按整美元金额输入” means entered as a whole number of dollars, which is not necessarily a round dollar amount. The subsequent “按美元计为整额” carries that narrower reading into what the 5.5% and 1.2% refer to. “扣除偶然因素后” also obscures that the adjustment is for matches expected by chance.  
  Proposed fix: 第1项研究将每个输出与当天的收盘价相匹配，因此，当天价格波动较大时，一笔以圆整美元金额输入的支付可能无法被识别为这类支付。在2025年价格波动最小的日子里，小额输出中按美元计为圆整金额的比例为5.5%（扣除预期由巧合产生的比例后）；在价格波动最大的日子里，这一比例为1.2%。这一差距部分来自漏检，部分来自实际活动的差异，因为在价格波动较大的日子里，按比特币计为圆整金额的输出占比也上升了。
- **F9** (critical, segment 40): “则可以” states that hourly or per-block prices would let the two effects be separated. The English “could” gives this as a possibility, not a guarantee.  
  Proposed fix: 仅凭每日价格无法完全区分两者；如果有每小时或每个区块的价格，就有可能将两者完全区分开。
- **F10** (critical, segment 42): “已证明” elevates “shown” to proof. The heading contrasts what has been shown with what is only suspected.  
  Proposed fix: 有数据表明，还是仅怀疑存在
- **F11** (critical, segment 43): “推论出来的” makes a reasoned argument sound like an inference already reached, while “用数据证明的” and “被证明” turn empirical demonstration into proof. These are the two evidence statuses the note says it keeps distinct.  
  Proposed fix: 一项局限可以通过论证提出，也可以用数据展示。我们区分这两种情况。有些局限可以用数据展示，例如在已知正确答案的合成数据上应用该测量方法，或将样本与完整的区块链进行比较。另一些局限则只是根据数据的生成方式而怀疑存在。怀疑存在某项局限，是在信赖测量方法之前先检验它的理由，而不是放弃问题的理由。我们持续更新一份内部记录，记下遇到的每项局限、所属类型，以及数据是否已显示该局限，还是仅怀疑它存在。设计任何新研究前，我们都会查阅这份记录。
- **F12** (major, segment 47): “需要独立的支持” does not clearly convey that independent evidence must support the link to specific blockchain records.  
  Proposed fix: 但要把这些证据与特定的链上记录联系起来，需要独立的证据支持，而且往往做不到。
- **F13** (major, segment 48): “多付了手续费” can mean paying a higher fee to get into the next block without claiming that the fee was excessive. The example explicitly claims users “overpaid.”  
  Proposed fix: <b>“用户恐慌了，为了让交易进入下一个区块，支付了过高的手续费。”</b>
- **F14** (major, segment 49): “按美元计为整额” can be read as whole-dollar amounts, and “当时的价格有多准确” shifts the limitation from how precisely the price is known at the relevant moment to whether the price itself is accurate.  
  Proposed fix: 借助外部价格，可以测量哪些输出以美元计是圆整金额（第三类），但输出不是支付（<a href="/methods/notes/when-a-transaction-is-not-a-payment/">When a transaction is not a payment</a> [当一笔交易不是一次支付]），而能否检出这类输出，取决于我们对那一时刻的价格掌握得有多精确（第四类）。

## Could not verify

Nothing listed.
