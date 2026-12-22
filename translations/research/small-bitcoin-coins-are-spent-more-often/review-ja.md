# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `606c6e2a977631bfbcc406d16a2f583eca511e56b8ba912059d3f05e6e2026a3`; 50785 tokens in, 14129 out; about $0.12.

## Verdict

Only after the fixes below. Several summaries blur the difference between how often coins were used and how much bitcoin was used. The translation also changes some comparisons, overstates what was known before testing, and gives an incorrect description of the older-coin chart’s scale in both copies of its alt text.

## Findings

- **F1** (critical, segment 2): 「多く使われました」can mean a larger amount of bitcoin was used, rather than that small coins were used more often. The standalone description also introduces「少額のコイン」without identifying them as pieces of bitcoin.  
  Proposed fix: 最近、ビットコインでは、少額のコインが2013–16年の同じ年齢のコインより頻繁に使われました。一方、使われたビットコインの量は減りました。その減少をコインの年齢でどこまで説明できるかは確定していません。
- **F2** (major, segment 5): The first body use of「コイン」does not say that it is a separate piece of bitcoin. 「すべてのコインの使用」also fails to make clear that the record covers every use, not that all coins have been used. The first explanation of「使用」should say that it means movement.  
  Proposed fix: ビットコインなら、その一部は確かめられます。コイン（ビットコインの一つ一つのかたまり）が使われるたびに、そのことが公開記録に残るからです。ここで「使われる」とは移動することで、必ずしも支払いを意味しません。
- **F3** (critical, segment 6): 「使われる量は、減りました」substitutes a drop in quantity for a slowdown in the pace of spending from bitcoin that already existed.  
  Proposed fix: すでに存在していたビットコインが使われるペースは確かに落ちましたが、使われなくなったわけではありません。
- **F4** (major, segment 9): The standalone finding drops「Bitcoin」from the subject「small Bitcoin coins」. The later mention of bitcoin overall does not explicitly identify what the small coins are.  
  Proposed fix: <b>最近、ビットコインでは、少額のコインが2013–16年の同じ年齢のコインより頻繁に使われています。全体で使われるビットコインの量は減っていますが、少額のコインで逆の傾向が見られる理由は確定していません。</b>
- **F5** (critical, segment 12): 「多く使われています」can be read as a finding about the amount used, not the frequency of use. The standalone bullet also drops「Bitcoin」from「small Bitcoin coins」.  
  Proposed fix: 最近、ビットコインでは、少額のコインが2013–16年の同じ年齢のコインより頻繁に使われています。一方、全体で使われるビットコインの量は減っています。少額のコインで逆の傾向が見られる理由は確定していません。
- **F6** (critical, segment 13): 「最近は、その約三分の二」can make the recent figure sound like two thirds of the bitcoin that existed in 2016–17. The denominator is the bitcoin that existed in the respective period.  
  Proposed fix: 2016–17年には、一年間に使われたビットコインの量は、当時存在していたビットコインのほぼ全量に相当しました。最近は、その時期に存在するビットコインの量の約三分の二に相当します。
- **F7** (critical, segment 14): 「おそらく、約半分はそうです」makes half sound probable. The English presents it as a possibility and then explicitly calls it a hint.  
  Proposed fix: 使われるペースが落ちたのは、単にコインが古くなったからでしょうか。低下の約半分は、そうかもしれません。これは手がかりであり、証明ではありません。
- **F8** (critical, segment 15): 「余裕のないもの」does not clearly convey that the evidence is weak. 「偶然を除く」can also sound as if the check removes chance from the data rather than checks whether chance could account for the result.  
  Proposed fix: 少額のコインに関する結果を支える証拠は弱く、偶然で説明できる可能性を退けるためのチェックを、ぎりぎり通過したにすぎません。
- **F9** (critical, segment 21): 「大部分だとは確定していません」can mean that a large majority has not been established, leaving open the impression that more than half has been established. The English does not establish a majority.  
  Proposed fix: すでに存在するビットコインについては、コインが古くなったことが動きの鈍化の一因ですが、鈍化の過半を説明できるかどうかは確定していません。
