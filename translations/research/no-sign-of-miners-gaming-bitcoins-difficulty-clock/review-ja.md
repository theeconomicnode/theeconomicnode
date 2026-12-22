# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4a37e462e0de2b50b70166c30eda41c7cc6aa6dcae1611e529f32c82b53b053e`; 43481 tokens in, 15095 out; about $0.12.

## Verdict

Only after the fixes below. Several passages blur the distinction between how quickly blocks were produced and what times were written on them. Other passages change the strength or scope of a finding, a statistical limitation, or a claim about what was independently verified.

## Findings

- **F1** (major, segment 1): 「速度を落とす」 does not say what slows down, and 「実際には？」 leaves the standalone title's question implicit.  
  Proposed fix: ビットコインのマイナーは、協調してブロックの生成ペースを落とすことが可能でした。実際にそうしたのでしょうか？
- **F2** (major, segment 4): 「実際にそうなったでしょうか」 asks whether a slowdown happened, rather than whether the miners slowed production together. 「速度」 also leaves the thing being slowed unnamed.  
  Proposed fix: ビットコインのマイナーは、協調してブロックの生成ペースを落とすことが可能でした。実際にそうしたのでしょうか。
- **F3** (critical, segment 5): In 「意味を持つほど大きな減速も、記録された時刻への押し上げも見つかりませんでした」, the size qualifier can attach only to the slowdown, leaving a claim that no timestamp shift at all was found.  
  Proposed fix: ネットワーク全体の平均では、ブロック生成の減速も、記録時刻の遅い側へのずれも、意味を持つほどの大きさではありませんでした。
- **F4** (major, segment 6): 「直前の二週間にかかった時間」 can mean the time taken by two calendar weeks, which is fixed. The variable is how long the preceding period's blocks took to produce.  
  Proposed fix: 直前の約二週間分のブロックの生成にかかった時間に基づいて
- **F5** (critical, segment 7): 「引き延ばすことができます」 states the ability outright instead of keeping the hypothetical force of “could stretch.”  
  Proposed fix: 文末の「その時間を引き延ばすことができます」を「その時間を引き延ばせるかもしれません」に置き換えます。
- **F6** (major, segment 15): 「最終日は…1.6% 遅い」 does not identify what was slower when the bullet is read on its own. 「定めた基準」 also leaves out that 5% was set beforehand.  
  Proposed fix: ビットコインのブロック生成ペースは、二週間ごとの最終日には中ほどの日々に比べて平均でわずか 1.6% 遅いだけでした。これは意味を持つ大きさではありません。基準は事前に 5% と定めていました。
- **F7** (critical, segment 16): 「最後のブロックの時刻は 74 秒遅れていました」 can be read as a delay in the block itself. The 74 seconds refer to how much later than expected the time written on the block was.  
  Proposed fix: ブロックに書かれた時刻は、予想よりどれだけ後だったのでしょうか。各二週間の最後のブロックには、平均で予想より 74 秒後の時刻が書かれていました。意味のあるずれの基準としたのは 600 秒です。
- **F8** (major, segment 17): 「ある年のまとまりでは、最終日が遅く見えました」 can mean the last day of a group of years, not the recurring last day of the two-week periods in that group. The percentages are left without a clear measure.  
  Proposed fix: ある年代では、ビットコインの各二週間の最終日にブロック生成のペースが落ちたように見えました。データのうち検定に使った半分では 5.1%、もう半分では 0.8% 遅くなっていました。この年代だけを対象にした検定は行っていません。
- **F9** (major, segment 25): 「1.4% 遅く生成されました」 can describe blocks being produced late rather than the overall rate of block production being slower.  
  Proposed fix: ビットコインのブロック（トランザクションのまとまり）の生成ペースは、14 日間の最終日に通常より 1.4% 遅くなりました
