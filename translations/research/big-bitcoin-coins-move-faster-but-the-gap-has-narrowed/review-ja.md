# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4445d53aec207b5660414ef5c697029d3c331f92cfe49a5ffac5ec63c2f822b7`; 56019 tokens in, 18071 out; about $0.15.

## Verdict

Only after the fixes below. Several headlines and charts blur the distinction between how often bitcoin moved, how much moved, and how fast a transfer took place. The translation also turns some untested explanations into statements of fact and misidentifies the file that records the correction to the period test.

## Findings

- **F1** (critical, segment 1): 「多く使われる」 can mean that a larger quantity was used. The title is about higher frequency, not greater volume.  
  Proposed fix: ビットコインでは、金額の大きなコインのほうが頻繁に使われますが、その差は縮まりました
- **F2** (major, segment 2): 「はるかに速く回転した」 introduces unexplained jargon into the search description and can suggest faster transfers rather than more frequent movement.  
  Proposed fix: ビットコインでは、コインの金額から動く頻度を予測できるでしょうか。2014–2025 年には、金額の大きなコインのほうがはるかに頻繁に動きましたが、その頻度の比は当初の約 54 倍から 2023–25 年には 6.5 倍に縮まりました。
- **F3** (critical, segment 4): 「多く使われています」 does not distinguish a greater amount used from more frequent use.  
  Proposed fix: ビットコインでは、金額の大きなコインのほうが頻繁に使われますが、その差は縮まりました
- **F4** (critical, segment 11): 「十二年間を通じて」 together with 「使われてきました」 can read as a continuous finding in every part of the period. The English reports a comparison over the twelve years taken together.  
  Proposed fix: <b>近ごろは差が縮まりましたが、十二年間をまとめて見ると、同じ量のビットコインで比べた場合、金額の大きなコインは小さなコインより頻繁に使われました。</b>
- **F5** (critical, segment 14): 「ビットコイン当たりで見て」 does not make clear that the 39-fold comparison is for equal amounts of bitcoin, not a count of movements of individual coins. The standalone bullet also does not explain what 「使われた」 counts.  
  Proposed fix: <b>ビットコインでは、金額の大きなコインのほうがはるかに頻繁に使われました。</b>コインとは、まだ使われていないビットコインのひとまとまりです。ここで「使われた」とは、動いたという意味です。同じ量のビットコインで比べると、最も大きなコインは最も小さなコインの 39 倍の頻度で使われました。
- **F6** (major, segment 15): The standalone bullet starts with 「大きなコイン」 without identifying these as pieces of bitcoin; 「近ごろは 6.5 倍です」 leaves the comparison implicit.  
  Proposed fix: 当初、金額の大きなビットコインのコインは、小さなコインの 54 倍の頻度で使われていました。近ごろは、その頻度の比が 6.5 倍に縮まりました。二通りの数え方で結果が食い違う中間の年は省いています。
- **F7** (critical, segment 16): 「ビットコイン当たりで見て年に約 18 回」 can be read as a tally of movements for a bitcoin or coin. The annual figure is a rate relative to the amount in the large-coin group.  
  Proposed fix: ビットコインでは、金額の大きなコインの動きが少なくなっています。2026 年 12 月初めまでの数字を年率で見ると、使われた量はこのグループにあるビットコインの量の約 18 倍で、近年と同じ水準でした。
- **F8** (major, segment 18): 「差が両端からどのように縮まったか」 does not identify what the two ends are and can sound as if the endpoints of an interval shifted.  
  Proposed fix: 以下では、大きなコインと小さなコインの両方の動きがどう変わって差が縮まったのか（<a href="#gap-two-ways">差を測る二通りの方法</a>）、また、そこから保有者について何がわからないのかを説明します。
- **F9** (critical, segment 24): 「より多く使われました」 makes the chart title read as a comparison of total amounts, not frequency.  
  Proposed fix: ビットコインでは、大きなコインのほうが小さなコインより頻繁に使われましたが、その差は縮まりました
- **F10** (major, segment 25): 「八つのコインの大きさにわたる推定値」 is unclear about what was used for the estimate. It is based on eight size groups, not eight individual coins or exact denominations.  
  Proposed fix: ビットコインの最も大きなコインは最も小さなコインの何倍の頻度で使われたか（八つの金額区分のデータから推定）
- **F11** (major, segment 26): 「二本の棒グラフ」 can mean two charts rather than two bars, and 「当てはめた差」 does not explain what the bars compare.  
  Proposed fix: ビットコインの八つのコイン金額区分のデータから、最も大きなコインが最も小さなコインの何倍の頻度で使われたかを推定し、二本の棒で示しています。2014–19 年は約 54 倍、2023–25 年は 6.5 倍でした。2020–22 年は、差の測り方によって結果が異なります。
