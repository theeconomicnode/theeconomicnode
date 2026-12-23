# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `68c1fc6d76199da3cbfa57ac713f29b0bd70445a7a2a305dabf88f9320909ffd`; 54865 tokens in, 18225 out; about $0.29.

## Verdict

Only after the fixes below. The translation needs corrections to the scope of the data, the distinction between amounts and shares, and the strength of several findings and limitations. Some chart and summary text also needs to identify the comparison clearly when read on its own.

## Findings

- **F1** (major, segment 2): In the standalone description, 「データを開く前に凍結した予測を検定」 makes a plain point about when the predictions were fixed sound like unexplained technical procedure.  
  Proposed fix: データを見る前に予測を固定し、2010 年以降のビットコインの全ブロックを対象に検証しました。
- **F2** (major, segment 5): 「人々が数える単位」 can mean a unit for counting objects. The economic question is how a new form of money becomes the unit people use to reckon amounts.  
  Proposed fix: 切りのいい金額は、新しい貨幣がどのようにして人々が金額を考える際の基準となる単位になるのかという、経済学の古くからの問いについての手がかりの一つであって、証明ではありません。
- **F3** (major, segment 8): 「小口のコイン（100 ドル未満）」 gives the threshold but does not explain at first use that a coin is a separate piece of bitcoin, not a whole bitcoin or another currency. This finding is also reused on its own. The glossary specifies 「少額のコイン」.  
  Proposed fix: <b>2025 年には、ビットコインの少額のコイン（一つひとつが別に記録されたビットコインのまとまりで、ここでは 100 ドル未満のもの）は、ドルで表すと整数の金額になることが多く、ビットコインで表しても同じくらいの頻度で切りのいい金額になっていました。</b>
- **F4** (major, segment 11): 「これは粗いビットコインの刻みを上回りました」 reads as if the dollar amounts exceeded a bitcoin step in size. The comparison is between how often amounts meet each criterion.  
  Proposed fix: 2025 年のビットコインの少額のコイン（100 ドル未満）では、ドルで切りのいい金額がよく見られました。ビットコインで大きめの単位の整数倍に当たるものよりも多く見られましたが、より小さな単位の整数倍に当たるものは、ドルで切りのいい金額と同じくらいありました。
- **F5** (critical, segment 12): In 「細かいビットコインの刻みは、それに劣りませんでした」, 「それ」 can refer to the immediately preceding coarse bitcoin result. The finding is that the finer bitcoin result did not trail the dollar result.  
  Proposed fix: 昨年、ビットコインの少額のコインでは、ドルで切りのいい金額は、ビットコインで大きめの単位の整数倍に当たる金額の約二倍の頻度で見られました。より小さなビットコインの単位の整数倍に当たる金額の割合は、ドルで切りのいい金額の割合を下回りませんでした。
- **F6** (critical, segment 13): 「一ドル分の刻みで切りのいいビットコインは、小口の金額の 5.6%」 makes 5.6% sound like a share of bitcoin by value. It is the share of small recorded amounts that meet the finer bitcoin criterion.  
  Proposed fix: 2025 年には、十ドル相当のビットコインの単位の整数倍に当たる金額より、ドルで切りのいい金額のほうが多く見られました。一ドル相当のビットコインの単位の整数倍に当たる金額は、小口の金額の 5.6% を占め、その割合はドルで切りのいい金額の割合を下回りませんでした。
- **F7** (major, segment 14): 「粗いビットコインの刻みのもの」「細かい刻みのもの」 does not clearly say what was counted in this reusable summary, and the latter phrase leaves the currency implicit.  
  Proposed fix: ビットコインの大口のコインでは逆の結果でした。2025 年のビットコインの少額のコイン（100 ドル未満）では、ドルで切りのいい金額は、ビットコインで大きめの単位の整数倍に当たる金額より多く見られましたが、より小さなビットコインの単位の整数倍に当たる金額より多くはありませんでした。
- **F8** (critical, segment 15): 「同じ水準でした」 does not say what the fine-step result matched. It can be read as matching the coarse bitcoin result rather than the dollar result.  
  Proposed fix: 手がかりであって、証明ではありません。2025 年のビットコインの少額のコイン（100 ドル未満）では、ドルで切りのいい金額は、ビットコインで大きめの単位の整数倍に当たる金額より多く見られました。より小さなビットコインの単位の整数倍に当たる金額は、ドルで切りのいい金額と同じくらいの頻度で見られました。
