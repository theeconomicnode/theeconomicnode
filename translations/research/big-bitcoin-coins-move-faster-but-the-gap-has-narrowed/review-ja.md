# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `caf09d3d3a67158562eb59ef2c5cbfa9d72a73b34bd82b08657761f9814abd32`; 53748 tokens in, 17051 out; about $0.14.

## Verdict

Only after the fixes below. The translation sometimes describes how fast individual coins travel, how many times they are used, or how much people spend, where the English describes the amount of bitcoin moved relative to the amount present. Several chart texts carry those ambiguities when read on their own. The translation also needs to restore the hypothetical status of some explanations and correct the file reference in the correction disclosure.

## Findings

- **F1** (critical, segment 1): 「大きなコインのほうが速く動く」can mean that physically larger coins travel faster. The headline is about higher movement frequency for coins containing more bitcoin.  
  Proposed fix: ビットコインでは、金額の大きいコインほど頻繁に動きますが、その差は縮まりました
- **F2** (critical, segment 2): 「はるかに速く回転した」suggests physical rotation or speed and does not tell a search reader what the 54 and 6.5 multiples compare.  
  Proposed fix: ビットコインでは、コインの金額から動く頻度を予測できるのでしょうか。2014–2025 年には、金額の大きいコインほどはるかに頻繁に動きましたが、最も大きいコインと最も小さいコインの頻度の比は、約 54 倍から 2023–25 年の 6.5 倍に縮まりました。
- **F3** (critical, segment 4): 「速く動く」repeats the headline's change from frequency to speed; 「大きな」does not make clear that size means bitcoin amount.  
  Proposed fix: ビットコインでは、金額の大きいコインほど頻繁に動きますが、その差は縮まりました
- **F4** (major, segment 7): 「大きな紙幣」sounds like physically large banknotes, breaking the comparison with high-denomination notes in segment 5.  
  Proposed fix: そこで、ビットコインの公開記録を調べ、高額紙幣が貯蓄として保管されることが多いように、金額の大きいコインも動かずにいるのかを調べました。
- **F5** (critical, segment 14): 「0.0001 ビットコイン未満。それより小さいものは除外」makes 「それ」point to the stated upper cutoff, so it can read as excluding the very coins being compared. The exclusion is below the smallest band counted.  
  Proposed fix: その値は、集計対象のうち最も金額の小さい区分（一つあたり 0.0001 ビットコイン未満）の約 39 倍でした。この区分よりも金額の小さいコインは集計から除外しました。
- **F6** (major, segment 22): 「大口の保有者が使う」leaves the object unstated and can mean that large holders use those particular large coins. The point is that the observed movement is distinct from spending by large holders.  
  Proposed fix: 金額の大きいコインが動いたからといって、大口保有者自身がビットコインを使ったことにはなりません。
- **F7** (major, segment 24): 「大きなコインのほうが」leaves the comparison group implicit in a standalone chart title, whereas the English explicitly compares big and small coins.  
  Proposed fix: ビットコインでは高額のコインが少額のコインよりはるかに頻繁に動きましたが、2022 年以降はその差が縮まりました
- **F8** (major, segment 25): 「コインに保有されていた」makes the coins sound like holders, and 「年に何回」can be read as a count of uses rather than an annual rate relative to the bitcoin in that size group.  
  Proposed fix: 2014–2025 年を三つの期間に分け、コインの金額別に、ビットコインの年間使用量が平均保有量の何倍だったかを示します。
- **F9** (major, segment 26): 「年間回転のドットプロット」does not tell a standalone reader what is plotted, and 「ドットがはるかに近くに並ぶ」does not say that the rates, rather than the coin sizes, converged.  
  Proposed fix: ビットコインのコインを金額別に分け、年間使用量が平均保有量の何倍だったかを三つの期間について点で示した図です。2023–25 年には、各区分の値が以前よりずっと近くなりました。
- **F10** (major, segment 36): 「年間回転のドットプロット」leaves the measured rate unexplained in standalone alt text, and 「大きさのドット」does not make clear which values converged.  
  Proposed fix: ビットコインのコインを金額別に分け、年間使用量が平均保有量の何倍だったかを三つの期間について点で示した図です。2023–25 年には、各区分の値が以前よりずっと近くなりました。