- **F12** (major, segment 29): 「二本の棒グラフ」 can mean two charts rather than two bars, and 「当てはめた差」 does not explain what the bars compare.  
  Proposed fix: ビットコインの八つのコイン金額区分のデータから、最も大きなコインが最も小さなコインの何倍の頻度で使われたかを推定し、二本の棒で示しています。2014–19 年は約 54 倍、2023–25 年は 6.5 倍でした。2020–22 年は、差の測り方によって結果が異なります。
- **F13** (major, segment 32): 「八つの大きさすべてを通る直線」 says the line goes through every data point. It is fitted to all eight size groups.  
  Proposed fix: これらは、両端の二つの区分だけを直接比べた値ではなく、八つすべての金額区分のデータに直線を当てはめて求めた推定値です。
- **F14** (critical, segment 35): 「保有量に対する使われた頻度の倍数」 obscures what the multiplier compares. It is the ratio of the two groups’ rates, with each rate normalized by the amount in its group.  
  Proposed fix: 推定した頻度の比：最も大きなコインは最も小さなコインの何倍使われたか（同じ量のビットコインで比較）
- **F15** (critical, segment 38): 「コインの大きさ同士は…全体で近づきました」 says coin sizes themselves converged and adds that this happened across the board. The English says the rates moved closer, not only at the top.  
  Proposed fix: 2022 年より後には、金額区分ごとのコインの使用頻度の差が縮まりました。変化は、金額が最も大きい区分だけで起きたわけではありません。2014–19 年と 2023–25 年の間に、三つの変化が見られます。
- **F16** (major, segment 39): 「コインは遅くなりました」 describes the coins as slowing down instead of identifying a fall in how often they were used.  
  Proposed fix: 0.01 から 1 ビットコインのコインは、使われる頻度が下がりました。2023–25 年の頻度は、2014–19 年の五分の一から三分の一でした。
- **F17** (major, segment 40): 「コインは速くなり」 suggests faster movement. The change was in annual frequency, and the annual unit applies to both figures.  
  Proposed fix: 最も小さなコインが使われた頻度は、年に一回未満から年に約二回に上がりました。
- **F18** (major, segment 41): 「最も大きなコインも遅くなりました」 describes movement speed. The figures are annual rates, including 74 and 17.  
  Proposed fix: 最も大きなコインも、使われる頻度が下がりました。100 ビットコイン以上のコインの年間の使用頻度は、2014–19 年の 44 回、2020–22 年の 74 回から、17 回になりました。
- **F19** (major, segment 43): 「2026年12月8日までの大きなコイン」 attaches the cutoff to the coins rather than to the measurement, and the standalone title does not identify Bitcoin.  
  Proposed fix: 2026年12月8日まで、ビットコインの大きなコインは近年と同じ頻度で使われました
- **F20** (critical, segment 44): 「保有量に対して年に何回」 does not make clear how the annual figure relates to the amount held, leaving it open to a reading as an event count.  
  Proposed fix: 100 ビットコイン以上のコインで、年間に使われたビットコインは保有量の何倍だったか（四つの期間）
- **F21** (critical, segment 45): 「毎年どれだけ」 suggests a separate measurement for each calendar year, rather than annual rates for the periods being compared. 「2026 年は…取っておきました」 does not identify the data as what was held back.  
  Proposed fix: ビットコインの最も大きなコイン（100 ビットコイン以上）が年に何回使われたかを、同じ量のビットコインで比べたグラフです。2026年12月8日までのデータを年率にすると 18.0 回で、2023–25 年の年 16.8 回に近い値でした。2026 年のデータは、作業の最後まで別に取っておきました。
- **F22** (critical, segment 48): 「毎年どれだけ」 suggests a separate measurement for each calendar year, rather than annual rates for the periods being compared. 「2026 年は…取っておきました」 does not identify the data as what was held back.  
  Proposed fix: ビットコインの最も大きなコイン（100 ビットコイン以上）が年に何回使われたかを、同じ量のビットコインで比べたグラフです。2026年12月8日までのデータを年率にすると 18.0 回で、2023–25 年の年 16.8 回に近い値でした。2026 年のデータは、作業の最後まで別に取っておきました。
- **F23** (major, segment 51): 「年間の率で終わっています」 does not tell the reader what a line’s endpoint represents. The years and rates are also compared directly as 「18.0 は 2023–25 年…に近く」.  
  Proposed fix: <b>読み方：</b>各線の先端は、それぞれの期間に 100 BTC 以上のコインが使われた年間の頻度を示します。白抜きの点は、2026年12月8日までのデータを通年に換算した値です。年 18.0 回で、2023–25 年の 16.8 回に近く、2020–22 年の 74.4 回をはるかに下回りました。
- **F24** (critical, segment 54): 「保有量に対して年に何回」 can be read as a tally of events. The table reports the annual amount used relative to the amount held.  
  Proposed fix: 100 BTC 以上のコインで、年間に使われたビットコインは保有量の何倍だったか
