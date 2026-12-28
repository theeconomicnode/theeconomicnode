# Translation review: /ja/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e70b0a9dc3509072a94497f236755f9512238e8bc5b85ba4246a69b2cebfb4ce`; 27121 tokens in, 14290 out; about $0.10.

## Verdict

Only after the fixes below. Six linked study titles lack the required Japanese rendering. The translation also obscures several measured quantities and comparisons, including the fee-share comparison, the calculation of blocks per day, and the distinction between an annualized rate and a rate calculated separately for each year.

## Findings

- **F1** (major, segment 8): The link displays only “On Bitcoin, small coins carry far more fees than value.” The Japanese title is missing, and the first use of “coin” needs the glossary’s explanation so readers do not take it to mean a whole bitcoin.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [ビットコインでは、少額のコイン（ビットコインの個別のまとまり）に割り当てられる手数料の割合は、金額で見た割合を大きく上回ります]</a>
- **F2** (critical, segment 9): “その割合より多くの手数料” hides the comparison between two shares: the share of fees assigned to these coins and their share of value. “負担しています” also makes the coins sound like fee payers rather than units to which the study assigns fees.  
  Proposed fix: <strong>問い。</strong>ビットコインでは、0.01ビットコイン未満のコインに割り当てられる手数料の割合は、そのコインが金額全体に占める割合を上回りますか。
- **F3** (critical, segment 10): “使われたトランザクションの出力” can attach “used” to the transaction rather than the output, changing what qualifies for measurement. It also lacks the first-use explanation that an output being spent does not necessarily mean a payment.  
  Proposed fix: <strong>測定するもの。</strong>トランザクションの出力（アウトプット）のうち、使われたものをコインとして金額の区分ごとに集計します。ここで「使われた」とは、後続のトランザクションで移されたことで、支払いとは限りません。各トランザクションの手数料は、そのトランザクションで使われたコインに、それぞれの金額に比例して割り当てます。暦年ごとに比率を一つ算出します。
- **F4** (major, segment 32): “Do bigger Bitcoin coins have locks with more keys?” is left in English without the required Japanese title.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [ビットコインでは、金額の大きいコインほど、移動の条件として指定される鍵の数が多いのでしょうか]</a>
- **F5** (major, segment 33): In the standalone question, “大きなコイン” can suggest physically large coins. “複数の鍵を指定するロックを持つ” also leaves unclear that the lock sets conditions on moving the coin.  
  Proposed fix: <strong>問い。</strong>ビットコインでは、金額の大きいコインほど、移動の条件に複数の鍵が指定されていることが多いですか。
- **F6** (major, segment 34): “コインの大きさの区分” does not identify the measured size as the coin’s bitcoin amount; in a sentence about transaction inputs it can be read as a data-size category.  
  Proposed fix: <strong>測定するもの。</strong>入力が一つだけのトランザクション（コインを一つだけ使うトランザクション）の入力を、コインの金額の区分と期間ごとに集計します。
- **F7** (major, segment 64): “マルチシグのロックに見られる大きさのパターン” can refer to the size of the locks themselves. The question is about the pattern across coin amounts.  
  Proposed fix: ビットコインでマルチシグのロックが見られる割合には、コインの金額によって違いがあります。その違いのうち、取引所など、多くの人のコインを預かるサービスに由来する分はどれくらいですか。
- **F8** (major, segment 66): “Bitcoin&#x27;s miners could slow it down together. Did they?” is left in English without the required Japanese title. The Japanese needs to preserve the distinction between what miners could do and what they actually did.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [ビットコインのマイナーが足並みをそろえれば、ビットコインの進行を遅らせることは可能でした。実際にそうしたのでしょうか]</a>
- **F9** (major, segment 67): “本来より遅い時刻を持っていますか” can be read as asking whether the blocks themselves came late. The question is whether they carry a later recorded time.  
  Proposed fix: <strong>問い。</strong>難易度調整までの二週間の終わり近くに作られたブロックには、本来よりも後の時刻が記録されていますか。
- **F10** (major, segment 87): “ブロックやタイムスタンプの時刻を変えていますか” asks whether the pools change times, which suggests editing a time already set. The English asks about differences in when pools make blocks or what times they record.  
  Proposed fix: 二週間ごとの難易度調整の前後で、個々のマイニングプールがブロックを作るタイミングや、ブロックに記録する時刻には、ネットワーク全体の平均では見えない違いがありますか。
