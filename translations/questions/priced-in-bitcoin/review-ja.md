# Translation review: /ja/questions/priced-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b8ed5edfc8b96e59a07f75d89e1d83d07be4e390dc2d1ff374513cedd2c3ff4a`; 12020 tokens in, 3661 out; about $0.03.

## Verdict

Only after the fixes below. Restore the complete English description before approving its comparison, and correct the Japanese wording that changes what was measured or what the study can establish.

## Findings

- **F1** (critical, segment 2): The English ends at “round fig,” but the Japanese gives a specific comparison with 「大きなビットコイン刻みのきりのよい額」. Segment 8 makes that completion plausible, but it does not establish what the standalone description says or whether it ends with a qualification.  
  Proposed fix: Restore the full English description first. If it gives the large-step comparison with no further qualification, use: 「ブロックチェーンの記録からは、価格がどの通貨で設定されているかは分かりません。弱い手がかりにすぎませんが、2025年の100米ドル未満の金額では、米ドルで表すときりのよい金額のほうが、ビットコインで表すと大きな刻み幅の整数倍になる金額よりも多く見られました。」
- **F2** (major, segment 6): 「使われる」 lacks the required first-use gloss. A reader could take it to mean making a purchase rather than moving bitcoin on the blockchain, which need not involve a payment.  
  Proposed fix: 「コインは、まだ使われていない、ひとまとまりのビットコインです。ここで『使われる』とは、ブロックチェーン上で移動することを指し、必ずしも支払いを意味しません。」
- **F3** (critical, segment 8): 「小さな刻みでは見られませんでした」 can mean that no round amounts were observed at small bitcoin steps. The English says that round dollar amounts were not more common than round amounts at small bitcoin steps.  
  Proposed fix: 「2025年の100米ドル未満の金額では、米ドルで表すときりのよい金額のほうが、ビットコインの大きな刻み幅の整数倍に当たる金額より多く見られました。ただし、ビットコインの刻み幅が小さい場合は、米ドルで表すときりのよい金額のほうが多いという結果にはなりませんでした。」
- **F4** (critical, segment 8): 「きれいな比較ではありません」 makes the limitation a vague comment on the comparison. “Not a clean count” specifies that the two tests were built differently, so their results were not counted on the same basis.  
  Proposed fix: 「二つのテストは仕組みが異なるため、同じ条件で数えた結果ではありません。」
- **F5** (critical, segment 12): 「誰がどの通貨で値段を決めたか」 adds the identity of the price setter to what the study cannot determine. The English limitation is about which currency was used to set a price, not who set it.  
  Proposed fix: 「金額のきりのよさが示すのは、記録された金額のパターンであって、価格を決めるのに使われた通貨ではありません。」
- **F6** (major, segment 13): 「[和訳]」 is a placeholder, not the required Japanese translation of the cited study title. Japanese readers are left without the translated title.  
  Proposed fix: この回答は、2026年12月10日付の研究 <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [ビットコイン建てで値段がついているものはありますか。それとも、すべてドル建てですか。] をもとに作成しました。

## Could not verify

- Segment 2: the exact comparison and any qualification after “round fig” because the remainder of the English description was not supplied.
- Segment 13: whether the cited study already has an approved Japanese title. If it does, use that title in brackets.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Japanese needs to state the small-step comparison unambiguously, retain the limitation about what was counted, and make the standalone description clear to readers unfamiliar with pricing terminology.

- **F7** (major, segment 2): In the standalone description, 「何が何建てで値付けされているか」 relies on the pricing shorthand 「何建て」 instead of naming what the blockchain cannot identify: the currency used to set a price. The second sentence also leaves implicit that the amounts supplying the hint are blockchain records.  
  Proposed fix: ビットコインのブロックチェーンの記録からは、どの通貨で値段がつけられているかは分かりません。2025年に記録された金額のうち、米ドル換算で100ドル未満のものから得られるのは、弱い手がかりだけです。
- **F8** (critical, segment 8): 「小さな刻みでは多くありませんでした」 can read as saying that round amounts were uncommon with small steps. The English says that round dollar amounts did not outnumber round amounts in small bitcoin steps, not that either was uncommon.  
  Proposed fix: 2025年の100ドル未満の金額では、ドルで見てきりのよい金額は、ビットコインで大きな刻み幅を使ったときにきりのよい金額より多く見られましたが、ビットコインで小さな刻み幅を使ったときにきりのよい金額より多くはありませんでした。
- **F9** (critical, segment 8): 「これはきれいな比較ではありません」 turns a specific limitation about the counts into a vague caveat about the comparison. The English says the counts are not directly comparable because the tests are built differently.  
  Proposed fix: 二つのテストは設計が異なるため、得られた件数をそのまま比べることはできません。
- **F10** (major, segment 13): 「確かめたいですか？」 asks whether readers want to check for themselves. In the commissioning offer, “Want this tested?” asks whether they would like the question tested for them.  
  Proposed fix: この問いについて、別の期間やデータの別の切り口での検証をご希望ですか？
- **F11** (major, segment 14): 「公開ブロックチェーンについて」 makes the blockchain the subject of every analysis. The English identifies the public Bitcoin blockchain as the data source for the analyses.  
  Proposed fix: ビットコインの公開ブロックチェーンのデータを使い、一つの問いに絞った分析を行っています。
- **F12** (major, segment 14): 「方法メモ」 makes the deliverable sound like an informal memo and replaces the fixed publication label 「方法ノート」.  
  Proposed fix: 「フォーカス分析」では、一つの問いを、明示した一つの方法で分析し、短い方法ノート、データ、コードを添えてお届けします。
- **F13** (major, segment 16): 「研究 … から書いています」 is not an idiomatic attribution and does not clearly state that the page is based on the cited study.  
  Proposed fix: このページは、2026年12月10日付の研究 <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [ビットコイン建ての価格はあるのでしょうか、それともすべてドル建てなのでしょうか] に基づいています。
