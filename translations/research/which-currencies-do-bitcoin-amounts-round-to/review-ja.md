# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dd3e4041b99c304f6f4c440d0f7edcf4d7214130d34da818fbc29d34e7f46b4c`; 47182 tokens in, 16246 out; about $0.13.

## Verdict

Only after the fixes below. The translation is not ready to publish as a labelled translation: several summaries and chart descriptions blur the difference between an observed count and an excess over the expected count, and some passages change the strength or scope of the study’s limitations.

## Findings

- **F1** (major, segment 1): 「ドルの額に合っているか」 can read as asking whether the dollar figures are correct, rather than whether the Bitcoin amounts correspond to round figures when expressed in dollars.  
  Proposed fix: ビットコインの金額は、ドルで見ると50ドルのような切りのいい額になりますか？
- **F2** (major, segment 2): In the standalone description, 「主に米ドルを指しています」 does not tell the reader what points to the dollar; it can sound as though the recorded amounts are denominated in dollars. 「トランザクション」 is also left unexplained for a general reader.  
  Proposed fix: 2020年から2026年までの約十億件のビットコインのトランザクション（記録上の取引）を調べると、切りのいい金額のパターンは主に米ドルで見られました。円、ポンド、人民元ではパターンは検出されませんでした。
- **F3** (major, segment 4): 「ドルの額に合っているか」 can be read as a question about whether the dollar figures are correct, rather than whether the amounts are round in dollars.  
  Proposed fix: ビットコインの金額は、ドルで見ると50ドルのような切りのいい額になりますか？
- **F4** (major, segment 6): 「合計すると」 suggests adding up the amounts themselves. The English pools many observations to look for a pattern. 「探したのは五つの通貨」 also makes the currencies, rather than their traces, the objects of the search.  
  Proposed fix: そうした送金をまとめて見ると、50ドルや100ユーロのように、ある通貨で切りのいい金額が、記録にわずかな痕跡を残すかもしれません。〔末文〕痕跡を探したのは、ドル、ユーロ、円、ポンド、人民元の五つの通貨です。
- **F5** (critical, segment 7): 「100件のうち約2.7件は」 presents 2.7 as the observed count rather than the excess above the count predicted from nearby amounts. 「どの単位で決められたかもしれないこと」 also obscures the distinction between a clue and an established denomination.  
  Proposed fix: ドルの痕跡ははっきり見つかりました。10,000ドル未満の金額では、切りのいいドルの額に当てはまった件数は、そのすぐ近くの金額から見込まれる数より、100件あたり約2.7件多くありました。これは、一部の金額がどの単位で決められた可能性があるかを考える手がかりであり、ビットコインを誰が使っているか、利用者がどこに住んでいるかを示すものではありません。
- **F6** (critical, segment 12): 「はるかに少なくなっています」 can imply a decline over time. The English compares how often amounts matched round figures in different currencies, not whether their frequency fell.  
  Proposed fix: <b>2020年以降、10,000ドル未満のビットコインの金額は、ドルに換算すると、切りのいい額のすぐ前後よりも、切りのいい額そのものに当てはまることのほうが多くありました。切りのいいユーロ、円、ポンド、人民元の額に当てはまることは、ドルに比べてはるかに少なくなりました。</b>
- **F7** (major, segment 15): 「山ができました。すぐ隣の金額よりも多かった」 leaves the comparison unclear in a standalone bullet: it is the number of observations that was higher, not the monetary amount.  
  Proposed fix: 2020年以降、ビットコインの金額をドルで見ると、50ドルのような切りのいい額に当てはまった件数は、そのすぐ前後の額に当てはまった件数より多くなりました。ここで分かるのは金額であり、誰が選んだかではありません。
- **F8** (critical, segment 16): 「金額の上乗せ分」 can mean extra money. The roughly 13-fold comparison is between excess counts of round amounts, not monetary values.  
  Proposed fix: 2023年以降、切りのいい額に当てはまった件数から、そのすぐ近くの額の件数をもとに見込んだ分を引くと、ドルでの超過件数はユーロでの約13倍でした。円、ポンド、人民元では、こうした超過はほとんど、またはまったく見られませんでした。
- **F9** (critical, segment 17): 「金額の上乗せ分は、ほとんどが3,000ドル未満の少額」 can read as a claim about the size of a monetary increment. The threshold applies to the amounts in the excess count.  
  Proposed fix: 切りのいいドルの額に当てはまった超過件数のほぼすべては、3,000ドル未満の金額に集中していました。非常に大きな金額では、こうした超過はほとんど見られませんでした。
