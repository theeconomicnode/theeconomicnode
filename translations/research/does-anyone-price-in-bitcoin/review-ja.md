# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `eeecc3ed76096c5301371bceff790caa93f9bae1e27ce268ae94f98a5d214253`; 30190 tokens in, 19640 out; about $0.13.

## Verdict

Only after the fixes below. The Japanese generally preserves the distinction between measured rounding and evidence about pricing, but several passages blur what was measured, what was opened before testing, or what the statistical comparison establishes. The transaction-output term and the required Japanese register also need consistent application.

## Findings

- **F1** (minor, segment 1): 「価格を付ける人はいるのか？」 uses a plain-form question rather than the required polite register. The same title recurs in segment 4.  
  Proposed fix: In segments 1 and 4: 「ビットコイン建てで価格を付ける人はいますか？」
- **F2** (minor, segment 2): 「小口のビットコイン金額は今、ドルで切りのいい額か、ビットコインで切りのいい額か。」 uses a compressed noun phrase and plain-form questions.  
  Proposed fix: 「小口のビットコインの金額は今、ドルで切りのいい金額ですか、それともビットコインで切りのいい金額ですか？」
- **F3** (minor, segment 5): 「使われているのか？」 and 「切りがいいのか」 switch out of the required polite register in direct questions addressed to the reader.  
  Proposed fix: 「<b>読者の問い：ビットコインは実際にお金として使われていますか？</b> この研究では、その問いを考える手がかりとなる一面を調べます。人々が小口の金額を送るとき、その金額はドルではなくビットコインで切りがいいのでしょうか、それともドルで切りがいいのでしょうか？」 Replace the final question with the neutral, nonexclusive wording 「人々が小口の金額を送るとき、その金額はビットコインで切りがいいのでしょうか、それともドルで切りがいいのでしょうか？」
- **F4** (critical, segment 6): 「切りのいいものが増えている」 can mean that the absolute number is increasing. The English is about whether small amounts are increasingly likely to be round in bitcoin.  
  Proposed fix: <b>ブロックチェーンを見る限り、小口の金額のうち、ビットコインで切りのいいものの割合が高まっている兆しはほとんどありません。</b>
- **F5** (major, segment 8): 「二回目のスキャンで生成されたデータ」 does not identify what was opened as specifically as “the second scan’s outputs.” These are scan results, not the underlying blockchain data or individual transaction outputs. The same wording recurs in segments 18 and 119.  
  Proposed fix: In segments 8, 18 and 119, use 「二回目のスキャンの出力結果を開く前に」. In segment 8, write the full sentence as 「検定内容は、二回目のスキャンの出力結果を開く前に文書化し、ビットコイン上でタイムスタンプを付けたうえで、検定を一回だけ実行しました。」
- **F6** (minor, segment 8): 「2023–24 年はどちらが上回ったか判定できませんでした」 conveys the right sense, but does not reuse the defined table status 「優劣判定なし」 from segments 149, 186 and 189. “Tied” is a classification here, not equality of the shares.  
  Proposed fix: 「平穏日には、シンプルなトランザクションで 2020–22 年にもドルが上回り、2023–24 年はいずれも『優劣判定なし』でした。」
- **F7** (minor, segment 9): The fixed term for a transaction output is 「出力（アウトプット）」, as used in segment 6. Bare 「出力」 and compounds such as 「小口出力」 or 「トランザクション出力」 depart from it. This recurs in segments 9, 16, 18, 21, 23–25, 27, 31–34, 37, 39, 41, 43–44, 50, 52–53, 55–57, 61, 68, 70, 74–76, 88–89, 91, 97, 101, 104–107, 110–112, 127, 133, 142, 149, 198, 200, 211, 214, 216 and 218–220.  
  Proposed fix: In those segments, use 「出力（アウトプット）」 wherever the referent is a transaction output. In compounds, use forms such as 「小口の出力（アウトプット）」「トランザクションの出力（アウトプット）」「おつりの出力（アウトプット）」「トークン出力（アウトプット）」. In segment 31, use 「<dfn>出力（アウトプット）</dfn>」. Do not apply the transaction-output term to scan results or generated research artefacts.
