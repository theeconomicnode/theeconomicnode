# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `d090551ce12fc670cedf526820300f73b6a95ddef59341651e0df2b5a14e1bec`; 8510 tokens in, 3329 out; about $0.03.

## Verdict

Only after the fixes below. The translation should preserve the role of the tests as criteria the result was meant to pass and identify the exact date to which the late timestamp attests.

## Findings

- **F1** (major, segment 36): 「その結果の合否を判定するために事前に定めた検定」 describes tests chosen to assess pass or fail, but does not convey that these were the tests the published result was meant to pass.  
  Proposed fix: 公開された結果を、その結果が通過すべきものとして事前に定められた検定と照らし合わせたりすることがまだできません。
- **F2** (critical, segment 39): 「その後の日付までに」 can mean an unspecified later date or a date after the timestamp was made. “By that later date” refers specifically to the date of the Bitcoin timestamp made after the run.  
  Proposed fix: その証明が示すのは、実行後に付けられたビットコイン上のタイムスタンプの日付までに、プロトコルが存在していたことだけです。

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their text and order could not be checked.
