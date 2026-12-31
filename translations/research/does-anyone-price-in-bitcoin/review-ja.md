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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The Japanese needs to distinguish differences between measurement thresholds from changes over time, make the frequency comparisons explicit, and preserve which outputs and days each result covers.

- **F14** (major, segment 2): In the standalone description, 「二回目のスキャンの出力」 is unexplained and can be mistaken for Bitcoin transaction outputs. It means the results produced by the second scan.  
  Proposed fix: ビットコインに記録された少額の金額は、ドルで切りがいいのでしょうか、それともビットコインで切りがいいのでしょうか。2026年12月9日までのブロックを対象に、二回目の集計結果を開く前に固定した予測を検証しました。
- **F15** (critical, segment 8): 「より細かい刻みでは少なくなりました」 reads as a decline in the number of round-dollar amounts. The English says that at the finer step, round-dollar amounts were less common than round-bitcoin amounts, still in 2025.  
  Proposed fix: <b>2025 年には、ビットコインのある刻み幅では、ドルで切りのいい金額のほうがビットコインで切りのいい金額より多く見られましたが、より細かい刻み幅では、その関係が逆でした。</b>
- **F16** (major, segment 11): 「粗いビットコインの刻みを上回りました」「細かいビットコインの刻みはドルを上回りました」 compare a frequency to a step size and a step size to a currency. Both comparisons are between frequencies of qualifying amounts.  
  Proposed fix: 2025 年の少額の金額（100 ドル未満）では、ドルで切りのいい金額がよく見られました。その割合は、ビットコインの大きいほうの刻み幅の整数倍に当たる金額の割合より高く、小さいほうの刻み幅の整数倍に当たる金額の割合より低いものでした。
- **F17** (major, segment 13): 「ドルがビットコインを上回りました」「ドルはそれを上回りませんでした」 leave the metric unstated on the dollar side. The finding compares shares of small amounts that were round, not the currencies themselves.  
  Proposed fix: 2025 年の少額の金額では、ドルで切りのいい金額の割合は、ビットコインの大きいほうの刻み幅の整数倍に当たる金額の割合を上回りました。小さいほうの刻み幅では、ビットコインで切りのいい金額は 5.6% で、ドルで切りのいい金額の割合はそれを上回りませんでした。
- **F18** (major, segment 14): 「粗いビットコインの刻みよりも」「細かい刻みよりも多くはありませんでした」 make step sizes the comparators rather than counts of amounts that were round at those steps.  
  Proposed fix: 2025 年の少額の金額（100 ドル未満）では、ドルで切りのいい金額は、ビットコインの大きいほうの刻み幅の整数倍に当たる金額より多く見られましたが、小さいほうの刻み幅の整数倍に当たる金額より多くはありませんでした。
- **F19** (major, segment 15): 「ビットコインの主な切りのいい単位よりも」 compares round-dollar amounts with the units themselves, not with amounts that are round in those units.  
  Proposed fix: 手がかりであって、証明ではありません。2025 年の少額の金額では、ドルで切りのいい金額のほうが、ビットコインの主な切りのいい単位の整数倍に当たる金額より多く見られました。
- **F20** (critical, segment 21): 「今も」 adds a claim of persistence over time. Here, “still” means that the bitcoin count is higher when the finer step is used, not that a previous lead has persisted to the present.  
  Proposed fix: 細かい刻み（0.00001 ビットコイン）では、ビットコインで切りのいい金額のほうが、ドルで切りのいい金額より多いからです。
- **F21** (major, segment 25): After describing the lines as shares, 「価格が 100,000 ドルなら、それぞれ約 10 ドルと 1 ドルに当たります」 leaves unclear what is priced at $100,000 and what converts to about $10 and $1. The dollar equivalents refer to the two step sizes, not the shares.  
  Proposed fix: <b>グラフの見方：</b>オレンジの実線と破線は、それぞれ 0.0001 ビットコインと 0.00001 ビットコインの整数倍に当たる金額の割合を示します。ビットコインの価格が 100,000 ドルなら、この二つの刻み幅はそれぞれ約 10 ドルと約 1 ドルに当たります。
- **F22** (major, segment 31): 「粗いビットコインの刻みで切りがよかった」 does not make the larger-step criterion clear in a standalone chart label. It can sound like approximate rounding rather than counting multiples of the larger step.  
  Proposed fix: 大口の金額のうち、ビットコインの大きいほうの刻み幅の整数倍に当たるものは 10.9%、ドルで切りがよかったものは 0.4% でした
- **F23** (major, segment 83): 「A2 は区分で評価します」「A2 はそこに入りません」 do not clearly distinguish the class assigned to A2 from the protocol outcome. The latter can be read as saying only that A2 is not listed in the table, rather than that it does not determine the outcome.  
  Proposed fix: その他（T2、T3、T5、T6、A1）はそれぞれ独自のルールで合否が決まり、A2 には結果に応じた区分を割り当てます。プロトコルの結果表では、T2、T3、T5 に基づいて最終判定を決めます。A2 はその判定には使いません。
- **F24** (major, segment 137): 「偶然の背景」 and 「sats に対する一様な偶然の補正」 obscure what is subtracted and what is assumed to be uniform. Uniformity is an assumption used to estimate chance matches, not a description of how the same correction is applied.  
  Proposed fix: また、ドルの数値は偶然に一致すると見込まれる分を差し引いた値ですが、ビットコインの数値は未補正です。プロトコルでは、sats で測った金額について、一様分布を仮定して偶然の一致分を差し引く補正を定めています（10,000 sats 刻みの割合から 0.01%、1,000 sats 刻みの割合から 0.1% を差し引きます）。最後の文は「ドル側だけで偶然の一致分を差し引くと、両方とも未補正の場合や両方とも補正した場合より、ドルの優位を示しにくくなります。」とします。