- **F9** (major, segment 20): 「人々が数える単位」 obscures the economic question by leaving it unclear that people are reckoning monetary amounts, not counting objects.  
  Proposed fix: ビットコインに限らず考えると、問いは、新しい貨幣がどのようにして人々が金額を考える際の基準となる単位になるのか、ということです。
- **F10** (critical, segment 21): 「これは、どの店の請求額でもありません」 categorically rules out the recorded amounts being shop charges. The English says the study does not observe what shops charge. 「誰もビットコインで数えていない」 can also be read as no one counting bitcoins, instead of no one using bitcoin as the unit for amounts.  
  Proposed fix: 「誰もビットコインを金額の基準にしていない」と聞いても、金額の切りのよさだけでは、その点も確定できません。／ここで示しているのは、店が実際にいくら請求するかではありません。
- **F11** (critical, segment 22): 「金額は 21.5% から 6.7% に低下」 attaches the percentages to the amounts rather than to their share of all small amounts.  
  Proposed fix: 小口の金額のうち、ビットコインで切りのいいものの割合は 21.5% から 6.7% に低下しました
- **F12** (major, segment 23): The standalone chart text leaves 「細かいビットコインの刻みに当たる」 unexplained and uses 「小口のコイン」 without identifying them as bitcoin coins.  
  Proposed fix: ビットコインの少額のコインのうち、約 1 ドル分に当たるビットコインの単位の整数倍だったものの割合。年ごとの割合と、初期・最近それぞれの年平均を示します。
- **F13** (critical, segment 24): In the alt text, 「額は…37% から…2.5% に低下」 and the corresponding statements about the other lines describe amounts rather than shares. 「0.0001 の線」 also loses its bitcoin unit when read on its own.  
  Proposed fix: 小口の金額の割合を示す折れ線グラフ（対数目盛）です。0.00001 ビットコインの整数倍に当たる金額の割合は、2014 年の 37% から 2026 年の 2.5% に低下しました。0.0001 ビットコインの整数倍に当たる金額の割合は 31% から 0.9% に低下しました。ドルで切りのいい金額の割合は 1.7% から 5.1% の範囲にとどまり、はっきりした傾向はありません。ドルの線は 2021–22 年に 0.0001 ビットコインの線を上回り、2023–24 年には下回り、2025 年と 2026 年には再び上回りました。
- **F14** (critical, segment 25): 「約 10 ドル分に当たるビットコインの切りのいい金額」 and 「約 1 ドル分に当たるもの」 make the lines sound like counts of amounts worth about $10 or $1. Those dollar values describe the bitcoin steps, not the amounts counted.  
  Proposed fix: <b>グラフの見方：</b>オレンジの実線は、約 10 ドル分に当たるビットコインの単位の整数倍だった金額の割合を示し、破線は、約 1 ドル分に当たる単位で同じ割合を示します。どちらも最後は最初よりはるかに低くなっています。2025 年には、ドルで切りのいい金額の割合を示す青い線（3.9%）は、オレンジの実線（2.0%）より上、破線（5.6%）より下にあります。21.5% と 6.7% は、破線の年ごとの割合の平均です。2026 年は年の途中までです。
- **F15** (major, segment 27): 「主要実行」 is an opaque calque in a standalone source note. It does not clearly identify the main analysis run.  
  Proposed fix: 出典：The Economic Node、2026年12月10日に実施した主分析。
- **F16** (major, segment 29): 「粗い検定」 sounds like a rough or imprecise test, rather than a test using a larger step. The first use of 「出力」 also lacks the glossary form 「出力（アウトプット）」.  
  Proposed fix: 大きい刻みを使う検定、つまり 0.0001 ビットコインの整数倍を基準にした検定では、少額の<dfn>出力（アウトプット）</dfn>（トランザクションが生み出すコイン）でドルが上回ります。小さい刻みを使う検定、つまり 0.00001 ビットコインの整数倍を基準にした検定では、ビットコインが上回ります。
