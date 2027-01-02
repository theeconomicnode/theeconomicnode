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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation sometimes turns a comparison of fee levels into a claim about fees rising, and several passages misidentify what was measured, compared, or counted.

- **F16** (critical, segment 2): 「手数料が高くなる傾向」 describes fees tending to rise rather than tending to be higher. 「影響は確定していません」 leaves open what the influence was, rather than whether either factor mattered at all. The standalone description also leaves 「ブロックが遅い」 and 「大手プール」 unexplained.  
  Proposed fix: 2016–2024年のビットコインでは、トランザクションのまとまりであるブロックの生成ペースが遅かったとき、手数料は高い傾向があり、もともと低い手数料の上昇率が最も大きくなりました。ブロックが満杯だったことや、マイナーの大規模なグループが関係していたかどうかは確定していません。
- **F17** (critical, segment 10): 「手数料が高くなる傾向」 describes a tendency for fees to rise. The English reports that fees tended to be higher in the periods studied.  
  Proposed fix: <b>2016年から2024年まで、ビットコインがトランザクションのまとまりを追加するペースが遅かったときには、手数料は高い傾向があり、上昇率が最も大きかったのは低い手数料でした。</b>
- **F18** (critical, segment 13): 「手数料は高くなる傾向がありました」 describes fees tending to rise in those periods, rather than fees tending to be higher in those periods.  
  Proposed fix: 2016年から2024年まで、一日あたりに生成されたブロック（トランザクションのまとまり）の数が直前の期間より少なかった二週間の期間では、ビットコインの手数料は高い傾向がありました。
- **F19** (critical, segment 15): 「より多くのブロックが少数の大きなマイナーのグループから出ていた」 can mean a larger absolute block count and groups of individually large miners. The question concerns a larger share of blocks from a few groups that were themselves large.  
  Proposed fix: ブロック（トランザクションのまとまり）の空きが少なかったとき、手数料はさらに大きく上がったのでしょうか。それとも、少数の大規模なマイナー集団が生成したブロックの割合が高かったときに、そうなったのでしょうか。どちらについても、手数料がさらに大きく上がったかどうかは言えませんでした。
- **F20** (critical, segment 21): 「手数料率が高くなる傾向」 turns the historical comparison of fee-rate levels into a tendency for fee rates to rise.  
  Proposed fix: 調べた2016–2024年には、直前の期間よりブロックの生成ペースが遅かった期間では、手数料率は高い傾向があり、パーセントで見ると変動が最も大きかったのは安い側でした。
- **F21** (major, segment 23): 「ビットコインの中央の手数料」 does not tell a standalone reader that this is the typical fee in the middle of the fee range. 「まとまりが10%少なかった」 should explicitly refer to the number of batches.  
  Proposed fix: 一日あたりのトランザクションのまとまりの数が10%少なかったとき、ビットコインの典型的な手数料は約36%高い水準でした
- **F22** (major, segment 48): 「スペース単位あたりの対価」 does not identify the amount as the fee offered for block space and can be read as the value exchanged in the transaction.  
  Proposed fix: ブロック内のスペース1単位あたりに提示される手数料が低いトランザクションもあれば、高いトランザクションもあります。
- **F23** (critical, segment 53): 「二週間の期間124のうち、78で」 obscures that 124 and 78 are counts of periods. 「単位あたりの領域に対する一般的な手数料」 garbles the measured unit: the typical fee per unit of space.  
  Proposed fix: 2016年から2024年までに、ビットコインが一日あたりに生成したブロック（トランザクションのまとまり）の数が少なかった二週間の期間は124あり、そのうち78の期間で、ブロック内のスペース単位あたりの典型的な手数料が上がりました。右にある点ほど、ブロックの生成ペースが遅かった期間を表します。
- **F24** (critical, segment 68): 「二週間の期間124のうち、78で」 obscures that 124 and 78 are counts of periods. 「単位あたりの領域に対する一般的な手数料」 garbles the measured unit: the typical fee per unit of space.  
  Proposed fix: 2016年から2024年までに、ビットコインが一日あたりに生成したブロック（トランザクションのまとまり）の数が少なかった二週間の期間は124あり、そのうち78の期間で、ブロック内のスペース単位あたりの典型的な手数料が上がりました。右にある点ほど、ブロックの生成ペースが遅かった期間を表します。
