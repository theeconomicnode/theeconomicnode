# Translation review: /ja/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `02f167ad7028b7f9f5d4d79f8da751259c78ff18aecfddeebb1b7d05aa206b01`; 8600 tokens in, 2770 out; about $0.02.

## Verdict

Yes. The Japanese translation is faithful enough to publish as a labelled translation. No critical or major discrepancies were found.

## Findings

None.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish how often round amounts occurred from how round they were, and to make clear that the study results—not the prediction itself—went in the opposite direction.

- **F1** (major, segment 6): 「金額の大きなビットコイン」「金額の小さなビットコイン」 can read as bitcoin with a higher or lower monetary value. The comparison is between larger and smaller quantities of bitcoin.  
  Proposed fix: 少額のビットコインよりも、多額のビットコインのほうが頻繁に使われて（移動して）いました。
- **F2** (major, segment 8): 「研究ではなく」 makes the broader statement that this is not research. The English says more specifically that the page is not one of the project's studies.  
  Proposed fix: 私たちの研究の一つではなく、新しい知見も報告していません。
- **F3** (major, segment 18): In the cited title, 「大きなコイン」 can suggest physically larger coins rather than coins containing a larger amount of bitcoin.  
  Proposed fix: Replace only the bracketed translation with 「[ビットコインでは、金額の大きいコインのほうが速く動きますが、その差は縮まりました]」.
- **F4** (major, segment 18): In 「最初にルールを凍結した検定」, 「最初に」 modifies the freezing of the rules. The English identifies the study's first test with frozen rules, not the test whose rules were frozen first.  
  Proposed fix: この研究でルールを凍結した最初の検定では、ビットコインでも同じ傾向が見られると予測しました。
- **F5** (critical, segment 22): 「ドルの切りのよさが上回ります」 sounds like a comparison of how round the amounts are, and 「ビットコインがなお上回ります」 does not say what is more frequent. The finding compares the frequency of dollar-round and bitcoin-round amounts under two different definitions of bitcoin roundness.  
  Proposed fix: 2025年の少額の出力（アウトプット）では、ドルで切りのよい金額のほうが、10,000 sats（sat はビットコインの一億分の一）の整数倍に当たる金額よりも多く見られます。一方、ビットコインで切りのよい金額を、より細かい基準である 1,000 sats の倍数で数えると、ビットコインで切りのよい金額のほうが依然として多く見られます。
- **F6** (major, segment 34): In the cited title, 「大きなコイン」 can suggest physically larger coins rather than coins containing a larger amount of bitcoin.  
  Proposed fix: Replace only the bracketed translation with 「[ビットコインでは、金額の大きいコインのほうが速く動きますが、その差は縮まりました]」.
- **F7** (major, segment 34): 「最初の予測が逆の結果になった」 makes the prediction sound as though it turned into a result. The observed result went in the opposite direction from the prediction.  
  Proposed fix: 最初の予測とは逆の結果が出た研究です。
