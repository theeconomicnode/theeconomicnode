# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `77b28417555e7bce74d4cdf62da58a242798395755ca697fc6793ea1db3ec527`; 41197 tokens in, 15382 out; about $0.12.

## Verdict

Only after the fixes below. The main result and most limitations are preserved, but some passages blur the distinction between an estimated shift in recorded times and an actual clock change. Others overstate what the study established, make the tested sample or measurement units unclear, or misdescribe what was attested on Bitcoin.

## Findings

- **F1** (major, segment 1): 「多く稼ぐ」means earning a lot, not earning more. 「ルールをごまかして」also leaves it unclear how the rules figure in the suspected cheating.  
  Proposed fix: 稼ぎを増やすために、ビットコインのルールを悪用する人はいるのでしょうか。調べました
- **F2** (major, segment 4): As in the page title, 「多く稼ぐ」loses the comparison in “earn more,” and 「ルールをごまかして」obscures what “cheating Bitcoin’s rules” means.  
  Proposed fix: 稼ぎを増やすために、ビットコインのルールを悪用する人はいるのでしょうか。調べました
- **F3** (critical, segment 5): In 「意味を持つほど大きな減速も、記録時刻への押し上げも」, the size qualification can be read as applying only to the slowdown. The English rules out neither a slowdown nor a timestamp shift of every size.  
  Proposed fix: 重要とみなすほど大きなブロック生成の減速も、同じく重要とみなすほど大きな記録時刻のずれも、見つかりませんでした。
- **F4** (critical, segment 6): 「引き延ばせます」and 「こともできます」state the two mechanisms as definite capabilities rather than preserving the hypothetical “could.” 「ブロックが遅く見える」also leaves it unclear that the apparent slowdown is in block generation.  
  Proposed fix: マイナーがマシンの電源を切れば、その時間が延びるかもしれません。また、最後のブロックに実際より後の時刻を書き込めば、ブロックの生成に時間がかかったように見せられるかもしれません。
- **F5** (major, segment 11): 「マイナーが全体として」「ブロックを遅らせたり」can be read as miners in the aggregate delaying individual blocks. The finding is about a collective slowdown in block generation or a shift in recorded times.  
  Proposed fix: <b>2009年から2026年までのビットコインの二週間ごとの期間のうち半数を調べましたが、マイナーがそろって、マイニングを楽にするためにブロック生成のペースを落としたり、記録時刻を後にずらしたりしたという、無視できないほどの兆候は見つかりませんでした。</b>
- **F6** (critical, segment 14): 「100 分かかるはずのブロック」does not make clear that 100 minutes is the total for a group of blocks, not the time per block. 「5% 長いことを定めていました」also obscures that 5% was a preset threshold relative to the earlier pace.  
  Proposed fix: <b>難易度調整前に、重要とみなすほどのブロック生成の減速は見つかりませんでした。</b>2009年12月から2026年11月下旬までの二週間ごとの期間のうち、235期間を検定しました。ある数のブロック（トランザクションのまとまり）を生成するのに、それ以前の日々と同じペースなら合計100分かかるとします。難易度調整前の最終日には、同じ数のブロックの生成に平均で約101.6分かかりました。それ以前のペースから見込まれる時間より5%長くかかることを、重要とみなす最小の減速としてあらかじめ定めていました。
- **F7** (critical, segment 15): 「年代ごとの検定」can suggest tests by decade rather than by the study’s stretches of years. More importantly, 「期間のもう一方の半分」can be read as a chronological half, obscuring why 5.1% and 0.8% are both results for the same years.  
  Proposed fix: <b>基準をわずかに上回ったのは、一つの時期だけでした。</b>検定に使った期間のうち、2018年から2021年に限ると、減速は5.1%でした。時期ごとの検定はしていません。検定に使わなかった残り半数の期間では、同じ時期の値は0.8%でした。