- **F17** (major, segment 30): 「ビットコインで切りのいい金額が減った」 can mean the bitcoin amounts themselves got smaller, while 「粗い検定の割合」 leaves the numerator unclear. The arithmetic is driven by a declining share of amounts that meet the coarser bitcoin criterion.  
  Proposed fix: 長期的に見ると、差の変化の大半は、ビットコインで切りのいい金額の割合が低下したことによる算術的なものです。2015–19 年と 2022–26 年の年ごとの割合の平均を比べると、大きい刻みを使うビットコインの基準を満たす割合は約 13 パーセントポイント低下し、ドルで切りのいい金額の割合の上昇は 1 パーセントポイント未満でした。
- **F18** (major, segment 31): 「十ドル分のビットコインの刻みで切りがよい」 does not clearly tell a standalone chart reader that ten dollars is the value of the bitcoin step, not the size of the large amounts being counted.  
  Proposed fix: 大口の金額のうち、十ドル相当のビットコインの単位の整数倍だったものは 10.9%、ドルで切りがよかったものは 0.4% でした
- **F19** (critical, segment 32): 「一ドル分の刻みでは大口の金額で 12.2%」 leaves 12.2% open to being read as a result for one-dollar USD increments. It refers to the finer bitcoin step, whose value is expressed in dollars.  
  Proposed fix: 2025 年にドルまたはビットコインで切りがよかった金額の割合（金額の規模別）。大口では、一ドル相当のビットコインの単位の整数倍だったものが 12.2% でした。
- **F20** (critical, segment 33): 「0.0001 ビットコインで切りがよい、約 10 ドル分」 can be read as the orange bar counting amounts of about $10. Both orange bars represent shares meeting exact-multiple criteria.  
  Proposed fix: 各規模区分で、青（ドルで切りのいい金額の割合）とオレンジ（0.0001 ビットコインの整数倍に当たる金額の割合。この単位は約 10 ドル分で、薄い色の棒の単位は 0.00001 ビットコイン）を比べます。
- **F21** (major, segment 35): 「主要実行」 does not clearly name the main analysis in the source note, and 「その日の終値」 has no clear antecedent when the note is read on its own.  
  Proposed fix: 出典：The Economic Node、主分析。2025 暦年のシンプルなトランザクションの出力 154.5 百万件を、各出力が記録された日の終値で評価しました。
- **F22** (critical, segment 38): 「ビットコインが…動く」 can mean bitcoin is transferred, and 「金額が数えられない」 can mean the amounts are excluded from the analysis. The stated mechanism is that intraday price movement can prevent an amount from being counted as round in dollars.  
  Proposed fix: ビットコインの価格が一日のうちに大きく動くと、50 ドルの金額がドルで切りのいい金額として数えられないことがあります。
- **F23** (critical, segment 40): 「50 ドルの 1% 以内にある金額」 can mean an amount no larger than 1% of $50. The threshold is the distance from $50, on either side.  
  Proposed fix: その日の終値で換算した金額が、50 ドルを基準に上下 1% 以内にあれば、ドルで切りのいい金額として数えます。
- **F24** (critical, segment 44): 「ビットコインの切りのよさは低くなる」 describes a change in how round the amounts are. The hypothetical effect is a lower share of on-chain amounts meeting the bitcoin criterion.  
  Proposed fix: ビットコインの小さな単位を金額の基準にしている人が、手数料の上昇に伴って小口の支払いをそちらに移した可能性があります。もしそうなら、オンチェーンでビットコインで切りのいい金額の割合は低くなることになります。
- **F25** (major, segment 52): On its own, 「計算単位」 can be read as a unit for performing calculations, without the monetary sense of ‘unit of account’ that the question depends on.  
  Proposed fix: ビットコインは、価格や金額を表す基準となる単位（計算単位）として使われていますか？
- **F26** (critical, segment 55): 「切りのいいドル額…の 1% 以内にある出力」 leaves the distance around the target unclear. The wording also makes the chance adjustment sound like part of deciding whether a particular output qualifies, rather than an adjustment to the count.  
  Proposed fix: 出力の金額をその日の終値でドルに換算し、切りのいいドル額（1、2、2.5、5 のいずれかに 10ⁿ を掛けたドル額）を基準に上下 1% 以内に入る出力を数えます。その件数から、偶然そこに入ると見込まれる件数を差し引きます。
