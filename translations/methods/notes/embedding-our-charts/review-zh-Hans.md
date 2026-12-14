# Translation review: /zh/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `949db909901fc2c84f272e74de7eb1c1ffabd79dcf0ae1ec3031fcec366a6451`; 6061 tokens in, 2315 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows the measure shown in study #1 to whole-bitcoin amounts and obscures several references to the limits of what the evidence supports.

## Findings

- **F1** (major, segment 14): “研究的‘没有表明’一行” does not make clear that the file includes a line specifying what the study’s results do not show.  
  Proposed fix: 以及该研究中说明结果不能支持哪些结论的一行文字。
- **F2** (major, segment 28): “这并不表明什么” can mean that the card’s key number shows nothing of consequence, rather than that the card specifies what cannot be concluded. “其注意事项” also reads as a general precaution rather than a qualification of the finding.  
  Proposed fix: Replace “一张包含关键数字、‘这并不表明什么’一行和署名的图片” with “一张图片，上面有关键数字、一行说明该结果不能支持哪些结论的文字，以及署名”. Replace “发现、其注意事项” with “发现、对该发现的限定说明”.
- **F3** (major, segment 31): “让注意事项与图表同行” reads as a slogan about general precautions. The heading asks readers to keep the specific qualification about what the evidence supports with the chart.  
  Proposed fix: 使用图表时一并保留限定说明
- **F4** (critical, segment 32): “比特币整数金额” restricts the finding to amounts that are whole numbers of BTC. “Bitcoin-round amounts” describes amounts with round values when expressed in bitcoin, not necessarily whole BTC.  
  Proposed fix: 第1项研究的主图显示，以比特币为单位表示时数值规整的金额呈下降趋势

## Could not verify

- Segment 32 does not specify the exact rule for classifying amounts as bitcoin-round or whether the decline is in a count, a share, or another measure.
- The localized interface and the rendered chart and code examples are not included, so the control labels and example contents could not be checked against the live page.
