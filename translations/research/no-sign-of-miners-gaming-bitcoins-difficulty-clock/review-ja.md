# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `32444ba8c3126470f49865d315517d81b5aee7b2860efd909e7e6d0cbbb73f89`; 33757 tokens in, 11893 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to clarify the headline’s incentive, preserve the distinction between coordinated action and a network-wide average, and separate the study’s formal decisions from its estimates and exploratory results. Several chart descriptions also need clearer references to what was measured.

## Findings

- **F1** (major, segment 1): 「マイナーを誘うが、利用した兆しはない」 does not say what miners have an incentive to do. Read on its own, 「利用した」 can suggest that miners did not use the reset at all, rather than that there was no sign they acted on the incentive.  
  Proposed fix: ビットコインの採掘難易度の調整には、マイナーが結果を自分たちに有利にしようとする誘因があります。実際にそうした行動を取った兆しはありません
- **F2** (major, segment 2): In a standalone description, 「ブロック生成を遅らせたり時刻をずらしたり」 can read as delaying particular blocks or changing an unspecified clock, rather than slowing the pace of block production or shifting the times recorded in blocks.  
  Proposed fix: ビットコインのマイナーが、次の難易度調整後の採掘を楽にするために、ブロック生成のペースを落としたり、ブロックに記録する時刻をずらしたりした証拠はありません（2009〜2026年）。小さな効果や個別の事例に限られる効果は否定できません。
- **F3** (major, segment 4): 「マイナーを誘惑しますが、それを利用した兆しはありません」 makes the object of 「利用」 unclear: the finding concerns acting on the incentive, not whether miners used the reset.  
  Proposed fix: ビットコインの採掘難易度の調整には、マイナーが結果を自分たちに有利にしようとする誘因があります。実際にそうした行動を取った兆しはありません
- **F4** (major, segment 5): 「直前の二週間にかかった時間」 reads as the time taken by a fixed two-week span. The measure is the actual time it took to produce the preceding period’s blocks, which can be more or less than two weeks.  
  Proposed fix: 約二週間ごとに、ビットコインは、直前の期間のブロックを生成するのに実際にかかった時間に応じて、この作業を楽にしたり難しくしたりします。
- **F5** (critical, segment 8): 「マイナーが全体として」 describes an aggregate result, but “miners together” specifies joint action. That distinction matters in the standalone finding: the network-wide average is the measurement, and joint action is what the study found no sign of.  
  Proposed fix: <b>2009年以降の二週間単位の期間235回分を調べたところ、ビットコインのマイナーが足並みをそろえて次の期間の採掘を楽にした兆しは見つかりませんでした。ブロック生成のペースは重要といえるほど落ちず、ブロックに記録された時刻がより後の時刻にずれた幅もごくわずかでした。</b>
- **F6** (major, segment 18): 「プールは参加者同士で作業と報酬を分け合います」 makes the pools the grammatical subject while saying the participants share among themselves. It obscures who shares the work and rewards.  
  Proposed fix: 多くのマイナーはマイニングプールで協力し、参加者同士で作業と報酬を分け合います。
- **F7** (major, segment 21): 「その後の楽になったマイニングは、……すべてのマイナーのものになります」 suggests ownership of the mining activity. The English says that all miners receive the benefit of easier mining.  
  Proposed fix: その後にマイニングが楽になる恩恵は、稼働を続けたマイナーも含め、すべてのマイナーが受けます。
- **F8** (major, segment 22): 「ここは見るのに格別にわかりやすい場所です」 is a literal rendering that does not make clear what Bitcoin makes unusually easy to investigate: the coordination problem just described.  
  Proposed fix: そのためビットコインは、この問題を調べるうえで、とりわけ実態を把握しやすい事例です。
- **F9** (major, segment 30): In standalone alt text, 「確認：」 can be read as a finding status rather than a data split, and 「探索用の半分」 leaves the reader to infer what was split.  
  Proposed fix: ビットコインの難易度調整：各推定値を、それぞれの指標で意味のある最小の効果に対する割合として示し、点で推定値、線で区間を表した図です。確認に使った期間では、最終日のブロック生成の減速は +1.6%（−0.7% から +3.9%）、最後のブロックの記録時刻の遅れは +74 秒（+18 から +132 秒）でした。先に探索した残り半分の期間では、それぞれ −0.8% と −48 秒でした。破線は 100% を示します。
