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