- **F10** (critical, segment 23): The standalone chart title omits Bitcoin, and「多く使われています」can point to a greater quantity used rather than more frequent use. It also leaves the comparison group less explicit than the finding it labels.  
  Proposed fix: ビットコインでは、作られてから二年たった少額のコインが、2013–16年の同じ年齢のコインより最近のほうが頻繁に使われています
- **F11** (major, segment 24): In the standalone subtitle,「コインの大きさ」can be read as a physical size. The groups instead describe how much bitcoin each coin contains.  
  Proposed fix: コインに含まれるビットコインの量別に、2013–16年と比べて使われる頻度がどれだけ高いかを示します
- **F12** (critical, segment 48): 「すでに存在していたビットコインの量に対し」does not clearly state that the yearly amount used is divided by the amount already in existence. It can be read as a comparison of two totals rather than a per-bitcoin rate.  
  Proposed fix: すでに存在していたビットコイン1 BTC当たり、一年にどれだけのビットコインが使われたかを示します。2012–26年。二つの比較を含みます。
- **F13** (major, segment 52): 「年齢は 2013–16年のまま」suggests that individual coins’ ages were frozen. The comparison holds the distribution of ages constant.  
  Proposed fix: 年齢構成を 2013–16年と同じにした場合
- **F14** (major, segment 57): 「年齢は 2013–16年のまま」does not identify the quantity held fixed as the age distribution rather than the age of each coin.  
  Proposed fix: 年齢構成を 2013–16年と同じにした場合
- **F15** (major, segment 64): 「年齢を固定」can mean fixing individual coins’ ages rather than fixing the age distribution used in the comparison.  
  Proposed fix: 年齢構成を固定
- **F16** (critical, segment 66): 「それらのコインの量」can mean the number of coins. The denominator is the amount of bitcoin those coins contained, not a coin count.  
  Proposed fix: 既存のコインから一年に使われたビットコインの量を、それらのコインに含まれていたビットコインの総量で割った値。
- **F17** (major, segment 69): In「ウォレットがトランザクションの残りを戻す方法（おつりと呼ばれます）」, the parenthesis appears to name the method of returning the remainder. The remainder itself is called change.  
  Proposed fix: ウォレットがトランザクションの残り（おつり）を戻す方法の変化は、その一例です。
- **F18** (major, segment 78): 「チェーン」appears without the required first-use gloss, so a general reader may not connect this limitation to Bitcoin’s public record.  
  Proposed fix: チェーン（ビットコインの公開記録であるブロックチェーン）からは、誰かがどれだけの期間ビットコインを保有していたかは分かりません。
- **F19** (critical, segment 79): The heading replaces「not a blind test」with a statement about prediction. In the body,「結果を知らずに立てた予測ではありませんでした」can imply that the final result was already known; the disclosure is that the researchers had seen rough estimates.  
  Proposed fix: <b>検定はぎりぎりで通過し、データを事前に見ずに行った検定ではありません。</b>少額のコインの結果は、私たちが定めた検定をぎりぎりで通過しましたが、確立されているとは言えません。基準を選ぶ前に大まかな推定値を見ていたため、データから何も分からない段階で立てた予測ではありませんでした。
- **F20** (major, segment 84): 「もっと後の時期」drops the contrast between the first weeks and the later months of a coin’s first year.  
  Proposed fix: コインが作られてから最初の一年のうち、使われる時期は、最初の数週間から、その一年の後の数か月へと移ったのでしょうか？
- **F21** (major, segment 89): 「ビットコインがどれだけ速く動くか」replaces the source’s definition in terms of bitcoin changing hands with one that includes any movement. This is the distinction the FAQ then discusses.  
  Proposed fix: ほかで見かける<dfn>流通速度</dfn>（ビットコインの持ち主がどれだけ速く替わるかを示す指標）と同じものですか？
- **F22** (critical, segment 101): 「同じ年齢では少額のコインのほうが頻繁に」reads as a comparison between small and larger coins of the same age. The finding summarized here compares recent small coins with coins of the same age in an earlier period.  
  Proposed fix: この研究は、既存のコインの年齢構成と各年齢での使用頻度を切り分け、最近の少額のコインが、以前の同じ年齢のコインより頻繁に使われたことを見いだしました。
