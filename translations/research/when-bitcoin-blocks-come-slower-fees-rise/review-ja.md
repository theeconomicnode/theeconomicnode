# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `35849243bbe75bea970f552add1085a72d625f999dbc257e756dab6f43d4d667`; 13883 tokens in, 8044 out; about $0.11.

Segments reviewed this round: [1, 2, 24, 49, 52, 66, 87, 194, 198, 235, 242, 245, 246, 248, 251, 252, 261, 263, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title drops the comparison the study asks about, and the description can be read as saying that fees were highest in the cheapest space rather than that they changed the most there. The remaining fixes clarify the proposed mechanisms and what the reported estimates and chart labels refer to.

## Findings

- **F1** (major, segment 1): 「手数料は上がったのでしょうか？」 drops “when it did.” The standalone title asks whether fees rose at all, not whether they rose when Bitcoin ran slowly.  
  Proposed fix: ビットコインの処理が遅いときがありました。そのとき、手数料は上がったのでしょうか？
- **F2** (critical, segment 2): 「最も安いスペースで最大でした」 can say the fee rate was highest in the cheapest space; the English says the rate changed the most there. 「ブロックが遅い」 also drops the explanation that blocks are batches of transactions and does not clearly say that they arrived less often.  
  Proposed fix: 2016–2024年のビットコインでは、ブロック（トランザクションのまとまり）ができるペースが遅くなったとき、ブロック内のスペースの単位当たりの手数料は上がり、ペースが速くなったときは下がりました。上がり下がりの幅が最も大きかったのは、最も安いスペースでした。満杯のブロックや大手マイナーがこの関係に影響したかどうかは確定していません。
- **F3** (critical, segment 49): 「一つの可能性」 marks the explanation as hypothetical, but 「スペースが足りないとき、…先にブロックに入れなくなる」 states the exclusion as what happens under scarcity. The English says the lowest offers may be left out first.  
  Proposed fix: 一つの可能性として、スペースが足りないときは、手数料の提示が最も低いトランザクションが先にブロックへの収録対象から外されるかもしれません。
- **F4** (major, segment 87): 「出し惜しみ」 suggests reluctance to make space available. The English describes restricting the supply of space as a possible mechanism without attributing that attitude to miners.  
  Proposed fix: 「スペースの出し惜しみ」は「ブロックスペースの供給を抑えること」に、「マイナーやマイニングプールがスペースを出し惜しみすることでも」は「マイナーやマイニングプールがブロックスペースの供給を抑えた場合にも」に置き換えてください。
- **F5** (critical, segment 194): 「満杯度による傾きの差を基準の傾きに対する割合で示すと」 supplies a numerator and denominator that “fullness share” does not specify here. 「集中度による傾きの変化の割合」 likewise adds an interpretation of what the percentages measure that the English label does not state.  
  Proposed fix: ブロックの埋まり具合に関する割合は -29% から -68%。集中度に関する結果は、下限・上限の両方を通じて +17% から +119%。
- **F6** (major, segment 198): 「スペースを出し惜しみし得る」 gives the cited argument a connotation of reluctance or stinginess. Lehar and Parlour argue that miners can restrict the supply of space to raise fees.  
  Proposed fix: マイナーはブロックスペースの供給を抑えることで手数料を引き上げられると論じています。
- **F7** (critical, segment 235): 「スペースが足りないとき、…先にブロックに入れなくなる」 presents exclusion as what happens under scarcity within the proposed explanation. The English says the lowest offers may be pushed out first.  
  Proposed fix: 一つの可能性として、スペースが足りないときは、手数料の提示が最も低いトランザクションが先にブロックへの収録対象から外されるかもしれません。
- **F8** (major, segment 235): 「スペースを出し惜しみする市場」 adds a suggestion of reluctance. The English describes a hypothetical market in which miners restrict the supply of space, without saying why they do it.  
  Proposed fix: マイナーがブロックスペースの供給を抑える市場でも、最も安いトランザクションが先に影響を受けることになります。
- **F9** (major, segment 245): 「マイナーの大規模なグループ（下限）」 can be read as a lower bound on group size. The chart concerns how concentrated block production was among major miner groups under the lower-bound scenario.  
  Proposed fix: 大手マイナーグループへのブロック生成の集中（下限の想定）
- **F10** (major, segment 246): 「マイナーの大規模なグループ（上限）」 can be read as an upper bound on group size. The chart concerns how concentrated block production was among major miner groups under the upper-bound scenario.  
  Proposed fix: 大手マイナーグループへのブロック生成の集中（上限の想定）
- **F11** (major, segment 251): 「マイナーの大規模なグループ（下限）」 makes the bound sound like a bound on group size rather than on the concentration of block production.  
  Proposed fix: 大手マイナーグループへのブロック生成の集中（下限の想定）
- **F12** (major, segment 252): 「マイナーの大規模なグループ（上限）」 makes the bound sound like a bound on group size rather than on the concentration of block production.  
  Proposed fix: 大手マイナーグループへのブロック生成の集中（上限の想定）
- **F13** (major, segment 261): 「マイナーの大規模なグループ（下限）」 makes the bound sound like a bound on group size rather than on the concentration of block production.  
  Proposed fix: 大手マイナーグループへのブロック生成の集中（下限の想定）
- **F14** (major, segment 263): 「マイナーの大規模なグループ（上限）」 makes the bound sound like a bound on group size rather than on the concentration of block production.  
  Proposed fix: 大手マイナーグループへのブロック生成の集中（上限の想定）
- **F15** (major, segment 276): 「ブロックが一部空のまま」 can be read as some blocks being entirely empty. The proposed check concerns unused space within blocks while transactions are waiting.  
  Proposed fix: 処理を待つトランザクションがあるのに、ブロック内に空きが残ったままのときに手数料が上がるかどうか（この研究では検定していません）

## Could not verify

- Segment 66: Without the chart, “Up: the typical fee rate” does not establish whether the vertical scale shows the fee-rate level or its change from the preceding two weeks.
- Segment 194: The supplied excerpts do not define the denominator of “fullness share” or the exact calculation behind the concentration percentages.
- Segment 235: The Japanese methods heading corresponding to “Untested alternatives” was not supplied, so the exact cross-reference wording could not be verified.
