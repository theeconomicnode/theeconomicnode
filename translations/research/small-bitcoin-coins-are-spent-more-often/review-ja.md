# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4f5d2039cd489fa4d9e594b05f4364d2903e34baf942cf9b09e183d13769dc60`; 37067 tokens in, 11286 out; about $0.09.

## Verdict

Only after the fixes below. The translation changes several findings or their qualifications, including which size class is used in the small-coin comparison, what the spending rate divides by, and what the evidence can establish. It also mislabels age bands and obscures parts of the correction and validation record.

## Findings

- **F1** (critical, segment 1): 「小口のビットコインのコインほど」 implies a graded relationship: the smaller the coin, the more often it is spent. The title makes a claim about the small-coin category, not a trend across sizes.  
  Proposed fix: 小口のビットコインのコインは、より頻繁に使われています
- **F2** (critical, segment 2): 「全体では使われ方が減りました」 does not identify what fell. 「使われ方」 usually means the manner of use; here the contrast is between spending frequency for small coins and the amount of bitcoin spent overall.  
  Proposed fix: ビットコイン全体では使われる量が減っていますが、そのうちどれだけが単にコインが古くなったためなのかは、まだわかっていません。
- **F3** (critical, segment 11): 「ビットコイン全体は使われ方が減っています」 leaves the measure unclear, and 「価値のほぼ全体」 can suggest monetary valuation rather than the amount of BTC in the existing coins.  
  Proposed fix: <b>ビットコイン全体では使われる量が減っています：</b>既存のコインから年間に使われたビットコインの量は、それらのコインに含まれるビットコインのほぼ全量に当たる水準（2016–17 年）から、約三分の二（2023–25 年）に下がりました。
- **F4** (critical, segment 12): 「約半分が説明できます」 turns the conditional estimate in “would explain about half” into an unqualified statement.  
  Proposed fix: コインが古くなったことだけを考慮した場合、鈍化の約半分が説明されると推定されますが、その幅は 39% から 96% まであります。
- **F5** (major, segment 18): The first technical definition of a coin uses 「出力」 without the glossary's required first-use reading, 「出力（アウトプット）」.  
  Proposed fix: （技術的には、コインとは「未使用のトランザクション出力（アウトプット）」のことです。）
- **F6** (major, segment 25): 「件数残差」 can be read as a difference in raw counts. The +0.18 on this chart is a difference in annual spending frequency per coin.  
  Proposed fix: コインの大きさ別に、コイン一枚当たりの年間使用回数が 2013–16 年の同じ年齢のコインと比べてどれだけ違うかを示す折れ線グラフ（2014 年から 2026 年）。0.01 BTC 未満のコインは 2018 年以降ゼロを上回り、2023–25 年には約 +0.18。より大きなコインはゼロ付近かそれ以下です。
- **F7** (major, segment 30): 「件数残差」 can be read as a difference in raw counts. The +0.18 on this chart is a difference in annual spending frequency per coin.  
  Proposed fix: コインの大きさ別に、コイン一枚当たりの年間使用回数が 2013–16 年の同じ年齢のコインと比べてどれだけ違うかを示す折れ線グラフ（2014 年から 2026 年）。0.01 BTC 未満のコインは 2018 年以降ゼロを上回り、2023–25 年には約 +0.18。より大きなコインはゼロ付近かそれ以下です。
- **F8** (critical, segment 37): 「ほかの二つの大きさのうち大きいほう」 selects the class with larger coins. The test selects the larger of the two residuals, as specified in segment 193. 「年 +0.22」 also leaves the per-coin unit implicit.  
  Proposed fix: （小口のコインの残差は、ほかの二つの大きさの区分の残差のうち、値が大きいほうを、コイン一枚当たり年 +0.22 回上回りました。幅は +0.14 から +0.33 です。）
- **F9** (critical, segment 55): 「3–12月」 reads as March through December. This age band is three to twelve months.  
  Proposed fix: 3–12 か月 23%
- **F10** (critical, segment 56): 「3月未満」 uses the notation for March, not for an age under three months.  
  Proposed fix: 3 か月未満 15%
- **F11** (critical, segment 62): 「それらのコインに対する割合」 leaves open whether the denominator is the number of coins. It is the amount of BTC in those coins.  
  Proposed fix: 既存のコインに含まれるビットコインのうち、年間に使われた量の割合（2012 年から 2026 年）