- **F23** (critical, segment 105): 「2022年以降」normally includes 2022, but「after 2022」excludes it. 「コインの動きが増えた」also leaves it unclear whether the increase concerns the amount moved or the frequency of movement.  
  Proposed fix: 2022年より後に、最も少額の区分のコインから動くビットコインの量が増えたことは、少額のコインが年齢から予測されるより頻繁に使われていることと、同じ変化なのでしょうか？
- **F24** (major, segment 118): The technical summary introduces「出力」without the glossary’s first-use form and「sats」without a unit gloss. Readers encounter the threshold here before the later definition.  
  Proposed fix: Use「出力（アウトプット）」at the first occurrence and「1,000 sats（satはビットコインの一億分の一）以上の出力」at the first sats threshold.
- **F25** (critical, segment 120): 「それより大きい出力は、ゼロと区別できませんでした」appears to compare the larger outputs themselves with zero. The quantity not distinguishable from zero is the difference in spending frequency relative to the age-based prediction.  
  Proposed fix: それより大きい出力では、年齢別の率から予測される使用頻度との差をゼロと区別できませんでした。
- **F26** (critical, segment 120): 「結果を見る前に基準を定めたものではありません」can imply that the thresholds were set after seeing the result of the frozen test. The English distinguishes earlier exploration from the subsequent run.  
  Proposed fix: 凍結した検定は一つ（P016c）で、基準を決める前に探索段階の推定値を見ていたため、データを事前に見ずに行った検定ではありません。
- **F27** (major, segment 125): 「コインベースのフラグ」introduces an unexplained loanword on first use. It does not tell a reader what the flag distinguishes in the snapshot comparison.  
  Proposed fix: 作成区間、大きさ、コインベース（各ブロックの最初に置かれる特別なトランザクション）で作られた出力かどうかに分けて比較しました。
- **F28** (critical, segment 126): The heading「結果を見る前に基準を定めたものではない」suggests the final result was seen before the thresholds were set. The body specifies that the series had been tabulated during exploration.  
  Proposed fix: <b>探索段階のデータを見たうえでの検定：</b>
- **F29** (critical, segment 134): 「立証されていません」adds a proof standard where the English says only that neither result is established.  
  Proposed fix: 「意味のある低下なし」（少なくとも 0.75）も「意味のある低下」も確立されていません。
- **F30** (major, segment 137): 「チェーン上で動いた金額全体」can be read as a monetary valuation rather than the volume of bitcoin moved on-chain. It also misses the fixed term「オンチェーン」for「on-chain」.  
  Proposed fix: <a href="https://www.nber.org/papers/w29396">Makarov and Schoar</a>（2021）は、オンチェーンで移動したビットコインの量のうち約 90% は、経済的に意味のあるトランザクションとは結び付いていないと推定しました。
- **F31** (major, segment 140): 「ライトニングネットワークのようなセカンドレイヤー」leaves both the named example and its layer unexplained at first use, obscuring what kind of payment the study misses.  
  Proposed fix: <b>対象外のもの。</b>1,000 sats未満のコインは対象外です。ライトニングネットワークのように、ビットコインのブロックチェーンの外で支払いを行う仕組み（セカンドレイヤー）での支払いも、この集計には現れません。
- **F32** (critical, segment 141): 「結果を見る前に基準を定めたものではありません」can suggest that the final result was already known. The disclosed limitation is that the researchers had looked at the main yearly figures during exploration.  
  Proposed fix: <b>データを事前に見ずに行った検定ではありません。</b>
- **F33** (major, segment 150): 「四半期ごとに記録しました」can suggest repeated recording rather than recording the quarter in which each output was used. The next sentence narrows「spending」to「使われた量」even though the extraction also supplies the output counts.  
  Proposed fix: <b>抽出：</b>すべてのトランザクションを一度走査しました。各出力について、作成された 1,000 ブロック幅の区間（各暦四半期の開始時点で正確に分割）、大きさ、使われた四半期を記録しました。この記録から、各四半期の期初ストックと、その四半期中の使用を集計します。
- **F34** (major, segment 182): 「バージョン 2 は…修正（2.1）、2.2 で加えた文献、2.3 で加えた…表を含みます」attributes the later additions to base version 2. The English says the current version 2.4 incorporates them.  
  Proposed fix: <b>バージョン：</b>このページはバージョン 2.4 です。四半期の開始時点の正確なデータに基づくバージョン 2 に、下記の修正（2.1）、2.2 で追加した文献、2.3 で追加した「代替設定でも残るもの」の表を反映したものです。
