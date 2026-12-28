# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `66ce9ef786fc36bced98664c58218e099a1e844a4a0f0892cbefd5799a46df66`; 13015 tokens in, 5871 out; about $0.08.

Segments reviewed this round: [1, 35, 57, 103, 316, 429] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title drops the timing of the narrowing, and several passages need to distinguish more clearly between what was measured and what the analysis bounds.

## Findings

- **F1** (critical, segment 1): 「差が縮小」 omits “lately,” so the title no longer says that the gap narrowed toward the end of the period. 「ビットコインは高額コインが少額より」 also leaves the comparison grammatically unclear: the English compares two groups of Bitcoin coins, not coins with an amount.  
  Proposed fix: 2014–25年、ビットコインでは高額のコインのほうが少額のコインより頻繁に使われましたが、期間の終盤にはその差が縮まりました
- **F2** (major, segment 57): 「使用頻度」 specifies frequency of use in both periods. The English leaves the measure implicit, and the corresponding comparison in segment 103 is of turnover, not an unqualified frequency of use.  
  Proposed fix: 100 ビットコイン以上のコインについては、2026 年 12 月 8 日までの結果は、2023–25 年の結果と整合的です。年の途中までしかない単年のデータでは、この傾向が続いてきたとは言えません。
- **F3** (critical, segment 103): 「2014–2025 年には」 followed by 「平均年齢は 96 日から 7–8 日に下がりました」 can read as a decline over time. The figures compare coin-size bands within 2014–2025. The turnover figures are annual rates, which 「年 1.14 から 44.7」 does not express clearly.  
  Proposed fix: P09（2026年12月）：2014–2025 年のデータでは、コインの金額区分が大きいほど、回転率は年 1.14 回から年 44.7 回へと高くなり（Spearman ρ +1.00）、作成から使用までの平均経過日数は 96 日から 7–8 日へと短くなりました。
- **F4** (major, segment 103): 「紙幣で見られるパターンから」 adds that the prediction was derived from an observed pattern in banknotes. The English names the banknote prediction without making that additional empirical claim here.  
  Proposed fix: 紙幣をもとにした予測とは逆です。
- **F5** (major, segment 103): 「月ごとのデータを再標本化」 can be read as resampling observations within each month. In a month-bootstrap interval, months are the resampling units.  
  Proposed fix: （月を単位に再標本化して求めた 95% のブートストラップ区間 3.91–5.99）
- **F6** (critical, segment 103): 「コインの動きを数えて」 suggests counting movements as events, whereas the formula uses the amount of bitcoin moved. 「内部の送金」 can also suggest a remittance, where the English says internal transfers.  
  Proposed fix: 回転率の計算では、内部移動やおつりを含め、移動したビットコインの量を計上します。
- **F7** (major, segment 316): 「回転率がどこまで低下し得るか、その上限」 leaves it unclear whether the bound is on the remaining turnover rate or on the size of the drop. The English bounds how much of the 2020–22 peak level is attributable to the largest coins; the limit is on the drop from that level.  
  Proposed fix: また、金額が最も大きい一群のコインを除いた場合に、2020–22 年のピーク水準から回転率がどれだけ低下し得るか、その低下幅の上限も求めています。
- **F8** (major, segment 429): 「回転率がどこまで低下し得るか、その上限」 again blurs the distinction between a limit on the resulting turnover rate and a limit on the size of the drop from the 2020–22 peak.  
  Proposed fix: また、金額が最も大きい一群のコインを除いた場合に、2020–22 年のピーク水準から回転率がどれだけ低下し得るか、その低下幅の上限も求めています。
- **F41@r1@r2@r3** (critical, segment 425): 「ビットコインの歴史全体にわたる」 explicitly claims coverage of the whole history. The study's coin-size results cover specified periods, not every year since Bitcoin began.  
  Proposed fix: 私たちの研究は、ビットコインのこれまでの推移を、コインの金額別に見たものです。

## Could not verify

- Whether the required first-use glosses and the first-use form 出力（アウトプット） are present on the full page.
- Whether segment 35 is reused on its own or appears only as a label alongside the analysis.
- Whether the 54% share of b8 spending in segment 103 is explicitly defined elsewhere as a share by bitcoin amount rather than by count. The translation specifies amount, which the turnover context suggests but the English phrase itself does not state.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 98 should explicitly promise one email each Monday without implying that it summarizes the research.

