# Translation review: /ja/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `7b41549ced2a2c46e72c31964fd273a84f54fc5830b07e719c9f3ee619500a59`; 7536 tokens in, 4438 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish a result-type label from a result, preserve the explanation of how transactions spend outputs, and state more precisely what the data and the structural classification cannot identify.

## Findings

- **F1** (major, segment 7): 「結果の種類も持たず」 reads as another way of saying the note has no results. The English makes a separate point: the note is not assigned a result-type label.  
  Proposed fix: <b>方法ノート：方法論の説明であり、実証的な知見ではありません。</b>私たちの仕事の進め方を説明するものです。結果は報告せず、結果の種類を示すラベルも付かず、研究としても数えません。
- **F2** (major, segment 9): 「以前の出力（その入力）を使い」 says the transaction uses earlier outputs, without making clear that it spends them. This distinction matters in an explanation of transaction mechanics.  
  Proposed fix: ビットコインのトランザクションは、過去の出力を入力として消費し、新しい出力を作ります。
- **F3** (major, segment 17): 「パターンの組み合わせは一定ではありません」 suggests that which patterns occur together changes. Here, “the mix” refers to how common the different patterns are relative to one another.  
  Proposed fix: これらのパターンの構成比は一定ではありません。
- **F4** (critical, segment 26): 「どのような用途のトランザクションが混在し得るかは絞れます」 says that shape can rule out some possible uses, and 「個々のトランザクションの目的までは」 limits the caveat to individual transactions. The English says only that shape narrows the mix and does not identify purpose.  
  Proposed fix: 形による分類で混在の幅は狭まりますが、形から目的を特定することはできません。
- **F5** (critical, segment 29): 「データではそれを切り分けられない」 leaves it unclear whether 「それ」 refers to change outputs or to the shifts in the two shares. The English states that the data cannot separate change from the other outputs.  
  Proposed fix: そしてデータからはお釣りの出力を他の出力と区別できないことを明記しています。

## Could not verify

- Whether the description in segment 2 is displayed on the page before segment 5, which determines where the glossary’s first-use form 出力（アウトプット） belongs.
- The table’s data rows and the script body, neither of which was supplied.
