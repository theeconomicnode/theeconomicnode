# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bcceddfc297f349ff404996f09926b234514ea6c9399cc9172ef201d43298ef5`; 47933 tokens in, 12877 out; about $0.22.

## Verdict

Publish as a labelled translation only after the fixes below. The most consequential problems are a misidentified counting band, a comparison period that appears to fall after the study, and wording that overstates how dominant the dollar and small amounts were.

## Findings

- **F1** (major, segment 2): The standalone description uses 「トランザクション」 without explaining what was counted, and 「主に米ドルを指し示す手がかり」 does not plainly say what pattern was found.  
  Proposed fix: 2020年から2026年までのビットコインのトランザクション（公開記録に載る取引データ）約十億件を調べたところ、切りのいい金額が多く現れる傾向は主に米ドル換算で見られました。円、ポンド、人民元では、この傾向は検出されませんでした。
- **F2** (major, segment 17): In this standalone bullet, 「上乗せ件数」 is unexplained shorthand and can sound like a count of deliberately added charges rather than the number of amounts above an expected count.  
  Proposed fix: ビットコインの金額がドルで切りのいい額に当てはまった件数は、すぐ前後の額から予想される件数を上回りました。その差のほとんどは3,000ドル未満で、非常に大きな金額ではほとんど差が見られませんでした。
- **F3** (major, segment 93): 「ドル建てのアプリや取引所」 can sound as though the apps or exchanges themselves are priced in dollars. The English refers to tools and services that use dollars as their basis.  
  Proposed fix: 世界中の人がドルを基準にしたアプリや取引所を使っており、記録は誰がどこに住んでいるかを示しません。
- **F4** (critical, segment 106): The Japanese rendering of the cited title replaces the specified period, “2014–25,” with 「この期間」. It also uses 「大きなコインほど」, suggesting a size gradient rather than the stated comparison for big coins.  
  Proposed fix: Replace 「[この期間、大きなコインほど多く使われましたが、近ごろはその差が小さくなっています]」 with 「[2014–25年には、ビットコインの大きなコインのほうがよく使われましたが、近年はその差が縮まりました]」, keeping the English link title unchanged.
- **F5** (major, segment 112): 「新しい研究をメールでお届けします」 drops “each”: it promises emails about new studies, but not that every new study will be sent.  
  Proposed fix: 新しい研究を公開するたびに、問い一つ、一文の答え、グラフ一枚をメールでお届けします。
- **F6** (major, segment 120): The first use of the technical term 「出力」 omits the required first-use form 「出力（アウトプット）」, which identifies the unit counted as a transaction output rather than generic output.  
  Proposed fix: 対象は、1,000 sats（satは、ビットコインの一億分の一）以上で、OP_RETURNではない出力（アウトプット）です。
- **F7** (major, segment 141): The bold label 「ドルを除くこと」 suggests excluding the dollar itself. The limitation concerns setting aside amounts that are round in dollars when measuring other currencies.  
  Proposed fix: <b>ドルで切りのいい金額を除くこと。</b>
- **F8** (critical, segment 145): 「十のべき乗の1、2、2.5、5倍……で、その日の終値と為替レートで換算した額を、換算先の通貨で見たときの金額」 can be read as converting the round reference numbers themselves. The definition puts those reference numbers in the currency into which the bitcoin amounts are converted.  
  Proposed fix: <b>切りのいい金額：</b>ビットコインの金額をその日の終値と為替レートで換算した先の通貨で、十のべき乗の1、2、2.5、5倍（…、1、2、2.5、5、10、20、…）に当たる額です。
- **F9** (major, segment 152): 「このため、分析はパッケージから再構築できます」 makes the nonpublication of the histograms and input files sound like the reason the analysis can be rebuilt. The English distinguishes what can be rebuilt from the package from what requires a new extraction with the reader's own files.  
  Proposed fix: <b>公開しないもの：</b>収集ツールが書き出した出力ごとのヒストグラムと、使用した価格・為替レートのファイル。分析は公開パッケージから再構築できます。一方、抽出は、ご自身で用意した価格・為替レートのファイルを使って、フルノードで再実行できます。
- **F10** (critical, segment 155): 「その範囲に入ると見込まれる件数」 points back to the 3%–5% comparison bands. Those bands are used to estimate the expected count in the 1% band, not in the 3%–5% bands themselves.  
  Proposed fix: 切りのいい数から3%〜5%離れた金額の件数をもとに、偶然だけでその数の1%以内に入ると見込まれる件数を求めました。
- **F11** (major, segment 156): 「ビットコイン自身の切りのいい単位」 sounds like a comparison of currency units or denominations. The earlier study compared amounts that were round in dollars with amounts that were round in bitcoin.  
  Proposed fix: 私たちの前の研究<a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [ビットコイン建ての価格はあるのか、それともすべてドル建てなのか？] は、ドルで切りのいい金額と、ビットコインで切りのいい金額を比べました。
