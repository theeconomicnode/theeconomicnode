# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c2f0f5650efd5f80f242d037d2ffbde5d87cfc207c3a3f5dbd12fba0b7c86659`; 14867 tokens in, 7715 out; about $0.11.

Segments reviewed this round: [2, 106, 120, 155, 304, 312, 315, 364] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description narrows the finding for the yen, pound and yuan, and several passages need to distinguish more clearly between the Bitcoin amounts measured and the currencies or comparison rates used to measure them.

## Findings

- **F1** (critical, segment 2): 「この傾向は検出されませんでした」 refers back to the dollar finding and can be read as saying only that the same tendency was not detected. The English says that no round-amount pattern was detected for the yen, pound or yuan.  
  Proposed fix: 円、ポンド、人民元のいずれについても、切りのいい金額の現れ方にパターンは検出されませんでした。
- **F2** (major, segment 2): The standalone description leaves 「トランザクション」 unexplained. Retain the glossary term, but give readers who do not know Bitcoin a plain-language gloss.  
  Proposed fix: 2020年から2026年までの約十億件のビットコインのトランザクション（ビットコインの移動などの記録）を調べたところ
- **F3** (major, segment 106): 「切りのいいドルの金額で作られた」 can read as though the coins were created using a dollar amount. The comparison is between coins whose value in dollars was round at creation and coins whose value was not.  
  Proposed fix: 作られた時点でドル換算額が切りのいい数字だったコイン（ビットコインの独立したひとかたまり）は、ドル換算額が半端だったコインより早く使われる（動かされるという意味で、必ずしも支払いではありません）のでしょうか。
- **F4** (major, segment 120): 「暦月を一つずつ復元抽出する」 can make each of the 10,000 bootstrap draws sound like a draw of just one month. The English specifies calendar months as the resampling unit.  
  Proposed fix: 暦月を単位とする復元抽出によるブートストラップ（10,000回の抽出。p値の計算では分子と分母に一を加えます）
- **F5** (major, segment 120): 「対応レートのヌル16個」 does not identify what the 16 comparisons are or what the rates are matched to. These are comparisons using invented rates that move like the real exchange rate, not 16 null findings.  
  Proposed fix: 副次的な記述分析（各2,000回の抽出）では、通貨・期間（2020–22、2023–26）・金額帯ごとに、実際の為替レートと同じ値動きをする16通りの比較用レートで得た値と比べ、0.1パーセントポイントの下限を設けました。
- **F6** (major, segment 120): 「方法に既知のアーティファクトが残る」 locates the artefact in the method. The English says the method leaves an artefact in the euro results for 2020–22, which is why those results are not interpreted.  
  Proposed fix: 2020–22年のユーロの結果には、この方法に起因する既知のアーティファクトが残るため、その結果は解釈しません。
- **F7** (critical, segment 304): 「10,000ドル未満のユーロ」 and 「10,000ドル以上のユーロ」 attach the dollar cutoffs to euro amounts. The cutoffs group Bitcoin amounts by their dollar value; the result in each group is measured in euros.  
  Proposed fix: 2023–26年にドル換算で10,000ドル未満だったビットコインの金額では、ユーロの結果が判定基準の三つの条件をすべて満たしました。同じ期間にドル換算で10,000ドル以上だった金額では、ユーロの結果は対応するプラセボを上回りましたが、下限には届かなかったため、切りのいい金額が多く現れるパターンとは判定せず、裏づけとしても数えません。
- **F8** (major, segment 364): 「架空の為替レートで得られた値と比べて」 drops the currency-specific comparison in “its invented exchange rates.” Immediately after the yuan example, this can sound as though the euro was compared with the yuan’s rates or with a shared set.  
  Proposed fix: 各通貨の値を、その通貨に対応する架空の為替レートで得られた値と比べると、目立ったのはユーロの0.19%だけで、その差もわずかでした。

## Could not verify

- Page-wide first-use glosses and terminology consistency against the segments omitted from this follow-up.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The Japanese sometimes blurs what was counted, what it was compared with, and what the findings can establish. The chart descriptions also need to distinguish results obtained using comparison exchange rates from the exchange rates themselves.

- **F9** (major, segment 2): “ユーロ、円、ポンド、人民元よりも” compares round dollar figures with the other currencies themselves. The standalone description needs to make clear that the comparison is with round figures in each currency.  
  Proposed fix: 2020年から2026年11月まで、10,000ドル未満のビットコインの金額は、ユーロ、円、ポンド、人民元で切りのいい額よりも、ドルで切りのいい額にはるかに多く集まっていました。誰がその額を選んだのかは分かりません。
