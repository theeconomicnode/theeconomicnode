# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d8bb49d70d86cd5438a3db5c79c00905081f2063c305f94abe4228d91cddab24`; 29772 tokens in, 15200 out; about $0.11.

## Verdict

Only after the fixes below. The Japanese headline obscures what miners have an incentive to do, several passages confuse block-production speed with lateness, and some descriptions change the comparisons, detection capability, or limits of the study.

## Findings

- **F1** (major, segment 1): 「マイニングのリセット」 omits Bitcoin and does not identify the difficulty adjustment. 「動いた兆し」 leaves the action unspecified.  
  Proposed fix: ビットコインの難易度調整には、マイナーがそれを利用して採掘を有利にする誘因があります。実際にそうした兆しはありません
- **F2** (critical, segment 2): 「次の難易度調整を楽にする」 says the adjustment itself would be easier, not that mining would be easier after it. 「単発の効果」 limits the caveat to one-time effects; the English also leaves open effects confined to particular cases.  
  Proposed fix: 2009〜2026年のデータでは、ビットコインのマイナーが次の難易度調整後のマイニングを楽にするために、ブロック生成を遅らせたり時刻をずらしたりした証拠は見つかりませんでした。小さな効果や、個別の事例に限られる効果までは否定できません。
- **F3** (major, segment 4): 「マイニングのリセット」 does not identify what is adjusted, and 「それを使っている」 can mean ordinary use of the adjustment rather than acting on the incentive.  
  Proposed fix: ビットコインの難易度調整には、マイナーがそれを利用して採掘を有利にする誘因があります。実際にそうした兆しはありません
- **F4** (major, segment 5): 「競争をして、その報酬を受け取ります」 can imply that the competitors all receive the reward. 「すべての人」 also broadens the beneficiaries beyond miners.  
  Proposed fix: Replace the first sentence with 「ビットコインのマイナーは、各ブロックの追加とその報酬の獲得を目指して競います。」 and replace 「すべての人にとって」 with 「すべてのマイナーにとって」.
- **F5** (major, segment 8): 「意味のある形で遅くなる」 describes the manner of slowing rather than its magnitude. 「時刻もほとんど押し上げられていません」 makes the observed timestamp shift sound like a measured act of manipulation.  
  Proposed fix: <b>2009年以降の二週間ずつの期間235件を調べましたが、マイナーが協調してそうした兆しは見つかりませんでした。リセット前のブロック生成に意味のある減速はなく、記録された時刻が遅い方にずれた幅もわずかでした。</b>
- **F6** (critical, segment 11): 「最終日のブロックは傾向より平均で約 1.6% 遅くなっていました」 leaves it unclear whether 1.6% refers to blocks being late or to the time taken to produce them.  
  Proposed fix: 最終日分のブロックの生成にかかった時間は、傾向に比べて平均で約 1.6% 長くなっていました。
- **F7** (major, segment 12): 「時計の押し上げに意味のある大きさはありません」 does not clearly name the measured shift. 「そうでなければあったはずの時刻という私たちの推定」 leaves the reference for the 74-second difference unclear.  
  Proposed fix: <b>タイムスタンプのずれは、意味のある大きさには達しませんでした。</b>各期間の最後のタイムスタンプは、時刻をずらさなかった場合について私たちが推定した時刻より、平均で 74 秒後でした。
- **F8** (critical, segment 13): 「期間の半分で探索を行い」 omits that exploration used the other half, not the periods used for the test.  
  Proposed fix: 検定に使った期間とは別の半分で先に探索を行い
- **F9** (major, segment 15): 「この研究の層」 suggests a hierarchy rather than navigation among the study’s three parts.  
  Proposed fix: この研究の構成
- **F10** (critical, segment 17): 「マイナーが誘惑される理由」 presents the miners’ response as established, dropping “might.”  
  Proposed fix: マイナーがそうしたくなる理由は何か
