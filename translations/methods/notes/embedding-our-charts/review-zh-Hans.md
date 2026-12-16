# Translation review: /zh/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `903ed79dd984ed56a62b2add29f123cf22a79e037ca2d790ea0b813bf956b12f`; 6270 tokens in, 3966 out; about $0.03.

## Verdict

Only after the fixes below. The translation inserts an unspecified metric into the main chart’s finding and makes the limitation line sound like a list of conclusions the study did not state, rather than a statement about what the evidence does not show.

## Findings

- **F1** (major, segment 2): “新闻通讯” can mean a news-reporting genre in mainland Chinese. The English “newsletter” refers to a publication format and is not limited to news.  
  Proposed fix: 将“新闻通讯”改为“简报”。
- **F2** (major, segment 5): “新闻通讯” again risks being read as a type of news article rather than a newsletter, which the English lists separately from an article.  
  Proposed fix: 将“文章、新闻通讯、讲座”改为“文章、简报、讲座”。
- **F3** (major, segment 14): “说明其未表明哪些结论的一行文字” can be read as identifying conclusions the study did not state. The quoted “does not show” line identifies what the study’s results do not establish.  
  Proposed fix: 以及该研究中那行说明哪些解读不受结果支持的文字。
- **F4** (major, segment 28): “一行说明这里未表明哪些结论的文字” makes the card’s caveat sound like a note about conclusions not stated here, rather than a limit on what the results show.  
  Proposed fix: 每项研究还有一张发现卡片：这是一张图片，包含关键数字、一行说明结果不支持哪些解读的文字，以及署名。
- **F5** (critical, segment 32): “金额所对应的指标呈下降趋势” says a metric associated with those amounts fell. The English says “bitcoin-round amounts falling” and does not identify a separate metric or specify whether the decline is in count, share, or magnitude.  
  Proposed fix: 该研究的主图显示，以比特币为单位表示时数值规整的金额在下降，

## Could not verify

- The excerpt does not include the credit-band text, the HTML or Markdown examples, the Python script, or the conversion command introduced in the supplied segments.
- The English excerpt does not specify which quantity falls in segment 32.
