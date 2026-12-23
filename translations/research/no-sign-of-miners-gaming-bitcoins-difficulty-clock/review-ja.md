# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8b5f90be73682b623b3b51bbaa00e9f7d549b2c62ce9f3477683c23d43a1c3d7`; 16510 tokens in, 9071 out; about $0.12.

Segments reviewed this round: [1, 81, 95, 127, 158, 162, 207, 208, 210, 215, 221, 227, 228, 246, 267, 270, 273, 274, 281] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Japanese title needs to name Bitcoin, and the methods and results need clearer wording for what the timing thresholds measure, what the tests rule out, and when the first run was attempted.

## Findings

- **F1** (major, segment 1): 「マイナーは」 drops “Bitcoin’s,” so the title no longer identifies its subject when read on its own.  
  Proposed fix: ビットコインのマイナーが協調してブロック生成を遅らせることは可能です。実際にそうしたのでしょうか？
- **F2** (major, segment 81): 「記録された時刻を後にずらし」 restricts the hypothetical to shifts toward later times. “Pushed recorded times” does not specify a direction in this example of what the network-wide average can hide.  
  Proposed fix: あるいは、いくつかのマイナーのグループが記録する時刻をずらし、大半のグループはそうしなかったとします。
- **F3** (critical, segment 158): 「タイムスタンプの裏付け」 recasts the attestation as evidence backing a timestamp. The attestation itself is both the event from which the two hours are counted and what the run gate checks.  
  Proposed fix: <b>2026年12月15日、証明を行ってから二時間余り後：</b>偶数番号の対象期間からなる半分のデータで、初めて実行を試みました。先に証明を確認し、その確認が通った場合にだけ実行を許可する仕組みを介して行いました。分析はメモリー上で実行済みでしたが、出力フォルダーがなかったため、出力ファイルを開く段階で停止しました。
- **F4** (major, segment 207): The bare label 「除外」 can read as exclusion of data or periods. “Ruled out” is a reading about an effect of the specified size, not about what was included in either half.  
  Proposed fix: どちらの半分でも、両方の検定で、所定の大きさの効果は除外できると読めます。探索に使った半分は、二度目の検定ではありません。
- **F5** (critical, segment 208): 「最終日のブロック生成ペースの減速は、調整後の平均で 5.1%」 leaves the comparison unstated. The 5.1% is the adjusted excess on H1 relative to the preceding trend, not a direct measure of how much block production slowed over the last day.  
  Proposed fix: 検定に使った半分のデータ（49 期間）では、H1 の指標で測った最終日のブロック生成ペースは、調整後の平均で、それ以前の日々の傾向より 5.1% 遅くなっていました。
- **F6** (major, segment 208): 「一つの時代はノイズが大きく」 can point to the one era just discussed. The limitation applies to estimates for individual eras generally.  
  Proposed fix: 時代ごとに見ると推定値のばらつきが大きく、確認結果となるのは、検定対象の全期間をまとめた検定です。
- **F7** (major, segment 215): 「ブロック報酬の半減」 can be read as halving total miner revenue per block, including fees. The halvings in this fee-dependent model refer to the newly issued portion of the block reward.  
  Proposed fix: 2026 年の条件ではマイニングの空白は生じず、ブロック報酬のうち新規発行分の半減がさらに数回起きた後にだけ生じるという結果を得ました。
- **F8** (critical, segment 227): 「600 秒先に押し上げられたタイムスタンプ」 does not clearly state which direction the 600-second threshold measures. “Forward” means that the timestamp shows a later time.  
  Proposed fix: 記録時刻については、タイムスタンプを平均で 600 秒後の時刻にずらすことを基準にしました。この 600 秒は、連続する二つのブロックの通常の間隔です。
- **F9** (critical, segment 246): 「特定した効果」 can mean an effect already detected or identified. The rule instead asks whether the interval rules out an effect of a specified size.  
  Proposed fix: ある大きさの効果について、線全体がその大きさを示す位置より左にあれば、その効果は除外できると判断します。
- **F10** (major, segment 270): 「ブロックは通常 600 秒間隔で届き」 describes blocks being received, which suggests network delivery rather than the spacing between blocks being produced.  
  Proposed fix: ブロックは通常 600 秒間隔で生成されます。74 秒は、あらかじめ意味を持つ最小のずれと定めた 600 秒の約八分の一（12.3%）にすぎません。
- **F11** (major, segment 274): 「年代別」 suggests calendar groupings, and 「ある時代の期間」 does not tell a reader what each bar groups. The eras are ranges of block heights, as defined in segment 208.  
  Proposed fix: <b>ブロック高で分けた区分ごとのタイムスタンプのずれと基準：</b>各棒は、検定に使った半分のデータについて、同じ区分に入る期間のタイムスタンプのずれを平均したものです。基準を示す破線は 600 秒で、どの区分もそれをはるかに下回っています。区分ごとの値は記述的なもので、各区分を個別には検定していません。先に探索した半分では、区分ごとの値は異なりました。ここでいう「後の時刻」は、実際の時刻ではなく、周辺のブロックに記録された時刻を基準にしています。
- **F12** (major, segment 281): 「平均のタイミング」「減速」「タイムスタンプの押し上げ」 do not clearly distinguish the two measurements in this standalone summary. After a sentence about miners slowing down, 「減速」 can be read as a direct measurement of miners’ activity rather than of block production.  
  Proposed fix: 検定した 235 期間のネットワーク全体の平均では、経済的に意味のある大きさのブロック生成の減速も、タイムスタンプが後の時刻にずれる現象も見られませんでした。

## Could not verify

- The excerpts do not establish whether loanwords such as 「チェーン」 are glossed at their first use on the page.
