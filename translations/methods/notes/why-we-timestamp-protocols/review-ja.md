# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `83a4e7d45af133a4b462ff161d078da735959a072c5e4f9744740bf76d055299`; 9816 tokens in, 2773 out; about $0.02.

## Verdict

Only after the fix below. The December 13 update should make clear that each late timestamp is measured against that protocol’s own run, not against the second study’s run.

## Findings

- **F1** (major, segment 37): After the description of the second study’s run, 「実行の後になってから」 can be read as referring to that same run. The English says the other protocols were timestamped only after their respective runs. The next sentence’s 「実行の前か後か」 leaves the same reference unclear in the description of the public ledger.  
  Proposed fix: 12月10日以降に凍結された他のいくつかのプロトコルも、それぞれに対応する実行が終わった後に初めてタイムスタンプが付けられました。12月13日、これまでに凍結したすべてのプロトコルを私たちの公開プロトコル台帳に加え、各プロトコルについて、実際の日付と、タイムスタンプが対応する実行の前か後かを記載しました。

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their preservation could not be checked.
- Segment 9 does not specify whether “output size” means the output’s monetary amount or its size in bytes. The Japanese retains that ambiguity.