- **F10** (major, segment 98): 「毎週月曜日に」「短いメールをお送りします」 preserves the day but omits the explicit promise of one email each Monday.  
  Proposed fix: Replace 「短いメールをお送りします」 with 「短いメールを1通お送りします」.
- **F11** (major, segment 98): 「研究をまとめた」 implies that the email summarizes the research. The English says only that it comes with that week’s new research.  
  Proposed fix: Replace 「その週の新しいビットコイン研究をまとめた」 with 「その週の新しいビットコイン研究を紹介する」.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 14, 15, 16, 43, 73, 272, 319, 322, 332, 353, 383] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation sometimes makes a rate normalized by the amount of bitcoin sound like a count of times individual coins moved, and some wording changes the scope of the comparisons or the strength of the study’s limitations.

- **F12** (major, segment 2): In this standalone description, 「大きなコイン」「小さなコイン」 can suggest physical size rather than the amount of bitcoin in each coin. 「2014年から2025年までは、はい」 also suggests a cutoff after 2025; the English gives the period covered by the answer without claiming what happened afterward.  
  Proposed fix: ビットコインでは、高額のコインは少額のコインより頻繁に使われたのでしょうか。2014年から2025年のデータでは、高額のコインのほうが頻繁に使われました。ただし、私たちの推定では、使用頻度の比は2014–19年の54倍から2023–25年の6.5倍に縮まりました。
- **F13** (major, segment 14): 「まだ使われていないビットコイン」 does not say that a coin is a separate piece of bitcoin, and 「使われました」 is left open to the everyday reading of spending as payment. The size labels also do not consistently indicate the amount in each coin.  
  Proposed fix: <b>ビットコインでは、高額のコインのほうがはるかに頻繁に使われました。</b> コインとは、まだ使われていないビットコインのひとまとまりです。ここで「使われる」とは、ビットコインが移動することを指し、支払いとは限りません。コインに入っていたビットコインの量あたりで比べると、調べた中で最も高額のコインは、最も少額のコインの39倍の頻度で使われました。
- **F14** (major, segment 15): 「大きなコイン」「小さなコイン」 do not use the monetary-size labels, and 「小さなコインの推定54倍」 blurs what was estimated. The estimate is the ratio of the two frequencies.  
  Proposed fix: 2014–19年には、高額のコインが使われた頻度は、少額のコインの54倍と推定されます。2023–25年の推定値は6.5倍でした。
- **F15** (critical, segment 15): 「二つの数え方が食い違う」 says that the counting methods differ. The reason for omitting the middle years is that the two counts give different results.  
  Proposed fix: 二つの数え方で結果が食い違う中間の年は省いています。
- **F16** (critical, segment 16): 「同じ量のビットコインで比べると年に約18回の割合で使われ」 can be read as saying that individual coins were used about 18 times a year. The rate compares the amount of bitcoin used with the amount in that group of coins.  
  Proposed fix: ビットコインでは、2026年も高額のコインが使われる頻度は低めでした。12月8日までのデータでは、高額のコインから使われたビットコインの量を、同じグループのコインにあったビットコインの量で割ると、年換算で約18倍となり、2023–25年の水準に近い値でした。
- **F17** (major, segment 43): 「12月8日まで……低くなりました」 can sound like a decline during 2026. The English compares the observed frequency for the 2026 period through December 8 with that for 2020–22.  
  Proposed fix: 2026年（12月8日まで）は、ビットコインの高額のコインが使われた頻度が2020–22年より低い水準でした
- **F18** (major, segment 73): 「コインに保有される量」 makes the coins sound like holders and leaves the measured amount unnamed. The question is about the amount of bitcoin contained in those coins.  
  Proposed fix: 2016年から2025年にかけて、0.001～1 BTCのコインに入っていたビットコインの量は、なぜこれほど増えたのですか。
- **F19** (major, segment 272): 「最後に」 can mean at the end of the observation window rather than in the last of the three periods. 「2023–25年ははるかに小さくなります」 leaves unstated what was smaller: the frequency gap between high- and low-value coins.  
  Proposed fix: 冒頭は「十二年を三つの期間に分けると、コインの金額による使用頻度の差は、最後の期間に大きく縮みました。」とし、後の比較は「前の二つの期間の順序は入れ替わりますが、どちらの比べ方でも、2023–25年の使用頻度の差は、それ以前の二つの期間よりはるかに小さくなりました。」とします。