- **F11** (major, segment 18): 「プールは作業と報酬を分け合います」 can mean that separate pools share with each other. The sharing is among miners within a pool.  
  Proposed fix: 多くのマイナーはマイニングプールで協力し、プールの参加者同士で作業と報酬を分け合います。
- **F12** (major, segment 19): 「約十分に一つのブロックを望みます」 is machine-like and obscures the target block interval.  
  Proposed fix: ビットコインは、投入される計算能力の大きさにかかわらず、約十分ごとに一つのブロックが生成されることを目指します。
- **F13** (major, segment 21): 「自分のブロックを手放します」 sounds as though the miner relinquishes blocks it has already mined. The cost is the chance to mine blocks while its machines are off.  
  Proposed fix: 電源を切ったマイナーは、マシンを止めている間、自分でブロックを採掘する機会を失います。
- **F14** (major, segment 22): 「手を引く」 suggests withdrawing from the competition rather than scaling back activity while remaining in it.  
  Proposed fix: 競争相手がそろって活動を抑えれば全員が得をするのに、単独で活動を抑えれば、その代価を払うのは自分だけです。
- **F15** (major, segment 24): 「最終日は、それ以前の日より長くかかります」 reads as though the calendar day itself lasts longer.  
  Proposed fix: 多くのマイナーがマイニングを控えれば、最終日分のブロックの生成には、それ以前の日より長い時間がかかります。
- **F16** (critical, segment 25): 「ブロックの日付」 suggests a calendar date, but the two-hour limit and the duration calculation refer to the time recorded in the block.  
  Proposed fix: Both times, replace 「ブロックの日付」 with 「ブロックに記録する時刻」.
- **F17** (critical, segment 26): 「日付」 obscures that the rule concerns recorded times, not calendar dates. 「この攻撃をふさぎます」 does not explicitly retain the condition that the proposed change would have to be adopted.  
  Proposed fix: Use 「記録時刻」 instead of 「日付」 in the passages about blocks. Replace 「この攻撃をふさぎます」 with 「この変更が採用されれば、この攻撃を防げます」, keeping the BIP 54 link unchanged.
- **F18** (critical, segment 27): 「最終日が傾向より 5% 遅い」 leaves the quantity to which 5% refers unspecified.  
  Proposed fix: 減速については、最終日分のブロックの生成にかかる時間が傾向より 5% 長くなることを基準としました。ほかの条件が同じなら、次の難易度を約 0.36% 下げる大きさです（十四日のうち一日の 5%）。
- **F19** (critical, segment 28): 「どちらの検定も、基準にはるかに届かない」 can mean that the tests themselves fell short of a quality standard. It is the estimated effects that fall short of the thresholds.  
  Proposed fix: どちらの検定でも、効果の推定値は基準を大きく下回りました
- **F20** (major, segment 30): 「最終日の遅れ」 does not identify what slowed, and 「探索半」 is an opaque label for the other half of the periods.  
  Proposed fix: Replace 「最終日の遅れ」 with 「最終日のブロック生成の減速」 and 「探索半」 with 「探索用に分けた半分の期間」.
- **F21** (major, segment 32): 「最終日の遅れ」 can be read as the final day occurring late, rather than slower block production on that day.  
  Proposed fix: <tspan font-weight="650">最終日のブロック生成の減速（確認）：</tspan> +1.6%（−0.7% から +3.9%）
- **F22** (major, segment 34): 「最終日の遅れ、探索半」 does not name what slowed or clearly identify the data subset.  
  Proposed fix: <tspan font-weight="650">最終日のブロック生成の減速（探索用の半分）：</tspan> −0.8%（−3.0% から +1.5%）
- **F23** (major, segment 35): 「探索半」 is an opaque chart label for the half used for exploration.  
  Proposed fix: Replace 「探索半」 with 「探索用の半分」.