- **F10** (major, segment 23): 「最初にドルや別の通貨で決めた」 loses the initial calculation in “first worked an amount out.” Later, 「上乗せ分の切りのいい金額」 can be read as an increase in monetary value rather than an excess count.  
  Proposed fix: 記録には、誰かがその金額を最初にドルや別の通貨で計算したかどうかは書かれていません。〔末文〕2020年から2026年11月まで、ドル、ユーロ、円、ポンド、人民元で切りのいい額に当てはまった件数のうち、予想を上回った分の大半は、ドルで切りのいい額に当てはまりました。
- **F11** (major, segment 26): 「予想される数を超える切りのいい金額」 makes the monetary amounts appear to exceed an expected count. The standalone subtitle should identify the difference in counts as the quantity shown.  
  Proposed fix: 切りのいい額に当てはまった件数が、偶然に見込まれる件数をどれだけ上回ったか（通貨別、2023年から2026年11月）
- **F12** (critical, segment 27): 「上乗せはまったくありませんでした」 is not explicitly limited to the yen and pound and can be read as negating the excesses just listed. The per-100 unit is also attached only to the dollar figure.  
  Proposed fix: 2023年から2026年11月までの棒グラフです。10,000ドル未満のビットコインの金額について、切りのいい額に当てはまった件数と、そのすぐ近くの額から見込まれる件数との差は、100件あたりドルで2.57件、ユーロで0.19件、人民元で0.15件（小さすぎて確かとは言えません）、円で−0.01件、ポンドで−0.09件でした。円とポンドでは、超過はまったく見られませんでした。
- **F13** (critical, segment 33): 「上乗せはまったくありませんでした」 can be read as applying to all five currencies rather than to the yen and pound. The per-100 unit is also attached only to the dollar figure.  
  Proposed fix: 2023年から2026年11月までの棒グラフです。10,000ドル未満のビットコインの金額について、切りのいい額に当てはまった件数と、そのすぐ近くの額から見込まれる件数との差は、100件あたりドルで2.57件、ユーロで0.19件、人民元で0.15件（小さすぎて確かとは言えません）、円で−0.01件、ポンドで−0.09件でした。円とポンドでは、超過はまったく見られませんでした。
- **F14** (critical, segment 39): 「16個のうち3個が同じ大きさ」 says three results equalled the yuan result exactly. The comparison counts results at least as large, and the 16 are the yuan’s invented exchange rates.  
  Proposed fix: 人民元の0.15は目立ちません。人民元用の架空の為替レート16個のうち3個で、0.15以上の値が出ました。
- **F15** (critical, segment 46): 「ユーロでは読み取れません」 sounds as though the number is illegible or unavailable. The limitation is that the included 2020–22 data cannot be interpreted for the euro.  
  Proposed fix: 0.22%（ユーロについては解釈できない2020–22年のデータを含みます）
- **F16** (major, segment 55): 「予想される数を超える切りのいいドルの金額」 makes the amounts themselves sound as though they exceed an expected count. The subtitle describes how many extra observations fell near round dollar figures.  
  Proposed fix: 切りのいいドルの額に当てはまった件数が、偶然に見込まれる件数をどれだけ上回ったか（金額帯別、2020年から2026年11月）
- **F17** (major, segment 56): 「切りのいいドルのビットコインの金額」 does not clearly say which unit the amounts are round in. The standalone alt text must distinguish Bitcoin amounts that are round in dollars from amounts that are round in bitcoin.  
  Proposed fix: 2020年から2026年11月までの棒グラフです。ビットコインの金額をドルで見たとき、切りのいい額に当てはまった件数が、偶然に見込まれる件数より金額帯ごとに100件あたり何件多かったかを示します。3,000ドル未満は2.81件、3,000〜10,000ドルは1.06件、10,000〜30,000ドルは1.18件、30,000ドル以上は0.04件です。
- **F18** (major, segment 61): 「切りのいいドルのビットコインの金額」 does not clearly distinguish Bitcoin amounts that are round in dollars from amounts that are round in bitcoin.  
  Proposed fix: 2020年から2026年11月までの棒グラフです。ビットコインの金額をドルで見たとき、切りのいい額に当てはまった件数が、偶然に見込まれる件数より金額帯ごとに100件あたり何件多かったかを示します。3,000ドル未満は2.81件、3,000〜10,000ドルは1.06件、10,000〜30,000ドルは1.18件、30,000ドル以上は0.04件です。
