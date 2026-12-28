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