- **F25** (major, segment 59): 「誰の支出頻度も」 suggests how often people make expenditures. The hypothesis concerns use of coins, which includes movements that are not payments.  
  Proposed fix: あるいは、誰もコインを使う頻度を変えなかったとしても、保有されている中くらいの大きさのコインに、より多くのビットコインが集まったのかもしれません。
- **F26** (critical, segment 60): 「誰がそれを起こしたのか」 changes the limitation from not knowing who spent or held the bitcoin to not knowing who caused the change.  
  Proposed fix: 比べているのは二つの年だけなので、変化がいつ起きたかはわかりません。また、誰がビットコインを使ったのか、誰が保有していたのかも言えません。
- **F27** (critical, segment 62): 「平均的な一日で保有されていた」 can suggest holdings on one representative day instead of average daily holdings; 「年にほぼ 45」 leaves the unit unstated and does not use the glossary’s approximation.  
  Proposed fix: 一つの金額区分、100 BTC 以上のコインで考えます。一年間にその区分のコインから使われたビットコインの量を合計し、その区分にあったビットコインの一日当たりの平均量で割りました。2014 年から 2025 年で平均すると、年に約 45 回でした。
- **F28** (major, segment 64): 「サイズと年ごとの完全な方法」 suggests different methods for different sizes and years. The English points to the full method and the coverage of every size and year.  
  Proposed fix: 詳しい測定方法と、すべての金額区分・年の結果は、<a href="#how-we-measured">方法と全結果</a>にあります。
- **F29** (critical, segment 67): 「あるサイズ帯を誰が保有しているのか、なぜ動くのか」 makes the size band what is owned and what moves. The limitation concerns the coins in each band.  
  Proposed fix: 各サイズ帯のコインを誰が保有しているのか、なぜそのコインが動くのかは言えません。また、誰かを特定しようともしていません。
- **F30** (critical, segment 69): The gloss 「sat は…一億分の一。0.00001 ビットコイン」 can attach 0.00001 bitcoin to one sat rather than to 1,000 sats. 「現れるのは…だけです」 also changes what can appear into what does appear.  
  Proposed fix: <b>除外しているもの。</b>事前に定めたルールにより、1,000 sats（0.00001 ビットコイン）未満のコインは除外しました。1 sat はビットコインの一億分の一です。Lightning Network（ビットコインの主要な記録の外で支払いを行う仕組み）などで行われる支払いは、その記録に一件ずつは現れません。記録に現れ得るのは、そうした支払いに資金を供給したり、決済したりするトランザクションだけです。
- **F31** (critical, segment 77): 「丸ごと使い切った金額」 says the amount has already been used up, contradicting the definition of an unspent coin. The first use of transaction output also lacks the required 「出力（アウトプット）」 gloss.  
  Proposed fix: まだ使われていないビットコインです。一つのトランザクションで作られ、後のトランザクションで丸ごと使い切られる金額を指します。（技術的には、トランザクションの「未使用の出力（アウトプット）」です。）ウォレットの残高は、たいてい複数のコインで構成されています。
- **F32** (major, segment 90): 「文脈を与える研究」 can label the linked study as the one providing context. The English says the current study provides context for the linked one.  
  Proposed fix: <b>この研究が背景を補う研究：</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [ビットコインは以前より多く使われているのでしょうか、それとも少なくなっているのでしょうか。]。
- **F33** (critical, segment 103): 「10,000 BTC 以上で作られた」 can suggest the amount used to create the coins. 「b8 の使用の 54%」 leaves open whether the share is of coin counts or bitcoin amount.  
  Proposed fix: H3 作成時の金額が 10,000 BTC 以上だったコインを除くと（2020–22 年に b8 から使われたビットコインの量の 54% を占め、使われたときの平均経過日数は 0.7 日）、2020–22 年の b8 の回転は最大で 47% 下がります（74.4 から、下がっても 39.3 まで）。
- **F34** (major, segment 105): 「P009b（構成、勾配は残る）」 does not say what the gradient survives. It remains after accounting for the mix of transaction kinds.  
  Proposed fix: P009b（トランザクションの種類の構成をそろえても勾配は残る）
- **F35** (major, segment 106): 「効果が数えられる」 suggests counting effects. The threshold determines how large an effect must be to count for the decision.  
  Proposed fix: 「基準」とは、判定で効果を認めるために必要な効果の大きさです。
- **F36** (critical, segment 107): 「三つのプロトコル（二、三、四）」 can be read as protocol numbers, not the number of hypotheses per protocol. 「ほかと同時のものではありません」 obscures the disclosure that the intervals do not provide joint 95% coverage.  
  Proposed fix: 多重検定：三つのプロトコルでそれぞれ二つ、三つ、四つ、計九つの仮説を検定し、さらに副次的なチェックを一つ行いました。それぞれを事前に定めた個別の基準で判定しました。多重検定の補正は行っていません。各区間は個別の 95% 区間であり、区間全体について同時に 95% の被覆を保証するものではありません。
