# Translation review: /ja/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6b053b470a755947d5396fc20cc43804ece9fa1ee0344de0585389ddb3c6a26b`; 40388 tokens in, 13266 out; about $0.21.

## Verdict

Only after the fixes below. The Japanese drops scope from several cited titles and can mislead readers about what is counted, what a threshold means, or what the evidence rules out.

## Findings

- **F1** (major, segment 2): 「数え方」 drops the promise to explain exactly how each measure is counted.  
  Proposed fix: 当サイトのビットコインの指標と主要な用語の意味を平易な言葉で説明し、各指標を具体的にどう数えるか、その限界、各項目の引用方法を示します。
- **F2** (major, segment 28): 「古いコインと新しいコインの割合を同じに保つ」 can mean making the two shares equal to each other, rather than keeping the age mix constant across years. The first prose use also lacks the required glosses for 「コイン」 and 「使用」.  
  Proposed fix: ビットコインの個々のまとまりを「コイン」と呼びます。「使用」とは記録上でコインが移動したことで、誰かへの支払いとは限りません。この方法では、年ごとにコインの年齢構成を同じにそろえて、使用率を公平に比べます。こうすると、古いコインが増えただけで使用が減ったように見えることはありません。
- **F3** (major, segment 30): 「加齢のみ」 sounds like individual coins ageing, rather than a calculation that changes only the shares of coins in the age bands. The same label appears in segment 198.  
  Proposed fix: 「年齢構成の変化のみ」は、各年齢帯の使用率が 2013–16 年の水準のままで、年齢構成だけが変わったとすれば見られるはずの使用です。
- **F4** (major, segment 43): 「コインの時期を割り当てる」 does not tell the reader what event is being dated: the creation of a coin.  
  Proposed fix: コインが作られた時点を簡便に見積もる方法です。当サイトのコイン使用に関する研究で最初に使い、その後、別の方法に置き換えました。
- **F5** (critical, segment 45): 「その直後」 can refer to the bin rather than the quarter boundary, changing which outputs were put into the starting stock. This is also the first occurrence of 「出力」 and lacks the required 「アウトプット」 gloss.  
  Proposed fix: 最初のスキャンでは、「すべての出力（アウトプット）が、それぞれの 1,000 ブロック区間（ビン）の先頭で作られたとみなしました（四半期の境目をまたぐビンでは、四半期が始まった直後に作られた出力も、その四半期の期首残高に含めました）」。公表した版では、四半期の境目をまたぐビンは、その境目ちょうどで分割しています。
- **F6** (critical, segment 100): 「ビットコインの大部分」 omits “its” and can be read as most bitcoin overall. The comparison concerns only the bitcoin in that coin.  
  Proposed fix: おつりがあると、そのコインに含まれていたビットコインの大部分が同じ持ち主のもとに残る場合でも、そのコインは使用済みとして数えられます。
- **F7** (critical, segment 102): The Japanese title replaces “In 2014–25” with 「この期間」, leaving the dates only in the English. 「大きなコインほど多く」 also implies a graded size relationship rather than the stated comparison between larger and smaller coins.  
  Proposed fix: [2014–25 年には、金額の大きいビットコインのコインは少額のコインよりも高い割合で使われましたが、最近はその差が縮まりました]
- **F8** (major, segment 105): 「平穏日」 looks like a separate technical category rather than the 「穏やかな日」 defined in segment 79.  
  Proposed fix: 区分 C1（穏やかな日でのチェック）
- **F9** (major, segment 106): The link label uses 「平穏日」 instead of the defined term 「穏やかな日」.  
  Proposed fix: 区分 C1（穏やかな日でのチェック）へのリンク
- **F10** (major, segment 108): 「答えがそれまでと同じ年になった」 can sound as though the answer came out in the same calendar year. C1 means the two counts identified the same year.  
  Proposed fix: C1 は、数え直して得られた年が、前の集計で得られた年と同じだったことを意味します。
- **F11** (major, segment 110): 「平穏日に、それ以降のすべての年が『ドルが上回る』になる」 obscures that the data are restricted to calm days and that the dollar leads in every year from the identified year onward. 「平穏日」 also breaks the link to the glossary definition.  
  Proposed fix: プロトコルの修正の「ページのルール」では、「C1: Y_calm は Y_frozen に等しい」とは、「逆転の年は、穏やかな日を使った集計で確認されたものとして述べてよい」という意味です。Y_frozen は、凍結したプロトコルに従った検定が示す逆転の年です。Y_calm は、穏やかな日だけで集計したとき、その年以降は毎年「ドルが上回る」となる最初の年です。ほかの区分は、C2（穏やかな日だけで見ると逆転が早い）、C3（穏やかな日だけで見ると逆転が遅いか、逆転がない）、C4（特定できない）です。
- **F12** (major, segment 115): 「コイン：出力（アウトプット）」 does not name Bitcoin, as required for a heading containing 「コイン」. It can read as a definition of coins in general.  
  Proposed fix: ビットコインのコイン（出力）
- **F13** (major, segment 116): 「コイン：出力（アウトプット）へのリンク」 does not identify Bitcoin and should name the same entry as the corrected heading.  
  Proposed fix: ビットコインのコイン（出力）へのリンク
- **F14** (major, segment 118): 「ウォレットは、たいてい複数のコインからなります」 says a wallet is made up of coins. The English says a wallet usually holds several coins.  
  Proposed fix: 通常、一つのウォレットには複数のコインが入っています。
- **F15** (major, segment 120): 「1,000 sats 未満」 uses an unexplained unit in a study exclusion rule. This is the first use of sats on the page.  
  Proposed fix: 当サイトの研究では、1,000 sats 未満のコインは除いています。sat はビットコインの単位で、ビットコインの一億分の一です。
- **F16** (major, segment 127): 「コインのサイズ区分（ドル）」 does not identify Bitcoin and can suggest physical size before the reader reaches the definition.  
  Proposed fix: ビットコインのコインの金額区分（ドル換算）
- **F17** (major, segment 128): 「コインのサイズ区分（ドル）へのリンク」 retains the ambiguity of the heading and does not identify Bitcoin.  
  Proposed fix: ビットコインのコインの金額区分（ドル換算）へのリンク
- **F18** (major, segment 136): 「値動きの大きい日」 narrows “a busy day” to a day with large price swings. The English does not make large swings a condition.  
  Proposed fix: 日々の終値を使うため、市場の動きが活発な日には、境界に近いコインが別の区分に入ることがあります。
- **F19** (critical, segment 146): 「10,000 sats 以上で数えた」 can be read as an amount cutoff rather than the increment used to test roundness. 「見出しの結果の隣」 adds “result” to “headline,” and 「傾向は変わりません」 says the trend is unchanged rather than that it still holds.  
  Proposed fix: 「ビットコインでのきりのよさを判定する刻み幅が 10,000 sats 以上の場合に限り、ドルの優位が成り立ちます。1,000 sats 刻みでの結果は見出しのそばに示します。傾向についての結論は維持されます。」
