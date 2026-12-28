# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0f75d420a9725dc4ca06dec30798ed7db83b04e5d45c2845b70f2fb678f80ade`; 14624 tokens in, 6455 out; about $0.09.

Segments reviewed this round: [1, 81, 158, 207, 208, 215, 227, 246, 270, 274, 281] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title strengthens a possibility into a statement of capability, and the conclusion can be read as ruling out any timestamp shift rather than only an economically meaningful one.

## Findings

- **F1** (critical, segment 1): 「遅らせられる」 states that miners can slow block production. The English presents this as a possibility: “could slow it down together.”  
  Proposed fix: ビットコインのマイナーが足並みをそろえれば、ブロックの生成ペースを落とせるかもしれません。実際にそうしたのでしょうか？
- **F2** (major, segment 81): 「記録する時刻をずらし」 can mean changing when the recording takes place, rather than changing the time entered in the record. 「大半のグループ」 also makes explicit a denominator that the English leaves implicit in “most.”  
  Proposed fix: あるいは、少数のマイナーのグループが記録時刻をずらし、大半はそうしなかったとします。
- **F3** (major, segment 207): 「除外できると読めます」 reads as an available interpretation rather than reporting the quoted result classification, “ruled out,” for both halves on both tests.  
  Proposed fix: 両方の検定の基準に照らすと、どちらの半分でも、所定の大きさの効果についての判定は「除外」でした。探索に使った半分での比較は、別の検定ではありません。
- **F4** (critical, segment 207): 「時計そのものに変化があった」 narrows the limitation to changes in the clocks themselves. In context, “clocks” refers to the recorded block times; a change in those times is not established either.  
  Proposed fix: ブロックの記録時刻に変化があったと確定したわけでも、原因が分かったわけでもありません。
- **F5** (critical, segment 208): 「それ以前の日々の傾向」 specifies that the 5.1% comparison is against a trend from earlier days. The English reports the last-day excess without specifying which days were used to estimate the trend.  
  Proposed fix: 検定に使った半分のデータ（49 期間）では、H1 の指標で測った最終日のブロック生成ペースは、調整後の平均で傾向より 5.1% 遅くなっていました。
- **F6** (critical, segment 208): 「時代ごとに見ると推定値のばらつきが大きく」 can be read as saying that estimates differ substantially between eras. “Single eras are noisy” is a limitation on the reliability of each individual era estimate.  
  Proposed fix: 一つの時代だけで求めた推定値は偶然のばらつきの影響を受けやすく、確認結果となるのは、検定対象の全期間をまとめた検定の結果です。
- **F7** (major, segment 215): 「『マイニングの空白』をモデル化し」 makes the resulting gap the object of Kim and Seo’s model. The English says they modeled miners who delay starting.  
  Proposed fix: マイナーがマイニングの開始を遅らせる場合（「マイニングの空白」）をモデル化し
- **F8** (critical, segment 215): 「2026 年の条件では見られず」 can read as an observation from 2026 data, and 「あとにだけ現れるとしました」 can read as a prediction. Both results are conditional on Kılıç and Akar’s model.  
  Proposed fix: 手数料に依存するマイニングの空白がいつ生じるかをモデル化しました。そのモデルでは、2026 年の条件下では空白は生じず、ブロック報酬のうち新規発行分がさらに数回半減した後に限って生じる、という結果でした。
- **F9** (major, segment 215): 「コンセンサス・クリーンアップ提案（BIP 54）」 translates the cited proposal’s name, which the glossary requires retaining in English.  
  Proposed fix: <a href="https://bips.dev/54">Consensus Cleanup proposal (BIP 54)</a>
- **F10** (major, segment 270): 「時計の検定」 sounds like a test of clocks rather than a test of the timestamps recorded on blocks.  
  Proposed fix: タイムスタンプの検定では、ずれが見られましたが、その大きさはわずかでした。
- **F11** (critical, segment 281): In 「経済的に意味のある大きさのブロック生成の減速も、タイムスタンプが後の時刻にずれる現象も見られませんでした」, the size qualifier reads as modifying only the slowdown. The English rules out an economically meaningful shift, not all shifts; the next sentence reports a 74-second shift.  
  Proposed fix: 検定した 235 期間では、ネットワーク全体の平均で見ると、ブロック生成の減速も、タイムスタンプの遅い方へのずれも、経済的に意味のある大きさでは見られませんでした。

## Could not verify

- Page-wide first-use glosses and whether result labels match labels in the charts or omitted segments.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The two chart texts need to preserve the scope of the slowdown and make clear what slowed. The related-research entry needs to name what was tested, and the subscription text needs to retain the one-email-per-week commitment.