- **F10** (major, segment 26): 「新しいブロックは遅くなった」 leaves the measure unclear, and 「235 件の平均、日ごと」 drops what the 235 observations are.  
  Proposed fix: ビットコインでは、二週間の終盤にブロックの生成ペースが落ちたのでしょうか。二週間の期間 235 件について、日ごとの平均を示します。
- **F11** (major, segment 27): 「ビットコインが…遅くなった」 does not identify block production as the measure in the standalone alt text. 「目安」 can also make the dashed line sound like a decision threshold for this chart rather than a scale reference only.  
  Proposed fix: 折れ線グラフです。14 日間の各日に一点ずつあり、各点は二週間の期間 235 件の平均です。ビットコインのブロック生成ペースは、日ごとの平均で通常より 1.4% を超えて遅くなることはなく、14 日目が最も遅くなりました。5% の破線は、値の大きさを読み取るためだけに示しています。
- **F12** (major, segment 33): 「ビットコインが…遅くなった」 leaves the measure unnamed in the standalone alt text, and 「目安」 does not clearly distinguish a scale reference from a decision threshold.  
  Proposed fix: 折れ線グラフです。14 日間の各日に一点ずつあり、各点は二週間の期間 235 件の平均です。ビットコインのブロック生成ペースは、日ごとの平均で通常より 1.4% を超えて遅くなることはなく、14 日目が最も遅くなりました。5% の破線は、値の大きさを読み取るためだけに示しています。
- **F13** (major, segment 39): 「十四日間すべてを通る直線」 can sound like a line that passes through all fourteen observations. The +1.4% is relative to a straight line fitted using all fourteen days.  
  Proposed fix: この点は、十四日間すべてのデータに当てはめた直線に対して +1.4% の位置にあります。
- **F14** (major, segment 48): 「最後のブロックの時刻は 32〜131 秒遅れていました」 can read as a range of delays for individual blocks or their actual arrival times. The chart shows differences in recorded times, averaged by group of years.  
  Proposed fix: ビットコインの二週間ごとの最終ブロックでは、記録時刻が予想より平均 32〜131 秒後でした（年代別）
- **F15** (critical, segment 72): 「近くの記録時刻を基準にしたもので、真の時刻ではありません」 contrasts the measure itself with true time rather than distinguishing the two possible comparison baselines. 「各列」 also suggests table columns rather than chart bars.  
  Proposed fix: <b>図の読み方：</b>どの棒も、基準としてあらかじめ定めた 600 秒の破線をはるかに下回っています。各棒は、データのうち検定に使った半分について、年代ごとに平均した値です。年代別の検定は行っていません。もう半分では異なる数値が得られました（2022〜26 年は −12 秒）。「予想より後」とは、周辺のブロックに記録された時刻を基準にしたずれであり、実際の時刻を基準にしたずれではありません。
- **F16** (critical, segment 81): 「数値は小さいままです」 states the consequence in the plain indicative. The English presents it as what would follow in either hypothetical case.  
  Proposed fix: どちらの場合も、ネットワーク全体の数値は小さいままということになります。
- **F17** (major, segment 85): 「最後のブロックに入る間隔と、そこから出る間隔」 does not clearly name the two intervals or their endpoints.  
  Proposed fix: 記録時刻のずれの検定では、直前のブロックから最後のブロックまでの間隔と、最後のブロックから次のブロックまでの間隔を比べました。
- **F18** (major, segment 95): 「時刻を変えているでしょうか」 frames the question as whether pools actively change their recorded times. The English asks whether timing differs across individual pools in ways the average may hide.  
  Proposed fix: 二週間ごとのリセットの前後で、個々のマイニングプールのブロック生成のタイミングや記録時刻に、ネットワーク全体の平均からは分からない違いがあるのでしょうか。
- **F19** (major, segment 99): 「自分のブロックを手放し」 suggests relinquishing blocks already obtained. The cost is forgoing the blocks the miner could find while operating.  
  Proposed fix: 電源を切るマイナーは、停止中に自分でブロックを見つける機会を失い、利益の大半はほかのすべてのマイナーに及びます。
