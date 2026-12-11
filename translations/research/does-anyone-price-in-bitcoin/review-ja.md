# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `0392a84139ea45cc60732f60d68f764e75456f50994642356aea8ca1a688a981`; 35484 tokens in, 21471 out; about $0.14.

## Verdict

Only after the fixes below. Several passages change what was measured, what the protocol confirmed, or what the data cannot establish. The statistical labels, glossary usage, and reader-facing Japanese also need to be made consistent before publication.

## Findings

- **F1** (minor, segment 1): 「人はいるのか？」 uses the plain form in a direct question to the reader.  
  Proposed fix: ビットコイン建てで価格を付ける人はいるのでしょうか？
- **F2** (major, segment 2): 「凍結した予測を検定しました」 makes the predictions the object of the testing and loses the English framing: the blocks were tested against those predictions. 「小口のビットコイン金額」 is also an awkward opening.  
  Proposed fix: 少額のビットコインは、今ではドルで切りのいい金額なのでしょうか。それともビットコインで切りのいい金額なのでしょうか。2010 年以降の全ブロックを対象に、データを開く前に凍結した予測に照らして検定しました。
- **F3** (minor, segment 4): The repeated title 「人はいるのか？」 is again in the plain form.  
  Proposed fix: ビットコイン建てで価格を付ける人はいるのでしょうか？
- **F4** (minor, segment 5): 「示唆に富む一部分」 sounds like a literal rendering rather than a part that helps answer the question. Both direct questions use plain forms.  
  Proposed fix: <b>読者の問い：ビットコインは実際にお金として使われているのでしょうか？</b> この研究では、その問いに答える手がかりとなる一つの側面を調べます。人々が少額を送るとき、その金額はビットコインで切りがいいのでしょうか、それともドルで切りがいいのでしょうか？
- **F5** (critical, segment 6): 「切りのいいものが増えている」 can mean the number of such amounts is rising. The English is about whether small amounts are becoming more likely to be round in bitcoin.  
  Proposed fix: <b>小口の金額がビットコインで切りのいい額である割合が高まっている兆しは、ブロックチェーン上ではほとんど見られません。</b>
- **F6** (critical, segment 9): 「ビットコインの主要な単位」 loses the particular roundness grid, and 「多くなっています」 can imply that dollar rounding itself has increased, rather than stating which share is now higher.  
  Proposed fix: <b>人々が少額のビットコインを送るとき、今では、ドルで切りのいい金額の割合が、ビットコインの主要な刻みで切りのいい金額の割合を上回っています。主な理由は、ビットコインで切りのいい金額が十年前よりずっと珍しくなったことです。ビットコインの刻みをさらに細かくすると、今もビットコインで切りのいい金額の割合が上回ります。</b>
- **F7** (minor, segment 11): Glossary consistency: segment 6 uses 「出力（アウトプット）」, but 「トランザクション出力」 here and bare 「出力」 throughout the remaining segments shorten the fixed term without a stated short-form rule. Software scan and test outputs are a different sense.  
  Proposed fix: Use 「出力（アウトプット）」 wherever the English means a transaction output, including compounds and definitions: e.g. 「トランザクションの出力（アウトプット）」, 「小口の出力（アウトプット）」, 「おつりの出力（アウトプット）」, and in segment 28 「<dfn>出力（アウトプット）</dfn>」. Do not apply this rule to scan results, test artefacts, or the folder name 「outputs」.
- **F8** (minor, segment 11): 「いくら送るかを決めるとき、金額を考えるときに基準とする」 repeats the act of deciding the amount and reads like a literal translation.  
  Proposed fix: 人は送る金額を決めるとき、ふだん金額を考えるのに使う通貨で切りのいい数字を選びがちです。
- **F9** (major, segment 13): 「ドル建ての規模」 can imply denomination rather than size after conversion. 「ドルの割合」「10,000 sats の割合」「1,000 sats の割合」 also leave the measured categories implicit in a stand-alone technical summary.  
  Proposed fix: Use 「出力（アウトプット）は、トランザクションの形状と、ドル換算した金額の区分で分けます。」 In the results, use 「ドルで切りのいい金額の割合」, 「10,000 sats の整数倍の割合」, and 「1,000 sats の整数倍の割合」 respectively.
- **F10** (critical, segment 19): 「1,000 sats で切りのいい割合」 does not say that the criterion is an exact multiple. 「年 1.7% から 5.1%」 can be read as a rate per year rather than the range of annual shares.  
  Proposed fix: 「1,000 sats の整数倍に当たる出力（アウトプット）の割合は、2015–19 年の平均が 21.5%、2022–26 年の平均が 6.7% でした。」／「ドルで切りのいい金額の割合は、年ごとに 1.7% から 5.1% の間で推移し、平均すると 2015–19 年よりわずかに高くなっています。」
