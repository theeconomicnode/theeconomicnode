# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `cad3a033a39e29b37682f0c1d5db65ac08f5d882d14789ee8947cc635ec88e67`; 35920 tokens in, 13831 out; about $0.11.

## Verdict

Only after the fixes below. The Japanese changes some of the study’s comparisons and thresholds, and several chart explanations make it sound as though coin sizes or coin counts changed when the measure is turnover. The title, methods, and related-research link also need the specific corrections listed below.

## Findings

- **F1** (major, segment 1): 「大口のコイン」 drops Bitcoin from the title, leaving the subject unclear when the title is displayed on its own.  
  Proposed fix: ビットコインでは、金額の大きいコインほど速く動くが、その差は縮まった
- **F2** (critical, segment 2): 「コインの大きさ」 omits Bitcoin, and 「回転が速かった」 drops the magnitude qualifier “far.”  
  Proposed fix: ビットコインのコインは、金額の大きさから動く頻度を予測できるのでしょうか。2014–2025 年には、金額の大きいコインの回転は小さいコインよりはるかに速かったものの、その差は約 54 倍から 2023–25 年には 6.5 倍に縮まりました。
- **F3** (major, segment 4): 「大口のビットコインのコイン」 is a machine-like construction that obscures what is large: the amount in each coin.  
  Proposed fix: ビットコインでは、金額の大きいコインほど速く動くが、その差は縮まった
- **F4** (critical, segment 17): 「作られ使われたすべてのコイン」 can mean only coins that were both created and spent. The reconstruction requires separate tallies of creations and spendings, including creations that have not been spent.  
  Proposed fix: コインが帯を移ることはないので、最初のブロック以降に作られたコインと使われたコインをそれぞれ集計すれば、各帯に毎日どれだけのビットコインがあったかがわかります。
- **F5** (critical, segment 18): 「平均的な一日に持っていたビットコイン」 can be read as holdings on a representative day rather than the average of daily holdings, which is the denominator.  
  Proposed fix: ある大きさの帯から一年間に使われたビットコインの量を、その帯の日ごとの保有量の平均で割ったものです。
- **F6** (major, segment 19): 「八つの帯が大きさの順に並び」 reads as a statement about how the size bands were arranged, not the finding that their turnover ranked in size order.  
  Proposed fix: 期間全体で見ると、八つの帯は金額が大きいほど回転が高く、最も大きい帯の回転は最も小さい帯の約 39 倍でした。
- **F7** (critical, segment 21): 「コイン一つの送金」 can mean a send that delivers one coin. The subset is defined by using one coin as the input, not by what the recipient gets.  
  Proposed fix: 2023–25 年には、入力にコインを一つだけ使う最も単純な送金に限ると、小口のコインは使われたときにもはや古いほうではありませんでした。
- **F8** (major, segment 48): 「ある年の一つのコインの大きさ」 reads as the size of an individual coin. Each cell corresponds to a size band for one year.  
  Proposed fix: <b>読み方：</b>各セルは、ある年の一つの大きさの帯を表します。行を横に読むとその年の帯どうしを比べられ、列を縦に読むと同じ帯の年ごとの変化がわかります。
- **F9** (critical, segment 52): 「最も高い期間と最も低い期間の差」 does not identify what is highest and lowest. The 6–11 figure is the ratio of the largest period-level size gap to the smallest, not an additional largest-to-smallest coin comparison.  
  Proposed fix: 特定の月がこれらの数字に与える影響を考慮しても、大きさによる差を表す倍率は、最も高い期間で最も低い期間の約 6～11 倍です。
- **F10** (critical, segment 53): 「2022 年以降」 includes 2022, whereas “after 2022” excludes it. The distinction matters because 2022 is in the earlier period.  
  Proposed fix: 2022 年の後に、大きさによる差は縮まった
- **F11** (critical, segment 73): 「その大きさが大きく変化した」 says that coin size changed; a spread between dots means that turnover changed within a fixed size band. 「大きさどうしが…近くに集まっています」 likewise needs to identify what converged.  
  Proposed fix: <b>読み方：</b>各行は一つの大きさの帯を表し、各点はある期間にその帯のコインが使われた頻度を示します。同じ行の点どうしが離れているほど、その帯の回転が期間によって大きく変わったことを意味します。目盛りは倍率で進みます：1、3、10、30、100。2023–25 年（濃い点）には、帯ごとの回転が以前よりずっと近づいています。
