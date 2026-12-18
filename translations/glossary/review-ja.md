# Translation review: /ja/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b91340361fd9933a616935cdfd6f2ee74fded9a7a714d3df1a819ff4b663ced9`; 24135 tokens in, 10463 out; about $0.08.

## Verdict

Only after the fixes below. The Japanese changes or obscures several operational definitions, including what is divided in the block-pace measure, how the count-turnover denominator is averaged, and which transactions qualify as batches. It also blurs the distinction between ruling out an effect and excluding a result from analysis.

## Findings

- **F1** (major, segment 18): 「履歴の一定期間を再サンプリング」 can read as resampling within one fixed period. The English says that stretches of history are the units being resampled.  
  Proposed fix: 当サイトの研究では、履歴を区間単位で再サンプリングして得られた、データと矛盾しない値の範囲を指します。
- **F2** (major, segment 22): 「ブロックが遅くなる」 does not identify the slowdown as a decrease in the rate at which blocks arrive; it can suggest that individual blocks take longer to process.  
  Proposed fix: [ビットコインのブロックが生成されるペースが落ちると、手数料が上がる]
- **F3** (major, segment 29): 「古いコインがまとまって増えても」 adds a condition that older coins increase in a batch. The English describes the effect of having many older coins, regardless of how that stock arose.  
  Proposed fix: コインの年齢構成を固定して求める使用率です。古いコインが多いというだけで、使用が少ないように見えるのを防ぎます。
- **F4** (critical, segment 37): 「よく動く」「動きは少ない」 turn the cited title’s comparative findings, “move more” and “moves less,” into descriptions of high and low activity without the comparisons.  
  Proposed fix: [少額のビットコインのコインはより頻繁に動くが、ビットコイン全体では動きが減っている]
- **F5** (critical, segment 46): 「ブロック間の 2,015 の間隔を…日数で割ります」 reads as dividing the intervals themselves by the elapsed days. The numerator is the number of intervals, not their durations.  
  Proposed fix: 2,016 ブロックからなる完全な難易度期間について、ブロック間の間隔の数（2,015）を、最初と最後のブロックのタイムスタンプの差を日数で表した値で割ります。
- **F6** (major, segment 52): 「ブロックが遅くなる」 obscures that the cited finding concerns a slower rate of block arrivals, not slower processing of individual blocks.  
  Proposed fix: [ビットコインのブロックが生成されるペースが落ちると、手数料が上がる]
- **F7** (major, segment 70): The heading uses bare 「出力」 at its first visible occurrence. The glossary requires 「出力（アウトプット）」 at first use to identify the technical term; the current translation does not introduce it until segment 75.  
  Proposed fix: コイン：出力（アウトプット）<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F8** (critical, segment 79): 「よく動く」「動きは少ない」 lose the comparisons in “move more” and “moves less.”  
  Proposed fix: [少額のビットコインのコインはより頻繁に動くが、ビットコイン全体では動きが減っている]
- **F9** (critical, segment 101): 「…で割り、年ごとに平均します」 suggests averaging the quotient separately for each year. The English formula averages the yearly daily-stock averages across years as part of the denominator.  
  Proposed fix: 一年あたりに使い切られたコインの数を、そのサイズ帯の未使用コインの日次個数を各年で平均し、さらにその年別平均を全対象年で平均した値で割ります。
- **F10** (major, segment 140): 「どれだけ遅く到着したか」 can be read as how late individual blocks arrived. The measure compares the pace of block arrivals on the last day with the pace on earlier days.  
  Proposed fix: 難易度期間の最終日に、ブロックの到着ペースがそれ以前の日々と比べてどれだけ落ちたかです。
- **F11** (major, segment 142): 「偶然との比較」 makes chance sound like the quantity being compared. The comparator is the corresponding mid-period difference, used to check whether the pattern might occur by chance.  
  Proposed fix: さらに期間の中ほどの一日について求めた同じ差を引きます（偶然でも生じうる差かどうかを確かめるためです）。
- **F12** (major, segment 154): 「そうでなかった場合の位置」「先に進められた」 obscure the counterfactual and the direction of the shift. The recorded timestamp is compared with the time it would otherwise have shown, and “forward” means a later recorded time.  
  Proposed fix: 最後のブロックに記録された時刻が、ずらされなかった場合に比べて、どれだけ遅い時刻にずらされたかです。