- **F37** (major, segment 113): The first use of 「チェーン」 leaves the glossary’s required loanword gloss out of the definition of an observation.  
  Proposed fix: 観察はチェーン（ビットコインの公開取引記録）が示すものを数え
- **F38** (major, segment 118): 「単純な一入力の送金」 can be read as a subset of actual money transfers. The subset is defined by transaction structure, not by whether funds changed hands.  
  Proposed fix: 単純な一入力トランザクションに限ると 4.40 倍（2.89–7.16）、2014–2025 年。
- **F39** (major, segment 120): 「サービス間の送金」 adds a requirement that transfers be between services. 「トランザクションの種類をそろえても」 can imply using the same kinds rather than standardizing their proportions.  
  Proposed fix: サービス事業者による移動、おつり、コインの選び方、手数料は、考えられる仕組みですが、回転についてはどれも検定していません。トランザクションの種類の構成比をそろえると（P009b）、使われたときの経過日数の差は 13.9 倍から 4.78 倍に縮まりますが、原因は特定できません。
- **F40** (critical, segment 123): 「10,000 BTC 以上で作られた」 obscures that the threshold is the coin’s amount at creation, and 「使われた価値」 can suggest monetary valuation rather than the quantity of bitcoin moved.  
  Proposed fix: 作成時の金額が 10,000 BTC 以上だったコインは、2020–22 年に 100+ BTC のコインから使われたビットコインの総量の 54% を占めました（コイン単位で平均した、使用時の経過日数は 0.7 日）。
- **F41** (critical, segment 128): The gloss can attach 「0.00001 ビットコイン」 to one sat rather than to 1,000 sats. 「現れるのは…だけです」 turns possible appearance into actual appearance.  
  Proposed fix: <b>除外しているもの。</b>事前に定めたルールにより、1,000 sats（0.00001 ビットコイン）未満のコインは除外しました。1 sat はビットコインの一億分の一です。Lightning Network（ビットコインの主要な記録の外で支払いを行う仕組み）などで行われる支払いは、その記録に一件ずつは現れません。記録に現れ得るのは、そうした支払いに資金を供給したり、決済したりするトランザクションだけです。
- **F42** (critical, segment 129): 「すぐに再び使われるコインの率」 can mean the percentage of coins used again, or that a single coin can be used twice. The limitation is that rapid same-day movement increases the measured turnover rate.  
  Proposed fix: 同じ日のうちに作られて使われたコインは、使われたビットコインの量には加わりますが、日末の保有量には一切加わりません。そのため、ビットコインが短時間で繰り返し動くと、回転率が高くなります。
- **F43** (major, segment 131): The first use of 「コインベース」 is unglossed in the definition governing which transaction outputs are included.  
  Proposed fix: <b>コイン：</b>コインベーストランザクション（各ブロックで採掘報酬を受け取るためのトランザクション）を含む、あらゆるトランザクションから作られた、1,000 sats 以上の使用可能なトランザクション出力。
- **F44** (major, segment 134): 「作られたコインと sats、使われたコインと sats」 can sound like lists of individual coins and sats rather than the two kinds of aggregate: coin counts and amounts in sats.  
  Proposed fix: 結果は、UTC の日と金額区分ごとに一行です（作られたコインの件数と合計額、使われたコインの件数と合計額、使われたコインの経過期間の合計。金額の単位は sats です）。
- **F45** (major, segment 137): 「10,000 BTC 以上で作られたコインの境界」 can be read as a size cutoff or coin boundary, not upper and lower bounds on the stock of that group.  
  Proposed fix: 作成時の金額が 10,000 BTC 以上だったコインのストックの上限・下限は、別のチェーン全体の走査（ブロック 979,718 まで）から求めました。この走査では、作成時点を 1,000 ブロックごとの区間で、使用時点を月単位で記録しています。
- **F46** (critical, segment 144): 「その帯が一年に平均保有量の十倍を使った」 makes the size band the spender. 「平均的な一日にあった」 also obscures the average daily denominator.  
  Proposed fix: 金額区分ごとに、そこにあるビットコインの量を基準として、どれだけ頻繁に使われたかを測ります。一年間にその区分のコインから使われたビットコインの量を、その区分にあったビットコインの一日当たりの平均量で割ります。研究者はこれを<b><dfn>回転</dfn></b>と呼びます。回転が 10 なら、一年間にその区分のコインから使われた量は、平均保有量の十倍だったという意味です。
- **F47** (major, segment 170): 「八つのコインのグループ」 can be read as a group of eight coins, rather than eight groups arranged by coin size.  
  Proposed fix: ビットコインのコインを金額の小さいものから大きいものまで八つのグループに分け、各グループで年に何回使われたかを示します。
- **F48** (major, segment 171): 「八つの大きさそれぞれが…使われた」 makes sizes the things used. 「コインがはるかに近くに並んで」 does not tell a standalone reader that the rates moved closer.  
  Proposed fix: ビットコインのコインを金額で八つのグループに分け、三つの期間それぞれの年間の使用頻度を点で示した図です。2023–25 年には、大きなコインと小さなコインの頻度の差が以前よりずっと小さくなりました。
