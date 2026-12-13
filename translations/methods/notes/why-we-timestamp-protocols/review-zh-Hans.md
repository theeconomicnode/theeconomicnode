# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `61c686fb786c374904605d58054fa0718d2b2de234bfb2bbf26696eec4f4c53b`; 7621 tokens in, 3351 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows the disclosure about what has not yet been demonstrated and can overstate how many other protocols were timestamped late.

## Findings

- **F1** (critical, segment 36): “尚未在已发表的研究中得到展示” limits “Not yet demonstrated” to what has been shown in published studies. The disclosure is that outsiders have not yet been able to perform the checks at all, not merely that the checks have not been demonstrated in a publication.  
  Proposed fix: <b>尚未得到外部验证：</b>
- **F2** (major, segment 39): “自12月10日以来冻结的其他几份方案” can be read as referring to the entire remaining set of protocols frozen since December 10. The English says several other protocols were timestamped late, without saying whether that was all of them.  
  Proposed fix: 自12月10日以来冻结的方案中，还有几份也是在各自的检验结束后才加盖时间戳的。

## Could not verify

- Segment 9: The English does not specify whether “output size” means the amount of a transaction output or its serialized size. “输出大小” leaves that distinction open as well.
- Segments 24–25: The two OpenTimestamps commands are referred to but not included in the supplied segments, so their preservation could not be checked.