- **F20** (major, segment 148): 「ページはこの区分を……として読みます」 makes the page do the reading and obscures how the study presents the result. This sentence needs to state the distinction between a check on explored data and held-out confirmation directly.  
  Proposed fix: その研究ではデータをすでに探索していたため、研究ページでは、この区分を、まだ使っていないデータを取っておいて行う確認ではなく、事前に定めたチェック（すでに探索したデータに対する）として扱います。
- **F21** (critical, segment 156): 「どれだけ使われるか」 leaves open whether the numerator is the number of coins or the amount of bitcoin. 「サイズ帯が保有する」 also treats the size category as a holder.  
  Proposed fix: あるサイズ帯で一年間に使われたコインの個数を、そのサイズ帯にあるコインの個数と比べたものです。
- **F22** (major, segment 158): 「そのサイズ帯が毎日保有した」 presents a size category as a holder. The denominator is based on the daily count of unspent coins in the band, not holdings attributed to an owner.  
  Proposed fix: 一年あたりに使い切られたコインの個数を、同じサイズ帯の未使用コインの日ごとの個数について、年ごとに平均してから各年の平均をさらに平均した値で割ります。
- **F23** (critical, segment 164): 「この期間」 drops 2014–25 from the Japanese title, and 「大きなコインほど多く」 adds a graded size relationship.  
  Proposed fix: [2014–25 年には、金額の大きいビットコインのコインは少額のコインよりも高い割合で使われましたが、最近はその差が縮まりました]
- **F24** (major, segment 177): 「あり得ました」 describes a possible event rather than what the miners could do together. 「実際にそうなった」 asks whether it happened, not whether the miners did it.  
  Proposed fix: [ビットコインのマイナーが協力すれば、ブロックの追加を遅らせることは可能でした。実際にそうしたのでしょうか。]
- **F25** (major, segment 186): 「手数料は率として測ります」 does not name the fixed measure 「手数料率」, and 「ブロック領域」 can sound like a region of a block rather than the space a transaction takes up.  
  Proposed fix: 手数料は手数料率で測ります。手数料率は、トランザクションが占めるブロックスペース一単位あたりに支払われた sats の額（仮想バイトあたりの sats）です。
- **F26** (critical, segment 188): 「いくらまで支払うつもりだったか」 refers to intended payment, not how much the sender would have been willing to pay. This changes the stated limitation.  
  Proposed fix: 送り手がいくらまでなら支払ってもよいと考えていたかは、記録からは分かりません。
- **F27** (major, segment 193): 「使用の速さ」 suggests how quickly use occurs or completes. The measure is how often bitcoin was used with the age mix fixed.  
  Proposed fix: コインの年齢構成を固定したビットコインの使用率
- **F28** (major, segment 194): 「使用の速さへのリンク」 repeats the speed-versus-rate ambiguity in the heading.  
  Proposed fix: コインの年齢構成を固定したビットコインの使用率へのリンク
- **F29** (major, segment 198): 「加齢のみ M」 suggests individual ageing rather than a change in the mix of age bands, while 「実際 A」 does not identify A as the observed measure.  
  Proposed fix: プロトコルでは、「構成固定 F（基準期間の年齢構成 × 当該四半期のハザード）」を、「実測値 A」および「年齢構成の変化のみ M（当該四半期の年齢構成 × H）」と並べています。ここで用いるのは「基準期間のハザード H と基準期間の年齢構成」です。ハザードとは、一つの年齢帯の使用率です。
- **F30** (major, segment 208): 「結果を左右する検定」 suggests that the test influences the result. “The test that counts” is the test whose result is used.  
  Proposed fix: 研究の結果として採用する検定を実行する前に、書き留めて固定しておく検定の計画です。
- **F31** (major, segment 214): 「実際にそうなった」 asks whether the slowdown happened rather than whether the miners acted together to slow Bitcoin down.  
  Proposed fix: [ビットコインのマイナーが協力すれば、ブロックの追加を遅らせることは可能でした。実際にそうしたのでしょうか。]
- **F32** (major, segment 229): 「実際にそうなった」 drops the miners as the agents of the possible slowdown.  
  Proposed fix: [ビットコインのマイナーが協力すれば、ブロックの追加を遅らせることは可能でした。実際にそうしたのでしょうか。]
- **F33** (critical, segment 235): 「最後のブロックの時刻」 can mean when the block actually arrived. The measure uses the time written in the block, which the glossary distinguishes from actual time.  
  Proposed fix: 二週間の区切りの最後のブロックに記録された時刻が、予想される時刻よりどれだけ遅かったかを示します。
- **F34** (major, segment 243): 「実際にそうなった」 asks about an event instead of the miners' joint action.  
  Proposed fix: [ビットコインのマイナーが協力すれば、ブロックの追加を遅らせることは可能でした。実際にそうしたのでしょうか。]
- **F35** (major, segment 247): 「一致率」 normally means a rate of agreement. The rate being matched here is the currency's exchange rate.  
  Proposed fix: 為替レートに連動する対照（プラシーボ通貨）
- **F36** (major, segment 248): 「一致率ヌル」 names the wrong kind of rate in the link label.  
  Proposed fix: 為替レートに連動する対照（プラシーボ通貨）へのリンク
- **F37** (critical, segment 252): 「その通貨自身の率」 does not identify the exchange rate, and 「きりのよい数が互いに近くに対応しない」 obscures the rule used to choose the constants: a mapped round number must not land near another round number.  
  Proposed fix: プロトコルでは、「その通貨の為替レートに連動する 16 個の対照（その通貨自体の為替レート × 固定定数。きりのよい数を換算した値が、別のきりのよい数に近づかないように定数を選ぶ）」としています。実際の通貨でのきりのよい金額の超過分を、その通貨に対応する 16 個の対照それぞれで求めた同じ指標と比べます。
- **F38** (critical, segment 256): The Japanese title drops the concrete example “like $50”; the English link text is the only place it remains.  
  Proposed fix: [ビットコインの金額は、50 ドルのようなきりのよいドル建ての金額に合うのでしょうか。]
- **F39** (major, segment 259): 「使用時の平均年齢」 can be read as the average age of the users. The measure is elapsed time since the coins were created.  
  Proposed fix: ビットコインのコインが使われるまでの平均日数
- **F40** (major, segment 260): 「使用時の平均年齢へのリンク」 carries the same ambiguity about whose age is being measured.  
  Proposed fix: ビットコインのコインが使われるまでの平均日数へのリンク
- **F41** (major, segment 262): 「何日たっていたか」 leaves the starting point unstated. The English measures how many days the coins had existed.  
  Proposed fix: コインが作られてから使われるまでに、平均して何日たったかを示します。