- **F49** (major, segment 181): 「八つの大きさそれぞれが…使われた」 makes sizes the things used. 「コインがはるかに近くに並んで」 fails to identify the rates as what converged.  
  Proposed fix: ビットコインのコインを金額で八つのグループに分け、三つの期間それぞれの年間の使用頻度を点で示した図です。2023–25 年には、大きなコインと小さなコインの頻度の差が以前よりずっと小さくなりました。
- **F50** (major, segment 191): 「八つの大きさが…近くに並んでいます」 leaves the reader to infer what the dots’ proximity means. The caption should identify the size groups’ measured frequencies as what converged.  
  Proposed fix: <b>読み方：</b>2023–25 年（最も濃い点）には、ビットコインの八つのコイン金額区分で、使われた頻度の差が以前よりずっと小さくなりました。各行は一つの金額区分、各点は一つの期間です。点が右にあるほど、同じ量のビットコインで比べたときに頻繁に使われたことを示します。八つの区分すべてのデータから推定した頻度の比は、2014–19 年の約 54 倍から 2023–25 年の 6.5 倍に縮まりました。
- **F51** (major, segment 202): 「コインに保有されていた価値が…何回使われたか」 can suggest the same value was repeatedly spent. The label describes an annual rate relative to the amount in each group.  
  Proposed fix: 金額区分ごとに、年間に使われたビットコインの量が、その区分の保有量の何倍だったかを示します。
- **F52** (major, segment 205): 「八つの帯の ln 回転…を通る直線」 claims that the line goes through every point. 「下から上へ読み取ります」 does not identify the smallest and largest bands as the endpoints being compared.  
  Proposed fix: 検定した統計量は、直線の当てはめから求めた比です。八つの金額区分（区分番号 1 から 8）の回転の自然対数に直線を当てはめ、最小区分と最大区分の推定値から比を求めます。
- **F53** (major, segment 212): 「八つすべてを通る直線」 implies that all eight observed values lie on the fitted line. That misstates why the fitted ratio can move differently from the observed endpoint ratio.  
  Proposed fix: 0.001 BTC から 100 BTC までの五つの帯は下がったため、八つすべての帯のデータに当てはめた直線は、上端が高くても傾きが緩やかになります。
- **F54** (critical, segment 230): 「コインの支出額」 and 「b8 の支出価値」 describe expenditure by coins rather than the amount of bitcoin used from the relevant outputs, including nonpayment movements.  
  Proposed fix: 作成時の金額が 10,000 BTC 以上だったコインから使われたビットコインの量は、月ごとに正確にわかりますが、ストックは上限と下限の間でしか特定できません。／b8 のコインから使われたビットコインの総量のうち、これらのコインから使われた分の割合：5%（2014–19）、54%（2020–22）、14%（2023–25）。
- **F55** (critical, segment 236): 「支出の変化」 makes the numerator change sound like a change in purchases or outlays. It measures the amount of bitcoin used from each group.  
  Proposed fix: <b>2016 年から 2025 年への変化の分解（記述的であり、検定ではありません）：</b>回転の自然対数の変化を、使われたビットコインの量の変化とストックの変化に分けました。0.001–0.01 BTC：ストック +357%。0.01–0.1 BTC：使われた量 −50%、ストック +223%。0.1–1 BTC：−68%、+173%。1–10 BTC：−71%、+60%（低下の 72% は使われた量の減少による）。10–100 BTC：−66%、+5%（95%）。100+ BTC：−81%、+23%（89%）。
- **F56** (critical, segment 273): 「どれだけ頻繁かは大きく変わった」 says absolute frequency changed. The main finding here is that how much more often larger coins were used relative to smaller coins changed.  
  Proposed fix: ただし、大きなコインが小さなコインの何倍の頻度で使われたかは大きく変わりました。したがって、金額による頻度の差は、このシステムの固定的な特徴ではありません。
- **F57** (major, segment 283): 「一入力の送金」 can imply confirmed monetary transfers. This hypothesis restricts a calculation to a transaction structure.  
  Proposed fix: H2：単純な一入力トランザクションに限った R の 95% 下限 ≥ 2
- **F58** (critical, segment 289): 「勾配は構成後も残る」 sounds like the gradient persists after transactions are assembled. The pre-set outcome is that the gradient remains after adjusting for the mix of transaction kinds. 「使われる側」 also obscures that the check uses only data on coins that were used, not the stock.  
  Proposed fix: 事前に固定した結果区分：<b>トランザクションの種類の構成をそろえても勾配は残る</b>。／ここで扱うのは使われたコインだけです。この研究の主な尺度である回転（フロー ÷ ストック）は、ここでは再計算していません。
