# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7c4170485e7c39e5230db690386c87f352827cf11f185b70893fc3dd65b15f4c`; 45453 tokens in, 14455 out; about $0.12.

## Verdict

Only after the fixes below. The Japanese sometimes obscures what was measured or compared, and several passages make hypothetical explanations or uncertain results sound more definite than the English.

## Findings

- **F1** (major, segment 1): 「ビットコインが遅くなったとき」 drops the statement that Bitcoin sometimes ran slowly and leaves unclear what was slow in the standalone title.  
  Proposed fix: ビットコインの処理ペースが遅いときがありました。そうしたとき、手数料は上がったのでしょうか？
- **F2** (major, segment 2): The standalone description drops Bitcoin, leaves 「スペース」 unanchored, and does not say what was greatest in 「最も安いスペースで最大でした」. 「影響は未解決です」 also obscures that the open question is whether these factors mattered at all.  
  Proposed fix: 2016–2024年、ビットコインでは、トランザクションのまとまり（ブロック）が生成されるペースが遅くなったとき、ブロック内のスペース一単位あたりの手数料は上がり、ペースが速くなったときは下がりました。変動が最も大きかったのは、ブロック内で最も安いスペースでした。満杯のブロックや大手マイナーがこの関係に影響したかどうかは確定していません。
- **F3** (major, segment 4): 「ビットコインが遅くなったとき」 drops the opening statement that there were times when Bitcoin ran slowly.  
  Proposed fix: ビットコインの処理ペースが遅いときがありました。そうしたとき、手数料は上がったのでしょうか？
- **F4** (critical, segment 6): 「およそ十分に一つ」 can be read with 「十分に」 meaning ‘sufficiently’; it does not clearly give the target of one block about every ten minutes. 「多いときも少ないときも」 also leaves the target implicit as the point of comparison.  
  Proposed fix: ビットコインは一日 144 ブロック、およそ十分間に一つのブロックを目標としていますが、いつもそのペースになるとは限りません。二週間の期間によって、目標より多く生成されることも、少なく生成されることもあります。ブロックが少ないほど、一日あたりに利用できるスペースも少なくなります。
- **F5** (major, segment 7): 「入るための相場」 does not make clear what gets in or what the going rate buys.  
  Proposed fix: そこで、単純な問いを立てました。ブロックの生成ペースが落ちたとき、トランザクションをブロックに入れるための手数料の相場はどうなったのでしょうか。
- **F6** (critical, segment 10): 「二週間ごとに比べると」 can mean a comparison performed every two weeks, rather than a comparison across two-week periods. Its placement also makes it sound as if that comparison applies only to the cheapest fees.  
  Proposed fix: <b>2016–2024年の二週間単位の期間を比べると、ブロックの生成ペースが遅い時期ほど手数料は高く、上昇幅が最も大きかったのは最も安い手数料でした。</b>
- **F7** (major, segment 14): 「安い側が最も上がりました」 does not name what rose, and 「最も高い十分の一では 16% でした」 leaves the 16% without an explicit comparison.  
  Proposed fix: <b>上昇幅が最も大きかったのは安い手数料です：</b>ブロック内で最も安い十分の一のスペースでは手数料が約 79% 高く、最も高い十分の一では 16% 高くなりました。どちらの<a href="#evidence">区間</a>も、下端がゼロを上回っています。
- **F8** (critical, segment 15): 「それとも、…ときでしょうか。どちらとも言えませんでした」 can read as an inability to choose between two explanations. The English asks two separate questions about whether fees rose more and says neither could be answered.  
  Proposed fix: ブロック（トランザクションのまとまり）の空きが少ないとき、手数料はより大きく上がったのでしょうか。少数の大手マイナーがブロックの大半を作っていたときには、手数料はより大きく上がったのでしょうか。どちらの問いにも答えは出せませんでした。
- **F9** (critical, segment 23): 「ブロックの生成が 10% 遅い」 can be read as taking 10% longer to generate a block rather than generating 10% fewer blocks per day. 「高くなりました」 also reports a rise where the title states a comparison.  
  Proposed fix: ビットコインでは、一日あたりのブロック数が 10% 少なかったとき、典型的な手数料は約 36% 高かった
