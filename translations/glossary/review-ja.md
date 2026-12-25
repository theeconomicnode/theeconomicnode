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