- **F12** (major, segment 73): 「何が起きたか」 sounds like a description of what happened. The blue line shows what would have happened under the stated assumption; the orange line shows what happened.  
  Proposed fix: 青の破線は一つ目の比較で、コインが古くなった影響だけを示します。各年齢のコインが 2013–16 年と同じ頻度で使われ続けたと仮定した場合に、コインが古くなるだけで支出がどう変わっていたかを表しています。
- **F13** (critical, segment 78): 「同じ年齢のコインも以前より使われなくなっています」 presents the second explanation as an established observation. The English says the results are consistent with that explanation.  
  Proposed fix: 結果は、コインが古くなったという説明とも、同じ年齢のコインが以前ほど頻繁には使われていないという説明とも整合します。ただし、鈍化のうちどれだけをそれぞれの要因で説明できるかは、この証拠からはわかりません。
- **F14** (critical, segment 81): 「それらのコインに対する割合」 does not identify the denominator as BTC amount. 「最初の三か月」「最初の六か月」 can refer to the start of the observation period rather than coin ages.  
  Proposed fix: ドットチャート：2016–17 年から 2023–25 年にかけての鈍化のうち、コインが古くなったことだけで説明される割合を、検定の実行方法 27 通りについて示します。ここでの鈍化とは、既存のコインに含まれるビットコインのうち年間に使われた量の割合が下がったことです。年齢の区分方法ごとに三行あり、作成から三か月未満のコインを別のグループにすると 53–60%、六か月未満を別のグループにすると 47–51%、一年未満をすべてまとめると 37–43% です。半分の基準は破線で示しています。
- **F15** (critical, segment 83): 「最初の 3 か月」 can denote the first three months of the study period. The label refers to a separate group for coins under three months old.  
  Proposed fix: 作成から 3 か月未満を別のグループに
- **F16** (critical, segment 84): 「最初の 6 か月」 can denote the first six months of the study period. The label refers to a separate group for coins under six months old.  
  Proposed fix: 作成から 6 か月未満を別のグループに
- **F17** (critical, segment 87): 「それらのコインに対する割合」 does not identify the denominator as BTC amount. 「最初の三か月」「最初の六か月」 can refer to the start of the observation period rather than coin ages.  
  Proposed fix: ドットチャート：2016–17 年から 2023–25 年にかけての鈍化のうち、コインが古くなったことだけで説明される割合を、検定の実行方法 27 通りについて示します。ここでの鈍化とは、既存のコインに含まれるビットコインのうち年間に使われた量の割合が下がったことです。年齢の区分方法ごとに三行あり、作成から三か月未満のコインを別のグループにすると 53–60%、六か月未満を別のグループにすると 47–51%、一年未満をすべてまとめると 37–43% です。半分の基準は破線で示しています。
- **F18** (critical, segment 89): 「最初の 3 か月」 can refer to the first three months of the study period rather than the age of the coins.  
  Proposed fix: 作成から 3 か月未満を別のグループに
- **F19** (critical, segment 90): 「最初の 6 か月」 can refer to the first six months of the study period rather than the age of the coins.  
  Proposed fix: 作成から 6 か月未満を別のグループに
- **F20** (critical, segment 98): The detached 「約四分の三です」 does not say what the fraction refers to. It is the share of the slowdown that the first run attributed to older coins, not the size of the slowdown.  
  Proposed fix: そのため、鈍化はより大きく見え、コインが古くなった影響もより明確に見えました。最初の実行では、鈍化の約四分の三がその影響で説明されました。
- **F21** (critical, segment 98): 「知見は変わりませんでした」 can mean that the estimate itself did not change. “The small-coin finding held” says that the finding survived the correction; segment 263 reports a change in the gap.  
  Proposed fix: 小口のコインに関する知見は、修正後も支持されました。
- **F22** (critical, segment 99): 「これはこれまでに作られたすべてのビットコインより多い量です」 explicitly makes the 352,633 BTC the amount exceeding total issuance. The English attachment is ambiguous here, but segments 167, 217 and 278 identify the inflated stock totals as what exceeded issuance.  
  Proposed fix: 2009 年にすでに使われたコインが期初の合計から一度も差し引かれていなかったため、2010 年以降のすべての期初合計に、もう存在しない 352,633 ビットコインが含まれていました。その結果、どの期初合計も、それまでに作られたビットコインの総量を上回っていました。
