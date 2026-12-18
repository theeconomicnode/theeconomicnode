# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cdc73a80f21d915cc81482ce7652164d93be8e89d271f1159f4e30cb1126bba6`; 30292 tokens in, 15193 out; about $0.11.

## Verdict

Only after the fixes below. The translation needs corrections where it blurs the difficulty adjustment itself, implies a stronger separation between the two data halves, leaves the direction of the timestamp shift unclear, or changes how readers may understand a finding or limitation.

## Findings

- **F1** (major, segment 1): 「マイニングのリセット」 suggests that mining itself resets, and 「マイナーを誘う」 does not clearly express the incentive created by the difficulty adjustment.  
  Proposed fix: ビットコインの難易度調整には、マイナーが結果を自分たちに有利に変える誘因があります。実際にそうした行動が取られた兆しはありません
- **F2** (major, segment 4): 「マイニングのリセット」 misidentifies what is reset, and 「それを利用した」 can mean ordinary use of the adjustment rather than acting on the incentive to influence it.  
  Proposed fix: ビットコインの難易度調整には、マイナーが結果を自分たちに有利に変える誘因があります。実際にそうした行動が取られた兆しはありません
- **F3** (major, segment 5): 「直前の二週間にかかった時間」 reads as the duration of two calendar weeks, rather than the elapsed time needed to mine the preceding period's blocks.  
  Proposed fix: 約二週間ごとに、ビットコインは、直前の期間のブロックを生成するのにかかった時間に応じて、この作業を楽にしたり難しくしたりします。
- **F4** (major, segment 5): 「楽になったマイニングは、すべてのマイナーが分け合う」 suggests that miners divide up the mining work. The English says that every miner benefits from the lower difficulty.  
  Proposed fix: 電源を切ったマイナーは自分が報酬を得る機会を失う一方、その後にマイニングが楽になる恩恵は、すべてのマイナーが受けます。
- **F5** (critical, segment 13): 「検定に使わない別の半分」 can imply that nothing from the exploration half entered the test. The English says only “the other half of the periods”; segment 168 discloses that the halves share boundary timestamps.  
  Proposed fix: <b>先にルールを固定：</b>もう一方の半分の期間を先に探索し、その後でルールを固定してビットコイン上に記録してから、検定を一度だけ実行しました。
- **F6** (major, segment 22): 「競争するビジネス」 describes the miners as a business activity rather than competing businesses. 「見るのに格別にわかりやすい場所」 also obscures why Bitcoin is a setting in which to study coordination.  
  Proposed fix: ビットコインのマイナーは互いに競争する事業者です。システムには彼らを組織する仕組みがなく、すべてのブロックとその記録時刻は公開されています。そのため、ビットコインは協調の有無を調べるのにとりわけ分かりやすい事例です。
- **F7** (major, segment 42): 「自分の基準」 can refer to the reader's own benchmark. The instruction is to compare each estimate only with the threshold for that particular test.  
  Proposed fix: 各点は、対応する検定の基準とのみ比べてください。
- **F8** (major, segment 79): 「期間中の計算能力の増加を考慮したもの」 can read as an explicit adjustment for an observed rise in computing power. The English says the fitted trend allows for computing power to grow; it does not say that growth was separately measured or used in the fit.  
  Proposed fix: その日の 144 ブロックにかかった時間を、十四日分すべてのデータに当てはめた直線と比べています。この直線を使うことで、期間中に計算能力が増える場合も考慮できます。
- **F9** (major, segment 84): 「時計への小さな押し上げ」 reads like an action on a clock and does not clearly name the measured result: a small shift toward a later recorded time.  
  Proposed fix: タイムスタンプはわずかに後の時刻にずれる
- **F10** (major, segment 88): 「平均の前方へのずれ」 uses a spatial direction and does not tell the reader that a forward shift means a later recorded time.  
  Proposed fix: 各期間の最後のタイムスタンプが、より後の時刻へどれだけずれたかを時代別に平均し、秒で示しています。意味のある最小のずれとしてあらかじめ定めた 600 秒と比較しています。
- **F11** (major, segment 89): 「前方へのずれ」 leaves the direction of the plotted seconds unclear in the chart description. The values represent shifts toward later timestamps.  
  Proposed fix: 冒頭を「棒グラフ。最後のタイムスタンプが、より後の時刻へどれだけずれたかを時代別に平均したもの：」に置き換えます。
- **F12** (major, segment 100): 「前方へのずれ」 again leaves it unclear whether the plotted seconds represent earlier or later timestamps.  
  Proposed fix: 冒頭を「棒グラフ。最後のタイムスタンプが、より後の時刻へどれだけずれたかを時代別に平均したもの：」に置き換えます。
- **F13** (major, segment 123): 「そのどちらも生みうます」 is malformed and obscures the caveat that either change in the block gaps could arise from software or pool conventions.  
  Proposed fix: どちらの変化も、期間の境目でのマイニングソフトウェアの動作やプールの運用慣行によって起こり得ます。