- **F42** (critical, segment 270): 「この期間」 drops 2014–25 from the Japanese title, and 「大きなコインほど多く」 adds a graded size relationship.  
  Proposed fix: [2014–25 年には、金額の大きいビットコインのコインは少額のコインよりも高い割合で使われましたが、最近はその差が縮まりました]
- **F43** (major, segment 282): 「実際にそうなった」 asks whether a slowdown happened, not whether the miners caused it together.  
  Proposed fix: [ビットコインのマイナーが協力すれば、ブロックの追加を遅らせることは可能でした。実際にそうしたのでしょうか。]
- **F44** (critical, segment 291): 「H1 は除外、H2 も除外」 can mean the hypotheses were left out of the analysis rather than ruled out by its result.  
  Proposed fix: 「H1 を排除、H2 を排除」
- **F45** (critical, segment 315): 「10,000 sats ちょうどの区切り」 can be read as exactly 10,000 sats rather than an exact multiple of 10,000 sats.  
  Proposed fix: 金額が 10,000 sats の整数倍になっているコインの割合です。たとえば、ちょうど 50,000 sats や 120,000 sats です。sat は、ビットコインの一億分の一です。
- **F46** (major, segment 331): 「偶然分の代わりとして差し引きます」 does not clearly say that the subtracted share estimates the share due to chance.  
  Proposed fix: 基準額から 3–5% 離れた範囲にあるコインの割合の半分を、偶然に該当する割合の目安として差し引きます。
- **F47** (major, segment 354): 「金額が一つまたは二つのトランザクション」 can be parsed as one or two transactions. There is one transaction, containing one or two outputs.  
  Proposed fix: 出力が一つか二つあるトランザクションです。つまり、一つのトランザクションについて、ビットコインのネットワークに一つか二つの金額が記録されます。きりのよい金額に関する主な数値は、こうしたトランザクションを使って算出しています。
- **F48** (critical, segment 372): 「この期間」 drops 2014–25 from the Japanese title, and 「大きなコインほど多く」 adds a graded size relationship.  
  Proposed fix: [2014–25 年には、金額の大きいビットコインのコインは少額のコインよりも高い割合で使われましたが、最近はその差が縮まりました]
- **F49** (major, segment 384): 「実際にそうなった」 asks about the slowdown rather than the miners' joint action.  
  Proposed fix: [ビットコインのマイナーが協力すれば、ブロックの追加を遅らせることは可能でした。実際にそうしたのでしょうか。]
- **F50** (major, segment 387): 「個数ベースの使用率（既存のコイン）」 leaves a heading containing 「コイン」 without the required Bitcoin reference.  
  Proposed fix: 既存のビットコインのコインの使用率（個数ベース）
- **F51** (major, segment 388): The link label 「個数ベースの使用率（既存のコイン）へのリンク」 does not identify Bitcoin and should match the corrected heading.  
  Proposed fix: 既存のビットコインのコインの使用率（個数ベース）へのリンク
- **F52** (critical, segment 390): 「すべてのコインを同じ一つとして数えます」 can mean that all coins together count as one. Each coin counts once, with equal weight.  
  Proposed fix: 金額の大小にかかわらず、各コインを一枚として数えます。
- **F53** (major, segment 401): 「価値ベース」 can suggest market value converted to money. This rate weights coins by their amounts of bitcoin, and the heading omits Bitcoin despite using 「コイン」.  
  Proposed fix: 既存のビットコインのコインの使用率（ビットコイン量ベース）
- **F54** (major, segment 402): 「価値ベースの使用率（既存のコイン）へのリンク」 does not distinguish the amount of bitcoin from market value.  
  Proposed fix: 既存のビットコインのコインの使用率（ビットコイン量ベース）へのリンク
- **F55** (major, segment 404): 「大きいコインは小さいコインより重く扱われます」 sounds like physical size or weight rather than a higher statistical weight because the coin contains more bitcoin.  
  Proposed fix: ビットコインの量が多いコインほど、この計算での重みが大きくなります。
- **F56** (major, segment 418): 「小さすぎて問題にならない」 suggests that an effect is harmless or unproblematic. The label means the measured effect is below the threshold for what the study considers important.  
  Proposed fix: 検定結果を表す平易なラベルです。私たちの検定の基準を満たした、判断できなかった、または重要とみなすには小さすぎた、のいずれかです。
- **F57** (major, segment 433): 「時間をかけた移行、ショック、層、体制」 makes the listed phenomena sound as though they are slow or take time. “Over time” gives the research area's scope; it does not say shocks take time.  
  Proposed fix: 貨幣の進化：「時の経過に沿って見る移行、ショック、層、体制。」
- **F58** (major, segment 443): 「最も安い十分の一」 and 「最も高い十分の一」 can be read as groups ranked by total fee. 「領域に対して支払った料率」 does not clearly say the comparison is the fee per unit of block space.  
  Proposed fix: 二週間について、ブロックスペース一単位あたりの支払額が安い側の十分の一、真ん中、高い側の十分の一にあたるトランザクションの手数料率です。
- **F59** (major, segment 445): 「ブロック領域」 can suggest a particular region of a block. The virtual byte is a unit of 「ブロックスペース」, the capacity a transaction uses.  
  Proposed fix: 手数料率は、ブロックスペースの単位である仮想バイトあたりの sats で表します。
- **F60** (major, segment 458): 「サイズ帯が……使った」 and 「サイズ帯が保有する」 turn a category of coins into an actor that spends and holds bitcoin.  
  Proposed fix: あるサイズ帯のコインから一年間に使われたビットコインの量を、そのサイズ帯に含まれるビットコインの量で割ったものです。値が 10 なら、そのサイズ帯に含まれる量の十倍にあたるビットコインが使われたことを意味します。
- **F61** (major, segment 460): 「サイズ帯が毎日平均して保有した」 and 「サイズ帯が平均保有額の十倍を使った」 describe a size band as a holder and spender. The denominator is the average daily stock of bitcoin in the band.  
  Proposed fix: そのサイズ帯のコインから一年間に使われた sats の量を、そのサイズ帯の日ごとの残高の平均（sats）で割ります。回転率が 10 なら、平均残高の十倍にあたる量が使われたことを意味します。各コインが十回動いたという意味ではありません。
- **F62** (critical, segment 466): 「この期間」 drops 2014–25 from the Japanese title, and 「大きなコインほど多く」 adds a graded size relationship.  
  Proposed fix: [2014–25 年には、金額の大きいビットコインのコインは少額のコインよりも高い割合で使われましたが、最近はその差が縮まりました]

## Could not verify

- The linked Japanese study pages, methods pages, and protocols were not supplied, so I could not verify that their published Japanese titles, headings, and result labels match the wording quoted on this glossary page, including 「方法と全結果」 and the outcome examples in segment 291.

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. Several segments change what the measures count or compare: fee amounts become counts of fees, coins newly below a cost threshold appear to cross above it, and a percentile weighted by block space reads like a boundary at a physical position in a block.