- **F10** (major, segment 29): 「データが残す範囲」 does not tell a Japanese reader that the thin lines show the uncertainty around the estimates.  
  Proposed fix: 棒はゼロから始まります。細い線は、推定の不確かさを示す範囲（95% 区間）です。
- **F11** (major, segment 34): 「データが残す範囲」 is not an intelligible description of the uncertainty shown by the thin lines.  
  Proposed fix: 細い線：推定の不確かさを示す範囲（95% 区間）。
- **F12** (critical, segment 35): 「95% の区間（私たちが確かだと考える範囲）」 makes the whole range sound certain as a separate claim. The English uses 95% to qualify the uncertainty shown by the lines.  
  Proposed fix: 細い線は、推定値の不確かさを表す 95% 区間を示します。
- **F13** (critical, segment 38): 「ブロックの生成が 10% 遅い」 can mean that a block took 10% longer to generate. The chart compares periods with 10% fewer blocks per day.  
  Proposed fix: 一日あたりのブロック数が 10% 少なかったとき、手数料率がどれだけ高かったか
- **F14** (critical, segment 48): 「ブロックが 10% 遅い」 does not identify the quantity that was 10% lower. 「ブロック全体にわたる典型的な値」 can also mean a value across the space within one block, rather than a typical value across multiple blocks.  
  Proposed fix: 動きがはるかに大きかったのは安い側です。一日あたりのブロック数が 10% 少なかったとき、安い側の手数料率は約 79% 高く、高い側では約 16% 高くなりました。ここでいう安い側とは、各ブロックで最も安い十分の一のスペースを区切る手数料率（平均ではなく境界値）を求め、複数のブロックにわたってその典型的な値を取ったものです。
- **F15** (critical, segment 49): Within the proposed explanation, 「最も低い入札が最初に外れるため」 states that the lowest offers are excluded first when space is scarce. The English says they may be.  
  Proposed fix: 一つの可能性は、スペースが足りないとき、最も低い手数料率を提示したトランザクションが最初にブロックに入れなくなることです。もしそうなら、誰も提示額を変えなくても、残ったトランザクションの手数料率は上がります。
- **F16** (major, segment 51): In the standalone chart title, 「遅く動いた 124 の二週間の期間」 does not say what moved slowly or how those periods were identified.  
  Proposed fix: ビットコインでは、一日あたりのブロック数が減った二週間単位の期間 124 回のうち、78 回で典型的な手数料が上がりました
- **F17** (major, segment 53): 「右にある点ほど、遅い期間です」 describes periods themselves as slow instead of explaining that rightward position represents a slower pace of block production.  
  Proposed fix: 右にある点ほど、前の期間と比べたブロックの生成ペースが遅かったことを示します。
- **F18** (major, segment 68): 「右にある点ほど、遅い期間です」 describes periods themselves as slow instead of explaining that rightward position represents a slower pace of block production.  
  Proposed fix: 右にある点ほど、前の期間と比べたブロックの生成ペースが遅かったことを示します。
- **F19** (major, segment 81): 「端の 3 ペア」 suggests that the three pairs are naturally at the edge, rather than that the chart draws them there.  
  Proposed fix: オレンジの線：平均的なパターン。3 ペアはグラフの端に表示しています。
- **F20** (critical, segment 82): 「（一日あたり）ブロックが遅く来た」 loses the explicit meaning ‘fewer blocks per day’. 「右上がりに並んでいます」 makes a tendency sound like a regular alignment, and 「約 36% 高くなります」 reads as a general rule rather than a fitted estimate for the periods studied.  
  Proposed fix: 冒頭は「<b>グラフの読み方：</b>右にある点ほど、前の期間と比べてブロックの生成ペースが落ち、一日あたりのブロック数が減ったことを示します。点の分布は全体として右上がりです。」とし、オレンジの線の説明は「オレンジの線は、価格の動きを考慮した別の推定です。この推定では、一日あたりのブロック数が 10% 少なかったとき、典型的な手数料率は約 36% 高くなっていました。」とします。
- **F21** (major, segment 87): 「入れる人の選別」 says that people are selected. The mechanism discussed is selection of transactions for inclusion in blocks.  
  Proposed fix: 入札、ブロックに入るトランザクションの選別、スペースの出し惜しみは、いずれもここで考えられる仕組みですが、どれも観察していません。
