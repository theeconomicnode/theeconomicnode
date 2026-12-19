# Translation review: /ja/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `76d44494c2c07634e8773579727fcd554f5a1d328b5aee95110c2784d7f72177`; 5869 tokens in, 1637 out; about $0.01.

## Verdict

Only after the fixes below. The translation should distinguish the tests from their pass/fail rules and make clear that the ledger records when each protocol was timestamped relative to the run.

## Findings

- **F1** (major, segment 20): 「検証と合否の基準」 can be read as two kinds of criteria, rather than as the tests themselves and the separate rules for deciding whether they pass or fail.  
  Proposed fix: 実施する検証の内容と合否の判定基準、およびそれらがいつ固定されたかを示す証拠です。
- **F2** (major, segment 28): 「ビットコインのタイムスタンプが実行の前か後か」 leaves unclear whose timestamp is meant and can be read as referring to the time shown on the timestamp rather than when each protocol was timestamped.  
  Proposed fix: 公開しているプロトコル台帳には、私たちが凍結したすべてのプロトコルのフィンガープリントを記載しています。各プロトコルについて、実際の日付と、ビットコイン上でそのプロトコルにタイムスタンプを付けたのが実行前か実行後かも示しています。

## Could not verify

Nothing listed.