- **F19** (critical, segment 66): 「切りのいいドルの上乗せ割合」 and 「上乗せ分の全体」 can describe money added to dollar amounts. The English distinguishes a rate within a size range from the share of the aggregate excess count.  
  Proposed fix: <b>読み方：</b>切りのいいドルの額に当てはまった件数のうち、偶然に見込まれる件数を上回った分が、その金額帯の全件数に占める割合は、3,000ドル未満で最も高く、30,000ドル以上ではゼロに近い値でした。超過件数全体の97%は、3,000ドル未満に集中していました。30,000ドル以上の0.04は、その金額帯の中での割合であり、切りのいい大口金額の件数ではありません。
- **F20** (major, segment 69): 「金額の上乗せ割合」 can be read as a markup on monetary amounts rather than the share represented by the excess count.  
  Proposed fix: 切りのいいドルの額に当てはまった超過件数の割合
- **F21** (critical, segment 76): 「人ではなくソフトウェアが一因」 can read as excluding people as a cause. The English leaves open whether only part of the lead reflects software rather than people’s choices.  
  Proposed fix: ドルの先行の一部は、人の選択ではなくソフトウェアの設定を反映しているのかもしれません。
- **F22** (critical, segment 79): 「100ドルの1%以内」 can be read as amounts no greater than 1% of $100. The counting band is centred on $100.  
  Proposed fix: すべてのビットコインの金額をその日の終値でドルに換算し、100ドルとの差が100ドルの1%以内に収まるものを数えました。次に、100ドルからもう少し離れた範囲の金額を数えました。その件数から、偶然だけなら100ドル付近に何件入りそうかが分かります。
- **F23** (major, segment 83): 「どの単位で決められたかもしれないこと」 is malformed and obscures the limitation: the pattern is a clue to a possible unit, not proof that a unit was used.  
  Proposed fix: 切りのいいドルの金額は、その金額がどの単位で決められた可能性があるかを考える手がかりであり、証明ではありません。
- **F24** (major, segment 93): 「決められたかもしれないことの手がかり」 makes it unclear whether the clue concerns the unit or whether the amount was set at all.  
  Proposed fix: いいえ。ドルで切りがいいことは、その金額がどの単位で決められた可能性があるかを考える手がかりにすぎません。
- **F25** (major, segment 95): 「メキシコペソが20に近い、スイスフランが1に近い」 leaves the exchange-rate denominator implicit enough to obscure why dollar-round amounts can also look round in those currencies.  
  Proposed fix: たとえば、1ドルが約20メキシコペソ、あるいは約1スイスフランに相当する場合です。
- **F26** (critical, segment 99): 「検定は確定しています」 can mean the test is settled or conclusive. “Fixed” here is a commitment not to replace the original run with later ones. 「その後のデータを使った」 can also suggest that a rerun uses only later data.  
  Proposed fix: 2026年11月30日までのデータで行った検定は、そのまま残します。より新しいデータを使って再実行した場合は、日付を付けた更新として別に報告します。判定が変わった場合は新しい版とし、この版も残します。
- **F27** (major, segment 102): 「五つの国の通貨」 implies five individual countries, whereas five currencies are counted, including the euro. 「指標を繰り返した」 also obscures that the earlier measure was recalculated with a refined estimator.  
  Proposed fix: 最初の研究で行った、ドルとビットコインでの金額の切りのよさの比較を、各国・地域で使われる五つの通貨に広げています。ドルの水準については、整合性を確かめるため、先行研究と同じ指標を改良した推定量で再計算しました。
- **F28** (major, segment 106): 「ビットコインのひとまとまりの単位」 can sound like a denomination rather than a separate piece of bitcoin. In the cited title, 「大きなビットコインのコインほど多く」 can imply a size gradient or an absolute count rather than greater frequency for large coins.  
  Proposed fix: 切りのいいドルの金額で作られたコイン（ビットコインの独立したひとかたまり）は、半端な金額のコインより早く使われる（動かされるという意味で、必ずしも支払いではありません）のでしょうか。<span class="muted"><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins are spent more, but the gap shrank</a> [高額のビットコインのコインはより頻繁に使われますが、その差は縮まりました] と組み合わせて考える問いです。</span>