- **F8** (minor, segment 10): 「この研究の層」 reads like a literal reference to physical layers rather than an accessibility label for the study’s organization.  
  Proposed fix: 「この研究の各層」
- **F9** (minor, segment 13): 「ひと言で」 means “in a word” or “briefly,” rather than specifying one sentence.  
  Proposed fix: 「知見を一文で」
- **F10** (major, segment 14): 「ビットコインの主要な単位」 can refer to bitcoin’s denominations generally rather than its main criterion for a round amount. The translation also splits the promised single sentence into three.  
  Proposed fix: <b>人々が少額のビットコインを送るとき、今では、ビットコインで切りがいいとする主要な基準に当てはまる金額よりもドルで切りのいい金額のほうが多く、これは主に、ビットコインで切りのいい金額が十年前よりずっと珍しくなったためですが、より細かい基準では、今もビットコインで切りのいい金額のほうが多くなっています。</b>
- **F11** (major, segment 18): 「ドル建ての規模」 can suggest amounts denominated in dollars. The study groups outputs by their value when converted to dollars; it does not establish the denomination in which they were set.  
  Proposed fix: 「出力（アウトプット）は、トランザクションの形状とドル換算額の大きさで分けます。」
- **F12** (major, segment 18): 「低いままです」 describes a level as remaining low. In context, “it stays down” says that the decline relative to the earlier period persists under the alternative specifications.  
  Proposed fix: 「2015 年のスパムの月を除いても、期間を 2016 年から始めても（いずれも事前登録済み）、また、トークン出力（アウトプット）に関する探索的な分母の感度分析でも、この低下は見られます。」
- **F13** (minor, segment 22): 「2015–19 年の平均が 21.5%、2022–26 年が 6.7%」 explicitly calls only the first figure an average. The English applies “averaged” to both periods.  
  Proposed fix: 「1,000 sats の整数倍である割合は、2015–19 年には平均 21.5%、2022–26 年には平均 6.7% でした。」
- **F14** (minor, segment 27): 「目盛は小さな数値を引き伸ばし」 suggests that the numerical values themselves are stretched, rather than that the scale gives smaller values more room on the chart.  
  Proposed fix: 「小さな値の間隔を広げた目盛なので、三本の線がすべて見えるようになっています。」
- **F15** (minor, segment 29): 「確認のための実行」 is a literal rendering that reads like an informal check rather than the confirmatory analysis run. It recurs in segments 37 and 220.  
  Proposed fix: In segment 29 use 「出典：The Economic Node、2026年12月10日に実施した確認分析。」; in segment 37 use 「出典：The Economic Node の確認分析。」; in segment 220 use 「確認分析を実行する前に」.
- **F16** (minor, segment 31): 「その金額がどの通貨で切りがいいのかを問いました」 reads as if the authors posed a question rather than checked each output. 「一億分の一」 also uses the numeric unit the glossary excludes.  
  Proposed fix: 「そこで私たちはビットコインの歴史上のすべてのブロックを調べ、各<dfn>出力（アウトプット）</dfn>（トランザクションが生み出すコイン）について、その金額がどの通貨で切りがいいかを調べました。ビットコインの金額は <dfn>sats</dfn> で数えます。1 sat は 1 BTC の 100,000,000 分の1です。」
- **F17** (major, segment 33): 「ドルより」 makes the first comparison explicit where the English headline leaves its comparator implicit. 「ドルで切りがいいものが優勢」 also reads more categorically than “lean to dollars,” especially given the finer bitcoin measure.  
  Proposed fix: 「大口の出力（アウトプット）はビットコインで切りがいいことが多く、小口ではドル寄りです」
- **F18** (minor, segment 35): 「塗りつぶしのオレンジ」 names a color rather than clearly identifying the solid bar.  
  Proposed fix: 「オレンジ色の塗りつぶしの棒は 10,000 sats の整数倍を示し、色の薄い棒は 1,000 sats の整数倍も数えます。」