- **F20** (major, segment 272): 「八つの大きさすべてに一本の線を引いた」 does not clearly describe a single line fitted across all eight size bands. 「最も小さい帯と最も大きい帯」 can also be read as comparing the widths of the bands rather than the coin amounts they contain.  
  Proposed fix: 「八つのサイズ帯すべてに一本の線を当てはめて推定すると、」および「最も少額のコインが入るサイズ帯と、最も高額のコインが入るサイズ帯だけを比べると、」
- **F21** (critical, segment 272): In 「約66倍、115倍、9倍」, 「約」 can be read as qualifying only 66. All three figures in this comparison are approximate in the English.  
  Proposed fix: 約66倍、約115倍、約9倍になります。
- **F22** (critical, segment 319): 「検定していません」 narrows the limitation to not performing a formal statistical test, leaving open whether the authors checked the question in another way. The English says they did not test whether a few unusual years drive the size of the gap.  
  Proposed fix: 少数の例外的な年が差の大きさを左右しているかどうかは調べていません。
- **F23** (major, segment 319): 「100 BTC以上の帯は……回転が最も高く」 uses an unexplained turnover label for the measured ranking. It was the group of coins worth 100 BTC or more that had the highest use frequency.  
  Proposed fix: 100 BTC以上のコインのグループは、12年のうち8年で使用頻度が最も高く、三番目を下回った年はありませんでした。
- **F24** (critical, segment 319): 「影響することがあります」 can read as saying an effect sometimes occurs, rather than that it is possible. Later, 「差のいくらかを……引き起こしていることを示すものではありません」 does not clearly carry the English limitation that the age check does not show a causal contribution to any part of the frequency gap.  
  Proposed fix: 「トランザクションの組み立て方が使用頻度に影響する可能性があります。」および「ただし、このチェックは、トランザクションの組み立て方が、コインの使用頻度の差の一部でも引き起こしていることを示すものではありません。」
- **F25** (major, segment 319): 「最も単純な一入力トランザクション」 replaces the restriction to sends that use one coin with an input-count label. 「関係は見られなくなりました」 can also suggest mere nondetection, whereas the English describes what the single estimate showed.  
  Proposed fix: 2023–25年には、コインを一つだけ使って送る最も単純なトランザクションに限ると、少額のコインのほうが作られてから使われるまでの時間が長い、という結果ではなくなりました（一つの推定値：0.78）。
- **F26** (critical, segment 322): The standalone alt text gives 「106.8回」 as a count. The peak is a multiple of the amount of bitcoin in the group, not a count of uses. 「各コインの大きさ」 also does not make clear that the columns are groups by coin amount.  
  Proposed fix: ビットコインのコインが使われた頻度を、年別・金額区分別に示す色分け図です。行は2014年から2025年までの各年と2026年（12月8日まで）、列はコインに入っていたビットコインの量による区分です。色が濃いほど、その区分のコインにあったビットコインの量に対して、そこから使われた量が多かったことを示します。最も高額のコイン（100ビットコイン以上）の欄は大半の年でその行の中で最も濃く、2022年には使われた量がコインにあった量の106.8倍となり、ピークに達しました。
- **F27** (critical, segment 332): The standalone alt text gives 「106.8回」 as a count. The peak is a multiple of the amount of bitcoin in the group, not a count of uses. 「各コインの大きさ」 also does not make clear that the columns are groups by coin amount.  
  Proposed fix: ビットコインのコインが使われた頻度を、年別・金額区分別に示す色分け図です。行は2014年から2025年までの各年と2026年（12月8日まで）、列はコインに入っていたビットコインの量による区分です。色が濃いほど、その区分のコインにあったビットコインの量に対して、そこから使われた量が多かったことを示します。最も高額のコイン（100ビットコイン以上）の欄は大半の年でその行の中で最も濃く、2022年には使われた量がコインにあった量の106.8倍となり、ピークに達しました。
- **F28** (critical, segment 383): In 「大きなコインは……2023–25年には大きく減りました」, the grammatical subject is the coins, so the standalone line can say that the number or amount of high-value coins fell. The English says their use frequency fell.  
  Proposed fix: ビットコインの高額のコインは、2020–22年にはより頻繁に使われましたが、2023–25年には使われる頻度が大幅に低下しました