- **F11** (minor, segment 24): 「初期の年」 is a calque. 「目盛は小さな数値を引き伸ばし」 can sound as if the values themselves are being inflated, rather than the spacing on the chart.  
  Proposed fix: 初期には、サイコロ賭博やスパムの活動も含まれます。小さな値の間隔が広がる目盛を使い、三本の線がすべて見えるようにしています。
- **F12** (minor, segment 26): 「本実行」 is an opaque calque for the run that produced the published results; it recurs in segment 34.  
  Proposed fix: 出典：The Economic Node、2026年12月10日に実行した本分析。2026 年のデータは通年ではありません（1月1日から12月9日まで）。
- **F13** (minor, segment 28): 「どの通貨で切りがいいのかを問いました」 reads as a literal act of asking, not an examination of the outputs.  
  Proposed fix: そこで、ビットコインの全期間のブロックを調べ、各<dfn>出力（アウトプット）</dfn>（トランザクションが生み出すコイン）の金額が、どの通貨で切りがいいかを調べました。
- **F14** (minor, segment 29): 「取引所、決済代行業者、カストディサービスはいずれも」 lists the three kinds of provider but does not explicitly retain “any” provider within those kinds.  
  Proposed fix: バッチは、どの取引所、決済代行業者、カストディサービスからでも生じ得ます。
- **F15** (critical, segment 30): 「小口ではドルで切りがいいものが優勢です」 turns the qualified “lean to dollars” into an unqualified lead, even though the finding depends on the bitcoin grid used.  
  Proposed fix: 大口の出力（アウトプット）はドルよりビットコインで切りがいいことが多く、小口ではドル寄りの傾向があります。
- **F16** (minor, segment 32): The cross-reference 「二つの指標は比較できるか？」 should match the corrected heading in segment 126.  
  Proposed fix: （「二つの指標は比較できますか？」を参照）
- **F17** (minor, segment 34): 「本実行」「154.5 百万個」 are literal renderings. Use standard digit grouping without converting to 万 or 億.  
  Proposed fix: 出典：The Economic Node、本分析の実行結果。2025年（暦年）。シンプルなトランザクションの出力（アウトプット）154,500,000 件。
- **F18** (major, segment 36): 「本物だがもろい証拠」 sounds like a claim about authenticity followed by physical fragility. The English says the evidence is real but not robust. 「最後の一歩」 also reads like a milestone rather than the final change in the comparison.  
  Proposed fix: 「最後の変化に当たる 2024 年から 2025 年への動きには、両方の割合が寄与しました。」／「チェーンには、人々がどの通貨を基準に金額を考えているかをうかがわせる証拠がありますが、その証拠は確固としたものではありません。」
- **F19** (minor, segment 40): 「ちょうど 50 ドルと入力された支払い」 makes the payment itself the thing entered, rather than its amount.  
  Proposed fix: ビットコインの価格が一日のうちに変動すると、支払いの金額をちょうど 50 ドルと入力しても、換算額が ±1% の帯から外れて集計されないことがあります。
- **F20** (critical, segment 42): 「次のスキャンで行います」 promises to perform the test, whereas this sentence says the next scan will provide what the current data cannot. 「両者」 also has an unclear referent after two mechanisms have been described.  
  Proposed fix: <b>二つの要因を見分ける方法：</b> … このデータではその検定はできませんが、次のスキャンでは検定に必要なデータが得られます。
- **F21** (critical, segment 43): 「変動の大きい日にやや上がり、1.9% から 2.8% になった」 can read as a change over time on volatile days. The numbers compare groups of days. 「交差年は動きません」 is also an opaque rendering of the dating result.  
  Proposed fix: 「ドルで切りのいい金額の割合はその日の値幅と強く関連していますが、優位が逆転する年は変わりません。」／「ビットコインで切りのいい金額の割合も、値動きの小さい日の 1.9% に対して、値動きの大きい日は 2.8% と、やや高くなっています。」
- **F22** (minor, segment 46): 「影響力ある擁護論のエッセイ」 is a calque. The two personal names 「メンガー」「ミーゼス」 are not given Japanese forms in the glossary.  
  Proposed fix: <a href="https://nakamotoinstitute.org/mempool/the-bullish-case-for-bitcoin/">Vijay Boyapati</a>（2018）は、影響力のある擁護論を展開したエッセイで、<a href="https://mises.org/library/book/origins-money">Menger</a> と <a href="https://mises.org/library/book/theory-money-and-credit">Mises</a> の議論を踏まえ、お金は段階を追って成熟すると主張します。
