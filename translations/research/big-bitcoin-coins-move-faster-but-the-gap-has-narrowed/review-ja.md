# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `20683eb573458f16e9d4e670136a74a418010d8c2b48218d1d762a7b09132c95`; 56826 tokens in, 14122 out; about $0.25.

## Verdict

Only after the fixes below. The Japanese sometimes changes what was measured, how the comparison was made, or what the evidence supports. The titles and chart text also need to distinguish more clearly between how often bitcoin moved and how much bitcoin moved.

## Findings

- **F1** (critical, segment 1): 「多く使われた」 can mean that a larger amount was used. The finding is about frequency, and 「大きなコイン」 does not tell a standalone reader that size means the amount of bitcoin in a coin.  
  Proposed fix: 2014–25年、ビットコインでは高額のコインが少額のコインより頻繁に使われましたが、最近はその差が縮まりました
- **F2** (major, segment 2): In the standalone description, 「コインの大きさ」 and 「大きなコイン」 leave a new reader to infer that a coin is a separate piece of bitcoin and that size means the amount it contains.  
  Proposed fix: ビットコインの個別のひとまとまりである「コイン」は、その金額から動く頻度を予測できるでしょうか。2014–2025 年には、高額のコインは少額のコインよりはるかに頻繁に動きましたが、その頻度の比は約 54 倍から 2023–25 年には 6.5 倍に縮まりました。
- **F3** (critical, segment 4): 「大きなコインほど多く使われました」 can describe the amount used rather than the frequency. It also omits Bitcoin from the heading and turns a comparison of big and small coins into a claim about the progression across sizes.  
  Proposed fix: 2014–25年、ビットコインでは高額のコインが少額のコインより頻繁に使われましたが、最近はその差が縮まりました
- **F4** (major, segment 7): 「大きな紙幣」 can mean physically larger notes. The analogy is specifically with higher-denomination notes.  
  Proposed fix: そこで、ビットコインの公開記録を調べ、高額紙幣がよく貯蓄として保管されるように、高額のコインも動かずにいるのかを問いました。
- **F5** (major, segment 23): 「コインの大きさは…おつりも含みます」 can be read as saying that an individual coin's amount includes the change. The English includes change among the amounts that a transaction can create as separate coins.  
  Proposed fix: コインの金額は、そのコインを作るトランザクションで決まります。送り手自身のウォレットに戻るおつりも、その金額のコインとして作られます。
- **F6** (major, segment 26): 「データから推定」 omits that the gap is obtained by fitting a line. That distinction matters because the fitted gap and the direct comparison of the two end groups give different results for 2020–22.  
  Proposed fix: 「八つのコインの大きさ区分のデータから推定し」を「八つのコインの大きさ区分すべてのデータに直線を当てはめて推定し」に置き換えます。
- **F7** (major, segment 29): 「データから推定」 does not identify the plotted result as the fitted gap, as distinct from the directly observed ratio between the two end groups.  
  Proposed fix: 「八つのコインの大きさ区分のデータから推定し」を「八つのコインの大きさ区分すべてのデータに直線を当てはめて推定し」に置き換えます。
- **F8** (critical, segment 32): 「2023–25 年の差が小さい」 describes the gap as small. The English says that both measures showed it was smaller than before, not that it was small in absolute terms.  
  Proposed fix: 2020–22 年については二通りの数え方が食い違いますが、どちらの数え方でも、2023–25 年にはそれ以前より差が小さくなったことがわかります。<a href="#gap-two-ways">二通りで測った差</a>をご覧ください。
- **F9** (major, segment 35): 「推定した頻度の比」 does not say that the ratio comes from a fit, and 「何倍使われたか」 can refer to the amount used rather than to frequency.  
  Proposed fix: 直線の当てはめで推定した頻度の比：最も高額なコインは最も少額のコインの何倍の頻度で使われたか（同じ量のビットコインで比較）
- **F10** (critical, segment 38): 「最上位だけでなく全体で縮まりました」 can claim that the gap narrowed throughout the full set of sizes. The English says that the rates moved closer together and that the change was not confined to the top.  
  Proposed fix: 2022 年より後、コインの金額区分ごとの使用頻度は互いに近づきました。変化は最も高額な区分に限られませんでした。2014–19 年と 2023–25 年を比べると、三つの変化が見られます。
