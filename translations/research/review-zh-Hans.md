# Translation review: /zh/research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `39b91f21c5c649c82ebbde9edc2450273aa5daf92bf730e314f41ec118bdfc93`; 9568 tokens in, 2027 out; about $0.02.

## Verdict

Only after the fixes below. The translation should preserve the scope of the register’s promise to list results with no findings and make clear that the timing of protocols and timestamps is measured against the research tests, not an unspecified software or system run.

## Findings

- **F1** (major, segment 4): “没有发现所考察现象” narrows “found nothing” to failure to detect a particular phenomenon. The English says more broadly that results yielding no findings are also listed.  
  Proposed fix: 没有得出任何发现或发现比我们预期更有限的结果，也一并列出。
- **F2** (major, segment 8): “运行前” does not say what was run and can be read as referring to software. The requirement is that the protocol was fixed before the tests were carried out.  
  Proposed fix: 原创实证发现，按检验开始前已确定的方案进行检验。
- **F3** (major, segment 21): “在运行前” leaves the cutoff for the Bitcoin timestamp unclear: it is the start of the tests, not the start of an unspecified software or system run.  
  Proposed fix: 若有在检验开始前通过比特币加盖的时间戳，则以该时间戳为证；否则以我们的内部记录为证。
- **F4** (major, segment 29): “时间戳是在运行之前还是之后” leaves readers guessing which event the timestamp is compared with. The comparison is with the tests carried out under the protocol.  
  Proposed fix: 我们公开的方案账本列出了每个已冻结方案的指纹和实际日期，并注明相应的比特币时间戳是在该方案的检验之前还是之后加盖的。

## Could not verify

Nothing listed.