- **F8** (major, segment 16): 「時計への押し上げ」sounds like a change to a clock itself, and 「そうでなければあったはずの時刻の私たちの推定」obscures what the 74 seconds is measured against.  
  Proposed fix: <b>重要とみなすほど大きな記録時刻のずれは見つかりませんでした。</b>各期間の最後のブロックに記録された時刻は、ずれがなければ記録されていたと私たちが推定した時刻より、平均で74秒後でした。これは、重要とみなす基準の600秒の約八分の一です。
- **F9** (major, segment 17): 「ルールを先に固定しました」can be read as referring to Bitcoin’s protocol rules, the subject of the page, rather than the researchers’ test rules.  
  Proposed fix: <b>検定のルールを、検定の実行前に固定しました。</b>全470期間から、一期間おきに選んだ半数をまず探索しました。そのあとで検定のルールを固定し、残りの235期間で検定を一度だけ実行しました。
- **F10** (critical, segment 19): 「全マイナーの平均」suggests an average of individual miners’ measurements. The study averaged network-wide measurements and did not observe individual miners.  
  Proposed fix: 以下では、これほど小さな痕跡が意外である理由と、ネットワーク全体の平均では何が見えなくなりうるかを説明します。
- **F11** (critical, segment 23): 「規則の変更は、そうした攻撃の一つを塞ぐものです」does not preserve the conditional “would close.” The result depends on adoption of the proposal.  
  Proposed fix: 提案されている規則の変更が採用されれば、そうした攻撃の一つを防げることになります。
- **F12** (major, segment 24): 「共同住宅」usually means a multi-unit residential building, not a flat that residents share. That makes the example’s shared heating costs harder to understand.  
  Proposed fix: 一つの住戸を何人かで借りているとします。全員が暖房を弱めれば全員の光熱費が下がりますが、一人ひとりにとっては、自分の暖房をつけたままにするほうが暖かく過ごせます。
- **F13** (major, segment 25): The standalone title’s 「難易度リセット」can sound like restoring an initial difficulty. 「ブロックには、…減速」also leaves the reader to infer that the chart measures the pace of block generation.  
  Proposed fix: ビットコインでは、難易度調整前に重要とみなすほどのブロック生成の減速は見られませんでした
- **F14** (major, segment 27): In standalone alt text, 「難易度リセット」can mean restoring a default, and 「期間の傾向よりどれだけ遅く、または速く出たか」does not name the quantity whose trend provides the comparison.  
  Proposed fix: 冒頭を「ビットコインの難易度調整：調整期間の14日間について、各日のブロック生成にかかった時間がその期間の傾向よりどれだけ長かったか、または短かったかを、235期間で平均した折れ線グラフ：」に置き換え、日別の数値と破線の説明は続けて残します。
- **F15** (major, segment 33): As in segment 27, 「難易度リセット」can mean restoring a default, and the standalone alt text does not clearly identify block-generation time as the quantity compared with the trend.  
  Proposed fix: 冒頭を「ビットコインの難易度調整：調整期間の14日間について、各日のブロック生成にかかった時間がその期間の傾向よりどれだけ長かったか、または短かったかを、235期間で平均した折れ線グラフ：」に置き換え、日別の数値と破線の説明は続けて残します。
- **F16** (major, segment 39): 「検定では、測り方を変えて」can suggest the researchers changed the test method to obtain 1.6%. The English distinguishes the test’s measure from the chart’s measure.  
  Proposed fix: この図とは異なる測り方を用いた検定の結果は、1.6%でした。
- **F17** (major, segment 47): 「リセット前」does not tell a standalone reader what is adjusted, and 「わずかしか遅くなかった」makes it difficult to tell whether the chart concerns when blocks arrived or the times recorded in them.  
  Proposed fix: ビットコインの難易度調整前、最後のブロックの記録時刻のずれはどの時期もわずかでした
- **F18** (major, segment 48): 「後ろへどれだけ押し上げられたか」mixes spatial metaphors and can sound like an actual intervention rather than a measured shift toward a later recorded time.  
  Proposed fix: 各期間の最後のブロックの記録時刻がどれだけ後の時刻にずれていたかを、時期ごとに平均し、秒単位で示しています。破線は600秒で、重要とみなす最小のずれとしてあらかじめ定めた値です。