- **F27** (major, segment 61): 「どちらの方向の価格付け」 leaves the two alternatives unclear and can be read as a direction of price change. The limitation is about evidence for pricing in either currency.  
  Proposed fix: そのため、この結果を、ドル建てであれビットコイン建てであれ、価格付けの証拠とはみなしません。
- **F28** (critical, segment 79): 「価格のある日の、OP_RETURN とコインベースの出力を除く」 can restrict the exclusions to priced days instead of restricting the entire population to priced days. 「米ドル額の ±1% 以内にあり、…基準値を差し引いたもの」 also leaves it unclear that the chance subtraction is applied to the share, not to individual amounts. First-use glosses for sats and coinbase are missing.  
  Proposed fix: ブロック 0 から 979,414 までのすべてを調べ、価格データのある日に記録された 1,000 sats 以上の出力を、ドルで切りがいいか、ビットコインで切りがいいかで分類します。1 sat はビットコインの一億分の一です。OP_RETURN の出力と、コインベース（各ブロックで採掘報酬を割り当てる特別なトランザクション）の出力は除きます。ドルで切りがいい金額の割合は、日次終値で換算した金額が、1、2、2.5、5 のいずれかに 10ⁿ を掛けた米ドル額の ±1% 以内に入る出力の割合から、3–5% 離れた帯に基づく偶然の一致の推定分を差し引いたものです。
- **F29** (major, segment 83): 「年ごとの割合は…件数である」 equates the yearly shares with counts. The reason there is no sampling interval is that the shares use counts covering the entire eligible population.  
  Proposed fix: 年ごとの割合は対象となるすべての出力を数えて求めたもので、標本抽出に基づく区間は付きません。区間があるのは平穏日の比較だけです。
- **F30** (critical, segment 87): 「特定されたスパムではありません」 does not clearly distinguish excluding a calendar window from identifying and excluding spam outputs. 「ビットコインで切りがよくなっています」 also suggests a change over time, whereas the result for large outputs compares bitcoin with dollars.  
  Proposed fix: 2015年7月〜9月を除外しても（暦で期間を区切ったもので、スパムの出力を特定して除いたわけではありません）、比較を 2016 年から始めても、この低下は見られました。／大口出力では、ドルで切りのいい金額より、ビットコインで切りのいい金額のほうがはるかに多く見られました。
- **F31** (critical, segment 90): 「統合を除くすべての形状でも」 can say that each transaction shape gave the same result. The second analysis pooled the shapes other than consolidations. 「修正そのものの検定」 also obscures that the implemented check was not the test specified in the amendment.  
  Proposed fix: これらは、以下に示すとおり修正の記載と異なります。そのため、得られたのは A2 を異なる条件で実装した結果であり、修正に記載されたとおりの検定結果ではありません。主たる集計対象（シンプルなトランザクション）でも、統合を除くすべての形状をまとめた集計でも、ドルが継続して上回り始めた年は同じ 2025 年でした。
- **F32** (critical, segment 96): 「この低下は変わりません」 says the decline is unchanged. The English says the decline still appears, not that its magnitude stays the same. The parenthetical also needs to distinguish calendar exclusion from identification of spam.  
  Proposed fix: 2015年7月〜9月を除外しても（暦で期間を区切ったもので、スパムの出力を特定して除いたわけではありません）、比較を 2016 年から始めても、低下は見られます。
- **F33** (critical, segment 98): 「すべての日でも平穏日でも」 can be read as a lead on every individual day. The inference compares annual results from two sets of days: all days pooled and calm days only.  
  Proposed fix: 観察期間内では、全日を対象に集計しても、平穏日に限って集計しても、ドルが継続して上回り始めたのは 2025 年でした（私たちが実装した年の判定ルール）。
- **F34** (major, segment 101): 「企業の資金管理」 adds a restriction to companies. ‘Treasury movements’ does not identify the type of organization moving the funds.  
  Proposed fix: カストディ、取引所、組織の資金管理に伴う移動は、大口出力でビットコインで切りのいい金額が見られる理由の候補で、ほかにもあり得ます。
