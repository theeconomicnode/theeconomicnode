# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8abc7023eeb54d0459c999664b32defd3d922a9c53c02a073c2909d9fa7452d5`; 51304 tokens in, 11919 out; about $0.22.

## Verdict

Only after the fixes below. The Japanese needs to preserve the distinction between how often individual coins were moved and what share of existing bitcoin was moved. It also changes a few conditions and time references, and several chart texts need clearer wording to work on their own.

## Findings

- **F1** (major, segment 2): 「少額のコイン」「同年齢のコイン」 leave a reader seeing only the description to guess what kind of coins these are and what their age means. The description names bitcoin only when it switches to the separate quantity finding.  
  Proposed fix: 最近は、ビットコインの少額のコイン（一つ一つのビットコインのかたまり）が、2013–16年の、作られてから同じ期間がたったコインより頻繁に使われました（動かされたという意味で、支払いとは限りません）。一方、使われたビットコインの量は減りました。その減少をコインの年齢でどこまで説明できるかは確定していません。
- **F2** (critical, segment 21): 「大半を説明できるか」 suggests explaining the bulk of the slowdown. Here “most of it” concerns whether aging explains more than half, not whether it explains a large majority.  
  Proposed fix: すでに存在するビットコインについては、コインが古くなったことで鈍化の一部は説明できますが、過半を説明できるかどうかは確定していません。
- **F3** (major, segment 23): 「少額のビットコインのコイン」 awkwardly nests two nouns and obscures the subject of the standalone title: separate pieces of bitcoin, each containing a small amount.  
  Proposed fix: 作られてから二年たったビットコインの少額コインは、2013–16年当時より最近のほうが頻繁に使われています
- **F4** (major, segment 25): 「コイン一枚当たり年約 +0.18」 does not state in the result itself that this is an extra number of uses, rather than the total rate. The standalone alt text should identify both the unit and the comparison.  
  Proposed fix: 折れ線グラフ。2014年から2026年まで、コインに含まれるビットコインの量別に、コイン一枚当たりの年間使用回数が、2013–16年の同じ年齢のコインと比べて何回多かったかを示します。0.01ビットコイン未満のコインでは、2018年からこの差がゼロを上回り、2023–25年には一枚当たり年約 +0.18回でした。それより大きいコインの差は、ゼロ付近かそれ以下にとどまっています。
- **F5** (major, segment 30): 「コイン一枚当たり年約 +0.18」 does not state in the result itself that this is an extra number of uses, rather than the total rate.  
  Proposed fix: 折れ線グラフ。2014年から2026年まで、コインに含まれるビットコインの量別に、コイン一枚当たりの年間使用回数が、2013–16年の同じ年齢のコインと比べて何回多かったかを示します。0.01ビットコイン未満のコインでは、2018年からこの差がゼロを上回り、2023–25年には一枚当たり年約 +0.18回でした。それより大きいコインの差は、ゼロ付近かそれ以下にとどまっています。
- **F6** (critical, segment 45): 「古いコインはあまり動きません」 says old coins do not move much. “Older coins move less” makes a relative comparison by age, which is the reason an older mix can slow the overall rate.  
  Proposed fix: しかし、コインは以前より古くなっており、古いコインほど動く頻度は低くなります。
- **F7** (major, segment 47): In the standalone title, 「作られたビットコイン」 suggests newly issued bitcoin, and 「使われる頻度」 can suggest a count of moves. The chart concerns the share of bitcoin moved from already-created coins, not the frequency of moves of newly issued BTC.  
  Proposed fix: 以前の年に作られたコインに含まれるビットコインが使われた割合は、最近では2016–17年より低くなりました
- **F8** (critical, segment 49): 「ビットコイン100のうち」 and 「ほぼ100」「約67」 leave the unit unstated in Japanese. These figures are amounts of bitcoin, not counts of separate coins.  
  Proposed fix: その時点で存在したビットコイン100 BTC当たり、一年間に使われた量は、2016–17年にはほぼ100 BTC、2023–25年には約67 BTCでした。