- **F23** (major, segment 99): 「元の実行は公開したまま」 says the original remains available but omits that it is kept as published, without modification.  
  Proposed fix: 元の実行結果は公開時のまま残し、修正後の合計を併せて公開しています。
- **F24** (critical, segment 113): 「3月未満」 uses the notation for March, not for an age under three months.  
  Proposed fix: 3 か月未満
- **F25** (critical, segment 114): 「3–12月」 reads as March through December, not an age band of three to twelve months.  
  Proposed fix: 3–12 か月
- **F26** (critical, segment 123): 「誰がどれだけ保有していたか」 reads as who held bitcoin and how much, rather than how long anyone held it. This changes the stated limitation.  
  Proposed fix: 同じ所有者のウォレット間でコインが移動すると、そのコインの年齢はゼロに戻ります。誰かがビットコインをどのくらいの期間保有していたかは、ブロックチェーンからはわかりません。
- **F27** (critical, segment 123): 「オンチェーン取引量」 can be read as trading volume rather than all BTC moved on-chain, changing what the 90% refers to. 「経済的に意味のある取引」 also departs from the fixed term for “transaction”.  
  Proposed fix: <a href="https://www.nber.org/papers/w29396">Makarov と Schoar</a>（2021）は、オンチェーンで移動したビットコインの量の約 90% が、経済的に意味のあるトランザクションに結び付いていないと推計しました。
- **F28** (critical, segment 132): 「結果は修正を経ても変わりませんでした」 implies an unchanged result, potentially including its numerical estimate. The finding held, but the estimated gap changed.  
  Proposed fix: 小口のコインに関する結果は、修正後も支持されました。
- **F29** (major, segment 145): 「長く保有しなくなった」 implies people used to hold for a long time and have stopped doing so. The question asks whether the study rules out longer holding.  
  Proposed fix: これは、人々が以前より長くビットコインを保有しているわけではない、ということですか？
- **F30** (critical, segment 167): 「÷ その価値」 most readily points back to the value spent, which would make the numerator and denominator the same. The denominator is the total BTC in the relevant outputs at the start of the quarter.  
  Proposed fix: 既存ストックの支出速度を四半期ごとに年齢帯別で計算します。計算式は、4 × 期初に存在していた出力から四半期中に使われたビットコインの量 ÷ 期初に存在していた出力に含まれるビットコインの総量、です。
- **F31** (critical, segment 167): 「ほかの大きさのうち大きいほうとの差」 selects the class with the larger outputs rather than the class with the larger residual.  
  Proposed fix: 0.01 BTC 未満の出力の残差は +0.18 で、ほかの二つの大きさの区分の残差のうち、値が大きいほうとの差は +0.22（+0.14 から +0.33）でした。
- **F32** (major, segment 172): 「高さ順」 omits the fixed term “block height”, and 「前の出力」 can mean an output encountered earlier in the scan rather than the previous output referenced by a transaction input. Both distinctions matter to the validation limits.  
  Proposed fix: 四半期の境界はブロックヘッダーの時刻から決めましたが、その時刻がブロック高の順に並ぶとは限りません。また、トランザクションの入力が参照する出力が見つからない場合は、集計に含めずに飛ばしています。
- **F33** (major, segment 172): 「2009 年のローダーの誤り」 can date the loader error to 2009. The error was that the loader did not deduct spending from 2009.  
  Proposed fix: 公開後に行ったその照合で、ローダーが 2009 年の支出を差し引いていなかったことがわかりました。
- **F34** (critical, segment 178): 「ほかの二つの大きさのクラスのうち大きいほう」 compares with the class containing larger outputs. The comparator is the larger of the two classes’ residuals.  
  Proposed fix: ほかの二つの大きさの区分の残差のうち、値が大きいほうとの差は +0.22（+0.14 から +0.33）でした。