- **F12** (critical, segment 75): 「五分の一から三分の一になりました」 can describe a rise from one fifth to one third rather than a range across bands. 「どれだけ頻繁か」 also drops the comparison with smaller coins from the main finding.  
  Proposed fix: 0.01 から 1 BTC の各帯で、2023–25 年にコインが使われた頻度は、2014–19 年の五分の一～三分の一の範囲でした。〔結び〕2014–2025 年には大きいコインほど頻繁に使われましたが、小さいコインの何倍の頻度で使われるかは大きく変わったため、大きさによる差はこの仕組みの固定的な特徴ではありません。
- **F13** (major, segment 79): 「支出のうち…ものの割合」 can be read as a share of spending events, and 「平均年齢」 does not clearly identify which coins are averaged.  
  Proposed fix: 100 BTC 以上のコインから使われたビットコインの総額のうち、10,000 BTC 以上のコインが占める割合と、10,000 BTC 以上のコインが使われたときの平均年齢
- **F14** (critical, segment 80): 「支出全体のうち…ものの割合」 does not distinguish a share of the amount spent from a share of spending events. The age figures also need to be attached to the 10,000 BTC-or-more coins, not the entire 100+ BTC band.  
  Proposed fix: 縦棒：100+ BTC のコインから使われたビットコインの総額のうち、10,000 BTC 以上のコインが占める割合。2014-19 年 5%、2020-22 年 54%、2023-25 年 14%、2026 年（12月8日まで）22%。10,000 BTC 以上のコインが使われたときの平均年齢：31 日、0.7 日、19 日、11 日。
- **F15** (critical, segment 85): 「支出全体のうち…ものの割合」 does not distinguish a share of the amount spent from a share of spending events. The age figures also need to be attached to the 10,000 BTC-or-more coins, not the entire 100+ BTC band.  
  Proposed fix: 縦棒：100+ BTC のコインから使われたビットコインの総額のうち、10,000 BTC 以上のコインが占める割合。2014-19 年 5%、2020-22 年 54%、2023-25 年 14%、2026 年（12月8日まで）22%。10,000 BTC 以上のコインが使われたときの平均年齢：31 日、0.7 日、19 日、11 日。
- **F16** (critical, segment 92): 「支出の半分以上」 means at least half, while “more than half” excludes exactly half. The sentence deliberately contrasts that strict comparison for the amount spent with the “at least half” threshold for the spending rate.  
  Proposed fix: つまり、これらのコインは支出額の半分を超える割合を占めていましたが、その期間の支出率の少なくとも半分を説明するとはデータからは言えません。
- **F17** (critical, segment 94): 「2022 年以降」 includes 2022, and 「コインの大きさどうしは互いに近づきました」 says the coin sizes themselves converged. The turnover rates converged after 2022.  
  Proposed fix: 2022 年の後には、コインの大きさ別の回転が互いに近づきました。変化は、金額の大きい帯だけで起きたわけではありません。
- **F18** (major, segment 95): 「大口と小口のコインが近づいた」 leaves the reader to infer that the amounts in the coins converged, rather than their turnover rates.  
  Proposed fix: 大口と小口のコインの回転が近づいた
- **F19** (critical, segment 97): 「線は 2023-25 年に近づく」 can read as the lines approaching that period rather than one another in that period. 「当てはめた上下の差」 also leaves the endpoints of the fitted ratio unidentified.  
  Proposed fix: 2023-25 年には線どうしが近づきます。当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比は、順に 54 倍、38 倍、6.5 倍です。
- **F20** (major, segment 106): 「当てはめた上下の差」 does not identify the endpoints and can suggest subtraction or the chart’s vertical extremes. The figures are ratios of fitted turnover at the largest and smallest size bands.  
  Proposed fix: 当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比：2014–19 年 54×、2020–22 年 38×、2023–25 年 6.5×。
- **F21** (critical, segment 107): 「線は 2023-25 年に近づく」 can read as the lines approaching that period rather than one another in that period. 「当てはめた上下の差」 also leaves the endpoints of the fitted ratio unidentified.  
  Proposed fix: 2023-25 年には線どうしが近づきます。当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比は、順に 54 倍、38 倍、6.5 倍です。
- **F22** (major, segment 116): 「当てはめた上下の差」 does not identify the endpoints and can suggest subtraction or the chart’s vertical extremes. The figures are ratios of fitted turnover at the largest and smallest size bands.  
  Proposed fix: 当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比：54×、38×、6.5×。
