# Translation review: /zh/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `815601e16db55db049be30463a79be51377c7f95732bb1cf2922ad1c3a053f9a`; 7824 tokens in, 1857 out; about $0.02.

## Verdict

Only after the fixes below. The wording in segments 14 and 28 can make a line about the limits of the evidence sound like a statement that the research shows nothing. Segment 32 can be read as saying that the amounts themselves got smaller.

## Findings

- **F1** (major, segment 14): “这项研究没有表明什么” can mean “this study did not show anything,” rather than identifying what the study does not establish.  
  Proposed fix: 以及该研究中那行说明哪些结论不能由研究结果得出的文字。
- **F2** (major, segment 28): “这没有表明什么” can read as “this shows nothing.” The card instead includes a line identifying what cannot be concluded from the finding.  
  Proposed fix: 每项研究还有一张发现卡片：一张图片，上面有关键数字、一行说明哪些结论不能由此得出的文字，以及署名。
- **F3** (critical, segment 32): “金额呈下降趋势” reads as a decline in the size of the amounts. The English does not explicitly say that the amounts got smaller or specify whether the decline is in the count or share of bitcoin-round amounts.  
  Proposed fix: 该研究的主图显示，以比特币为单位时数值规整的金额在减少

## Could not verify

- The exact measure that declines in segment 32: the English does not specify it, and the chart was not supplied.
- The credit-band text, HTML example, Python script, Markdown example and full conversion command introduced in the prose were not supplied.