- **F20** (major, segment 127): 「同じ値も報告」 says the same numerical value was reported for the confirmation half. It is the same detection benchmark calculated from that half's own spread, yielding different values.  
  Proposed fix: 凍結した分析では、確認データ自体のばらつきから同じ方法で算出した目安も報告しています。H1 は 3.4%（対数で 0.033）、H2 は 80 秒です。
- **F21** (critical, segment 129): 「系列相関」 narrows the limitation to serial correlation. The English says serial dependence generally was not modeled.  
  Proposed fix: <b>推論：</b>ブートストラップでは各期間を独立した単位として再標本化しています。期間どうしの時系列的な依存関係はモデル化しておらず、それが区間に真の値が含まれる頻度にどの程度影響するかは分かっていません。どちらの判定も、期間が独立しているという仮定に依存しています。
- **F22** (major, segment 132): 「チェーン」 is unglossed at first use, and 「数えたデータの先まで及び」 does not clearly explain how statistical inference differs from counting observations.  
  Proposed fix: 観察はチェーン（ブロックが連なった公開記録）が示すものを数え、分類は事前に定めたルールで結果を区分し、推論は統計的なチェックに基づいて集計したデータそのものを超える結論を導き、解釈はそのパターンが何を意味するかを読み取ります。
- **F23** (major, segment 146): 「価格も、トランザクションも、プールのラベルもありません」 can mean the source contains none of these. The disclosure is that the analysis did not use them.  
  Proposed fix: 分析には、価格、トランザクション、プールのラベルのいずれも使用していません。
- **F24** (major, segment 149): 「両方の半分がバイト単位で同じに再現」 makes the two data halves sound like what is reproduced. The byte-for-byte claim concerns the corresponding outputs.  
  Proposed fix: 公開した表を使って凍結したスクリプトを実行すると、探索と確認のどちらも、元の出力とバイト単位で一致します。
- **F25** (major, segment 157): 「ブロック 980,194 に記録されました」 suggests the timestamp itself was stored in the block. The source says it was attested there.  
  Proposed fix: 約 35 分後、そのタイムスタンプはビットコインのブロック 980,194 で裏付けられました。
- **F26** (major, segment 158): 「記録から」「記録を確認するゲート」 turn a specific attestation and a check of that attestation into a generic record and a check of that record.  
  Proposed fix: <b>2026年12月15日、タイムスタンプの裏付けから二時間余り後：</b>偶数番号の期間で初めて実行を試みました。その前に、タイムスタンプの証明を検証するチェックを通しました。分析はメモリー上ですでに実行されていましたが、出力フォルダーがなかったため、出力ファイルを開く段階で停止しました。
- **F27** (critical, segment 162): In 「144 のブロック間隔（それぞれ約一日）からなる 14 の窓」, “about one day each” attaches to the individual block intervals. It refers to each of the 14 windows.  
  Proposed fix: 難易度調整の各期間について、144 のブロック間隔からなる窓を 14 個設けます。各窓は約一日分です。
- **F28** (critical, segment 207): 「凍結した別個の判定ではなかった」 does not clearly say that excluding zero was not a separate decision rule fixed in advance. 「既知の原因が確立された」 also obscures the distinction between observing a shift and identifying its cause.  
  Proposed fix: 区間がゼロを含まないことは、事前に凍結したルールでは独立の判定基準ではありませんでした。そのため、探索データでは見られなかった基準未満の小さなずれとして報告するにとどめ、時計が動かされたことや原因が分かったことを示すものとは扱いません。
- **F29** (major, segment 208): 「最終日の平均的な超過は 5.1% 遅い」 does not make clear what the percentage measures. 「プールした推定値」 can also be mistaken for a mining-pool estimate rather than one calculated across all tested periods.  
  Proposed fix: 「検定した半分の最終日の平均的な超過は 5.1% 遅い（49 期間）でした」を「データのうち検定に使った半分では、H1 の指標で見た最終日のブロック生成ペースが平均で 5.1% 遅くなっていました（49 期間）」に置き換えます。「プールした推定値」は「検定対象の全期間をまとめた推定値」、「プールした検定」は「検定対象の全期間をまとめた検定」とします。