- **F29** (critical, segment 118): 「実行したとおり、三つとも合格しました」 can read as “as expected, all three passed.” “As run” limits the claim to the tests as actually implemented, given the two differences from the protocol wording.  
  Proposed fix: 実際に行った分析では、三つの検定がすべて基準を満たしました。プロトコルの文言との相違点は二つあり、下に記録しています。副次的な結果は記述的なものです。
- **F30** (critical, segment 120): 「1,000 satの下限を除きます」 does not say that the region below the floor is excluded from the usable width. 「/ 対象出力」 leaves the denominator as outputs rather than their count, and 「ドルから…引いた」 in H2 and H3 can be read as subtracting currency amounts rather than excess rates.  
  Proposed fix: 対象は、1,000 sats（satはビットコインの一億分の一）以上で、OP_RETURNではない出力（アウトプット）です。〔期待件数と超過の定義〕近傍の期待件数 = 背景帯の件数 × 使用可能な幅の比。幅の計算からは1,000 sats未満の領域を除き、ドル以外の通貨では、切りのいいドルの金額から5%以内の領域も除きます（0.001 BTCの倍数に当たる出力も、その通貨の母集団から除きます）。超過 = Σ（近傍件数 − 期待件数）/ 対象出力の件数。〔H2・H3〕H2 ドルの超過から、ユーロ、円、ポンド、人民元の超過を符号付きで合計した値を引いた差 = 2.48パーセントポイント（95%区間2.27〜2.68）、H3 3kドル未満でのドルの超過から、30kドル以上でのドルの超過を引いた差 = 2.77パーセントポイント（95%区間2.59〜2.94）。
- **F31** (critical, segment 122): 「ドルを、ほかの四つの符号付きの合計と比べます」 omits what is summed: the excess estimates. 「段階的な傾きではありません」 does not clearly say that H3 did not test a steady gradient.  
  Proposed fix: H2では、ドルの超過を、ほかの四つの通貨の超過を符号付きで足した値と比較します（ポンドの推定値は負なので、H2は基準を満たしやすくなります）。したがって、四つの別々の一対比較ではありません。五つの通貨の順位は記述的なものです。H3が比べるのは最小と最大の金額帯だけで、金額帯に沿った一貫した傾向を検定するものではありません。
- **F32** (critical, segment 123): 「予想される数を超えて、切りのいい金額にある出力の割合」 can be read as the raw share of round outputs. The excess is the difference between the observed and expected shares, in percentage points.  
  Proposed fix: 「超過」は、切りのいい金額に該当した出力の実際の割合から、そのすぐ近くの金額の件数をもとに見込んだ割合を引いた値です。単位はパーセントポイント（「ポイント」）です。
- **F33** (critical, segment 126): 「研究が同じチェーン上で公表した指標」 says the earlier measure was published on the blockchain, rather than measured on the same chain. 「正確な金額」 means accurate values, not exact matches to round amounts.  
  Proposed fix: <b>過去の研究との重なり：</b>ドルの水準（H1）は、<a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [ビットコイン建ての価格はあるのか、それともすべてドル建てなのか？] で公表した指標を、同じチェーン（ブロックチェーン）のデータを使い、改良した推定量で測り直したものです。今回は単純なトランザクションではなく、すべての出力を対象としました。したがって、新しい証拠ではなく、整合性の確認です。二つの指標は厳密には比較できません。今回は切りのいい額の周辺に幅を設けて基準値で補正し、先行研究では切りのいい額にぴったり一致する金額を数えました。この研究は、その比較を再検定するものではありません。
- **F34** (critical, segment 127): 「その結果は確定しています」 can make the result sound conclusive. The English says that the result for the original cutoff is fixed and is not replaced by the dated rerun.  
  Proposed fix: <b>鮮度：</b>検定の対象は2026年11月30日までのデータで、この期間の結果はそのまま残します。
- **F35** (critical, segment 130): 「出力の2.72パーセントポイント」 can be mistaken for the proportion of outputs that were round. It is the percentage-point difference from the expected share.  
  Proposed fix: 2020年から2026年11月まで、10,000ドル未満の出力で切りのいいドルの額に当てはまった割合は、予想を2.72パーセントポイント上回りました（95%区間2.57〜2.88）。
