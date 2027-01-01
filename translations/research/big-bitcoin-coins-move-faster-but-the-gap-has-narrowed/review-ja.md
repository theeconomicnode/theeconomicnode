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

Segments [1, 2, 3, 4, 14, 15, 16, 43, 73, 103, 244, 272, 316, 319, 322, 332, 353, 383, 429] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Publish as a labelled translation only after the fixes below. The main issues are that the title does not name Bitcoin, some rate descriptions can be read as counts of uses per coin rather than rates relative to the amount of bitcoin in a size band, and some wording blurs the scope of the estimates or comparisons.

- **F12** (major, segment 1): 「高額コイン」 does not identify the coins as Bitcoin coins. The title must name Bitcoin when read on its own.  
  Proposed fix: 2014–25年、ビットコインの高額コインは少額のコインより頻繁に使われたが、近年は差が縮小
- **F13** (major, segment 2): 「大きなコイン」「小さなコイン」 can suggest physical size in a standalone description. 「2014年から2025年までは、はい」 is an unnatural calque and suggests a cutoff after 2025 rather than simply stating the period covered by the answer.  
  Proposed fix: ビットコインでは、高額のコインは少額のコインより頻繁に使われるのでしょうか。2014年から2025年にかけては、高額のコインのほうが頻繁に使われました。ただし、私たちの推定では、その頻度の比は2014–19年の54倍から2023–25年の6.5倍に縮まりました。
- **F14** (major, segment 14): 「コインとは、まだ使われていないビットコインです」 does not explain that one coin is a separate piece of bitcoin. It also leaves 「使われる」 open to being read as payment rather than movement.  
  Proposed fix: コインとは、まだ使われていないビットコインの一つひとつのまとまりです。ここで「使われる」とは、トランザクションで移動することを指し、必ずしも支払いを意味しません。
- **F15** (critical, segment 15): 「推定 54 倍」 qualifies the first ratio, but the separate sentence 「2023–25 年は 6.5 倍です」 presents the second ratio without the estimate qualifier carried over in English.  
  Proposed fix: ビットコインの高額のコインが使われた頻度は、少額のコインに比べ、推定で 2014–19 年には 54 倍、2023–25 年には 6.5 倍でした。二つの数え方で結果が食い違う中間の年は省いています。
- **F16** (critical, segment 16): 「同じ量のビットコインで比べると年に約 18 回の割合で使われ」 does not say what quantity the annual rate is relative to. It can sound as though individual coins were used 18 times rather than that the annualized amount moved was about 18 times the amount in the band.  
  Proposed fix: ビットコインの高額のコインは、2026 年も使われる頻度が低めでした。12 月 8 日までのデータでは、この区分から使われたビットコインの量は、年換算でその区分にあったビットコインの量の約 18 倍に当たり、2023–25 年の水準に近い値でした。
- **F17** (critical, segment 43): 「2026年12月8日まで」 names the cutoff but not the start of the comparison period: the English means the part of 2026 through December 8. 「低くなりました」 also makes the comparison sound like a decline within that period.  
  Proposed fix: 2026年は12月8日までの集計で、ビットコインの高額コインの使用頻度が2020–22年より低い水準でした
- **F18** (major, segment 73): 「コインに保有される量」 is unclear about what quantity increased and makes the coins sound like holders. The question is about the total amount of bitcoin in those coins, not the number of coins.  
  Proposed fix: 0.001～1 BTC のコインに含まれるビットコインの総量は、なぜ 2016 年から 2025 年にかけてこれほど増えたのですか。
- **F19** (critical, segment 103): 「作成量の累計」「使用量の累計」 read as cumulative bitcoin amounts only. The stock definition covers both cumulative output counts and cumulative amounts, as the definitions confirm.  
  Proposed fix: 各帯のストックは、ジェネシス以降に作られた出力の累計件数と累計金額から、同じ期間に使われた出力の累計件数と累計金額をそれぞれ差し引いたものです。
- **F20** (critical, segment 103): 「2026年12月8日までのデータ」 can include data from earlier years. Only the 2026 data through December 8 were held out.  
  Proposed fix: P009c（2014–19 年、2020–22 年、2023–25 年の各期間。2026 年のデータは 12 月 8 日までの分を別に取っておきました）：
- **F21** (major, segment 103): 「回転はコインの動きを数えており」 sounds like a count of movement events, especially in a study that distinguishes count turnover from value turnover. The measure here includes the amount moved through internal transfers and change.  
  Proposed fix: 価値回転は移動したビットコインの量を基に計算し、内部振替やおつりによる移動も含めます。
- **F22** (major, segment 272): 「八つの大きさすべてに一本の線を引いた推定」 can read as drawing a line through the individual values rather than fitting one line to the data from all eight size bands.  
  Proposed fix: 八つすべての金額区分のデータに一本の線を当てはめた推定では
- **F23** (critical, segment 319): 「組み立て方が影響することがあります」 can read as saying that transaction construction does affect the result in some cases. The English raises a possible mechanism and then explicitly says the check does not show that construction causes any of the frequency gap.  
  Proposed fix: トランザクションの組み立て方が影響している可能性があります。
- **F24** (major, segment 319): 「一入力トランザクション」 replaces the plain description of sends that use one coin with a technical label. A reader may take the result to cover single-input transactions generally rather than the simplest sends described in English.  
  Proposed fix: 2023–25 年には、コインを一つ使って送る最も単純なトランザクションに限ると、使われた時点で少額のコインのほうが古いという関係は見られなくなりました（単一の推定値、0.78）。
- **F25** (critical, segment 322): 「同じ量のビットコインで比べたとき」と「106.8 回」 do not identify the denominator as the amount of bitcoin in the band. Read on its own, the alt text can imply that the same coins were used 106.8 times.  
  Proposed fix: ビットコインの使用頻度を、コインの金額区分別・年別に示したヒートマップです。行は 2014 年から 2025 年までの各年と 2026 年（12 月 8 日まで）、列はコインの金額区分です。色が濃いほど、その区分にあったビットコインの量に対して、使われたビットコインの量が多かったことを示します。最高額の区分（100 ビットコイン以上）は過半数の年で最も色が濃く、2022 年には使われた量がその区分にあった量の 106.8 倍に達し、ピークとなりました。
- **F26** (critical, segment 332): 「同じ量のビットコインで比べたとき」と「106.8 回」 do not identify the denominator as the amount of bitcoin in the band. This copy of the standalone alt text can also imply that the same coins were used 106.8 times.  
  Proposed fix: ビットコインの使用頻度を、コインの金額区分別・年別に示したヒートマップです。行は 2014 年から 2025 年までの各年と 2026 年（12 月 8 日まで）、列はコインの金額区分です。色が濃いほど、その区分にあったビットコインの量に対して、使われたビットコインの量が多かったことを示します。最高額の区分（100 ビットコイン以上）は過半数の年で最も色が濃く、2022 年には使われた量がその区分にあった量の 106.8 倍に達し、ピークとなりました。
- **F27** (major, segment 383): In 「ビットコインの大きなコインは…2023–25年には大きく減りました」, the subject of 「減りました」 can be read as the coins themselves. The English says that their frequency of use fell.  
  Proposed fix: ビットコインの高額コインは2020–22年にはより頻繁に使われましたが、2023–25年にはその頻度が大幅に下がりました

## Minimal-diff review, 2027-01-01

Segments [435, 436] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 435 and 436 are faithful to the English and can be published as part of the labelled translation.

None.