- **F19** (major, segment 83): 「マイニングの難しさをリセットします」can imply returning to an initial difficulty, rather than adjusting it. 「リセットが近くない期間の中ほど」also makes the absence of a nearby adjustment sound like a property of the whole period, not of the comparison window.  
  Proposed fix: 冒頭は「ビットコインは2,016ブロックごと、つまり一日144ブロックなら約十四日ごとに、マイニングの難易度を調整します。」とします。末尾は「次に、難易度調整の時点から離れた期間の中ほどで同じ比較を行い、その値を差し引きました。」とします。
- **F20** (major, segment 89): 「小さな効果と個別の事例」makes the heading about effects and cases, rather than about effects that can be small or confined to isolated cases. 「一人のマイナー」also unnecessarily limits a miner to an individual person.  
  Proposed fix: <b>小さな効果や、個別の事例に限られる効果。</b>この検定では、単独のマイナーまたは一つのプールによる個別の操作や、あらかじめ定めた基準（減速は5%、記録時刻のずれは600秒）を下回る効果を否定できません。
- **F21** (major, segment 94): 「タイミングや…時刻を変えている」asks whether pools actively alter their timing. The English asks whether their timing differs around the reset; it does not presuppose a deliberate alteration.  
  Proposed fix: 二週間ごとの難易度調整の前後で、個々のマイニングプールがブロックを生成するタイミングやブロックに記録する時刻に、ネットワーク全体の平均では見えない違いがあるのでしょうか。
- **F22** (major, segment 119): 「測定された時計の変更ではありません」is not a clear statement that no clock change was directly measured. Also, 「95% 区間は、…ブートストラップ…です」equates the intervals with the procedure used to calculate them.  
  Proposed fix: 該当箇所を「Sは秒単位の代理指標であり、時計の変更量を直接測った値ではありません。」および「推定値は期間にわたる平均です。95%区間は、期間を再標本化の単位とするパーセンタイル・ブートストラップ（10,000回の再標本化、シード19）で求めました。」とします。
- **F23** (major, segment 130): 「チェーン」is unexplained at its first supplied use, and 「統計的な確認」can be read as statistical confirmation rather than a check used to support inference.  
  Proposed fix: 観察はチェーン（ブロックが順につながった公開記録）から読み取れるものを数え、分類は事前に定めたルールで結果を区分し、推論は統計的な検討を通じて集計したデータの範囲を超える判断を行い、解釈はそのパターンが何を意味するかを読み取ります。
- **F24** (critical, segment 134): 「対象期間中にはありませんでした」turns the English’s abbreviated interpretation into a categorical claim about the whole period. The result concerns economically meaningful, systematic coordination visible in the network-wide average, not whether coordination ever happened. The prose also repeats the result label 「未解決」rather than expressing what remains undetermined.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">知見 4</a> · 解釈 · <b>未解決</b></span><br>難易度調整の時刻をめぐる、経済的に意味のある規模の系統的な協調は、ネットワーク全体の平均では見られませんでした。個々のプールの行動が互いに打ち消し合うことで、より小さな効果や一部に限られた効果が見えなくなっているかどうかは、確定していません。
- **F25** (major, segment 138): 「価格も、トランザクションも、プールのラベルもありません」can be read as claiming that these things are absent from the source. The English says none of them was used in the analysis.  
  Proposed fix: 使用したのはこの二項目だけで、価格、トランザクション、プールのラベルは使っていません。
- **F26** (critical, segment 140): 「不完全だった期間 486」can suggest damaged or missing data. The exclusion was because period 486 had not finished.  
  Proposed fix: <b>除外したもの：</b>難易度が下限にあった期間0から15と、まだ終わっていなかった期間486です。
- **F27** (major, segment 141): 「両方の半分がバイト単位で同じに再現」makes the data halves themselves sound like the objects reproduced, or like they match each other. Each run output matches its own original byte for byte.  
  Proposed fix: 公開した表を使って凍結済みのスクリプトを実行すると、確認と探索の両方について、元の出力とバイト単位で完全に一致する結果が得られます。