- **F23** (minor, segment 50): 「ライトニング」 localizes the proper name Lightning without a glossary entry. This recurs in segment 130.  
  Proposed fix: Use 「Lightning」 in the heading and body, including in segment 130.
- **F24** (major, segment 51): 「何かの代金か？」 blurs the distinction between a price and an amount paid. 「ドルで金額を入力するウォレット」 makes the wallet the agent entering the amount, and 「出金や支払い」 blurs payouts with ordinary payments.  
  Proposed fix: Use 「<b>ビットコインを買ったのでしょうか、それとも何かの価格を支払ったのでしょうか？</b>」, 「ドルで金額を入力できるウォレット」, and 「取引所からの出金や払い出し」.
- **F25** (minor, segment 53): 「ドルが上回ったのはいつか？」 uses the plain form in a direct question.  
  Proposed fix: <b>ドルが上回ったのはいつですか？</b>
- **F26** (critical, segment 54): 「時期はトークンプロトコルによるもの」 sounds as if the timing itself was caused by the protocols, and 「それを特定できません」 leaves it unclear what the data cannot identify.  
  Proposed fix: 急増の時期はトークンプロトコルの動きと整合しますが、このデータではトークンプロトコルに由来する出力（アウトプット）を識別できません。
- **F27** (major, segment 55): 「予測のきっかけとなった」 loses that the first scan suggested the predictions, and the sentence makes the second scan itself, rather than the data it uses, the non-independent sample.  
  Proposed fix: 先のスキャンから予測の手がかりが得られ、予測を検定したスキャンは同じブロックチェーンを読み直しました。そのため、検定に使ったデータは独立した標本ではありません。
- **F28** (minor, segment 59): 「この研究が加えるもの」「並べて数えた」 are calques; the latter can be read as arranging the amounts rather than presenting two counts side by side.  
  Proposed fix: <b>この研究の新しい点：</b>私たちが調べた限り、ビットコインの全期間にわたり、同じオンチェーンの出力（アウトプット）を対象に、ドルで切りのいい金額とビットコインで切りのいい金額を規模別に集計し、並べて示したのはこれが初めてです。
- **F29** (major, segment 61): 「今後の研究リストにつながります」 states a vague connection; the English says the questions feed into that list.  
  Proposed fix: <b>次の問い</b>（今後の研究候補のリストに反映します）：
- **F30** (major, segment 62): 「端数検定」 sounds like a test for fractional parts, not a test of roundness in bitcoin. The question also uses the plain form.  
  Proposed fix: 金額に応じて基準が変わる検定で、ビットコインで切りがいいかを調べても、同じ傾向が見られますか？
- **F31** (minor, segment 63): 「固定されているのか」 uses the plain form and leaves the quantity that stays fixed implicit.  
  Proposed fix: 定期的な支払いでは、ドルでの金額が一定ですか、それとも sats での金額が一定ですか？
- **F32** (major, segment 65): 「人々が物の価格を付ける日常のお金」 does not clearly say that prices are set *in bitcoin*. 「十年前より少なく」 can also refer to the number of such amounts, not their frequency.  
  Proposed fix: 「ビットコインは日常のお金になり、人々は物の価格をビットコイン建てで付けている、と聞いても、ビットコインの台帳自体はその主張を裏付けていません。オンチェーンの小口の金額がビットコインで切りがいいことはまれで、その頻度は十年前より低くなっています。」
- **F33** (minor, segment 66): 「よくある質問」 adds that the questions are frequently asked.  
  Proposed fix: 質問
- **F34** (minor, segment 67): 「使われているのか？」 uses a plain-form question.  
  Proposed fix: ビットコインは計算単位として使われていますか？
- **F35** (major, segment 68): 「その兆しはほとんどありません」 omits the ledger as the source and limit of the observation.  
  Proposed fix: この一つの指標で見る限り、オンチェーンの小口出力（アウトプット）について、台帳にはその兆しがほとんど見られません。
- **F36** (minor, segment 69): 「どうやって分かるのか？」 uses a plain-form question.  
  Proposed fix: 金額がどの通貨で切りがいいかは、どうやって分かりますか？
- **F37** (minor, segment 71): 「報告するのか？」 uses a plain-form question.  
  Proposed fix: なぜビットコインの刻みを二つ報告するのですか？
