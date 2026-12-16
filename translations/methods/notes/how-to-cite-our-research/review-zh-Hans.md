# Translation review: /zh/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8f393e168b101e92cf23c01fa0ec70b65ee64e6cbb8969724982a02d77a5dbab`; 7316 tokens in, 5873 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the definitions of finding types and statuses, avoid implying an unspecified dollar-rounding rule, and distinguish transaction outputs from the transfers they belong to.

## Findings

- **F1** (major, segment 20): “对版本1的引用始终有效” can read as a guarantee that the link will always work. “Stays true” is about the citation remaining accurate because the versioned data do not change.  
  Proposed fix: 因此，对版本1的引用仍能准确指明所用的数据版本。
- **F2** (critical, segment 23): “没有预先设计确认检验” narrows “without a prior confirmation design” to whether the test itself was designed in advance. The English treats the timing of test design as a separate disclosure and uses the broader confirmation design to define an exploratory finding.  
  Proposed fix: 对于<b>探索性</b>发现，研究者在注意到或考察这些发现之前，并没有预先制定用于确认这些发现的研究设计。
- **F3** (critical, segment 24): “有证据与之相矛盾” says that some conflicting evidence exists. “Contradicted” is the current assessment of the finding, not merely a statement that conflicting evidence exists.  
  Proposed fix: 发现的<b>状态</b>（得到支持、有所限定、与证据相矛盾等）与研究的版本不同。
- **F4** (critical, segment 32): “按美元计为整额” can be read as requiring a whole-dollar amount. The English specifies the two satoshi step sizes but does not specify a dollar step size here.  
  Proposed fix: 该研究发现，小额输出的金额按美元衡量时呈现整额特征的比例，高于金额为 10,000 sats 整数倍的比例，但并不高于金额为 1,000 sats 整数倍的比例。
- **F5** (major, segment 34): “其中包括找零和批量转账” can be read as counting batched transfers themselves. The counted units are transaction outputs, including outputs in batched transfers.  
  Proposed fix: 我们的指标统计的是交易输出，其中包括找零输出和批量转账中的输出。
- **F6** (major, segment 36): “嵌入附带署名的图表” narrows the chart's credit to an author name. The English says to keep the chart's attribution attached when embedding it.  
  Proposed fix: 下载和分析数据、嵌入图表并保留随图附带的出处说明，以及就某项研究询问 AI 助手，各有专门的说明。

## Could not verify

- The referenced BibTeX entries, five-line Python example, and sample output were not included in the supplied segments, so those blocks could not be compared.
- The supplied segments do not specify the exact dollar-rounding rule used in the cited study.