- **F22** (critical, segment 88): 「検定した年の中央付近より」 refers to the chronological middle of the years. The comparison is with the median full-block share over the study window, not with the share around the middle year.  
  Proposed fix: ブロックの空きが少ないとき（その期間の満杯ブロック比率が、調査対象年全体での期間ごとの比率の中央値を上回るとき）、効果は強かったのでしょうか。
- **F23** (major, segment 97): 「誰もまだ見ていない 2027年」 makes the year, rather than the data from it, the object of ‘seen’. 「見る前」 leaves that safeguard unclear.  
  Proposed fix: まだ誰も見ていない 2027年のデータを使う確認は、予定していますが、まだ実施していません。そのデータを見る前に、確認のルールを固定します。
- **F24** (major, segment 101): 「誰も見ていない 2027年の期間」 makes the periods themselves sound unseen rather than specifying that the planned test uses data no one has examined.  
  Proposed fix: まだ誰も見ていない 2027年の各期間のデータで検定しても、ブロックの生成ペースが落ちたときに手数料は上がるのでしょうか。
- **F25** (major, segment 102): 「それより上のトランザクションは何を提示」 leaves unclear that those transactions offer a rate above the floor, and that the question is how high their offers are.  
  Proposed fix: 手数料率が下限（観測された最低の手数料率）にあるとき、ブロックスペースはどれだけ使われずに残り、下限を上回るトランザクションはどの程度の手数料率を提示しているのでしょうか。
- **F26** (critical, segment 112): 「ほとんどが下限…にあり」 can be read as saying that nearly all middle-market fees were at the floor, rather than that the middle of the market was usually there. 「余地がほとんどなかった」 also makes ‘little room’ sound closer to no room.  
  Proposed fix: 市場の中ほどの手数料率は、下限（データで観測された最低の手数料率）にあることが多く、その水準では供給の変化に反応する余地が小さかったのかもしれません。これらの年は別に示し、関係を支持する証拠にも、否定する証拠にも用いません。
- **F27** (major, segment 133): 「効果が数えられる」 suggests counting effects. The threshold determines whether an effect is large enough to count as material.  
  Proposed fix: 「基準」とは、効果を実質的なものとみなすために、その効果が達する必要のある大きさです。
- **F28** (critical, segment 136): 「必要な最小標本」 drops eligibility from the minimum sample requirement. 「どの期間を調べる前にも」 can read as taking those steps before each period, rather than before inspecting any 2027 period at all.  
  Proposed fix: 一年用の実行スクリプト、条件を満たす標本の最小数、結果の読み方のルールについては、2027年の期間データを一つでも調べる前に、版を付け、テストし、タイムスタンプを付けます。凍結したスクリプトは、現状のままでは一年間だけを対象に実行できません。
- **F29** (major, segment 139): 「低い基準」 can be read as a lower decision threshold, not a lower starting value for a percentage change. This is also the first occurrence of the sat unit, in 「sat/vB」, without the required first-use gloss.  
  Proposed fix: ただし、出発点となる手数料率が低い場合、変化率が大きくても、sat/vB（仮想バイトあたりの sats。sat はビットコインの一億分の一）で表した変化幅や、総手数料の変化幅まで大きいとは限りません。
- **F30** (critical, segment 141): 「そのうち一部は、主に安い側に影響します」 states an effect as fact, whereas ‘can change … some of them mostly at the cheap end’ leaves it hypothetical. 「ブロックに入った手数料率」 also makes rates, rather than transactions, sound like what gets into a block.  
  Proposed fix: <b>検証していない代替説明：</b>ウォレットの手数料の既定値やその見直し、取引所のバッチ処理やサービスへの需要、手数料の引き上げ（fee-bumping）やパッケージの選択、SegWit のようなプロトコルの変更は、ブロックに入ったトランザクションの手数料率の分布や、ブロックに収まる量を変え得ます。そのうち一部は、主に安い側に影響する可能性があります。
- **F31** (critical, segment 153): 「一つとして数える」 can mean counting the unlabeled blocks as one block. The alternative assignment keeps all the blocks but attributes them to one miner.  
  Proposed fix: ラベルのないブロックは、一つずつ別のマイナーに割り当てる場合と、すべてを一人のマイナーに割り当てる場合の二通りで数えました。