- **F30** (major, segment 210): 「計算能力の境界での変化」「実際のブロック間隔の境界での変化」 make the boundary sound like a property of computing power or block spacing. The source means changes at the boundary between difficulty periods.  
  Proposed fix: 「計算能力の境界での変化」は「期間の切り替わりで計算能力が変わること」に、「実際のブロック間隔の境界での変化」は「期間の切り替わりで実際のブロック間隔が変わること」に置き換えます。
- **F31** (major, segment 212): 「記録から二時間余り後」 drops that the reference event was the attestation. 「コードは決定的」 reads as “the code is decisive,” not that it gives the same output for the same input.  
  Proposed fix: 「記録から二時間余り後」は「タイムスタンプの裏付けから二時間余り後」とします。最後の文は「コードは同じ入力に対して常に同じ出力を返すため、公開したブロック表で再実行すると出力が正確に再現されます。」とします。
- **F32** (major, segment 215): 「コイン」 is not glossed at first use. 「開始を遅らせるマイナー（『マイニングの空白』）」 puts the label on the miners rather than the gaps. 「数回の半減期」 can refer to periods of time rather than further reward-halving events.  
  Proposed fix: 初出を「コイン（ビットコインの個別の一片）」とします。「開始を遅らせるマイナー（『マイニングの空白』）をモデル化し」は「マイナーがマイニングの開始を遅らせることで生じる『マイニングの空白』をモデル化し」とします。「さらに数回の半減期を経たあとにだけ」は「ブロック報酬の半減がさらに数回起きたあとにだけ」とします。
- **F33** (critical, segment 220): 「長くなり」「増えます」 turns the two “would” consequences into plain statements after the hypothetical setup.  
  Proposed fix: その仮定では、期間が長引き、次の二週間は、同じ計算量あたりで見つかるブロックがわずかに増えることになります。
- **F34** (major, segment 221): 「自分のブロックを手放します」 implies giving up blocks already obtained, rather than missing the chance to find blocks while the machines are idle.  
  Proposed fix: 電源を切ったマイナーは、マシンを止めている間、自分でブロックを見つける機会を失います。
- **F35** (critical, segment 227): 「次の難易度は約 0.36% 下がります」 states the illustrative calculation in the indicative. Also, 「二つのブロックの間」 does not say that 600 seconds is the usual interval between consecutive blocks.  
  Proposed fix: 「次の難易度は約 0.36% 下がります」は「その仮定では、次の難易度は約 0.36% 下がることになります」とします。「二つのブロックの間の通常の時間」は「連続する二つのブロックの通常の間隔」とします。
- **F36** (major, segment 228): 「ビットコインの減速」 does not name what slowed down in the standalone chart title. The study measured the pace of block production, not the speed of Bitcoin generally.  
  Proposed fix: ビットコインのブロック生成の減速も、ブロックの記録時刻の遅れも、意味のある大きさにははるかに及びませんでした
- **F37** (critical, segment 246): 「各点は自分の棒とだけ比べてください」 directs the reader to compare the dot with a chart bar. Here “bar” means that measure's own threshold. 「タイムスタンプは秒」 also names the timestamp itself instead of its shift.  
  Proposed fix: 二つの検定は測り方が異なります（減速は対数、記録時刻のずれは秒）。各点は、それぞれの指標について定めた基準とのみ比べてください。
- **F38** (critical, segment 266): 「減速はない」 reads as a general rule about what happens before resets, rather than a finding for the periods studied.  
  Proposed fix: リセット前に意味のあるブロック生成の減速は見られませんでした