- **F35** (critical, segment 104): 「ライトニングやカストディ型口座の内部での支払い」 blurs payments over Lightning and payments inside custodial accounts. 「オンチェーンでのビットコインの切りのよさは低くなる」 describes a change in roundness rather than the hypothesized decline in the share.  
  Proposed fix: <b>ライトニングと取引所の口座では、見えない部分が残ります。</b>ライトニング経由の支払いも、資産を預かるサービスの口座内での支払いも、チェーン上では一件ずつ見えません。見えるのは、資金を供給したり決済を清算したりするトランザクションだけです。sats を金額の基準にしている人が、手数料の上昇に伴って小口の支払いをそちらに移した可能性があります。もしそうなら、オンチェーンでビットコインで切りのいい金額の割合は低くなることになります。これは仮説であり、知見ではありません。ここで扱うのは、<i>オンチェーン</i>の小口出力だけです。
- **F36** (critical, segment 108): 「2022 年の水準を超える出力」 can mean individual outputs whose value exceeds a threshold. The assumption concerns the excess number of outputs over the 2022 count. 「低下は変わりません」 incorrectly implies no change in the magnitude; 「影響の限界」 does not clearly convey a numerical bound.  
  Proposed fix: 2022 年の件数水準を超えた増加分の出力はすべて、ビットコインで切りがよくないと仮定しても、割合の低下は見られます。2015–19 年の 21.5% に対し、2022–26 年は 8.7% です。これは一つの仮定のもとでのチェックであり、トークンの実際の影響の上限や下限を示すものではありません（<a href="#evidence">方法と全結果</a>を参照）。
- **F37** (critical, segment 134): 「切りのいい額の 1% 以内」 does not clearly say the tolerance is measured around the target amount, and 「刻み以上」 includes amounts exactly equal to the step where the English says ‘above the grid’. At exactly one step, the amount is necessarily a multiple.  
  Proposed fix: ドルの検定は相対的です。切りのいいドル額を基準に上下 1% 以内を対象とし、基準となるドル額の下限は 0.50 ドルです。／刻みを超える金額では、ちょうど整数倍になるかどうかは金額の分布に左右され、規模だけでは決まりません。
- **F38** (critical, segment 137): 「1,000 sats の金額のドルに対するリード」 makes the 0.03-point difference sound as if it concerns amounts of exactly 1,000 sats. It concerns the share of amounts meeting the 1,000-sat multiple criterion.  
  Proposed fix: どの結果も逆転させませんが、2026 年には、1,000 sats の整数倍に当たる金額の割合と、ドルで切りのいい金額の割合との差が 0.03 パーセントポイントまで縮まります。この差を実質的な意味のある大きさとはみなしません。
- **F39** (major, segment 152): 「12月9日の意思決定ログ」 dates the log rather than clearly saying that the hash was recorded in the decision log on December 9.  
  Proposed fix: この値は12月9日に意思決定ログに記録し、実行ログにも記録しました。
- **F40** (major, segment 174): 「暦の期間であり、特定されたスパムではありません」 contrasts a period with spam itself, instead of explaining that the exclusion is by calendar dates and not by identifying spam outputs.  
  Proposed fix: 2015年7月〜9月を除いても（暦で期間を区切ったもので、スパムの出力を特定して除いたわけではありません）、2016 年から始めても、T5 は成り立ちます
- **F41** (critical, segment 182): 「10,000 sats の減少」 reads as a drop in a bitcoin amount rather than a decrease in the share meeting the 10,000-sat criterion. The distinction matters here because this decline is explicitly descriptive, not a frozen test.  
  Proposed fix: 10,000 sats の整数倍に当たる金額の割合の低下（2015–19 年の 16.24% に対し、2022–26 年は 2.99%）は、凍結した検定の対象ではなく、記述的な結果にとどまります。
- **F42** (major, segment 185): 「出力を一行ずつ見直し」 can be taken to mean that the reviewer inspected individual blockchain outputs rather than the analysis outputs. 「CoinJoin の出力はさらなる仮説」 makes the outputs themselves the hypothesis instead of their possible role in the pattern.  
  Proposed fix: 技術的な成果物のレビューでは、分析の出力結果を一行ずつ確認しました。その後、別の AI レッドチームが、プロトコル、コード、分析の出力結果に照らしてページの草稿を確認しました。／CoinJoin の出力が影響した可能性もありますが、それらがどの区分に入るかは分かっていません。