- **F10** (major, segment 36): In standalone alt text, 「確認：」 can be read as a finding status rather than a data split, and 「探索用の半分」 leaves the reader to infer what was split.  
  Proposed fix: ビットコインの難易度調整：各推定値を、それぞれの指標で意味のある最小の効果に対する割合として示し、点で推定値、線で区間を表した図です。確認に使った期間では、最終日のブロック生成の減速は +1.6%（−0.7% から +3.9%）、最後のブロックの記録時刻の遅れは +74 秒（+18 から +132 秒）でした。先に探索した残り半分の期間では、それぞれ −0.8% と −48 秒でした。破線は 100% を示します。
- **F11** (major, segment 67): 「難易度の期間」 does not tell a standalone reader what bounds the period. 「破線は 5% 遅いことを示します」 also leaves the comparison unstated and can be read as a measured result rather than a reference line.  
  Proposed fix: Replace the text before the day-by-day values with 「ビットコインの難易度調整：調整から次の調整までの14日間について、各日のブロック生成がその期間の傾向よりどれだけ遅かったか、または速かったかを、235期間で平均した折れ線グラフです。」 Keep the values and end with 「破線は、期間の傾向より 5% 遅い水準を示します。」
- **F12** (major, segment 73): 「難易度の期間」 does not tell a standalone reader what bounds the period. 「破線は 5% 遅いことを示します」 also leaves the comparison unstated and can be read as a measured result rather than a reference line.  
  Proposed fix: Replace the text before the day-by-day values with 「ビットコインの難易度調整：調整から次の調整までの14日間について、各日のブロック生成がその期間の傾向よりどれだけ遅かったか、または速かったかを、235期間で平均した折れ線グラフです。」 Keep the values and end with 「破線は、期間の傾向より 5% 遅い水準を示します。」
- **F13** (major, segment 79): 「十四日全体を通る直線」 can be read as a line passing through all the daily values rather than a trend fitted across them. 「最初のブロックまでつながっています」 does not clearly say that the gap into the next period’s first block is included in the final day’s measurement.  
  Proposed fix: Replace both instances of 「十四日全体を通る直線」 with 「十四日間すべてのデータに当てはめた直線」. Replace the sentence on the final day’s boundary with 「最終日の計測には、次の期間の最初のブロックまでの間隔も含まれます。」
- **F14** (major, segment 89): 「最後のタイムスタンプが後ろへずれた平均の幅」 leaves both the reference for “last” and the direction open to misreading in standalone alt text. The chart concerns the last block of each period being dated later.  
  Proposed fix: Replace the opening before the era values with 「ビットコインの難易度調整：各調整期間の最後のブロックに記録された時刻が、より後の時刻へどれだけずれたかを、年代別に平均して示した棒グラフです。」
- **F15** (major, segment 100): 「最後のタイムスタンプが後ろへずれた平均の幅」 leaves both the reference for “last” and the direction open to misreading in standalone alt text. The chart concerns the last block of each period being dated later.  
  Proposed fix: Replace the opening before the era values with 「ビットコインの難易度調整：各調整期間の最後のブロックに記録された時刻が、より後の時刻へどれだけずれたかを、年代別に平均して示した棒グラフです。」
- **F16** (major, segment 122): 「一部のプールだけ」 can describe a substantial minority. The counterargument specifically posits that only a few pools shifted timestamps.  
  Proposed fix: あるいは、少数のプールだけがタイムスタンプを押し上げ、大半はそうしなかったとします。
- **F17** (major, segment 131): 「一人のマイナーやプール」 uses a counter for people, narrowing “one miner” to a person even though the study also describes miners as businesses. The wording also attaches that counter awkwardly to pools.  
  Proposed fix: <b>個々のマイナーやマイニングプールが何をしたか。</b>
- **F18** (major, segment 132): 「ブロックの時刻から推定」 suggests that computing power is inferred from individual clock readings. The relevant timing measure is the elapsed time between blocks.  
  Proposed fix: ブロックが届く間隔にはばらつきがあるため、計算能力を直接観測するのではなく、ブロック間の所要時間から推定しています。
- **F19** (major, segment 143): 「集合行為問題」 gives the economic concept a different name from 「集合行動問題」 in segments 21 and 124. More importantly, 「マイナーがまとまって控えていた」 does not say what activity the miners would have held back.  
  Proposed fix: Use 「集合行動問題」, and replace the finding sentence with 「十七年にわたるデータを調べたところ、ビットコインのマイナーが足並みをそろえて採掘のペースを落としたといえるほどの兆しは、平均では見つかりませんでした。」
