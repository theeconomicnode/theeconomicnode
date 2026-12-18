# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0ab5a2645e3ede4d6e7251c2c376d18957980908b69828ef41279cb754a61ec6`; 9168 tokens in, 3073 out; about $0.02.

## Verdict

Only after the fixes below. The description should distinguish the tests recorded in advance from the run that applies them, and the status label should make clear that the procedure had not yet been independently verified.

## Findings

- **F1** (major, segment 2): “在执行确认检验之前写下每项研究的检验” blurs the distinction between the tests specified for each study and the confirming run in which those tests are applied.  
  Proposed fix: 为什么我们在用于确认结果的那一轮检验开始前，先记录每项研究将采用的检验，并在比特币上为写下的内容加盖时间戳；这能证明什么，以及我们在哪些地方没有做到位。
- **F2** (major, segment 36): “尚未展示” suggests that something has not yet been shown or presented. “Not yet demonstrated” refers to the lack of external verification at that point, not just a lack of presentation.  
  Proposed fix: <b>尚未经外部验证：</b>

## Could not verify

- Segment 9: The supplied text does not establish whether “output size” means the amount of bitcoin in an output or its serialized size in bytes.
- Segments 24–25: The two command lines are not included, so their preservation cannot be checked.