- **F11** (major, segment 46): 「八つの大きさが以前よりはるかに近く」can mean that the size bands themselves moved closer together. It was their measured rates that converged.  
  Proposed fix: 2023–25 年（最も濃い点）では、八つの金額区分の回転率が以前よりはるかに近い値になりました。
- **F12** (major, segment 49): The first use of 「sats」is an unexplained unit in a chart table. The required first-use gloss is missing.  
  Proposed fix: 1k–10k sats（sat はビットコインの一億分の一です）
- **F13** (major, segment 57): 「コインに保有されていた価値が、年に何回使われたか」suggests that the same value was used a countable number of times and leaves the underlying amount unclear when reused on its own.  
  Proposed fix: コインの金額別に、ビットコインの年間使用量が平均保有量の何倍だったかを示します。
- **F14** (critical, segment 60): 「コインの大きさ同士は近づきました」states that coin sizes converged. It was their turnover rates that converged; the size bands did not change.  
  Proposed fix: 2022 年の後には、コインの金額区分ごとの回転率が互いに近づきました。変化は、金額の最も大きい区分だけで起きたわけではありません。三つのことが同時に起きました。
- **F15** (major, segment 61): 「コインは遅くなりました」suggests slower transfers rather than a lower rate of use relative to the amount present.  
  Proposed fix: 0.01 から 1 ビットコインのコインでは、回転率が下がりました。2023–25 年の回転率は、2014–19 年の五分の一から三分の一でした。
- **F16** (critical, segment 62): 「最も小さなコインは速くなり、年に一回に満たなかったものが約二回」can read as individual coins moving faster or being used twice. The figures are group-level annual rates.  
  Proposed fix: 最も少額のコインの区分では、年間使用量が平均保有量の一倍未満から約二倍に増えました。
- **F17** (critical, segment 63): 「コインは……年 44 回……74 回から、17 回」attaches the figures directly to coins, suggesting repeated moves by individual coins rather than annual turnover for the band.  
  Proposed fix: 最も金額の大きい区分でも、回転率は下がりました。100 ビットコイン以上のコインでは、年間使用量は平均保有量の 2014–19 年の 44 倍、2020–22 年の 74 倍から、17 倍に下がりました。
- **F18** (major, segment 66): 「コインに保有されていたビットコインが年に何回使われたか」makes coins sound like holders and can be read as a count of repeat uses.  
  Proposed fix: 100 BTC 以上のコインから使われたビットコインの年間量は、平均保有量の何倍だったか（人の行動ではなく、コインの移動を測っています）
- **F19** (major, segment 67): 「年間回転を示すロリポップチャート」leaves the unit of 43.7, 74.4, 16.8 and 18.0 opaque in standalone alt text.  
  Proposed fix: ビットコインのうち、100 BTC 以上のコインから使われた年間量を平均保有量の倍数で示した図です。各線の先端の点が、2014–19 年は 43.7 倍、2020–22 年は 74.4 倍、2023–25 年は 16.8 倍、2026 年は 12月8日までのデータを年率換算して 18.0 倍を示します。2026 年のデータは検定まで別に取っておきました。
- **F20** (major, segment 70): 「年間回転を示すロリポップチャート」again gives the standalone reader no clear unit for the figures.  
  Proposed fix: ビットコインのうち、100 BTC 以上のコインから使われた年間量を平均保有量の倍数で示した図です。各線の先端の点が、2014–19 年は 43.7 倍、2020–22 年は 74.4 倍、2023–25 年は 16.8 倍、2026 年は 12月8日までのデータを年率換算して 18.0 倍を示します。2026 年のデータは検定まで別に取っておきました。
- **F21** (major, segment 73): 「各線は……年間の率で終わっています」does not clearly tell the reader what the endpoint encodes or what the rate measures.  
  Proposed fix: 各線の先端は、それぞれの期間に 100 BTC 以上のコインから使われたビットコインの年間量が、平均保有量の何倍だったかを示します。
- **F22** (critical, segment 76): 「コインが……年に何回使われたか」can make the table values counts of how many times coins were used. The numerator and denominator are amounts of bitcoin, not coin counts.  
  Proposed fix: 100 BTC 以上のコインから使われたビットコインの年間量（平均保有量の何倍か）