- **F63** (major, segment 193): 「コインの大きさ別」 does not name Bitcoin or make clear that the groups are by monetary value. 「保有の割合」 also leaves the denominator unclear.  
  Proposed fix: ビットコインのコインの金額別：手数料総額に占める割合 ÷ 保有総額に占める割合<a class="perm" href="#fee-share-to-held-share-ratio" aria-label="Link to Fee share to held share, by coin size">#</a>
- **F64** (major, segment 194): The accessible label repeats 「コインの大きさ」 and 「保有の割合」 without identifying Bitcoin or the denominator.  
  Proposed fix: 「ビットコインのコインの金額別：手数料総額に占める割合 ÷ 保有総額に占める割合」へのリンク
- **F65** (critical, segment 196): 「ビットコイン100枚につき1枚を保有」 makes the coins the holders and treats the bitcoin share as a count of whole coins. 「手数料でも100件につき1件」 counts fee events rather than a share of total fees. 「予想できます」 also loses the tentativeness of “you might expect.”  
  Proposed fix: あるグループのコインがビットコイン全体の量の100分の1を占めるなら、手数料総額に占めるそのグループの割合も100分の1だと思うかもしれません。この数値は、手数料総額に占める実際の割合が、その予想の何倍だったかを示します。100なら100倍です。
- **F66** (critical, segment 198): 「それらのコインが保有されているビットコイン全体に占める割合」 does not specify that the denominator uses the amount of bitcoin contained in those coins, not their number.  
  Proposed fix: 暦年ごとに、その年のトランザクションの手数料総額のうち、0.01 ビットコイン未満のコインに割り当てられた分の割合を求めます。それを、保有されているビットコインの総量のうち、それらのコインに含まれる量が占める割合で割ります。各トランザクションの手数料は、そこで使われた各コインの金額に比例して配分します。保有額は各ブロックの終了時点で集計し、その年の平均を取ります。
- **F67** (major, segment 200): The inline formula has been translated despite the preservation requirement. In particular, 「コインに保有された価値」 obscures that the formula uses the value contained in those coins.  
  Proposed fix: <code class="f">R = (fees assigned to coins under 0.01 BTC ÷ all fees) ÷ (time-weighted value held in coins under 0.01 BTC ÷ all value held)</code>
- **F68** (major, segment 202): 「使われた分を数え」 can read as counting the quantity of bitcoin used. The contrast is between fees associated with coins when they are used and the amount of bitcoin present while coins sit unused.  
  Proposed fix: コインは所有者ではなく、手数料はトランザクションに属します。手数料の側ではコインが使われたときの手数料の配分を集計し、保有の側では使われずに残っているビットコインの量を集計します。そのため、この比は一人あたりの手数料負担を表すものではありません。
- **F69** (critical, segment 204): 「価値よりはるかに多くの手数料を負担している」 says that the fees exceed the coins' value and makes the coins bear the cost. The comparison is between two shares. The cited study's English title is also missing.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [ビットコインでは、少額のコインに割り当てられた手数料の割合が、それらのコインが保有総額に占める割合をはるかに上回ります]
- **F70** (major, segment 312): 「明らかになったマルチシグの割合」 can be read as the proportion of all multisig locks that were revealed. The measure is the share of single-coin spends that revealed a multisig lock. The heading also does not identify Bitcoin or monetary size.  
  Proposed fix: ビットコインのコインの金額別：単独使用で複数の鍵を指定するロック（マルチシグ）が見えた割合<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F71** (major, segment 313): The accessible label repeats 「明らかになったマルチシグの割合」, leaving unclear what the rate is a share of.  
  Proposed fix: 「ビットコインのコインの金額別：単独使用で複数の鍵を指定するロック（マルチシグ）が見えた割合」へのリンク
- **F72** (major, segment 317): 「大きさの帯」 and 「単独のコインの使用」 obscure the grouping by monetary value and the restriction to spends that use one coin on its own. 「使用は一回ずつ数えます」 does not clearly identify each spend as one observation.  
  Proposed fix: 期間と金額帯ごとに、コインが単独で使われた事例のうち、使用時に明らかになったロックを、研究で用いた凍結済みの分類器がマルチシグ（2-of-2、2-of-3、その他の m-of-n の型）に分類した事例の割合を求めます。金額帯はコインのビットコイン建ての金額で分けます。0.01 未満、0.01 から 0.1、0.1 から 1、1 から 10、10 から 100、100 以上です。使用一回につき一件と数えます。
- **F73** (major, segment 319): The inline formula has been translated. 「マルチシグが明らかになった帯 b」 can also attach the revelation to the band rather than to the individual spends in that band.  
  Proposed fix: <code class="f">share(b, era) = single-coin spends in band b revealing multisig ÷ single-coin spends in band b</code>
- **F74** (critical, segment 321): 「最も大きくなります」 reads as a predicted increase rather than a limitation most relevant to the named period. 「保有そのものではなく」 also leaves unclear that a coin is not the same unit as a holder's holdings.  
  Proposed fix: 読み取るのは記録されたロックの条件であり、実際の署名に何本の鍵が使われたかではありません。Taproot によってマルチシグでの使用が見えなくなることがあり、その影響が最も大きかったのは 2023 年から 2025 年です。一つのコインは、保有者ごとの保有分とは別の単位です。観察できるのは使われたコインだけです。
- **F75** (critical, segment 323): 「より多くの鍵が必要」 changes how many keys the lock specifies into how many keys are required to authorize a spend. Those counts can differ. 「大きなコイン」 also leaves the basis for size unclear.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [金額の大きいビットコインのコインでは、ロックに指定されている鍵の本数が多いのでしょうか]
- **F76** (major, segment 326): 「切りのいい金額（偶然分を除いたもの）」 sounds like a monetary amount adjusted for chance. It is the share of coins near a round amount that is adjusted.  
  Proposed fix: ある通貨で切りのよい金額に近いビットコインのコインの割合（偶然分を差し引いた値）<a class="perm" href="#round-in-currency-net" aria-label="Link to Round in a currency (net of chance)">#</a>
- **F77** (major, segment 327): The accessible label calls the measure 「切りのいい金額」 rather than the chance-adjusted share of coins near such an amount.  
  Proposed fix: 「ある通貨で切りのよい金額に近いビットコインのコインの割合（偶然分を差し引いた値）」へのリンク
- **F78** (critical, segment 329): 「偶然だけで生じる数」 reads as an actual number caused by chance. The study subtracts an expected count, not a count of coins identified as coincidental.  
  Proposed fix: 数えたコイン100枚あたり、ある通貨で切りのよい金額（500や5,000など）に近いコインの枚数から、偶然だけでも見込まれる枚数を差し引いた値です。