- **F38** (minor, segment 73): 「送金した人」 can narrow “who sends” to individuals, although the following answer includes companies. The question is also in the plain form.  
  Proposed fix: 送金者を特定しますか？
- **F39** (minor, segment 75): 「様子が違うのか？」 is a plain-form question, and 「様子」 is vague in this context.  
  Proposed fix: なぜ大口の出力（アウトプット）では傾向が異なるのですか？
- **F40** (minor, segment 77): 「変わるのか？」 uses a plain-form question.  
  Proposed fix: これらの数値は変わりますか？
- **F41** (critical, segment 78): 「必要なら」 introduces a condition on flagging the study for reassessment that the English does not state. 「データによる 事前に固定したコードによる」 also obscures which item was fixed in advance.  
  Proposed fix: いいえ。公開した数値は、事前に固定したコードを、2026年12月9日までのデータを使って一回実行して得たものです。毎週のチェックでは、その数値を新しいブロックと照合し、この研究を再評価の対象として記録します。変更がある場合は、元の版を残したうえで、日付入りの新しい版として公開します。
- **F42** (minor, segment 82): 「私たちの進め方は初めてですか？」 sounds as if a way of working can itself be someone's first time.  
  Proposed fix: <b>私たちの研究の進め方を初めてご覧になる方へ。</b>
- **F43** (major, segment 83): 「各知見を…再実行」 makes a finding itself something executable. The rerun is of the test or analysis underlying the finding.  
  Proposed fix: <b>研究の進め方を見る。</b><a href="/methods/">私たちの研究方法：各知見をどう検定し、その検定をどう再実行し、知見をどうレビューするか。</a>
- **F44** (minor, segment 86): 「一つずつの知見で理解する」 is machine-like, and 「や」 makes the named distribution routes sound like examples rather than retaining the stated list.  
  Proposed fix: 知見を一つずつ積み重ねて、ビットコインの経済を理解していきます。新しい研究は、メール、または <a href="/feed.xml">RSS</a> と <a href="/subscribe/">そのほかのチャンネル</a>でお届けします。
- **F45** (major, segment 88): 「新しい公開がある週」 is unclear about what is published. In the disclosure, 「ためだけに、私たちに代わって」 attaches exclusivity only to the purpose, whereas the English also makes clear that Buttondown acts solely on the project's behalf.  
  Proposed fix: 「新しい研究などを公開した週に限り、メールを週に一通お送りします。訂正があれば、その通知もお送りします。」／「Buttondown は、更新情報を配信するため、私たちに代わってのみメールアドレスを処理します。」
- **F46** (critical, segment 95): 「そのことを開示しています」 says the protocol discloses that the exploratory results were already known. The English says it discloses the exploratory results themselves.  
  Proposed fix: 一回目のスキャンで得られた探索的な結果はすでに分かっており、その結果をプロトコルで開示しています。一回目のスキャンから予測の手がかりを得て、二回目のスキャンで予測を検定しました。
- **F47** (critical, segment 96): 「ドルで切りのいい正味の割合」 misplaces the modifier, and 「10,000 sats の割合」 leaves the criterion unstated. 「はるかに多くなっています」 also adds a change over time to the large-output finding.  
  Proposed fix: 「シンプルなトランザクションの小口出力（アウトプット）では、ドルで切りのいい金額の正味の割合が、2025 年と 2026 年に 10,000 sats の整数倍の割合を上回ります。」 Use 「1,000 sats の整数倍の割合」 and 「10,000 sats の整数倍の割合」 in the following sentences. End with 「大口の出力（アウトプット）は、ドルよりビットコインで切りがいいことがはるかに多いです。」
- **F48** (major, segment 97): 「ビットコインの切りのよさが上回っています」 sounds like a comparison of how round the amounts are, rather than how often they meet the criteria.  
  Proposed fix: この水準では、今もビットコインで切りのいい金額の割合が、ドルで切りのいい金額の割合を上回っています。
- **F49** (critical, segment 98): 「より細かいビットコインの検定が成り立たない」 implies that the test is invalid. It was the predicted dollar lead that failed at the finer grid. 「主要な交差」 is also unclear in Japanese.  
  Proposed fix: プロトコルの結果表では、主比較でドルが逆転して上回り、減少も確認される一方、より細かいビットコインの基準ではドルの優位が確認されなかった場合に、このラベルを付けます。
- **F50** (critical, segment 99): 「互角でした」 can mean the shares were equal. “Tied” is a defined bootstrap status, translated as 「優劣判定なし」 in segments 173, 210, and 213.  
  Proposed fix: 平穏日に限ると、シンプルなトランザクションでは 2020–22 年にもドルが上回り、2023–24 年は優劣判定なしでした。