- **F23** (critical, segment 82): 「各サイズの変化を……使われたビットコインと保有されたビットコインに分けました」does not specify that it is the change in turnover that is decomposed into changes in two quantities. 「2016 年から 2025 年の間」can also read as a result estimated across the intervening years, not a comparison of two single years.  
  Proposed fix: 2016 年と 2025 年の二つの年だけを比べ、金額区分ごとの回転率の変化を、使われたビットコインの量の変化と、保有量の変化に分けました。この比較では、中間の区分の回転率低下の約半分かそれ以上が保有量の増加に当たり、1 BTC 以上の区分では、低下の大半が使われたビットコインの量の減少に当たります。
- **F24** (critical, segment 84): 「平均的な一日で保有されていた」obscures that the denominator is average daily stock, and 「ほぼ 45」can suggest nearly 45 rather than an approximation on either side.  
  Proposed fix: その区分のコインから一年間に使われたビットコインの量を合計し、その区分の一日あたりの平均保有量で割りました。2014 年から 2025 年の平均では、年間使用量は平均保有量の約 45 倍でした。
- **F25** (major, segment 85): 「取引がコインを使い切れば」uses an economic-trade word for a protocol transaction just where the text explains why no trade is required.  
  Proposed fix: トランザクションがコインを使い切れば、そのビットコインが送り手自身のウォレットに移る場合でも、そのコインは使われたと数えます。
- **F26** (major, segment 86): 「サイズと年ごとの完全な方法」can imply that there are different methods for each size and year. The English points to the full method and coverage of every size and year.  
  Proposed fix: 詳しい方法と、すべての金額区分・年の結果は、<a href="#how-we-measured">方法と全結果</a>にあります。
- **F27** (critical, segment 89): 「あるサイズ帯を誰が保有しているのか、なぜ動くのか」makes the size band itself the thing owned and moved, obscuring the limitation about the coins within it.  
  Proposed fix: 各金額区分のコインを誰が保有しているのか、なぜそのコインが動くのかは言えませんし、誰かを特定しようともしていません。
- **F28** (major, segment 91): At first use, 「Lightning Network のようなセカンドレイヤー」leaves both the loanword and the relevant distinction from the public blockchain unexplained.  
  Proposed fix: ビットコインのブロックチェーンの外で支払いを処理する Lightning Network などの仕組みを使った支払いは、この記録には一切現れません。
- **F29** (major, segment 95): 「コインとして保有される」frames the question as one about holding behavior. The English asks why more bitcoin ended up in that size range, without classifying what holders did.  
  Proposed fix: なぜ 2020 年より後に、0.001 から 1 BTC のコインに含まれるビットコインの量が、それ以前よりもこれほど増えたのでしょうか？
- **F30** (major, segment 112): 「文脈を与える研究」can label the linked research as providing context for this page. The English says that this page provides context for the linked study.  
  Proposed fix: <b>この研究は、次の研究を読む手がかりになります：</b><a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [ビットコインは、以前より多く使われているのでしょうか、それとも少なくなっているのでしょうか。]。
- **F31** (critical, segment 125): 「2020–22 年の b8 の支出の 54%」can be read as a share of economic expenditure or of spending events. It is a share of the amount of bitcoin used from b8 coins.  
  Proposed fix: （2020–22 年に b8 のコインから使われたビットコインの総量の 54%、使われた時点での平均経過日数は 0.7 日）
- **F32** (major, segment 128): 「効果が数えられるため」makes the threshold sound like a rule for counting events. 「八つのコインの大きさの一つ」can also describe one exact amount rather than one of eight ranges.  
  Proposed fix: 「基準」は、効果を判定する際に、その効果が達している必要のある大きさです。「帯」は、コインを金額で分けた八つの区分の一つです（b1 が最小、b8 が最大）。
