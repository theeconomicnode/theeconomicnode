# Translation review: /ja/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `239c2a30b3e00dd64ee202f41be3c2f2ea2362aedfe2dd5d1a5792c836ec0b51`; 34792 tokens in, 11311 out; about $0.18.

## Verdict

Only after the fixes below. The Japanese drops the explicit study period from five translated citations, obscures some counting rules and limitations, and needs to explain what “coin,” “spent,” and “sats” mean when readers first encounter them.

## Findings

- **F1** (major, segment 2): 「数え方」 drops “exactly how.” The standalone description no longer distinguishes the glossary’s precise counting rules from a general explanation of how things are counted.  
  Proposed fix: 当サイトのビットコインの指標と主要な用語の意味を平易な言葉で説明し、正確な数え方、限界、各項目の引用方法を示します。
- **F2** (major, segment 9): 「文字へ移動」 does not tell a screen-reader user that the controls jump to glossary sections by initial letter. It can sound like a command to move to a character in the text.  
  Proposed fix: 頭文字の見出しへ移動
- **F3** (major, segment 28): The first explanatory use of 「コイン」 and 「使用」 leaves both terms unglossed. Readers can mistake a coin for one whole bitcoin and spending for making a payment.  
  Proposed fix: 年ごとの使用を同じ条件で比べる方法です。ここでコインとは、ひとまとまりのビットコインを指します。使用とは、コインがビットコインの記録上で移動することで、支払いに限りません。作られてからの期間が長いコインと短いコインの割合を比較する年の間でそろえるので、古いコインが増えただけで使用が減ったようには見えません。
- **F4** (major, segment 30): 「加齢のみ」 suggests that the calculation changes how old individual coins are. The counterfactual changes the mix of coins across age bands while holding each band’s spending rate fixed.  
  Proposed fix: コインを作られてからの期間で区分し、2013–16 年を基準にします。「経過期間の構成だけが変わる場合」は、各区分の使用率が 2013–16 年の水準のままで、区分ごとの割合だけが変わったと仮定した場合の使用です。「構成固定」は、各区分の実際の使用率を 2013–16 年の構成比で重み付けしたものです。残りが残差です。
- **F5** (major, segment 43): 「どのブロックも入る量に限りがあります」 leaves it unclear what goes into what. The limit is on how much each block can contain.  
  Proposed fix: 新しいブロックは約十分ごとに追加され、各ブロックに入れられるデータの量には限りがあります。
- **F6** (major, segment 86): 「どの出力がおつりか」 uses bare 「出力」 at its first occurrence. A general reader may read it as generic computer output rather than a transaction output.  
  Proposed fix: ビットコインの記録には、トランザクションのどの出力（アウトプット）がおつりかは示されません。そのため、おつりもほかの出力と同じように数えます。
- **F7** (critical, segment 88): 「ビットコインの大部分」 omits “its.” Most refers to the bitcoin in the particular coin being counted as spent, not to bitcoin in general or all the owner’s bitcoin.  
  Proposed fix: おつりがあると、そのコインに含まれていたビットコインの大部分が同じ持ち主のもとに残っていても、そのコインは使用済みとして数えられます。