- **F11** (major, segment 90): “Bitcoin sometimes ran slow. Did its fees go up when it did?” is left in English without the required Japanese title.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [ビットコインでブロックが作られる頻度が下がったとき、手数料は上がったのでしょうか]</a>
- **F12** (critical, segment 92): “第10、第50、第90パーセンタイルの手数料率…の期間ごとの中央値” does not clearly say that a separate median is calculated for each percentile across blocks. “連続する期間の対数の変化” leaves it unclear that the log changes are changes in the measured values between consecutive periods. The first occurrence of “sats” also lacks the required unit definition.  
  Proposed fix: <strong>測定するもの。</strong>2,016ブロックがそろった難易度期間を対象に、一日あたりのブロック数を測ります。各ブロックのすべてのトランザクションを対象に、手数料率の第10、第50、第90パーセンタイルを求め、パーセンタイルごとに、同じ期間内のブロック間で中央値を取ります。手数料率の単位は仮想バイトあたりのsatsで、satはビットコインの一億分の一です。隣り合う難易度期間の指標値の対数差も求めます。
- **F13** (critical, segment 93): “手数料の下限” can mean a minimum total fee or a rule requiring one. The later definition identifies the floor as the lowest observed fee rate.  
  Proposed fix: <strong>期間。</strong>2016–2024年（検証期間）。2025–26年は、観測された最低手数料率の記述のみ。
- **F14** (critical, segment 103): “最初から最後のブロックのタイムスタンプまでの日数” names the endpoint timestamp but not the starting timestamp. Both endpoints of the denominator are block timestamps.  
  Proposed fix: 一日あたりのブロック数：2,015区間 ÷ 最初のブロックと最後のブロックのタイムスタンプの差（日数）
- **F15** (critical, segment 115): “各ブロックの第10、第50、第90パーセンタイルの手数料率の中央値” can be read as one median of the three percentile values. The median is taken across blocks separately for each percentile.  
  Proposed fix: トランザクションが二つ以上あるブロックを対象に、各ブロックで第10、第50、第90パーセンタイルの手数料率を求めます。パーセンタイルごとに同じ期間内のブロック間で中央値を取ります。単位は仮想バイトあたりのsatsです。
- **F16** (critical, segment 117): “各ブロックの第10、第50、第90パーセンタイルの手数料率の中央値” can be read as one median of the three percentile values. The median is taken across blocks separately for each percentile.  
  Proposed fix: トランザクションが二つ以上あるブロックを対象に、各ブロックで第10、第50、第90パーセンタイルの手数料率を求めます。パーセンタイルごとに同じ期間内のブロック間で中央値を取ります。単位は仮想バイトあたりのsatsです。
- **F17** (critical, segment 119): “各ブロックの第10、第50、第90パーセンタイルの手数料率の中央値” can be read as one median of the three percentile values. The median is taken across blocks separately for each percentile.  
  Proposed fix: トランザクションが二つ以上あるブロックを対象に、各ブロックで第10、第50、第90パーセンタイルの手数料率を求めます。パーセンタイルごとに同じ期間内のブロック間で中央値を取ります。単位は仮想バイトあたりのsatsです。
- **F18** (major, segment 121): “ブロックが遅くなる” can mean that an individual block is delayed or takes longer to process. The test concerns how often blocks are produced.  
  Proposed fix: まだ誰も見ていない2027年の難易度期間のデータで検証しても、ブロックが作られる頻度が下がったときに、やはり手数料は上がりますか。
- **F19** (critical, segment 122): “手数料が下限…にある” substitutes a fee amount for a fee rate. “それを上回るトランザクション” then compares the transactions themselves, rather than their fee rates, with the floor.  
  Proposed fix: 手数料率が下限（観測された最も低い手数料率）にあるとき、ブロックスペースはどれくらい使われずに残りますか。また、下限を上回るトランザクションでは、どの程度の手数料率が提示されていますか。
- **F20** (major, segment 124): “In 2014–25, big coins were spent more, but less so lately” is left in English without the required Japanese title. The Japanese title also needs to name Bitcoin and distinguish spending frequency from the amount spent.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25年、ビットコインでは金額の大きいコインのほうが頻繁に使われましたが、最近はその差が縮まりました]</a>
- **F21** (major, segment 126): “使われたときの平均の古さ” does not make clear what coin age measures. It is the elapsed period from creation to spending, not a qualitative measure of how old the output looks.  
  Proposed fix: 金額ベースと件数ベースの回転率、出力が作られてから使われるまでの平均経過期間。