- **F33** (critical, segment 129): 「三つのプロトコル（二、三、四）」can be read as protocol numbers. These are the numbers of hypotheses in the three protocols. 「ほかと同時のものではありません」also obscures the limitation that the intervals do not provide joint 95% coverage.  
  Proposed fix: 多重検定：三つのプロトコルにそれぞれ二つ、三つ、四つ、計九つの仮説があり、これに副次的チェックが一つ加わります。それぞれを、事前に定めた個別の基準で判定しました。多重検定の補正は行っていません。95% は各区間に個別に当てはまる水準であり、すべての区間を合わせた水準ではありません。
- **F34** (major, segment 135): 「チェーン」first appears without the required gloss. In this definition of observation, a reader needs to know what record it refers to.  
  Proposed fix: 観察は、チェーン（ビットコインの公開ブロックチェーン）に記録されているものを数え、
- **F35** (critical, segment 150): 「各セルは、そのサイズのすべてのコインの合計」can mean that each cell is a coin count. The cells contain statistics calculated over all coins in scope, including rates and means, rather than a sample.  
  Proposed fix: 各セルの値は、その金額区分のすべてのコインを対象に集計したもので、標本から求めたものではありません。
- **F36** (major, segment 171): 「当てはめた比」「八つの帯の ln 回転……を通る直線」can suggest that the ratio itself was fitted or that the line passes through all eight observed values. The line is fitted to those values, and the ratio is derived from its endpoints.  
  Proposed fix: 検定に用いた統計量は、八つの帯（帯番号 1 から 8）の回転率の自然対数に直線を当てはめ、その直線の両端から求めた最大帯と最小帯の回転率の比です。
- **F37** (major, segment 178): 「八つすべてを通る直線」again suggests a line through all eight observations, blurring the distinction between the fitted statistic and the observed ratio of the two end bands.  
  Proposed fix: 八つの帯すべての値に当てはめた直線は、上端が高くなっても、傾きが緩やかになります。
- **F38** (critical, segment 196): 「コインの支出額」「b8 の支出価値」describe economic expenditure by coins rather than the amount of bitcoin used from those coins. The percentages refer to shares of that amount, not payments or counts.  
  Proposed fix: 作成時の金額が 10,000 BTC 以上だったコインから使われたビットコインの量は、月ごとに正確にわかりますが、ストックは上限と下限の間でしか特定できません。 […] b8 のコインから使われたビットコインの総量に占める、これらのコインから使われた量の割合：5%（2014–19）、54%（2020–22）、14%（2023–25）。
- **F39** (critical, segment 202): 「支出」makes the decomposition and its percentages sound like a breakdown of economic expenditure. The measured flow is bitcoin used, whether or not there was a payment.  
  Proposed fix: <b>2016 年から 2025 年への変化の分解（記述的、検定ではない）：</b>回転率の自然対数の変化を、使われたビットコインの量の変化とストックの変化に分けました。0.001–0.01 BTC：ストック +357%。0.01–0.1 BTC：使用量 −50%、ストック +223%。0.1–1 BTC：−68%、+173%。1–10 BTC：−71%、+60%（低下の 72% が使用量の減少による）。10–100 BTC：−66%、+5%（95%）。100+ BTC：−81%、+23%（89%）。
- **F40** (major, segment 204): 「コインベーストランザクション」is left unexplained at first use and can be mistaken for a transaction involving the exchange Coinbase.  
  Proposed fix: <b>コイン：</b>コインベーストランザクション（ブロックの作成者が報酬を受け取るための特別なトランザクション）を含む、あらゆるトランザクションから作られた、1,000 sats 以上の使用可能なトランザクション出力。
- **F41** (major, segment 207): 「作られたコインと sats、使われたコインと sats」does not clearly distinguish the counts of coins from the bitcoin amounts recorded in sats. The row does not contain the coins themselves.  
  Proposed fix: 結果は、UTC の日と帯ごとに一行です（作られたコインの個数と sats 単位の量、使われたコインの個数と sats 単位の量、使われたコインの経過ブロック数の合計）。
- **F42** (critical, segment 217): 「ブロック 979,414 で再構成したストックが発行量の」attaches the block reference to the reconstruction rather than clearly identifying cumulative issuance through that block as the denominator.  
  Proposed fix: T0：再構成したストックが、ブロック 979,414 までに発行されたビットコイン総量の 99.9% から 100% の間にあり、どの日のどの帯にも負のストックがないこと。満たさなければ中止：通過（99.9996%）。
