# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c2f0f5650efd5f80f242d037d2ffbde5d87cfc207c3a3f5dbd12fba0b7c86659`; 14867 tokens in, 7715 out; about $0.11.

Segments reviewed this round: [2, 106, 120, 155, 304, 312, 315, 364] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description narrows the finding for the yen, pound and yuan, and several passages need to distinguish more clearly between the Bitcoin amounts measured and the currencies or comparison rates used to measure them.

## Findings

- **F1** (critical, segment 2): 「この傾向は検出されませんでした」 refers back to the dollar finding and can be read as saying only that the same tendency was not detected. The English says that no round-amount pattern was detected for the yen, pound or yuan.  
  Proposed fix: 円、ポンド、人民元のいずれについても、切りのいい金額の現れ方にパターンは検出されませんでした。
- **F2** (major, segment 2): The standalone description leaves 「トランザクション」 unexplained. Retain the glossary term, but give readers who do not know Bitcoin a plain-language gloss.  
  Proposed fix: 2020年から2026年までの約十億件のビットコインのトランザクション（ビットコインの移動などの記録）を調べたところ
- **F3** (major, segment 106): 「切りのいいドルの金額で作られた」 can read as though the coins were created using a dollar amount. The comparison is between coins whose value in dollars was round at creation and coins whose value was not.  
  Proposed fix: 作られた時点でドル換算額が切りのいい数字だったコイン（ビットコインの独立したひとかたまり）は、ドル換算額が半端だったコインより早く使われる（動かされるという意味で、必ずしも支払いではありません）のでしょうか。
- **F4** (major, segment 120): 「暦月を一つずつ復元抽出する」 can make each of the 10,000 bootstrap draws sound like a draw of just one month. The English specifies calendar months as the resampling unit.  
  Proposed fix: 暦月を単位とする復元抽出によるブートストラップ（10,000回の抽出。p値の計算では分子と分母に一を加えます）
- **F5** (major, segment 120): 「対応レートのヌル16個」 does not identify what the 16 comparisons are or what the rates are matched to. These are comparisons using invented rates that move like the real exchange rate, not 16 null findings.  
  Proposed fix: 副次的な記述分析（各2,000回の抽出）では、通貨・期間（2020–22、2023–26）・金額帯ごとに、実際の為替レートと同じ値動きをする16通りの比較用レートで得た値と比べ、0.1パーセントポイントの下限を設けました。
- **F6** (major, segment 120): 「方法に既知のアーティファクトが残る」 locates the artefact in the method. The English says the method leaves an artefact in the euro results for 2020–22, which is why those results are not interpreted.  
  Proposed fix: 2020–22年のユーロの結果には、この方法に起因する既知のアーティファクトが残るため、その結果は解釈しません。
- **F7** (critical, segment 304): 「10,000ドル未満のユーロ」 and 「10,000ドル以上のユーロ」 attach the dollar cutoffs to euro amounts. The cutoffs group Bitcoin amounts by their dollar value; the result in each group is measured in euros.  
  Proposed fix: 2023–26年にドル換算で10,000ドル未満だったビットコインの金額では、ユーロの結果が判定基準の三つの条件をすべて満たしました。同じ期間にドル換算で10,000ドル以上だった金額では、ユーロの結果は対応するプラセボを上回りましたが、下限には届かなかったため、切りのいい金額が多く現れるパターンとは判定せず、裏づけとしても数えません。
- **F8** (major, segment 364): 「架空の為替レートで得られた値と比べて」 drops the currency-specific comparison in “its invented exchange rates.” Immediately after the yuan example, this can sound as though the euro was compared with the yuan’s rates or with a shared set.  
  Proposed fix: 各通貨の値を、その通貨に対応する架空の為替レートで得られた値と比べると、目立ったのはユーロの0.19%だけで、その差もわずかでした。

## Could not verify

- Page-wide first-use glosses and terminology consistency against the segments omitted from this follow-up.