- **F51** (critical, segment 101): 「否定した」 makes an outright refutation sound necessary for a status change; the English says later evidence can contradict the finding. 「数えたデータの先まで踏み込み」 also obscures the role of the statistical check.  
  Proposed fix: 「推論では、統計的なチェックを用いて、集計データから直接分かる範囲を超えた判断をします。」／「ステータスが変わるのは、後から得られた証拠が知見を再現したり、その適用範囲などに留保を付したり、知見と矛盾したりした場合に限られます。」
- **F52** (major, segment 102): 「10,000 sats で切りのいい額」 does not identify the exact-multiple criterion in the finding itself and is less clear than segment 18.  
  Proposed fix: 2.0% が 10,000 sats の整数倍でした。
- **F53** (critical, segment 103): 「1,000 sats まで数える」 can be read as an upper limit on amounts counted. 「切りのよさが上回る」 then compares a degree of roundness instead of the shares.  
  Proposed fix: 1,000 sats の整数倍まで対象にすると、同じ出力（アウトプット）の 5.6% がビットコインで切りのいい金額に当たります。この細かい基準では、今もビットコインで切りのいい金額の割合がドルの割合を上回っています。
- **F54** (major, segment 104): 「シンプルな小口出力」 attaches “simple” to the output rather than the transaction. 「1,000 sats で切りのいい」 leaves the exact-multiple criterion vague.  
  Proposed fix: シンプルなトランザクションの小口出力（アウトプット）のうち、1,000 sats の整数倍の割合は、2015–19 年の平均が 21.5%、2022–26 年の平均が 6.7% でした。
- **F55** (minor, segment 105): 「2015年七月〜9月」 mixes kanji and digits in one date range, and 「スパムの月」 is a calque.  
  Proposed fix: この減少は、スパムが発生した 2015年7月〜9月を除いても、比較を 2016 年から始めても成り立ちます。
- **F56** (major, segment 106): 「10,000 sats で切りのいい額」 leaves the criterion implicit in a citable observation.  
  Proposed fix: 10.9% が 10,000 sats の整数倍で、ドルで切りのいい金額は 0.4% でした。
- **F57** (critical, segment 107): 「初めて上回るのは 2025 年」 reads as the first occurrence ever, contradicting the next sentence. Segments 53 and 221 identify the intended date as the start of the lasting lead. 「互角」 also needs the defined status label.  
  Proposed fix: 事前に定めたルールでは、ドルがその後も毎年上回るようになった最初の年は、全日でも平穏日でも 2025 年です。平穏日には 2020–22 年にもドルが上回り、2023–24 年は優劣判定なしでした。
- **F58** (major, segment 108): 「10,000 sats の切りのよさに対して」 and the parallel 1,000-sat wording sound like a comparison against an abstract degree of roundness.  
  Proposed fix: ドルで切りのいい金額の割合は、10,000 sats の整数倍の割合を上回りますが、1,000 sats の整数倍の割合は上回りません。
- **F59** (critical, segment 109): 「金額がドルで選ばれたことと矛盾しません」 can presuppose that the amounts were chosen in dollars. The English treats that as an interpretation consistent with the observation, not as an established event.  
  Proposed fix: これは、金額がドルを基準に決められたという見方と整合します。
- **F60** (minor, segment 117): 「ドル建て価値」 risks suggesting denomination in dollars; the definition is a conversion at the close.  
  Proposed fix: その日の終値でドルに換算した価値：小口は 100 ドル未満、中口は 100–10,000 ドル、大口は 10,000 ドル超
- **F61** (critical, segment 121): 「±1%（対数で対称）以内、0.50 ドル以上」 leaves the reader to infer what the minimum applies to. 「生の割合」 is also a literal rendering of the unadjusted shares.  
  Proposed fix: 「ドル換算額が 0.50 ドル以上の出力（アウトプット）について、切りのいいドル額（1、2、2.5、5 のいずれかに 10ⁿ を掛けた額）から ±1% 以内（対数で対称）です。」 Retain the separate statement that outputs under 0.50 dollars remain in the denominator. Use 「補正前の割合は下の表にあります」.
- **F62** (minor, segment 126): 「比較できるか？」 uses a plain-form question.  
  Proposed fix: 二つの指標は比較できますか？
- **F63** (minor, segment 127): 「慎重に比べる場合に限り、できます」 is a literal construction that obscures the caution.  
  Proposed fix: 比較するには注意が必要です。二つの検定は仕組みが異なり、偏りは両方向に働きます。
