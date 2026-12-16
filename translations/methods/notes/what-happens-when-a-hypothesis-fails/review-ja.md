# Translation review: /ja/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `855d2882f713f0f53ac57726b08d447dc50f6a5a4c05737fddfc751e98fece97`; 7003 tokens in, 5001 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish the scope of the original question from what was expected, preserve the all-eight-bands qualifier, and clarify what the 2020–22 turnover comparison and the no-rerun disclosure refer to.

## Findings

- **F1** (major, segment 11): 「問いが想定したより」 makes the result sound narrower than what the question assumed or anticipated. The English says it is narrower than the scope of the question itself.  
  Proposed fix: <b>確認（より限定的）：</b>成り立ちますが、問いが対象とした範囲よりも限定された形でしか成り立ちません。
- **F2** (critical, segment 17): 「八つの区分を比べると、金額の大きい区分ほど回転率は高く」 can be read as an overall trend across the bands. The English explicitly says the increase held in every one of the eight bands.  
  Proposed fix: 金額別の八つの区分すべてについて、コインの金額が大きいほど回転率が高く、最小の区分では年に約1.1回、最大の区分では年に約45回でした。
- **F3** (critical, segment 23): 「2020–22 年の 100+ BTC のコイン」 can attach the years to the coins rather than to the turnover measurement. Also, 「最も大きいコイン」 can be read as only the coin or coins at the absolute maximum, rather than the coins at the extreme upper end of the size distribution.  
  Proposed fix: コインの金額についての研究では、100 BTC以上のコインについて2020–22年を対象に回転率を求めたところ、とりわけ金額の大きいコインを除いても、回転率の低下は最大で47.2%にとどまりました。事前に定めた基準は50%でした。
- **F4** (major, segment 24): 「これは再実行ではありません」 leaves it unclear whether 「これ」 refers to the correction file or to the publication procedure just described. The English specifically says the correction file is not a rerun.  
  Proposed fix: 元の出力結果は変更せずに公開し、その横に、誤りを説明する別の訂正ファイルを置いています。この訂正ファイルは、分析を再実行して得たものではありません。

## Could not verify

- Segment 17: The excerpt does not establish whether the increase was measured within each band or at each step from one band to the next. The fix retains the explicit coverage of all eight bands without resolving that ambiguity.