- **F23** (major, segment 117): 「各線は一つのコインの大きさ」 can read as the size of one coin. 「大きさどうしの振る舞い」 then attributes behaviour to the sizes rather than to the coin bands.  
  Proposed fix: <b>読み方：</b>各線は一つの大きさの帯を表します。オレンジの線は 100 BTC 以上、青の線は 1,000–10,000 sats です。線どうしが近づくのは、帯ごとのコインの動き方が似てきたことを意味します。目盛りは倍率で進みます。
- **F24** (critical, segment 119): 「保有量が約 2.7 倍から 4.6 倍に増え」 can say that holdings rose from 2.7 times to 4.6 times. The figures are the range of growth factors across bands, each relative to its own 2016 holdings.  
  Proposed fix: 0.001 から 1 BTC の各帯では、保有量が 2016 年の約 2.7～4.6 倍となり、これが回転の低下の約半分以上を占めます。
- **F25** (major, segment 121): 「年内の短い集中」 does not say what could have been concentrated. The limitation is that the annualised check cannot rule out a brief surge in activity within the year.  
  Proposed fix: これは一つの帯の水準を確かめるもので、すべての大きさの帯にわたるパターンを確かめるものではなく、年内の短い期間にコインの動きが急増した可能性も否定できません。
- **F26** (major, segment 134): 「誰がある大きさの帯を持っているのか」 asks who owns a size band, rather than who holds the coins in it. 「お金が持ち主を変えることではありません」 also obscures the distinction between what the metric measures and which events can be included in it.  
  Proposed fix: ある帯に属するコインを誰が保有しているのか、なぜそれらが動くのかはわかりませんし、誰かを特定しようともしません。〔指標の説明〕測っているのはコインの移動であって、異なる人の間でのお金の受け渡しではありません。
- **F27** (major, segment 136): 「コインの大きさは…違う使われ方をしています」 makes size itself the thing being used. 「より多くのビットコインが保有される…コインに落ち着いた」 can attach the larger holdings to the destination coins rather than describe the increase in holdings. 「金額を固定した…帯の間で移動させる」 also risks suggesting that existing coins change bands.  
  Proposed fix: <b>示唆すること：</b>コインの大きさと移動の関係が変わり、大きさ別に見たコインの使われ方がビットコインの最初の十年とは異なっていることを示唆しています。〔保有量の仮説〕あるいは、誰の支出頻度も変わらないまま、中くらいの大きさのコインとして保有されるビットコインが増えたこと。〔価格の仮説〕価格の変動で使われる金額が変わり、ビットコイン建てで固定した区分の別の帯に入ること。
- **F28** (major, segment 138): 「より多くのコインを持つと推定されたエンティティ」 attaches estimation to the holdings alone. The English describes entities that were themselves estimated, then compares them by holdings.  
  Proposed fix: 関連する研究として、ほかの四つのブロックチェーンを対象にした <a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico、Tessone</a> は、データから推定したエンティティのうち、より多くのコインを保有するエンティティほど、そのコインを速く動かしていたことを見いだしました。
- **F29** (critical, segment 141): 「どれだけが…依存しているかに範囲を与えます」 is unclear and can imply a two-sided range. The study establishes an upper bound on the contribution to peak turnover, not a lower bound.  
  Proposed fix: 2020–22 年の回転のピークに対して、最大級のコインがどこまで寄与しうるかの上限を示します。
- **F30** (major, segment 143): 「これほど多く」 drops the comparison in “so much more,” and 「2020 年以降」 includes 2020 rather than starting after it.  
  Proposed fix: なぜ 2020 年より後に、0.001 から 1 BTC のコインとして保有されるビットコインが、それ以前よりもこれほど増えたのでしょうか？
- **F31** (critical, segment 144): 「2022 年以降」 includes 2022, while the question is about the increase after that year.  
  Proposed fix: 2022 年の後に最も小さいコインの回転が上がったのは、手数料の状況によって動きやすくなったからでしょうか、それともコインの作られ方によるのでしょうか？
- **F32** (major, segment 149): 「未使用トランザクション出力」 is the page’s first use of “transaction output,” but the required first-use form 「出力（アウトプット）」 appears only later, in segment 177.  
  Proposed fix: （専門的には「未使用のトランザクション出力（アウトプット）」と呼ばれます。）
- **F33** (critical, segment 154): 「10,000 BTC のコイン」 reads as coins of exactly 10,000 BTC. The English FAQ uses shorthand for the previously defined cohort of coins of 10,000 BTC or more.  
  Proposed fix: では、10,000 BTC 以上のコインは重要ではなかったのですか？
