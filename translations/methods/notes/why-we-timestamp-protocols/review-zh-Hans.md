# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `37e80f8f9879bb4d36a98f918ad2b64bf4b5606d673e679810ff6f4962c7cd27`; 9173 tokens in, 2778 out; about $0.02.

## Verdict

Only after the fixes below. The description makes the pre-run timing apply to the Bitcoin timestamp as well as to writing down the tests, and the disclosure heading obscures what had not yet been demonstrated to people outside the project.

## Findings

- **F1** (critical, segment 2): “在执行确认检验之前写下每项研究的检验并在比特币上加盖时间戳” makes both actions occur before the confirming run. The English puts the timing condition on writing down the tests without explicitly extending it to the Bitcoin timestamp. That distinction matters because segment 39 discloses timestamps made after the run.  
  Proposed fix: 我们为什么在确认阶段的检验开始前写明每项研究的检验，又为什么在比特币上为这些检验加盖时间戳；这样做能证明什么，以及我们在哪些地方做得不够。
- **F2** (major, segment 36): “尚未在已发表的研究中得到展示” adds a restriction to where the procedure has been shown. The point of “Not yet demonstrated” is that people outside the project had not yet been able to check the procedure, not simply that it had not been presented in a published study.  
  Proposed fix: <b>尚未经项目外人员核验：</b>

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied segments, so their preservation could not be checked.