- **F9** (critical, segment 54): 「ビットコイン100のうち」 and 「ほぼ100」「約67」 leave the unit unstated in Japanese. These figures are amounts of bitcoin, not counts of separate coins.  
  Proposed fix: その時点で存在したビットコイン100 BTC当たり、一年間に使われた量は、2016–17年にはほぼ100 BTC、2023–25年には約67 BTCでした。
- **F10** (major, segment 59): 「古いコインだけで」 can mean that the dashed line is calculated using only the old-coin subset. The counterfactual uses all age groups, keeps each group’s spending rate at its 2013–16 level, and varies only the age mix.  
  Proposed fix: 灰色の破線は、各年齢のコインが2013–16年と同じ頻度で使われ、年齢構成だけが変わったとした場合の値です。この仮定では、年齢構成の変化だけで低下の約半分を説明することになりますが、その割合は五分の二からほぼすべてまでの範囲にありえます。
- **F11** (major, segment 69): 「トランザクションの残り」 can sound like the remainder of the transaction itself, rather than the leftover amount the wallet returns as change.  
  Proposed fix: ウォレットがトランザクションに必要な金額を差し引き、残りをおつりとして戻す方法の変化は、その一例です。
- **F12** (major, segment 74): 「完全な方法」 can mean a perfect or complete method, rather than the full account of how the study was carried out.  
  Proposed fix: 詳しい方法は<a href="#how-we-measured">方法と全結果</a>に記載しています。
- **F13** (critical, segment 84): 「その年の後半の数か月」 introduces a second-half cutoff and can be read as the latter half of a calendar year. “Its later months” means later months of the coin’s first year, with no cutoff specified.  
  Proposed fix: コインが作られてからの最初の一年のうち、使われる時期は最初の数週間から、それより後の月へと移ったのでしょうか？
- **F14** (major, segment 88): 「未使用トランザクション出力」 can be parsed as an output of an unused transaction. It is the output that is unspent. This is also the first use of the glossary term for a transaction output on the page.  
  Proposed fix: （技術的には、トランザクションの未使用の出力（アウトプット）です）。
- **F15** (critical, segment 98): 「今後の改訂は…公開します」 reads as an unconditional statement about future revisions. The English gives a procedure if there is a later revision; it does not say one will occur.  
  Proposed fix: 今後、改訂があれば、このバージョンを残したまま、日付つきの新しいバージョンとして公開します。
- **F16** (major, segment 101): The bracketed translation of the cited title replaces the explicit 2014–25 period with 「この期間」, which depends on the reader reading the English alongside it. It also leaves the translated title’s coins unnamed as bitcoin coins.  
  Proposed fix: <b>背景を示す研究：</b><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25年、ビットコインの大きなコインはより多く使われましたが、最近はその差が縮まりました]。
- **F17** (major, segment 105): The bracketed translation of the cited title again uses 「この期間」 instead of naming 2014–25 and leaves the translated title’s coins unnamed as bitcoin coins.  
  Proposed fix: <span class="muted">関連：<a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25年、ビットコインの大きなコインはより多く使われましたが、最近はその差が縮まりました]。</span>
- **F18** (major, segment 141): 「ほかの実行方法と幅」 does not identify what the width refers to and can suggest that the program was run differently. The disclosure is that the alternative analysis settings and the ranges of the estimates were new to the final run.  
  Proposed fix: 最終実行で新たに加わったのは、別の設定での分析と、推定値の範囲です。
- **F19** (major, segment 150): 「各出力は…を記録しました」 makes each output the thing that recorded the data. The scan recorded those attributes for each output.  
  Proposed fix: 各出力について、どの1,000 ブロック幅の区間で作られたか（区間は暦上の各四半期の開始時点で正確に分割）、どれだけのビットコインを含むか、どの四半期に使われたかを記録しました。
- **F20** (major, segment 156): 「実行前に定めた検証」 labels the section as validation. The English refers to the statistical test under P016c, distinct from the extraction validation checks discussed just above.  
  Proposed fix: 実行前に定めた検定