- **F43** (major, segment 251): 「社内の記録」adds that the record was internal to a company. The disclosure says only that it was the project's own internal record.  
  Proposed fix: コミット（プロジェクトの内部記録）により、確認データを集める前に凍結。
- **F44** (critical, segment 264): 「勾配は構成後も残る」turns adjustment for transaction construction into a temporal claim. 「使われる側だけ」also obscures the limitation that this check covers only coins when used, not stock or turnover.  
  Proposed fix: 事前に固定した結果区分：<b>トランザクションの組み立て方の違いを調整しても勾配は残る</b>。 […] この確認は、使われたコインだけを対象としています。この研究の主な指標である回転率（フロー ÷ ストック）は、ここでは再計算していません。
- **F45** (major, segment 265): 「それぞれがどれだけ使われるか」can mean how much of each individual coin is used, rather than how often coins are used at each size.  
  Proposed fix: 測り方：コインの金額と、金額区分ごとの使用頻度
- **F46** (critical, segment 267): 「その帯は……平均保有量の十倍を使った」turns a size band into a spender. The definition concerns two measured amounts, not an action by the band.  
  Proposed fix: 回転率が 10 なら、その帯のコインから一年間に使われたビットコインの量が、平均保有量の十倍だったという意味です。
- **F47** (critical, segment 268): 「平均約一週間しか存在しておらず」adds an 'only' judgment to the reported duration. The English gives an approximate average without that emphasis.  
  Proposed fix: 10 BTC 以上のコインでは、作られてから使われるまでの期間は平均約一週間で、最も少額のコインでは約三か月でした。
- **F48** (major, segment 272): 「コインに保有されていたビットコインが年に何回」assigns holding to coins and can make the shading look like a repeat-use count.  
  Proposed fix: コインの金額別に、ビットコインの年間使用量が平均保有量の何倍だったかを示します。色が濃いほど、その倍率が高くなります。
- **F49** (major, segment 273): 「年間回転」「濃いセルほど速い」leave the unit opaque and describe speed rather than the rate represented by the shading.  
  Proposed fix: ビットコインのコインを八つの金額区分に分け、年間使用量が平均保有量の何倍だったかを色で示した図です。対象は 2014 年から 2025 年と、2026 年の 12月8日まで（年率換算）です。色が濃いほど倍率が高くなります。100 BTC 以上の区分は、通年データのある 12 年のうち 8 年で最も倍率が高く、三位を下回った年はありません。2020 年以降、中間の区分（0.01 から 1 BTC）は色が薄くなり、最も少額の区分はわずかに濃くなりました。100 BTC 以上の区分は 2022 年に 106.8 倍でピークに達し、2023 年以降は 12.7 倍から 19.1 倍でした。
- **F50** (major, segment 283): The duplicate alt text again uses 「年間回転」「濃いセルほど速い」, which do not tell a standalone reader what the shading or figures measure.  
  Proposed fix: ビットコインのコインを八つの金額区分に分け、年間使用量が平均保有量の何倍だったかを色で示した図です。対象は 2014 年から 2025 年と、2026 年の 12月8日まで（年率換算）です。色が濃いほど倍率が高くなります。100 BTC 以上の区分は、通年データのある 12 年のうち 8 年で最も倍率が高く、三位を下回った年はありません。2020 年以降、中間の区分（0.01 から 1 BTC）は色が薄くなり、最も少額の区分はわずかに濃くなりました。100 BTC 以上の区分は 2022 年に 106.8 倍でピークに達し、2023 年以降は 12.7 倍から 19.1 倍でした。
- **F51** (major, segment 293): 「同じ倍率で速くなります」can mean that the coins move faster in transit. What increases by approximately the same factor per shade is the plotted turnover rate.  
  Proposed fix: 色が一段濃くなるごとに、回転率はおおむね同じ倍率で高くなります。
- **F52** (major, segment 305): 「各サイズのコインに保有されていた価値が、年に何回使われたか」makes coins sound like holders and suggests a repeat-use count rather than a ratio of bitcoin amounts.  
  Proposed fix: コインの金額別に、ビットコインの年間使用量が平均保有量の何倍だったかを示します。