- **F19** (minor, segment 37): 「154.5 百万個」 uses a Japanese scale unit rather than keeping the English numeric convention specified by the glossary. The same issue occurs in segment 211 (「60.0 百万件」), segment 218 (「1.28 十億個」), and segment 219 (「187 百万件」).  
  Proposed fix: Keep the source number forms and identify the counted objects: segment 37 「シンプルなトランザクションの出力（アウトプット）154.5 million 件」; segment 211 「年間 60.0 million 件」; segment 218 「金額がゼロではない出力（アウトプット）約 1.28 billion 件」; segment 219 「約 187 million 件の送金」.
- **F20** (minor, segment 39): 「本物だがもろい証拠」 sounds like a claim about authenticity and physical fragility. Here the evidence is real but not robust. 「一つの見出しの数値」 can also be read as a number literally printed in a heading.  
  Proposed fix: 「チェーン上には、人々がどの通貨を基準に金額を考えているかについて実際に証拠がありますが、その証拠は頑健ではありません。主要な数値を一つだけ見ると、答えがどれほど定義に左右されるかが見えなくなることがあります。」
- **F21** (minor, segment 43): 「±1% の帯」 drops “our,” and 「ボラティリティはドルの切りのよさを隠し」 obscures the point that the study misses some qualifying amounts.  
  Proposed fix: 「ビットコインの価格が一日のうちに変動すると、ちょうど 50 ドルと入力された支払いが、集計に使う ±1% の帯から外れて数えられないことがあります。そのため、価格変動によってドルで切りのいい金額が見逃されます。また、変動の大きさは年によって異なります。」
- **F22** (critical, segment 46): 「最も穏やかな日で 5.5%、最も変動の大きい日で 1.2%」 can attach each percentage to a single extreme day. The figures refer to groups of days.  
  Proposed fix: 「平穏日のほうがドルの割合は大幅に高く、2025 年には、値動きが最も小さい日をまとめたグループで 5.5%、最も大きい日をまとめたグループで 1.2% でした。」
- **F23** (major, segment 46): 「変動の大きい日にやや上がり」 can read as a change over time, while 「活動そのものも異なります」 can suggest that the study established a behavioural change. The comparison is between day groups with different activity.  
  Proposed fix: 「ビットコインの割合も、変動の大きい日のほうがやや高く、1.9% に対して 2.8% でした。平穏日と変動の大きい日では、検出されやすさだけでなく、含まれる活動の構成も異なります。」
- **F24** (major, segment 49): 「誰かが頭の中で考えている通貨」 can refer to a currency someone is thinking about. “The currency anyone thinks in” means the currency they use as the basis for thinking about amounts.  
  Proposed fix: 「金額がどの通貨で切りがいいかを見ても、価格も、人々が金額を考える際に基準とする通貨も、貨幣の発展段階も特定できません。」
- **F25** (critical, segment 57): 「このデータではそれを特定できません」 leaves it unclear what the data cannot identify: the timing, the protocols, or the outputs associated with them. The limitation concerns identifying token-related outputs.  
  Proposed fix: 「増加の時期はトークンプロトコルによるものという見方と整合しますが、このデータでは、どの出力（アウトプット）がトークン関連なのかは特定できません。」
- **F26** (major, segment 60): 「計算単位になることに否定的な材料」 reads like a negative judgment about bitcoin becoming a unit of account. The English describes evidence pointing against that development.  
  Proposed fix: 「これは、ビットコインが計算単位になりつつあるという見方に反する材料でした。」
- **F27** (minor, segment 66): 「よくある質問」 adds a claim that these questions are frequently asked.  
  Proposed fix: 「質問」
