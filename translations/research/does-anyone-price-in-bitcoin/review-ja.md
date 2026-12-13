# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `ea37fd87b13a4f6c7aed92d0703fe3c35abf66eb8acc2b72877c5555cab6cc96`; 40603 tokens in, 9521 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between a failed prediction and an unconfirmed one, identify the correct denominator in the prior-work comparison, and avoid overstating what the calm-day data establish about missing dates.

## Findings

- **F1** (major, segment 11): 「出力」 is the first use of the technical term on the page. It omits the glossary’s required first-use form, which distinguishes Bitcoin transaction outputs from amounts sent or payments.  
  Proposed fix: 1,000 sats の整数倍である出力（アウトプット）の割合は、年ごとの値を平均すると、2015–19 年は 21.5%、2022–26 年は 6.7% でした。
- **F2** (major, segment 18): 「その日の価格で切りのいいドル額の 1% 以内にある出力」 leaves it unclear what the day’s price is applied to. The English applies it to the output amount before comparing that amount with a round dollar figure.  
  Proposed fix: 青の線は、その日の価格でドルに換算した出力の金額が、切りのいいドル額から 1% 以内に収まるものを数え、偶然その範囲に入ると見込まれる件数を差し引いたものです。
- **F3** (critical, segment 115): 「追加する予定です」 states a plan, whereas “it will be added” makes a commitment to add the still-missing effect-size statement.  
  Proposed fix: この研究ではその説明はまだ書かれておらず、後の版で追加します。
- **F4** (critical, segment 118): 「ドルの優位が確認されない」 can mean that the finer test was inconclusive. The English says the prediction did not hold at the finer level; this is part of the rule for assigning the outcome label.  
  Proposed fix: プロトコルの結果表では、主要な比較でドルが逆転して上回るという予測と、割合が低下するという予測は成り立つ一方、より細かいビットコインの基準ではドルが上回るという予測が成り立たなかった場合に、このラベルを付けます。
- **F5** (critical, segment 193): 「これらの欠けた日は…影響しません」 makes the missing dates the subject of the no-effect claim. The English points to the 2014 result: bitcoin was ahead by about 28 points, so that year cannot determine the crossover year. It does not separately establish the effect of the missing dates.  
  Proposed fix: 2014 年はビットコインが約 28 パーセントポイント上回っているため、この年の結果がドルの優位が持続し始めた年の判定を左右することはありません
- **F6** (critical, segment 265): 「実際の取引量の約 75%」 can be read as 75% of all observed on-chain volume. “The real volume” refers to the subset tied to economically meaningful transactions.  
  Proposed fix: オンチェーンの取引量の約 90% は経済的に意味のあるトランザクションに結びついておらず、経済的に意味のあるトランザクションに結びつく取引量の約 75% は取引所や同様の仲介業者に関連していることを見いだしました。
- **F7** (major, segment 265): 「一定のドル額を引き出した」 can read as a withdrawal of US dollars. The example concerns a bitcoin output from an exchange withdrawal whose amount was set in dollars.  
  Proposed fix: ドルで切りのいい小口の金額は、価格ではなく、ドル額を指定して取引所からビットコインを出金した結果かもしれません。
- **F8** (major, segment 297): 「修正のチェック」 can mean a check of the amendment itself. “An amendment check” is a check conducted under the amendment, one of the sources to which the page’s numbers are traceable.  
  Proposed fix: このページのすべての数値は、凍結した検定、修正に基づくチェック、または探索的と明示した計算のいずれかに結び付いています。
- **F9** (major, segment 329): The old labels “small outputs” and “large outputs” are left only in English, so a Japanese reader cannot see the distinction the revision log is documenting: the old labels named outputs, while the new labels describe amounts sent.  
  Proposed fix: &quot;小口出力&quot;と&quot;大口出力&quot;を、それぞれ&quot;送られた少額&quot;と&quot;送られた多額&quot;に改め、

## Could not verify

- Segment 127 says dollars “first lead in 2025” while also saying they led in 2020–22 on calm days. The translation reads “first” as the start of the lasting lead, consistent with the rule stated in segments 64 and 241.
- Segment 191 does not establish whether “or above” refers to separately tested coarser increments. The supplied results report the 10,000-sat and 1,000-sat comparisons.