- **F12** (critical, segment 27): 「二週間の期間の終わりに」 omits “each,” so the chart text can read as referring to one two-week period. 「ブロック…は…遅くなりました」 also leaves a standalone reader to guess whether the blocks were produced less frequently or arrived late.  
  Proposed fix: 二週間の各期間の終わりには、ブロック（ビットコインの支払いのまとまり）の生成ペースがわずかに落ちました。平均すると、14 日目の生成ペースは通常より 1.4% 遅く、14 日間で最も遅くなりました。破線は減速の大きさの目安を示すだけです。
- **F13** (critical, segment 33): 「二週間の期間の終わりに」 omits “each,” so the chart text can read as referring to one two-week period. 「ブロック…は…遅くなりました」 also leaves a standalone reader to guess whether the blocks were produced less frequently or arrived late.  
  Proposed fix: 二週間の各期間の終わりには、ブロック（ビットコインの支払いのまとまり）の生成ペースがわずかに落ちました。平均すると、14 日目の生成ペースは通常より 1.4% 遅く、14 日間で最も遅くなりました。破線は減速の大きさの目安を示すだけです。
- **F14** (major, segment 106): 「遅れ…を調べます」 can mean looking for late blocks rather than testing whether the pace of block production fell. 「難度期間」 also departs from the fixed term 「難易度期間」.  
  Proposed fix: 同じブロックと同じ二週間の難易度期間を使い、ここでは難易度がリセットされる時点でブロックの生成ペースが落ちたかどうかと、タイムスタンプにずれがあったかどうかを検定しました。
- **F15** (major, segment 118): 「毎週月曜日に…短いメールをお送りします」 retains the schedule but omits the explicit promise of one email each Monday.  
  Proposed fix: 毎週月曜日に、その週の新しいビットコイン研究をお知らせする短いメールを一通お送りします。

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 118, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. Several standalone texts blur the distinction between when a block was generated and the time recorded on it. The translation also needs to keep the pre-set thresholds distinct from measured effects and make clear that the 49 periods belong to one subgroup.

- **F16** (major, segment 2): In this standalone description, 「減速やブロックの日時の遅れ」 does not say what slowed down and can make a later recorded time sound like a delay in producing the block. 「個別の効果」 also does not clearly convey effects confined to isolated cases.  
  Proposed fix: 2009-2026 年のビットコインについて、二週間ごとの期間を 235 回分調べました。ブロック生成の減速も、ブロックに記録された時刻の遅れも、平均で意味を持つほど大きなものは見つかりませんでした。小さな効果や、限られた事例での効果は否定できません。
- **F17** (major, segment 15): 「期間の中ほどでの同じ比較」 says the same comparison was repeated. The English specifies a mid-period check, not that it was the same comparison. 「最終日は……遅い」 also leaves unclear that the 1.6% refers to the pace of block generation.  
  Proposed fix: 検定した期間の平均では、期間の中ほどのチェックに基づいて調整すると、各二週間の最終日のブロック生成ペースは、それ以前の日々から見込まれるペースより 1.6% 遅いだけでした。5% の減速なら意味を持つ大きさでした。
- **F18** (critical, segment 16): 「意味を持つとしたのは 600 秒です」 states the threshold but does not make clear, as “we had said” does, that it had already been stated before the result.  
  Proposed fix: 一方、600 秒なら意味を持つと、あらかじめ示していました。
- **F19** (major, segment 27): 「ブロックは……14日間で最も遅い日でした」 makes blocks the subject of “was the slowest day” and leaves the 1.4% open to being read as a delay in the blocks rather than a slower generation pace.  
  Proposed fix: 検定した二週間ごとの期間を平均すると、ビットコインのブロック（トランザクションのまとまり）が生成されるペースは、14 日間のうち 14 日目が最も遅く、通常より 1.4% 遅くなっていました。破線は差の大きさの目安にすぎません。
- **F20** (major, segment 33): 「ブロックは……14日間で最も遅い日でした」 makes blocks the subject of “was the slowest day” and leaves the 1.4% open to being read as a delay in the blocks rather than a slower generation pace.  
  Proposed fix: 検定した二週間ごとの期間を平均すると、ビットコインのブロック（トランザクションのまとまり）が生成されるペースは、14 日間のうち 14 日目が最も遅く、通常より 1.4% 遅くなっていました。破線は差の大きさの目安にすぎません。
- **F21** (major, segment 44): 「最終日がわずかに遅い」 can mean that the final day fell slightly later. The English says activity on that day was slightly slower.  
  Proposed fix: 意外だったのは、最終日のブロック生成ペースがわずかに遅いだけだったことです
