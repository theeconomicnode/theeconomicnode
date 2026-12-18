# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d6b79eb09849d7618d9d1f911c844c505f9c3cbb40c8fb8b7baff0720d82e87d`; 42405 tokens in, 10164 out; about $0.09.

## Verdict

Only after the fixes below. The Japanese changes the apparent subject of the issuance comparison in segment 100, makes some headline-level statements more specific than the English, and leaves several measurement definitions and limitations open to misreading.

## Findings

- **F1** (major, segment 2): 「使われる割合が下がりました」 turns the description's broad “is spent less” into a claim about a proportion without naming its denominator. In isolation, it can be read as a claim about the share of the entire Bitcoin supply.  
  Proposed fix: ビットコイン全体では以前ほど使われていませんが、その減少のうち、単にコインが古くなったことで説明できる分がどれほどかは、まだ分かっていません。
- **F2** (major, segment 8): 「既存のコインに含まれるビットコインのうち使われる割合」 inserts a specific denominator into the one-sentence finding. The English leaves that metric to the detailed summary and says only “bitcoin overall is spent less.”  
  Proposed fix: <b>ビットコインの小口コインは過去の同じ年齢のコインより頻繁に使われていますが、ビットコイン全体では以前ほど使われておらず、その減少のうち単にコインが古くなったことで説明できる分がどれほどかは、まだ分かっていません。</b>
- **F3** (critical, segment 20): 「それらのコインの十分の一に当たる価値」 and 「それらの 40% に当たる価値」 can be read as the value of a tenth or 40% of the coins by count. The example is about a fraction of the total BTC amount, regardless of how many coins were spent.  
  Proposed fix: たとえば、四半期中に、それらのコインに含まれるビットコインの総量の十分の一が使われた場合、年率は 0.4 です。そのペースなら、一年間でその総量の 40% に当たるビットコインが使われることになります。
- **F4** (major, segment 36): 「各線は一つのコインの大きさを表します」 reads as though each line describes one individual coin's size. Each line represents a size class.  
  Proposed fix: 各線は一つの金額帯を表します。
- **F5** (major, segment 43): The standalone chart description uses 「価値」 for both the denominator and the age group's share without identifying BTC as the unit. This can be read as a chart of market valuation rather than the distribution of the BTC held in existing coins.  
  Proposed fix: 既存のコイン（1,000 sats 以上、各四半期の初めに数えたもの）に含まれるビットコインの総量を、年齢帯別の割合で示した積み上げ面グラフです。期間は 2012 年から 2026 年までです。作成から四年以上経ったコインに含まれるビットコインは、総量のうち 2016 年には 21%、2025 年には 39% を占めています。
- **F6** (major, segment 51): The duplicate accessible description also uses 「価値」 without identifying BTC as the unit, leaving the chart open to a market-value reading.  
  Proposed fix: 既存のコイン（1,000 sats 以上、各四半期の初めに数えたもの）に含まれるビットコインの総量を、年齢帯別の割合で示した積み上げ面グラフです。期間は 2012 年から 2026 年までです。作成から四年以上経ったコインに含まれるビットコインは、総量のうち 2016 年には 21%、2025 年には 39% を占めています。
- **F7** (major, segment 64): 「既存のコインの実際の価値流通速度」 is an opaque label for the chart's BTC-amount measure. It also obscures the distinction between this measure and the broader 「流通速度」 figure the article explicitly does not test.  
  Proposed fix: 既存のコインの金額ベース（BTC）の支出速度は、実測で約 0.99（2016–17 年）から 0.63（2023–25 年）に低下。
- **F8** (critical, segment 68): 「検定には含めていません」 says the points were excluded from the test, but does not retain the explicit limitation “descriptive only.” Exclusion from the test does not by itself rule out an inferential use.  
  Proposed fix: 白抜きの点：2026 年12月11日までのデータを記述するためだけのもので、検定には含めていません。網掛け：検定で比較した期間。
