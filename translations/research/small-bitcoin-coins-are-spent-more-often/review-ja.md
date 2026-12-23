# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7fafdca678326e587af22c76d2d7c0a5cc3505500d1d747f1b8985c14c97c264`; 23826 tokens in, 11392 out; about $0.16.

Segments reviewed this round: [2, 5, 6, 9, 12, 13, 14, 15, 21, 23, 24, 48, 52, 57, 64, 66, 69, 78, 79, 84, 89, 101, 105, 118, 120, 125, 126, 134, 137, 140, 141, 150, 182, 184, 188, 201, 204, 206, 213, 214, 234, 239, 241, 246, 247, 252, 253, 266, 267, 268, 270, 278, 286, 299, 300, 302, 306, 308, 310, 360] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The reviewed segments still contain material changes to the time period, the quantities being compared, and the scope of some explanations and limitations. Several chart texts also need clearer Japanese to stand on their own.

## Findings

- **F1** (major, segment 2): In this standalone description, 「使われました」 is not glossed, so it can be read as spending on purchases rather than recorded movement. 「同年齢」 also leaves a general reader to infer what the age of a coin means.  
  Proposed fix: 最近は、少額のコイン（ビットコインの一つ一つのまとまり）が、2013–16年の作られてから同じ年数がたったコインより頻繁に使われました（動かされたという意味で、必ずしも支払いではありません）。使われたビットコインの量は減りましたが、その減少をコインの年齢でどこまで説明できるかは確定していません。
- **F2** (critical, segment 6): 「止まってはいません」 makes a claim about the current state, whereas “did not stop” reports what happened in the period examined.  
  Proposed fix: すでに存在していたビットコインが使われるペースは落ちましたが、止まりませんでした。
- **F3** (major, segment 14): 「使われ方の減少」 reads as a decline in the ways bitcoin was used, not a decline in the spending measure. 「約半分はそうかもしれません」 then leaves unclear what the half refers to.  
  Proposed fix: ビットコインが使われる割合が下がったのは、単にコインが古くなったからでしょうか。その低下の約半分は、それで説明できるのかもしれません。これは手がかりであり、証明ではありません。
- **F4** (major, segment 21): 「かつてなく動かなくなっている」 can suggest that bitcoin has become immobile, rather than that less of it is moving. 「話の一部」「その大部分」 also obscure that the unresolved question is whether older coins explain most of the slowdown.  
  Proposed fix: ビットコインの動きがこれまでになく少ないと読んだら、コインが単に古くなっただけではないかと考えてみてください。すでに存在するビットコインについては、それで鈍化の一部を説明できますが、大半を説明できるかどうかは確定していません。保有者が何をしているかについては、何も分かりません。
- **F5** (major, segment 23): The standalone title 「二年たった少額のコイン」 neither identifies the coins as bitcoin nor says what the two years are measured from.  
  Proposed fix: 作られてから二年の少額のビットコインのコインは、2013–16年より最近のほうが頻繁に使われています
- **F6** (critical, segment 66): 「毎年使われた」 reads as spending measured separately in each year. “Per year” is the unit of the rate, not a requirement that the spending be measured over whole years.  
  Proposed fix: 既存のコインから使われたビットコインの年当たりの量を、それらのコインに含まれていたビットコインの量で割った値。
- **F7** (critical, segment 69): In 「より速く使われているからではなく、…に由来するのかもしれません」, the rejection of faster spending can be read as categorical, with only the alternative explanation hedged. The English presents the whole contrast as a possibility.  
  Proposed fix: 少額のコインの結果については、同じようなコインがより早く使われるようになったのではなく、どのような少額のコインが作られているかによって同じ結果が出た、という可能性があります。
- **F8** (critical, segment 84): 「その一年の後の数か月」 can mean the months after the first year ended. The English asks about a shift within the first year.  
  Proposed fix: コインが作られてからの最初の一年のうち、使われる時期は最初の数週間から、その年の後半の数か月へと移りましたか？