- **F24** (major, segment 36): 「最終日の遅れ」 does not identify what slowed, and 「探索半」 is an opaque label for the other half of the periods.  
  Proposed fix: Replace 「最終日の遅れ」 with 「最終日のブロック生成の減速」 and 「探索半」 with 「探索用に分けた半分の期間」.
- **F25** (major, segment 38): 「最終日の遅れ」 can be read as the final day occurring late, rather than slower block production on that day.  
  Proposed fix: <tspan font-weight="650">最終日のブロック生成の減速（確認）：</tspan> +1.6%（−0.7% から +3.9%）
- **F26** (major, segment 40): 「最終日の遅れ、探索半」 does not name what slowed or clearly identify the data subset.  
  Proposed fix: <tspan font-weight="650">最終日のブロック生成の減速（探索用の半分）：</tspan> −0.8%（−3.0% から +1.5%）
- **F27** (major, segment 41): 「探索半」 is an opaque chart label for the half used for exploration.  
  Proposed fix: Replace 「探索半」 with 「探索用の半分」.
- **F28** (critical, segment 42): 「検定は『除外された』」 reads as though the test itself was discarded. The English uses shorthand for ruling out the specified effect at the threshold, as explained in segment 170. 「遅れは対数」 also leaves the measured quantity unclear.  
  Proposed fix: Replace the decision sentence with 「区間全体が破線より左にあれば、その検定で基準とした大きさの効果は『除外』と判定します。」 and replace 「遅れは対数」 with 「ブロック生成の減速は対数」.
- **F29** (major, segment 45): The standalone header 「半」 does not tell readers that the column identifies the exploration or confirmation subset.  
  Proposed fix: データ区分
- **F30** (major, segment 49): 「最終日の遅れ」 does not identify that the test measures slower block production.  
  Proposed fix: 最終日のブロック生成の減速
- **F31** (major, segment 55): 「最終日の遅れ」 does not identify that the test measures slower block production.  
  Proposed fix: 最終日のブロック生成の減速
- **F32** (major, segment 62): 「意味のある遅れ」 describes lateness rather than a slowdown in block production.  
  Proposed fix: リセット前のブロック生成に意味のある減速はありません
- **F33** (critical, segment 63): 「その前の日々の傾向より平均で 1.6% 遅く」 presents 1.6% as the direct comparison with the preceding trend. The next sentence does not make clear that the mid-period measure is subtracted to obtain that result.  
  Proposed fix: 各期間について、最終日分のブロックの生成にかかった時間がそれ以前の日々の傾向からどれだけずれたかを求め、期間の中ほどで求めた同じ指標を差し引きました。この比較で、最終日は平均で 1.6% の減速となりました（範囲は −0.7% から +3.9%）。
- **F34** (major, segment 65): 「意味のある遅れ」 describes lateness rather than a slowdown in block production.  
  Proposed fix: リセット前のブロック生成に意味のある減速はありません
- **F35** (critical, segment 67): 「破線は 5% の遅れを示します」 does not specify what the 5% is measured against.  
  Proposed fix: 破線は、ブロック生成にかかる時間が期間の傾向より 5% 長い水準を示します。
- **F36** (critical, segment 73): 「破線は 5% の遅れを示します」 does not specify what the 5% is measured against.  
  Proposed fix: 破線は、ブロック生成にかかる時間が期間の傾向より 5% 長い水準を示します。
- **F37** (critical, segment 79): 「その直線は最終日自身に引っ張られて上がります（+1.4%）」 makes +1.4% look like the amount by which the line rises. It is the descriptive estimate relative to that fitted line.  
  Proposed fix: この図では、最終日の所要時間を、十四日すべてのデータに当てはめた直線と比較しています。最終日の値自体がその直線を押し上げており、その直線との差は +1.4% です。
