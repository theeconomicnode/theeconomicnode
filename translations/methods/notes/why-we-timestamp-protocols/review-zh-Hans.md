# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ba42625345c680e570f7cf1267463b9f146826ab7f5abc59b6aa16e6090c4850`; 9172 tokens in, 2396 out; about $0.02.

## Verdict

Only after the fix below. Segment 36 narrows a disclosure about what the project has yet to demonstrate to a statement about who has verified it.

## Findings

- **F1** (critical, segment 36): “尚未经项目外人员核验” means “not yet verified by anyone outside the project.” The English heading, “Not yet demonstrated,” says the procedure has yet to be demonstrated; the paragraph then explains why outsiders have not yet been able to check it. The translation limits the heading to external verification.  
  Proposed fix: <b>尚未展示：</b>

## Could not verify

- Segments 24–25 refer to two OpenTimestamps commands, but the commands themselves were not included in the supplied segments, so their preservation could not be checked.
- In segment 9, the English “output size” does not specify whether it means the amount in an output or its serialized size in bytes. The translation “输出大小” leaves the same distinction unresolved.