- **F25** (critical, segment 120): 「価値よりはるかに多くの手数料を負担している」 reads as an absolute comparison between fees and coin value rather than a comparison of their shares. 「負担している」 also makes the coins the fee payers.  
  Proposed fix: ［ビットコインでは、少額のコインに対応する手数料が全体の手数料に占める割合は、少額のコインの金額が全体の金額に占める割合をはるかに上回ります］
- **F26** (critical, segment 124): 「この期間」 replaces the cited title’s 2014–25 with a reference that points to 2023–25 in the preceding question. 「大きなコインほど多く」 also suggests a progressively larger amount rather than a comparison of how often large and smaller coins were used.  
  Proposed fix: [2014–25年には、大きなコインの方が頻繁に使われましたが、最近はその差が縮まりました]
- **F27** (critical, segment 125): 「0.01 BTC未満のコイン」 changes the unit of analysis from transaction outputs to coins, and 「コインの年齢」 applies the age adjustment to the wrong unit.  
  Proposed fix: 出力（アウトプット）が作られてからの経過時間を考慮すると、0.01 BTC未満の出力は、手数料率が最も低かった二週間の期間に、より頻繁に使われたのでしょうか？
- **F28** (major, segment 143): 「2025–26年は記述的」 does not clearly convey that these years are reported descriptively only and are outside the test window.  
  Proposed fix: 検定の対象は2016–2024年。2025–26年は記述のみ
- **F29** (major, segment 166): 「残りのブロックの中央値」 can be read as the median of the blocks themselves. The period value is the median of the corresponding per-block fee-rate values.  
  Proposed fix: 各期間の値は、残ったブロックそれぞれの該当パーセンタイルの手数料率を取り、その中央値とします。
- **F30** (critical, segment 174): 「手数料率のパーセンタイルがゼロ」 can be read as referring to the zeroth percentile. The exclusion applies when the fee-rate value at a percentile is zero.  
  Proposed fix: 価格リターンが欠けているペア、または該当するパーセンタイルでの手数料率がゼロだったペア。
- **F31** (critical, segment 230): 「実際の二週間の期間が、それを大きく上回ったり下回ったり」 makes the periods themselves the thing compared with the target of 144 blocks per day. The chart compares each period’s daily block count with that target.  
  Proposed fix: ビットコインのルールでは、ブロック（トランザクションのまとまり）を一日あたり144個の一定のペースで生成することを目指しています。線は、2016年から2024年までの実際の二週間ごとの一日あたりのブロック数が、その目安を大きく上回ったり、大きく下回ったりしたことを示します。
- **F32** (critical, segment 232): 「実際の二週間の期間が、それを大きく上回ったり下回ったり」 makes the periods themselves the thing compared with the target of 144 blocks per day. The chart compares each period’s daily block count with that target.  
  Proposed fix: ビットコインのルールでは、ブロック（トランザクションのまとまり）を一日あたり144個の一定のペースで生成することを目指しています。線は、2016年から2024年までの実際の二週間ごとの一日あたりのブロック数が、その目安を大きく上回ったり、大きく下回ったりしたことを示します。
- **F33** (critical, segment 239): 「生成ペースが遅い期間ほど手数料率が高い」 suggests a graded relationship: the slower the period, the higher the rate. The English says the higher-rate result persisted when slower periods were compared after leaving out each year in turn.  
  Proposed fix: 2016–2024年の各年を一年ずつ除いて推定し直した場合も、ブロックの生成ペースが遅かったときに手数料率が高いという結果は変わりませんでした。
- **F34** (major, segment 249): 「より満杯」 is unclear Japanese, and the standalone title’s 「マイニングプールの占める割合」 neither explains what a pool is nor says what it accounts for a share of.  
  Proposed fix: ブロックの空きが少なかった場合や、少数の大規模なマイナー集団が生成したブロックの割合が高かった場合に、ビットコインの手数料がより大きく上がったとははっきり言えませんでした