- **F21** (critical, segment 192): 「二つの注意点を裏付けます」 reads as substantiating the cautions rather than providing support for them. The English says “support,” not that these results establish the cautions.  
  Proposed fix: 彼らの結果は、このページの二つの注意点を支持するものです。
- **F22** (major, segment 192): 「日付の付け方」 does not identify what is being dated. The contribution concerns sensitivity to how the creation times of outputs are determined.  
  Proposed fix: この研究が加えるのは、その適用、年齢のグループ分けと出力の作成時点の特定方法に対する感度、そして別に分析した出力数ベースの結果です。
- **F23** (major, segment 193): 「コインが時間とともにどう古くなってきたか」 omits the scope “on Bitcoin” from the description of what Unchained studied.  
  Proposed fix: <a href="https://www.unchained.com/blog/geology-of-lost-coins">Unchained</a> は、ビットコイン上のコインが時間とともにどう古くなってきたかを述べました。
- **F24** (critical, segment 196): 「それとも少なくなっているか」 can refer to an amount rather than frequency, and 「コインの全体が古くなっているか」 can sound as if every coin got older. The two questions are about spending frequency at a given age and whether the stock’s age mix shifted toward older coins.  
  Proposed fix: 一つ目は、ある年齢のコインが使われる頻度は以前より高いのか、低いのか。二つ目は、コイン全体の年齢構成が以前より古いほうに偏ったのか、という問いです。
- **F25** (major, segment 198): The heading 「少額のコイン」 does not name bitcoin, as required by the glossary. On its own it can be read as a statement about low-denomination currency.  
  Proposed fix: ビットコインの少額コインは以前より頻繁に使われています
- **F26** (critical, segment 237): 「使われる量は2016–17年より約18%低く」 makes 18% a fall in the absolute amount used. The fixed-age-mix comparison is for the annual rate relative to the existing stock.  
  Proposed fix: 二つ目：コインの年齢構成が2013–16年のままだったとしても、既存のビットコインのうち一年間に使われる割合は大きく下がっていたのでしょうか。その場合、その割合は2016–17年より約18%低くなっていたと推定され、低下率の範囲は1%から32%です。
- **F27** (critical, segment 241): 「使われるビットコインの量の低下」 makes 37%–60% a share of the fall in absolute volume. The dots show a share of the fall in the rate at which existing bitcoin was used.  
  Proposed fix: これは、既存のビットコインのうち一年間に使われる割合が低下した分のうち、コインが使われないまま長くたったことで説明されうる割合です。
- **F28** (critical, segment 247): 「使われるビットコインの量の低下」 makes 37%–60% a share of the fall in absolute volume. The dots show a share of the fall in the rate at which existing bitcoin was used.  
  Proposed fix: これは、既存のビットコインのうち一年間に使われる割合が低下した分のうち、コインが使われないまま長くたったことで説明されうる割合です。
- **F29** (major, segment 268): 「ビットコインほど高くはありません」 grammatically compares the share spent with bitcoin itself. The chart title compares the share spent in two age groups.  
  Proposed fix: 何年も使われていなかったビットコインが使われた割合は、以前より高くなりましたが、作られて間もないコインに含まれるビットコインが使われた割合よりは低いままです
- **F30** (major, segment 299): 「少額のビットコインのコイン」 obscures the subject of the repeated chart title. In the line explanation, 「それより少なかった」 also leaves it unclear whether the comparison is of frequency or amount.  
  Proposed fix: <b>作られてから二年たったビットコインの少額コインは、2013–16年当時より最近のほうが頻繁に使われています。</b>各線はコインの金額帯を一つずつ表します。ゼロより上なら、その金額帯のコインは2013–16年の同じ年齢のコインより頻繁に使われ、ゼロより下なら使用頻度が低かったことを示します。
- **F31** (major, segment 300): The repeated title 「作られたビットコイン」「使われる頻度」 suggests issuance and the frequency of individual moves, rather than the share of bitcoin moved from the coins in scope.  
  Proposed fix: <b>以前の年に作られたコインに含まれるビットコインが使われた割合は、最近では2016–17年より低くなりました。</b>

## Could not verify