- **F8** (critical, segment 90): The Japanese title replaces “In 2014–25” with 「調査期間を通じて」. It loses the dates and can imply that the comparison held throughout the period rather than describing the period as a whole.  
  Proposed fix: [2014–25 年には、ビットコインの金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F9** (major, segment 93): 「コイン：出力（アウトプット）」 does not identify Bitcoin in the heading. On its own, it does not distinguish the defined term from coins generally.  
  Proposed fix: ビットコインのコイン（出力）<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F10** (major, segment 94): 「コイン：出力（アウトプット）へのリンク」 omits Bitcoin from the accessible label and needs to match the corrected heading.  
  Proposed fix: 「ビットコインのコイン（出力）」へのリンク
- **F11** (major, segment 98): The first use of 「1,000 sats」 leaves the unit unexplained, so a new reader cannot place the exclusion threshold. The definition of a sat appears much later.  
  Proposed fix: 当サイトの研究では、1,000 sats 未満のコインを除いています。sat はビットコインの一億分の一です。
- **F12** (major, segment 105): 「コインのサイズ区分（ドル）」 does not identify Bitcoin, and 「サイズ」 can suggest physical size. The classes are based on the US-dollar value of individual bitcoin coins.  
  Proposed fix: ビットコインのコインの金額区分（米ドル）<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F13** (major, segment 106): 「コインのサイズ区分（ドル）へのリンク」 repeats the unclear heading in the accessible label.  
  Proposed fix: 「ビットコインのコインの金額区分（米ドル）」へのリンク
- **F14** (critical, segment 122): 「その金額帯に属するコインの総数」 can mean all coins classified in the band, including spent coins. “How many the group holds” refers to its stock of unspent coins.  
  Proposed fix: ある金額帯で一年間に使われたコインの枚数を、その金額帯にある未使用のコインの枚数と比べたものです。
- **F15** (major, segment 124): 「そのサイズ帯が毎日保有した」 makes the size band sound like a holder. The denominator counts unspent coins in a category, not coins held by a person or entity.  
  Proposed fix: 一年間に使い切られたコインの枚数を、分母となる平均枚数で割ります。分母は、その金額帯に属する未使用コインの日ごとの枚数を年ごとに平均し、さらに各年の平均を取った値です。
- **F16** (critical, segment 130): The Japanese title replaces “In 2014–25” with 「調査期間を通じて」. The date range disappears, and the wording can imply that the comparison held throughout the period.  
  Proposed fix: [2014–25 年には、ビットコインの金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F17** (critical, segment 154): 「いくらまで支払うつもりだったか」 asks about the sender’s intended payment. The limitation concerns what the sender would have been willing to pay, whether or not they intended to pay that amount.  
  Proposed fix: 手数料が示すのは実際に支払われた金額であり、なぜその金額を支払ったかではありません。送り手がいくらまでなら支払ってもよいと考えていたかは、記録からはわかりません。
- **F18** (critical, segment 177): 「期間の中ほどの一日について求めた同じ値」 can refer to the fitted-line value just mentioned. The formula subtracts the mid-period day’s full deviation from its own fitted line, not the fitted value alone.  
  Proposed fix: 最後の 144 ブロックにかかった時間の自然対数から、その前の五日間のデータに当てはめた直線の最終日での値を引きます。さらに、期間の中ほどの一日について同じ方法で求めた差を引きます。これは偶然の影響を点検するためです。
- **F19** (major, segment 201): 「使用時の平均年齢」 can read as the average age of users. The measure is the time between a bitcoin coin’s creation and its use.  
  Proposed fix: ビットコインのコインが作られてから使われるまでの平均日数<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F20** (major, segment 202): 「使用時の平均年齢へのリンク」 repeats the ambiguity about whose age is measured.  
  Proposed fix: 「ビットコインのコインが作られてから使われるまでの平均日数」へのリンク
- **F21** (critical, segment 212): The Japanese title replaces “In 2014–25” with 「調査期間を通じて」, losing the dates and suggesting the comparison held throughout the period.  
  Proposed fix: [2014–25 年には、ビットコインの金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F22** (major, segment 261): 「偶然分の代わりとして」 makes it unclear what the half-share represents. The method uses it as an estimate of the share that would qualify by chance.  
  Proposed fix: 偶然に該当する割合の目安として、基準額から 3–5% 離れた範囲にあるコインの割合の半分を差し引きます。
- **F23** (critical, segment 284): In 「金額が一つまたは二つのトランザクション」, 「二つ」 can attach to 「トランザクション」. The measure selects a single transaction with one or two outputs, not one or two transactions.  
  Proposed fix: 出力が一つまたは二つあるトランザクションです。つまり、ビットコインのネットワークに記録される金額が一つか二つです。きりのよい金額に関する主な数値は、この種のトランザクションを使って算出しています。
- **F24** (critical, segment 302): The Japanese title replaces “In 2014–25” with 「調査期間を通じて」, losing the dates and suggesting the comparison held throughout the period.  
  Proposed fix: [2014–25 年には、ビットコインの金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]
- **F25** (major, segment 317): 「個数ベースの使用率（既存のコイン）」 does not name Bitcoin. As a standalone heading, it also makes the simple distinction that this measure counts coins harder to see.  
  Proposed fix: ビットコインの使用率（既存コインの枚数で集計）<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F26** (major, segment 318): 「個数ベースの使用率（既存のコイン）へのリンク」 omits Bitcoin and needs to match the corrected count-based heading.  
  Proposed fix: 「ビットコインの使用率（既存コインの枚数で集計）」へのリンク
- **F27** (major, segment 331): 「価値ベースの使用率（既存のコイン）」 does not name Bitcoin and can suggest weighting by market value. The measure weights coins by how much bitcoin they contain, in sats.  
  Proposed fix: ビットコインの使用率（既存コインに含まれるビットコインの量で集計）<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F28** (major, segment 332): 「価値ベースの使用率（既存のコイン）へのリンク」 carries the same ambiguity about market value into the accessible label.  
  Proposed fix: 「ビットコインの使用率（既存コインに含まれるビットコインの量で集計）」へのリンク
- **F29** (critical, segment 336): 「期初に存在したコインのうち、その四半期中に使われた sats」 mixes a set of coins with a subset expressed in sats. The numerator sums the sats in the starting coins that were spent whole during the quarter.  
  Proposed fix: 三か月ごとの四半期について、4 ×（期初に存在し、その四半期中に使われたコインに含まれる sats の合計）÷（期初に存在したすべてのコインに含まれる sats の合計）です。
- **F30** (critical, segment 367): 「利用者が合計でいくら支払ったか」 can mean the total paid by users collectively. The English limitation is that the rate does not show the total paid by any individual user.  
  Proposed fix: 示しているのは、ブロック内の領域に対して提示された手数料率であり、個々の利用者が支払った手数料の総額ではありません。パーセンタイルを求める際は、トランザクションのサイズで重みを付けず、件数で数えます。
- **F31** (major, segment 373): 「価値回転率」 can suggest turnover measured by dollar or other market value. The numerator and denominator both measure the amount of bitcoin.  
  Proposed fix: 金額帯別の回転率（ビットコインの量で集計）<a class="perm" href="#value-turnover" aria-label="Link to Value turnover by size band">#</a>
- **F32** (major, segment 374): 「サイズ帯別の価値回転率へのリンク」 repeats the ambiguity about what quantity the turnover measures.  
  Proposed fix: 「金額帯別の回転率（ビットコインの量で集計）」へのリンク
- **F33** (major, segment 378): 「そのサイズ帯が毎日平均して保有した」 and 「そのサイズ帯が平均保有額の十倍を使った」 make a category sound like an actor that holds and spends bitcoin. The measure compares amounts recorded for coins in a band.  
  Proposed fix: その金額帯で一年間に使われたコインに含まれる sats の合計を、その金額帯の未使用コインに含まれる sats の一日あたりの平均で割ります。回転率が 10 なら、一年間に使われた量がその日平均の十倍だったという意味です。各コインが十回動いたという意味ではありません。
- **F34** (critical, segment 384): The Japanese title replaces “In 2014–25” with 「調査期間を通じて」, losing the dates and suggesting the comparison held throughout the period.  
  Proposed fix: [2014–25 年には、ビットコインの金額の大きいコインのほうがよく使われましたが、期間の終わりごろにはその差が小さくなりました]

## Could not verify

- Whether the bracketed Japanese study titles and shared measure names match the corresponding Japanese study and registry pages, which were not supplied.
- Whether the separately supplied Japanese accessibility labels replace the English aria-label attributes on the rendered page.