- **F35** (major, segment 250): 「ブロックが遅い期間」 can be read as periods of individual block delays. The chart compares periods when blocks were generated at a slower pace.  
  Proposed fix: ブロックの生成ペースが遅かった期間の手数料の上昇は、通常の上昇とどう違ったか（パーセント、2016–2024年）
- **F36** (critical, segment 251): 「少数の大きなマイニングプールがより多くのブロックを作った」 reads as a higher absolute count, not a larger share of the blocks. 「ビットコインのペース」 also leaves the measure of slowness unclear in standalone alt text.  
  Proposed fix: 点と、データからは絞りきれない範囲を示しています（2016年から2024年）。ビットコインでブロックの生成ペースが遅かったとき、ブロック（トランザクションのまとまり）の空きが少なかった場合や、少数の大規模なマイナー集団が生成したブロックの割合が高かった場合に、手数料がより大きく上がったとははっきり言えませんでした。
- **F37** (critical, segment 257): 「少数の大きなマイニングプールがより多くのブロックを作った」 reads as a higher absolute count, not a larger share of the blocks. 「ビットコインのペース」 also leaves the measure of slowness unclear in standalone alt text.  
  Proposed fix: 点と、データからは絞りきれない範囲を示しています（2016年から2024年）。ビットコインでブロックの生成ペースが遅かったとき、ブロック（トランザクションのまとまり）の空きが少なかった場合や、少数の大規模なマイナー集団が生成したブロックの割合が高かった場合に、手数料がより大きく上がったとははっきり言えませんでした。
- **F38** (critical, segment 278): 「26 ペア」 omits what was paired. The estimate uses 26 pairs of periods, distinct from the 50 individual periods in the preceding count.  
  Proposed fix: この二年間、ブロックの生成ペースに対する典型的な手数料の反応は、ほぼゼロで不確かなものでした（期間のペア26組。1%の変化につき約0%、おおよそ−1から+1）。
- **F39** (critical, segment 283): 「ブロックが希少になると手数料率が上がり」 is presented as a separate categorical statement. The English keeps the entire proposed mechanism within one possible interpretation.  
  Proposed fix: 一つの解釈は、単純な供給不足です。ブロックが少ないと手数料率が上がり、パーセントで見ると安い側で上がり幅が最も大きくなる、という見方です。

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The linked titles need to preserve the fee comparison and the study period, and the timing labels should not narrow “test run” to a statistical test.

- **F40** (major, segment 121): 「少額の取引でどれだけの割合を占める」 frames the question around transactions without naming the amount that serves as the denominator. The English asks what fraction of a small bitcoin amount the fee takes.  
  Proposed fix: ［少額のビットコインを送るとき、手数料は送金額のどれくらいを占めるのでしょうか］
- **F41** (major, segment 125): 「最も小さなコイン」 does not make clear that ‘smallest’ refers to the amount of bitcoin in each coin, not its physical size.  
  Proposed fix: ビットコインのコインのうち、金額が最も小さいものは、手数料率が低い時期に、より頻繁に移動するのでしょうか。
- **F42** (critical, segment 125): The Japanese linked title 「大きなコインのほうがより多く使われたが、最近はその差が小さくなっている」 omits the 2014–25 study period, which appears only in the English link. 「より多く使われた」 can also be read as a greater quantity spent rather than coins being used more frequently.  
  Proposed fix: ［ビットコインでは、2014–25年に高額のコインのほうが頻繁に使われましたが、近年はその差が小さくなりました］
- **F43** (major, segment 294): 「最初の検定実行」 specifies a statistical test. The English label only says ‘the first test run’ and does not specify the kind of test.  
  Proposed fix: タイムスタンプと初回のテスト実行時点の前後関係
- **F44** (major, segment 295): 「最初の検定実行より後」 narrows the event used for the timing comparison to the running of a statistical test, which the English does not specify.  
  Proposed fix: 初回のテスト実行より後
