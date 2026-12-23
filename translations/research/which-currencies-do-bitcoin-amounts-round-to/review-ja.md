# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `200055b24f0e956f59086bb36591ee7dfbedf70bb55d3fd5f3ab6f1cd24d36f1`; 18269 tokens in, 9395 out; about $0.13.

Segments reviewed this round: [2, 17, 93, 106, 112, 120, 141, 145, 152, 155, 156, 186, 211, 229, 265, 304, 305, 310, 312, 315, 364, 368, 370, 378, 393, 415] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve what was counted, how the currency comparisons were made, and what the results can say about how amounts were set. The chart alt text also needs to state the unit of the euro comparison explicitly.

## Findings

- **F1** (major, segment 2): The gloss 「公開記録の取引データ」 defines transactions as data about transactions. The description counts transactions themselves, not data items.  
  Proposed fix: 2020年から2026年までのビットコインのトランザクション（取引）約十億件を調べると、金額が切りのいい値に集まる傾向は主に米ドルで見られました。円、ポンド、人民元では、この傾向は検出されませんでした。
- **F2** (major, segment 106): In the linked study’s translated title, 「大きなコイン」 can suggest physically larger coins rather than coins containing more bitcoin. 「二〇一四〜二五年」 also replaces the year range that the glossary requires the translation to retain.  
  Proposed fix: Replace the bracketed translation with [2014–25年、ビットコインでは金額の大きいコインのほうがよく使われましたが、近年はその差が縮まりました].
- **F3** (critical, segment 120): 「幅の計算からは…ドル以外の通貨では…領域を除きます」 reads as excluding the dollar-round zones only when calculating widths. Outputs in those zones are also removed from the non-dollar numerator counts, but not from the denominator. In the formula, 「背景」 alone does not identify the background count.  
  Proposed fix: 近傍帯の期待件数 = 背景帯の件数 × 使用可能な幅の比。幅の計算では1,000 sats未満の領域を除きます。ドル以外の通貨では、切りのいいドルの金額から5%以内の出力は分子の集計から除き、その領域は幅の計算からも除きます（0.001 BTCの倍数に当たる出力も、その通貨の集計対象から除きます）。
- **F4** (major, segment 145): 「並べて再計算する」 does not make clear what the unperformed check was: recalculating with both band definitions and comparing the results.  
  Proposed fix: 両方の帯の定義で再計算して結果を比較するには、私たちのマシンに保管している出力ごとのヒストグラムが必要ですが、その再計算は行っていません。
- **F5** (critical, segment 155): 「10,000ドル未満の金額の1.9%から3.2%」 can be read as a percentage of the money involved. The denominator is the number of amounts under $10,000.  
  Proposed fix: ドルでは、どの年も上乗せ分が大きく、10,000ドル未満の金額の総件数に対して1.9%から3.2%でした。
- **F6** (major, segment 155): 「検定したセル」 suggests formal significance testing, which the English does not claim for this comparison. 「十六個すべてと…上回った」 also makes it sound as though the euro result exceeded the exchange rates themselves rather than the estimates calculated using them.  
  Proposed fix: 調べた区分のうち、十六の架空の為替レートそれぞれで得た推定値と、0.1パーセントポイントの下限の両方を上回ったのは、2023年から2026年の10,000ドル未満の金額をユーロに換算した場合だけで、上回った幅もわずかでした。
- **F7** (major, segment 211): 「検出の下限」 sounds like a measurement sensitivity limit. Here the floor is a minimum effect size used as a decision criterion.  
  Proposed fix: 検出なし（区間の上限は判定に用いる下限を上回る）
- **F8** (major, segment 229): 「検出の下限」 sounds like a measurement sensitivity limit. Here the floor is a minimum effect size used as a decision criterion.  
  Proposed fix: 検出なし（区間の上限は判定に用いる下限を上回る）
- **F9** (major, segment 265): 「検出の下限」 sounds like a measurement sensitivity limit. Here the floor is a minimum effect size used as a decision criterion.  
  Proposed fix: 検出なし（区間の上限は判定に用いる下限を上回る）
- **F10** (major, segment 304): 「シグネチャ」 can be read as a digital signature on a Bitcoin page. Here it means a round-amount pattern that meets the study’s rule.  
  Proposed fix: 同じ年の10,000ドル以上のユーロでは、比較用の架空の為替レートで得た値を上回りましたが、下限には届きませんでした。そのため、切りのいい金額が多く現れるパターンとは判定せず、裏づけとしても数えません。
- **F11** (major, segment 305): 「三つの検定はどちらでも合格します」 makes the tests themselves sound as though they passed a quality check. It was the results that met the tests’ criteria under both day selections.  
  Proposed fix: どちらの日の選び方でも、結果は三つの検定すべてで判定基準を満たしました。
- **F12** (major, segment 312): As standalone alt text, 「ユーロの上乗せ分は、同じ数え方で0.4件未満」 leaves readers to infer both that this means excess round euro amounts and that 0.4 is per 100 amounts, not a raw count.  
  Proposed fix: ユーロで切りのいい額に当てはまった件数の上乗せ分は、100件につき0.4件未満でした。ただし、2020〜2022年のユーロの推定値は信頼できません。
- **F13** (major, segment 315): As standalone alt text, 「ユーロの上乗せ分は、同じ数え方で0.4件未満」 leaves readers to infer both that this means excess round euro amounts and that 0.4 is per 100 amounts, not a raw count.  
  Proposed fix: ユーロで切りのいい額に当てはまった件数の上乗せ分は、100件につき0.4件未満でした。ただし、2020〜2022年のユーロの推定値は信頼できません。
- **F14** (major, segment 364): 「偶然で置かれる数」 is a literal rendering that obscures the benchmark in the worked example: the number of round amounts expected by chance alone.  
  Proposed fix: 2.57%とは、10,000ドル未満の金額100件につき、ドルで切りのいい額に当てはまった件数が、偶然だけで見込まれる件数より約2.6件多かったという意味です。
- **F15** (major, segment 368): 「どの通貨の単位」 drops the restriction to national currencies and can include bitcoin itself.  
  Proposed fix: ビットコインの公開記録を使えば、誰の身元も知らなくても、一部の金額がどの国の通貨を単位として決められた可能性があるか、その手がかりを探せます。
- **F16** (critical, segment 368): 「ドルで決められていることと整合的です」 followed by 「どちらが金額を決めたのか」 can make dollar-setting sound like an established fact, with only the actor unknown. The English presents dollar-setting as an interpretation consistent with the pattern.  
  Proposed fix: この傾向は、一部の金額を送り手かソフトウェアがドルを基準に決めたという見方と整合的です。仮にそうだとしても、記録だけではどちらが決めたのかは分かりません。
- **F17** (major, segment 370): 「これも検定していません」 narrows the disclosure to the absence of a formal statistical test. The English says the possible differences between wallet eras were not tested, without that qualification.  
  Proposed fix: 手数料の水準やトランザクションの構成も、ウォレットに関する時期の区分によって異なるかもしれませんが、この点も調べていません。
- **F18** (major, segment 393): 「日次の集計を書き出し、実行を再現することを確認した」 leaves it unclear what was verified. The English specifically says the exporter checked that the daily aggregates reproduce the run.  
  Proposed fix: 日次集計を書き出し、その集計から分析の実行結果を再現できることを確認したエクスポーター

## Could not verify

- Segment 120: The excerpt does not settle whether “meets it” refers specifically to the 0.1-percentage-point floor or to the full secondary decision rule.
- Segment 393: “Example paths replaced” does not specify whether example paths were replaced or original paths were replaced with examples.
