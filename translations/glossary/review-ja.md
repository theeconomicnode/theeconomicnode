# Translation review: /ja/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c423b760f233c3d6087c99cec679e232ded6ba1feca550a634db90ee32c19cda`; 24269 tokens in, 8543 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to make clear that existing versions are not overwritten, remove ambiguity from several calculations, and distinguish weaker confirmatory evidence and statistical ruling-out from changes to the result or effect itself.

## Findings

- **F1** (major, segment 6): 「その場で書き換えられることはありません」 can mean that wording is not changed on the spot. The English says the existing version is never overwritten, not that changes are delayed.  
  Proposed fix: 既存のバージョンに記載された指標の文言は書き換えません。定義を変更した場合は、<a href="/methods/measures/">指標レジストリ</a>に日付つきの新しいバージョンとして記録します。
- **F2** (major, segment 101): The nested construction 「数を、そのサイズ帯が保有した未使用コインの日次の平均個数を年ごとに出し」 obscures the denominator. 「日次の平均個数」 can also suggest an average calculated within each day, rather than an annual average of daily counts.  
  Proposed fix: そのサイズ帯に属する未使用コインの個数を日ごとに数え、年ごとに日平均を求めます。使い切られたコインの年あたりの個数を、対象となるすべての年の日平均をさらに平均した値で割ります。
- **F3** (major, segment 120): 「マイニングのリセット」 reads as a restart of mining itself. The title refers to the mining difficulty adjustment, and 「それを利用している兆候」 should refer to acting on the incentive, not merely using the adjustment.  
  Proposed fix: [ビットコインのマイニング難易度の再調整には、マイナーがそれを自らに有利に利用する誘因があります。マイナーが実際にそうしたことを示す兆候はありません]
- **F4** (critical, segment 131): 「結果の確からしさはより弱くなります」 frames the limitation as reduced certainty that the result is correct. In the context of a frozen protocol, the English says the result carries less weight as confirmation when the data has already been explored.  
  Proposed fix: データをすでに探索していた場合は、その旨を研究に明記します。その場合、確認の証拠としての結果の重みは小さくなります。
- **F5** (major, segment 133): 「マイニングのリセット」 suggests a restart of mining, and 「それを利用している」 does not clearly refer to acting on the incentive created by the difficulty adjustment.  
  Proposed fix: [ビットコインのマイニング難易度の再調整には、マイナーがそれを自らに有利に利用する誘因があります。マイナーが実際にそうしたことを示す兆候はありません]
- **F6** (major, segment 142): 「その前の五日間を通る直線の値」 does not say that the line is drawn through the preceding days’ values or that it is evaluated on the last day. Both are needed to identify the quantity being subtracted, as the accompanying formula shows.  
  Proposed fix: 最後の 144 ブロックにかかった時間の自然対数から、直前の五日間の値に当てはめた直線を最終日まで延ばしたときの値を引きます。さらに、偶然による変動を点検するため、期間の中ほどの一日について同じ方法で求めた差を引きます。
- **F7** (major, segment 148): 「マイニングのリセット」 suggests a restart of mining, and 「それを利用している」 does not clearly refer to acting on the incentive created by the difficulty adjustment.  
  Proposed fix: [ビットコインのマイニング難易度の再調整には、マイナーがそれを自らに有利に利用する誘因があります。マイナーが実際にそうしたことを示す兆候はありません]
- **F8** (major, segment 162): 「マイニングのリセット」 suggests a restart of mining, and 「それを利用している」 does not clearly refer to acting on the incentive created by the difficulty adjustment.  
  Proposed fix: [ビットコインのマイニング難易度の再調整には、マイナーがそれを自らに有利に利用する誘因があります。マイナーが実際にそうしたことを示す兆候はありません]
- **F9** (major, segment 214): 「基準額から 3–5% 離れた位置にある割合」 leaves unclear what is counted in that band. It is the share of coins whose values fall there, and half of that share serves as the estimate of what chance would produce.  
  Proposed fix: 金額が基準額から 3–5% 離れているコインの割合を求め、その半分を、偶然で該当すると見込まれる割合として差し引きます。
- **F10** (major, segment 263): 「効果を『排除できる』」 can be read as removing the effect itself. The English describes an inference from the interval: an effect large enough to reach the threshold can be ruled out.  
  Proposed fix: 結果の区間全体がこの基準を下回るとき、その結果から、基準に達する大きさの効果がある可能性を「除外できる」といいます。
- **F11** (major, segment 267): 「マイニングのリセット」 suggests a restart of mining, and 「それを利用している」 does not clearly refer to acting on the incentive created by the difficulty adjustment.  
  Proposed fix: [ビットコインのマイニング難易度の再調整には、マイナーがそれを自らに有利に利用する誘因があります。マイナーが実際にそうしたことを示す兆候はありません]
- **F12** (major, segment 289): After 「その四半期中に使われた sats」, the denominator 「それらのコインに含まれる sats」 can be read as referring only to the coins spent. The denominator is the sats in all coins present at the start of the quarter.  
  Proposed fix: 三か月ごとの四半期について、4 ×（期初に存在し、その四半期中に使われたコインの sats の合計）÷（期初に存在したすべてのコインの sats の合計）です。複数年の値は、対象期間内の各四半期の値の平均です。値が 0.4 なら、そのペースでは、期初のコインに含まれるビットコインの 40% が一年間で使われる計算になります。
- **F13** (major, segment 298): The result label 「基準に達する効果を排除」 can suggest that an effect was removed, rather than that the result rules out a possibility. The threshold belongs in the label’s definition.  
  Proposed fix: 「支持」「未解決」「可能性を除外」<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F14** (major, segment 299): The link label repeats 「基準に達する効果を排除」, which can suggest removal of an effect rather than ruling out its possibility. It should match the corrected entry title.  
  Proposed fix: 「支持」「未解決」「可能性を除外」へのリンク
- **F15** (major, segment 303): 「基準に達する効果を排除」 names the result as if the effect itself were removed. The range lying wholly below the threshold rules out the possibility of an effect of that size.  
  Proposed fix: 支持：結果が、実行前に書き留めた規則を満たしました。未解決：範囲が広すぎるか、基準をまたいだため、データからは判断できませんでした。可能性を除外：範囲全体が、意味を持つ最小の効果を下回りました。

## Could not verify

- Whether the rendered page uses the separately supplied Japanese accessibility labels; the inline HTML retains the English aria-label values.