- **F35** (major, segment 184): 「四半期開始時点での所属」does not identify what was assigned or to what. Review finding 11 concerned which outputs belonged in the quarter-start stock.  
  Proposed fix: （指摘事項 17 件。指摘事項 11：四半期の期初ストックにどの出力が含まれるか）
- **F36** (critical, segment 188): 「一年に使われた量は…0.99から1.01に」makes the figures read as absolute amounts. They are yearly amounts used relative to the existing stock.  
  Proposed fix: それらを除くと、コインが古くなったことで説明される割合は0.539から0.542に変わります。既存のビットコインの量に対する年間使用量の比は、2016–17年には0.99から1.01に、2023–25年には0.63から0.64に変わります。
- **F37** (major, segment 198): The heading「少額のコインは以前より頻繁に使われている」does not identify the coins as pieces of bitcoin when read on its own.  
  Proposed fix: ビットコインでは、少額のコインが以前より頻繁に使われています
- **F38** (critical, segment 201): 「結果を知らずに立てた予測ではありませんでした」can imply that the researchers knew the final outcome when making the prediction. The English says that rough estimates were already available.  
  Proposed fix: この基準は大まかな推定値を見た後に選んだため、データから何も分からない段階で立てた予測ではありませんでした。
- **F39** (critical, segment 204): 「いま増えています」asserts an ongoing increase. The English title reports that these coins now contain more bitcoin than before, not that the increase is continuing.  
  Proposed fix: 四年以上使われていないコインに含まれるビットコインの量は、以前より多くなりました
- **F40** (critical, segment 206): 「数えているのはコイン」can suggest that the plotted percentages are shares of the number of coins. The chart shows shares of the amount of bitcoin; the last sentence only distinguishes coins from people.  
  Proposed fix: 対象はコインであり、人ではありません。
- **F41** (major, segment 213): 「既存のコインに含まれるビットコインの 2016年に 21%」is grammatically incomplete and obscures the denominator of the percentages.  
  Proposed fix: 4年以上経ったコインに含まれるビットコインは、既存のコインに含まれるビットコイン全体のうち、2016年には 21%、2025年には 39% を占めました。ラベルは2026年の値です。
- **F42** (critical, segment 214): 「数えているのはコイン」can misidentify the displayed percentages as coin counts rather than shares of the amount of bitcoin.  
  Proposed fix: 対象はコインであり、人ではありません。
- **F43** (critical, segment 234): 「以前より使われなくなっているか」can mean that coins of a given age are no longer used. The comparison asks whether they are used less often.  
  Proposed fix: この比較は、同じ年齢のコインが使われる頻度が以前より低くなったかどうかを示します。
- **F44** (major, segment 239): The standalone title names neither Bitcoin nor what「使われる量」is a quantity of. It can be read as a generic claim about spending.  
  Proposed fix: 使われるビットコインの量が減った分の37%から60%は、コインが古くなったことで説明できるかもしれません
- **F45** (major, segment 241): 「使われたビットコインの低下」does not name what declined. As standalone alt text, it does not clearly say that the chart estimates a share of the reduction in the amount used.  
  Proposed fix: すべての点は37%から60%の間にあります。これは、使われるビットコインの量が減った分のうち、コインが使われないまま長く経ったことで説明できるかもしれない割合です。
- **F46** (major, segment 246): 「開始期間」suggests when a run or observation period starts. The dots vary the reference period used for comparison.  
  Proposed fix: 点：三つの基準期間。網掛け：主分析の分け方での95%区間。
- **F47** (major, segment 247): 「使われたビットコインの低下」does not clearly identify the fall as a decline in the amount used, which is what the plotted percentages refer to.  
  Proposed fix: すべての点は37%から60%の間にあります。これは、使われるビットコインの量が減った分のうち、コインが使われないまま長く経ったことで説明できるかもしれない割合です。
- **F48** (major, segment 252): 「開始期間」does not identify the three periods as alternative reference periods.  
  Proposed fix: 点：三つの基準期間。網掛け：主分析の分け方での95%区間。