- **F32** (major, segment 154): 「誰もまだ見ていない 2027年」 makes the year, rather than the data from it, the object of ‘seen’. 「見る前」 leaves that safeguard unclear.  
  Proposed fix: まだ誰も見ていない 2027年のデータを使う確認は、予定していますが、まだ実施していません。そのデータを見る前に、確認のルールを固定します。
- **F33** (critical, segment 158): 「より空きのグループ」 does not intelligibly identify which group receives a period exactly at the median. The English assigns it to the group with the lower full-block share.  
  Proposed fix: 満杯ブロック比率が中央値とちょうど同じ期間は、満杯ブロック比率が低い期間群に入れます。
- **F34** (critical, segment 197): 「中央値の傾き 2.9」 can be read as the median of a set of slopes rather than the magnitude of the slope estimated for the median fee rate. 「供給と手数料の反応が集中とともに強まる」 also fails to say what responds to what in the prediction.  
  Proposed fix: 「私たちが手数料率の中央値について推定した傾きの大きさ 2.9 は、この範囲を上回ります（その逆数の約 0.35 は算術上の値であり、識別された需要の弾力性ではありません）。」および「私たちは、その仕組みから導かれる予測の一つ、すなわち、マイニングプールの集中度が高いほど、ブロック供給の変化に対する手数料の反応が強くなるという予測を検定しましたが、結論は出ませんでした。」
- **F35** (major, segment 198): 「運用上の予測」 suggests a prediction about operations. The English describes a testable prediction derived from the capacity-restriction mechanism.  
  Proposed fix: 容量制限の仮説から導かれる検定可能な予測の一つ、すなわち、マイニングプールの集中度が高いほど手数料の反応が強くなるという予測を、二つの割り当てシナリオのもとで検定しました。その問いは未解決のままでした。
- **F36** (critical, segment 221): 「実際の二週間の期間が、それを大きく上回ったり下回ったり」 compares periods themselves with the target. The quantity plotted above and below the target is the actual number of blocks per day.  
  Proposed fix: ビットコインのルールは、一日 144 ブロック（トランザクションのまとまり）という一定のペースを目標としています。線は、実際の一日あたりのブロック数が、二週間単位で見るとその目標を大きく上回ることも、大きく下回ることもあったことを示します。
- **F37** (critical, segment 223): 「実際の二週間の期間が、それを大きく上回ったり下回ったり」 compares periods themselves with the target. The quantity plotted above and below the target is the actual number of blocks per day.  
  Proposed fix: ビットコインのルールは、一日 144 ブロック（トランザクションのまとまり）という一定のペースを目標としています。線は、実際の一日あたりのブロック数が、二週間単位で見るとその目標を大きく上回ることも、大きく下回ることもあったことを示します。
- **F38** (critical, segment 230): 「ブロックが 10% 遅く来た」 can refer to a 10% longer wait for blocks. The estimate is for a 10% lower number of blocks per day.  
  Proposed fix: 2016–2024年、一日あたりのブロック数が 10% 少なかったとき、典型的な（中央値の）手数料率は約 36% 高く、推定の範囲は 21% から 46% でした。
- **F39** (critical, segment 234): 「安い側の動きははるかに大きくなりました」 suggests that its movement grew over time, rather than that it moved more than the other parts of the market. 「ブロックが 10% 遅く来た」 can also be read as a change in waiting time, not blocks per day.  
  Proposed fix: 手数料率の上昇幅は、安い側のほうがはるかに大きくなっていました。一日あたりのブロック数が 10% 少なかったとき、手数料率は安い側で約 79% 高く（範囲は 46% から 104%）、中央で約 36% 高く、高い側で約 16% 高くなっていました（範囲は 8% から 24%）。
- **F40** (critical, segment 235): 「最初に押し出され」 presents exclusion as what happens whenever space is scarce within the proposed explanation. The English says the lowest offers may be left out first; it does not describe transactions being removed from blocks.  
  Proposed fix: 一つの可能性は、スペースが足りないとき、最も低い手数料率を提示したトランザクションが真っ先にブロックに入れなくなることです。もしそうなら、誰も提示額を変えなくても、残ったトランザクションの手数料率は上がります。
