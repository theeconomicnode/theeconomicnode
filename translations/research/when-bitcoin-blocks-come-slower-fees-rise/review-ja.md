# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `069d7d21f93d1add3e2e6faf070947d5a9607641443f62eafbf6504920198b98`; 17977 tokens in, 8309 out; about $0.12.

Segments reviewed this round: [1, 2, 10, 15, 24, 49, 52, 66, 87, 91, 130, 136, 157, 197, 198, 230, 232, 235, 242, 245, 246, 248, 251, 252, 261, 263, 269, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The standalone title and description lose context supplied by the English, and several passages change what was measured, what was hypothesized, or what remained unresolved.

## Findings

- **F1** (major, segment 1): 「ビットコインが遅れたとき」 suggests that Bitcoin was late relative to a schedule. It also drops the opening statement that Bitcoin sometimes ran slowly.  
  Proposed fix: ビットコインの処理が遅いときがありました。そのとき、手数料は上がりましたか？
- **F2** (major, segment 2): 「ブロック（トランザクションのまとまり）」 and 「スペース当たり」 omit Bitcoin and leave a standalone reader to infer what space the fees are measured against.  
  Proposed fix: 2016–2024年のビットコインでは、トランザクションのまとまり（ブロック）ができるペースが遅いとき、ブロック内のスペースの単位あたりの手数料は上がり、速いときは下がりました。
- **F3** (critical, segment 2): 「変動が最大」 can mean overall variability rather than the largest changes associated with slower and faster blocks. 「満杯ブロックや大手マイナーの関与は未確定」 changes the unresolved question from whether block fullness or big miners mattered to whether they were involved.  
  Proposed fix: 上がり幅も下がり幅も、最も安いスペースで最大でした。ブロックの埋まり具合や、ブロックを作る大手マイナーがこの関係に影響したかどうかは、確定していません。
- **F4** (major, segment 24): 「次のブロックに入るまで待ちます」 implies that the transactions enter the very next block. The English says they wait for it, not that it necessarily includes them.  
  Proposed fix: トランザクションは次のブロックを待ちます。ブロックはトランザクションのまとまりです。
- **F5** (major, segment 49): 「手数料率が最も低いトランザクション」 replaces the lowest offers with the lowest fee rates in the proposed selection mechanism. 「ブロックに入ったトランザクションの手数料率は高くなります」 can then read as an increase in individual accepted rates rather than a change in the mix of transactions that remain.  
  Proposed fix: 一つの可能性は、スペースが足りないとき、手数料の提示が最も低いトランザクションから先にブロックに入れなくなることです。そうだとすれば、誰も提示を変えなくても、残ったトランザクション全体で見た手数料率の水準は高くなります。
- **F6** (major, segment 52): 「ビットコインのある二週間」 can read as “two weeks in which Bitcoin exists,” rather than a two-week period of Bitcoin activity being compared with the period before it.  
  Proposed fix: 各点は、ビットコインについて、ある二週間とその直前の二週間を比較したものです（2016–2024年）。
- **F7** (critical, segment 66): 「前の期間からの典型的な手数料率の変化」 labels the vertical quantity as a change from the preceding period. The English labels it as the typical fee rate.  
  Proposed fix: 各点：ある二週間とその直前の二週間との比較。縦軸：典型的な手数料率。
- **F8** (critical, segment 87): 「通常の需給によるスペース不足」 adds an explanation for the shortage and drops the explicit condition that blocks are scarce. 「特に安い側で上昇が大きく」 also weakens “most at the cheap end” to an especially large increase.  
  Proposed fix: 一つの解釈は、単純な供給不足です。ブロックが少ないと手数料率が上がり、最も安いところで上がり幅が最大になる、という見方です。
- **F9** (critical, segment 198): 「条件を満たす二週間の期間を二つずつ組にしたペア」 makes eligibility a property of each individual two-week period. The English applies eligibility to the pairs.  
  Proposed fix: この研究は、2016年から2024年までの二週間ずつの期間のペアのうち、条件を満たしたものを対象に、
- **F10** (major, segment 235): 「手数料率が最も低いトランザクション」 substitutes fee rates for the lowest offers in the hypothetical mechanism. 「ブロックに入ったトランザクションの手数料率は高くなります」 can suggest that accepted transactions individually pay higher rates, even though the point is that the mix changes without anyone changing a bid.  
  Proposed fix: 一つの可能性は、スペースが足りないとき、手数料の提示が最も低いトランザクションから先にブロックに入れなくなることです。そうだとすれば、誰も提示を変えなくても、残ったトランザクション全体で見た手数料率の水準は高くなります。
- **F11** (major, segment 242): 「どの区間からも判断できません」 retains the unresolved overall question but omits the directional finding that fees did not clearly rise more. The standalone alt text also uses 「95% 区間」 without naming what that interval represents in plain terms.  
  Proposed fix: 2016–2024年のビットコインについて、点は推定値を、幅は推定の不確かさを示しています（95% 信頼区間）。ブロック（トランザクションのまとまり）の空きが少なかったときや、少数の大手マイナーがブロックの大半を作ったときに、手数料がさらに大きく上がったとははっきり言えません。どの範囲も、この問いに決着をつけるものではありません。
- **F12** (major, segment 245): 「大手マイニングプールへのブロック生成の集中（下限シナリオ）」 replaces a plain label for large groups of miners with an unexplained concentration measure and adds a scenario label.  
  Proposed fix: マイナーの大規模なグループ（下限）
- **F13** (major, segment 246): 「大手マイニングプールへのブロック生成の集中（上限シナリオ）」 replaces a plain label for large groups of miners with an unexplained concentration measure and adds a scenario label.  
  Proposed fix: マイナーの大規模なグループ（上限）
- **F14** (major, segment 248): 「どの区間からも判断できません」 retains the unresolved overall question but omits the directional finding that fees did not clearly rise more. The standalone alt text also uses 「95% 区間」 without naming what that interval represents in plain terms.  
  Proposed fix: 2016–2024年のビットコインについて、点は推定値を、幅は推定の不確かさを示しています（95% 信頼区間）。ブロック（トランザクションのまとまり）の空きが少なかったときや、少数の大手マイナーがブロックの大半を作ったときに、手数料がさらに大きく上がったとははっきり言えません。どの範囲も、この問いに決着をつけるものではありません。
- **F15** (major, segment 251): 「大手マイニングプールへのブロック生成の集中（下限シナリオ）」 replaces a plain label for large groups of miners with an unexplained concentration measure and adds a scenario label.  
  Proposed fix: マイナーの大規模なグループ（下限）
- **F16** (major, segment 252): 「大手マイニングプールへのブロック生成の集中（上限シナリオ）」 replaces a plain label for large groups of miners with an unexplained concentration measure and adds a scenario label.  
  Proposed fix: マイナーの大規模なグループ（上限）
- **F17** (major, segment 261): 「大手マイニングプールへのブロック生成の集中（下限シナリオ）」 replaces a plain label for large groups of miners with an unexplained concentration measure and adds a scenario label.  
  Proposed fix: マイナーの大規模なグループ（下限）
- **F18** (major, segment 263): 「大手マイニングプールへのブロック生成の集中（上限シナリオ）」 replaces a plain label for large groups of miners with an unexplained concentration measure and adds a scenario label.  
  Proposed fix: マイナーの大規模なグループ（上限）
- **F19** (major, segment 276): 「効果がプールの集中とともに大きくなる」 leaves unclear what is concentrated and can read as a change over time. The comparison is between higher and lower concentration of block production among mining pools.  
  Proposed fix: マイニングプールへのブロック生成の集中度が高いほど、その効果が大きくなるかどうか

## Could not verify

- Whether 「検証していない代替説明」 in segment 235 exactly matches the Japanese heading it refers to.
- Whether the required glosses for coinbase and sats appear at their first occurrence on the full page.