- **F13** (critical, segment 214): 「1、2、2.5、5 × 10ⁿ ドル」 can be read as applying the power of ten only to 5, which changes the set of round-dollar targets. The English notation is compressed, but the intended family applies the multiplier to each coefficient. 「そこから 3–5%」 also leaves unclear that the distance is measured from those target amounts, not from the 1% window.  
  Proposed fix: その日の終値で評価したコインの価値が、（1、2、2.5、5 のいずれか）× 10ⁿ ドルで表される $0.50 以上の基準額のいずれかから 1% 以内なら、そのコインを数えます。基準額から 3–5% 離れたコインの割合の半分を、偶然に該当する割合の推定値として差し引きます。$0.50 未満のコインは総数には含めますが、きりのよい金額としては数えません。
- **F14** (critical, segment 239): 「出力が十以上のバッチは」 treats the threshold as selecting which batches are reported separately. The English defines batches as having ten or more outputs, then says that batches are reported separately.  
  Proposed fix: バッチは出力が十以上あるトランザクションで、別に報告します。
- **F15** (major, segment 241): 「個人が持つウォレット間」 does not establish that both wallets belong to the same person. The English explicitly identifies a transfer between that person’s own wallets.  
  Proposed fix: 単純なトランザクションは、支払い、引き出し、または同じ人が所有するウォレット間の移動に使われることがあります。
- **F16** (major, segment 263): 「ある効果を『除外する』」 can suggest removing an effect from the analysis. Here the interval is evidence that rules out an effect as large as the threshold.  
  Proposed fix: 結果の区間全体がこの基準を下回るときは、基準に達する大きさの効果をその結果から「排除できる」と判断します。
- **F17** (critical, segment 265): 「事後にこれを定めており」 says the threshold was decided after the fact. The English says it was stated after the fact and that this timing was disclosed; it does not establish when it was decided.  
  Proposed fix: 古いプロトコルの一部は、この基準を事後に記載し、その記載が事後であることも明記しています。
- **F18** (critical, segment 281): 「よく動く」「動きは少ない」 lose the comparisons in “move more” and “moves less.”  
  Proposed fix: [少額のビットコインのコインはより頻繁に動くが、ビットコイン全体では動きが減っている]
- **F19** (critical, segment 293): 「個人が持つウォレット間」 does not preserve the same-owner qualification. The limitation is specifically that the measure includes transfers even when ownership does not change.  
  Proposed fix: 同じ人が所有するウォレット間の移動も数えます。
- **F20** (critical, segment 295): 「よく動く」「動きは少ない」 lose the comparisons in “move more” and “moves less.”  
  Proposed fix: [少額のビットコインのコインはより頻繁に動くが、ビットコイン全体では動きが減っている]
- **F21** (major, segment 298): As a label for a test result, 「除外された」 suggests that the result was excluded from analysis. What is ruled out is an effect large enough to matter.  
  Proposed fix: 支持された、未解決、基準に達する効果を排除<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F22** (major, segment 299): The accessible label repeats 「除外された」, which can be read as referring to an excluded result rather than an effect ruled out by the result.  
  Proposed fix: 「支持された、未解決、基準に達する効果を排除」へのリンク
- **F23** (major, segment 303): 「除外された」 names the category as though something was removed from the analysis. The definition is that the full interval rules out an effect at or above the threshold.  
  Proposed fix: 基準に達する効果を排除：範囲全体が、意味を持つ最小の効果を下回った。
- **F24** (major, segment 307): 「ブロックが遅くなる」 obscures that the cited finding concerns a slower rate of block arrivals, not slower processing of individual blocks.  
  Proposed fix: [ビットコインのブロックが生成されるペースが落ちると、手数料が上がる]
- **F25** (major, segment 322): 「ブロックが遅くなる」 obscures that the cited finding concerns a slower rate of block arrivals, not slower processing of individual blocks.  
  Proposed fix: [ビットコインのブロックが生成されるペースが落ちると、手数料が上がる]
- **F26** (major, segment 335): 「運用中の残高」 can be read as a balance invested or under investment management. “Working balance” means a balance kept in active use; the limitation is not specific to investment activity.  
  Proposed fix: 一人の保有者が普段使う残高を何度も動かすと、この値は上がります。

## Could not verify

- The cited title in segments 37, 79, 281 and 295 does not state the benchmark for “bitcoin overall moves less.” The proposed wording reads it as a decline over time; the linked study was not supplied to verify that reading.
- Whether the rendered page applies the separately supplied Japanese accessibility labels to the links. The embedded tags in the supplied text retain the English aria-label attributes.