- **F11** (major, segment 57): 「2026 年の 12月8日までは 2023–25 年と整合しています」 compares dates without identifying what is consistent. The sentence should make clear that it is the usage frequency for this coin group that agrees with the earlier period.  
  Proposed fix: 100 ビットコイン以上のコインが使われた頻度は、2026年12月8日までのデータを通年に換算すると、2023–25 年の頻度と整合しています。1 年に満たないデータだけでは、この傾向が続いたことは示せません。
- **F12** (major, segment 74): 「コインの回転が上がった」 leaves the reader question dependent on the study's definition of turnover, and 「動きやすくなった」 says fees made movement easier rather than that fee conditions allowed it.  
  Proposed fix: 2022 年より後に、ビットコインで最も少額のコインがより頻繁に使われたのは、手数料の条件がその移動を可能にしたからでしょうか。それとも、そうしたコインの作られ方によるのでしょうか？
- **F13** (critical, segment 103): 「2026年12月8日までは取っておいた」 reads as though December 8 was the date until which data were kept aside. It is the cutoff of the data that were held out.  
  Proposed fix: P009c（2014–19 年、2020–22 年、2023–25 年の各期間。2026年12月8日までのデータは検定まで別に取っておいた）：
- **F14** (major, segment 105): 「scan-2 の出力」 leaves an unexplained label and risks confusing the scan's results with Bitcoin transaction outputs. This is the material that was not opened before P09 was frozen.  
  Proposed fix: P09 は、2 回目の全体スキャンの結果を開く前に凍結しました。
- **F15** (critical, segment 107): 「区間全体について同時に成り立つことを保証するものではありません」 replaces the specific qualification about joint 95% coverage with a vague statement about guarantees.  
  Proposed fix: 多重検定の補正は行っていません。95% という水準は各区間に個別に当てはまるもので、すべての区間を合わせた同時被覆についての水準ではありません。
- **F16** (major, segment 127): 「ビットコイン上の大きさ」 can mean a size on the Bitcoin network. The comparison is specifically about the amount of bitcoin in a new coin corresponding to the same dollar amount.  
  Proposed fix: 変わるのは、同じドル額に対して新しく作られるコインに含まれるビットコインの量です。
- **F17** (critical, segment 136): 「b1–b8 のどの日にもコインの数が負になってはいけません」 does not clearly apply the stop rule to each size band separately. A non-negative combined count would not satisfy the rule if one band had a negative count.  
  Proposed fix: また、b1–b8 のどのサイズ帯でも、どの日もコインの数が負になってはいけません。
- **F18** (major, segment 142): 「それぞれがどれだけ使われるか」 can mean how much each individual coin is used. The heading is about usage frequency by coin size.  
  Proposed fix: 測り方：ビットコインのコインの金額と、金額別に見た使用頻度
- **F19** (major, segment 148): 「コイン加重」 does not tell the reader whether each coin counts equally or is weighted by the amount of bitcoin it contains. The distinction matters because this study also reports a value-weighted age measure.  
  Proposed fix: 年あたりの価値回転率と、使われたときの平均年齢（日数、各コインを同じ重みで集計）。サイズ帯と期間ごとに：
- **F20** (major, segment 149): 「すべてのコインの合計」 makes each cell sound like a sum or count of coins. The point is that each reported statistic uses all coins of that size, not a sample.  
  Proposed fix: 各セルの値は、標本ではなく、そのサイズ帯のすべてのコインを対象に集計したものです。
- **F21** (critical, segment 170): 「各グループで年に何回使われたか」 drops the subject of the rate. In a standalone subtitle readers can take it as a count of coin-use events, rather than a rate for the bitcoin in each group.  
  Proposed fix: ビットコインのコインを少額から高額まで八つのグループに分け、各グループに含まれるビットコインが年に何回使われたかを示します。
- **F22** (critical, segment 205): 「最小の帯と最大の帯の推定値から比を求めます」 leaves open whether to divide the fitted log values themselves. The tested statistic is a ratio of turnover rates, not of their logarithms.  
  Proposed fix: 検定した統計量は、直線の当てはめから求めた回転率の比です。帯番号 1 から 8 までの八つの帯の回転率の自然対数に直線を当てはめ、その直線から求めた最大サイズ帯の回転率を、最小サイズ帯の回転率で割ります。