- **F53** (critical, segment 310): 「最も小さいコイン……年約二回に速まり」「100 BTC 以上のコインは……17 回」can make the figures read as times individual coins moved. These are annual rates for size groups.  
  Proposed fix: 最も少額の区分（1,000 から 10,000 sats）では、年間使用量が平均保有量の一倍未満から約二倍になりました。最も金額の大きい区分（100 BTC 以上）では、2014–19 年の 44 倍、2020–22 年の 74 倍から、17 倍に下がりました。
- **F54** (critical, segment 312): 「5% を大きく上回りました」adds an intensifier to the numerical comparison, and 「平均 0.7 日しか」adds 'only' to the mean. Neither emphasis is in the English.  
  Proposed fix: この三年間、100 BTC 以上のコインから使われたビットコイン全体のうち、10,000 BTC 以上のコインが占めた割合は 54% で、2014–19 年は 5% でした。使われたコインは、作られてから平均 0.7 日が経過していました。
- **F55** (critical, segment 313): 「コインによる使用の半分超」can be read as more than half the uses or events. The share is of the amount of bitcoin used, and the standalone title should name Bitcoin rather than relying on the ticker alone.  
  Proposed fix: 2020–22 年に 100+ BTC のコインから使われたビットコインの半分超は、10,000+ BTC のコインからでした
- **F56** (critical, segment 314): 「コインによる使用のうち」does not identify whether the chart shows a share of uses, coins or bitcoin amounts. The denominator is the amount of bitcoin used from 100+ BTC coins.  
  Proposed fix: コインはビットコインのひとまとまりであり、人ではありません。100+ BTC のコインから使われたビットコインの総量のうち、10,000+ BTC のコインから使われた分の割合
- **F57** (critical, segment 315): 「使用全体」leaves the denominator of 5%, 54% and 14% open to a count-of-uses reading. The percentages are shares of the total bitcoin amount used.  
  Proposed fix: 100+ BTC のコインから使われたビットコインの総量に占める、10,000 BTC 以上のコインから使われた分の割合を示す棒グラフです。2014-19 年は 5%、2020-22 年は 54%、2023-25 年は 14% でした。これらの大きなコインが作られてから使われるまでの平均は、それぞれ 31 日、0.7 日、19 日でした。
- **F58** (critical, segment 320): The duplicate alt text also says 「使用全体」without making clear that the percentages are shares of the amount of bitcoin, not counts of events.  
  Proposed fix: 100+ BTC のコインから使われたビットコインの総量に占める、10,000 BTC 以上のコインから使われた分の割合を示す棒グラフです。2014-19 年は 5%、2020-22 年は 54%、2023-25 年は 14% でした。これらの大きなコインが作られてから使われるまでの平均は、それぞれ 31 日、0.7 日、19 日でした。
- **F59** (major, segment 328): 「使われた分」「コインから出た割合」leave the table's percentage denominator implicit. It is a share of bitcoin amounts, not a share of coins.  
  Proposed fix: 100+ BTC のコインから使われたビットコインの総量に占める、10,000+ BTC のコインから使われた分の割合
- **F60** (critical, segment 334): 「その保有量を正確に把握しにくい」can sound as if the amount contained in each coin is unknown. The limitation is how much these short-lived coins contributed to the measured stock.  
  Proposed fix: 作成から数時間以内に使われるコインが保有量にどれだけ含まれていたかは、作成時点が週単位、使用時点が月単位の記録からは正確に把握しにくいからです。
- **F61** (critical, segment 337): 「動く速さが近づいた」makes the standalone title sound like a finding about transfer speed. The chart compares how often value moved relative to the amount present.  
  Proposed fix: ビットコインでは、2023–25 年に高額のコインと少額のコインが動く頻度の差が縮まりました
- **F62** (major, segment 338): 「コインに保有されていたビットコインが年に何回」makes coins sound like holders and suggests a count rather than normalized turnover.  
  Proposed fix: 三つの期間について、コインの金額別に、ビットコインの年間使用量が平均保有量の何倍だったかを示します。