- **F43** (major, segment 188): 「小口のコイン」 does not identify bitcoin coins on its own, and 「粗いビットコインの刻みに当たる」 leaves the comparison unexplained for a chart reader.  
  Proposed fix: 年ごとに、ビットコインの少額のコイン 100 個当たり、ドルで切りのいいものは、十ドル相当のビットコインの単位の整数倍に当たるものより何個分多かったか
- **F44** (critical, segment 191): 「2025 年にすべての日でビットコインが上回りました」 says bitcoin led on every individual day. The 2025 result is for all days pooled. The quoted chart title also needs to match the corrected title in segment 22.  
  Proposed fix: 1,000 sats の整数倍を基準にすると、2025 年の全日をまとめた集計ではビットコインが上回りました（平穏日に限った比較は未検証です）。2018 年より前は、ビットコインがはるかに大きく上回っていました。記事のグラフ「小口の金額のうち、ビットコインで切りのいいものの割合は 21.5% から 6.7% に低下しました」を参照してください。
- **F45** (critical, segment 243): 「以後のすべての年でドルが上回り始める年」 can imply a future lead or a new crossover each year. 「観察した最後の年である 2026年12月8日」 treats a date as a year. 「公開します」 also recasts tables released with the study as a future release.  
  Proposed fix: 私たちのコードが実装した年の判定ルールでは（T1–T6 に全日を対象とする逆転年の判定手順はなく、このルールは私たちが定めました）、観察期間の終わりまで毎年ドルが上回った期間の起点は、平穏日に限った集計でも全日を対象にした集計でも 2025 年でした（修正の表の区分 C1）。「継続して」とは、最終観測日の2026年12月8日までの範囲を指し、それより後の年については何も述べていません。／平穏日と非常に穏やかな日の完全な表は、四つの値幅区分をすべて含め、この研究とともに公開しています。
- **F46** (critical, segment 244): 「2025 年以降の毎年でドルが最初に上回り」 can say that 2025 was the first year dollars ever led, or that dollars first overtook bitcoin in each later year. It is the start of the uninterrupted lead within the observed years. 「凍結した本文」 could also be read as the article rather than the frozen amendment.  
  Proposed fix: この選択は実行前にコミットして記録しましたが、凍結した修正文書には含まれていません。／統合を除くすべての形状をまとめると、観察期間の終わりまで毎年ドルが上回った期間の起点は、全日を対象にした集計でも、平穏日に限った集計でも、2025 年でした。同年の割合は、全日では 3.66% 対 2.34%、平穏日では 4.74% 対 2.30% で、構成フラグは立ちませんでした。
- **F47** (critical, segment 266): 「2025 年と 2026 年のこれまでの分」 does not clearly limit the partial-year qualifier to 2026. 「ビットコインで切りのいい金額が減った」 can also describe a decrease in the amounts themselves rather than in how often they occur.  
  Proposed fix: 2025 年と、2026 年の集計済み期間では／長期的な算術上の変化の大半は、ビットコインで切りのいい金額の割合が低下したことによるものです。
- **F48** (critical, segment 269): 「ビットコインで切りのいい金額は減りました」 can be read as a fall in the amounts or their count. The finding is about a share. 「年に 1.7% から 5.1%」 can also read as an annual rate of change rather than a range of yearly shares.  
  Proposed fix: <b>ビットコインで切りのいい金額の割合は低下しました。</b>ビットコインのネットワークに記録された小口の金額のうち、1,000 sats の整数倍に当たるものの割合は、2015–19 年の平均が 21.5%、2022–26 年の平均が 6.7% でした。1 sat はビットコインの一億分の一です。2022–26 年のドルで切りのいい金額の割合は、年ごとに 1.7% から 5.1% の範囲で推移し、平均では 2015–19 年よりやや高くなりました。
- **F49** (critical, segment 275): 「二つのチェックで両者を見分けられます」 turns the conditional ‘would tell these apart’ into a categorical statement of what the checks can do, although the second check has not yet been run.  
  Proposed fix: 次の二つのチェックを行えば、二つの要因を見分けられるでしょう。