- **F59** (major, segment 291): 「誰の支出頻度も」 suggests how often people make expenditures. The hypothesis concerns use of coins, which includes movements that are not payments.  
  Proposed fix: あるいは、誰もコインを使う頻度を変えなかったとしても、保有されている中くらいの大きさのコインに、より多くのビットコインが集まったのかもしれません。
- **F60** (critical, segment 292): 「支出を変える」 suggests changes in outlays rather than in the amount of bitcoin used from a group. 「どの帯に金額が入るかが変わる」 also leaves it unclear that price changes affect the band for a given amount, not the band of an existing coin.  
  Proposed fix: ウォレットのコイン選択とおつりの既定設定、まとめて送るバッチ処理、コインの統合（多数の少額のコインを一つにまとめること）でも、同じことが起こり得ます。価格変動で、同じドル額が固定されたビットコイン建ての区分のどれに当たるかが変わることも考えられます。使われたビットコインの量に影響するもの、保有量に影響するもの、その両方に影響するものがありますが、ここではどれも検定していません。
- **F61** (critical, segment 293): 「誰がそれを起こしたのか」 changes the limitation from not knowing who used or held the bitcoin to not knowing who caused the change.  
  Proposed fix: 比べているのは二つの年だけなので、変化がいつ起きたかはわかりません。また、誰がビットコインを使ったのか、誰が保有していたのかも言えません。したがって、変化が個々の保有者の行動を反映しているのかどうかは、まだわかりません。
- **F62** (critical, segment 296): 「変わるもの」 drops the conditional in “What it would change” and can make the table’s hypothetical effects read as established ones.  
  Proposed fix: この説明が当てはまる場合に変わるもの
- **F63** (critical, segment 298): 「検証済み」 can mean verified. The English says that age at spending was tested and then separately reports the result.  
  Proposed fix: 使われたときの経過日数について検定（構成チェック）：差は 13.9 倍から 4.78 倍に縮まりましたが、残りました。
- **F64** (critical, segment 300): 「管理方法を変えた」 asserts that operators changed their practices. This row names an untested possible explanation.  
  Proposed fix: 少数の大規模な事業者がウォレットの管理方法を変えた可能性
- **F65** (critical, segment 303): 「コストを上げたり下げたりした」 asserts an effect of fees that the table identifies as untested.  
  Proposed fix: 年によって、手数料が少額のコインを動かすコストを高くしたり低くしたりした可能性
- **F66** (major, segment 308): 「使用と保有量」 pairs an activity with an amount. The two quantities that can change are the amount of bitcoin used and the amount held.  
  Proposed fix: どの金額区分でも、使われたビットコインの量と保有量の両方
- **F67** (major, segment 309): 「帯の間で金額が移る」 can suggest that existing coins change band when the price moves. The next cell identifies the comparison as the band corresponding to a given dollar amount.  
  Proposed fix: 価格変動で、同じドル額が固定されたビットコイン建ての区分のどれに当たるかが変わること
- **F68** (major, segment 316): 「その年々について一つを加えます」 does not clearly identify what the study contributes: a measurement of turnover normalized by each size group’s stock.  
  Proposed fix: 私たちが確認した研究の中に、2014 年から 2025 年について、コインの金額区分ごとに、保有量を基準とする回転を測ったものは見つかりませんでした。この研究では、その期間についてこの尺度を算出しました。
- **F69** (major, segment 317): 「オンチェーン支出」 and 「出力の大きさ別に分けた支出」 suggest expenditures, although the passage explicitly discusses records that include movements within one operator.  
  Proposed fix: 冒頭は「オンチェーンで使われたビットコインの未調整の集計には、事業者内の移動も含まれます。」に、ダッシュボードの文は「商用のダッシュボードにも、使われたビットコインの量を出力の大きさ別に示したものがあります。」に変更します。
- **F70** (critical, segment 319): 「8 年で最も多く使われ」 can make the ranking refer to total volume instead of turnover. 「最も単純な一つのコインを送る場合」 can be read as a transaction that sends one output; the subgroup is defined by one input.  
  Proposed fix: 100 BTC 以上の帯は、12 年のうち 8 年で回転が最も高く、三番目を下回った年はありません。／2023–25 年には、最も単純な一入力トランザクションに限ると、小さなコインのほうが使われたときの経過日数が長いとは言えなくなりました（単一の推定値、0.78）。
- **F71** (critical, segment 321): 「各コインの大きさが…使われた」 makes sizes the things used, and 「保有量に対して年に何回」 is unclear about what is normalized.  
  Proposed fix: 2014 年から 2025 年まで、コインの金額区分ごとに、年間に使われたビットコインが保有量の何倍だったかを示します。色が濃いほど頻度が高くなります。
- **F72** (critical, segment 322): 「ほとんどの年」 means almost all years, not the majority stated in English. The page reports 8 of 12.  
  Proposed fix: 最も大きなコイン（100 ビットコイン以上）の列は、過半数の年でその年の行の中で最も色が濃く、2022 年に年 106.8 回でピークに達しました。
