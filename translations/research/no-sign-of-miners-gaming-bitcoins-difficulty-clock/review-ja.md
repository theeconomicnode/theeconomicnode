# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4c9f342036e5ca0897d707a388e26a986895d054b5211befc868eccab9b2879a`; 31097 tokens in, 11028 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to state the subgroup result’s direction, preserve the limits on what the aggregate data establish, and clarify several descriptions of the measures and data split before it is published as a labelled translation.

## Findings

- **F1** (major, segment 1): 「マイナーを誘う」「利用した兆しはない」 leave it unclear what miners are tempted to do. 「利用した」 can also be read as ordinary use of the reset rather than acting on the incentive to influence it.  
  Proposed fix: ビットコインの難易度調整には、マイナーが自分たちに有利に働きかける誘因があります。実際にそうした兆しはありません
- **F2** (major, segment 2): 「ブロック生成を遅らせたり」 can suggest delaying particular blocks. The first behavior under study is miners slowing their mining activity, as distinct from changing recorded times.  
  Proposed fix: マイニングのペースを落としたり、ブロックに記録する時刻をずらしたり
- **F3** (major, segment 4): 「マイナーを誘惑します」「それを利用した」 do not make clear that the headline is about acting on an incentive to influence the reset, rather than simply making use of it.  
  Proposed fix: ビットコインの難易度調整には、マイナーが自分たちに有利に働きかける誘因があります。実際にそうした兆しはありません
- **F4** (major, segment 5): 「直前の二週間にかかった時間」 reads as the time taken by a fixed span of two weeks. The reset uses the actual time taken to produce the preceding period’s blocks.  
  Proposed fix: 約二週間ごとに、ビットコインは、直前の期間のブロック生成にかかった時間に応じて、この作業を楽にしたり難しくしたりします。
- **F5** (major, segment 8): 「ブロックは意味のあるほど遅くならず、記録された時刻もほとんど押し上げられていませんでした」 blurs the two measurements in the standalone summary. The first concerns the pace of block production; the second concerns a small shift toward later recorded times.  
  Proposed fix: <b>2009年以降の 235 回の約二週間の期間では、マイナーが集団で次の期間のマイニングを楽にした兆しは見つかりませんでした。ブロックの生成ペースに意味のある低下はなく、記録された時刻の、より後の時刻へのずれもごくわずかでした。</b>
- **F6** (major, segment 22): 「ここは見るのに格別にわかりやすい場所です」 is a literal rendering that obscures the point: the preceding features make Bitcoin an unusually clear setting for investigating coordination.  
  Proposed fix: こうした事情から、ビットコインではマイナーの協調の有無をとりわけ調べやすくなっています。
- **F7** (major, segment 26): 「一つのブロックを通常の二時間分だけ押し上げる」 makes the block itself the object of the shift and can make two hours sound like the usual amount of adjustment rather than an adjustment that ordinary rules still allow.  
  Proposed fix: 通常のルールの範囲内で、一つのブロックの記録時刻を二時間先にずらすことは、引き続き認められます。
- **F8** (major, segment 79): 「最終日は次の期間の最初のブロックまでつながっています」 does not clearly identify the endpoint of the measurement window. The measured time includes the interval leading into that next block.  
  Proposed fix: 最終日の計測区間は、次の期間の最初のブロックで終わります。
- **F9** (major, segment 89): 「後ろへずれた平均の幅」 can be read as an average size of offsets. The chart reports a signed mean, with a shift toward a later timestamp as the positive direction.  
  Proposed fix: ビットコインの難易度リセット：各期間の最後のタイムスタンプが、より後の時刻へどれだけずれたかを時代別に平均した棒グラフ：2012年まで 35 秒（48 期間）、2013–17年 73 秒（69 期間）、2018–21年 32 秒（49 期間）、2022–26年 131 秒（69 期間）。破線は 600 秒を示します。
- **F10** (major, segment 100): 「後ろへずれた平均の幅」 can be read as an average size of offsets. The chart reports a signed mean, with a shift toward a later timestamp as the positive direction.  
  Proposed fix: ビットコインの難易度リセット：各期間の最後のタイムスタンプが、より後の時刻へどれだけずれたかを時代別に平均した棒グラフ：2012年まで 35 秒（48 期間）、2013–17年 73 秒（69 期間）、2018–21年 32 秒（49 期間）、2022–26年 131 秒（69 期間）。破線は 600 秒を示します。
- **F11** (major, segment 123): 「誰かが時計を動かした結果である必要もありません」 reads as a statement about what is required. The English makes an evidentiary point: the measured shift need not have been caused by anyone changing a clock.  
  Proposed fix: また、タイムスタンプの小さなずれが、誰かが時計を動かした結果だとは限りません。