- **F64** (major, segment 128): 「規模だけでなく金額の分布によって決まります」 can affirm that size is itself a determining factor. The English says size alone does not decide whether the amount is a multiple.  
  Proposed fix: 最小の刻みを超える金額が整数倍かどうかは、規模だけでは決まらず、金額の分布によります。
- **F65** (major, segment 131): 「どちらにも働く点」 suggests that the following features operate on both measures in the same way. 「偶然の背景」「生の値」 obscure the contrast between an adjusted dollar estimate and an unadjusted bitcoin share.  
  Proposed fix: Use 「<b>両者を比較する際の注意点：</b>」 and 「また、ドルの数値は偶然に一致すると見込まれる分を差し引いた正味の値ですが、ビットコインの数値は補正前の値です。」
- **F66** (major, segment 132): 「人々の勘定の仕方」 can refer to bookkeeping or calculation practices generally, rather than the currency people use as a reference for amounts.  
  Proposed fix: だからこそ、1,000 sats の結果を見出しの数値の横に示し、ドルの優位を、人々がどの通貨を基準に金額を考えているかについての確定した事実ではなく、測定で見られたパターンとして記述しています。
- **F67** (minor, segment 133): 「どの程度か？」 uses a plain-form question.  
  Proposed fix: 不確実性はどの程度ありますか？
- **F68** (major, segment 136): 「ドルの生の割合」 is a calque. 「近傍から背景の半分を引いた」 does not identify the operands as shares of outputs in the respective bands.  
  Proposed fix: <b>ドルの補正前の割合。</b>シンプルなトランザクションの小口出力（アウトプット）について、切りのいいドル額の ±1% 以内にある割合、そこから 3–5% 離れた偶然の一致を見積もる帯に入る割合、およびこのページで使う正味の割合（近傍帯の割合から、偶然の一致を見積もる帯の割合の半分を差し引いた値）を示します。
- **F69** (minor, segment 139): 「偶然の帯」 does not tell the reader that the bands are used to estimate chance matches. The same short form occurs in segment 134.  
  Proposed fix: 偶然の一致を見積もる帯
- **F70** (minor, segment 141): 「十二月9日」 mixes kanji and digits in a date, contrary to the Japanese date format.  
  Proposed fix: 2026（12月9日まで）
- **F71** (minor, segment 157): 「バッチ形状とシンプルなトランザクションの比較」 compares a shape with transactions rather than naming the two transaction classes whose outputs are compared.  
  Proposed fix: 小口出力（アウトプット）：バッチ形状のトランザクションとシンプルなトランザクションの比較（報告のみ、合否判定なし）
- **F72** (major, segment 158): 「ドル 4.97%、10,000 sats 2.80%、1,000 sats 8.75%」 leaves the percentages attached to currency names and amounts rather than to the three roundness criteria.  
  Proposed fix: バッチ：ドルで切りのいい金額の割合、10,000 sats の整数倍の割合、1,000 sats の整数倍の割合の順に、4.97%、2.80%、8.75%（2025 年）、4.27%、3.64%、8.48%（2026 年、通年ではない）。シンプル：T2 と T3 のとおり
- **F73** (minor, segment 163): 「ギャンブルとスパムの月」 is a literal rendering; the excluded months are months with that activity.  
  Proposed fix: 2015 年にギャンブルやスパムが見られた月を除いても、比較を 2016 年から始めても、T5 が成り立つ
- **F74** (major, segment 166): 「割合がドルを上回る」 compares a proportion to a currency, not to the dollar-round proportion.  
  Proposed fix: シンプルなトランザクションの大口出力（アウトプット）：ビットコインで切りのいい金額の割合が、ドルで切りのいい金額の割合を上回る
- **F75** (minor, segment 169): 「交差年」 is an opaque calque for the year of the reversal. The same term recurs in segments 99, 173, 222, and 257.  
  Proposed fix: 平穏日（一日の値幅がおよそ 3% 以内）に限っても、優位が逆転する年は変わらない。 Use 「逆転年」 or 「優位が逆転する年」 consistently in the other references.
- **F76** (critical, segment 171): 「低下…は凍結した検定ではなく」 compares a decline with a test. The limitation is that the decline was not covered by a frozen test at that grid.  
  Proposed fix: 10,000 sats の整数倍の割合の低下（2015–19 年の 16.24% に対し 2022–26 年は 2.99%）は、凍結した検定の対象ではなく、記述的な結果にすぎません。
