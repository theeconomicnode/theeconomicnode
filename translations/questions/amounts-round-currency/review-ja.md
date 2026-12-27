# Translation review: /ja/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e566d7150334dd8f6b3e59b6b5221370a1b211c2540f1cbde8cce9b5b5bd0f6d`; 11940 tokens in, 4206 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes a key limitation, blurs the comparison behind the finding, and leaves the standalone description without its Bitcoin subject or currency comparison. The complete English description is needed to finalize segment 2.

## Findings

- **F1** (major, segment 2): 「10,000ドル未満の金額」 does not identify what was measured. Read on its own, the description does not tell readers that these are Bitcoin amounts.  
  Proposed fix: 2020年から2026年11月までの10,000ドル未満のビットコインの金額のうち、きりのよいドル額は、近い金額から見込まれるよりも100件につき約2.7件多く見られました。
- **F2** (critical, segment 2): The translation ends at 「きりのよいドル額でした」 and omits the substantially smaller excess introduced by “Far less for eu”. Segment 8 supports a euro comparison, but the end of the description is missing from the supplied English.  
  Proposed fix: Restore the comparison after checking the complete English. For the euro comparison supported by segment 8, use 「ユーロでは、この差ははるかに小さいものでした。」
- **F3** (major, segment 6): In 「約十分ごとに加えられるビットコインのトランザクションのまとまり」, the timing can be read as applying to individual transactions rather than to blocks.  
  Proposed fix: ブロックは、ビットコインのトランザクションをひとまとめにしたもので、約十分ごとに追加されます。
- **F4** (major, segment 6): 「使われるのを待っている」 lacks the required first-use gloss for “spent”. A reader may take it to mean that the bitcoin is waiting to be used for a purchase, rather than that this separate piece has not yet been moved.  
  Proposed fix: コインは、まだ使われていない、ひとまとまりのビットコインです。ここで「使われる」とは、ビットコインの記録上で移動することで、必ずしも支払いを意味しません。
- **F5** (critical, segment 8): 「その上下の金額」 omits “just” and can refer to amounts above and below generally. The 2.7 extra cases per 100 are measured against amounts immediately above and below the round figures.  
  Proposed fix: 2020年から2026年11月までの10,000ドル未満のビットコインの金額のうち、50ドルのようなきりのよいドル額は、そのすぐ上と下の金額から見込まれるよりも、100件につき約2.7件多く見られました。
- **F6** (major, segment 9): 「確立できていないこと」 reads as what has not been established to date, rather than marking what does not follow from this study.  
  Proposed fix: この研究からは言えないこと
- **F7** (critical, segment 12): 「きりのよいドル額が多いこと」 describes round dollar amounts as numerous, not more numerous than expected. The excess is what supports the inference.  
  Proposed fix: きりのよいドル額が見込みよりも多かったことは、一部の金額がドルで決められていた可能性を示しています。
- **F8** (critical, segment 12): 「どちらかは研究では分からない」 refers back to the person-versus-software distinction. “Which ones” refers to which individual amounts were set in dollars.  
  Proposed fix: どの金額がドルで決められていたかは、この研究では分からないため
- **F9** (critical, segment 12): 「多くの人がドルを使っているとは言えません」 changes “most people” to “many people” and recasts what the study does not claim as what cannot be said.  
  Proposed fix: 大半の人がドルを使っているとは述べていません。
- **F10** (major, segment 13): 「[和訳]」 is a placeholder, not the required Japanese translation of the cited study title.  
  Proposed fix: この回答は、2026年12月19日の研究 <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [ビットコインの金額は、50ドルのようなきりのよいドル額と一致しますか。] に基づいています。

## Could not verify

- The complete currency comparison in segment 2: the supplied English ends at “Far less for eu”. Segment 8 supplies context but does not establish the intended ending of the standalone description.