- **F63** (major, segment 339): 「三つの時代」「回転を示す傾斜グラフ」「当てはめた最大と最小の差」leave a standalone reader without a clear measure, unit, or explanation of what the multiples compare.  
  Proposed fix: ビットコインのコインを金額別に分け、年間使用量が平均保有量の何倍だったかを三つの期間にわたって線で示した図です（対数目盛）。100 BTC 以上の区分は順に 43.7 倍、74.4 倍、16.8 倍、最も少額の区分は 0.66 倍、0.65 倍、1.95 倍でした。2023-25 年には線が近づきました。全区分の傾向から推定した最大区分と最小区分の回転率の比は、順に 54 倍、38 倍、6.5 倍でした。
- **F64** (major, segment 349): The duplicate alt text also uses 「回転を示す傾斜グラフ」and 「当てはめた最大と最小の差」without clearly identifying the plotted rates or the ratio.  
  Proposed fix: ビットコインのコインを金額別に分け、年間使用量が平均保有量の何倍だったかを三つの期間にわたって線で示した図です（対数目盛）。100 BTC 以上の区分は順に 43.7 倍、74.4 倍、16.8 倍、最も少額の区分は 0.66 倍、0.65 倍、1.95 倍でした。2023-25 年には線が近づきました。全区分の傾向から推定した最大区分と最小区分の回転率の比は、順に 54 倍、38 倍、6.5 倍でした。
- **F65** (major, segment 359): 「サイズ同士の振る舞いが似てきている」「一段ごとに倍率がかかります」obscure that the rates are converging and that equal steps on the scale represent multiplicative changes.  
  Proposed fix: 線が近づくほど、金額区分ごとの回転率の差が小さくなっています。目盛りを一段進むごとに、値は一定の倍率で変わります。
- **F66** (major, segment 370): 「コインに保有されていた価値が、年に何回使われたか」again suggests coins holding value and a count of repeated uses.  
  Proposed fix: コインの金額別に、ビットコインの年間使用量が平均保有量の何倍だったかを示します。
- **F67** (critical, segment 372): 「コインからの支出」「主に支出の減少」turn the measured movement of bitcoin into economic expenditure. That changes what the 72%–95% breakdown describes.  
  Proposed fix: 0.01 から 1 BTC のコインから使われたビットコインの量も減りました。1 BTC 以上のコインでは、回転率低下の 72% から 95% が使用量の減少に当たります。最も少額の区分では、保有量よりも使用量のほうが大きく増えたため、回転率が上がりました。
- **F68** (critical, segment 376): 「2022 年以降」includes 2022, whereas this note says after 2022. 「そのサイズが大きく変化」says size changed instead of its rate, and 「倍々」implies doubling, which the stated scale does not do.  
  Proposed fix: <b>2022 年の後、コインの金額による回転率の差は縮まりました。</b>各行は一つの金額区分を表し、各点はその区分の一つの期間における回転率を示します。同じ行で点が離れているほど、その区分の回転率が大きく変化したことを示します。目盛りは、1、3、10、30、100 と、値を足すのではなく倍率で進みます。2023–25 年（濃い点）には、区分ごとの回転率が以前よりずっと近くなりました。
- **F69** (critical, segment 377): 「年間使用回数」presents the endpoint as an event count. The figure shows annual turnover, including the annualized rate for the partial 2026 data.  
  Proposed fix: 各線の先端は、それぞれの期間に 100 BTC 以上のコインから使われたビットコインの年間量が、平均保有量の何倍だったかを示します。白抜きの点は、検定を固定した時点では見ていなかった 2026 年のデータを、12月8日までで年率換算した値です。事前に定めた確認は、その値が 2020–22 年の水準の半分以下だったかどうかです。
- **F70** (critical, segment 380): 「支出を変えるもの」suggests that the untested mechanisms would affect economic expenditure. The English distinguishes the measured flow of bitcoin from the measured stock.  
  Proposed fix: これらのうち、使われるビットコインの量に影響するもの、保有量に影響するもの、両方に影響するものがありますが、ここではどれも検証していません。
- **F71** (critical, segment 381): 「上位の大きさは主に支出が減ったため」turns a change in measured bitcoin movement into a claim about economic expenditure.  
  Proposed fix: 中間の金額区分では保有量の増加が、金額の大きい区分では使われたビットコインの量の減少が、それぞれ回転率低下の主な要因でした。