- **F14** (critical, segment 128): 「協調があったことに反する証拠」 can read as evidence contrary to an established fact that coordination occurred. The English treats meaningful, systematic coordination as the proposition the evidence weighs against, not as a fact.  
  Proposed fix: これらの結果は、難易度の時計をめぐって意味のある系統的な協調があったという見方に反する証拠です。
- **F15** (critical, segment 130): 「単独のマイナーまたは一つのプールに限られる操作」 makes the actor count the only restriction. It drops the separate qualification that the manipulation is isolated.  
  Proposed fix: 一人のマイナーまたは一つのプールによる、個別の事例に限られる操作や、あらかじめ定めた基準を下回る効果は、否定できません。
- **F16** (major, segment 132): 「ブロックの時間」 does not clearly name the timing data used to infer computing power; it can read as a duration belonging to an individual block.  
  Proposed fix: ブロックはランダムな間隔で到着するため、計算能力を直接観測するのではなく、ブロックの時刻をもとに推定しています。
- **F17** (major, segment 140): 「前方へのずれ」 does not specify whether the timestamp moves earlier or later. The proposed research question is about the small shift toward a later time.  
  Proposed fix: 期間の最後のタイムスタンプがわずかに後の時刻へずれるのは、何が原因なのでしょうか。マイニングソフトウェア、プールの時計、それともほかの何かでしょうか。
- **F18** (major, segment 168): 「前方へのずれ」 does not specify that positive displacement is toward a later timestamp. In the same formula, 「スケールなし」 can imply a quantity without a scale or unit, whereas “unscaled” means the comparison quantity is not adjusted by the retarget ratio.  
  Proposed fix: （t<sub>h</sub> がより後の時刻にずれた量）、D2 = S から、期間のブロック 1〜h−2 で平均した同じ量（リターゲット比による補正なし）を引いたもの。
- **F19** (major, segment 173): 「凍結前の探索半のばらつきから計算した」 attaches “before the freeze” to the exploration data's spread rather than clearly saying that the benchmark itself was calculated before the freeze.  
  Proposed fix: 凍結したプロトコルは、探索用データのばらつきから凍結前に算出した値として、H1 は 3.2%（対数で 0.032、正確に換算すると 3.3%）、H2 は 78 秒としています。
- **F20** (critical, segment 185): 「結果を見る前」 says the tests were fixed before seeing the results, which still allows inspection of the confirmation data before fixing the tests. In context, “before looking” refers to looking at the confirmation data; exploration had already taken place.  
  Proposed fix: 確認データを見る前に定めた検定
- **F21** (critical, segment 238): The added gloss 「所要時間が傾向をどれだけ上回ったか」 makes 5.1% an unadjusted comparison with trend. The English heading names H1, which subtracts a placebo, while the body says “last-day excess.” The translation should not settle that ambiguity by adding a definition here.  
  Proposed fix: 2018〜2021 年（ブロック 500,000〜699,999。時代は、ブロック高 225,000、500,000、700,000 を境とする範囲です）では、検定に使った半分で、最終日の超過の平均は 5.1% の減速に相当しました（49 期間）。
- **F22** (major, segment 242): 「コードは決定的」 can mean the code is decisive or conclusive. “Deterministic” describes the analysis producing identical output when rerun on identical input.  
  Proposed fix: このコードは決定論的で、公開したブロック表を使って再実行すると、まったく同じ出力が得られます。
- **F23** (major, segment 243): 「より広いブロック表」 can suggest that the original table covered more blocks. In context, “wider” refers to additional columns; the published table contains the two columns the analysis reads.  
  Proposed fix: 凍結した分析は、私たちのブロック供給の研究で使った、列数の多いブロック表を読み込みました。
- **F24** (major, segment 245): 「私たちの調査は網羅的ではない」 can refer to the study's coverage of resets, just described as complete for eligible resets. “Our search was not exhaustive” limits the search for prior work and therefore the claim to priority.  
  Proposed fix: 先行研究の検索は網羅的ではないため、私たちが最初だとは主張しません。
- **F25** (major, segment 269): 「ブロックの高さ」 departs from the fixed term 「ブロック高」 and can obscure that the published column records each block's position in the chain.  
  Proposed fix: ブロック表（各ブロックのブロック高とヘッダー時刻、公開のチェーンデータ）
- **F26** (major, segment 277): 「前方へのずれ」 leaves the direction unspecified in the measure name. “Forward shift” here is a shift toward a later recorded time, not an earlier one.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">難易度リセット前の最後のタイムスタンプが後の時刻へずれた量</a> <span class="muted">（バージョン 1）</span>

## Could not verify

- Whether the 5.1% in segment 238 is the raw last-day excess or the placebo-adjusted H1 estimate. The English heading and body point to different labels.
- Whether the link text in segment 157 is the official title of the linked methods note or descriptive navigation text. The supplied material does not establish whether the own-page citation rule applies there.