- **F12** (major, segment 158): 「各知見をどう検定し」 implies that every finding undergoes a statistical test. The link describes how findings are checked generally, including findings that the page classifies separately from statistical inference.  
  Proposed fix: 各知見をどう検証し、その分析をどう再実行し、知見をどうレビューするか
- **F13** (critical, segment 168): 「期間のブロック 1〜h−2」 can be read as starting at blockchain block height 1, particularly because 「ブロック 1〜979,892」 earlier in the same segment uses absolute heights. The H2 baseline averages only over blocks within the period.  
  Proposed fix: D2 = S から、その期間の先頭（1 番目）のブロックからブロック h−2 までについて、同じ量（リターゲット比による補正なし）を平均した値を引いたもの。
- **F14** (critical, segment 182): 「協調はありません」 makes the English’s terse interpretation read as an unconditional statement that coordination did not occur. In context, it is an interpretation of what the aggregate results show; the possibility of smaller or isolated effects remains unresolved.  
  Proposed fix: 難易度の時計をめぐる経済的に意味のある系統的な協調は、データからは認められません。個々のプールの行動が互いに打ち消し合い、より小さな効果や個別の事例に限られる効果が見えなくなっているかどうかは、未解決です。
- **F15** (critical, segment 184): 「リセットが近くない期間の中ほど」 can make the absence of a nearby reset a criterion for selecting a period. It describes where the placebo is measured within each period: in the middle, away from that period’s reset.  
  Proposed fix: <b>プラシーボ：</b>リセットが間近にない、期間の中ほどで求めた同じ指標。
- **F16** (major, segment 185): 「結果を見る前に」 allows the reading that the authors could inspect the confirmation data as long as they had not yet seen test results. The relevant timing is before looking at the confirmation data, not before looking at results generally.  
  Proposed fix: 確認データを見る前に定めた検定
- **F17** (major, segment 188): 「奇数の半分だけで」 can mean using only half of the odd-numbered periods. The odd-numbered periods themselves constitute the exploration half.  
  Proposed fix: <b>12月14日 21:29 まで：</b>奇数番号の期間だけを対象に、分析スクリプトの草稿を使って探索しました（以下に報告）。
- **F18** (major, segment 191): 「偶数の半分での最初の実行の試み」 can mean that the first attempt used only half of the even-numbered periods, rather than the confirmation half made up of even-numbered periods.  
  Proposed fix: 偶数番号の期間を対象とした最初の実行試行。
- **F19** (critical, segment 238): 「最終日の超過の平均は 5.1% でした」 omits what the percentage means: the subgroup result corresponds to slower block production, not just an unspecified 5.1% difference.  
  Proposed fix: 検定に使ったデータでは、最終日の超過の平均は 5.1% の減速に相当しました（49 期間）。
- **F20** (major, segment 253): 「奇数の半分での探索」 can read as exploration on half of the odd-numbered periods. This audit entry refers to the entire odd-numbered half of the data.  
  Proposed fix: 奇数番号の期間を対象とした探索
- **F21** (major, segment 255): 「ビットコイン上でタイムスタンプを付けたマニフェストに凍結」 can read as freezing the materials in a manifest that had already been timestamped. The audit point is that the manifest recorded the frozen materials and was timestamped before the confirmation data were opened.  
  Proposed fix: プロトコル、分析スクリプト、テストをマニフェストに記録して凍結し、確認用データを開く前に、そのマニフェストにビットコイン上でタイムスタンプを付与
- **F22** (major, segment 257): 「偶数の半分での確認」 can read as confirmation on half of the even-numbered periods. The confirmation run used the half consisting of even-numbered periods.  
  Proposed fix: 偶数番号の期間を対象に、変更を加えず確認を一度だけ実行
- **F23** (major, segment 295): 「マイナーを何について検定したか」 sounds as though the miners themselves were tested. The revision instead clarifies which behavior the study looked for in the aggregate data.  
  Proposed fix: 一文の知見に、検定の対象（マイナーが次の期間のマイニングを楽にしたかどうか）を明記し、ホームページや検索結果でも趣旨が正しく伝わるようにしました。<span class="muted">理由：執筆基準（2026年12月19日）：再利用されるすべての文は、見出しから離れても単独で意味が通らなければなりません。</span>

## Could not verify

- The excerpts do not establish whether the descriptive link text in segments 157 and 158 is an official page title or navigation copy, so the glossary’s rule for citing the project’s own page titles could not be checked for those links.