- **F28** (minor, segment 67): 「使われているのか？」 and the corresponding plain-form FAQ questions in segments 69, 71, 73, 75 and 77 are outside the required polite register. The direct questions in segments 56 and 63 have the same issue.  
  Proposed fix: 56: 「<b>ドルが上回ったのはいつですか？</b>」; 63: 「金額に応じて尺度が変わるビットコインの検定でも、同じ傾向が見えるのでしょうか？ 定期的な支払いの金額はドルと sats のどちらで固定されているのでしょうか？」; 67: 「ビットコインは計算単位として使われていますか？」; 69: 「金額がどの通貨で切りがいいかは、どうやって分かりますか？」; 71: 「なぜビットコインについて二つの刻みで結果を報告するのですか？」; 73: 「送金した人を特定しますか？」; 75: 「大口の出力（アウトプット）では、なぜ切りのよさの傾向が違うのですか？」; 77: 「これらの数値は変わりますか？」
- **F29** (minor, segment 68): 「オンチェーンの小口出力ではその兆しはほとんどありません」 retains the hedge but leaves out the ledger as the source showing little sign of it.  
  Proposed fix: 「この一つの指標で見る限り、台帳上の小口の出力（アウトプット）には、その兆しがほとんど見られません。」
- **F30** (critical, segment 70): 「出力を、偶然そこに入ると見込まれる数を差し引いたうえで、ドルで切りがいいと数えます」 conflates tagging individual outputs with subtracting an expected count. The chance correction operates on the aggregate count.  
  Proposed fix: 「その日の終値で換算した金額が、切りのいいドル額（1、2、2.5、5 のいずれかに 10ⁿ を掛けたドル額）の 1% 以内にある出力（アウトプット）を数え、その件数から、偶然その範囲に入ると見込まれる件数を差し引きます。」
- **F31** (minor, segment 76): 「大口出力では決してありません」 leaves the predicate implicit in a way that can sound like a denial that the outputs are large, rather than a statement that they never fall below the grid.  
  Proposed fix: 「小口の出力（アウトプット）の金額は 10,000 sats の刻みを下回ることがありますが、大口の出力（アウトプット）がこの刻みを下回ることはありません。」
- **F32** (major, segment 78): 「必要なら」 adds a condition not stated in the English. 「照合」 can also imply a check for exact agreement rather than a comparison.  
  Proposed fix: 「毎週のチェックでは、公開した数値を新しいブロックと比較し、この研究を再評価の対象として記録します。」
- **F33** (minor, segment 81): 「私たちの研究の進め方を初めてご覧になりますか？」 reads as a question about physically viewing the process, not whether the reader is new to it.  
  Proposed fix: <b>私たちの研究の進め方をまだご存じない方へ</b> <a href="/methods/notes/why-we-timestamp-protocols/">結果を見る前に検定にタイムスタンプを付ける理由をお読みください。</a>
- **F34** (minor, segment 82): 「研究の進め方を見る。」 is a plain-form sentence where the English directly invites the reader to view the methods. Segment 83 has the same issue in 「研究を探す。」 and 「ほかの研究や知見を見る。」  
  Proposed fix: 82: 「<b>研究の進め方をご覧ください。</b>」. 83: 「<b>ほかの研究もご覧ください。</b> <a href="/research/">研究登録簿で、ほかの研究や知見をご覧いただけます。</a>」
- **F35** (major, segment 89): 「それを分ける手段はありません」 can be read as an unrestricted claim that change outputs cannot be distinguished by any method. The statement concerns what this study’s data and classification distinguish.  
  Proposed fix: 「おつりの出力（アウトプット）も含まれます。この集計では、おつりの出力（アウトプット）をほかの出力（アウトプット）と区別できません。」
- **F36** (minor, segment 95): 「二番目の情報源」 implies a ranked or ordered source. The English simply says the calm-day classification uses another source.  
  Proposed fix: 「平穏日は、別の情報源である Kraken XBTUSD の日次高値と安値を使って分類します。」
- **F37** (major, segment 101): 「同じ形状・規模・年」 leaves open whether the denominator is limited to outputs of the same exact amount, rather than all eligible outputs in the same size class.  
  Proposed fix: 「件数を、同じトランザクション形状・規模区分・年に属する集計対象の出力（アウトプット）の総件数で割った値」
- **F38** (minor, segment 103): 「慎重に比べる場合に限り、できます」 is a visibly literal rendering. The condition is that any comparison be made with care.  
  Proposed fix: 「比較するには注意が必要です。二つの検定は仕組みが異なり、偏りは両方向に働きます。」