- **F10** (major, segment 6): “足し合わせる” suggests summing monetary values rather than looking at many observations together. “50ドルや100ユーロのような通貨” reads as though $50 and €100 were currencies, and “集まり具合を数えられます” obscures what can be counted.  
  Proposed fix: では、そのような例が何百万件もあると考えてみてください。全体をまとめて見ると、50ドルや100ユーロのように、それぞれの通貨で切りのいい額に金額が集まるかもしれません。金額一つだけでは、どの通貨で決められたかは分かりません。けれども記録は公開されているので、どの額に何件集まっているかは誰でも数えられます。私たちも数えました。ドル、ユーロ、円、ポンド、人民元の五つについて数えました。
- **F11** (major, segment 8): “小さな集まり” suggests a small group of observations, not a slight concentration at round euro figures.  
  Proposed fix: ユーロでは、2023年から2026年11月まで、切りのいい額へのわずかな集中が見られました。
- **F12** (major, segment 12): “上乗せ分ははるかに少数でした” does not make clear that the comparison concerns the excess over the count expected from nearby amounts, not the total number of round amounts or an addition to their monetary value.  
  Proposed fix: <b>2020年から2026年11月まで、10,000ドル未満のビットコインの金額は、すぐ前後の額よりも、切りのいいドルの額に多く当てはまりました。切りのいい額に当てはまった件数と、すぐ前後の額から見込まれる件数との差は、ユーロ、円、ポンド、人民元ではドルよりはるかに小さいものでした。</b>
- **F13** (major, segment 15): “示したのは人ではなく金額です” can mean that the authors showed amounts rather than people. The English says the evidence came from the amounts, not from observations about people.  
  Proposed fix: この傾向は、人ではなく金額を調べて分かったものです。2020年以降、ビットコインの金額は、50ドルのようにドルで切りのいい額に集まっていました。
- **F14** (major, segment 27): “どれだけ上回ったか” frames even the negative values as an excess. In the yuan qualification, “16通りの為替レートのうち3通りが同じかそれ以上の大きさを示しました” does not clearly identify the rates as yuan-specific or say that the comparison is between the results obtained using those rates.  
  Proposed fix: 2023年から2026年11月までの、10,000ドル未満のビットコインの金額を示す棒グラフです。切りのいい額に当てはまった件数から、すぐ前後の額をもとに見込まれる件数を引いた差は、100件あたり、ドルで2.57件、ユーロで0.19件、人民元で0.15件、円で−0.01件、ポンドで−0.09件でした。人民元では、比較用に作った16通りの為替レートのうち3通りで同じかそれ以上の値が出たため、パターンとは見なしませんでした。円とポンドでは、見込みを上回る件数は見つかりませんでした。
- **F15** (major, segment 33): “どれだけ上回ったか” frames even the negative values as an excess. In the yuan qualification, “16通りの為替レートのうち3通りが同じかそれ以上の大きさを示しました” does not clearly identify the rates as yuan-specific or say that the comparison is between the results obtained using those rates.  
  Proposed fix: 2023年から2026年11月までの、10,000ドル未満のビットコインの金額を示す棒グラフです。切りのいい額に当てはまった件数から、すぐ前後の額をもとに見込まれる件数を引いた差は、100件あたり、ドルで2.57件、ユーロで0.19件、人民元で0.15件、円で−0.01件、ポンドで−0.09件でした。人民元では、比較用に作った16通りの為替レートのうち3通りで同じかそれ以上の値が出たため、パターンとは見なしませんでした。円とポンドでは、見込みを上回る件数は見つかりませんでした。
- **F16** (critical, segment 39): “3 通りが同じ大きさを示しました” says the three yuan comparison results were equal, whereas “gave as much” here means at least as large, as segment 364 makes explicit. “為替レートをすべて上回りました” also compares the euro result with the rates themselves rather than with the results obtained using them.  
  Proposed fix: ユーロの0.19は小さいものの、確認のために作った16通りのユーロの為替レートで得られた値をすべて上回りました。一方、人民元の0.15は比較用の値をすべて上回ったわけではありません。人民元用に作った16通りの為替レートのうち3通りで、同じかそれ以上の値が出ました。
- **F17** (critical, segment 66): “金額の上乗せ分全体” and “金額に占める割合” can both be read as referring to monetary value. The 97% refers to the excess count of round-dollar observations; the 0.04 is a share of the observations in the $30,000-and-up band.  
  Proposed fix: <b>図の読み方：</b>切りのいいドルの額に当てはまった件数が見込みを上回る度合いは、3,000ドル未満で最も大きく、30,000ドル以上ではほぼゼロです。見込みを上回った件数を合計すると、その97%は3,000ドル未満の金額帯にありました。30,000ドル以上の金額帯で示した0.04は、その金額帯の全件数に対する割合であり、高額で切りのいい金額が何件あったかを示すものではありません。
- **F18** (major, segment 310): “ビットコインで毎年” can be read as saying the figures were denominated in bitcoin. The standalone chart title should make clear that it is counting Bitcoin amounts that matched round figures in dollars.  
  Proposed fix: ビットコインの金額が50ドルのような切りのいいドルの額に当てはまった件数は、毎年、予想を上回りました