- **F50** (critical, segment 277): 「平穏な日に 5.5%」 can be read as referring to the study's broader calm-day group. The chart and surrounding text identify 5.5% as the value for the calmest group, with an intraday price range under 2%.  
  Proposed fix: 小口の金額のうちドルで切りがよかったものは、ビットコインの値幅が 2% 未満の最も穏やかな日には 5.5%、最も変動の大きい日には 1.2% でした
- **F51** (major, segment 291): 「青はドルで切りがよい金額（偶然による分を差し引いた値）」 makes the plotted value sound like adjusted monetary amounts rather than a share adjusted for chance. 「下の表の約 3% のルール」 does not identify the price-range cutoff when the caption is read separately.  
  Proposed fix: 青はドルで切りのいい金額の割合（偶然による分を差し引いた値）、オレンジは 10,000 sats の整数倍に当たる金額の割合です。／下の表と同じく一日の値幅がおよそ 3% 以内の日に限ると、2025 年のドルで切りのいい金額の割合は 5.0% でした。
- **F52** (critical, segment 296): As in segment 22, 「金額は 21.5% から 6.7% に低下」 attributes the drop to the amounts themselves instead of their share.  
  Proposed fix: <b>小口の金額のうち、ビットコインで切りのいいものの割合は 21.5% から 6.7% に低下しました</b>
- **F53** (critical, segment 297): 「切りのいいドル額の 1% 以内」 can refer to amounts within 1% of zero relative to the target. The chart counts amounts within a band centered on each round-dollar target, then subtracts the expected chance count.  
  Proposed fix: 青い線は、その日の価格でドルに換算したとき、切りのいいドル額を基準に上下 1% 以内に入る出力を数え、偶然そこに入ると見込まれる件数を差し引いたものです。
- **F54** (major, segment 298): As in segment 31, 「十ドル分のビットコインの刻みで切りがよい」 does not clearly distinguish the value of the bitcoin step from the value of the amounts counted.  
  Proposed fix: <b>大口の金額のうち、十ドル相当のビットコインの単位の整数倍だったものは 10.9%、ドルで切りがよかったものは 0.4% でした</b>
- **F55** (critical, segment 304): 「これは、どの店の請求額でもありません」 rules out the values being shop charges. The limitation is that the study cannot observe what shops actually charge, not that it can rule out a price as a source of an amount.  
  Proposed fix: 私たちが示せるのは、チェーン上で金額がどう記録されているかです。店が実際にいくら請求するかを示しているわけではありません。
- **F56** (critical, segment 305): 「十年間でまれになりました」 says both measures show that the amounts became rare in absolute terms. ‘Have become rarer’ states only that they became less frequent.  
  Proposed fix: 二つの指標のどちらで見ても、オンチェーンの小口の金額のうち、ビットコインで切りのいいものの割合は、十年間で低下しました。
- **F57** (critical, segment 308): 「ビットコインで切りのいい金額が減った」 can mean that the amounts got smaller, and 「ビットコインで切りがよくなっています」 implies a time trend for large outputs. The first finding concerns a fall in a share, and the second is a comparison with dollars.  
  Proposed fix: 十年間で見ると、差の算術的な変化の大半は、ビットコインで切りのいい金額の割合が低下したことによるものです。／大口出力では、ドルで切りのいい金額よりビットコインで切りのいい金額のほうがはるかに多く見られましたが、その差を測定方法自体がどの程度説明するのかは、まだ分かっていません。
- **F58** (major, segment 343): 「二回目のスキャンでの検定」 can put the tests inside the scan. The tests were run on the results of the second scan.  
  Proposed fix: 二回目のスキャン結果に対する検定

## Could not verify

- Segment 57: The English ‘That ordering’ could refer to which result is given headline prominence or to the ordering of the measured shares. The supplied sentence does not settle the reference.
- Segment 260: The translation follows ‘Pooling all shapes,’ but segments 244 and 259 describe a pool that excludes consolidations. The text alone does not establish whether segment 260 uses a different pool or uses ‘all shapes’ as shorthand.
- Segment 66: The English linked title is preserved, but the target page’s approved Japanese title was not supplied for comparison with the bracketed translation.