- **F22** (critical, segment 127): “まだ使っていないデータ” says the data are still unused. “Held out” says they were set aside from the analysis, not whether they have since been used for a check.  
  Proposed fix: 2026年1月1日から2026年12月8日までのデータは、別に取っておきました。
- **F23** (critical, segment 141): “使ったブロック高 − 作ったブロック高” can read as the heights of blocks someone used or made. The two heights belong to the block in which the output was spent and the block in which that same output was created.  
  Proposed fix: 使われた各出力について、（その出力が使われたブロックのブロック高 − その出力が作られたブロックのブロック高）を計算し、合計したものです。
- **F24** (critical, segment 147): “2020年以降” includes 2020, whereas “after 2020” excludes it. “これほど多く” also loses the comparison conveyed by “so much more.”  
  Proposed fix: 2020年より後に、0.001 BTCから1 BTCまでのコインに含まれるビットコインの量が、それ以前より大幅に増えたのはなぜですか。
- **F25** (critical, segment 148): “2022年以降” includes 2022, whereas “after 2022” excludes it. “速く動くようになった” can also suggest faster transfer or confirmation instead of a faster pace of spending.  
  Proposed fix: 2022年より後に、最も少額のコインが使われるペースが上がったのは、手数料の状況がその移動を可能にしたからですか。それとも、コインの作られ方によるものですか。
- **F26** (major, segment 150): “Is bitcoin spent more or less than it used to be?” is left in English without the required Japanese title.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [使われるビットコインの量は、以前より増えたのでしょうか、それとも減ったのでしょうか]</a>
- **F27** (critical, segment 152): “年ごとの…使用の速さ” suggests separate measurements for each year or the speed of individual transfers. The measure is an annualized spending velocity for the quarterly cohorts, weighted separately by value and count.  
  Proposed fix: <strong>測定するもの。</strong>各暦四半期の初めに存在した、1,000 sats以上のトランザクションの出力。使用の回転率は年率で示し、satsで表した金額で加重した値と、出力の件数で加重した値をそれぞれ求めます。作成からの経過期間と金額で区分します。金額の区分は、0.01 BTC未満、0.01 BTC以上1 BTC未満、1 BTC以上です。
- **F28** (critical, segment 153): “2020〜22年は報告のみ” adds an exclusion that “2020–22 reported” does not state. The English specifies descriptive-only treatment for the 2026 period, not for 2020–22.  
  Proposed fix: 2020–22年の結果も報告しています。2026年は12月11日までを対象とし、記述のみです。
- **F29** (major, segment 167): “satsの桁0から2” sounds like digit positions rather than amount bands defined by powers of ten.  
  Proposed fix: 1,000 sats未満（0-2：satsで表した金額を十の累乗で区切った区分0から2）
- **F30** (critical, segment 177): “前の出力” can mean outputs that merely came earlier, rather than the previous outputs referenced by transaction inputs. “ノード単位の照合” suggests a separate reconciliation for each node rather than a reconciliation against node-level data. This obscures what validation remains outstanding.  
  Proposed fix: 「ローダー修正済み」が意味するのはそれだけです。四半期の境界、入力が参照する出力、完全なスナップショットについて、ノードのデータと突き合わせる照合はまだ完了していません（「検証」を参照）。
- **F31** (major, segment 190): “satsの桁0から2” sounds like digit positions rather than amount bands defined by powers of ten.  
  Proposed fix: 1,000 sats未満（0-2：satsで表した金額を十の累乗で区切った区分0から2）
- **F32** (major, segment 203): “Is anything priced in bitcoin, or is it all dollars?” is left in English without the required Japanese title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars? [ビットコイン建ての価格はあるのでしょうか。それとも、すべてドル建てなのでしょうか]</a>
- **F33** (critical, segment 205): “コインベースを除く” does not say that the exclusion applies to outputs belonging to coinbase transactions. Without the required first-use gloss, “コインベース” can also be mistaken for the exchange.  
  Proposed fix: <strong>測定するもの。</strong>1,000 sats以上のトランザクションの出力のうち、ドル換算で切りのよい金額に当たるものの割合（偶然による分を除く）と、10,000 satsまたは1,000 satsの倍数に当たるものの割合です。OP_RETURNの出力と、各ブロックでマイナーが報酬を受け取るためのコインベース・トランザクションの出力は除きます。