- **F35** (critical, segment 182): 「区間の開始点に置くと、…0.74（支持）から 0.54（未解決）に変わりました」 makes bin-start dating the change that produced 0.54. The surrounding correction record assigns 0.74 to bin-start dating and 0.54 to the exact quarter-start analysis.  
  Proposed fix: 出力の作成時点を 1,000 ブロック区間の開始点で近似した場合、鈍化のうちコインが古くなったことで説明される割合は 0.74（支持）でした。四半期開始時点で区切る方法では 0.54（未解決）でした。価値ベースの結果をどう経済的に解釈するかは、この測定方法の選択に左右されます。
- **F36** (critical, segment 210): 「ストックと支出を合算したものです」 says the hazards and mix are the totals themselves, rather than being calculated from pooled data. The placement of 「主要な基準では 8+ 年」 can also make the oldest band sound like the younger donor band, rather than the band that borrows its rate.  
  Proposed fix: <b>基準パラメータ：</b>基準ハザードと基準の年齢構成は、基準期間の各四半期のストックと支出を合算して求めます。基準ストックの 0.5% 未満しか占めない年齢帯（主分析の基準期間では 8 年以上の帯）には、一つ下の年齢帯のハザードを適用します。ある四半期にストックがない年齢帯には、その四半期のハザードとしてゼロを割り当てます。
- **F37** (major, segment 216): 「四半期の初めへの帰属」 suggests assignment to a point in time. Finding 11 concerns whether an output belonged in the stock already present at that point.  
  Proposed fix: （指摘事項 17 件。指摘事項 11：どの出力が四半期の期初ストックに含まれるか）
- **F38** (critical, segment 217): 「曝露期間が支出より三日早く終わっていた」 compares the end of exposure with spending as an event. The three-day difference is between the two cutoff dates.  
  Proposed fix: 最後の四半期では、年率換算に用いた観測期間の終点が、支出の集計の終点より三日早かったこと
- **F39** (critical, segment 219): 「オンチェーン取引量」 can be read as exchange trading volume. The 90% uses all on-chain BTC movement as its denominator; the 75% uses economically meaningful volume. 「実質的な取引量」 does not make the second denominator clear, and 「取引」 departs from the fixed term for “transaction”.  
  Proposed fix: オンチェーンで移動したビットコインの量の約 90% は、経済的に意味のあるトランザクションに結び付いていません。経済的に意味のある移動量の約 75% は、取引所や同様の仲介業者に関連しています。
- **F40** (major, segment 238): 「2009 年のローダーの誤り」 can be read as an error made in 2009, rather than the failure to deduct spends from 2009.  
  Proposed fix: 完了（2026年12月13日）：両方のレビューで、ローダーが 2009 年の支出を差し引いていなかったことを発見。指摘事項はそれぞれ 9 件と 6 件。回答を公開。バージョン 2.1 で修正
- **F41** (major, segment 239): 「前の出力」 can mean the output preceding another in scan order. The reconciliation concerns the outputs that transaction inputs reference.  
  Proposed fix: ノードレベルの突き合わせ：四半期の境界、トランザクションの入力が参照する出力、スナップショット全体
- **F42** (major, segment 243): 「ローダー修正版の補完」 does not identify a separate downloadable set of totals and can read as an action that fills in the corrected version. The English lists a separate loader-corrected companion with its own output.  
  Proposed fix: ローダーを修正した別版の集計データ（2009 年の支出を差し引いたもの。バージョン 2.1）と、その実行結果
- **F43** (major, segment 266): The log quotes 「30 秒でわかる」 as the section name, but segment 9 calls it 「30 秒で」. The added 「わかる」 makes the quoted label inaccurate.  
  Proposed fix: &quot;30 秒で&quot;を四つの要点
- **F44** (major, segment 278): 「四半期の初めへの正確な帰属」 suggests assigning output dates to the start of a quarter. The claim that was replaced concerned correctly determining which outputs belonged in the starting stock.  
  Proposed fix: どの出力が四半期の期初ストックに含まれるかを正確に判定できたという主張を、検証の限界を示す説明に置き換え

## Could not verify

- In segment 182, the English wording “instead of” is difficult to reconcile with the direction of the stated change. The proposed wording follows the explicit mapping in the correction record: bin-start proxy 0.74, exact quarter-start analysis 0.54.
- The English in segment 170 associates block 979,718 with December 9, while segment 204 associates the same block with December 11 and segment 278 says the data end on December 11. The translation preserves each local date; the intended date in segment 170 cannot be resolved from that segment alone.
