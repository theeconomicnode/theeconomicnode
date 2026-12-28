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
