# Translation review: /zh/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4ea3fd4e38001f87b050fb3b23b1471596f115537a3db811338f220cf3374bf5`; 6268 tokens in, 2374 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows some of the reuse guidance and makes the chart’s decline more specific than the English does.

## Findings

- **F1** (major, segment 2): “电子简报” limits “newsletter” to electronic newsletters; the English also covers print newsletters.  
  Proposed fix: Replace “电子简报” with “简报”.
- **F2** (major, segment 5): “电子简报” again adds an electronic-only restriction to “newsletter”.  
  Proposed fix: Replace “电子简报” with “简报”.
- **F3** (major, segment 14): “哪些解读不受结果支持” recasts the study’s quoted “does not show” line as a line specifically about interpretations. The English identifies the line by what the study does not demonstrate.  
  Proposed fix: Replace “以及该研究中那行说明哪些解读不受结果支持的文字” with “以及该研究中说明‘这项研究没有表明什么’的那一行文字”.
- **F4** (major, segment 16): In “无论被复制……它都会保留下来”, the image and the credit are not clearly distinguished. The English says the credit stays with the image when the image is copied, cropped from a web page, pasted or screenshotted.  
  Proposed fix: 由于署名是图片的一部分，而不是图片旁边的图注，因此，无论图片是被复制、从网页上截取、粘贴到文档中，还是被截屏，署名都会保留下来。
- **F5** (major, segment 28): “一行说明结果不支持哪些解读的文字” narrows the card’s quoted “what this does not show” line to unsupported interpretations.  
  Proposed fix: Replace “一行说明结果不支持哪些解读的文字” with “一行说明‘这没有表明什么’的文字”.
- **F6** (critical, segment 32): “越来越少见” explicitly says that bitcoin-round amounts are becoming less common. The English says “bitcoin-round amounts falling” without specifying whether the decline is in their count, share or another measure.  
  Proposed fix: Replace “该研究的主图显示，以比特币为单位时数值规整的金额越来越少见” with “该研究的主图显示，以比特币为单位时数值规整的金额所对应的指标呈下降趋势”.

## Could not verify

- The exact measure that declines in segment 32 cannot be determined from the supplied prose; the chart and its axis labels were not provided.
- The credit-band text and the code examples introduced by the prose were not included in the supplied segments.
