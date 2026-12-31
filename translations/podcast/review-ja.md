# Translation review: /ja/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f2aae282280acf6cfb425c4286b722ee386cfdedd077194283ef274995e2bf07`; 16320 tokens in, 5220 out; about $0.04.

## Verdict

Only after the fixes below. The episode links preserve the English study titles but omit the Japanese titles required by the glossary, leaving Japanese readers without the finding or question each title conveys. The RSS link also omits the source’s explicit statement about app compatibility.

## Findings

- **F1** (major, segment 10): 「ポッドキャストアプリ用のRSSフィード」 omits “any.” It says what the feed is for, but does not tell readers they can use it with any podcast app.  
  Proposed fix: <a href="/podcast/feed.xml">どのポッドキャストアプリでも使えるRSSフィード</a>
- **F2** (major, segment 12): “On Bitcoin, small coins carry far more fees than value” is left in English without the required bracketed Japanese title. The Japanese title needs to convey the comparison between shares of fees and value, and gloss コイン on first use.  
  Proposed fix: <a class="pt" href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [ビットコインでは、少額のコイン（ビットコインの個々のまとまり）が手数料全体に占める割合は、金額全体に占める割合を大きく上回りました]</a>
- **F3** (major, segment 13): “Do bigger Bitcoin coins have locks with more keys?” is left in English without the required bracketed Japanese title, so Japanese readers do not get the question about coin value and the number of keys.  
  Proposed fix: <a class="pt" href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [ビットコインでは、金額の大きいコインは、鍵の数がより多いロックで保護されていますか？]</a>
- **F4** (major, segment 14): “After an hour, was bitcoin spent more often than usual?” is left in English without the required bracketed Japanese title. The Japanese title needs to convey frequency and gloss “spent” on first use as movement, not necessarily payment.  
  Proposed fix: <a class="pt" href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual? [一時間後にビットコインが使われる頻度は、通常より高かったですか？（ここで「使われる」とは、取引記録上で移動することで、支払いとは限りません。）]</a>
- **F5** (major, segment 15): “Do Bitcoin amounts match round dollar figures, like $50?” is left in English without the required bracketed Japanese title, so the question and its $50 example are not conveyed in Japanese.  
  Proposed fix: <a class="pt" href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50? [ビットコインの金額は、米ドルに換算すると、50ドルのようなきりのよい金額と一致しますか？]</a>
- **F6** (major, segment 16): “Bitcoin’s miners could slow it down together. Did they?” is left in English without the required bracketed Japanese title. The Japanese title needs to distinguish what the miners could have done together from the question of whether they did it.  
  Proposed fix: <a class="pt" href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [ビットコインでは、マイナーが協力すれば、取引記録が追加されるペースを落とすことが可能でした。実際に協力してペースを落としたのでしょうか？]</a>
- **F7** (major, segment 17): “Bitcoin sometimes ran slow. Did its fees go up when it did?” is left in English without the required bracketed Japanese title, so the question about fees during slower periods is not conveyed in Japanese.  
  Proposed fix: <a class="pt" href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [ビットコインでは、取引記録が追加されるペースが遅いときがありました。そのとき、手数料は上がったのでしょうか？]</a>
- **F8** (major, segment 18): “In 2014–25, big coins were spent more, but less so lately” is left in English without the required bracketed Japanese title. Neither the finding for 2014–25 nor the narrowing of the gap later in that period is conveyed in Japanese.  
  Proposed fix: <a class="pt" href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25年、ビットコインでは、金額の大きいコインのほうが頻繁に使われましたが、期間の終わりごろにはその差が縮まりました]</a>
- **F9** (major, segment 19): “Is bitcoin spent more or less than it used to be?” is left in English without the required bracketed Japanese title, so the comparison with earlier spending frequency is not conveyed in Japanese.  
  Proposed fix: <a class="pt" href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [ビットコインが使われる頻度は、以前より高くなりましたか、それとも低くなりましたか？]</a>
- **F10** (major, segment 20): “Is anything priced in bitcoin, or is it all dollars?” is left in English without the required bracketed Japanese title. The Japanese title needs to make clear that the question is about how prices are set, not what people pay with.  
  Proposed fix: <a class="pt" href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars? [ビットコインを基準に価格が決まっているものはありますか？ それとも、すべて米ドルを基準に価格が決まっていますか？]</a>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 12 needs to make clear that the comparison is with the amount of bitcoin in very low-value coins, and segment 16 needs a Japanese title alongside the English.

- **F11** (major, segment 12): 「小さなコインが持つ価値」 can suggest physically small coins and their worth, rather than the amount of bitcoin they contain. Use the glossary’s 「少額のコイン」 and make the comparison explicit. The link to the study should also retain its exact English title before the bracketed translation.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [ビットコインで新しい署名方式を使うと、その費用はごく少額のコインに含まれるビットコインの金額を上回るのでしょうか？]</a>
- **F12** (major, segment 16): “Do Bitcoin amounts match round dollar figures, like $50?” is left entirely in English. Keep the original title, but add a Japanese translation that makes clear that 50 is an example of a round US-dollar amount.  
  Proposed fix: <a class="pt" href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50? [ビットコインの金額は、米ドルに換算すると、50ドルのようなきりのよい金額と一致しますか？]</a>

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Japanese title is visible beside the link, but the linked title itself is still English-only.

- **F13** (major, segment 12): The Japanese title, “［一つのアドレスが二度ビットコインを受け取るとき、ドルでの価値は一致するのか？］”, appears after the closing </a> tag. The link therefore has an English-only title when read on its own.  
  Proposed fix: <a class="pt" href="/research/repeated-bitcoin-amounts-keep-their-dollar-value-more-often/">An address gets bitcoin twice: do the dollar values match? [ビットコインが同じ受取先（アドレス）に二度届いた場合、それぞれのドル換算額は一致しますか？]</a>