- **F79** (critical, segment 331): 「1、2、2.5、5 × 10ⁿ 単位」 can be read as multiplying only 5 by 10ⁿ. Also, 「切りのいい数字の 1% 以内にあるコイン」 fails to state clearly that the 1% test is on the coin's converted monetary amount.  
  Proposed fix: 通貨と金額帯ごとに、その日の価格で換算した金額が、切りのよい金額（1、2、2.5、5 のいずれかに 10ⁿ を掛けた通貨単位数）から 1% 以内にあるコインの数を求めます。そこから偶然だけで見込まれる数を引き、対象となるコイン全体に対する割合で表します。ドル以外の通貨では、ドル換算で切りのよい金額に近いコインや、0.001 ビットコインの切りのよい倍数に近いコインを先に除きます。
- **F80** (major, segment 333): The inline formula has been translated. 「日と切りのいい点について」 and 「対象の出力」 make the scope of the sum and the denominator less clear.  
  Proposed fix: <code class="f">Σ over days and round points (near(±1%) − background(3–5% either side) × usable near ÷ background width) ÷ eligible outputs</code>
- **F81** (critical, segment 335): 「ドルに似た金額」 omits the operative condition: the amounts are close to round dollar amounts. 「各通貨の窓」 also obscures which part of the tested range the chance estimate corrects for.  
  Proposed fix: 数えているのはコインであり、支払いではありません。これは偶然だけで見込まれる数を上回る分であり、当サイトが特定したコインの枚数ではありません。ドル換算で切りのよい金額に近いコインを除くと、各通貨で判定に使う金額範囲の一部が対象外になります。偶然だけで見込まれる数の推定では、その分を補正します。
- **F82** (major, segment 393): 「加えるコスト」 does not tell the reader what the coin is added to, and 「コインの持つ価値」 uses holding language for the coin itself. The heading also omits Bitcoin.  
  Proposed fix: トランザクションに入力として加える手数料が、コイン自体の金額を上回るビットコインのコインの割合<a class="perm" href="#share-of-coins-costing-more-than-they-hold" aria-label="Link to Share of coins costing more to add than they hold">#</a>
- **F83** (major, segment 394): The accessible label repeats 「加えるコスト」 without identifying the action or Bitcoin.  
  Proposed fix: 「トランザクションに入力として加える手数料が、コイン自体の金額を上回るビットコインのコインの割合」へのリンク
- **F84** (critical, segment 396): 「新たにその線を超える」 suggests that coin value crosses above the fee, the opposite of the measured condition. 「それらのコインが持つビットコイン全体に対する割合」 also obscures that the second share is an amount of bitcoin, not a coin count.  
  Proposed fix: 署名の種類と手数料率ごとに、コインの金額が、その種類の入力を一つトランザクションに加える手数料（手数料率に入力の仮想サイズを掛けたもの）以下であるコインの割合を求めます。ある一つのブロック時点の未使用のトランザクション出力の集合から数え、各計算ではすべてのコインに同じ固定手数料率を適用します。あわせて、ビットコイン全体の量のうち、それらのコインに含まれる量の割合も示します。また、すべてのコインを Taproot として評価した場合、または各コインをそれぞれの現在の種類で評価した場合と比べ、新たにコインの金額が追加手数料以下になるコインの割合も示します。
- **F85** (critical, segment 398): As in segment 396, 「新たにその線を超える」 suggests crossing the threshold in the wrong direction, and 「それらのコインが持つビットコイン全体に対する割合」 obscures the share of the total bitcoin amount.  
  Proposed fix: 署名の種類と手数料率ごとに、コインの金額が、その種類の入力を一つトランザクションに加える手数料（手数料率に入力の仮想サイズを掛けたもの）以下であるコインの割合を求めます。ある一つのブロック時点の未使用のトランザクション出力の集合から数え、各計算ではすべてのコインに同じ固定手数料率を適用します。あわせて、ビットコイン全体の量のうち、それらのコインに含まれる量の割合も示します。また、すべてのコインを Taproot として評価した場合、または各コインをそれぞれの現在の種類で評価した場合と比べ、新たにコインの金額が追加手数料以下になるコインの割合も示します。
- **F86** (major, segment 400): The inline formula's named expression and arguments have been replaced with 「割合(方式, 手数料率)」. Preserve the source inline code verbatim.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F87** (critical, segment 402): 「手数料は一つの固定価格」 says that the fee amount is fixed. The analysis fixes the fee rate; the fee amount still depends on the virtual size of the added input.  
  Proposed fix: 手数料率は一つの固定値を使います。
- **F88** (major, segment 404): The cited study's exact English title is missing. 「小さなコインが持つ価値」 also makes monetary size unclear and casts the coins as holders.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [ビットコインで新しい署名方式を使うと、ごく少額のコインの金額を上回る手数料がかかるのでしょうか]
- **F89** (major, segment 410): 「出力が一つまたは二つ」 replaces the source's plain-language reference to amounts with technical jargon. 「これを使っています」 also leaves it unclear whether the main figures use the transactions or the bitcoin pieces they create.  
  Proposed fix: 送り出すビットコインを、一つまたは二つの金額のまとまりとして作るトランザクションです。切りのよい金額に関する主な数値は、こうしたトランザクションを対象にしています。
- **F90** (major, segment 419): 「六承認への集中」 can be read as a concentration of approvals rather than a concentration of coin use around a confirmation milestone.  
  Proposed fix: ビットコインの六承認前後におけるコイン使用の集中（作成から六・七ブロック後）<a class="perm" href="#six-confirmation-bunching" aria-label="Link to Six-confirmation bunching">#</a>
- **F91** (major, segment 420): The accessible label 「六承認への集中」 does not say what activity is concentrated.  
  Proposed fix: 「ビットコインの六承認前後におけるコイン使用の集中（作成から六・七ブロック後）」へのリンク
- **F92** (major, segment 422): 「前後の年齢」 sounds like human age and does not clearly refer to coin-use counts at the surrounding numbers of blocks since creation.  
  Proposed fix: 作成から六ブロック後または七ブロック後に使われたコインの数が、その前後の経過ブロック数での使用枚数から見込まれる数をどれだけ上回ったかを、パーセントポイントで示します。
- **F93** (major, segment 424): 「年齢が五と八」 and 「プラセボ年齢の 4、9、10、11」 do not clearly identify the comparison and control values as numbers of blocks since a coin was created.  
  Proposed fix: 年ごと、または月ごとに、作成から六ブロック後と七ブロック後に使われたコインの数が、五ブロック後と八ブロック後の使用枚数から見込まれる数をどれだけ上回るかを求めます。そこから、作成から 4、9、10、11 ブロック後を対照として同じ方法で測った超過分を差し引きます。対照に使うのは、使用の集中が予想されない経過ブロック数です。
- **F94** (major, segment 426): The inline formula's mean operator has been rewritten as 「k = 4, 9, 10, 11 についての … の平均」. Preserve the source inline code verbatim.  
  Proposed fix: <code class="f">W = 100 × [ (n6 + n7) ÷ (n5^(2/3) n8^(1/3) + n5^(1/3) n8^(2/3)) − 1 ] − mean over k in 4, 9, 10, 11 of 100 × [ n_k ÷ e_k − 1 ]</code>