- **F72** (critical, segment 384): 「変わるもの」drops 'would' in a table of possible, mostly untested explanations. It presents the effects as actual rather than conditional.  
  Proposed fix: この説明が当てはまる場合に変わる指標
- **F73** (critical, segment 388): 「事業者がウォレットの管理方法を変えた」states as a fact what the English lists as an untested explanation.  
  Proposed fix: 少数の大規模な事業者がウォレットの管理方法を変えた可能性
- **F74** (critical, segment 391): 「コストを上げたり下げたりした」states that fees did have this effect. The row lists a possible explanation that was not tested.  
  Proposed fix: 手数料の違いにより、少額のコインを動かすコストが年によって高くなったり低くなったりした可能性
- **F75** (major, segment 397): 「帯の間で金額が移る」can imply that existing coins switch fixed bitcoin bands. The row concerns price changes shifting the band into which a given dollar amount falls, as segment 399 specifies.  
  Proposed fix: 価格が変動し、同じドル額でも、ビットコイン建ての固定された金額区分のうち該当する区分が変わること
- **F76** (critical, segment 404): 「高額紙幣は貯蓄として広く保有されていました」is a separate factual statement. The English presents it as part of the European Central Bank's estimate.  
  Proposed fix: <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">欧州中央銀行</a>は、2019 年にはユーロ紙幣の総額の約 80% がユーロ圏内の支払いに使われず、高額紙幣が広く貯蓄として保有されていたと推計しました。
- **F77** (major, segment 416): 「生のオンチェーン支出」「出力の大きさ別に分けた支出」suggest actual expenditure, even though the passage explicitly includes internal moves and change outputs.  
  Proposed fix: 補正前のオンチェーンの使用量には、事業者内部でのコインの移動も含まれます。 […] 商用のダッシュボードも、使われたビットコインの量を出力の金額別に示しています。
- **F78** (major, segment 421): 「作られたコインと sats、使われたコインと sats」does not distinguish aggregate coin counts from bitcoin amounts and can suggest that the published table lists the coins themselves.  
  Proposed fix: （作られたコインの個数と sats 単位の量、使われたコインの個数と sats 単位の量、使われたコインの経過ブロック数の合計、2009-01-03 から 2026-12-09）
- **F79** (major, segment 426): 「社内のコミット」adds a company setting to the provenance disclosure. The distinction is between the project's own internal record and the public Bitcoin timestamp.  
  Proposed fix: 二か所の「社内のコミット」を「プロジェクト内のコミット」に置き換えます。
- **F80** (major, segment 432): 「社内の記録」again adds company provenance that the English does not state.  
  Proposed fix: コミット（プロジェクトの内部記録）
- **F81** (critical, segment 433): 「勾配は構成後も残る」sounds like a statement about what happened after construction. The result is that the gradient persists after adjusting for differences in how transactions are constructed.  
  Proposed fix: 完了（2026年12月12日）：トランザクションの組み立て方の違いを調整しても勾配は残ります
- **F82** (critical, segment 440): 「実行の後に作成した、期間の検定のマニフェストのビットコインのタイムスタンプ」can attach 'made after the run' to the manifest. The chronology disclosure is specifically that the timestamp was applied after the run.  
  Proposed fix: 期間の検定を実行した後、そのマニフェストにビットコインでタイムスタンプを付けた
- **F83** (critical, segment 442): 「機械可読な出力（data/p009c_correction.json）の訂正記録」labels the correction filename as the test output. It names the separate correction record; data/p009c_results.json is the untouched output.  
  Proposed fix: 期間の検定の機械可読な出力に対する訂正記録（data/p009c_correction.json）：別ファイルであり、再実行の結果でも、確認結果の差し替えでもありません。凍結した出力（data/p009c_results.json）は変更せずに公開し、訂正記録はその隣に置いています。H3 の判定は、文書に記載した判定ルールに従います。

## Could not verify

- Whether the Japanese title in segment 112 exactly matches the linked study's published Japanese title, or whether labels pointing to sections on other pages match those pages' headings.
- Whether the rendered chart labels, captions, and alt text match the supplied segments; the chart images and rendered page were not provided.