- **F9** (major, segment 89): 「ビットコインがどれだけ速く持ち主を替えるか」 makes bitcoin the agent that replaces its owners. The definition concerns the pace at which ownership passes between people.  
  Proposed fix: これは、ほかで見かける<dfn>流通速度</dfn>（ビットコインの所有が人から人へ移るペース）の数字と同じものですか？
- **F10** (critical, segment 101): The cited-title translation 「大きなビットコインのコインほど多く使われます」 adds a graded claim: the larger the coin, the more it is spent. The English title makes a comparison about large coins, not a claim that spending rises at every size.  
  Proposed fix: [ビットコインの高額のコインはより多く使われますが、その差は縮まりました]
- **F11** (critical, segment 105): The cited-title translation 「大きなビットコインのコインほど多く使われます」 again adds a graded relationship across coin sizes that the English title does not state.  
  Proposed fix: [ビットコインの高額のコインはより多く使われますが、その差は縮まりました]
- **F12** (major, segment 118): 「古くなっただけの予測 M」 can be read as predicting that the coins got older. M predicts spending velocity using the quarter’s age mix and unchanged reference hazards.  
  Proposed fix: 年齢構成だけが変わった場合の使用速度の予測値 M（当該四半期の年齢構成 × H）
- **F13** (major, segment 125): In the final sentence, 「前の出力」 can mean the output immediately preceding another output. The outstanding reconciliation concerns the previous outputs referenced by transaction inputs, as in the earlier sentence.  
  Proposed fix: 四半期の境界、入力が参照する以前の出力、スナップショット全体をノードレベルで突き合わせる作業はまだ完了していません。
- **F14** (major, segment 140): 「ビットコインのブロックチェーンの外で支払いを行う仕組み（セカンドレイヤー）」 equates any off-chain payment mechanism with a second layer. The English identifies payments on layers built on Bitcoin, with Lightning as an example.  
  Proposed fix: <b>対象外のもの。</b>1,000 sats未満のコインは対象外です。ライトニングネットワークなど、ビットコインの上に構築され、支払いをブロックチェーンの外で処理する仕組み（セカンドレイヤー）での支払いも、記録には現れません。
- **F15** (major, segment 182): 「その本文と出力」 uses the fixed term for transaction outputs where the English refers to the results produced by the preview run.  
  Proposed fix: 公開されたことはなく、プレビュー版の本文と最初の実行結果は資料に残しています。
- **F16** (critical, segment 188): 「最初の実行は公開したまま」 says only that a run remains public and can point to the first, unpublished proxy run. The disclosure is that the original published results are retained unchanged alongside the corrected totals.  
  Proposed fix: 元の実行結果は公開時のまま残し、修正後の合計をその横に公開しています。
- **F17** (critical, segment 239): 「使われるビットコインの量の低下」 specifies a decline in raw bitcoin volume. The percentages in this chart refer to the decline in the rate of spending from existing bitcoin, not to a decline in raw volume.  
  Proposed fix: コインが古くなったことで、既存のビットコインが使われる割合の低下の37%から60%を説明できるかもしれません
- **F18** (major, segment 266): The heading 「古いコイン」 does not identify the coins as bitcoin. 「高い割合で使われている」 can also be read as a larger share of the coins being spent, rather than a larger share of the bitcoin they contain.  
  Proposed fix: 古いコインに含まれるビットコインは、以前より高い割合で使われています
- **F19** (major, segment 267): 「古いコインは以前より高い割合で使われています」 can introduce a finding about the fraction of coins spent. The percentages that follow measure the share of bitcoin in those coins that was spent.  
  Proposed fix: 古いコインに含まれるビットコインは、以前より高い割合で使われています。