- **F19** (critical, segment 312): “切りのいい額の近くに入った件数” changes what was measured from matches to round dollar figures to amounts merely near them. The alt text also replaces the chart's explicit comparison with zero with “偶然だけで見込まれる件数” instead of describing where the plotted line sits.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額について、年別の結果を示すグラフです。切りのいいドルの額に当てはまった件数が見込みをどれだけ上回ったかを示す線は、どの年も明らかにゼロを上回り、100件あたり1.9〜3.2件でした。切りのいいユーロの額についての線は、100件あたり0.4件未満にとどまりました。ただし、2020年から2022年のユーロの点は、この手法ではその期間のユーロの結果にゆがみが生じるため、読み取れません。
- **F20** (critical, segment 315): “切りのいい額の近くに入った件数” changes what was measured from matches to round dollar figures to amounts merely near them. The alt text also replaces the chart's explicit comparison with zero with “偶然だけで見込まれる件数” instead of describing where the plotted line sits.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額について、年別の結果を示すグラフです。切りのいいドルの額に当てはまった件数が見込みをどれだけ上回ったかを示す線は、どの年も明らかにゼロを上回り、100件あたり1.9〜3.2件でした。切りのいいユーロの額についての線は、100件あたり0.4件未満にとどまりました。ただし、2020年から2022年のユーロの点は、この手法ではその期間のユーロの結果にゆがみが生じるため、読み取れません。
- **F21** (critical, segment 334): “レートをすべて上回りました” compares the measured excess with exchange rates rather than with results obtained using those rates. In “ポンドはそれらを下回りました,” “それら” points back to the yuan and yen comparisons, but the pound was below its own comparison results. “検定しました” also introduces formal statistical-test language where the English describes a check.  
  Proposed fix: 2023年から2026年11月までの、10,000ドル未満のビットコインの金額を示す点グラフです。確認のため、通貨ごとに架空の為替レートを16通り作り、もう一度調べました。ユーロでは、切りのいい額に当てはまった件数が見込みを上回った分は100件あたり0.19件で、ユーロ用の架空の為替レートで得られた16通りの値をすべて上回りました。人民元と円では、それぞれの通貨用の架空の為替レートで得られた値をすべて上回ることはありませんでした。ポンドの値は、ポンド用の架空の為替レートで得られた値を下回りました。
- **F22** (critical, segment 339): “レートをすべて上回りました” compares the measured excess with exchange rates rather than with results obtained using those rates. In “ポンドはそれらを下回りました,” “それら” points back to the yuan and yen comparisons, but the pound was below its own comparison results. “検定しました” also introduces formal statistical-test language where the English describes a check.  
  Proposed fix: 2023年から2026年11月までの、10,000ドル未満のビットコインの金額を示す点グラフです。確認のため、通貨ごとに架空の為替レートを16通り作り、もう一度調べました。ユーロでは、切りのいい額に当てはまった件数が見込みを上回った分は100件あたり0.19件で、ユーロ用の架空の為替レートで得られた16通りの値をすべて上回りました。人民元と円では、それぞれの通貨用の架空の為替レートで得られた値をすべて上回ることはありませんでした。ポンドの値は、ポンド用の架空の為替レートで得られた値を下回りました。
- **F23** (major, segment 368): “切りのいい額での上乗せの大半は切りのいいドルの額にあり、その大半は少額でした” can read as a finding about monetary additions and their size. The English is about excess observations falling at round dollar figures, chiefly in the small-amount range.  
  Proposed fix: それでも、調べた五つの通貨を通して見ると、切りのいい額に当てはまった件数が見込みを上回った分の大半は、ドルで切りのいい額に当てはまったもので、主に少額の金額帯に集中していました。

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The label should make clear that the current study provides context for the linked study.

- **F24** (major, segment 103): 「背景を与える先」 sounds like a destination label and obscures the relationship: the current study helps readers understand the linked study.  
  Proposed fix: <b>本研究は次の研究を理解するための背景情報を提供します：</b>

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Japanese title gloss omits the period of the cited finding, and two labels narrow “test run” to a statistical test without support in the English wording.

- **F25** (critical, segment 107): “ビットコインでは金額の大きいコインのほうが頻繁に使われましたが、近年はその差が縮まりました” omits the 2014–25 period from the Japanese gloss. The dates are still in the English link title, but a reader relying on the Japanese gloss cannot tell what period the finding covers.  
  Proposed fix: [ビットコインでは、2014–25年に金額の大きいコインのほうが頻繁に使われましたが、近年はその差が縮まりました]
- **F26** (major, segment 380): “最初の検定実行” makes the reference point the first statistical test. The English says “the first test run” without specifying that it was a statistical test.  
  Proposed fix: タイムスタンプと、最初にテストを実行した時点との前後関係
- **F27** (major, segment 381): “最初の検定実行より前” likewise says the timestamp preceded the first statistical test rather than the first test run.  
  Proposed fix: 最初にテストを実行する前