- **F49** (major, segment 253): 「起点期間」can be confused with the earlier of the two periods being compared. The chart varies the reference period used to calculate the age-based prediction.  
  Proposed fix: 各点は一回の実行を表します（三つの基準期間と、対象とするコインの三つの最小額の組み合わせです。最小額による違いはほとんどありません）。
- **F50** (major, segment 266): The heading does not identify Bitcoin, and「以前より使われている」can be read as more frequent use by coin count. The section describes the share of bitcoin used from older coins.  
  Proposed fix: 古いコインに含まれるビットコインは、以前より高い割合で使われています
- **F51** (critical, segment 268): 「数年間使われていない」describes bitcoin that is still unused, although the chart measures subsequent use. 「多く使われています」also leaves the comparison open to an absolute-amount reading instead of a share.  
  Proposed fix: 何年も使われていなかったビットコインが使われた割合は、以前より高くなりましたが、新しいビットコインほど高くはありません
- **F52** (critical, segment 270): 「グリッド線ごとに十ずつ上がります」describes an additive increase of ten units. The chart uses a tenfold step, as the chart notes make explicit.  
  Proposed fix: 目盛りの値は、目盛線を一つ上がるごとに十倍になります。
- **F53** (critical, segment 278): 「十ずつ上がります」describes an additive scale rather than a tenfold increase at each gridline.  
  Proposed fix: 目盛りの値は、目盛線を一つ上がるごとに十倍になります。
- **F54** (critical, segment 286): 「使われる頻度が低い」makes the vertical axis sound like a count-based frequency. It shows the annual share of the bitcoin amount used.  
  Proposed fix: 横軸は右に行くほどコインの年齢が高くなります。縦軸の値が低いほど、コインに含まれるビットコインのうち一年に使われた割合が小さかったことを示します。
- **F55** (critical, segment 299): The repeated chart title omits Bitcoin and uses「多く使われています」, which can be read as referring to the amount used rather than the frequency.  
  Proposed fix: <b>ビットコインでは、作られてから二年たった少額のコインが、2013–16年の同じ年齢のコインより最近のほうが頻繁に使われています。</b>
- **F56** (critical, segment 302): 「各年齢での使われる頻度の低下」substitutes a drop in count-based frequency for the second explanation of the amount-based result.  
  Proposed fix: 動くビットコインの量については、結果は、コインが古くなったという説明とも、各年齢のコインから使われるビットコインの割合が低下したという説明とも整合します。ただし、それぞれが低下のどれだけを説明するかは、証拠からは確定できません。
- **F57** (critical, segment 306): 「約半分で、不確実性は大きいままです」asserts the share is about half after saying it could not be settled. About half is the estimate, not an established share.  
  Proposed fix: その部分がどれほど大きいかは確定できませんでした。推定では約半分ですが、不確実性は大きいです。
- **F58** (critical, segment 308): 「以前より使われなくなっているのか」can mean that coins of a given age have ceased to be used. The English asks whether the frequency of use fell.  
  Proposed fix: ビットコインの台帳には、すべてのコインがいつ作られたかが記録されているため、ある年齢のコインが使われる頻度が以前より低くなったのか、コイン全体の年齢構成が高くなったのかを、別々に問うことができます。
- **F59** (major, segment 310): 「未解決の『約半分』に縮まりました」attaches the outcome label to the number. The correction lowered the estimate to about half and left the result unresolved.  
  Proposed fix: 最初の実行では、鈍化の大半はコインが古くなったことで説明されるという結果でした。しかし、各期初にどのコインが存在していたかを正確に数えると、その割合の推定値は約半分に下がり、判定は未解決となりました。
- **F60** (major, segment 360): 「金額ベース」can be read as weighting by a fiat price. This measure is weighted by the amount of bitcoin, as stated elsewhere on the page.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">既存ストックの使用速度（ビットコイン量ベース）</a> <span class="muted">（バージョン 1）</span>

## Could not verify

- The chart referred to in segment 234 as “Older coins explain part of the slowdown” has no supplied title with that wording. I could not verify the exact Japanese title the reference should use.
- The heading for the table cited in segment 182 as “What survives the alternatives” is not supplied, so I could not verify the required exact match to its Japanese heading.
- Segment 135 phrases the direction of the measurement change differently from the correction narrative in segments 94 and 187. The translation gives both values without saying which method replaced the other; I could not verify the intended direction from segment 135 alone.