- **F34** (critical, segment 218): “最大のものが、ちょうどそのsats…である出力” can be read as requiring the output amount itself to equal a listed amount. The column counts outputs by the largest listed unit that divides their amount exactly.  
  Proposed fix: 出力の金額を割り切れる単位のうち、1,000、10,000、100,000、1,000,000、10,000,000、100,000,000 satsの中で最大のものが、この列の単位と一致する出力の数です。
- **F35** (critical, segment 220): “最大のものが、ちょうどそのsats…である出力” can be read as requiring the output amount itself to equal a listed amount rather than be a multiple of the column’s unit.  
  Proposed fix: 出力の金額を割り切れる単位のうち、1,000、10,000、100,000、1,000,000、10,000,000、100,000,000 satsの中で最大のものが、この列の単位と一致する出力の数です。
- **F36** (critical, segment 222): “最大のものが、ちょうどそのsats…である出力” can be read as requiring the output amount itself to equal a listed amount rather than be a multiple of the column’s unit.  
  Proposed fix: 出力の金額を割り切れる単位のうち、1,000、10,000、100,000、1,000,000、10,000,000、100,000,000 satsの中で最大のものが、この列の単位と一致する出力の数です。
- **F37** (critical, segment 224): “最大のものが、ちょうどそのsats…である出力” can be read as requiring the output amount itself to equal a listed amount rather than be a multiple of the column’s unit.  
  Proposed fix: 出力の金額を割り切れる単位のうち、1,000、10,000、100,000、1,000,000、10,000,000、100,000,000 satsの中で最大のものが、この列の単位と一致する出力の数です。
- **F38** (critical, segment 226): “最大のものが、ちょうどそのsats…である出力” can be read as requiring the output amount itself to equal a listed amount rather than be a multiple of the column’s unit.  
  Proposed fix: 出力の金額を割り切れる単位のうち、1,000、10,000、100,000、1,000,000、10,000,000、100,000,000 satsの中で最大のものが、この列の単位と一致する出力の数です。
- **F39** (critical, segment 228): “最大のものが、ちょうどそのsats…である出力” can be read as requiring the output amount itself to equal a listed amount rather than be a multiple of the column’s unit.  
  Proposed fix: 出力の金額を割り切れる単位のうち、1,000、10,000、100,000、1,000,000、10,000,000、100,000,000 satsの中で最大のものが、この列の単位と一致する出力の数です。
- **F40** (major, segment 232): “背景の帯” does not identify the bands as comparison ranges around the reference amounts. “ドルでの正味の割合” can be mistaken for a share of dollar value; the formula measures the corrected share of outputs near round dollar amounts.  
  Proposed fix: 基準となるドル金額から3–5%離れた比較用の金額帯（幅は約二倍）に入る出力の数です。偶然による分の補正に使います。ドル換算で切りのよい金額に当たる出力の補正後の割合 = (usd_near − usd_bg / 2) / n
- **F41** (critical, segment 234): “1、2、2.5、5 × 10ⁿ ドル” can be parsed as applying the multiplier only to 5. The detached “0.50ドルから” also leaves unclear what starts there.  
  Proposed fix: その日の終値でドル換算した金額が、0.50ドルから始まる基準額（1、2、2.5、5のいずれかに10ⁿを掛けたドル額）の±1%以内（対数尺度で対称）にある出力の数です。
- **F42** (major, segment 236): “金額に応じて大きさが変わる…テスト” suggests the size of the test changes. It is the scale used to judge whether an amount is round in bitcoin that changes with the amount.  
  Proposed fix: 判定の尺度を金額に応じて変えて、ビットコイン建てで切りのよい金額かどうかを調べても、同じ結果になりますか。

## Could not verify