- **F36** (major, segment 136): 「ドルで決められたことと整合的」 presents dollar denomination as an event the observation agrees with, rather than an interpretation consistent with the observation. In the prose, 「未解決」 also repeats the result label where the glossary calls for 「確定していません」.  
  Proposed fix: 切りのいいドルの金額が見られたことは、金額がドルで決められたという見方と整合的です。それが人々の計算単位を反映しているのか、ウォレットや決済サービスの初期設定がドルであることを反映しているのかは、確定していません。
- **F37** (major, segment 138): 「どの単位で決められたかもしれないこと」 obscures that the round figures are a clue to the possible unit, not an observation of which unit was chosen.  
  Proposed fix: 切りのいいドルの金額は、その金額がどの単位で決められた可能性があるかを考える手がかりであり、証明ではありません。
- **F38** (critical, segment 139): 「上乗せ分の切りのいい金額はずれます」 says the amounts would be off. The limitation is that the estimated excess count would be off.  
  Proposed fix: そうでなければ、切りのいい金額の超過件数の推定にずれが生じることになります。
- **F39** (critical, segment 145): 「金額の1%以内にある出力から…数を引き、すべての対象出力で割った」 fails to specify that both numerator terms and the denominator are counts. The English also states the histogram requirement and that the recomputation was not run; 「必要なため」 turns that into a stated reason.  
  Proposed fix: 両方の帯を使って結果を比較する再計算には、私たちのマシンに残している出力ごとのヒストグラムが必要です。この再計算は行っていません。<b>超過：</b>切りのいい額との差がその額の1%以内に収まる出力の件数から、その額から3–5%離れた帯の件数をもとに、使用可能な幅で調整した期待件数を引き、対象出力の総件数で割ったものです。
- **F40** (critical, segment 154): 「自国の通貨」 adds an inference about the sender’s nationality or home country. The English says only that an amount may have been chosen in a national currency. 「どの通貨で決められたかもしれないこと」 further obscures that the unit is inferred, not observed.  
  Proposed fix: ビットコインには独自の単位がありますが、一部の金額は、各国・地域で使われる通貨のいずれかで決められ、送るときに換算されているのかもしれません。〔手がかりの文〕これにより、誰が送ったかを知らなくても、一部の金額がどの通貨で決められた可能性があるかを考える手がかりが得られます。
- **F41** (critical, segment 155): 「切りのいい数の1%以内」 can be read as amounts no greater than 1% of the reference figure; the band is centred on each round figure. 「どの年も上乗せ分が大きくなっています」 can imply yearly growth, whereas the English says the excess was large in each year.  
  Proposed fix: そのうえで、20、50、100、250のような切りのいい数との差が、その数の1%以内に収まる金額が何件あるかを調べました。〔ドルの年別結果〕ドルではどの年も超過が大きく、10,000ドル未満の金額の件数に対して1.9%から3.2%でした。
- **F42** (major, segment 163): 「通貨と金額帯の組み合わせ」 suggests a single size bin, although the results can use a set of bins. 「検定した日数にわたる」 also substitutes the number of days for the days included.  
  Proposed fix: 通貨と対象となる金額帯の組み合わせごとに、検定対象の全日を集計した値：
- **F43** (critical, segment 173): The placement of 「10,000ドル未満のドルの超過から」 can limit the cutoff to the dollar term. The cutoff applies to all currencies in H2.  
  Proposed fix: H2：10,000ドル未満の金額について、ドルの超過から、ユーロ、円、ポンド、人民元の超過の合計を引いた値
- **F44** (critical, segment 186): 「同じ大きさのプラセボ」 labels the column as exact equality. The counts include placebo estimates equal to or greater than the observed estimate.  
  Proposed fix: 実測値以上のプラセボの数
- **F45** (critical, segment 193): 「読み取らない」 suggests the data were not read. The computed result is not interpreted because of the known estimator artefact identified in the protocol.  
  Proposed fix: 解釈しない（プロトコルに記載された、推定量に由来する既知のずれ）
- **F46** (critical, segment 199): 「読み取らない」 suggests the data were not read. The limitation concerns interpreting the result, not reading the data.  
  Proposed fix: 解釈しない（プロトコルに記載された、推定量に由来する既知のずれ）
- **F47** (critical, segment 297): 「3個が同じ大きさ」 changes the comparison from at least as large as the yuan estimate to exact equality.  
  Proposed fix: 2023〜26年、10,000ドル未満の人民元の推定値は0.154ポイントで、区間は0.053〜0.264とゼロより上ですが、16個のプラセボのうち3個がこの推定値以上でした（プラセボの範囲は−0.262〜0.394）。そのため「検出なし」と判定します。
