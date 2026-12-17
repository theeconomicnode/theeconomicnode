# Translation review: /ja/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `89261ed69231ae7e5ebe905bd9695cb46a5efec8f66af75b562c8ec8c0dc255d`; 9331 tokens in, 4108 out; about $0.03.

## Verdict

Only after the fixes below. The translation must retain the cited study’s English title and distinguish filtering transactions by shape from inferring which purposes are possible.

## Findings

- **F1** (major, segment 5): The link text «ビットコイン建てで価格を付ける人はいるのか？» replaces the cited study’s English title. The glossary requires the English title followed by the Japanese translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [ビットコイン建てで価格を付ける人はいるのか？]</a>
- **F2** (major, segment 13): «一つの大きな出力» says the resulting output is large in absolute terms. The English says it is larger than the individual small coins being combined.  
  Proposed fix: 小さなコインを多数持つウォレットは、それらを、元の各コインよりも金額の大きい一つの出力にまとめることができます。
- **F3** (critical, segment 26): «各グループにどのような用途のトランザクションが混在し得るかは絞れます» says that classifying transactions by shape narrows the possible purposes within each group. The English says shape narrows the mix of transactions under consideration, not the set of purposes they could serve.  
  Proposed fix: 形で分類すると、まとめて分析するトランザクションの範囲は絞れます。ただし、トランザクションの目的は特定できません。

## Could not verify

- The table’s data rows and the Python script body were not included in the supplied segments, so those portions could not be checked.