- **F23** (major, segment 232): 「同じ日末の格子で作り直した」 is opaque about what the post-run check harmonized. It recalculated the stock bounds at the same end-of-day observation points used in the denominator.  
  Proposed fix: 分母と同じく各日の日末時点にそろえてストックの上下限を計算し直したところ、低下幅が最も大きくなる場合でも最大 47.2% で（判定は変わりません）、もう一方の限界値からは、なお有限の限界は得られません。
- **F24** (critical, segment 239): 「b1–b8 のどの日にも」 does not clearly say that the negative-count test applies to each band individually, rather than to the combined count across the bands.  
  Proposed fix: T0：再構成したストックが、ブロック 979,414 の時点で発行量の 99.9% から 100% の間にあり、b1–b8 のどのサイズ帯でも、どの日もコインの数が負でないこと。条件を満たさなければ停止。結果：合格（99.9996%）。
- **F25** (critical, segment 273): 「2014–2025 年を通じて、大きなコインほど頻繁に使われました」 can be read as a monotonic pattern throughout the period, including in every year. The English here reports the relationship for the years pooled together.  
  Proposed fix: 2014–2025 年をひとまとめにして比べると、金額の大きいコインほど頻繁に使われました。
- **F26** (major, segment 292): 「コイン選択とおつりの既定設定」 can refer to coin selection in general and default settings only for change. The proposed mechanism concerns the wallet's defaults for both.  
  Proposed fix: 「ウォレットのコイン選択とおつりの既定設定」を「ウォレットでのコイン選択とおつりの扱いに関する既定設定」に置き換えます。
- **F27** (major, segment 302): 「最も大きなコインの使用」 does not distinguish the amount of bitcoin moved from the use or number of the coins themselves. The table is identifying the spending component that would change.  
  Proposed fix: 最も高額なコインから使われたビットコインの量
- **F28** (major, segment 305): 「最も小さなコインの使用」 does not identify the spending component as an amount of bitcoin, rather than use in general or a coin count.  
  Proposed fix: 最も少額のコインから使われたビットコインの量
- **F29** (major, segment 306): 「コイン選択とおつりの既定設定」 does not clearly apply the default settings to both coin selection and change handling.  
  Proposed fix: ウォレットでのコイン選択とおつりの扱いに関する既定設定
- **F30** (critical, segment 316): 「限度を設けます」 says the study sets a limit, as though imposing a rule. The study instead derives a bound from the data on how much excluding the largest coins could lower the 2020–22 peak level.  
  Proposed fix: また、特に高額なコインを除いた場合に、2020–22 年の回転率のピーク水準がどこまで下がり得るかについて、データから上限を求めています。
- **F31** (critical, segment 319): 「年齢が高いとは言えなくなっていました」 turns the direction of a single estimate into a claim that the evidence no longer allows a conclusion. The English reports what the estimate showed and qualifies it as a single estimate.  
  Proposed fix: 2023–25 年に最も単純な一入力の送金に限ると、使われた時点で少額のコインのほうが古いという関係は見られなくなりました（単一の推定値、0.78）。
- **F32** (major, segment 342): 「各セルは、ある年の一つのコインの大きさです」 sounds as though the cell's value is the size of one coin. The cell represents one size group in one year, and its shade encodes the usage rate.  
  Proposed fix: <b>読み方：</b>各セルは、ある年に、ある金額区分のコインが使われた頻度を示します。
- **F33** (major, segment 359): 「使われた量の半分超は、特に大きなコインからでした」 does not explicitly name the measured quantity in the standalone title and can be read as a share of coins rather than of bitcoin moved.  
  Proposed fix: 2020–22 年、高額のビットコインのコインから使われたビットコインの半分超は、特に高額なコインに由来しました
- **F34** (major, segment 360): 「使われた総量」「使われた量」 leave the numerator and denominator implicit. Paired with 「コインの動きを集計」, the standalone subtitle can be read as counting coin movements rather than measuring an amount of bitcoin.  
  Proposed fix: 高額のコインから使われたビットコインの総量に占める、特に高額なコインから使われたビットコインの割合です。集計の対象は人ではなく、ビットコインのコインの動きです。