- **F48** (critical, segment 301): 「三つが同じ大きさ」 says the three null estimates were exactly equal to the yuan estimate, instead of at least as large.  
  Proposed fix: <b>2023〜26年、10,000ドル未満の人民元：</b>0.15ポイント。16個のヌルのうち三つがこの値以上だったため、プラセボと区別できません。
- **F49** (major, segment 311): 「切りのいいドルの額にある金額と近くの金額」 is hard to place in a standalone chart label and can sound like a comparison of monetary values rather than how often the amounts occurred.  
  Proposed fix: ドル換算で切りのいい額に当てはまった件数と、そのすぐ前後の額に当てはまった件数の比較（年別、2020年から2026年）
- **F50** (critical, segment 312): 「ばらつきが大きく」 invents a reason for not trusting the euro points. The English does not attribute the limitation to high variability.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額の年別グラフです。切りのいいドルの額に当てはまった超過件数を示す線は、どの年もはっきりとゼロを上回り、100件あたり1.9〜3.2件でした。ユーロの線は100件あたり0.4件を下回り、2020年から2022年の点は信頼できる値ではありません。
- **F51** (critical, segment 315): 「ばらつきが大きく」 adds an unsupported explanation for why the 2020–22 euro points cannot be trusted.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額の年別グラフです。切りのいいドルの額に当てはまった超過件数を示す線は、どの年もはっきりとゼロを上回り、100件あたり1.9〜3.2件でした。ユーロの線は100件あたり0.4件を下回り、2020年から2022年の点は信頼できる値ではありません。
- **F52** (critical, segment 318): 「白抜きの点は読み取れません」 can mean the points are hard to see or their values cannot be extracted. They are shown but cannot be interpreted.  
  Proposed fix: 2020年から2022年の白抜きの点は解釈できません（理由は、上の通貨別・期間別・金額帯別の表にあります）。
- **F53** (major, segment 329): 「Kapposらの共著者」 credits the co-authors of Kappos and others, rather than Kappos and the co-authors themselves.  
  Proposed fix: <a href="https://arxiv.org/abs/2403.00523">Kapposと共著者ら</a>
- **F54** (major, segment 330): 「各通貨をドルで切りのいい金額から切り離しています」 makes it sound as though currencies themselves were separated. The distinction is between the measured round-amount patterns and amounts that are round in dollars.  
  Proposed fix: この研究では、2020年から2026年についてそのような検定を行い、各通貨での切りのよさを、ドルで切りのいい金額による影響と区別して調べました。
- **F55** (major, segment 333): 「予想される数を超える切りのいい金額」 does not clearly identify an excess count as what is plotted. 「架空のレート」 also leaves the standalone subtitle less explicit than “invented rates” in this chart’s currency comparison.  
  Proposed fix: 切りのいい額の件数が偶然の予想をどれだけ上回ったか。大きな点は各通貨、小さな点は架空の為替レートでの結果です（2023年から2026年11月）。
- **F56** (critical, segment 344): 「三つが同じ大きさ」 claims exact equality. The three comparison rates produced estimates at least as large as the actual yuan estimate.  
  Proposed fix: 人民元の0.15%は架空の為替レートで得られた値の範囲内にあり、そのうち三つの値が0.15%以上でした。
- **F57** (critical, segment 349): 「実際のレートと同じ大きさの架空のレート」 compares exchange rates themselves and requires equality. The column counts comparison rates yielding an excess estimate at least as large as the real-rate estimate.  
  Proposed fix: 実際の為替レートで得た値以上となった架空の為替レートの数
- **F58** (critical, segment 364): 「約2.6件が切りのいいドルの額にあった」 makes 2.6 sound like the total number of round amounts per 100, not the number above expectation. 「3個が同じ大きさ」 also changes the yuan comparison to exact equality.  
  Proposed fix: 2.57%とは、10,000ドル未満の金額100件あたり、切りのいいドルの額に当てはまった件数が、偶然に見込まれる件数より約2.6件多かったという意味です。〔人民元とユーロの文〕人民元の0.15%は、検出できたパターンとは言えません（架空の為替レート16個のうち3個で、この値以上の結果が出ました）。架空の為替レートで得られた値に比べて目立ったのはユーロの0.19%だけで、その差もわずかでした。