- **F39** (critical, segment 267): 「ブロックが…1.6% 遅く届きました」 presents the result as measured block arrival. The estimate is a slowdown relative to trend, calculated from recorded times and adjusted using the mid-period comparison.  
  Proposed fix: 記録時刻から求めた最終日のブロック生成ペースは、期間の中ほどで求めた同じ比較値を差し引いた結果、直前の日々の傾向より平均で 1.6% 遅いという推定でした（95% ブートストラップ区間 −0.7% から +3.9%）。
- **F40** (critical, segment 270): 「最後のブロックは予想より 74 秒遅く記録されていました」 says the block was recorded late rather than that it carried a later timestamp. 「凍結した別個の判定」 obscures the disclosure that excluding zero was not a separate rule fixed in advance.  
  Proposed fix: 各期間の最後のブロックには、平均で予想より 74 秒後の時刻が記されていました（凍結したルールに基づく 95% ブートストラップ区間は 18 から 132 秒）。区間にゼロは含まれませんが、ゼロを含まないことは事前に凍結したルールでは独立の判定基準ではなく、探索データでは同じパターンは見られませんでした（−48 秒、区間はゼロを含みます）。
- **F41** (major, segment 273): 「十四日間すべてを通る直線」 can sound like a line through every observed point. 「計算能力の増加を見込んだ」 says the fit assumes growth rather than allowing for it.  
  Proposed fix: かかった時間を、十四日間すべてのデータに当てはめた直線（期間中に計算能力が増えた場合も、その変化を考慮できるもの）と比べています。後出の「十四日間すべてを通る直線」も「十四日間すべてのデータに当てはめた直線」とします。
- **F42** (critical, segment 274): 「近くの記録時刻を基準にしたもので、真の時刻ではありません」 does not clearly say that true time is not the comparison baseline.  
  Proposed fix: ここでいう「遅い」とは、周辺のブロックに記録された時刻を基準にしたずれであり、実際の時刻を基準にしたずれではありません。
- **F43** (critical, segment 276): 「数値は小さいままです」 states a consequence in the plain indicative where the English says what would happen in either hypothetical case.  
  Proposed fix: どちらの場合も、ネットワーク全体の数値は小さいままということになります。
- **F44** (critical, segment 278): 「より大きな効果が見られないこと」 shifts the hypothesis from why a larger effect might be absent to why it was not observed. The English offers a possible explanation for the underlying effect, not for its lack of detection.  
  Proposed fix: より大きな効果が生じなかったとすれば、その理由の一つに集合行為問題が考えられます。
- **F45** (major, segment 281): 「共有の報酬を…与えています」 can suggest that the protocol directly awards a payment for slowing down. The English describes a shared benefit that would follow if miners slowed together, with the cost borne by those who actually did so.  
  Proposed fix: ビットコインの難易度の規則では、マイナーが協調して減速すればすべてのマイナーが恩恵を受けますが、その代価を負うのは実際に減速したマイナーです。
- **F46** (major, segment 305): 「すべての数値を再実行するコード」 makes the numbers themselves the thing being executed. The code reproduces the calculations.  
  Proposed fix: すべての数値を再計算するコード
- **F47** (major, segment 311): 「証明ファイルは…ブロック 980,194 に記録されています」 says the file was recorded in the block, not that the block attests the proof. 「確認半を実行」 also makes the data half itself sound executable.  
  Proposed fix: 確認データを使って分析を実行する前に、この証明はビットコインのブロック 980,194 で裏付けられています。
- **F48** (major, segment 318): 「ブロック 980,194 に記録」 renders attestation as direct recording, changing the description of the timestamp evidence.  
  Proposed fix: 完了（2026年12月14日、タイムスタンプはブロック 980,194 で裏付け済み）

## Could not verify

- I did not review the operational attack-replication wording in segment 226.
- The rendered charts and destination pages were not supplied. I could check the supplied labels, tags and link targets as text, but not chart rendering or heading matches on pages outside the supplied segments.