- The official Japanese title of the linked study in segments 101 and 105 was not supplied. The fixes give a translation of the quoted English title, not a verified match to the linked page’s title.
- The supplied segments do not show a heading matching the chart title quoted in segment 234, so I could not verify the exact Japanese wording of the title it points to.
- The rendered charts were not supplied. I could not verify the visual placement of labels or whether the scale described in segments 270, 278, and 286 changes by a factor of ten at each gridline, as the Japanese says.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. Several standalone chart texts obscure what is being compared or counted, and a few methods passages blur the distinction between the specified test and an alternative calculation.

- **F32** (major, segment 2): In the standalone description, 「古いコイン」 is not clearly tied to pieces of bitcoin or to how long they went unused. It can read as a reference to an older kind of coin.  
  Proposed fix: すでに存在していたビットコインのうち、使われた量が減ったのは、長く使われていなかったコインが理由なのでしょうか。理由は確定していません。2023–25年には、少額のビットコインのコインは、2013–16年の同じ年齢のコインより頻繁に使われました。
- **F33** (major, segment 13): 「100につきほぼ100」 does not clearly identify the denominator as the amount of bitcoin that already existed, rather than the amount spent or a count of coins.  
  Proposed fix: 年間に使われた量は、すでに存在していたビットコイン100につき、2016–17年にはほぼ100、2023–25年には約63でした（一部は複数回使われました）。
- **F34** (critical, segment 15): 「未確定のままです」 implies that the result remains unsettled even under the specified calculation. The English distinguishes the result that just cleared the threshold from the unsettled result under a different way of calculating the interval.  
  Proposed fix: 定めた基準をぎりぎり超えましたが、別の方法で区間を求めた場合は、結果は確定しません。
- **F35** (major, segment 23): 「かつて同じ年齢だったコイン」 attaches “once” to being the same age rather than to the earlier spending frequency. The chart compares spending frequencies at matched ages.  
  Proposed fix: ビットコインの少額のコインは、過去の同じ年齢のコインより頻繁に使われました
- **F36** (major, segment 24): 「一つの大きさのコイン」 suggests one exact coin size. Each line represents a range of bitcoin amounts, such as under 0.01 BTC.  
  Proposed fix: 各線は、コインを金額で分けた一つのグループを示します
- **F37** (major, segment 25): 「コインは…ゼロを上回り」「より大きなコインは…最も高くなり」 make the coins themselves sound like the plotted values. This obscures that +0.18 is a difference in annual uses per coin, not a bitcoin amount.  
  Proposed fix: 2014年から2026年までの折れ線グラフです。ビットコインのコインを金額で分け、コイン一枚当たりの年間使用回数が、2013–16年の同じ年齢のコインより何回多かったかを示します。0.01ビットコイン未満のグループでは、この差は2018年以降プラスで、2023–25年には年に約+0.18回でした。それより金額の大きいグループでは、差は2017年に最も大きく、2022年以降はゼロに近いか、ゼロを下回っています。
- **F38** (major, segment 30): 「コインは…ゼロを上回り」「より大きなコインは…最も高くなり」 make the coins themselves sound like the plotted values. This obscures that +0.18 is a difference in annual uses per coin, not a bitcoin amount.  
  Proposed fix: 2014年から2026年までの折れ線グラフです。ビットコインのコインを金額で分け、コイン一枚当たりの年間使用回数が、2013–16年の同じ年齢のコインより何回多かったかを示します。0.01ビットコイン未満のグループでは、この差は2018年以降プラスで、2023–25年には年に約+0.18回でした。それより金額の大きいグループでは、差は2017年に最も大きく、2022年以降はゼロに近いか、ゼロを下回っています。
- **F39** (major, segment 46): 「少なくではなく」 is malformed and does not clearly express the explicit contrast: the spending frequency was higher, not lower.  
  Proposed fix: それでも、2023–25年の少額のコインが使われた頻度は、2013–16年の同じ年齢のコインより低いのではなく、むしろ高くなっていました。