- **F35** (major, segment 361): 「使われた総量」 and 「コインの動きを集計」 do not clearly distinguish a share of bitcoin moved from a share of coin movements in the standalone alt text.  
  Proposed fix: 三本の棒は、高額のコインから使われたビットコインの総量のうち、特に高額なコインから使われたビットコインの割合を期間別に示します。2020–22 年は半分を超え、ほかの二つの期間はそれよりずっと低い割合でした。人ではなく、ビットコインのコインの動きを集計しています。
- **F36** (major, segment 366): 「使われた総量」 and 「コインの動きを集計」 leave the measured quantity ambiguous in this copy of the standalone alt text as well.  
  Proposed fix: 三本の棒は、高額のコインから使われたビットコインの総量のうち、特に高額なコインから使われたビットコインの割合を期間別に示します。2020–22 年は半分を超え、ほかの二つの期間はそれよりずっと低い割合でした。人ではなく、ビットコインのコインの動きを集計しています。
- **F37** (major, segment 374): 「使われた分のうち、…から出た割合」 does not tell a table reader whether the share is of bitcoin moved or of coins counted.  
  Proposed fix: 100+ BTC のコインから使われたビットコインの総量に占める、10,000+ BTC のコインから使われたビットコインの割合
- **F38** (major, segment 385): 「線は 2023–25 年に近づきます」 can read as the lines approaching the date. The finding is that the lines came closer to one another in that period.  
  Proposed fix: 2023–25 年には、線同士の間隔が狭まりました。
- **F39** (major, segment 394): 「最大と最小の差」 does not say that the endpoints are the highest- and lowest-value coin groups. It could be read as comparing the highest and lowest observed rates, which is a different comparison.  
  Proposed fix: 最も高額なコインと最も少額なコインの使用頻度の比（八つの金額区分すべてのデータから推定）：54 倍、38 倍、6.5 倍の順です。
- **F40** (major, segment 395): 「線は 2023–25 年に近づきます」 leaves it unclear what the lines approach. They converged toward one another during the period.  
  Proposed fix: 2023–25 年には、線同士の間隔が狭まりました。
- **F41** (critical, segment 425): 「ビットコインの歴史全体にわたる」 explicitly claims coverage of the whole history. The study's coin-size results cover specified periods, not every year since Bitcoin began.  
  Proposed fix: 私たちの研究は、ビットコインのこれまでの推移を、コインの金額別に見たものです。
- **F42** (critical, segment 426): 「送られた金額におつりを加えたもので決まり」 states that one coin's size is the payment amount plus the change. A transferred amount and a returned change amount determine the sizes of separate coins.  
  Proposed fix: コインは紙幣ではありません。コインの大きさは、送られた金額や、おつりとして戻された金額に応じて決まります。また、コインが動いたのは、持ち主が自分のウォレット間で移しただけの場合もあります。
- **F43** (critical, segment 429): 「限度を設けます」 recasts an empirical bound as a limit the authors choose to impose. This changes what the study claims to contribute.  
  Proposed fix: また、特に高額なコインを除いた場合に、2020–22 年の回転率のピーク水準がどこまで下がり得るかについて、データから上限を求めています。
- **F44** (critical, segment 470): 「確認結果に取って代わるものでもありません」 says the file does not displace a confirmation result. It does not clearly preserve the disclosure that the correction is not itself a new confirmatory result replacing the original output.  
  Proposed fix: 期間の検定の機械可読な出力に対する訂正記録（data/p009c_correction.json）：別ファイルであり、検定の再実行ではなく、元の出力に代わる新たな確認結果でもありません。

## Could not verify

- The rendered charts, including whether the descriptions of dot emphasis, shading, and placement match what is visible.
- Exact Japanese titles or headings on linked pages not supplied here, and whether “outputs” in segment 450 is a literal directory name or a display label.
- Whether the ≤ 1.25 criterion in segment 235 defines the result as exceptional or as no longer exceptional. The English parenthetical does not say which, and the Japanese preserves that ambiguity.
