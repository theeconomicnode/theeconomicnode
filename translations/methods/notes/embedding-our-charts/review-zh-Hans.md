# Translation review: /zh/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `95c57ed4dcbf15842ac0e84607152f50849d2a6c371009e70b26c59fb49e77d0`; 6280 tokens in, 2412 out; about $0.02.

## Verdict

Only after the fixes below. The translation specifies how a chart measure fell when the English does not, and it strengthens several statements about what the evidence shows or what the embed requires.

## Findings

- **F1** (major, segment 9): “折叠控件” names the kind of control but does not tell readers that it is initially collapsed and that the options are hidden until they open it.  
  Proposed fix: 研究页面上每张可重复使用的图表下方都有一个默认收起的控件 <b>Embed this chart</b>［嵌入此图表］，展开后可看到以下选项：
- **F2** (critical, segment 14): “结果不能表明什么” says what the results cannot show. The quoted label “does not show” states what the study does not show, without making a claim about what it cannot show.  
  Proposed fix: 以及该研究中说明其未表明哪些结论的一行文字。
- **F3** (critical, segment 19): “也没有跟踪” asserts that there is no tracking. “Needs no … tracking” says only that tracking is not required for the embed to work.  
  Proposed fix: 不需要脚本，也不需要跟踪。
- **F4** (critical, segment 28): “该结果不能表明什么” changes “what this does not show” into a statement about what the result cannot show.  
  Proposed fix: 一行说明这里未表明哪些结论的文字
- **F5** (critical, segment 32): “金额出现得越来越少” specifies that bitcoin-round amounts occurred progressively less often. “Bitcoin-round amounts falling” states a decline without specifying whether the chart measures frequency, share, or something else.  
  Proposed fix: 第1项研究的主图显示，以比特币为单位时数值规整的金额所对应的指标呈下降趋势

## Could not verify

- The chart measure behind “bitcoin-round amounts falling” is not identified in the supplied segments.
- The live interface labels and the referenced credit band, snippets, and chart files were not supplied for comparison.