- **F28** (major, segment 149): 「ブロック 980,194 に記録されました」can imply that the submitted timestamp itself was stored in the block. The English distinguishes submission from on-chain attestation.  
  Proposed fix: <b>凍結の一分後：</b>マニフェストのタイムスタンプを送信しました。約35分後、ビットコインのブロック980,194でそのタイムスタンプが裏付けられました。
- **F29** (major, segment 150): 「タイムスタンプの記録の二時間強あと」and 「タイムスタンプの記録を確認」refer to recording rather than attestation. The attestation is the event that starts the interval and the condition the run checks.  
  Proposed fix: <b>2026年12月15日、タイムスタンプが裏付けられてから二時間強：</b>偶数番号の期間を使い、まずタイムスタンプの裏付けを確認する仕組みを通して、最初の実行を試みました。出力フォルダがなかったため、出力を書き込む前に停止しました。
- **F30** (critical, segment 154): 「144 のブロック間隔（それぞれ約一日）」makes each block interval about a day. In the English, each of the 14 windows is about a day and contains 144 intervals.  
  Proposed fix: 難易度調整の各期間について、14の窓を用います。各窓は144のブロック間隔からなり、約一日に相当します。
- **F31** (major, segment 204): 「コードは決定的です」can mean the code is decisive, not deterministic. The date parenthetical also says 「タイムスタンプの記録」where the English measures the elapsed time from attestation.  
  Proposed fix: 日付の括弧書きは「（2026年12月15日、タイムスタンプが裏付けられてから二時間強）」とし、「コードは決定的です。」は「このコードは、入力と実行条件が同じなら常に同じ出力を返します。」とします。
- **F32** (critical, segment 211): 「活動を抑えれば全員が得をする」makes a shared benefit certain under collective restraint. The English says competitors “could all gain.”  
  Proposed fix: 競争相手がそろって活動を抑えれば全員が得をしうる一方、単独で活動を抑えると、その代価は行動した者だけが負います。同じ難問は、そのような場面ならどこにでも現れます。
- **F33** (critical, segment 216): 「次の難易度を約 0.36% 下げます」states the change as a direct effect. The English gives a conditional calculation, all else equal.  
  Proposed fix: 減速については、最終日分のブロック生成にかかる時間が傾向より5%長いことを基準としました。ほかの条件が同じなら、次の難易度は約0.36%下がる計算です（十四日分のうち一日分の5%）。
- **F34** (major, segment 217): 「二つの検定は、どちらも意味を持つ大きさにはるかに及ばない」makes the tests themselves sound too small or inadequate. The title is about the estimated effects falling short of their thresholds.  
  Proposed fix: ビットコインの難易度調整：二つの検定で、効果はいずれも重要とみなす基準を大きく下回りました
- **F35** (major, segment 221): 「最終日のブロックの遅れ」can mean delays to individual blocks or their delivery, rather than slower block generation on the last day.  
  Proposed fix: <tspan font-weight="650">最終日のブロック生成の減速（主な検定）：</tspan> +1.6%（−0.7% から +3.9%）
- **F36** (major, segment 223): 「最終日のブロックの遅れ」again fails to distinguish the block-generation slowdown from a delay to individual blocks or their delivery.  
  Proposed fix: <tspan font-weight="650">最終日のブロック生成の減速（データのもう一方の半分）：</tspan> −0.8%（−3.0% から +1.5%）
- **F37** (major, segment 227): 「ブロックの遅れ」does not identify the charted quantity as a slowdown in block generation.  
  Proposed fix: 最終日のブロック生成の減速
- **F38** (major, segment 231): 「ブロックの遅れ」does not identify the charted quantity as a slowdown in block generation.  
  Proposed fix: 最終日のブロック生成の減速