- **F59** (critical, segment 365): 「切りのいいドルのビットコインの金額」 blurs which unit is round. The bar explanation also does not clearly say that the expected count is first subtracted and that the difference is then expressed as a share of all amounts in the range.  
  Proposed fix: <b>ドルで切りのいいビットコインの金額は、大半が少額です。</b>各棒は、その金額帯で切りのいいドルの額に当てはまった件数から、偶然に見込まれる件数を引き、その差を同じ金額帯で数えた全件数に対する割合で示したものです。
- **F60** (critical, segment 366): 「偶然から予想される数を超えて切りがよかった金額」 can suggest that individual amounts were identified as being round beyond chance. Each dot represents an aggregate excess share. 「読み取れません」 also obscures that the early euro values are not interpretable.  
  Proposed fix: 各点は、切りのいい額に当てはまった件数から偶然に見込まれる件数を引き、その差をその年の対象金額の全件数に対する割合で示したものです。〔ユーロの注記〕2020年から2022年のユーロの値は白抜きで示しています。この方法では、その期間のユーロについて既知のずれが生じるため、これらの値は解釈できません。
- **F61** (major, segment 368): 「どの国の単位で決められたかもしれないか」 is hard to parse and can shift the question from currency units to countries. 「そのどちらかは分かりません」 can mean one of the two explanations is unknown, rather than that the record cannot distinguish them.  
  Proposed fix: ビットコインの公開記録を使えば、誰の身元も知らなくても、一部の金額がどの通貨の単位で決められた可能性があるかを考える手がかりを探せます。〔末尾〕この結果は、一部の金額が、送り手またはソフトウェアによってドルで決められたという見方と整合的です。記録だけでは、どちらが金額を決めたのかは分かりません。
- **F62** (critical, segment 369): 「必ずしも使用ではありません」 can be read as saying the amounts were not necessarily moved. The English distinguishes economic spending from recorded movements such as change, withdrawals and transfers between a person’s own wallets.  
  Proposed fix: 少額の金額が記録されていても、何かの支払いに使われたとは限りません。おつり、出金、同じ人のウォレット間の移動も含まれます。
- **F63** (critical, segment 370): 「人ではなくソフトウェアが一因」 can exclude people rather than attributing only a possible part of the lead to software. 「データには表れない方向に変えうる」 says the changes occur in directions invisible in the data, rather than that the data cannot tell which way these mechanisms shift amounts.  
  Proposed fix: ドルの先行の一部は、人の選択ではなくソフトウェアの設定を反映しているのかもしれません。〔おつりなどの文〕おつり、手数料の差し引き、バッチ、取引所の出金ルールによって、どの金額が現れるかは変わり得ますが、どちらの方向に変わるかはデータからは分かりません。
- **F64** (critical, segment 373): 「その大半」 asserts that most of the initial euro pattern came from the method. “Much of that” does not establish a majority. 「ユーロは最初、大きく見えました」 also leaves unclear that it was the pattern that looked large.  
  Proposed fix: 100分の1の標本で探索していたとき、最初はユーロのパターンが大きく見えました。そのかなりの部分が手法に由来するずれだと分かり、手法を修正しました。
- **F65** (critical, segment 395): 「研究結果を変えることはありません」 can sound like a statement about what will happen. The English says these exploratory checks cannot change the formal outcome.  
  Proposed fix: <b>探索的な確認：</b><a href="/research/which-currencies-do-bitcoin-amounts-round-to/materials/#exploratory">実行後の確認と、そのスクリプト、対象日の一覧、結果</a>。いずれも研究結果の判定を変更する根拠にはなりません。
- **F66** (major, segment 397): 「証明は…ブロック979,624に刻まれて」 says the proof itself was written into the block. The English says the block attests to the proof.  
  Proposed fix: この証明は、ビットコインのブロック979,624にある記録で裏付けられています。その記録は、一度だけ行った確認の実行の約三時間前のものです。

## Could not verify

- The exact published Japanese titles of the linked Economic Node studies were not supplied. The English link titles and the consistency of the Japanese titles within these segments could be checked, but not the titles on the destination pages.
- The English alt text in segments 334 and 339 does not explicitly say whose invented rates have a maximum of 0.06 per 100. The accompanying table assigns that maximum to the euro comparisons, but the intended scope of the standalone wording cannot be confirmed from the alt text alone.
