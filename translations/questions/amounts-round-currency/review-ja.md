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

## Minimal-diff review, 2026-12-28

Segments [2, 9, 12, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to clarify the comparison in the standalone description, preserve the distinction between what the study suggests and what it does not claim, and correct the analysis offer and study attribution.

- **F11** (major, segment 2): 「近い金額」 does not say what the amounts are close to, and 「100件につき約2.7件多くが」 makes the comparison hard to parse. The finding is about 2.7 more round dollar amounts per 100 than expected from the amounts just above and below the round figures.  
  Proposed fix: 2020年から2026年11月までの10,000ドル未満の金額のうち、きりのよいドル額に当たるものは、そのすぐ上下の金額から見込まれる件数より、100件あたり約2.7件多くありました。
- **F12** (critical, segment 9): 「確立できない」 says the study cannot establish something. The heading says what the study does not establish, without making a claim about what it is capable of establishing.  
  Proposed fix: この研究で確立されていないこと
- **F13** (critical, segment 12): 「ドルで決められていた可能性を示しています」 says the excess points to the possibility that some amounts were set in dollars. The English says the excess suggests that some actually were, while still stopping short of confirmation.  
  Proposed fix: きりのよいドル額が見込みより多いことは、一部の金額が人またはソフトウェアによってドルで決められたことを示唆しています。
- **F14** (critical, segment 12): 「大半の人がドルを使っているとは言えません」 says that conclusion cannot be drawn. The English specifically states that the study does not make that claim.  
  Proposed fix: この研究では、どの金額がドルで決められたかは分かりません。そのため、この研究は、大半の人がドルを使っているとは述べていません。
- **F15** (major, segment 13): 「確かめたいですか」 asks whether the reader wants to check it. The English asks whether the reader wants to have the same question tested, leading into the analysis service.  
  Proposed fix: 別の期間を対象に、あるいはデータを別の切り口から見て、同じ問いを検証する分析をご希望ですか。
- **F16** (major, segment 14): 「公開ブロックチェーンについて」 makes the public Bitcoin blockchain the topic of the analyses. The English identifies it as the source of the data used to answer each question.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。
- **F17** (major, segment 14): 「方法メモ」 reads as a memo rather than the specified methods-note deliverable. The glossary term is 「方法ノート」.  
  Proposed fix: 短い方法ノート、データ、コードを添えてお届けします。
- **F18** (major, segment 16): 「研究…から書いています」 is an unnatural source credit that reads like an ongoing act of writing rather than stating that this answer was written on the basis of the cited study.  
  Proposed fix: この回答は、2026年12月19日付の研究 <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [ビットコインの金額は、50ドルのようなきりのよいドル額と一致するのでしょうか] に基づいて作成しました。
