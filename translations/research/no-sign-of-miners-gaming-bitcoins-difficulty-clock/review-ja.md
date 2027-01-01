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

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 118, 211, 218, 232, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to distinguish the pace of block generation from the times recorded on blocks, preserve the status of the thresholds, and make clear that the 49 periods belong to one subgroup rather than the entire tested half.

- **F16** (major, segment 2): In the standalone description, 「減速やブロックの日時の遅れ」 does not distinguish slower block generation from later times written on blocks. 「個別の効果」 can also mean separately identified effects rather than effects confined to isolated cases.  
  Proposed fix: ビットコインの二週間ごとの期間のうち、2009-2026 年の 235 期間を調べました。ブロック生成の減速も、ブロックに記録された時刻の遅れも、平均で意味を持つほど大きなものは見つかりませんでした。小さな効果や、限られたケースでの効果は否定できません。
- **F17** (major, segment 15): 「期間の中ほどでの同じ比較で調整」 says the adjustment used an identical comparison. The English specifies a mid-period check but does not say it was the same comparison.  
  Proposed fix: （期間の中ほどで行ったチェックに基づいて調整）
- **F18** (critical, segment 16): 「意味を持つとしたのは 600 秒です」 gives the threshold but does not make clear that the authors had already stated it before reporting the observed 74 seconds.  
  Proposed fix: 一方、600 秒の遅れなら意味を持つと、あらかじめ述べていました。
- **F19** (major, segment 27): In 「ブロック（トランザクションのまとまり）は、14日目に通常より1.4%遅く、14日間で最も遅い日でした」, the blocks are grammatically the subject of 「日でした」. The standalone alt text also leaves the reader to guess whether 1.4% refers to the pace or to blocks arriving late.  
  Proposed fix: 調べた二週間の期間の平均では、ビットコインのブロック（トランザクションのまとまり）が生成されるペースは、14日目に通常より1.4%遅く、14日間で最も遅いペースでした。破線は差の大きさの目安にすぎません。
- **F20** (major, segment 33): In 「ブロック（トランザクションのまとまり）は、14日目に通常より1.4%遅く、14日間で最も遅い日でした」, the blocks are grammatically the subject of 「日でした」. The standalone alt text also leaves the reader to guess whether 1.4% refers to the pace or to blocks arriving late.  
  Proposed fix: 調べた二週間の期間の平均では、ビットコインのブロック（トランザクションのまとまり）が生成されるペースは、14日目に通常より1.4%遅く、14日間で最も遅いペースでした。破線は差の大きさの目安にすぎません。
- **F21** (major, segment 44): 「最終日がわずかに遅い」 can read as the last day itself occurring later. The finding is that block generation was slightly slower on that day.  
  Proposed fix: 意外だったのは、最終日のブロック生成ペースがわずかに遅かっただけだということです
- **F22** (major, segment 46): 「最終日が上がりやすくなります」 says the day itself rises, rather than its plotted value. 「最終日は 14 日間で最も遅い日」 then leaves the measured pace implicit again.  
  Proposed fix: リセット前にブロック生成のペースが落ちれば、最終日の値は高くなりがちですが、そうした上昇分の一部は傾向を示す直線に織り込まれます。この直線を基準にすると、検定した期間では、14 日間のうち最終日のブロック生成ペースが最も遅かったものの、差はわずかでした。最終日は +1.4%、1 日目は +1.2% でした。
- **F23** (major, segment 48): The standalone title 「最後のブロックの日時は平均してわずかに遅れていました」 can be read as a finding that the blocks were generated late. It concerns the times recorded on the blocks.  
  Proposed fix: 調べた二週間の期間では、ビットコインの最終ブロックに記録された時刻は、平均して予想よりわずかに後でした
- **F24** (major, segment 49): 「ブロックの日時が予想より遅れた秒数」 does not say that the seconds measure how much later the recorded time was, not how late the block arrived.  
  Proposed fix: 各二週間の最後のブロックに記録された時刻が予想より何秒後だったかを、年の範囲ごとに平均した値（調べた期間のみ）
- **F25** (major, segment 50): 「ブロックの日時は、平均して予想より遅くなっていました」 can be read on its own as a delay in block generation. The bars measure the difference between the time recorded on each final block and the expected time.  
  Proposed fix: 棒グラフ。各二週間を締めくくるブロックに記録された時刻は、平均して予想より後でした。
- **F26** (critical, segment 50): 「影響が出る大きさ」 makes the 600-second line sound like an established threshold for an actual effect. The English identifies the size that would count as meaningful.  
  Proposed fix: 600秒の位置にある破線は、記録時刻のずれを意味のある大きさとみなす基準を示しています。
- **F27** (major, segment 61): 「ブロックの日時は、平均して予想より遅くなっていました」 can be read on its own as a delay in block generation. The bars measure the difference between the time recorded on each final block and the expected time.  
  Proposed fix: 棒グラフ。各二週間を締めくくるブロックに記録された時刻は、平均して予想より後でした。
- **F28** (critical, segment 61): 「影響が出る大きさ」 makes the 600-second line sound like an established threshold for an actual effect. The English identifies the size that would count as meaningful.  
  Proposed fix: 600秒の位置にある破線は、記録時刻のずれを意味のある大きさとみなす基準を示しています。
- **F29** (critical, segment 211): 「検定に使った半分のデータ（49 期間）」 attaches the count of 49 periods to the entire tested half. It is the count for the 2018–2021 subgroup within that half.  
  Proposed fix: 検定に使った半分のデータのうち、この時代に該当する 49 期間では、H1 の指標で測った最終日のブロック生成ペースは、平均して予想より 5.1% 遅くなっていました。
- **F30** (major, segment 211): 「探索の半分」 can mean half of the exploration, not the half of the data used for exploration. That obscures which comparison is descriptive rather than a robustness test.  
  Proposed fix: ここで示した時代別の比較、探索に使った半分のデータでの比較、最後の 12 ブロックを対象とした比較は、いずれも記述的なもので、頑健性の検定ではありません。
- **F31** (major, segment 218): 「マイニングの空白をモデル化し」 makes the gaps themselves the object of Kim and Seo's model. The English says they modeled miners who delay starting, and separately reports what they found in the block data.  
  Proposed fix: <a href="https://arxiv.org/abs/2606.03153">Kim と Seo</a>は、マイニングの開始を遅らせるマイナーの行動をモデル化し（開始までの空白を「マイニングの空白」と呼びます）、2022 年と 2023 年のビットコインのブロック時刻を調べましたが、戦略的な空白は見つかりませんでした。
- **F32** (major, segment 232): 「データの両方の半分」 can read as half of each of two datasets. The chart shows results separately for the two halves of one dataset.  
  Proposed fix: 意味を持つ大きさを 100% として、各結果がその水準にどれだけ近かったかを、データを二分したそれぞれについて示します。

## Minimal-diff review, 2027-01-01

Segments [296, 297] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 296 and 297 are faithful enough to publish as part of the labelled Japanese translation. Both preserve the timing reference to the first test run and use terminology consistent with the supplied context.

None.