- **F95** (critical, segment 428): 「3 から 4 ポイント」 drops the percentage-point unit. 「2022 年から 2025 年にかけて … 低くなります」 can also read as a decline over time rather than a lower result under a different baseline during that period.  
  Proposed fix: 数えているのはコインの使用であり、誰かの判断ではありません。結果は基準の取り方に左右されます。2022 年から 2025 年の期間では、別の基準で求めた値は 3 から 4 パーセントポイント低い値でした。一者がコインを大規模に自動で使うだけでも、使用の集中が生じることがあります。コインの金額と支払いの金額は別です。
- **F96** (major, segment 452): The inline formula's operands and binning text have been translated, including 「切りのいい金額 × close_usd」. Preserve the source inline code verbatim.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F97** (major, segment 527): 「通常いくらの料率がかかったか」 blurs a fee rate with a total charge. 「安い側、中央、または高い側」 can also read as positions within a block rather than levels of the rate.  
  Proposed fix: ビットコインのブロック内のスペースを使うのに、二週間の典型的な手数料率がどれくらいだったかを、低め・中間・高めのいずれかについて示します。
- **F98** (critical, segment 533): 「ブロックスペース上の境界値」 reads as a boundary at a position in a block. The cutoffs are based on how much block space transactions occupy, so larger transactions receive more weight.  
  Proposed fix: 示しているのは、ブロックスペースに対して提示された手数料率であり、利用者が合計でいくら支払ったかではありません。低い方と高い方の境目は、トランザクションを手数料率の順に並べ、それぞれが占めるブロックスペースの大きさを基準に決めます。そのため、占めるスペースが大きいトランザクションほど重みが大きくなります。

## Minimal-diff review, 2026-12-28

Segments [2, 28, 30, 43, 45, 100, 102, 105, 106, 108, 110, 115, 116, 118, 120, 127, 128, 136, 146, 148, 156, 158, 164, 177, 186, 188, 193, 194, 196, 198, 204, 207, 208, 212, 222, 228, 243, 249, 257, 261, 262, 266, 273, 274, 276, 284, 296, 305, 312, 313, 314, 321, 323, 326, 327, 329, 331, 333, 335, 357, 373, 393, 394, 396, 398, 402, 404, 419, 421, 428, 442, 452, 468, 471, 472, 474, 485, 486, 488, 502, 517, 527, 529, 533, 542, 544, 550] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The translated study titles repeatedly omit the study period or specify a different subject from the one indicated by the link. Several glossary entries also change how a measure is calculated, what is counted, or what the evidence can establish.

- **F99** (major, segment 43): 「当サイトの使用に関する研究」 reads as a study of how this website is used, rather than the site's study of coin spending.  
  Proposed fix: コインの作成時期を割り当てる簡便な方法です。当サイトではコインの使用に関する研究で当初この方法を使い、その後、別の方法に置き換えました。
- **F100** (critical, segment 102): The Japanese title beginning 「金額の大きい」 omits 「2014–25」, the period of the finding. Keeping the dates in the English link does not supply them in the Japanese title.  
  Proposed fix: Replace the bracketed translation with [2014–25 年、ビットコインでは金額の大きいコインのほうが使用率が高かったものの、最近はその差が縮まりました].
- **F101** (major, segment 105): 「穏やかな日のチェック」 sounds like a check on days with calm weather or conditions generally, rather than a check restricted to days when Bitcoin's price was steady.  
  Proposed fix: Replace the heading text before the anchor with 「区分 C1（ビットコインの価格が安定していた日だけで行うチェック）」.
- **F102** (major, segment 106): 「穏やかな日のチェック」 does not identify the price condition in the link label.  
  Proposed fix: 区分 C1（ビットコインの価格が安定していた日だけで行うチェック）へのリンク
- **F103** (major, segment 110): 「穏やかな日」 obscures the price-based restriction used to confirm the crossover year and define the classes.  
  Proposed fix: Replace 「穏やかな日で確認された」 with 「ビットコインの価格が安定していた日だけで確認された」, 「穏やかな日だけで集計したとき」 with 「価格が安定していた日だけで集計したとき」, and 「穏やかな日では」 in C2 and C3 with 「価格が安定していた日だけで見ると」.
- **F104** (major, segment 136): 「区分が入れ替わる」 suggests that categories swap places. The English says an individual coin near a cutoff can move from one category to another.  
  Proposed fix: 日々の終値を使うため、市場の動きが活発な日には、境界に近いコインが別の区分に移ることがあります。
- **F105** (critical, segment 146): 「きりのよさを 10,000 sats 以上の単位で数えた」 does not clearly state what the threshold applies to. It is the increment used to classify coin amounts as round, not the unit in which the count is reported.  
  Proposed fix: Replace the first two sentences of the quoted consequence with 「ドルの優位は、ビットコイン建てで 10,000 sats 以上の刻み幅を使い、その整数倍に当たる金額をきりのよい金額として数えた場合に限り、成り立ちます。1,000 sats 刻みで数えた結果は、見出しのそばに示します。」
- **F106** (critical, segment 148): 「取っておいたデータでの確認」 does not say that the held-out data had not yet been used. That distinction is the reason the result is treated as a check on already explored data, not as held-out confirmation.  
  Proposed fix: その研究ではデータをすでに探索していたため、研究ページでは、この区分を、まだ使っていないデータを取っておいて行う確認ではなく、すでに探索したデータに対する事前に定めたチェックとして扱います。
- **F107** (critical, segment 158): 「さらに全年で平均した値で割ります」 explicitly averages the denominator across years before division. The ordinary reading of the English is to compute a ratio for each year and then average those ratios.  
  Proposed fix: 年ごとに、その年に使い切られたコインの個数を、その金額帯にある未使用コインの日ごとの個数の年平均で割ります。その比率を各年について平均します。
- **F108** (critical, segment 164): The Japanese title beginning 「金額の大きい」 omits the finding's 2014–25 period.  
  Proposed fix: Replace the bracketed translation with [2014–25 年、ビットコインでは金額の大きいコインのほうが使用率が高かったものの、最近はその差が縮まりました].
- **F109** (major, segment 177): 「ブロックの追加を遅らせる」 resolves the ambiguous “it” as block addition, whereas the link points to the timing of Bitcoin's mining-difficulty adjustment.  
  Proposed fix: Replace the bracketed translation with [ビットコインのマイナーが協力すれば、採掘の難易度が調整される時期を遅らせることは可能でした。実際にそうしたのでしょうか。].
- **F110** (major, segment 193): The heading says 「コイン」 without identifying Bitcoin, and 「保有総額」 leaves a reader encountering it alone to guess whose holdings make up the denominator. The denominator is the group's share of all bitcoin.  
  Proposed fix: Replace the heading text before the anchor with 「ビットコイン：コインの金額帯別に見た、手数料総額に占める割合 ÷ ビットコイン全体の量に占める割合」.