- **F77** (minor, segment 172): 「交差は説明できるか？」 is both a calque and a plain-form question.  
  Proposed fix: ボラティリティで優位の逆転を説明できますか？
- **F78** (critical, segment 173): 「10,000 回の抽出」 can be read as the number of individual days drawn rather than bootstrap replicates. 「日を一日ずつ再標本化」 can likewise suggest a separate resampling for each date instead of days being the resampling unit.  
  Proposed fix: 「優劣判定なし」とは、日を単位にブートストラップ法で求めた差の 95% 区間がゼロを含むこと（再標本化 10,000 回、シード固定）を意味し、割合が等しいことを意味するわけではありません。一日を抽出単位とするため、隣り合う日の関連は考慮されず、区間はやや狭すぎます。
- **F79** (major, segment 177): 「10,000 sats で切りがいい」 does not clearly identify the rule behind the column; it can be read as a rounding precision rather than an exact-multiple test.  
  Proposed fix: 10,000 sats の整数倍
- **F80** (minor, segment 217): 「十二月8日」 mixes kanji and digits in a date.  
  Proposed fix: 2026（12月8日まで）
- **F81** (major, segment 221): 「私たちが歪みを疑っている年」 leaves it unclear what may have been distorted. 「検出の効果」 is also too vague to connect the association to missed dollar-round amounts.  
  Proposed fix: 「そして、優劣判定なしの 2023–24 年は、集計結果に歪みがあった可能性を私たちが疑っている二年です。」／「これは一日の値幅との関連であり、ドルで切りのいい金額が検出から漏れるという説明と整合しますが、その影響と活動の構成の変化による影響は切り分けられません。」
- **F82** (minor, segment 223): 「減少はどれだけ頑健か？」 uses a plain-form question.  
  Proposed fix: 条件を変えても減少はどの程度確かめられますか？
- **F83** (major, segment 224): 「初期の期間に 1,000 sats で切りのいい小口出力」 is awkward and does not state the exact-multiple criterion used in every row.  
  Proposed fix: 各行では、1,000 sats の整数倍に当たる小口出力（アウトプット）の割合を、初期の期間と 2022–26 年で比較しています。
- **F84** (minor, segment 231): 「2015年七月〜9月」 again mixes kanji and digits within the date range.  
  Proposed fix: 初期の期間から2015年7月〜9月を除外（2015 年のフラッド攻撃）
- **F85** (minor, segment 233): 「ダイスギャンブルとスパムの年の後の」 is a literal construction that makes the timing hard to read.  
  Proposed fix: サイコロ賭博やスパムが見られた時期の後に当たる 2016 年を、初期の期間の開始年とする
- **F86** (minor, segment 235): 「年 60.0 百万件」「水準で頭打ちにし」 are machine-like renderings of the annual cap.  
  Proposed fix: 2022–26 年のシンプルなトランザクションの小口出力（アウトプット）の件数は、2022 年の水準（年 60,000,000 件、2026 年は 343 日分に按分）を上限とします。
- **F87** (major, segment 237): 「グループが空になった」 reads as literally zero observations. Here “emptied” describes the possible depletion of the simple group as exchanges shifted to batches.  
  Proposed fix: 取引所がバッチトランザクションに移行して、シンプルなトランザクションのグループから出力（アウトプット）が大幅に減った可能性を考慮し、統合を除くすべての形状をまとめたもの
- **F88** (major, segment 240): 「レビューで生成された出力結果」 says the review generated the results; it went through the existing artefacts line by line. 「別の AI レッドチーム」 can also imply a previous AI red team rather than a review separate from the artefact review.  
  Proposed fix: 技術的な成果物のレビューでは、実行結果を一行ずつ確認しました。その後、それとは別に AI レッドチームが、プロトコル、コード、実行結果に照らしてページの草稿をレビューしました。
- **F89** (critical, segment 242): 「ビットコインの整数枚の金額は…下がりました」 makes the amounts rather than their share the thing that fell. 「約 1.28 十億個のゼロでない出力」 is machine-like and should identify the amounts as nonzero.  
  Proposed fix: 「ブロック 613,999 までの、金額がゼロではない約 1,280,000,000 件の出力（アウトプット）について、金額が小数点以下の何桁まで記されているかを集計したものです。」／「整数 BTC の金額を持つ出力（アウトプット）の割合は、2012 年の約 10% から、2019 年以降は約 0.6% に低下しました。」