- **F9** (major, segment 69): The duplicate accessible description uses the same opaque label 「既存のコインの実際の価値流通速度」 instead of identifying the observed BTC-amount measure.  
  Proposed fix: 既存のコインの金額ベース（BTC）の支出速度は、実測で約 0.99（2016–17 年）から 0.63（2023–25 年）に低下。
- **F10** (critical, segment 100): 「期初合計はそれまでに発行されたビットコインの総量を上回っていました」 explicitly makes the starting totals the subject of the comparison. In the English, “more than all the bitcoin ever created” most directly attaches to “352,633 bitcoin.” The Japanese silently chooses a different referent and changes “ever” to issuance up to each date.  
  Proposed fix: On the direct reading of the English: そのため、2010 年以降のどの期初合計にも、すでに存在しなくなっていた 352,633 BTC が含まれていました。この 352,633 BTC は、これまでに作られたビットコインの総量を上回っていました。 Confirm the intended subject before publication.
- **F11** (major, segment 126): 「それらを選び出すことができません」 can mean the researchers cannot select or remove the lost coins. The limitation is that they cannot tell which coins are lost in the first place.  
  Proposed fix: どのコインが失われたものなのかは判別できません。
- **F12** (major, segment 131): 「誰が選んだわけでもなく」 can be read as saying that no one selected the lost coins. “Without anyone choosing it” refers to the coins getting older without anyone choosing that outcome.  
  Proposed fix: 鈍化については、失われたコインは、誰かがそうなることを選んだわけではなくても、時間とともに古くなっていきます。
- **F13** (critical, segment 178): In the formula, 「四半期中に使われた価値」 divided by 「期初の価値」 can imply valuation at two different dates. The numerator and denominator are BTC amounts; the measure does not incorporate a change in market price.  
  Proposed fix: 既存ストックの四半期ごとの支出速度を年齢帯別に計算します：4 × 期初に存在した出力から四半期中に使われたビットコインの量 ÷ それらの出力に期初時点で含まれていたビットコインの総量。
- **F14** (major, segment 186): 「出力の移動であって経済的な移転ではない」 can read as ruling out economic transfers whenever outputs move. The disclosure is about what the study measures, not a classification of every movement as non-economic.  
  Proposed fix: <b>測っているのは出力の移動であり、経済的な移転ではありません。</b>使うのは UTXO の年齢であって、保有期間ではありません。対象は既存ストックに限ります。
- **F15** (major, segment 230): 「別個の件数の結果」 leaves the counted object unidentified just after a discussion of economically meaningful transactions. The separate count result concerns outputs, not a count of transactions.  
  Proposed fix: この研究が新たに示すのは、この方法を適用した結果、その結果が年齢のグループ分けや作成時点の割り当て方にどれだけ左右されるか、そして別に得られた出力数ベースの結果です。
- **F16** (major, segment 294): 「コインの移動は経済的な移転ではない」 reads as a categorical exclusion. The caution is that observing a coin move is not equivalent to observing an economic transfer.  
  Proposed fix: 新しい情報源は、既存の注意点（コインの移動は必ずしも経済的な移転を意味しないこと、コインの年齢は保有期間を示すものではないこと）を裏付けるものです。
- **F17** (major, segment 301): In the quoted historical headline, 「ビットコイン全体では動く割合が下がっている」 replaces the general “bitcoin as a whole moves less” with an explicit claim about a proportion. The revision log should preserve the wording's level of specificity.  
  Proposed fix: 「小口のコインは以前よりよく動く一方、ビットコイン全体の動きは減っている」

## Could not verify

- The intended subject of “more than all the bitcoin ever created” in segment 100. Its nearest grammatical referent is 352,633 BTC, but segments 178, 228 and 289 explicitly say the published stock totals exceeded scheduled issuance. Those statements do not settle which comparison segment 100 was intended to make.
- The contents of linked pages, data files and archives were not supplied. The review covers the supplied text and link markup, not what the destinations contain.
