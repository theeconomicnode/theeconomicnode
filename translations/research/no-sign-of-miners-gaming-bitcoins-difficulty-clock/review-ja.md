# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ce55cce7dafc8f8557ecac5edf5f2bde7d06a2e1f6cfad0c99e6cd31b338ed30`; 21096 tokens in, 12169 out; about $0.16.

Segments reviewed this round: [1, 4, 5, 6, 7, 15, 16, 17, 25, 26, 27, 33, 39, 48, 72, 81, 85, 95, 99, 127, 129, 132, 146, 149, 157, 158, 162, 207, 208, 210, 212, 215, 220, 221, 227, 228, 246, 266, 267, 270, 273, 274, 276, 278, 281, 305, 311, 318] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title can be read as saying the miners actually slowed Bitcoin down. Several results also need to distinguish a change in block production from a shift in recorded timestamps, and to identify which half of the data was explored and which was tested.

## Findings

- **F1** (critical, segment 1): 「遅らせられました」 can be read as saying the miners succeeded in slowing block production, rather than that they could have done so. The elliptical 「実際には？」 does not clearly ask whether they did.  
  Proposed fix: ビットコインのマイナーには、協調してブロックの生成ペースを落とすという選択肢がありました。実際にそうしたのでしょうか？
- **F2** (major, segment 81): 「少数のマイナーのグループ」 can mean one group made up of a few miners. The English supposes that a few distinct groups pushed recorded times.  
  Proposed fix: あるいは、いくつかのマイナーのグループが記録された時刻を後にずらし、大半のグループはそうしなかったとします。
- **F3** (critical, segment 81): 「平均を動かした可能性もあります」 suggests that a particular action may have occurred in the observed periods. The English states a limitation: a group could affect the average in a way these data cannot trace.  
  Proposed fix: また、あるグループが、これらのデータでは追跡できない形で平均値に影響を与えることもあり得ます。
- **F4** (major, segment 95): 「ブロック生成のタイミングや記録時刻には…違いがある」 asks only whether the timings differ. The English asks whether individual pools set those timings differently.  
  Proposed fix: 二週間ごとのリセットの前後で、ブロックを生成するタイミングやブロックに書き込む時刻の決め方に、ネットワーク全体の平均では見えないようなプールごとの違いがあるのでしょうか。
- **F5** (critical, segment 127): 「探索の半分」 and 「確認の半分自身」 can mean half of the exploration data and half of the confirmation data, respectively. Each benchmark uses the spread of one full half of the study data.  
  Proposed fix: 凍結したプロトコルでは、探索に使った半分のデータのばらつきから凍結前に算出した目安を、H1 では 3.2%（対数で 0.032、正確に換算すると 3.3%）、H2 では 78 秒としています。凍結した分析では、確認に使った半分のデータそのもののばらつきから算出した同じ目安も報告しており、H1 では 3.4%（対数で 0.033）、H2 では 80 秒です。どちらの組も基準を大きく下回っています。違いは、データを二分したそれぞれの半分のばらつきによるもので、方法の変更によるものではありません。
- **F6** (critical, segment 158): 「偶数の半分」 can mean half of the even-numbered items, rather than the half consisting of all eligible even-numbered periods. This obscures which data were used for the first run attempt.  
  Proposed fix: 偶数番号の対象期間からなる半分のデータを使った、最初の実行の試みです。
- **F7** (critical, segment 162): 「各難易度の期間」 can be read as grouping observations by difficulty value. The 14 windows are defined separately for each period between difficulty adjustments.  
  Proposed fix: 難易度調整から次の調整までの各期間について、144 個のブロック間隔からなる区間を 14 個設けます（各区間は約一日分）：
- **F8** (critical, segment 207): 「時計が動かされたこと」 suggests that someone adjusted the clocks. The English says the result does not establish any actual change in clocks, whether deliberate or not.  
  Proposed fix: ゼロを含まないことは、事前に凍結したルールでは独立した判定基準ではなかったため、私たちはこれを、先に探索した半分のデータでは見られなかった基準未満の小さなずれとして報告するにとどめます。時計そのものに変化があったとも、その原因が分かったとも結論づけていません。
- **F9** (critical, segment 208): 「最終日のブロック生成ペースが平均で 5.1% 遅くなっていました」 reads as an observed 5.1% drop in block production. The figure is the adjusted last-day excess on the H1 measure, not a raw change in pace.  
  Proposed fix: 検定に使った半分のデータでは、H1 の指標で測った最終日のブロック生成ペースの減速は、調整後の平均で 5.1% でした（49 期間）。
- **F10** (major, segment 210): 「隣り合うどちらかのタイムスタンプ」 suggests two timestamps adjacent to one another. The English refers to the two timestamps on either side of the last block.  
  Proposed fix: 最後のブロックの直前または直後のブロックのタイムスタンプに誤りがある場合も同様です。
