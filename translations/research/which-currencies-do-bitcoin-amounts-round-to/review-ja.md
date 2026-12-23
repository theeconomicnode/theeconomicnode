# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9e3555b28a8b3d2c07892b7428be30761679a105fedc39802c4e573b2d857b36`; 17252 tokens in, 7559 out; about $0.11.

Segments reviewed this round: [2, 106, 120, 145, 155, 211, 229, 265, 304, 305, 312, 315, 364, 368, 370, 393] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description needs to preserve what the pattern points to, and the chart text must not imply that the study counted only exact matches. The methods text also needs to distinguish outputs excluded from the numerator from outputs counted in the denominator.

## Findings

- **F1** (critical, segment 2): 「切りのいい金額が多く現れる傾向は主に米ドルで見られました」 reports where a tendency was observed but drops the English claim that the pattern points mostly to the US dollar.  
  Proposed fix: Replace 「を調べると、切りのいい金額が多く現れる傾向は主に米ドルで見られました」 with 「を調べたところ、切りのいい金額の現れ方は、主に米ドルとの関連を示唆していました」.
- **F2** (major, segment 2): 「トランザクション」 is unexplained in a standalone search description. A reader unfamiliar with Bitcoin may not know what the roughly one billion records count.  
  Proposed fix: Replace 「ビットコインのトランザクション」 with 「ビットコインのトランザクション（送金などの記録）」.
- **F3** (major, segment 106): In the bracketed title, 「二〇一四〜二五年」 makes the shortened endpoint look like year 25 rather than 2025 and changes the source's digit-form range.  
  Proposed fix: Replace 「二〇一四〜二五年」 with 「2014–25年」 in the bracketed title. Leave the English link unchanged.
- **F4** (critical, segment 120): 「その通貨の集計対象から除きます」 can be read as dropping multiples of 0.001 BTC from the entire calculation, including the denominator. The exclusion is from the non-dollar numerator pool; the denominator still counts all eligible outputs.  
  Proposed fix: Replace the parenthetical with 「（0.001 BTCの倍数に当たる出力も、ドル以外の各通貨の分子の集計から除きます）」.
- **F5** (major, segment 155): 「通貨がドルの切りのよさを借りる」 obscures the reason for the exclusion: a pattern of round dollar amounts could otherwise be counted as a pattern in another currency.  
  Proposed fix: 「ほかの通貨では、まず、ドルまたはビットコインで切りのいい金額を除きました。ドルで切りのいい金額の偏りを、ほかの通貨の偏りとして数えないためです。」
- **F6** (critical, segment 304): 「十四の区分を解釈の対象としました」 says all fourteen cells were interpreted, not just examined. This conflicts with the stated limitation that the 2020–22 euro result was not interpreted.  
  Proposed fix: 「通貨・期間・金額帯の組み合わせのうち、十四の区分を調べました。」
- **F7** (critical, segment 312): 「切りのいい額に当てはまった件数」 reads as a count of exact matches. The chart shows the excess count of amounts near round figures, relative to what chance would produce.  
  Proposed fix: 「2020年から2026年11月までの、10,000ドル未満のビットコインの金額について、年別の結果を示すグラフです。ドル換算で切りのいい額の近くに入った件数は、どの年も偶然だけで見込まれる件数を明らかに上回り、100件あたり1.9〜3.2件多くありました。ユーロ換算で同じように求めた値は100件あたり0.4件未満で、2020年から2022年のユーロの値は信頼できるほど安定していません。」
- **F8** (critical, segment 315): 「切りのいい額に当てはまった件数」 reads as a count of exact matches. The chart shows the excess count of amounts near round figures, relative to what chance would produce.  
  Proposed fix: 「2020年から2026年11月までの、10,000ドル未満のビットコインの金額について、年別の結果を示すグラフです。ドル換算で切りのいい額の近くに入った件数は、どの年も偶然だけで見込まれる件数を明らかに上回り、100件あたり1.9〜3.2件多くありました。ユーロ換算で同じように求めた値は100件あたり0.4件未満で、2020年から2022年のユーロの値は信頼できるほど安定していません。」
- **F9** (major, segment 364): 「ほかの四つよりはるかに先行しています」 can suggest that the dollar was ahead in time. The heading compares the size of the measured excess across currencies.  
  Proposed fix: <b>ドルの上乗せ分は、ほかの四つの通貨を大きく上回っています。</b>
- **F10** (critical, segment 364): 「切りのいいドルの額に当てはまった件数」 makes the 2.57% result sound like an excess of exact matches rather than an excess of amounts within the near band.  
  Proposed fix: 「2.57%は、10,000ドル未満の金額100件あたり、ドル換算で切りのいい額の近くに入った件数が、偶然だけで見込まれる件数より約2.6件多かったことを意味します。」

## Could not verify

- The omitted segments prevent checking whether the required glosses are at the first use of each term on the full page.
- In segment 393, “example paths replaced” does not specify whether original paths were replaced with examples or existing example paths were replaced.