- **F90** (major, segment 243): 「Kappos らによる共著」 names a co-authored work rather than the people who make the assumption. 「約 187 百万件」 and 「ちょうどの整数ドル」 are machine-like.  
  Proposed fix: Use 「<a href="https://arxiv.org/abs/2403.00523">Kappos ら</a>（2024、arXiv 2403.00523）は、アドレスクラスタリングの手法を扱った研究で、」, 「約 187,000,000 件の送金」, and 「端数のない整数ドル額」.
- **F91** (critical, segment 244): 「平穏日のチェックを行います」 makes a completed check sound prospective. 「ドルで切りのいい正味の割合」「10,000 sats の割合」 also obscure the quantities being compared.  
  Proposed fix: Use 「価格変動の影響を調べるため、平穏日でのチェックも行いました。」 In the comparison, use 「ドルで切りのいい金額の正味の割合」 and 「10,000 sats の整数倍の割合」／「1,000 sats の整数倍の割合」.
- **F92** (minor, segment 245): 「この研究が加えないもの」「答えの方向」 are literal calques. The heading introduces what is not new and what the study does not establish.  
  Proposed fix: <b>この研究で新たに示していないこと。</b>問い、データの出所、答えの大筋は新しいものではありません。
- **F93** (minor, segment 250): 「レビューフォルダー」 translates the apparent folder name, and 「AI のレッドチーム」 is inconsistent with the label 「AI レッドチーム」 elsewhere. Here 「指摘」 appropriately identifies items raised by reviewers, unlike 「知見」 in segments 264, 266, 268, and 277.  
  Proposed fix: AI レッドチームと二回の外部 AI レビュー（AI によるレビューであり、査読ではありません）に回答済みです。すべての指摘と私たちの回答は reviews フォルダーにあります。
- **F94** (minor, segment 251): 「問いを書き留める」 reads as an instruction or planned task. “Questions written” identifies a completed audit step.  
  Proposed fix: 全結果を見る前に問いを書き留めました
- **F95** (minor, segment 253): 「タイムスタンプを付ける」 likewise reads as an instruction rather than something already done.  
  Proposed fix: 確認プロトコルと修正にビットコイン上でタイムスタンプを付けました
- **F96** (major, segment 264): 「25 件の知見」 reads as research findings, whereas these are items raised by the AI red team and answered by the authors.  
  Proposed fix: 完了（2026年12月10日）：25 件の指摘、すべてに回答（第 3 層）
- **F97** (major, segment 266): 「15 件の知見」 conflates review findings with the study's research findings and is inconsistent with 「指摘」 in segment 250.  
  Proposed fix: 完了（2026年12月10日）：15 件の指摘、すべてに回答（第 3 層）
- **F98** (major, segment 268): 「12 件の知見」 again labels reviewer observations as research findings.  
  Proposed fix: 完了（2026年12月10日）：12 件の指摘、すべてに回答（第 3 層）
- **F99** (minor, segment 270): 「Kappos らによる共著」 names a work instead of the cited authors, as in segment 243.  
  Proposed fix: <a href="https://arxiv.org/abs/2403.00523">Kappos ら</a>（2024）
- **F100** (major, segment 277): 「25 件の知見」「すべての知見への…回答」 again imply research findings rather than review items.  
  Proposed fix: <b>レビュー：</b><a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">成果物のレビュー、AI レッドチーム（25 件の指摘）、二回の外部 AI レビュー</a>。編集を加えず、すべての指摘に対する私たちの回答を付けています。
- **F101** (major, segment 280): 「すべての研究とともに掲載」 can imply that the measures page hosts the studies themselves. The English says each study that uses the shared definitions is listed there.  
  Proposed fix: 共通の定義は、それを使っているすべての研究の一覧と併せて、<a href="/methods/measures/">指標のページ</a>に掲載しています。
- **F102** (major, segment 299): 「言及したすべての情報源」 broadens “every named source” to all sources mentioned. 「リンクの開放」 sounds like a change to permissions rather than a review of whether readers could open the links.  
  Proposed fix: Use 「名前を挙げたすべての情報源にリンクを付け」 and 「<span class="muted">理由：読みやすさとリンク先へのアクセスを確認するため、創設者が公開済みページを見直しました。</span>」.

## Could not verify

- Segment 121: the later sentence establishes that outputs below $0.50 are never tagged. The supplied wording does not independently settle whether “from $0.50” also specifies the smallest reference figure used to generate the bands.
- Segment 267: the label alone does not establish whether “challenger and edit” names two roles, two stages, or two review documents.
- The linked materials were not supplied, so I could not verify whether “reviews” is the literal folder name or whether the internal link text in segments 82 and 83 is a formal page title subject to the bilingual citation convention.