- **F73** (critical, segment 332): 「ほとんどの年」 means almost all years, not the majority stated in English. The page reports 8 of 12.  
  Proposed fix: 最も大きなコイン（100 ビットコイン以上）の列は、過半数の年でその年の行の中で最も色が濃く、2022 年に年 106.8 回でピークに達しました。
- **F74** (major, segment 342): 「同じ倍率で速くなります」 makes the color scale sound like a measure of movement speed. It encodes a multiplicative increase in frequency.  
  Proposed fix: 色が一段濃くなるごとに、使われた頻度がおおよそ同じ倍率で高くなります。
- **F75** (major, segment 354): 「コインに保有されていた価値が…何回使われたか」 can suggest the same value was repeatedly spent, rather than an annual rate relative to the amount in each group.  
  Proposed fix: 金額区分ごとに、年間に使われたビットコインの量が、その区分の保有量の何倍だったかを示します。
- **F76** (critical, segment 359): 「使われた分の半分超」 does not name what the share measures. The standalone title can be read as a share of coins or transactions, rather than a share of the bitcoin amount used.  
  Proposed fix: 2020–22 年、ビットコインの大きなコインから使われた量の半分超は、特に大きなコインからでした
- **F77** (critical, segment 360): 「最も大きなコインの割合。人ではなくコインを数えています」 reads as a share of the number of coins. The numerator and denominator are both amounts of bitcoin used.  
  Proposed fix: ビットコインの大きなコインから使われた総量のうち、特に大きなコインから使われた量の割合です。人の行動ではなく、コインの動きを集計しています。
- **F78** (critical, segment 361): 「最も大きなコインが…全体の半分超を占めました」 leaves it unclear whether the bars report a share of coin counts or of bitcoin moved.  
  Proposed fix: 三本の棒で、ビットコインの大きなコインから使われた総量のうち、特に大きなコインから使われた量の割合を期間別に比べています。2020–22 年は半分を超え、ほかの二つの期間はそれよりずっと低い割合でした。人ではなくコインの動きを集計しています。
- **F79** (critical, segment 366): 「最も大きなコインが…全体の半分超を占めました」 leaves it unclear whether the bars report a share of coin counts or of bitcoin moved.  
  Proposed fix: 三本の棒で、ビットコインの大きなコインから使われた総量のうち、特に大きなコインから使われた量の割合を期間別に比べています。2020–22 年は半分を超え、ほかの二つの期間はそれよりずっと低い割合でした。人ではなくコインの動きを集計しています。
- **F80** (critical, segment 384): 「各コインの大きさが保有量に対して年に何回使われたか」 makes size the thing used and obscures the amount-normalized comparison.  
  Proposed fix: 三つの期間について、コインの金額区分ごとに、年間に使われたビットコインが保有量の何倍だったかを示します。
- **F81** (major, segment 385): 「スロープチャート」 adds an opaque loanword to standalone alt text. 「各大きさが保有量に対して年に何回使われたか」 does not clearly state what is measured.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が保有量の何倍だったかを、三つの期間にわたって線で示した図です。100 ビットコイン以上のコインは 43.7、74.4、16.8 倍、最も小さなコインは 0.66、0.65、1.95 倍でした。2023–25 年には線が互いに近づいています。
- **F82** (major, segment 395): 「スロープチャート」 adds an opaque loanword to standalone alt text. 「各大きさが保有量に対して年に何回使われたか」 does not clearly state what is measured.  
  Proposed fix: ビットコインのコインを金額別に分け、年間に使われた量が保有量の何倍だったかを、三つの期間にわたって線で示した図です。100 ビットコイン以上のコインは 43.7、74.4、16.8 倍、最も小さなコインは 0.66、0.65、1.95 倍でした。2023–25 年には線が互いに近づいています。
- **F83** (major, segment 404): 「当てはめた差」 leaves a standalone chart note without a recognizable comparison. The values are estimated ratios of use frequency for the largest and smallest coins.  
  Proposed fix: ビットコインの最も大きなコインが最も小さなコインの何倍の頻度で使われたかの推定値：54 倍、38 倍、次いで 6.5 倍。
- **F84** (major, segment 405): 「サイズ同士の振る舞いが似てきている」 leaves the chart’s measured comparison implicit, and 「倍率がかかります」 does not explain how to read the scale.  
  Proposed fix: 線が近づくほど、金額区分ごとの使用頻度の差が小さいことを示します。目盛りは、値を一定量ずつ足すのではなく、倍率で刻んでいます。
- **F85** (major, segment 416): 「コインに保有されていた価値が…何回使われたか」 can suggest the same value was repeatedly spent rather than an annual rate relative to the amount in each group.  
  Proposed fix: 金額区分ごとに、年間に使われたビットコインの量が、その区分の保有量の何倍だったかを示します。