- **F39** (major, segment 235): 「その点自身の基準」suggests a separate threshold for each plotted point. The threshold belongs to the measure, so the two halves use the same threshold for a given measure.  
  Proposed fix: 二つの検定では測定単位が異なる（減速は対数、記録時刻のずれは秒）ため、各点は、その点が示す指標に対応する基準とだけ比べてください。
- **F40** (critical, segment 255): 「減速はない」reads as a present-tense general rule. The English heading states a finding from the periods studied.  
  Proposed fix: 難易度調整前に重要とみなすほどのブロック生成の減速は見られませんでした
- **F41** (critical, segment 262): 「減速はない」again reads as a general rule rather than a finding. 「十四日すべてを通る直線」can also suggest a line passing through every daily value, rather than a fit using all fourteen days.  
  Proposed fix: 冒頭を「<b>難易度調整前に重要とみなすほどのブロック生成の減速は見られませんでした。</b>各点は期間内の一日を表し、その日の144ブロックにかかった時間を、十四日分のデータに当てはめた直線（期間中の計算能力の伸びを考慮したもの）と比べています。」とします。後段の「十四日すべてを通る線」も「十四日分のデータに当てはめた直線」とします。
- **F42** (critical, segment 263): 「先の半分」can mean the chronologically earlier half of the observations. The comparison is with the half explored first, not with earlier years.  
  Proposed fix: 時期の区分はあらかじめ記述していましたが、時期ごとの検定はしていません。先に探索した半数の期間では、時期別の値は異なっていました。
- **F43** (critical, segment 268): 「これらを見分けられるのは…比べることです」presents the comparison as a definite means of distinguishing the possibilities. The English proposes it as a future check and says it “could” uncover hidden behaviour.  
  Proposed fix: 各難易度調整の前後で、プールごとのブロック数とタイムスタンプを、ほかのノードが独立に記録したブロックの到着時刻と比べれば、これらの可能性を見分けられるはずです。平均では見えない行動が見つかる可能性はありますが、意図までは証明できません。
- **F44** (major, segment 279): 「範囲は、各期間を独立なものとして扱っています」does not clearly state that independence is an assumption used to calculate the intervals. 「本当の不確かさはやや広く」also obscures what would be wider.  
  Proposed fix: <b>期間どうしの依存。</b>区間を求める際には、各期間が独立していると仮定しています。隣り合う期間の値が連動していれば、実際の不確かさを表す範囲はやや広くなります。
- **F45** (major, segment 284): 「コイン」lacks the required first-use explanation and can be read as a whole bitcoin or a currency. Later, 「両方のてこについて」does not tell a reader which two phenomena were tested at the period boundary.  
  Proposed fix: 初出の「コインを攻撃にさらす」は「コイン（ビットコインを構成する個々の単位で、大きさはさまざま）を攻撃にさらす」とします。研究の対象を述べる文は「私たちは、2009年12月30日から2026年12月12日までの対象となるすべての難易度調整について、期間の切り替わりでのブロック生成の減速と記録時刻のずれを直接調べました（データの各半分は所定の役割に使用）。」とします。
- **F46** (critical, segment 294): 「この証明ファイルは…ブロック 980,194 に記録されています」says the proof file is stored in the block. The English says the proof was attested there before the confirmation run.  
  Proposed fix: 確認用データでの実行に先立ち、この証明ファイルはビットコインのブロック980,194で裏付けられています。
- **F47** (major, segment 301): 「ブロック 980,194 に記録」again substitutes recording for attestation, obscuring what the block verifies.  
  Proposed fix: 完了（2026年12月14日、ブロック980,194でタイムスタンプを裏付け）
- **F48** (major, segment 310): 「外部 AI レビュー、方法と編集」can read as three separate activities rather than external AI review of the methods and the editorial text. The distinction from peer review is correct and should remain.  
  Proposed fix: 研究方法と記事の編集面に関する外部 AI レビュー（AI レビューであり、査読ではありません）

## Could not verify

- Whether the bracketed Japanese title in segment 106 matches the published Japanese title of the linked study.
- Which charts are designated page-only, and how the titles, labels and captions appear together in the rendered charts.