- **F11** (critical, segment 215): 「前の日付をどこまで付けられるか」 describes a limit on calendar dates, rather than on the recorded time. 「制限するもので」 also leaves the proposal's conditional effect implicit.  
  Proposed fix: <a href="https://bips.dev/54">コンセンサス・クリーンアップ提案（BIP 54）</a>が実施されれば、期間の最初のブロックに記録できる時刻が、前の期間の最後のブロックに記録された時刻よりどこまで前であってよいかが制限されることになります。これは、計算能力の過半によるタイムワープ攻撃を防ぐための提案ですが、実際に防げるかどうかは検定していません。
- **F12** (major, segment 215): 「二つのてこの両方について」 reads as a reference to literal or undefined levers. It obscures the two mechanisms the study tested at the period boundary.  
  Proposed fix: 私たちは、2009年12月30日から 2026年11月27日までの偶数番号の対象期間 235 件を使い（もう一方の半分は先に探索しました）、期間の境界で、ブロック生成の減速と記録時刻を後にずらすことの両方を直接検定しました。
- **F13** (major, segment 215): 「私たちの調査は網羅的ではない」 can be read as a limitation of the empirical study. The English limits the claim to priority because the search for prior work was not exhaustive.  
  Proposed fix: 先行研究を網羅的に探したわけではないため、この検定を行ったのが私たちが最初だとは主張しません。
- **F14** (major, segment 221): 「そのあとに来る楽なマイニングは…すべてのマイナーに行きます」 makes it sound as though mining work is distributed to miners. The benefit is that mining becomes easier for all of them.  
  Proposed fix: 稼働を続けたマイナーも含め、その後はすべてのマイナーにとってマイニングが容易になります。
- **F15** (major, segment 227): 「それぞれのてこ」 does not identify the two mechanisms in Japanese, and 「傾向より 5% 遅い最終日」 makes the day itself, rather than block production on that day, the referent of the percentage.  
  Proposed fix: 検定データを見る前に、ブロック生成の減速と記録時刻のずれについて、それぞれ意味を持つ最小の効果を基準として定めました。減速の基準は、最終日のブロック生成ペースが傾向より 5% 遅いことです。例として、最終日全体のブロック生成ペースが 5% 遅ければ（十四日のうち一日分の 5%）、次の難易度は約 0.36% 下がることになります。
- **F16** (major, segment 228): On its own, 「記録時刻の遅れ」 can mean a delay in recording the time. The chart concerns how much later the timestamp written into the block was, not how late it was recorded.  
  Proposed fix: ビットコインでは、ブロック生成の減速も、ブロックに記録された時刻の遅い方へのずれも、意味を持つ大きさにははるかに及びませんでした
- **F17** (critical, segment 246): 「先に探索した期間のもう一方の半分」 can mean the other half of the periods that were explored. The grey rows represent the entire half that was explored first, distinct from the half used for the test.  
  Proposed fix: オレンジ色の行は検定に使った半分の期間を、灰色の行はもう一方の半分を示します。先に探索したのは灰色の方です。
- **F18** (critical, segment 267): 「その前の日々の傾向より平均で 1.6% 遅くなりました」 initially presents 1.6% as the direct comparison with the preceding trend. The number is the result after subtracting the equivalent mid-period measure. The translation also inserts 「記録された時刻で見て」 into this result sentence, where the English does not state it.  
  Proposed fix: 各期間の最終日のブロック生成ペースが、それ以前の日々の傾向に比べてどれだけ遅かったかを測り、期間の中ほどで測った同じ指標を差し引くと、平均で 1.6% の減速でした（95% ブートストラップ区間 −0.7% から +3.9%）。
- **F19** (critical, segment 270): 「探索の半分には」 can mean that the pattern was absent in only half of the exploration data. The English says it was absent in the exploration half as a whole.  
  Proposed fix: 先に探索した半分のデータでは、同じパターンは見られませんでした（−48 秒、区間はゼロを含みます）。
- **F20** (critical, segment 273): 「減速はありません」 reads as a present-tense categorical statement. The heading summarizes what was observed in the periods studied, not what always happens before a reset.  
  Proposed fix: <b>リセット前に意味のある減速は見られませんでした。</b>
- **F21** (critical, segment 273): 「最終日は次の期間の最初のブロックにつながります」 merely says the last day leads into the next period. The English specifies that the final day's measurement runs up to the first block of the next period.  
  Proposed fix: 最終日の測定区間は、次の期間の最初のブロックまでです。
- **F22** (major, segment 274): 「先の半分」 can suggest the chronologically earlier half. The split described elsewhere is not chronological; this is the half the researchers explored first.  
  Proposed fix: 時代別の値は記述的なもので、各時代を個別には検定していません。先に探索した半分のデータでは、時代別の値が異なりました。
- **F23** (critical, segment 281): 「最後のタイムスタンプの 74 秒の遅れ」 can be read as a measured delay in the last block or in recording its timestamp. The reported effect is that the timestamp written into the last block of each period was, on average, 74 seconds later than expected.  
  Proposed fix: 測定できた唯一の効果は、各期間の最後のブロックに記録された時刻が、平均で予想より 74 秒後だったことです。このずれは基準の約八分の一で、原因は特定していません。

## Could not verify

- The excerpts do not show the page-wide order of first uses, so I could not verify first-use glossary compliance across the page.
- The material does not identify every segment marked “text” that is reused outside the page. I assessed standalone wording where the segment's role was identifiable.