- **F20** (critical, segment 150): 「結果は確定しています」 can read as saying the results are conclusive. “Fixed” here means that this version’s results will not be changed; a later rerun would be reported separately.  
  Proposed fix: 2026年12月12日までのデータに基づく、この版の結果は変更しません。
- **F21** (critical, segment 153): 「間にあるつながりのうち」 presents the links as existing and only their testing as pending. The English presents possible links, each an untested question rather than a finding.  
  Proposed fix: この結果と私たちの先行研究との間にありうるつながりで、まだどの研究でも検定されていません。それぞれ知見ではなく問いであり、今後の研究の一覧に反映されます。
- **F22** (major, segment 163): 「研究結果」 and 「全結果」 collapse two distinct items: the study’s formal outcome classification and the full set of results.  
  Proposed fix: Replace 「研究結果、定義」 with 「研究としての判定、定義」.
- **F23** (critical, segment 167): 「どちらも除外と読めます」 blurs the hypothetical “would read ruled out” for the exploratory half. These are not additional formal decisions from the confirmation tests.  
  Proposed fix: 探索：H1 は −0.0080、H2 は −48 秒。同じ判定ルールを当てはめれば、どちらも「除外」に相当します。
- **F24** (major, segment 168): 「研究結果の意味」 makes this a heading about results in general. “Research outcome” refers to the formal decision explained immediately below.  
  Proposed fix: 研究としての判定が意味すること
- **F25** (major, segment 169): 「研究結果」 labels the formal decision as a generic result. 「定めた平均的な効果」 can also suggest a typical effect rather than an average effect of the size specified in advance.  
  Proposed fix: Use 「<span class="label">研究としての判定</span>」 and replace 「定めた平均的な効果に反する証拠」 with 「あらかじめ定めた大きさの平均効果に反する証拠」.
- **F26** (major, segment 180): In a finding explicitly classified as a classification, 「研究結果」 obscures that H1 and H2 are formal decisions. 「平均的な効果」 can be read as a typical effect rather than an effect measured on average.  
  Proposed fix: Replace the wording after <br> with 「研究としての判定：H1 は除外、H2 も除外（あらかじめ定めた、経済的に意味のある大きさの平均効果に反する証拠）。」
- **F27** (critical, segment 181): 「協調はありません」 reads as a general present-tense claim. The English is an interpretation of the historical study results, not a claim that economically meaningful coordination does not occur.  
  Proposed fix: 対象期間中、難易度調整のタイミングをめぐる、経済的に意味のある系統的な協調はありませんでした。
- **F28** (critical, segment 183): 「リセットが近くない期間の中ほど」 can make “not near a reset” a condition on which periods qualify. It describes where the placebo is measured within each period. The window definition also says 「時刻で数えた」, though header times are used to measure the intervals, not count them.  
  Proposed fix: Replace the first sentence of the window definition with 「<b>窓：</b>ブロックヘッダーに記録された時刻（観測された到着時刻ではありません）に基づく、連続する144個のブロック間隔で、約一日分です。」 Replace the placebo definition with 「<b>プラシーボ：</b>各期間の中ほどの、リセットが近くない箇所で求めた同じ指標。」
- **F29** (critical, segment 184): 「結果を見る前」 makes the timing condition merely that the tests were set before seeing the results. The chronology specifies that they were set before looking at the confirmation data, after exploration on the other half.  
  Proposed fix: 確認データを見る前に定めた検定
- **F30** (critical, segment 237): 「最終日の超過の平均は 5.1% でした」 omits that 5.1% was a slowdown. The direction matters because this is the descriptive subgroup on the slower side of the threshold.  
  Proposed fix: Replace 「検定した半分の最終日の超過の平均は 5.1% でした（49 期間）」 with 「検定に使った半分では、最終日の超過指標が示す減速は平均 5.1% でした（49期間）」.
- **F31** (major, segment 254): 「ビットコイン上でタイムスタンプを付けたマニフェストに凍結」 makes the audit sequence hard to parse. The protocol, script, and tests were frozen in the manifest, and the manifest was timestamped on Bitcoin before the confirmation data were opened.  
  Proposed fix: 確認用のデータを開く前に、プロトコル、分析スクリプト、テストをマニフェストに記録して凍結し、そのマニフェストにビットコイン上でタイムスタンプを付けました

## Could not verify

- The segment list does not include chart metadata, so I could not verify which charts are designated page-only.