- **F20** (major, segment 268): In a standalone chart title, 「新しいビットコイン」 can be read as newly issued bitcoin. The comparison is with bitcoin in recently created coins, which can contain bitcoin that already existed.  
  Proposed fix: 何年も使われていなかったビットコインが使われた割合は以前より高くなりましたが、作られて間もないコインに含まれるビットコインほど高くはありません
- **F21** (critical, segment 270): 「一年に使われたビットコインの量の割合」 can mean each age group’s share of all spending. The chart instead shows how much of the bitcoin in each age group was spent in a year.  
  Proposed fix: 三つの期間を比べる折れ線グラフです。コインが使われずにいた期間ごとに、そのコインに含まれるビットコインのうち一年間に使われた割合を示します。目盛りは格子線を一つ上がるごとに十倍になります。四年から八年使われていなかったコインでは、その割合は2013–16年に年約2%、2022–25年に年22%でした。
- **F22** (critical, segment 278): The repeated alt text 「一年に使われたビットコインの量の割合」 leaves the denominator unclear and can be read as the age group’s share of all spending.  
  Proposed fix: 三つの期間を比べる折れ線グラフです。コインが使われずにいた期間ごとに、そのコインに含まれるビットコインのうち一年間に使われた割合を示します。目盛りは格子線を一つ上がるごとに十倍になります。四年から八年使われていなかったコインでは、その割合は2013–16年に年約2%、2022–25年に年22%でした。
- **F23** (major, segment 286): 「まれな使われ方と一般的な使われ方」 suggests rare and common ways of using bitcoin. The scale lets very low and high spending rates fit on the same chart.  
  Proposed fix: 目盛りは格子線を一つ上がるごとに十倍になります。これにより、使われた割合がごく低い場合も高い場合も、一つのグラフに収められます。
- **F24** (major, segment 299): The bold chart title repeats 「二年たった少額のコイン」 without identifying bitcoin or saying what the age is measured from.  
  Proposed fix: <b>作られてから二年の少額のビットコインのコインは、2013–16年より最近のほうが頻繁に使われています。</b>
- **F25** (critical, segment 300): 「古いコインだけで、低下の約半分を説明することになります」 leaves the condition implicit and can read as a conclusion about the actual cause. 「古いコインが生じさせていたはずの値」 also makes the coins themselves the cause rather than identifying the modeled change in the age mix.  
  Proposed fix: 各年齢での使用頻度が変わらず、年齢構成だけが変わったとすると、低下の約半分が説明されることになります（範囲は39%から96%）。オレンジの線は、実際に起きたことです。灰色の破線は一つ目の比較です。各年齢のコインが2013–16年と同じ頻度で使われていたと仮定し、年齢構成の変化だけを反映させた場合の値を示します。
- **F26** (critical, segment 302): 「その割合は証拠からは決まりません」 can point back to 「各年齢のコインから使われるビットコインの割合」, making the usage rate itself sound unresolved. The English says the evidence does not settle the relative contributions of the two explanations.  
  Proposed fix: 動くビットコインの量については、結果はコインが古くなったこととも、各年齢で使われる割合が下がったこととも整合的です。ただし、低下のどの程度をそれぞれで説明できるかは、この証拠からは確定していません。
- **F37@r1** (major, segment 198): The heading「少額のコインは以前より頻繁に使われている」does not identify the coins as pieces of bitcoin when read on its own.  
  Proposed fix: ビットコインでは、少額のコインが以前より頻繁に使われています

## Could not verify

- In segments 118 and 201, “the larger of the other sizes” could refer to the higher residual or to the larger coin-size class. The Japanese selects the higher residual; the supplied material does not independently verify that referent.
- In segment 253, “which barely differ” does not unambiguously say whether the small differences apply only to the minimum-size settings or more broadly to the runs. The Japanese selects the minimum-size settings.
- The supplied segments do not include the destination headings for the quoted chart and table titles in segments 234 and 182 or the linked measure in segment 360, so exact wording at those destinations could not be checked.
