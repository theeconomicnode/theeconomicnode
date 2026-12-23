# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `450946c222b108777550d6acfea5b8f14c79c0352a733200d2780a332061a103`; 14061 tokens in, 6510 out; about $0.09.

Segments reviewed this round: [1, 26, 29, 35, 57, 103, 142, 148, 205, 232, 316, 429] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to distinguish the fitted comparison from a direct comparison, make the stock and period references explicit, and preserve the scope of the result about the very largest coins.

## Findings

- **F1** (major, segment 1): The standalone title says 「高額コインは少額より」, comparing high-value coins with a small amount rather than explicitly comparing two sizes of Bitcoin coins.  
  Proposed fix: 2014–25 年、ビットコインでは、少額のコインより高額のコインのほうが頻繁に使われましたが、近年はその差が縮まりました
- **F2** (major, segment 35): 「推定した頻度の比」 says the ratio was estimated but does not distinguish the ratio obtained by fitting the data from the observed ratio between the two end bands.  
  Proposed fix: 当てはめで求めた頻度の比：最も高額なコインは最も少額なコインの何倍の頻度で使われたか（各区分にあるビットコインの量を基準に比較）
- **F3** (critical, segment 57): 「まだ終わっていない一年分のデータ」 can be read as a full year's worth of data, even though the limitation is that the evidence covers only part of a single year.  
  Proposed fix: 年の途中までしかない単年のデータでは、この傾向が続いてきたとは言えません。
- **F4** (critical, segment 103): In 「ジェネシス以降の累積の作成量から使用量を引いた」, only creation is explicitly cumulative. The stock calculation subtracts cumulative spending over the same period, not just spending on the day.  
  Proposed fix: 各帯のストックは、ジェネシスブロック以降の作成量の累計から、同じ期間の使用量の累計を引いたものです。
- **F5** (major, segment 103): 「紙幣の予測とは逆です」 does not make clear that the result ran opposite to the prediction based on the pattern for banknotes.  
  Proposed fix: 紙幣で見られるパターンから予測される結果とは逆です。
- **F6** (critical, segment 103): 「同じ日のうちの出入り」 can mean ordinary inflows and outflows on a given day. The limitation concerns coins created and spent within the same day: their movement counts toward turnover, but they do not contribute to the day-end stock.  
  Proposed fix: 保有量は日末の合計なので、同じ日のうちに作られて使われたコインは回転率を押し上げ、長く動かないコインは回転率を押し下げます。
- **F7** (major, segment 316): 「特に高額なコイン」 can refer to high-value coins more broadly. The bound applies to the group at the very top end, not to high-value coins generally.  
  Proposed fix: また、金額が最も大きい一群のコインを除いた場合に、2020–22 年のピーク時の回転率がどこまで低下し得るか、その上限を求めています。
- **F8** (critical, segment 429): 「保有量を基準として」 leaves it unclear which stock is the denominator. The English measures spending frequency relative to the amount of bitcoin in each corresponding size band, not overall holdings or an individual's holdings.  
  Proposed fix: <b>この研究が加えるもの：</b>私たちが確認した研究の中に、2014 年から 2025 年について、コインの金額区分ごとに、その区分にあるビットコインの量を基準としてコインが使われた頻度を測ったものは見つかりませんでした。この研究では、その期間についてこの尺度を算出しました。
- **F9** (major, segment 429): 「特に高額なコイン」 can refer to high-value coins more broadly. The bound applies to the group at the very top end.  
  Proposed fix: また、金額が最も大きい一群のコインを除いた場合に、2020–22 年のピーク時の回転率がどこまで低下し得るか、その上限を求めています。
- **F41@r1@r2** (critical, segment 425): 「ビットコインの歴史全体にわたる」 explicitly claims coverage of the whole history. The study's coin-size results cover specified periods, not every year since Bitcoin began.  
  Proposed fix: 私たちの研究は、ビットコインのこれまでの推移を、コインの金額別に見たものです。

## Could not verify

- Segment 232: The English does not explicitly identify the two values meant by “Both figures.” The likely referents are the finite upper limits from the original calculation and the day-end recalculation, not the two bounds discussed immediately before that sentence.
- The excerpts do not establish where terms first appear in the page body, so the placement of first-use glosses could not be verified.