- **F38** (critical, segment 85): 「74 秒遅い日付」 calls a seconds-level difference a calendar-date difference and obscures that it is the block’s recorded time.  
  Proposed fix: 平均すると、各期間の最後のブロックに記録された時刻は、予想された時刻より 74 秒後でした（最もありそうなのは 18 秒から 132 秒の間です）。
- **F39** (critical, segment 111): 「時代はあらかじめ定めました」 upgrades “described in advance” to having formally set the eras. 「先の半分」 can refer to the tested half just mentioned instead of the half explored first.  
  Proposed fix: 時代区分は事前に記述していましたが、時代ごとの検定は行っていません。先に探索した半分の期間では、時代別の値が異なっていました。
- **F40** (major, segment 116): 「探索半」 does not clearly identify the subset whose result is given in seconds.  
  Proposed fix: 探索用に分けた半分（秒）
- **F41** (critical, segment 120): 「最終日は」「傾向の 2% 以内」 can be read as the final day measuring 2% of the trend, rather than the average deviation from the trend being no more than 2%.  
  Proposed fix: それでも、2009年12月以降の 470 の期間を通じて、リセット前の最終日分のブロックの生成にかかった時間は、データのどちらの半分でも、平均すると傾向からのずれが 2% 以内でした（一方が −0.8%、もう一方が +1.6%）。
- **F42** (major, segment 122): 「先にマイニングが楽になるのを見て」 can mean that other miners saw mining already become easier. The hypothetical is that they anticipated easier mining.  
  Proposed fix: 別のマイナーは、この先マイニングが楽になると見込んで加速したとします。
- **F43** (major, segment 123): 「最後のブロックへの間隔」「そこからの間隔」 leave the endpoints of the two intervals unclear.  
  Proposed fix: 直前のブロックから最後のブロックまでの間隔が長いか、最後のブロックから次のブロックまでの間隔が短いと、この指標は上がります。
- **F44** (major, segment 127): 「共有された報酬を、すべてのマイナーに差し出しています」 can be read as a protocol reward paid to all miners. The shared benefit is easier mining.  
  Proposed fix: ビットコインの難易度の規則では、マイナーがそろって減速すると、その後のマイニングがすべてのマイナーにとって楽になります。一方、減速する費用を負うのは、実際に減速したマイナーだけです。
- **F45** (critical, segment 128): 「組織的な協調」 suggests organized coordination rather than systematic coordination. 「単発の操作」 narrows the caveat to one-time manipulation.  
  Proposed fix: これらの結果は、難易度調整をめぐる意味のある系統的な協調に反する証拠です。個別の事例に限られる操作や、あらかじめ定めた基準を下回る効果までは否定できません。
- **F46** (critical, segment 130): 「一人のマイナーやプールによる単発の操作」 implies a natural person and limits the caveat to one-time manipulation. The English leaves open manipulation confined to a single miner or pool.  
  Proposed fix: 単独のマイナーまたは一つのプールに限られる操作や、あらかじめ定めた基準を下回る効果は、否定できません。
- **F47** (critical, segment 137): 「誰が動いているのでしょうか」 presupposes that someone is acting. “Who might act” keeps that hypothetical.  
  Proposed fix: そこで残るのは、より興味深い問いです。平均では見えないところで、行動を起こしている可能性があるのは誰でしょうか。
- **F48** (major, segment 139): 「タイムスタンプのタイミングを変えている」 can mean changing when timestamps are written, rather than changing the time values recorded in them.  
  Proposed fix: 個々のマイニングプールは、二週間ごとのリセットの前後で、ネットワーク全体の平均では見えない形で、ブロックを生成するタイミングやブロックに記録する時刻を変えているのでしょうか。