- **F12** (major, segment 186): 「実測値以上」 makes the comparison value sound like a direct measurement. The table counts how many placebo estimates were at least as large as the estimate obtained using the real exchange rate.  
  Proposed fix: 実際の為替レートでの推定値以上となったプラセボの数
- **F13** (major, segment 211): 「上限が下限値より上」 sounds like a tautology about the two ends of one interval. It compares the interval's upper end with a separate detection threshold. It also does not match the label explained in segment 297.  
  Proposed fix: 検出なし（区間の上限が基準値を上回る）
- **F14** (major, segment 229): 「上限が下限値より上」 does not distinguish the interval's upper end from the separate detection threshold and does not match the label explained in segment 297.  
  Proposed fix: 検出なし（区間の上限が基準値を上回る）
- **F15** (major, segment 265): 「上限が下限値より上」 does not distinguish the interval's upper end from the separate detection threshold and does not match the label explained in segment 297.  
  Proposed fix: 検出なし（区間の上限が基準値を上回る）
- **F16** (major, segment 304): 「組み合わせ十四個を読みました」 sounds like the authors simply read fourteen entries. “Were read” here distinguishes the cells interpreted from those explicitly left uninterpreted.  
  Proposed fix: 通貨・期間・金額帯の組み合わせのうち、十四の区分を解釈の対象としました。
- **F17** (critical, segment 305): 「週末にいくらか高くなります」 reads as a recurring rise when the weekend arrives. The English reports a difference observed in the exploratory comparison, not a general rule about what happens on weekends.  
  Proposed fix: 今回のデータでは、ドルの超過は平日より週末のほうがやや大きくなっていました。
- **F18** (critical, segment 310): In the standalone chart title, 「ビットコインのどの年にも」 can mean every year of Bitcoin's existence rather than every year covered by the chart.  
  Proposed fix: 調査対象の各年で、ビットコインの金額をドルに換算すると、50ドルのような切りのいい額がよく見られました
- **F19** (critical, segment 312): 「ユーロでの上乗せは0.4件未満」 attaches a count unit without carrying over the denominator. In standalone alt text, it can be read as fewer than 0.4 amounts in total rather than fewer than 0.4 extra per 100.  
  Proposed fix: ユーロで切りのいい額に当てはまった件数の上乗せ分は、100件あたり0.4件未満でした。ユーロの2020年から2022年までの値は信頼できません。
- **F20** (critical, segment 315): 「ユーロでの上乗せは0.4件未満」 can be read as an absolute count. The figure uses the same per-100 scale as the dollar series.  
  Proposed fix: ユーロで切りのいい額に当てはまった件数の上乗せ分は、100件あたり0.4件未満でした。ユーロの2020年から2022年までの値は信頼できません。
- **F21** (critical, segment 364): After 「2020年から2026年の全期間」, 「これより後の年」 points to years after that full period. The 2.57% refers to the later years within the study, 2023 to November 2026.  
  Proposed fix: （ドルの数値は、2020年から2026年の全期間では2.7%、そのうち2023年から2026年11月まででは2.57%です。）
- **F22** (critical, segment 368): 「ほとんどがドルで、しかもほとんどが少額」 reads as “almost all” in both places. The English says “mostly” and does not make either near-total claim.  
  Proposed fix: それでも、ビットコインの金額が各国の通貨で切りのいい額に当てはまる場合、その大半はドルで切りがよく、金額も大半は少額です。
- **F23** (major, segment 370): 「ウォレットの世代ごとに」 suggests generations of wallet products or software. “Between wallet eras” refers to differences across time periods, not across product generations.  
  Proposed fix: ウォレットに関する時期の区分によって、手数料の水準やトランザクションの構成も異なるかもしれませんが、この点も検定していません。
- **F24** (major, segment 378): 「計画のビットコインのタイムスタンプ」 leaves the relationship between the plan and Bitcoin unclear. The label identifies the timestamp placed on Bitcoin for the plan.  
  Proposed fix: 計画にビットコイン上で付けたタイムスタンプ
- **F25** (major, segment 393): 「例のパス名」 normally reads as “those paths we already know about,” not “example paths.” It obscures what was replaced in the published code.  
  Proposed fix: （サンプルのパスは置き換え済み）
- **F26** (major, segment 415): 「公開に向けた編集者の承認」 can mean approval of a step toward publication rather than the editor's approval to release the study.  
  Proposed fix: 編集者による公開の承認

## Could not verify

- Segments 334 and 339 leave the scope of the 0.06 maximum unclear in English. The table gives 0.06 as the maximum for the euro's comparison rates, but gives higher maxima for other currencies. The Japanese inherits the ambiguity; the intended scope needs author confirmation.
- The supplied segments do not show the rendered charts or linked pages, so chart-label placement and the wording of titles or headings on other pages could not be verified independently.