- **F41** (critical, segment 239): 「反応はむしろ弱かったのです」 drops ‘if anything’ and turns the direction of the estimates into an unqualified finding.  
  Proposed fix: どちらの測り方でも、推定値はスペース制限の予測とは逆向きでした。マイニングの集中度が高いとき、推定上の反応はどちらかといえば弱い方向でした。
- **F42** (major, segment 240): The standalone chart title drops Bitcoin. 「ブロックがより満杯でも」 also makes the wording read like a concession rather than a comparison by how full the blocks were.  
  Proposed fix: ビットコインでは、ブロックの空きが少ないときに手数料がより大きく上がったかどうかは、はっきりしませんでした
- **F43** (critical, segment 241): 「手数料の上昇がより大きい」 compares the size of fee increases. This caption says ‘higher fees’, a comparison of levels.  
  Proposed fix: ブロックは、ビットコインのトランザクションのまとまりです。ブロックの空きが少ないときに手数料が高かったかどうかは、はっきりしませんでした。
- **F44** (major, segment 245): 「大手マイナー群（下限）」 sounds like a set of individual large miners and a literal lower bound for that set. The row concerns concentration in large mining pools under a lower-bound assignment scenario.  
  Proposed fix: 大規模なマイニングプールへの集中（下限シナリオ）
- **F45** (major, segment 246): 「大手マイナー群（上限）」 sounds like a set of individual large miners and a literal upper bound for that set. The row concerns concentration in large mining pools under an upper-bound assignment scenario.  
  Proposed fix: 大規模なマイニングプールへの集中（上限シナリオ）
- **F46** (major, segment 251): 「大手マイナー群（下限）」 misidentifies the concentration scenario as a group of individual large miners.  
  Proposed fix: 大規模なマイニングプールへの集中（下限シナリオ）
- **F47** (major, segment 252): 「大手マイナー群（上限）」 misidentifies the concentration scenario as a group of individual large miners.  
  Proposed fix: 大規模なマイニングプールへの集中（上限シナリオ）
- **F48** (critical, segment 254): 「上限の尺度は完全にゼロより右」「下限の尺度はゼロをまたぐ」 assign these properties to the measures themselves. It is the uncertainty interval under each scenario that lies to the right of zero or crosses it.  
  Proposed fix: 上限シナリオの区間は全体がゼロより右にあります（反応が弱くなる方向で、スペース制限の予測とは逆です）。一方、下限シナリオの区間はゼロをまたぐため、この問いも未解決のままです。
- **F49** (major, segment 261): 「大手マイナー群（下限）」 misidentifies the concentration scenario as a group of individual large miners.  
  Proposed fix: 大規模なマイニングプールへの集中（下限シナリオ）
- **F50** (major, segment 263): 「大手マイナー群（上限）」 misidentifies the concentration scenario as a group of individual large miners.  
  Proposed fix: 大規模なマイニングプールへの集中（上限シナリオ）
- **F51** (critical, segment 271): 「ブロックが遅いほど、手数料は高い」 turns a chart label for a historical association into a present-tense generalization.  
  Proposed fix: <b>ブロックの生成ペースが遅かったとき、手数料は高くなっていました。</b>
- **F52** (critical, segment 273): 「測定された価格への反応」 means a response to a price that was measured. The English says the study did not measure a response of the price itself.  
  Proposed fix: これはブロックスペースが希少であることと整合的ですが、この研究が示すのは関連であり、因果関係を示したり、価格の反応を測定したりしたものではありません。
- **F53** (major, segment 274): 「入れる人の選別」 converts selection of transactions for block inclusion into screening of people.  
  Proposed fix: 入札、ブロックに入るトランザクションの選別、スペースの出し惜しみは、いずれもここで考えられる仕組みですが、どれも観察していません。

## Could not verify

- The official titles and exact Japanese headings on linked pages were not supplied, so I could not check those cross-references against their destinations.
- In segments 87 and 275, ‘the two’ could refer to mining and demand or to block supply and fees. Segment 275 makes the latter explicit; the intended antecedent cannot be verified from the wording alone.