- Segment 66: The English “it” does not specify whether the intended referent is block production, the clock used for difficulty adjustment, or Bitcoin’s progress more generally. The proposed Japanese leaves the mechanism unspecified.
- Segment 177: The localized heading referred to by “Validation” was not supplied. Verify that 「検証」 matches the actual heading exactly.
- Segments 218, 220, 222, 224, 226, and 228: The English ends mid-sentence at “adds bt,” and the Japanese is likewise cut off. The proposed fixes address the first sentence only; the final sentence cannot be verified until the complete English is supplied.
- Segment 200: “Do fee conditions change when they move?” can ask whether fee conditions affect when the coins move or whether fee conditions themselves change at the time of movement. The Japanese takes the first reading; the intended reading cannot be verified from the supplied text.

## Minimal-diff review, 2026-12-28

Segments [6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 154, 155, 188, 210, 214, 267] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The study link needs the exact English title alongside the Japanese translation, and several passages need to distinguish the amount a coin contains from the cost of moving it and make clear what the study measured.

- **F43** (major, segment 9): The link names a TEN study but omits its exact English title. In the Japanese title, 「小さなコインが持つ価値」 can suggest physically small coins or their market value rather than the amount of bitcoin each coin contains.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [ビットコインのごく少額のコインでは、新しい署名を使う費用がコインに含まれる金額を上回るのでしょうか？]</a>
- **F44** (major, segment 10): 「小さなコイン」 does not specify that the coin is small in amount, and 「そのコインの持つ価値」 can be read as its market value. The comparison is between the cost of adding the coin to a transaction and the amount it contains.  
  Proposed fix: <strong>問い。</strong> ビットコインで新しい署名を使うと、少額のコインをトランザクションに加える費用は、そのコインに含まれる金額を上回るのでしょうか。
- **F45** (major, segment 11): After 「出力の種類と金額帯ごとに分け」, 「それぞれ…固定手数料で評価します」 can mean that each group is valued at the fixed fee. The fee for one additional input is assigned to each coin as its cost of inclusion.  
  Proposed fix: コイン（未使用のトランザクションの出力（アウトプット））を出力の種類と金額区分ごとに分け、各コインを加える費用には、入力（インプット）を一つ追加するための固定手数料を用います。
- **F46** (major, segment 69): 「新しい署名へ移す」 reads as if the signature itself were the destination. The question asks for the one-time cost per coin of moving old coins so that new signatures are used for them afterward.  
  Proposed fix: 古いコインを、以後は新しい署名を使う形に移すとしたら、コイン一枚あたりの一度限りの費用はいくらになるのでしょうか。
- **F47** (major, segment 154): In 「ブロック…を作る頻度が下がると、その手数料は上がりますか」, 「その手数料」 can read as the fee for making blocks rather than the fees paid for Bitcoin transactions.  
  Proposed fix: <strong>問い。</strong>ビットコインがブロック（トランザクションのまとまり）を作る頻度が下がると、トランザクションの手数料は上がりますか。
- **F48** (major, segment 155): 「ブロックウェイトを基準に取り」 does not make clear that the fee-rate percentiles are taken over the weight contributed by transactions within each block.  
  Proposed fix: パーセンタイルは、ブロック内で各トランザクションが占めるウェイトに基づいて求め、coinbaseトランザクションは除きます
- **F49** (major, segment 155): 「連続する期間の対数の変化」 can be read as a change in the logarithm of the periods themselves. The study measures log changes in the measured quantities from one period to the next.  
  Proposed fix: 隣り合う期間の測定値の対数差
- **F50** (major, segment 188): 「大きなコイン」「小さなコイン」 can suggest physical size. The comparison is between coins containing larger and smaller amounts of bitcoin.  
  Proposed fix: <strong>問い。</strong>ビットコインでは、金額の大きいコインのほうが少額のコインより頻繁に使われましたか。その差は続きましたか。
- **F51** (major, segment 210): 「コインに保有される量」 describes the amount as being held by coins and leaves the quantity implicit. The question is about the amount of bitcoin contained in coins in that range.  
  Proposed fix: 0.001 BTCから1 BTCまでのコインに含まれるビットコインの量は、なぜ2016年から2025年にかけてこれほど増えたのですか。
- **F52** (major, segment 214): 「その年齢のわりに」 can read as surprise that the coins are used despite being old. The question asks about frequency after taking into account the time since the coins were created. 「それなのに」 also makes the link more adversarial than the English 「So」.  
  Proposed fix: <strong>問い。</strong>既存のビットコインが使われる量は以前より減っています。では、コインが作られてからの経過時間を考慮しても、なぜ少額のコインはより頻繁に使われるのでしょうか。

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as a labelled translation.

None.