- **F111** (major, segment 194): The link label repeats the heading's unspecified 「保有総額」 and does not name Bitcoin.  
  Proposed fix: 「ビットコイン：コインの金額帯別に見た、手数料総額に占める割合 ÷ ビットコイン全体の量に占める割合」へのリンク
- **F112** (major, segment 222): 「結果として採用する検定」 makes the test itself sound like a result selected for adoption. The English refers to the test that will determine the result.  
  Proposed fix: 検定の計画です。結果の判定に使う検定を実行する前に、計画を書き留めて固定します。
- **F113** (major, segment 228): 「ブロックの追加を遅らせる」 resolves “it” as block addition, whereas the link points to the timing of the mining-difficulty adjustment.  
  Proposed fix: Replace the bracketed translation with [ビットコインのマイナーが協力すれば、採掘の難易度が調整される時期を遅らせることは可能でした。実際にそうしたのでしょうか。].
- **F114** (major, segment 243): 「ブロックの追加を遅らせる」 resolves “it” as block addition, whereas the link points to the timing of the mining-difficulty adjustment.  
  Proposed fix: Replace the bracketed translation with [ビットコインのマイナーが協力すれば、採掘の難易度が調整される時期を遅らせることは可能でした。実際にそうしたのでしょうか。].
- **F115** (major, segment 257): 「ブロックの追加を遅らせる」 resolves “it” as block addition, whereas the link points to the timing of the mining-difficulty adjustment.  
  Proposed fix: Replace the bracketed translation with [ビットコインのマイナーが協力すれば、採掘の難易度が調整される時期を遅らせることは可能でした。実際にそうしたのでしょうか。].
- **F116** (major, segment 261): 「ヌル（プラシーボ通貨）」 does not tell a Japanese general reader that these are constructed comparison currencies, not null results or actual currencies.  
  Proposed fix: Replace the heading text before the anchor with 「為替レートをもとにした比較基準（対照用の架空の通貨）」.
- **F117** (major, segment 262): The standalone link label 「ヌル（プラシーボ通貨）」 does not identify the constructed comparison currencies.  
  Proposed fix: 「為替レートをもとにした比較基準（対照用の架空の通貨）」へのリンク
- **F118** (major, segment 266): 「為替レート連動ヌル」 and 「16 個のヌル」 leave it unclear whether the 16 items are comparison cases or statistical results. The protocol computes the same measure under each comparison case.  
  Proposed fix: Replace 「16 個の為替レート連動ヌル」 with 「為替レートをもとにした 16 個の比較基準」 and 「16 個のヌルそれぞれでの同じ指標」 with 「16 個の比較基準それぞれで求めた同じ指標」.
- **F119** (critical, segment 284): The Japanese title beginning 「金額の大きい」 omits the finding's 2014–25 period.  
  Proposed fix: Replace the bracketed translation with [2014–25 年、ビットコインでは金額の大きいコインのほうが使用率が高かったものの、最近はその差が縮まりました].
- **F120** (major, segment 296): 「ブロックの追加を遅らせる」 resolves “it” as block addition, whereas the link points to the timing of the mining-difficulty adjustment.  
  Proposed fix: Replace the bracketed translation with [ビットコインのマイナーが協力すれば、採掘の難易度が調整される時期を遅らせることは可能でした。実際にそうしたのでしょうか。].
- **F121** (critical, segment 312): 「単独使用で」 adds a restriction to coins used alone that is not in the English heading. The heading also fails to identify the coins as Bitcoin coins.  
  Proposed fix: Replace the heading text before the anchor with 「ビットコイン：コインの金額帯ごとに、複数の鍵を指定するロック（マルチシグ）が読み取れた割合」.
- **F122** (critical, segment 313): The link label repeats the unsupported 「単独使用で」 restriction and omits Bitcoin.  
  Proposed fix: 「ビットコイン：コインの金額帯ごとに、複数の鍵を指定するロック（マルチシグ）が読み取れた割合」へのリンク
- **F123** (critical, segment 321): 「その影響が最も大きかった」 asserts that 2023–2025 had the greatest effect. The elliptical “most in 2023 to 2025” does not specify that comparison and may instead refer to a majority of multisig spends.  
  Proposed fix: Clarify what “most” modifies before publication. If it means most multisig spends in those years were hidden, use 「Taproot では、マルチシグで使われても、そのことが見えない場合があります。2023 年から 2025 年には、マルチシグでの使用の大半が見えませんでした。」 If the period is being singled out without a majority claim, use 「Taproot によってマルチシグでの使用が見えなくなることがあり、特に 2023 年から 2025 年に当てはまりました。」
- **F124** (major, segment 323): 「金額の大きいコインでは」 drops Bitcoin from the Japanese study title, so the question does not identify which coins it covers when read on its own.  
  Proposed fix: Replace the bracketed translation with [ビットコインでは、金額の大きいコインほど、ロックに指定されている鍵の本数が多いのでしょうか].
- **F125** (major, segment 326): The expanded heading refers to 「コイン」 without naming Bitcoin. A reader can mistake this for a measure of coins from the currency named in 「ある通貨」.  
  Proposed fix: Replace the heading text before the anchor with 「ビットコイン：ある通貨で切りのよい金額に近いコインの割合（偶然分を差し引いた値）」.
- **F126** (major, segment 327): The link label leaves it unclear that the units being counted are Bitcoin coins, while the currency is the one used to value them.  
  Proposed fix: 「ビットコイン：ある通貨で切りのよい金額に近いコインの割合（偶然分を差し引いた値）」へのリンク
- **F127** (major, segment 393): 「入力として加える手数料」 can be read as a fee added as an input. The coin is added as the input; the fee is the cost of doing so. The heading also does not name Bitcoin.  
  Proposed fix: Replace the heading text before the anchor with 「ビットコイン：トランザクションに入力として加えるための手数料が、そのコインの金額を上回るコインの割合」.
- **F128** (major, segment 394): 「加えるコストがコインの持つ価値を上回る」 does not say what the coin is being added to, uses 「持つ」 for what the coin contains, and does not match the heading it labels.  
  Proposed fix: 「ビットコイン：トランザクションに入力として加えるための手数料が、そのコインの金額を上回るコインの割合」へのリンク
- **F129** (critical, segment 398): 「各コインは一つの固定手数料率で評価します」 allows a different fixed rate for each coin. The calculation applies the same fixed fee rate to all coins in each comparison, as made explicit in segment 396.  
  Proposed fix: あるブロック時点の未使用出力の集合から数え、各計算ではすべてのコインに同じ固定手数料率を適用します。
