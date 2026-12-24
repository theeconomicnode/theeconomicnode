# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `58e87a957dfaa0995cf7355f11b70ca25bd1dab888cbf55616eb4f7eeb583f4e`; 20087 tokens in, 9640 out; about $0.14.

Segments reviewed this round: [2, 5, 20, 23, 24, 25, 38, 40, 61, 79, 87, 90, 104, 137, 182, 188, 243, 244, 266, 277, 291, 297, 305, 308] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish overlapping classifications from exclusive categories, pooled results from day-by-day results, and comparisons between periods from trends within them. Several chart texts also need clearer wording for readers who encounter them on their own.

## Findings

- **F1** (major, segment 23): In this standalone chart text, 「ビットコインで細かい刻み」 does not give readers a clear counting rule, and 「年ごとの割合の初期・最近それぞれの平均」 obscures that the chart averages annual shares separately for two groups of years.  
  Proposed fix: ビットコインの少額のコインのうち、金額が 0.00001 ビットコインの整数倍だったものの割合を年別に示します。初期の年と最近の年については、それぞれ年別の割合の平均も示します。
- **F2** (major, segment 38): 「区分の選び方」 suggests a procedure for choosing categories. The disclosure is about the actual group selected in the code, not a classification procedure.  
  Proposed fix: コードで使う集計対象は実行前に決めましたが、その選択は文書化された修正には記載されていません（<a href="#calm-day">平穏日のチェック</a>を参照）。
- **F3** (critical, segment 79): 「ドルで切りがよいか、ビットコインで切りがよいかに分類します」 reads as a split into two mutually exclusive groups. The study applies separate criteria, and an output can meet both.  
  Proposed fix: ブロック 0 から 979,414 までのすべてを調べ、価格データのある日に記録された 1,000 sats 以上の出力について、ドルで切りがよいかどうかと、ビットコインで切りがよいかどうかを、それぞれ判定します。
- **F4** (critical, segment 87): 「2015–19 年から 2022–26 年にかけて低下し」 can be read as a decline unfolding over the intervening years. The finding compares the shares for two periods; it does not establish the path between them.  
  Proposed fix: 1,000 sats の整数倍に当たる金額の割合は、2015–19 年より 2022–26 年のほうが低くなりました。2015 年 7 月から 9 月までを除外しても（暦で区切った期間であり、スパムの出力を特定して除いたわけではありません）、比較を 2016 年から始めても、この低下は見られました。
- **F5** (major, segment 137): 「偶然の背景」「ドルの背景」 and 「一様な偶然の補正」 obscure what is subtracted. The first two refer to the share expected by chance, and the last refers to an adjustment based on a uniform-chance assumption, not a correction applied at random.  
  Proposed fix: また、ドルの割合からは偶然一致すると見込まれる分を差し引いていますが、ビットコインの割合は未補正です。プロトコルで定めた、偶然の一致を一様と仮定する sats の補正（10,000 sats で 0.01%、1,000 sats で 0.1% を差し引く）を行っても、どの結果も逆転しません。ただし、2026 年に 1,000 sats の整数倍に当たる金額の割合がドルで切りのいい金額の割合を上回った幅は、0.03 パーセントポイントまで縮まります。この差に実質的な意味があるとはみなしません。ドルの割合からだけ偶然一致すると見込まれる分を差し引くと、両方とも未補正の場合や両方とも補正した場合より、ドルの優位が示されにくくなります。
- **F6** (major, segment 182): 「減少は成り立っています」 leaves it unclear that the observed decline still holds. 「粗い基準などの追加の計算」 also blurs the distinction between a counting criterion and the additional calculations using it.  
  Proposed fix: 1,000 sats の結果は見出しに添えて示し、低下という結果は変わりません。／ このページで追加した、粗い刻みでの集計やその他の計算は、記述的または探索的なものであり、結果の区分を決めるものではありません。
- **F7** (major, segment 188): 「粗いビットコインの刻み」 can sound as though 「粗い」 describes bitcoin itself. As a standalone chart label, it does not let a reader identify what the dollar-round coins are being compared with.  
  Proposed fix: ビットコインの少額のコイン 100 個当たり、ドルで切りのいい金額のものは、0.0001 ビットコインの整数倍の金額のものより何個多かったか（年別）
- **F8** (critical, segment 244): 「主としてシンプルなトランザクションを使い」 can mean that the primary sample consisted mostly, but not entirely, of simple transactions. The English identifies simple transactions as the primary group and the group excluding consolidations as a separate secondary sample.  
  Proposed fix: 私たちのコードでは、シンプルなトランザクションを主たる集計対象とし、統合を除くすべての形状をまとめたものを二次的な集計対象としました。
- **F9** (critical, segment 266): 「すべての日でも平穏日でも」 can be read as a lead on every individual day. The finding concerns two pooled analyses: one using all days and one restricted to calm days.  
  Proposed fix: シンプルなトランザクションの小口出力では、2025 年と 2026 年の観測済み期間に、ドルで切りのいい金額の割合（偶然による分を差し引いた値）が、10,000 sats の整数倍に当たる金額の割合を上回りました。これは、全日を対象とした集計でも、平穏日に限った集計でも同じです。ただし、全日を対象とした集計では 1,000 sats の整数倍に当たる金額の割合は上回らず、平穏日のチェックは粗い刻みに限りました。
- **F10** (major, segment 277): In a standalone title, 「最も変動の大きい日に 1.2%」 can be read as the result for the single most volatile day. The 1.2% refers to a group of days.  
  Proposed fix: 小口の金額のうちドルで切りがよかったものの割合は、価格の動きが小さい平穏日では 5.5%、値動きが最も大きかった日のグループでは 1.2% でした
- **F11** (major, segment 291): 「数えられなくなることと合いますが、このチェックでは、活動の構成の違いと区別できません」 makes missed amounts sound like an observed fact and leaves the first of the two competing explanations implicit. The chart is consistent with missed detection, but does not distinguish it from a different mix of activity.  
  Proposed fix: これは、価格が大きく動く日にドルで切りのいい金額の一部を拾いにくくなるという説明と整合的です。ただし、オレンジの棒も少し伸びており、このチェックでは、金額の拾いにくさと活動の内訳の違いを区別できません。
- **F12** (major, segment 297): 「2023 年のビットコイン側」 is an unexplained label in a reusable caption, and 「ここでは分けられません」 does not tell readers what the data cannot separate.  
  Proposed fix: 2023 年のビットコインで切りのいい出力の集計は、<dfn>インスクリプション</dfn>出力（ビットコインに書き込まれた画像などのデータを載せた少額のコイン）の影響を受けた可能性がありますが、このデータでは検証できない仮説です。このデータでは、インスクリプション出力をほかの出力と区別できません。
- **F13** (critical, segment 308): 「最後の 2024–25 年の動き」 can read as movement within a two-year period. The English refers to the final year-to-year step, from 2024 to 2025, in the gap between the shares.  
  Proposed fix: 十年間で見ると、差の算術的な変化の大半は、ビットコインで切りのいい金額の割合が低下したことによります。ただし、最後の 2024 年から 2025 年にかけての差の変化には、両方の割合の動きが関わりました。

## Could not verify

- The excerpts do not establish where terms such as Lightning, coin, and transaction output first appear on the full page, so page-wide first-use glosses could not be verified.
- The heading at #calm-day was not identified separately in the supplied material, so an exact match between the link text and its target heading could not be verified.