- **F49** (critical, segment 145): 「必ずしもそうではありません」 changes uncertainty about profitability to a claim that profitability is not assured in all cases. 「最終日が 5% 遅ければ」 leaves the denominator unclear, and 「自分のブロックを諦める」 can imply blocks already mined.  
  Proposed fix: 割に合うかどうかは明らかではありません。最終日分のブロックの生成にかかる時間が 5% 長くなれば、ほかの条件が同じなら次の難易度は約 0.36% 下がり、二週間は、同じ作業量で見つかるブロックがわずかに増えます。マシンを止めたマイナーは、停止中に自分でブロックを採掘する機会を失い、利益の大半はほかのマイナーに回ります。
- **F50** (major, segment 164): 「上の記事だけでも読み通せます」 says readers can finish the article, not that they can understand it without the technical section.  
  Proposed fix: 上の記事は、この節を読まなくても内容が分かるように書いています。
- **F51** (critical, segment 168): 「高さ」 does not use the fixed term for block height in the period formula. 「144 ブロック間隔の 14 の窓」 does not clearly say there are 144 intervals in each window. 「一秒に切り上げます」 suggests rounding rather than replacing non-positive durations. 「95% 区間は期間についてのパーセンタイル・ブートストラップ」 does not clearly say that periods are the resampling units.  
  Proposed fix: Use 「難易度調整期間 e = ブロック高 ÷ 2,016」; 「H1：各期間を 14 の窓に分け、各窓はブロック間の間隔 144 個で構成します。」; 「コードは、窓の所要時間がゼロ以下の場合に、その値を一秒に置き換えます。」; and 「95% 区間は、期間を単位とするパーセンタイル・ブートストラップで求めました（10,000 回の再標本化、シード 19）。」
- **F52** (critical, segment 170): 「その大きさをはるかに下回る効果を検出できた」 reads as a report that both tests actually detected smaller effects. The English describes detection capability, not an observed result.  
  Proposed fix: どちらの検定にも、その大きさをはるかに下回る効果を検出できるだけの感度があったからです。
- **F53** (major, segment 171): 「確認半：偶数の期間」 is an opaque label for the half of the data used for confirmation.  
  Proposed fix: 確認用に分けた半分：偶数番号の期間
- **F54** (critical, segment 173): 「同じ値も報告」 says the numerical values are identical, although the two pairs differ. The English means the same statistic was calculated separately from the confirmation half’s spread.  
  Proposed fix: 凍結した分析では、確認用に分けた半分のデータのばらつきからも、同じ検出能力の指標を算出して報告しています。その値は H1 が 3.4%（対数で 0.033）、H2 が 80 秒です。
- **F55** (critical, segment 175): 「系列相関」 is narrower than “serial dependence.” The limitation is not restricted to correlation.  
  Proposed fix: 期間どうしの系列依存性はモデル化していません。
- **F56** (critical, segment 176): 「対数比」 can be read as a ratio of logarithms. 「時間の割合」 can mean a share of total time rather than a relative change in duration.  
  Proposed fix: <b>単位：</b>H1 は所要時間の比の対数です（このページでは所要時間の増減率に換算しており、上限 0.0386 は 3.94% に相当します）。
- **F57** (critical, segment 178): 「覆した」 requires later evidence to overturn a finding. The English also allows a status change when later evidence contradicts it without conclusively overturning it.  
  Proposed fix: ステータスが変わるのは、後から得られた証拠が知見を再現するか、その適用範囲を限定するか、または知見と矛盾するときだけです。この報告が書き換えられることはありません。
- **F58** (critical, segment 182): 「組織的な協調」 suggests organized rather than systematic coordination, and 「見られません」 recasts the stated interpretation as non-observation. 「単発の効果」 narrows isolated effects to one-time effects.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">I1</a> · 解釈 · <b>未解決</b></span><br>難易度調整をめぐる、経済的に意味のある系統的な協調はありません。個々のプールの行動が互いに打ち消し合い、より小さな効果や個別の事例に限られる効果が隠れているかどうかは未解決です。
- **F59** (critical, segment 184): After 「次の期間」, 「その期間」 can refer to the new period rather than the completed one. 「真の時刻より遅く書かれた」 can refer to when the timestamp was written, not the time value it records.  
  Proposed fix: Use 「難易度は、次の期間の最初のブロックで、直前の期間の最初と最後のブロックの間の時間に基づいてリセットされます。」 and 「実際の時刻より後の時刻がタイムスタンプに記録されると、この指標は上がります。」 Replace 「高さ」 with the glossary term 「ブロック高」.