- **F34** (critical, segment 155): 「半分以上」 includes exactly half, while “more than half” does not. The comparison is about the amount of bitcoin spent, not the number of coins.  
  Proposed fix: 2020–22 年に 100 BTC 以上のコインから使われたビットコインの総額のうち、半分を超える割合を占めていました。
- **F35** (major, segment 162): 「背景を与える研究」 can imply that the linked study provides context for this one, reversing “Gives context to.” The cited page’s English title is also missing.  
  Proposed fix: <b>この研究が背景を補う関連研究：</b><a href="/research/small-bitcoin-coins-are-spent-more-often/">Small coins move more, while bitcoin as a whole moves less [小口のコインはより頻繁に動く一方、ビットコイン全体の動きは減っている]</a>。
- **F36** (critical, segment 177): 「累積の作成から支出を引いた」 subtracts a value from an activity rather than clearly specifying the two cumulative amounts. 「当てはめた上下の比」 does not identify the size-band endpoints, and 「10,000 BTC 以上で作られた」 can read as a creation cost rather than the amount in the coin at creation. With the first-use form moved to segment 149, 「出力（アウトプット）」 should be 「出力」 here.  
  Proposed fix: 「作られた出力と使われた出力の日次の件数と金額」／「各帯のストックは、ジェネシス以降に作られた出力の累計から使われた出力の累計を差し引いたものです。」／「H2 当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比（b1–b8 にわたる回転の自然対数の傾きを 7 倍し、その値を exp に入れたもの）」／「H3 作成時の金額が 10,000 BTC 以上だったコイン（2020–22 年の b8 の支出額の 54%、使用時の平均年齢 0.7 日）を除くと、2020–22 年の b8 の回転は最大 47% 下がります（74.4 から下がっても 39.3 を下回らない）。」
- **F37** (critical, segment 180): 「作られ使われたすべての出力」 can restrict the stock reconstruction to outputs that were both created and spent, excluding unspent outputs.  
  Proposed fix: ブロック 0 から 979,414（2026年12月9日）までに作られた出力と使われた出力をそれぞれすべて集計し、再構成したストック
- **F38** (critical, segment 181): 「3 か月ごとのブロック」 suggests blocks taken at three-month intervals or a fixed partition. The English specifies the length of each bootstrap block.  
  Proposed fix: 月単位のブロック・ブートストラップ区間（各期間内で長さ 3 か月のブロックを使用し、再標本化は 1,000 回）
- **F39** (major, segment 194): 「当てはめた上下の回転の比」 can be read as a ratio of the fitted maximum and minimum turnover values. The endpoints are the largest and smallest size bands.  
  Proposed fix: 当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比は 53.9（2014–19）、38.5（2020–22）、6.5（2023–25）。期間間の最大値 ÷ 最小値は 8.3（5.9–11.3）。
- **F40** (critical, segment 195): 「10,000 BTC 以上で作られた」 obscures that 10,000 BTC is the coin’s amount at creation. 「100+ BTC の支出価値」 and 「コイン加重」 do not clearly distinguish the amount-weighted spending share from the age average that gives each coin equal weight.  
  Proposed fix: 作成時の金額が 10,000 BTC 以上だったコインは、2020–22 年に 100+ BTC のコインから使われたビットコインの総額の 54% を占めた（使用時の年齢をコインごとに単純平均すると 0.7 日）。
- **F41** (critical, segment 198): 「コイン加重」 can be read as weighting each coin by the amount it carries. The age average here gives each coin equal weight, unlike the value-weighted construction check.  
  Proposed fix: 年間の価値回転。使われたときの平均年齢（日、コインごとの単純平均）。
- **F42** (critical, segment 225): 「期間の間で ≥ 2 異なる」 can mean an additive difference of at least 2. The test applies a factor-of-2 threshold to the lower 95% bound of the largest period ratio divided by the smallest.  
  Proposed fix: H2 時期への依存：当てはめから求めた最大サイズ帯と最小サイズ帯の回転の比（b1–b8 にわたる回転の自然対数の傾きを 7 倍し、その値を exp に入れたもの）について、期間間の最大値 ÷ 最小値の 95% 下限が ≥ 2。
- **F43** (major, segment 228): 「10,000 BTC 以上で作られた」 can mean that the coins cost at least 10,000 BTC to create. The cutoff is their amount at creation.  
  Proposed fix: H3 極端なコインへの感度：作成時の金額が 10,000 BTC 以上だったコインを除くと、ストックの保守的な境界値でも 2020–22 年の b8 の回転が ≥ 50% 下がる。もう一方の境界値でも低下幅が &lt; 50% なら不支持。