- **F39** (critical, segment 104): In 「10,000 sats 未満の出力（価格が 100,000 ドルのとき約 10 ドル）」, the parenthesis can make about $10 sound like the value of the excluded outputs. It is the dollar equivalent of the 10,000-sat threshold.  
  Proposed fix: 「金額が 10,000 sats（価格が 100,000 ドルのとき約 10 ドル）未満の出力（アウトプット）は、この基準をまったく満たせません。」
- **F40** (critical, segment 107): 「0.01%、… 0.1% を差し引く」 does not state what the percentages are subtracted from and can read as a relative reduction. The protocol subtracts the stipulated chance shares from the observed shares. 「偶然の背景」 and 「生の値」 also obscure the corrected-versus-raw distinction.  
  Proposed fix: 「ドルの数値は偶然の一致として見込まれる分を差し引いた正味の値ですが、ビットコインの数値は補正前の値です。プロトコルでは偶然の一致が一様に生じると仮定し、観測された割合から、10,000 sats の基準では 0.01%、1,000 sats の基準では 0.1% を差し引きます。この補正で結果が逆転することはありませんが、2026 年に 1,000 sats の整数倍の割合がドルの割合を上回る幅は 0.03 パーセントポイントに縮まります。」
- **F41** (major, segment 108): 「人々の勘定の仕方」 can refer to arithmetic or bookkeeping practices. In context, “how people count” means which currency they use as the basis for amounts.  
  Proposed fix: 「だからこそ、主要な数値と並べて 1,000 sats の結果も示し、ドルの優位は、人々がどの通貨を基準に金額を考えているかについての確定した事実ではなく、測定された傾向として記述しています。」
- **F42** (critical, segment 110): 「偶然の帯の幅は近傍帯の 1.933 倍」 does not distinguish the combined width of the chance bands from the width of one band.  
  Proposed fix: 「対数尺度で見ると、偶然の一致を見積もる各帯の合計幅は、近傍帯の 1.933 倍で、ちょうど 2 倍ではありません。」
- **F43** (major, segment 111): 「出力で重み付けした系列」 can suggest weighting by the amounts of the outputs. “Output-weighted” here means weighting by the number of outputs, which is why repeated automated activity can dominate.  
  Proposed fix: 「出力（アウトプット）の件数で重み付けした系列では、繰り返される自動化された活動が大きな比重を占めることがあります。」
- **F44** (major, segment 112): 「ドルの生の割合」 and 「近傍から背景の半分を引いたもの」 do not clearly name the quantities being subtracted. It is half the share in the chance bands, not half their width or half of an undefined background.  
  Proposed fix: 「<b>ドルの補正前の割合。</b>シンプルなトランザクションの小口の出力（アウトプット）について、切りのいいドル額の ±1% 以内に入る割合、3–5% 離れた帯に入る割合、そしてこのページで使う正味の割合（近傍帯に入る割合から、偶然の一致を見積もる帯に入る割合の半分を差し引いた値）を示します。」
- **F45** (minor, segment 115): 「偶然の帯」 reads as though the bands themselves were chosen at random, rather than being used to estimate chance matches.  
  Proposed fix: 「偶然の一致を見積もる帯」
- **F46** (minor, segment 117): 「十二月9日」 mixes kanji and Arabic numerals contrary to the glossary’s date format. The same issue occurs in segment 193 (「十二月8日」) and segment 207 (「七月〜9月」).  
  Proposed fix: 117: 「2026年（12月9日まで）」; 193: 「2026年（12月8日まで）」; 207: 「初期の期間から2015年7月〜9月を除外（2015年のフラッド攻撃）」.
- **F47** (minor, segment 133): 「バッチ形状とシンプルなトランザクションの比較」 puts a shape and a transaction class on opposite sides of the comparison. The comparison is between outputs in two transaction classes.  
  Proposed fix: 「小口の出力（アウトプット）：バッチ形状のトランザクションとシンプルなトランザクションの比較（報告のみ、合否判定なし）」