- **F40** (major, segment 49): 「折れ線グラフ、2012年から2026年、下がっています」 does not say what is falling, and 「古いコインが一部を説明する」 leaves the object of the explanation unclear in standalone alt text.  
  Proposed fix: 2012年から2026年までの折れ線グラフで、すでに存在していたビットコインの量に対し、年間に使われた量が低下したことを示しています。すでに存在していたビットコイン100につき、使われた量は2016–17年には約99、2023–25年には約63でした（一部は複数回使われました）。長く使われていなかったコインで、この低下の一部を説明できるかもしれません。
- **F41** (major, segment 54): 「折れ線グラフ、2012年から2026年、下がっています」 does not say what is falling, and 「古いコインが一部を説明する」 leaves the object of the explanation unclear in standalone alt text.  
  Proposed fix: 2012年から2026年までの折れ線グラフで、すでに存在していたビットコインの量に対し、年間に使われた量が低下したことを示しています。すでに存在していたビットコイン100につき、使われた量は2016–17年には約99、2023–25年には約63でした（一部は複数回使われました）。長く使われていなかったコインで、この低下の一部を説明できるかもしれません。
- **F42** (major, segment 124): 「凍結した二四半期のブロック」 can mean that the particular blocks drawn were fixed. What was frozen was the rule specifying the block length, not the random draws.  
  Proposed fix: 条件 (a) の下限は、四半期一つ分のブロックでは 0.063、凍結した規則どおり四半期二つ分のブロックを使うと 0.052 です。四半期四つ分のブロックを使う場合は 0.042 となり、判定は未解決となります。
- **F43** (critical, segment 145): 「ストックと使われた分を合算して」 reads as adding stock and spends together. The English says to pool each across the base quarters.  
  Proposed fix: 基準ハザードと基準構成は、基準期間の全四半期について、ストックと使われた分をそれぞれ合計して求めます。
- **F44** (major, segment 182): The switch from 「下見版」 to 「プレビュー版」 makes the revision history sound as if it refers to two versions. Both refer to the same unpublished version 1, whose text and output were retained.  
  Proposed fix: バージョン 1 は、最初の実行（区間の開始点による近似）に基づくプレビュー版です。公開されることはなく、その本文と実行結果は資料に残しています。
- **F45** (major, segment 199): 「より少なくではなく」 is malformed and leaves “less” open to being read as a smaller amount, rather than a lower frequency.  
  Proposed fix: 2023–25年に少額のコインが使われた頻度は、2013–16年の同じ年齢のコインより低いのではなく、むしろ高くなっていました。
- **F46** (major, segment 201): 「残差のうち高いほうを年 +0.22 上回り」 introduces an unexplained technical term and leaves the unit of +0.22 implicit. It is an annual difference in uses per coin, relative to what coin age alone would predict.  
  Proposed fix: （コイン一枚当たりの年間使用回数と、年齢だけから予測される回数との差を比べると、少額のコインは、ほかの二つの金額帯のうちこの差が大きいほうを年に +0.22 回上回りました。この上回り幅の範囲は +0.14 から +0.33 でした）
- **F47** (major, segment 201): 「四四半期ずつをひとまとまり」 gives the block length but leaves out that the quarters are consecutive. That is what “runs of four quarters” specifies for the alternative calculation.  
  Proposed fix: 区間の計算に、連続する二つの四半期ではなく、連続する四つの四半期を一組として使っていたら、下限は 0.042 となり、結果は未解決になっていたでしょう。
- **F48** (major, segment 206): 「これはコインであり、人ではありません」 leaves 「これ」 pointing at the chart or the percentage, rather than making clear that the underlying observations concern coins, not people.  
  Proposed fix: ここで集計しているのはコインであり、人ではありません。
- **F49** (major, segment 214): 「これはコインであり、人ではありません」 leaves 「これ」 pointing at the chart or the percentage, rather than making clear that the underlying observations concern coins, not people.  
  Proposed fix: ここで集計しているのはコインであり、人ではありません。
- **F50** (major, segment 239): In the standalone title, 「使われたビットコインの減少」 can sound like a loss of bitcoin that had already been spent. The finding concerns a decline in the amount spent.  
  Proposed fix: コインが使われない期間が長くなったことで、使われたビットコインの量の減少のうち37%から60%を説明できるかもしれません