- **F44** (critical, segment 229): 「74.4 から少なくとも 39.3 へ」 can be read as a fall reaching at least as far as 39.3. In the English, 39.3 is a floor on the remaining turnover, not a minimum size of the fall.  
  Proposed fix: 最大 47.2%（74.4 から下がっても 39.3 を下回らない）。低下幅に有限の下限なし。
- **F45** (major, segment 231): 「探索の範囲外」 can mean that the question was outside the scope of the exploration. The point is that the 2026 data were not used in exploration.  
  Proposed fix: H4 2026 年の12月8日まで（記述的、探索には使っていないデータ）：b8 の回転 ≤ 2020–22 年の水準の半分
- **F46** (critical, segment 234): 「10,000 BTC 以上で作られた」 obscures the coin-amount cutoff; 「日付付け」 obscures the differing time resolutions that prevent exact stock reconstruction. 「コイン加重」 can be read as weighting age by coin value rather than giving each coin equal weight.  
  Proposed fix: <b>最も大きいコインのストック：</b>作成時の金額が 10,000 BTC 以上だったコインの支出額は月単位で正確にわかりますが、ストックは上限と下限の間でしか特定できません。チェーン全体の記録では、作成時点は 1,000 ブロック単位の区間で、使用時点は月単位で記録されているためです。b8 の支出額に占めるこれらのコインの割合は 5%（2014–19）、54%（2020–22）、14%（2023–25）です。使用時の年齢をコインごとに単純平均すると、順に 31 日、0.7 日、19 日です。
- **F47** (major, segment 238): 「最も大きいコインの限界にのみ使っています」 suggests inherent limits of the coins rather than bounds estimated using the cohort records. This obscures the distinction between the uses of the two datasets.  
  Proposed fix: この研究では、回転の計算には日次の表を使い、コホート記録は最大級のコインについて境界値を求めるためだけに使っています。
- **F48** (major, segment 242): 「スクリプト」 departs from the fixed technical term `script`, which must remain unchanged. 「運ぶ金額」 also obscures the exclusion rule: OP_RETURN data outputs are excluded regardless of the amount assigned to them.  
  Proposed fix: OP_RETURN のデータ出力（script の種類が nulldata。出力の金額は問いません）と、金額がゼロの出力は数えません。
- **F49** (critical, segment 289): 「弱まりつつある」 makes an ongoing trend claim. The verdict supports a weakening between the periods specified in the test.  
  Proposed fix: 支持（勾配の弱まり）
- **F50** (critical, segment 292): 「どれだけが…依存しているかに範囲を与えます」 is unclear and can imply a two-sided range. The study establishes an upper bound on the contribution to peak turnover, not a lower bound.  
  Proposed fix: 2020–22 年の回転のピークに対して、最大級のコインがどこまで寄与しうるかの上限を示します。
- **F51** (major, segment 293): 「Delgado-Segura らの共著者」 credits the co-authors of Delgado-Segura and others, not Delgado-Segura and the co-authors themselves. 「自己内の回転」 obscures self-churn, and bare 「速度」 does not identify the monetary velocity finding.  
  Proposed fix: 「約一時間以内に再送されたコインを同じ主体内での移動として扱っています」／「<a href="https://discovery.ucl.ac.uk/id/eprint/10063357/1/utxo_analysis-v2.pdf">Delgado-Segura と共著者</a>はある時点の未使用コインの集合を記述し」／「<a href="https://arxiv.org/abs/2201.13416">Campajola、D'Errico、Tessone</a> は、ほかの四つのブロックチェーンで、クラスタリングで推定された主体のうち、保有資産が多い主体ほど通貨の流通速度が高いことを見いだしました。」
- **F52** (major, segment 310): 「確認結果を置き換えるものでもありません」 says that the file does not replace a confirmation result, but leaves open whether it is itself a new confirmation result. The English explicitly disclaims that status.  
  Proposed fix: P009c の機械可読な出力の修正記録（data/p009c_correction.json）：別ファイルであり、再実行の結果でも、元の確認結果に代わる新たな確認結果でもありません。
- **F53** (critical, segment 316): 「作られ使われたコインと sats」 can describe only coins and amounts that were both created and spent. The daily table provides separate totals for creation and spending, each in coin counts and sats.  
  Proposed fix: （作られたコインと使われたコインそれぞれの件数と sats 建ての金額、および使われたコインの年齢の合計。2009-01-03 から 2026-12-09）

## Could not verify

- The rendered charts and tables were not provided, so their visual encodings and any labels or values not included in the segments could not be checked.
- The contents of linked pages, files, and archives were not part of the supplied material.