- **F48** (critical, segment 147): 「割合の低下…は凍結した検定ではなく」 treats the decline itself as though it could be a test. The limitation is that the decline at this level was not the subject of a frozen test and is descriptive only.  
  Proposed fix: 「10,000 sats の整数倍の割合の低下（2015–19 年の 16.24% に対し 2022–26 年は 2.99%）は、凍結した検定の対象ではなく、記述的な結果にすぎません。」
- **F49** (major, segment 149): 「交差年には影響しません」 leaves its subject implicit after a clause about 2014. The intended point is that the missing days cannot affect the crossover year.  
  Proposed fix: 「Kraken のファイルには 2014 年の日付が十日分欠けていますが、2014 年はビットコインが約 28 パーセントポイント上回っているため、この欠測は交差年に影響しません。」
- **F50** (critical, segment 153): 「10,000 sats で切りがいい」 does not clearly label the exact-multiple criterion and can suggest rounding to the nearest 10,000 sats. Segment 200 uses the same imprecise construction at 1,000 sats.  
  Proposed fix: 153: 「10,000 sats の整数倍」. 200: 「各行は、初期の期間に 1,000 sats の整数倍だった小口の出力（アウトプット）の割合を、2022–26 年の同じ割合と比べたものです。」
- **F51** (major, segment 213): 「グループが空になった」 reads as a claim that there may have been no simple transactions left. In context, “emptied” refers to exchange activity dropping out of the simple group as exchanges moved to batch transactions.  
  Proposed fix: 「取引所がバッチ型のトランザクションに移行し、取引所の活動がシンプルなトランザクションのグループから抜け落ちた可能性を考慮して、統合を除くすべての形状をまとめたものです。」
- **F52** (critical, segment 218): 「ビットコインの整数枚の金額は…下がりました」 makes the amount the thing that fell. The figures refer to the share of outputs whose amounts were whole bitcoins.  
  Proposed fix: 「金額がビットコインの整数単位だった出力（アウトプット）の割合は、2012 年の約 10% から、2019 年以降は約 0.6% に下がりました。」
- **F53** (minor, segment 218): In 「金額の減少はこれと一致します」, 「これ」 can point to the immediately preceding fiat-payment hypothesis rather than the prior study’s observed trend.  
  Proposed fix: 「私たちが確認した、ビットコインで切りのいい金額の減少は、この先行研究がビットコイン側で示した傾向と一致します。」
- **F54** (minor, segment 219): 「Kappos らによる共著」 is unnatural and turns the author reference into an awkward label for a jointly written work. It recurs in segment 242.  
  Proposed fix: 219: 「Kappos ら（2024、arXiv 2403.00523）によるアドレスクラスタリング手法の研究は、…という前提から出発しています。」 242: 「Kappos ら（2024）」.
- **F55** (major, segment 220): 「平穏日のチェックを行います」 reads as a current or future procedure. The English lists a check already performed as part of this study.  
  Proposed fix: 「価格変動の影響を確かめるために、平穏日のチェックも行いました。」
- **F56** (major, segment 221): 「店舗の価格」 can narrow “merchant price” to shop or storefront prices. The disclosure applies to merchant price data generally.  
  Proposed fix: 「誰が金額を設定しているかは特定しておらず、販売業者の価格や請求書のデータもありません。検定したのはドルとビットコインの比較だけです。」
- **F57** (minor, segment 249): 「ライセンスを付け直せるものではありません」 can sound like a technical obstacle. “Not ours to relicense” is a disclosure about permissions.  
  Proposed fix: 「次の二つの価格系列について、私たちには別のライセンスを付与する権限がありません。」
- **F58** (major, segment 250): 「修正のチェック」 can mean a check of the amendment itself. Here the number is tied to a check specified in the amendment.  
  Proposed fix: 「このページのすべての数値は、凍結した検定、修正で定めたチェック、または探索的と明示した計算のいずれかに結び付いています。」

## Could not verify

- Segment 33 does not explicitly state what “more often” compares large outputs with. The proposed wording preserves the implicit comparison rather than choosing a comparator.