- **F22** (major, segment 46): 「最終日が上がりやすくなります」 leaves the quantity that would rise unspecified. A reader could take it to mean a higher block generation pace, the opposite of the slowdown represented by a higher plotted value.  
  Proposed fix: リセット前にブロック生成のペースが落ちたとすれば、最終日の値は遅い側にずれやすくなるはずです。ただし、そのずれの一部は傾向を表す直線にも反映されます。
- **F23** (major, segment 48): 「ビットコインの最後のブロックの日時は……遅れていました」 can be read as saying that Bitcoin's final block arrived late. The chart title refers to the time recorded on the last block of each tested period.  
  Proposed fix: ビットコインの二週間ごとの期間を調べると、各期間の最後のブロックに記録された時刻は、平均で予想よりわずかに後でした
- **F24** (major, segment 49): 「ブロックの日時が予想より遅れた秒数」 can be read as the number of seconds by which the block itself arrived late. The metric uses the time recorded on the block.  
  Proposed fix: 検定した二週間ごとの期間について、各期間の最後のブロックに記録された時刻が予想より何秒後だったかを、年のまとまりごとに平均した値
- **F25** (critical, segment 50): 「影響が出る大きさ」 turns the 600-second threshold for what would matter into a claim about when an effect occurs. 「ブロックの日時は……遅くなっていました」 also blurs the distinction between the recorded time and the time the block was produced.  
  Proposed fix: 棒グラフ。各二週間を締めくくるブロックに記録された時刻は、平均で予想より後でした。2012 年までは 35 秒、2013 年から 2017 年は 73 秒、2018 年から 2021 年は 32 秒、2022 年から 2026 年は 131 秒です（年の区切りはおおよそです）。600 秒の破線は、どの程度のずれなら意味を持つかの基準を示します。
- **F26** (critical, segment 61): 「影響が出る大きさ」 turns the 600-second threshold for what would matter into a claim about when an effect occurs. 「ブロックの日時は……遅くなっていました」 also blurs the distinction between the recorded time and the time the block was produced.  
  Proposed fix: 棒グラフ。各二週間を締めくくるブロックに記録された時刻は、平均で予想より後でした。2012 年までは 35 秒、2013 年から 2017 年は 73 秒、2018 年から 2021 年は 32 秒、2022 年から 2026 年は 131 秒です（年の区切りはおおよそです）。600 秒の破線は、どの程度のずれなら意味を持つかの基準を示します。
- **F27** (major, segment 72): 「あらかじめ定めた 600 秒の破線」 makes the dashed line, rather than the 600-second magnitude, sound pre-set. 「ある年のまとまりの平均」 can sound like an average of years; each bar averages the measured time differences for periods in one group of years, and that group was not tested separately.  
  Proposed fix: <b>図の読み方：</b>どの棒も、あらかじめ定めた基準の 600 秒を示す破線をはるかに下回っています。各棒は、検定に使った半分のデータについて、ひとまとまりの年に含まれる期間の時刻のずれを平均したものです。年のまとまりごとの検定はしていません。もう半分のデータでは数値が異なりました（2022–26 年は −12 秒）。
- **F28** (critical, segment 211): 「検定に使った半分のデータ（49 期間）」 attaches the 49 periods to the entire tested half. It is the count for the 2018–2021 subgroup within that half.  
  Proposed fix: 検定に使った半分のデータのうち、この時代に当たる 49 期間では、H1 の指標で測った最終日のブロック生成ペースは、調整後の平均で、それ以前の日々の傾向より 5.1% 遅くなっていました。
- **F29** (critical, segment 211): 「時代ごとに見ると推定値のばらつきが大きく」 suggests that estimates vary substantially across eras. “Single eras are noisy” is a limitation on the precision of an estimate for any one era, not a finding about differences across eras.  
  Proposed fix: 個々の時代の推定値には不確かさが大きく、確認的な結果は、検定対象の全期間をまとめた検定の結果です。
- **F30** (major, segment 211): 「探索の半分」 can mean half of the exploration. The comparison concerns the half of the data used for exploration.  
  Proposed fix: ここで示した時代別の比較、探索に使った半分のデータに関する比較、最後の 12 ブロックを使った比較は、いずれも記述的なもので、頑健性の検定ではありません。
- **F31** (major, segment 232): 「意味を持つ大きさ（100%）」 can be read as saying that a 100% change is the threshold, rather than that 100% represents reaching the threshold. 「データの両方の半分」 also obscures that the comparison is shown separately for each half.  
  Proposed fix: 意味を持つ大きさの基準を 100% とし、各結果がその基準にどれだけ近かったかを、二つに分けたデータのそれぞれについて示しています。
