# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8abc73919234af549a66f4cf3b636ff6286e43281ca24874d9d98fc11ea1c37b`; 20451 tokens in, 8351 out; about $0.12.

Segments reviewed this round: [1, 2, 4, 7, 23, 26, 29, 32, 35, 38, 57, 74, 103, 105, 107, 127, 136, 142, 148, 149, 170, 205, 232, 239, 273, 292, 302, 305, 306, 316, 319, 342, 359, 360, 361, 366, 374, 385, 394, 395, 426, 429, 470] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Publish as a labelled translation only after the fixes below. The title loses the comparison that defines the main finding, the 2026 passage adds a condition not stated in the English, and several measurement and limitation statements need to be clearer about what was estimated or bounded.

## Findings

- **F1** (critical, segment 1): 「高額コインは頻繁に使われた」 says large coins were spent often, not that they were spent more often than smaller coins. It also leaves 「差」 without a clear referent in the standalone title.  
  Proposed fix: 2014–25年、ビットコインでは高額のコインが少額のコインより頻繁に使われたが、近年はその差が縮小
- **F2** (major, segment 26): In the standalone alt text, 「使われ方（コインの大きさ別）」 can suggest types of use and physical size. The chart compares frequency by bitcoin amount. 「直線を当てはめて」 also adds a method detail where the English says only that the gap was fitted.  
  Proposed fix: ビットコインでは、最も高額なコインが最も少額なコインの何倍の頻度で使われたかを、八つの金額区分すべてのデータから推定し、二本の棒で示しています。2014–19 年は約 54 倍、2023–25 年は 6.5 倍です。2020–22 年の比は、差の測り方によって異なります。
- **F3** (major, segment 29): In the standalone alt text, 「使われ方（コインの大きさ別）」 can suggest types of use and physical size. The chart compares frequency by bitcoin amount. 「直線を当てはめて」 also adds a method detail where the English says only that the gap was fitted.  
  Proposed fix: ビットコインでは、最も高額なコインが最も少額なコインの何倍の頻度で使われたかを、八つの金額区分すべてのデータから推定し、二本の棒で示しています。2014–19 年は約 54 倍、2023–25 年は 6.5 倍です。2020–22 年の比は、差の測り方によって異なります。
- **F4** (major, segment 35): 「同じ量のビットコインで比較」 can be read as comparing groups selected to contain equal amounts. The English says the frequency for each group is measured relative to the amount of bitcoin in that group.  
  Proposed fix: 推定した使用頻度の比：最も高額なコインは最も少額なコインの何倍の頻度で使われたか（各区分にあるビットコインの量あたり）
- **F5** (critical, segment 57): 「通年に換算すると」 makes the finding conditional on scaling the data to a full year. This passage reports consistency for the period through December 8; it does not state that condition.  
  Proposed fix: 100 ビットコイン以上のコインについて、2026 年 12 月 8 日までの使用頻度は、2023–25 年の使用頻度と整合的です。まだ終わっていない一年分のデータだけでは、この傾向が続いているとは言えません。
- **F6** (major, segment 103): 「出力の日次の件数と価値」 leaves it unclear whether 「価値」 is a price-based valuation. The table records the number of outputs and their bitcoin amounts, separately for outputs created and spent.  
  Proposed fix: 二回目の全体スキャン（ブロック 0 から 979,414）をもとに、作られた出力と使われた出力について、それぞれの日ごとの出力数とビットコインの総量を金額区分別に集計しました（b1 1,000–9,999 sats … b8 100 BTC 以上）。
- **F7** (major, segment 103): 「月ブロックのブートストラップ」 can imply blocks of one month each. The English identifies this as a bootstrap interval based on monthly data; segment 149 specifies that the resampling blocks are three months long.  
  Proposed fix: （月ごとのデータを再標本化して求めた 95% ブートストラップ区間：3.91–5.99）
- **F8** (critical, segment 103): 「74.4 から少なくとも 39.3 へ」 can be read as saying the rate fell at least as far as 39.3. In the English, 39.3 is a lower bound on the rate after removal, not a minimum extent of the drop.  
  Proposed fix: 2020–22 年の b8 の回転率の低下は最大で 47% です（74.4 から下がっても、39.3 を下回りません）。
- **F9** (major, segment 142): 「コインの金額と、金額別に見た使用頻度」 leaves out coins as a separate topic. The English heading promises to explain what is counted as a coin, as well as the sizes and spending frequencies.  
  Proposed fix: 測定方法：ビットコインで何をコインと数えるか、金額の区分、区分ごとの使用頻度
- **F10** (major, segment 148): 「価値回転」 is an opaque calque: it can suggest turnover in market value rather than a turnover rate measured by bitcoin amount, as distinct from the coin-weighted age measure.  
  Proposed fix: ビットコインの量で測った年間回転率と、使用時の平均経過日数（各コインを同じ重みで集計）。金額区分と期間ごとに：
- **F11** (major, segment 205): In 「その直線から求めた最大サイズ帯の回転率を、最小サイズ帯の回転率で割ります」, only the largest band's rate is explicitly fitted. The English statistic compares the fitted rates at both ends, not a fitted rate with an observed rate.  
  Proposed fix: 検定に用いた統計量は、直線の当てはめから求めた回転率の比です。八つの金額区分の番号（1 から 8）に対して回転率の自然対数に直線を当てはめます。両端の推定値を回転率に戻し、最大区分の値を最小区分の値で割ります。
- **F12** (major, segment 232): 「格子での確認は凍結した実行の一部ではなく」 obscures the disclosure: the check that aligns the calculation to end-of-day holdings was done after the run and was not part of the test as frozen.  
  Proposed fix: 日末時点にそろえたこの確認は、凍結済みのプロトコルに基づく検定の実行には含まれていません。この確認には、公開済みの日次集計表と、非公開の 10,000+ BTC のコイン群の記録を使いました。
- **F13** (major, segment 316): 「回転を各サイズのストックに対して測った」 reads as measuring turnover against stock, as if turnover were already a separate numerator. The study measures turnover by relating the amount spent in each band to that band's stock.  
  Proposed fix: 私たちが確認した研究の中には、2014 年から 2025 年について、コインの金額区分ごとに、使われたビットコインの量をその区分にあるビットコインの量に対して測り、回転率を求めたものは見つかりませんでした。
- **F14** (critical, segment 316): 「ピーク水準がどこまで下がり得るかについて、データから上限」 can be read as an upper bound on the resulting turnover level. The bound is on the size of the drop from the peak level.  
  Proposed fix: また、特に高額なコインを除いたときに、2020–22 年のピーク時の回転率がどれだけ低下し得るか、その低下幅の上限を求めています。
- **F15** (critical, segment 429): 「ピーク水準がどこまで下がり得るかについて、データから上限」 can be read as an upper bound on the resulting turnover level. The bound is on the size of the drop from the peak level.  
  Proposed fix: また、特に高額なコインを除いたときに、2020–22 年のピーク時の回転率がどれだけ低下し得るか、その低下幅の上限を求めています。
- **F41@r1** (critical, segment 425): 「ビットコインの歴史全体にわたる」 explicitly claims coverage of the whole history. The study's coin-size results cover specified periods, not every year since Bitcoin began.  
  Proposed fix: 私たちの研究は、ビットコインのこれまでの推移を、コインの金額別に見たものです。

## Could not verify

- The omitted segments prevent verification of first-use glosses and glossary forms across the full page.
- In segment 232, the English does not explicitly name the two values in “Both figures round to 47.2%.” They appear to be the finite bounds from the original and end-of-day calculations, since the other bound is described as having no finite limit.
