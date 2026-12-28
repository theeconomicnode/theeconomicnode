# Translation review: /ja/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `10044609ac9dae9d36f0aee076926a4d729a874687d1d5142ddbcc114be5b28f`; 12758 tokens in, 3705 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish where a file came from from who owns it, preserve the strength of the verification claim and the timing of the key-change disclosure, and make clear what to do if a replacement copy still fails verification.

## Findings

- **F1** (major, segment 1): 「当サイトのものか」 asks whether the file belongs to the site, not whether it originated with The Economic Node. In the standalone title, 「当サイト」 also leaves the source unnamed.  
  Proposed fix: ファイルの出所がThe Economic Nodeか確認する
- **F2** (major, segment 2): 「本当にThe Economic Nodeのものであり」 describes ownership or affiliation rather than what the check verifies: that the file came from The Economic Node.  
  Proposed fix: 研究のデータ、コード、またはプロトコルのファイルについて、出所が本当にThe Economic Nodeであり、変更されていないことを、同プロジェクトの署名に対応する公開鍵を使って確認する方法です。
- **F3** (major, segment 3): 「当サイトのものか」 frames the check as one of ownership rather than provenance.  
  Proposed fix: ファイルの出所がThe Economic Nodeか確認する
- **F4** (critical, segment 5): 「確かめる」 weakens the explicit claim in “prove” to a check. The source says that the procedure proves both authenticity and lack of modification.  
  Proposed fix: 「変更されていないことを確かめる方法」→「変更されていないことを証明する方法」
- **F5** (critical, segment 7): 「検証が通る一覧」 does not clearly say that the list's signature has passed verification, and 「当サイトのものです」 substitutes ownership for the conclusion that the file came from The Economic Node unchanged.  
  Proposed fix: 署名の検証に成功した一覧にフィンガープリントが載っているファイルは、The Economic Nodeが提供したものであり、変更されていません。
- **F6** (major, segment 12): 「セキュリティレビューを受けた予防措置として」 can read as saying that the precaution itself underwent a security review. The English says the key was replaced as a precaution after the review.  
  Proposed fix: セキュリティレビューの後、予防措置として、2026年12月19日に署名鍵を交換し、すべての研究に新しい鍵で署名し直しました。
- **F7** (critical, segment 12): 「変更されたファイルは見つかっていません」 reads as a statement that no changed file has been found up to the present. “No file was found changed” reports a past finding without extending it to the present.  
  Proposed fix: 変更されたファイルは見つかりませんでした。
- **F8** (major, segment 18): After 「もう一度ダウンロードし」, 「それでも失敗する場合」 can refer to the download failing. The instruction is to contact the project if the newly downloaded copy still fails verification.  
  Proposed fix: このサイトにある該当する研究の資料ページからもう一度ダウンロードし、再ダウンロードしたファイルも検証に失敗する場合は、<a href="/contact/">ご連絡</a>ください。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [5, 12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 12 should state that the older signature verifies against the previous key, not just direct readers to use that key.

- **F9** (major, segment 12): 「以前の鍵で確認します」 tells readers which key to use but does not state the result conveyed by “checks against the previous key”: the older signature verifies against that key.  
  Proposed fix: その日付より前に署名されたコピー（Zenodoに保管されたものなど）は、以前の鍵で署名の検証が通ります。