- **F86** (critical, segment 418): 「コインからの支出」 and 「支出の減少」 recast the measured quantity as expenditure. The breakdown concerns bitcoin moved, not purchases.  
  Proposed fix: 0.01 から 1 BTC のコインから使われたビットコインの量も減りました。1 BTC 以上のコインでは、主に使われた量が減ったことで頻度が下がり、その減少分は頻度の低下の 72% から 95% を占めました。最も小さなコインでは、使われた量が保有量より大きな割合で増えたため、使用頻度が上がりました。
- **F87** (critical, segment 422): 「そのサイズが大きく変化した」 says coin size changed instead of use frequency. 「倍々になります」 specifically suggests doubling, which the listed scale does not do.  
  Proposed fix: <b>2022 年より後、金額区分による使用頻度の差は縮まりました。</b>各行は一つの金額区分を表し、各点はその区分のコインが一つの期間にどれだけ頻繁に使われたかを示します。点が離れているほど、その区分の使用頻度は期間によって大きく異なります。目盛りは倍率で刻んでいます：1、3、10、30、100。2023–25 年（濃い点）には、区分ごとの頻度の差が以前よりずっと小さくなりました。
- **F88** (critical, segment 425): 「高額紙幣は貯蓄として広く保有されていました」 is a separate statement of fact. In the English, the savings clause remains within the account of the European Central Bank’s estimate.  
  Proposed fix: <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">欧州中央銀行</a>は、2019 年にはユーロ紙幣の総額の約 80% がユーロ圏内の支払いに使われておらず、高額紙幣は貯蓄として広く保有されていたと推計しました。
- **F89** (major, segment 426): 「送られた金額におつりを加えたもので決まり」 says an individual coin’s size is the sum of what was sent and the change. Elsewhere the source makes clear that change comes back as a separate coin.  
  Proposed fix: コインは紙幣とは違い、送られる金額に応じて作られ、おつりがあれば、その金額のコインも別に作られます。
- **F90** (major, segment 428): 「非常に大きなコインが使われた急増が含まれていました」 is machine-like and leaves unclear what surged.  
  Proposed fix: 最も大きなコインが最も活発だった期間には、作られて間もない非常に大きなコインが集中的に使われた時期がありました。
- **F91** (major, segment 429): 「各コインの大きさが、その保有量に対してどれだけ頻繁に使われるか」 makes a size the thing used and the holder of the denominator. 「一つを加えます」 leaves the contribution unidentified.  
  Proposed fix: <b>この研究で新たに示したこと：</b>私たちが確認した研究の中に、2014 年から 2025 年について、コインの金額区分ごとに、保有量を基準としてコインが使われた頻度を測ったものは見つかりませんでした。この研究では、その期間についてこの頻度を測りました。
- **F92** (major, segment 449): 「作られたコインと sats、使われたコインと sats」 can make the disclosure read as publication of individual coin records. The day-by-band table contains counts and amounts.  
  Proposed fix: （作られたコインの件数と合計額、使われたコインの件数と合計額、使われたコインの経過期間の合計。金額の単位は sats。2009-01-03 から 2026-12-09）
- **F93** (major, segment 454): 「社内のコミット」 adds a corporate setting to a provenance statement that says only that the commit was internal.  
  Proposed fix: 両方の「社内のコミット」を「内部のコミット」に変更します。
- **F94** (major, segment 460): 「コミット（社内の記録）」 adds a corporate setting to the study’s internal record.  
  Proposed fix: コミット（内部の記録）
- **F95** (critical, segment 461): 「構成後も」 suggests that the gradient persisted after transactions were assembled. This outcome concerns persistence after adjustment for the mix of transaction kinds.  
  Proposed fix: 完了（2026年12月12日）：トランザクションの種類の構成をそろえても勾配は残りました。
- **F96** (critical, segment 468): 「実行の後に作成した、期間の検定のマニフェストの…」 can attach the post-run timing to the manifest. It is the timestamp that came after the run.  
  Proposed fix: 期間の検定のマニフェストに、実行後にビットコイン上でタイムスタンプを付けた
- **F97** (critical, segment 470): 「機械可読な出力（data/p009c_correction.json）の訂正記録」 identifies the correction filename as the name of the output being corrected. 「確認としての結果の置き換え」 also obscures that the correction is not a replacement confirmatory result.  
  Proposed fix: 期間の検定の機械可読な出力に対する訂正記録（data/p009c_correction.json）です。これは別ファイルであり、検定を再実行したものでも、確認結果に取って代わるものでもありません。元の凍結出力（data/p009c_results.json）も変更せず、そのまま併せて公開しています。H3 の判定は、明文化した判定ルールに従います。

## Could not verify

- The exact titles and translated headings on linked pages not supplied here, including whether “outputs” in segment 450 is a published artifact name that must remain unchanged or a translatable section label.
- The rendered charts and page layout, including which labels are reused independently, whether any corrected text would be clipped, and whether other page elements precede the supplied first uses of glossary terms.
