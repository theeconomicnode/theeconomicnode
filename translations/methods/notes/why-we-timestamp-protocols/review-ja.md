# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `6e7b170b9f9f9ff3bc1b28bdf7761157bbc66d177bad51d8ee4196bbd492aac2`; 8485 tokens in, 4418 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes what the late timestamp proves, makes the second study’s title assert a stronger relationship, and blurs the distinction between exploratory results and results from the confirming run.

## Findings

- **F1** (critical, segment 33): 「確認データに基づく結果」 means results based on the confirming data, not results from the confirming run. Because the project reused previously explored data, this wording can make the amendment deadline apply to exploratory results as well.  
  Proposed fix: 訂正が必要な場合は、確認のための実行で得られた結果を調べる前に、日付を記した新たな修正を作成し、その修正自体にタイムスタンプを付けます。
- **F2** (critical, segment 35): 「確認データに基づく結果を一つも調べていない」 can be read as saying that no results based on those data had been examined. The English says only that no results from the confirming run had been examined.  
  Proposed fix: この作成とタイムスタンプの付与も、確認のための実行で得られた結果を一つも調べていない段階で行いました。
- **F3** (major, segment 36): 「その結果が合格すべきだった検定」 can imply that the result ought to have passed but did not. The English identifies the tests the published result would be checked against without saying whether it passed.  
  Proposed fix: 公開された結果を、その結果の合否を判定するために事前に定めた検定と照らし合わせたり
- **F4** (critical, segment 39): 「少額のビットコインのコインほどよく使われる」 says that the smaller the coin, the more often it is spent. The English title compares small coins with others without asserting a size-by-size trend.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins are spent more often</a> [ビットコインでは、少額のコインのほうが頻繁に使われる]
- **F5** (critical, segment 39): 「その後の日付の時点で存在していた」 places the protocol’s existence at the later date. The proof establishes only that the protocol already existed by that date.  
  Proposed fix: その証明が示すのは、プロトコルが遅くともその後の日付までに存在していたことだけです。

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not included, so their text and order could not be checked.