- **F60** (major, segment 186): 「提起され」 says the question was raised on that date, but omits the audit-trail point that it was formally filed.  
  Proposed fix: この研究課題は 2026年12月14日に提出され、優先して進められました。
- **F61** (major, segment 195): The standalone header 「半」 does not identify the exploration or confirmation subset.  
  Proposed fix: データ区分
- **F62** (major, segment 221): The standalone header 「半」 does not identify the exploration or confirmation subset.  
  Proposed fix: データ区分
- **F63** (critical, segment 237): 「探索半は二つ目の検定ではありません」 can mean that the exploration half is not H2, particularly after the reference to two tests. The caveat is that neither result from the exploration half counts as a second test.  
  Proposed fix: 探索用に分けた半分のデータで得た結果は、どちらの検定についても、二度目の検定結果としては扱いません。
- **F64** (critical, segment 238): 「高さの範囲」 fails to name the block-height reference for the era boundaries. 「5.1% 遅れ」 does not say that 5.1% is the increase in duration relative to the preceding trend, rather than a delay against a schedule.  
  Proposed fix: 2018〜2021年（ブロック 500,000〜699,999。時代区分はブロック高 225,000、500,000、700,000 を境とします）では、検定に使った半分のデータで、最終日分のブロックの生成にかかった時間が、それ以前の窓から求めた傾向を平均で 5.1% 上回りました（49 期間）。
- **F65** (critical, segment 239): 「最終日の残りより 0.6% 速く出ており、これを……比べています」 assigns 0.6% to the direct within-day comparison. The English reports it against the same measure taken mid-period.  
  Proposed fix: 最後の 12 ブロックが最終日の残りに比べてどれだけ速く出たかを測り、期間の中ほどで求めた同じ指標と比較すると、最終日の最後の 12 ブロックは 0.6% 速く出ていました（範囲は −5.7% から +4.8%、記述的な結果です）。
- **F66** (critical, segment 240): 「隣り合う二つのタイムスタンプ」 suggests two timestamps adjacent to each other. The English refers to the two timestamps flanking the final block.  
  Proposed fix: 最後のブロックの直前または直後のブロックのタイムスタンプに誤差がある場合
- **F67** (critical, segment 243): 「分析が読む高さと時刻の列のすべて」 does not clearly disclose that the analysis reads only those two columns from the wider table.  
  Proposed fix: 公開するのは、その表のブロック高と時刻の列です。分析が読み込むのはこの二列だけで、この二列を使って再実行すると、どちらの半分でも同じ結果が得られます。
- **F68** (major, segment 245): 「採掘の開始を遅らせるマイナー（『マイニングギャップ』）」 attaches the term “mining gaps” to the miners themselves. The BIP 54 link also replaces the proper name 「Consensus Cleanup」 with a transliteration.  
  Proposed fix: Use 「マイナーが採掘の開始を遅らせる行動（『マイニングギャップ』）をモデル化し」 and retain the proper name as 「<a href="https://bips.dev/54">Consensus Cleanup の提案（BIP 54）</a>」.
- **F69** (critical, segment 262): 「実行出力と正確に一致」 says the rebuilt tables and charts matched the run output itself. The English says they were rebuilt exactly using that output as the source.  
  Proposed fix: 完了（2026年12月15日）：実行出力を使って、すべての表と図を完全に再現

## Could not verify

- The rendered charts and full tables were not supplied, so I could not verify the placement of translated labels or cells absent from the segment list.
- The linked files, archived copies, and timestamp proof were not supplied for independent inspection.
