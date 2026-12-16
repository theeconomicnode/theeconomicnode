# Translation review: /ja/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `84d3314979cdcf24c72e502219bfa9779d0153a4ddcb8ab832e8cceab310ca8a`; 6921 tokens in, 5875 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish a trend across coin-size bands from a trend within each band, preserve the dependence of the rounding result on its definition, and make clear that a failed prediction is not a faulty test or an erroneous result.

## Findings

- **F1** (critical, segment 17): 「金額別の八つの区分すべてで、コインの金額が大きいほど回転率は高く」 reads as a claim that turnover rose within each band. The smallest-to-largest comparison in English points to a trend across the eight bands. 「大きさとともに下がりました」 also leaves less clear that age fell as coin amount increased.  
  Proposed fix: 金額別の八つの区分を比べると、金額の大きい区分ほど回転率は高く、最小の区分では年に約1.1回、最大の区分では年に約45回でした。また、コインが使われた時点での年齢は、金額が大きいほど低くなりました。
- **F2** (critical, segment 20): The translation omits the explicit qualification “The answer depends on what ‘round in bitcoin’ means.” It also renders “still leads” as 「今も」, committing to a historical comparison that the two threshold comparisons do not establish.  
  Proposed fix: 答えは、「ビットコインで切りのいい金額」をどう定義するかによって変わります。ビットコインで切りのいい金額を10,000 satsの整数倍とすると、2025年の小口の出力（アウトプット）では、ドルで切りのいい金額のほうが多く見られます。一方、ビットコイン側をより細かい1,000 satsの整数倍で判定すると、なおビットコインで切りのいい金額のほうが多く見られます。
- **F3** (critical, segment 21): In the quoted finding, 「今もビットコインが上回る」 again makes “still” explicitly temporal. The finding qualifies the result by the finer rounding measure, without explicitly establishing a prior lead.  
  Proposed fix: 「ビットコイン側の基準をより細かくすると、なおビットコインで切りのいい金額のほうが多く見られます」
- **F4** (critical, segment 23): 「コインの回転」 drops the distinction between turnover as a rate and turnover activity in general. The reduction of at most 47.2% applies to the turnover rate, translated as 「回転率」 in segment 17.  
  Proposed fix: コインの金額についての研究では、最も大きいコインを除いた場合、2020–22年の100+ BTCのコインの回転率は最大で47.2%低下しました。事前に示した判定基準は50%でした。
- **F5** (major, segment 25): 「検定が外れた後に、どれかが通るまで」 leaves unclear whether the test malfunctioned and what must pass. The prohibition is on searching other slices of the data for a result that meets the decision rule after the original test did not support the prediction.  
  Proposed fix: 検定で予測が支持されなかった後に、判定基準を満たす結果が出るまで、別の年やコインの金額帯、データの部分集合を次々に調べることはしません。
- **F6** (major, segment 28): 「成功だけを報告する文献」 can read as a single publication, whereas “a literature” refers to the research record as a whole. The point is that selective reporting distorts how often ideas appear to be right across that record.  
  Proposed fix: 研究文献に成功例しか載らなければ、そこで検証される考えが正しい頻度は実際よりも高く見えます。
- **F7** (major, segment 28): 「外れた結果」「それが検定した予測」「すでに外れた検定」 blur the roles of the prediction, the test and the result. The claim is about publishing results that did not support a prediction, or supported it only in a narrower form, alongside the predictions that were tested. It is not about publishing erroneous results or avoiding tests that malfunctioned.  
  Proposed fix: 予測を支持しなかった結果や、予測がより限定的な形で成り立った結果を、検定の対象となった予測とともに公開すれば、読者は各知見が実際にどれほど強い証拠に支えられているかを判断できます。そうすることで、すでに予測を支持しない結果が出た検定をほかの人が繰り返すのを防ぎ、後の研究が同じ問いを改めて検討する際にも、これまでの結果がありのまま記録に残ります。

## Could not verify

- Segment 17: “in every one of eight size bands” could also be read as asserting a trend within each band. The endpoints support the across-band reading used in the fix, but the supplied material does not establish whether an additional within-band claim was intended.