- **F25** (major, segment 141): 「見出しの数値」 points to numbers literally printed in the headline, which is a question with no numbers. “Headline numbers” means the study’s main reported figures.  
  Proposed fix: 主な数値は、<b>シンプルなトランザクション</b>（出力が一つか二つで、統合ではないもの）を対象に集計しています。
- **F26** (major, segment 180): 「平穏日の交差年」 is an opaque label: it does not tell a Japanese reader that this is the year when the ordering of the two shares reversed.  
  Proposed fix: 平穏日だけで集計したときに、ドルとビットコインで切りのいい金額の割合の順位が逆転した年（私たちの実装。A2 の別方式であり、修正の文面どおりではありません。一日の価格の変動幅が約 3% 以内）
- **F27** (major, segment 181): 「すべての日、平穏日、非常に穏やかな日のいずれでも 2025 年」 can be read as a result for each individual day. The variant reports the same crossover year in three separate sets of days.  
  Proposed fix: 修正の文面どおりには実行していません。私たちの別方式での判定は区分 C1 です。全日を対象にした場合も、平穏日だけの場合も、非常に穏やかな日だけの場合も、逆転年は 2025 年でした。
- **F28** (major, segment 187): 「ビットコインの大きいほうの刻みより」 compares the number of round-dollar amounts to the size of a bitcoin step. The chart title needs to compare two sets of amounts.  
  Proposed fix: 2025 年の少額の金額では、ドルで切りのいい金額のほうが、ビットコインの大きいほうの刻み幅の整数倍に当たる金額より多く見られました
- **F29** (major, segment 253): 「暦の上の区間であり、特定されたスパムではない」 describes the interval as not being spam rather than explaining the exclusion rule: the check dropped a calendar window, not records identified as spam.  
  Proposed fix: （暦で区切った期間を除外したもので、スパムを特定して除外したわけではありません）
- **F30** (critical, segment 257): 「それを超える出力」 can be read as outputs whose individual amounts exceed a cutoff. The cap is on the number of outputs; only the excess above that count is assumed non-round and omitted from the denominator.  
  Proposed fix: 2022–26 年のシンプルなトランザクションの小口出力の件数には、2022 年の水準（年 60.0 百万件、2026 年は 343 日分で按分）を上限として設けます。上限件数を超えた分の出力は、すべて切りのいい金額ではないと仮定し、分母から除きます。これにより直近の期間の分母が小さくなるため、その期間の割合は上がります
- **F31** (critical, segment 266): 「トランザクションの形状と規模で分け」 makes both categories sound like transaction attributes. The comparisons are grouped by transaction shape and by the size of the recorded output amount, not by the size of the transaction.  
  Proposed fix: トランザクションの形状と、出力に記録された金額の大きさで分け
- **F32** (critical, segment 266): 「すべての日でも平穏日でも」 can imply the finding held on every individual day. The sentence also lets that scope carry over to the 1,000-sat comparison, although the calm-day check was run only at the coarse step.  
  Proposed fix: シンプルなトランザクションの小口出力について、2025 年と 2026 年の集計済み期間のそれぞれで全日をまとめて集計すると、ドルで切りのいい金額の割合（偶然による分を差し引いた値）は、10,000 sats の整数倍に当たる金額の割合を上回りましたが、1,000 sats の整数倍に当たる金額の割合は上回りませんでした。平穏日だけのチェックは大きいほうの刻み幅についてのみ行い、どちらの期間でもドルの割合が上回りました。
- **F33** (critical, segment 269): 「シンプルなトランザクション（出力が一つか二つのもの）の 100 ドル未満」 can attach the $100 cutoff to the total transaction amount. It applies to each recorded output amount in those transactions.  
  Proposed fix: ここで対象とするのは、シンプルなトランザクション（出力が一つか二つのもの）に含まれる、金額が 100 ドル未満の出力です。
- **F34** (major, segment 297): 「10,000 sats（0.0001 BTC）のちょうど整数倍である出力」 makes an output itself a numerical multiple. The chart counts outputs based on their recorded amounts.  
  Proposed fix: <b>グラフの見方：</b>オレンジの実線は、金額が 10,000 sats（0.0001 BTC）の整数倍に当たる出力を数えています。オレンジの破線は、金額が 1,000 sats の整数倍に当たる出力も数えます。
- **F35** (critical, segment 297): 「ここでは分けられません」 follows the statement that the hypothesis cannot be tested, but leaves out what cannot be separated. The distinct limitation is that inscription outputs cannot be separated from other outputs here.  
  Proposed fix: このデータでは、インスクリプション出力をほかの出力と区別できません。
- **F36** (major, segment 297): 「目盛りは小さい数値を引き伸ばし」 can suggest that the plotted values themselves were inflated. The scale gives the range of small values more space without changing the values.  
  Proposed fix: 三本の線がすべて見えるように、小さい値の範囲を軸上で広く取っています。
- **F37** (major, segment 298): 「粗いビットコインの刻みで切りがよかった」 does not make the larger-step criterion clear in this repeated standalone chart title.  
  Proposed fix: <b>大口の金額のうち、ビットコインの大きいほうの刻み幅の整数倍に当たるものは 10.9%、ドルで切りがよかったものは 0.4% でした</b>

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The label should make clear that the current study provides context for the linked study, not the other way around.

- **F38** (major, segment 67): 「背景を与える先」 is an unnatural label in Japanese and leaves the relationship between the two studies unclear. “Gives context to” means that the current study helps readers understand the background to the linked study.  
  Proposed fix: <b>この研究は、次の研究の背景を理解するのに役立ちます：</b>