- **F51** (major, segment 240): 「使われたビットコインの減少」 does not clearly identify the drop as one in the amount spent. In this standalone subtitle, 「古いコイン」 also leaves unclear what the three groupings measure.  
  Proposed fix: 使われたビットコインの量の減少のうち、長く使われていなかったコインで説明できる可能性がある割合（使われていなかった期間による三通りのグループ分け）
- **F52** (major, segment 269): 「コインが使われていなかった期間の長さ別、三つの期間」 can make the three observation periods sound like three bins for time since spending. The English presents these as separate dimensions.  
  Proposed fix: 一年間に使われたビットコインの割合を、コインが使われていなかった期間の長さ別に、三つの観測期間で比較
- **F53** (major, segment 299): 「かつて同じ年齢だったコイン」 attaches “once” to being the same age, rather than to the earlier spending frequency.  
  Proposed fix: <b>ビットコインの少額のコインは、過去の同じ年齢のコインより頻繁に使われました。</b>
- **F54** (major, segment 299): 「コインの大きさ一つ」 suggests that each line represents one exact amount, rather than an amount band.  
  Proposed fix: 各線は、コインを金額で分けた一つのグループに対応します。
- **F55** (major, segment 300): 「各年齢での使われ方は変わりうる」 can mean that the manner or purpose of use varies. The second comparison holds the age mix fixed and lets the spending rate at each age vary.  
  Proposed fix: 薄い灰色の線は、2013–16年のコインの年齢構成を固定し、年齢ごとの使用率だけが変わるとした場合の値を示します。

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Japanese citation title drops the study period and changes how much bitcoin moved into how often coins moved. The summary in segment 101 also specifies a comparison that the English sentence leaves unstated.

- **F56** (critical, segment 101): The Japanese citation title omits 「2014–25年」, even though the dates remain in the English link text. 「頻繁に使われました」 also changes how much bitcoin moved into how often coins moved.  
  Proposed fix: [2014–25年、金額の大きいコインに含まれるビットコインのほうが多く使われましたが、近年はその差が縮まりました]
- **F57** (major, segment 101): 「コインの大きさごとにどれだけ動くか」 does not make clear that coins are grouped by the amount of bitcoin they contain and that the study measures how much bitcoin moves in each group.  
  Proposed fix: その研究は、コインの金額別に、どれだけのビットコインが動くかを測っています。
- **F58** (critical, segment 101): 「最近の少額のコインが以前の同じ年齢のコインより」 adds an explicit recent-versus-earlier comparison that this English sentence does not state. 「各年齢での使われ方」 can also suggest how coins are used rather than how often they are moved at each age.  
  Proposed fix: この研究は、すでに存在するコインの年齢と、各年齢でコインが使われる頻度とを切り分け、同じ年齢で比べると少額のコインがより頻繁に使われたことを見いだしています。
- **F59** (major, segment 105): 「最も小さい大きさのコインで動く量」 obscures both the grouping by bitcoin amount and what moved. The question contrasts how much bitcoin moved in the smallest coin-size groups with how often small coins were spent.  
  Proposed fix: 2022年より後に、最も少額の区分のコインでビットコインが以前より多く動くようになったことは、少額のコインがその年齢から予測されるよりも頻繁に使われていることと、同じ変化なのでしょうか？
- **F60** (critical, segment 105): The Japanese citation title omits the 2014–25 period and uses 「頻繁に使われました」, turning the amount moved into frequency. This blurs the distinction the question asks about.  
  Proposed fix: [2014–25年、金額の大きいコインに含まれるビットコインのほうが多く使われましたが、近年はその差が縮まりました]
- **F61** (major, segment 316): 「最初の検定実行」 specifies a formal statistical test, whereas “the first test run” identifies the first execution without specifying the type of test.  
  Proposed fix: タイムスタンプとテストを初めて実行した時点との前後関係
- **F62** (major, segment 317): 「最初の検定実行より後」 likewise makes the timing refer specifically to a formal statistical test, which the English does not specify.  
  Proposed fix: テストを初めて実行した時点より後