- **F130** (critical, segment 398): 「それらのコインが持つビットコイン全体に対する割合」 can make the bitcoin in those coins sound like the denominator. Those coins supply the numerator; all bitcoin supplies the denominator.  
  Proposed fix: あわせて、そのようなコインに含まれるビットコインの量が、ビットコイン全体の量に占める割合も示します。
- **F131** (critical, segment 398): 「新たにその線を超える」 can be read as coin value rising above the fee, or as a strict inequality. The measure counts coins whose value newly falls at or below the added fee.  
  Proposed fix: また、すべてのコインを Taproot として評価した場合、または各コインをそれぞれの現在の種類で評価した場合と比べ、新たにコインの金額が追加手数料以下になるコインの割合も示します。
- **F132** (critical, segment 419): 「作成から六・七ブロック後」 adds an exact two-block window and equates it with the confirmation count. The English heading gives neither that window nor that conversion.  
  Proposed fix: Replace the heading text before the anchor with 「ビットコイン：承認が六回に達する前後のコイン使用の集中」.
- **F133** (critical, segment 442): The Japanese title beginning 「金額の大きい」 omits the finding's 2014–25 period.  
  Proposed fix: Replace the bracketed translation with [2014–25 年、ビットコインでは金額の大きいコインのほうが使用率が高かったものの、最近はその差が縮まりました].
- **F134** (major, segment 468): 「ブロックの追加を遅らせる」 resolves “it” as block addition, whereas the link points to the timing of the mining-difficulty adjustment.  
  Proposed fix: Replace the bracketed translation with [ビットコインのマイナーが協力すれば、採掘の難易度が調整される時期を遅らせることは可能でした。実際にそうしたのでしょうか。].
- **F135** (major, segment 474): 「大きさにかかわらず」 leaves “size” open to a physical or data-size reading. The contrast with the value-weighted rate is that the amount of bitcoin in a coin does not affect its weight in this count.  
  Proposed fix: 各コインに含まれるビットコインの量にかかわらず、どのコインも同じ重みで一つと数えます。
- **F136** (major, segment 517): 「貯蓄、使用、価格設定」 uses the glossary's term for observed coin movement in a list of human economic behaviors. Here “spending” is a behavior the ledger may shed light on, not the movement being measured.  
  Proposed fix: 「台帳上のコイン、金額、タイミングから、人々の貯蓄やお金の使い方、価格設定について何が分かるか。」
- **F137** (major, segment 517): 「中央の権威なしに」 can read as an absence of prestige or legitimacy at the center. “Without a central authority” means no central body directs the system.  
  Proposed fix: 「中央で統制する機関がなくても生まれる秩序。」
- **F138** (critical, segment 550): The Japanese title beginning 「金額の大きい」 omits the finding's 2014–25 period.  
  Proposed fix: Replace the bracketed translation with [2014–25 年、ビットコインでは金額の大きいコインのほうが使用率が高かったものの、最近はその差が縮まりました].

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The Japanese headings obscure what the measure compares, two numerical criteria need clearer referents, the inline formula must be restored verbatim, and the limitation must describe unchanged amounts without implying anything about whether someone adjusted them.

- **F139** (major, segment 180): 「ドルの価値を保つ」 can mean preserving the value of the dollar itself, rather than an amount staying nearly the same in US dollars. 「超過分」 also leaves a standalone reader unable to tell what is being compared.  
  Proposed fix: ビットコインの価格変動を挟んで繰り返し現れる金額：米ドル換算額とビットコインの量のそれぞれについて、ほぼ同じだった割合と偶然に期待される割合との差<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F140** (major, segment 181): 「ドルの価値を保つ超過分とビットコインの量を保つ超過分」 repeats the misleading reference to the dollar's own value and does not identify the comparison. The accessible link label should match the corrected heading.  
  Proposed fix: 「ビットコインの価格変動を挟んで繰り返し現れる金額：米ドル換算額とビットコインの量のそれぞれについて、ほぼ同じだった割合と偶然に期待される割合との差」へのリンク
- **F141** (major, segment 183): 「移動規則」 reads as a rule about moving bitcoin, not a rolling rule for which outputs count toward the seven-day spacing requirement.  
  Proposed fix: Replace 「1,000 satsを超えるカウント対象の出力が4から500個で、移動規則により少なくとも七日ずつ離れ」 with 「1,000 satsを超える出力を、間隔を測る起点を順次更新するルールに従って少なくとも七日間隔で数えると4～500個あり」.
- **F142** (critical, segment 183): In 「価格変化が5%未満のペア二つ以上で、絶対対数変化の中央値が0.02以下」, the quantity whose log change is measured is left unstated. The 0.02 cutoff applies to changes in amounts in sats, not to changes in price.  
  Proposed fix: 具体的には、価格変化が5%未満のペアが少なくとも二つあり、そうしたペアにおけるsats建ての金額の対数変化の絶対値の中央値が0.02以下
- **F143** (major, segment 185): 「移動規則」 again makes the rolling spacing rule sound like a rule about moving bitcoin.  
  Proposed fix: Replace 「1,000 satsを超えるカウント対象の出力が4から500個で、移動規則により少なくとも七日ずつ離れ」 with 「1,000 satsを超える出力を、間隔を測る起点を順次更新するルールに従って少なくとも七日間隔で数えると4～500個あり」.
- **F144** (critical, segment 185): 「価格変化が5%未満のペア二つ以上で、絶対対数変化の中央値が0.02以下」 again leaves it unclear that the 0.02 cutoff is for changes in amounts in sats, not for price changes.  
  Proposed fix: 具体的には、価格変化が5%未満のペアが少なくとも二つあり、そうしたペアにおけるsats建ての金額の対数変化の絶対値の中央値が0.02以下
- **F145** (critical, segment 185): 「satsの金額が0.5%以内に収まった」 and 「米ドルでの価値が2%以内に収まった」 apply the percentage limits to the amounts or values themselves, without saying that the limits are on how much they changed between the two outputs.  
  Proposed fix: ビットコイン側は、これらのペアのうち、二つの出力の間でsats建ての金額の変化が0.5%以内だったペアの割合です。ドル側は、残りのペアのうち、二つの出力の間で米ドル換算額の変化が2%以内だったペアの割合です。
- **F146** (major, segment 185): 「変動ペアに占める割合のパーセントポイント」 does not clearly distinguish the difference between shares from a share itself, and 「変動ペア」 can be read as pairs whose amounts changed rather than pairs that met the price-move threshold.  
  Proposed fix: 上記の価格変動条件を満たすペアを対象に、こうして求めた差をパーセントポイントで表します。
- **F147** (major, segment 187): The inline formula was translated, including identifiers such as 「割合」, 「並べ替え平均」 and 「Δlog 価格」. The inline code must remain verbatim.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F148** (critical, segment 189): 「何の変更も加えられなかった金額」 implies that no one made an adjustment. The limitation is observational: the bitcoin side includes amounts that did not change in sats.  
  Proposed fix: ビットコイン側には、sats建ての金額がまったく変わらなかったケースも含まれます。
