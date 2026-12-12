# Translation review: /ja/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `4b278ce0c9118e105e1bdeebc9f4f61fcee3d5430ce2e235e3d7b0670303e109`; translation sha256 `6b76c1d80e370260d2297216506e06515077fa6ae44801e5d2fe8b32c8d10966`; 36158 tokens in, 26032 out; about $0.17.

## Verdict

Only after the fixes below. The Japanese needs corrections to the scope of several comparisons, the meaning of the calm-day result, and the disclosure of what the confirmation protocol contains. The glossary, citations, and Japanese register also need the specific fixes listed below.

## Findings

- **F1** (minor, segment 1): 「いるのか？」 uses a plain-form question rather than the required polite register.  
  Proposed fix: ビットコイン建てで価格を付ける人はいますか？
- **F2** (minor, segment 2): 「小口のビットコイン金額は今、…額か」 is mechanical and uses a plain-form question. 「予測を検定しました」 also makes the predictions the direct object rather than saying the blocks were tested against them.  
  Proposed fix: ビットコインの小口の金額は、今ではドルとビットコインのどちらで切りがいいのでしょうか。2010年以降の全ブロックを対象に、データを開く前に凍結した予測に照らして検定しました。
- **F3** (minor, segment 4): 「いるのか？」 uses the plain form. Match the corrected page title in segment 1.  
  Proposed fix: ビットコイン建てで価格を付ける人はいますか？
- **F4** (minor, segment 5): 「示唆に富む一部分」 is a mechanical rendering of “one telling part,” and both direct questions use plain forms.  
  Proposed fix: <b>読者の問い：ビットコインは実際にお金として使われているのでしょうか？</b>この研究では、その問いを考える手がかりとなる一つの側面に注目します。人々が小口の金額を送るとき、その金額はビットコインとドルのどちらで切りがいいのでしょうか。
- **F5** (critical, segment 6): 「切りのいいものが増えている」 can mean a rise in the number of outputs, rather than an increase in how often small amounts are round in bitcoin.  
  Proposed fix: <b>ブロックチェーンには、小口の金額がビットコインで切りのいい額である割合が高まっている兆しはほとんどありません。</b>
- **F6** (major, segment 6): 「2025 年と 2026 年のこれまでについて」 does not clearly restrict the partial-year qualifier to 2026.  
  Proposed fix: シンプルなトランザクションに含まれる100ドル未満の出力（アウトプット）では、2025年と、2026年の集計時点までのいずれでも、ドルで切りのいい金額の推定割合（偶然による分を差し引いた値）が、10,000 sats の整数倍である割合を上回ります。
- **F7** (critical, segment 9): 「ビットコインの主要な単位」 loses “round” and can be read as referring to ordinary Bitcoin denominations. 「多くなっています」 can also read as saying dollar rounding itself has risen, rather than that it is now more frequent than the main bitcoin measure.  
  Proposed fix: <b>人々が小口のビットコインを送るとき、その金額は今では、ビットコインの主要な丸い金額の基準で切りがいい場合よりも、ドルで切りがいい場合のほうが多く見られます。主な理由は、ビットコインで切りのいい金額が十年前よりずっと珍しくなったことです。より細かいビットコインの基準では、今もビットコインが上回っています。</b>
- **F8** (minor, segment 11): 「チェーンには」 uses the shortened 「チェーン」 for the blockchain, rather than the glossary term in a reference where the chain is being named on its own.  
  Proposed fix: ブロックチェーンには
- **F9** (major, segment 13): 「ドル建ての規模」 can suggest that the outputs were denominated in dollars. The study groups outputs by their dollar-equivalent size.  
  Proposed fix: 出力は、トランザクションの形状とドル換算額の区分で分けます。
- **F10** (major, segment 13): 「ドルの割合」「10,000 sats の割合」「1,000 sats の割合」 do not identify what is counted. In particular, the latter two can be read as shares at those exact amounts, not shares of exact multiples.  
  Proposed fix: この段落では、「ドルの割合」を「ドルで切りのいい金額の割合」に、「10,000 sats の割合」と「1,000 sats の割合」をそれぞれ「10,000 sats の整数倍の割合」と「1,000 sats の整数倍の割合」に置き換えます。
- **F11** (minor, segment 14): 「この研究の層」 reads like a literal description of physical layers rather than an accessible navigation label for the study's structure.  
  Proposed fix: この研究の構成
- **F12** (major, segment 19): 「1,000 sats で切りのいい割合」 leaves the exact-multiple criterion unclear. 「ドルの割合は年 1.7%」 can also read as an annualized rate rather than a range of observed annual shares.  
  Proposed fix: <b>以前より少ない：</b>1,000 sats の整数倍である割合は、2015–19年の平均が21.5%、2022–26年の平均が6.7%でした。この減少は、事前に定めた二つのチェックと、追加の感度チェック一つのいずれでも成り立ちます（表は第2層）。ドルで切りのいい金額の年別割合は1.7%から5.1%の間で推移し、平均すると2015–19年よりわずかに高くなっています。
- **F13** (minor, segment 22): 「小口出力…のうち切りのいい金額の割合」 makes the numerator sound like an amount rather than a share of outputs.  
  Proposed fix: シンプルなトランザクションの小口出力（100ドル未満）のうち、切りのいい金額の出力が占める割合。年別、2014–2026年（2026年は12月9日まで）
- **F14** (major, segment 24): 「小さな数値を引き伸ばし」 can suggest that the values themselves are altered. The scale changes how small values are displayed.  
  Proposed fix: 小さな値の違いが見やすい目盛を使い、三本の線がすべて見えるようにしています。
- **F15** (minor, segment 26): 「本実行」 is an opaque calque of “main run.”  
  Proposed fix: 出典：The Economic Node、2026年12月10日の主分析の実行結果。
- **F16** (minor, segment 28): The formal definition uses only 「出力」 instead of the glossary form 「出力（アウトプット）」. 「金額がどの通貨で切りがいいのかを問いました」 also sounds like the researchers asked a question rather than checked the outputs.  
  Proposed fix: そこで私たちはビットコインの歴史上のすべてのブロックを調べ、各<dfn>出力（アウトプット）</dfn>（トランザクションが生み出すコイン）の金額がどの通貨で切りがいいかを調べました。
- **F17** (critical, segment 30): 「小口ではドルで切りがいいものが優勢です」 turns the qualified “lean to dollars” into an unqualified lead.  
  Proposed fix: 大口出力はドルよりビットコインで切りのいい割合が高く、小口出力ではドル寄りの傾向があります
- **F18** (minor, segment 32): 「規模区分」 here can be made explicit as a monetary size class rather than the size of the group of bars. The section reference also needs to match the corrected question in segment 132.  
  Proposed fix: 「各グループが一つの金額区分に対応します。」および「（「二つの指標は比較できますか？」を参照）」。
- **F19** (minor, segment 34): 「本実行」「154.5 百万個」 read as literal machine renderings. The quantity is a count of outputs, not transactions.  
  Proposed fix: 出典：The Economic Node、主分析の実行結果。2025年（暦年）。シンプルなトランザクションの出力154,500,000件。
- **F20** (minor, segment 36): 「最後の一歩」 and 「本物だがもろい証拠」 are literal renderings that obscure the final change in the measured gap and the fragility of the evidence.  
  Proposed fix: 2024年から2025年への最後の変化には、両方の割合の動きが寄与しました。ドルで切りのいい割合が2.3パーセントポイント上がり、ビットコインで切りのいい割合が0.7パーセントポイント下がりました。この教訓はこの研究にとどまりません。ブロックチェーンには、人々がどの通貨を基準に金額を考えているかについて実証的な手がかりがありますが、その証拠は頑健ではありません。見出しに掲げる数値一つでは、答えが定義にどれほど左右されるかが見えにくくなることがあります。
- **F21** (major, segment 40): 「ボラティリティはドルの切りのよさを隠し」 makes the property itself sound hidden, rather than saying that dollar-round amounts can go undetected.  
  Proposed fix: そのため、価格変動があるとドルで切りのいい金額の一部が検出されません。価格変動の大きさは年によって異なります。
- **F22** (major, segment 42): 「平穏日に比較を繰り返します」 can mean performing the analysis on a calm day, rather than restricting the comparison to observations from calm days.  
  Proposed fix: 検出については、価格の動きが小さく、ドルで切りのいい金額の見逃しが少なくなる（ゼロになるわけではありません）平穏日のデータに限って、比較を繰り返します。
- **F23** (major, segment 43): 「変動の大きい日にやや上がり、1.9% から 2.8% になった」 can read as a change over time. The figures compare days of different volatility. 「交差年は動きません」 is also a mechanical rendering of the unchanged year.  
  Proposed fix: 「交差年は変わりません。」および「ビットコインで切りのいい金額の割合も、変動の大きい日のほうがやや高く（1.9% 対 2.8%）、平穏日と変動の大きい日では、検出のされ方だけでなく、活動そのものも異なります。」
- **F24** (minor, segment 46): The names 「メンガー」 and 「ミーゼス」 were transliterated even though no localized form is specified in the glossary.  
  Proposed fix: <a href="https://mises.org/library/book/origins-money">Menger</a>と<a href="https://mises.org/library/book/theory-money-and-credit">Mises</a>
- **F25** (major, segment 46): 「誰かが頭の中で考えている通貨」 can mean a currency someone is thinking about, rather than the currency in which they think about amounts.  
  Proposed fix: 金額がどの通貨で切りがいいかを見ても、価格も、人々がどの通貨を基準に金額を考えているかも、貨幣の発展段階も特定できません。
- **F26** (minor, segment 50): 「ライトニング」 changes the network's proper name without a glossary entry.  
  Proposed fix: このセグメントの「ライトニング」を「Lightning」に置き換えます。
- **F27** (minor, segment 51): 「ドルで金額を入力するウォレット」 makes the wallet sound like the party entering the amount.  
  Proposed fix: ドルでの金額入力に対応するウォレットによるものかもしれず
- **F28** (minor, segment 53): 「インスクリプションとトークンの出力」 can be parsed as inscriptions on the one hand and token outputs on the other. Both are types of output.  
  Proposed fix: インスクリプション出力やトークン出力が2023–24年に影響した可能性がありますが、このデータでは検証できません。
- **F29** (major, segment 54): 「時期はトークンプロトコルによるものという見方と整合します」 frames the timing as compatible with an explanation of its cause. The English makes the narrower point that the timing fits token protocols and that the data cannot identify them.  
  Proposed fix: 増加の時期はトークンプロトコルの動きと整合しますが、このデータではどの出力がそれらに関連するかを特定できません。
- **F30** (minor, segment 57): 「人々がドルで金額を選ぶ」 can be read as selecting or paying a dollar amount, rather than choosing the amount with dollars as the reference currency.  
  Proposed fix: 2024年のアドレスクラスタリングの研究は、人々がドルを基準に金額を選ぶことを前提にしていました。
- **F31** (major, segment 58): 「最後の 2024–25 年の変化」 does not specify the direction of the step between the two years.  
  Proposed fix: 最後の2024年から2025年への変化には、両方の割合の動きが寄与しました。
- **F32** (major, segment 61): 「今後の研究リストにつながります」 loses the concrete statement that these questions feed the list from which future research is selected.  
  Proposed fix: <b>次の問い</b>（今後の研究課題の候補リストに加えます）：
- **F33** (major, segment 62): 「端数検定」 sounds like a test for fractional amounts or remainders. 「同じ結果になるか」 can also ask whether the numerical result will be identical, rather than whether it tells the same story.  
  Proposed fix: ビットコインで切りがいいと判定する基準を金額に応じて変えても、同じ傾向が見られるでしょうか？
- **F34** (minor, segment 63): 「固定されているのか」 loses the explicit persistence in “stay fixed” and uses a plain-form question.  
  Proposed fix: 定期的な支払いの金額は、ドル建てと sats 建てのどちらで一定のままなのでしょうか？
- **F35** (major, segment 65): 「十年前より少なくなっています」 can be read as a drop in the number of round outputs. The English compares frequency.  
  Proposed fix: オンチェーンの小口の金額がビットコインで切りがいいことはまれで、その割合は十年前より低くなっています。
- **F36** (minor, segment 66): 「よくある」 adds a claim about frequency that is not in the label “Questions.”  
  Proposed fix: 質問
- **F37** (minor, segment 67): 「使われているのか？」 uses the plain form.  
  Proposed fix: ビットコインは計算単位として使われていますか？
- **F38** (minor, segment 69): 「どうやって分かるのか？」 uses the plain form.  
  Proposed fix: 金額がどの通貨で切りがいいかは、どうやって分かりますか？
- **F39** (minor, segment 71): 「報告するのか？」 uses the plain form.  
  Proposed fix: なぜビットコインの刻みを二つ報告するのですか？
- **F40** (minor, segment 73): 「送金した人を特定するのか？」 uses the plain form and can sound like a question about identifying the sender of a particular past transfer.  
  Proposed fix: 誰が送金したかを特定しますか？
- **F41** (minor, segment 75): 「様子が違うのか」 is vague about what looks different and uses the plain form.  
  Proposed fix: なぜ大口出力では切りのいい金額の現れ方が違うのですか？
- **F42** (minor, segment 77): 「変わるのか？」 uses the plain form.  
  Proposed fix: これらの数値は変わりますか？
- **F43** (critical, segment 78): 「必要なら」 adds an unstated condition to the weekly reassessment flag. The preceding 「データによる 事前に固定したコードによる」 also obscures the relationship between the data and the run.  
  Proposed fix: いいえ。公開した数値は、事前に固定したコードを2026年12月9日までのデータで一度だけ実行して得たものです。毎週のチェックでは、公開した数値を新しいブロックのデータと照合し、この研究に再評価のフラグを付けます。変更がある場合は、元の版を残したうえで、日付入りの新しい版として公開します。
- **F44** (major, segment 81): 「アウトプット」 and 「取引」 depart from the glossary in the explicit output-versus-transaction comparison. 「ドル建て金額帯」 can also imply actual denomination rather than grouping by dollar-equivalent value.  
  Proposed fix: 同じ三つのドル換算額の区分を、個々の出力ではなくトランザクション全体に適用し、手数料が占める割合は小口のトランザクションで最も大きいことを示しています。
- **F45** (minor, segment 81): The project's related-study citation keeps the English title but omits the required Japanese title in square brackets.  
  Proposed fix: <a href="/research/why-bitcoin-fees-weigh-more-on-small-transactions/">Why Bitcoin fees are more on small transactions</a> [小口のトランザクションほどビットコインの手数料負担が大きい理由]
- **F46** (minor, segment 85): The title-like citation to the project's methods page replaces the English rather than keeping it with the Japanese in square brackets.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results.</a> [結果を見る前に検定を固定する理由]
- **F47** (major, segment 86): 「各知見を…再実行し」 makes the finding itself sound like something executable. What is rerun is the test behind the finding.  
  Proposed fix: <a href="/methods/">私たちの研究方法：各知見をどう検定し、その検定をどう再実行し、知見をどうレビューするか。</a>
- **F48** (minor, segment 92): 「一つずつの知見で理解する」 is a mechanical rendering of “one finding at a time.”  
  Proposed fix: 知見を一つずつ積み重ねながら、ビットコインの経済を理解していきます。
- **F49** (minor, segment 94): 「新しい公開がある週」 and 「更新の送信のためだけに」 are mechanical and obscure what is being published and sent.  
  Proposed fix: 新しい研究などを公開した週に限って、メールを週に一通お送りします。訂正があれば、別途お知らせします。広告はなく、ワンクリックで登録解除できます。メールアドレスを売ることはありません。Buttondownは、更新情報を配信するためだけに、私たちに代わってメールアドレスを処理します。
- **F50** (critical, segment 101): 「プロトコルにはそのことを開示しています」 says the protocol discloses that the exploratory results were already known. The English says it discloses the exploratory results themselves.  
  Proposed fix: 一回目のスキャンの探索的な結果はすでに判明しており、その結果自体をプロトコルで開示しています。一回目のスキャンの結果を手がかりに予測を立て、二回目のスキャンでその予測を検定しました。
- **F51** (major, segment 102): 「10,000 sats の割合」「1,000 sats の割合」 can be read as shares of the exact amounts. The finding concerns exact multiples at the two levels.  
  Proposed fix: このセグメントの「10,000 sats の割合」と「1,000 sats の割合」を、それぞれ「10,000 sats の整数倍の割合」と「1,000 sats の整数倍の割合」に置き換えます。
- **F52** (critical, segment 102): 「はるかに多くなっています」 can imply that bitcoin rounding among large outputs increased over time. The English compares the bitcoin and dollar measures, not two time periods.  
  Proposed fix: 大口の出力では、ビットコインで切りのいい金額の割合が、ドルで切りのいい金額の割合を大きく上回ります。
- **F53** (major, segment 103): 「ビットコインの切りのよさが上回っています」 sounds like a comparison of how round the values are, rather than how often they are round.  
  Proposed fix: この基準では、ビットコインで切りのいい金額の割合が、ドルで切りのいい金額の割合を引き続き上回ります。
- **F54** (critical, segment 104): 「より細かいビットコインの検定が成り立たない」 suggests that the test itself is invalid or inapplicable. It is the prediction of a dollar lead at the finer level that was not borne out. 「10,000 sats との比較」 also suggests a comparison with an amount rather than with a rounding share.  
  Proposed fix: <b>「より限定的」である理由：</b>プロトコルの結果表では、主要な基準でドルが逆転し、減少も認められる一方、より細かいビットコインの基準ではドルが上回るという予測が確認されない場合に、このラベルを付けます。ドルが上回るという主張は10,000 sats の整数倍の割合との比較に限られ、1,000 sats の整数倍を基準とした結果は、どこでもその横に示しています。
- **F55** (critical, segment 105): 「互角」 suggests equal or nearly equal shares. “Tied” is the defined bootstrap status, rendered 「優劣判定なし」 in the table; it does not establish equality.  
  Proposed fix: 平穏日に限ると、シンプルなトランザクションでは2020–22年にもドルが上回り、2023–24年は優劣判定なしでした。
- **F56** (major, segment 107): 「知見を…否定した」 is stronger than evidence that contradicts a finding. A contradiction is enough to trigger the status rule; the finding need not be disproved.  
  Proposed fix: ステータスが変わるのは、後から得られた証拠が知見を再現する、知見の適用範囲を限定する、または知見と矛盾する場合に限ります。
- **F57** (major, segment 108): 「10,000 sats で切りのいい額」 does not clearly specify the exact-multiple measure underlying the 2.0% result.  
  Proposed fix: 2.0% が10,000 sats の整数倍でした。
- **F58** (critical, segment 109): 「1,000 sats まで数えると」 can mean counting only amounts up to 1,000 sats. The result uses exact multiples of 1,000 sats. 「切りのよさが上回っています」 also confuses prevalence with degree of roundness.  
  Proposed fix: 1,000 sats の整数倍を基準にすると、同じ出力の5.6%がビットコインで切りのいい額でした。この細かい基準では、ビットコインで切りのいい金額の割合が、ドルで切りのいい金額の割合を引き続き上回ります。
- **F59** (critical, segment 110): 「シンプルな小口出力」 assigns the shape class to the output rather than its transaction, and 「1,000 sats で切りのいい」 fails to spell out the exact-multiple criterion.  
  Proposed fix: シンプルなトランザクションの小口出力のうち、1,000 sats の整数倍である割合は、2015–19年の平均が21.5%、2022–26年の平均が6.7%でした。
- **F60** (minor, segment 111): 「2015年七月〜9月」 mixes numeral styles in a single date range. 「スパムの月」 is also a literal rendering of the months with spam activity.  
  Proposed fix: この減少は、スパムが発生した2015年7月から9月を除いても、比較を2016年から始めても成り立ちます。
- **F61** (major, segment 112): 「10,000 sats で切りのいい額」 leaves the exact-multiple condition unclear in a standalone finding.  
  Proposed fix: 10.9% が10,000 sats の整数倍で、ドルで切りのいい額は0.4%でした。
- **F62** (critical, segment 113): 「ドルが初めて上回るのは」 makes 2025 the first lead ever, which conflicts with the earlier leads stated in the same segment. The English “first lead” is ambiguous in isolation; segments 53 and 227 define the year as the start of the lasting lead. 「互角」 also fails to preserve the defined no-winner status.  
  Proposed fix: すべての日を対象にしても、平穏日に限っても、ドルが継続して上回るようになったのは2025年です。平穏日には2020–22年にもドルが上回り、2023–24年は優劣判定なしでした。
- **F63** (major, segment 114): 「切りのよさに対して」 obscures the actual comparison between shares under the two exact-multiple definitions.  
  Proposed fix: ドルで切りのいい金額の割合は、10,000 sats の整数倍の割合を上回りますが、1,000 sats の整数倍の割合は上回りません。
- **F64** (critical, segment 115): 「金額がドルで選ばれたことと矛盾しません」 can treat dollar-based selection as an established fact. The English gives it as an interpretation consistent with the observation.  
  Proposed fix: これは、金額がドルを基準に選ばれたという見方と整合します。ただし、ドル建てで価格が付けられている証拠ではありません。
- **F65** (minor, segment 119): 「トランザクション出力」 omits the glossary form in the formal definition. 「それを分ける」 leaves the referent of the change-output limitation vague.  
  Proposed fix: 1,000 sats 以上のトランザクションの出力（アウトプット）で、OP_RETURN ではなく、コインベーストランザクションからのものでもなく、終値のある日（2010年8月16日以降）のものです。おつりの出力も含めます。このデータでは、おつりをほかの出力と区別できません
- **F66** (major, segment 123): 「ドル建て価値」 can imply the output is denominated in dollars. The class is determined by converting its value at the day's close.  
  Proposed fix: その日の終値で換算したドル額：小口は100ドル未満、中口は100–10,000ドル、大口は10,000ドル超
- **F67** (minor, segment 125): 「二番目の情報源」 sounds like a ranked source rather than a separate source used for the calm-day classification.  
  Proposed fix: 別の情報源である
- **F68** (major, segment 127): 「帯の割合」 can refer to band width rather than the share of outputs falling in the band. 「印を付けません」 could imply marking outputs rather than classifying them for the measure.  
  Proposed fix: 報告する割合は、近傍帯に入る出力の割合から、3–5%離れた帯に入る出力の割合の半分を差し引いたものです。離れた帯の合計幅は、近傍帯のおよそ二倍です。これは正味の推定値であり、該当する出力を特定して数えた件数ではありません。0.50ドル未満の出力はドルで切りがいいとは分類しませんが、分母には含めます。
- **F69** (minor, segment 132): 「比較できるか？」 uses the plain form. Keep the heading and the reference in segment 32 identical.  
  Proposed fix: 二つの指標は比較できますか？
- **F70** (minor, segment 133): 「慎重に比べる場合に限り、できます」 is a mechanical construction.  
  Proposed fix: 比較するには注意が必要です。二つの検定は仕組みが異なり、偏りは両方向に働きます。
- **F71** (minor, segment 136): 「ライトニング」 changes the network's name, and 「法定通貨で金額を入力するウォレット」 makes the wallet sound like the party entering the amount.  
  Proposed fix: 手数料の負担とLightningによって、sats を基準に金額を考えるユーザーがブロックチェーンの外に移った可能性があります。法定通貨での金額入力に対応するウォレットや「Xドル分購入」型の出金では、価格がなくてもドルで切りのいい出力が生じます。
- **F72** (critical, segment 137): 「0.01%」「0.1% を差し引く」 can read as relative reductions of the observed bitcoin shares. The stated uniform-chance percentages are absolute shares of eligible outputs that are subtracted from the respective measures.  
  Proposed fix: プロトコルに従い、偶然の一致が一様に起きると仮定して、全対象出力の0.01%に相当する分を10,000 sats の指標から、0.1%に相当する分を1,000 sats の指標から差し引いても、どの結果も覆りません。ただし、2026年に1,000 sats の整数倍の割合がドルで切りのいい割合を上回る幅は、0.03パーセントポイントに縮まります。
- **F73** (minor, segment 138): 「人々の勘定の仕方」 can suggest bookkeeping or arithmetic rather than which money people count in.  
  Proposed fix: ドルの優位は測定されたパターンとして記述し、人々がどの通貨を基準に金額を考えているかについての確定した事実とはみなしていません。
- **F74** (minor, segment 141): 「件数は精密になります」 is a calque. The following reference to 「タイミング」 also leaves unclear that the uncertainty concerns the timing of the price measurement.  
  Proposed fix: 出力が数百万件あるため、精度の高い集計ができますが、出力は人や支払いの独立した観測ではありません。平穏日の区間には、価格データの出所や採用時点、測定仕様に起因する誤差は反映されません。
- **F75** (major, segment 142): 「近傍から背景の半分を引いたもの」 does not say that the quantities being subtracted are shares of outputs, not distances or band widths.  
  Proposed fix: このページで使う正味の割合（近傍帯に入る出力の割合から、偶然の一致を見積もる帯に入る出力の割合の半分を引いたもの）。
- **F76** (minor, segment 145): 「偶然の帯」 reads as a band that happens to exist, rather than the bands used to estimate chance matches.  
  Proposed fix: 偶然の一致を見積もる帯
- **F77** (minor, segment 147): 「十二月9日」 mixes numeral styles instead of following the glossary's Japanese date format.  
  Proposed fix: 2026年（12月9日まで）
- **F78** (major, segment 149): In 「同じファイル、SHA-256 … を使っており、これは…記録されています」 the object recorded in the logs is unclear: it can be read as the entire price file rather than its SHA-256 identifier.  
  Proposed fix: 両方のスキャンで同じファイルを使用しました。このファイルの SHA-256 ハッシュ <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code> は、12月9日に意思決定ログに記録され、実行ログにも記録されています。
- **F79** (minor, segment 172): 「ビットコインで切りのいい割合がドルを上回る」 compares a share with a currency rather than with the corresponding dollar share.  
  Proposed fix: シンプルなトランザクションの大口出力：ビットコインで切りのいい金額の割合が、ドルで切りのいい金額の割合を上回る
- **F80** (major, segment 177): 「減少は成り立ちます」 leaves the decline unidentified immediately after the 1,000-sat result is mentioned. The next sentence distinguishes this confirmed decline from the descriptive 10,000-sat decline.  
  Proposed fix: 1,000 sats の基準による結果は見出しの数値の横に示しており、1,000 sats の整数倍の割合の低下も確認されています。
- **F81** (minor, segment 178): 「説明できるか？」 uses the plain form.  
  Proposed fix: ボラティリティで交差を説明できますか？
- **F82** (major, segment 179): 「日を一日ずつ再標本化」 can sound like resampling observations separately within each day. The bootstrap draws individual days as its units.  
  Proposed fix: このブートストラップは一日を一つの単位として再標本化するため、隣り合う日の関連を無視しており、区間はやや狭すぎます。
- **F83** (major, segment 183): 「10,000 sats で切りがいい」 leaves the exact-multiple criterion unclear in the table's standalone column label.  
  Proposed fix: 10,000 sats の整数倍
- **F84** (minor, segment 223): 「十二月8日」 mixes numeral styles instead of following the glossary's Japanese date format.  
  Proposed fix: 2026年（12月8日まで）
- **F85** (minor, segment 227): 「私たちが歪みを疑っている年」 is mechanical and leaves unclear what may have been distorted.  
  Proposed fix: 優劣判定なしだった二年、2023–24年は、私たちが測定結果に歪みが生じた可能性を疑っている年です。
- **F86** (minor, segment 228): 「交差が起こり得た 2014 年以降のどの年」 can read as characterizing all years from 2014 onward as possible crossover years. The English applies the statement to the years in which the crossover could fall.  
  Proposed fix: これは、2014年以降で交差年となり得るどの年にも影響しません。
- **F87** (minor, segment 229): 「どれだけ頑健か？」 asks about robustness rather than directly asking how sensitive the decline is to the checks, and uses the plain form.  
  Proposed fix: 条件を変えると、減少の結果はどの程度変わりますか？
- **F88** (major, segment 230): 「1,000 sats で切りのいい小口出力」 does not specify the exact-multiple criterion for the sensitivity table.  
  Proposed fix: 各行では、金額が1,000 sats の整数倍である小口出力の割合を、初期の期間と2022–26年とで比較しています。
- **F89** (minor, segment 237): 「2015年七月〜9月」 mixes numeral styles in the date range.  
  Proposed fix: 初期の期間から2015年7月から9月までを除外（2015年のフラッド攻撃）
- **F90** (minor, segment 239): 「ダイスギャンブルとスパムの年の後の」 is a mechanical rendering that obscures where the initial comparison period starts.  
  Proposed fix: ダイスギャンブルやスパムの活動があった年より後の、2016年を初期の期間の開始年とします。
- **F91** (minor, segment 240): 「トークンの感度分析」 can sound like an analysis of how sensitive the tokens are. This is a sensitivity analysis concerning token outputs.  
  Proposed fix: トークン出力に関する感度分析（探索的）
- **F92** (minor, segment 241): 「60.0 百万件」 and 「最近の分母」 are mechanical. The cap belongs to the analysis, and the affected denominators are those for the later period.  
  Proposed fix: 集計上、2022–26年のシンプルなトランザクションの小口出力の件数に、2022年の水準（年60,000,000件、2026年は343日分で按分）を上限として設け、それを超える出力はすべてビットコインで切りがよくないものとして扱います。これにより後期の分母が小さくなり、後期の割合は上がります
- **F93** (major, segment 243): 「グループが空になった可能性」 means that the simple group may have had zero outputs. In context, “emptied” refers to the possibility that exchanges moving to batches substantially depleted that group, which was still measured.  
  Proposed fix: 取引所がバッチトランザクションに移行したことで、シンプルなトランザクションのグループの出力が大幅に減った可能性を考慮し、統合を除くすべての形状をまとめたもの
- **F94** (major, segment 246): 「技術的な成果物のレビューで生成された出力結果」 reads as though the review generated the outputs. The review examined the run outputs line by line.  
  Proposed fix: 技術的な成果物のレビューでは、実行結果を一行ずつ確認しました。その後、別の AI レッドチームがプロトコル、コード、実行結果に照らしてページの草稿をレビューしました。
- **F95** (minor, segment 248): 「約 1.28 十億個」 uses an unnatural scale construction in Japanese.  
  Proposed fix: ブロック613,999までの、金額がゼロではない約1,280,000,000件の出力について、金額が小数点以下の何桁まで記されているかを集計したものです。
- **F96** (critical, segment 248): 「ビットコインの整数枚の金額は…10%…0.6%に下がりました」 makes the amount itself the thing that fell. The percentages are shares of outputs whose amounts are whole bitcoins.  
  Proposed fix: BTCで表すと整数になる金額の出力が占める割合は、2012年の約10%から、2019年以降は約0.6%に下がりました。
- **F97** (minor, segment 249): 「Kappos らによる共著」 makes the link label an awkward description of a joint work rather than naming the authors.  
  Proposed fix: <a href="https://arxiv.org/abs/2403.00523">Kappos ら</a>
- **F98** (minor, segment 249): 「約 187 百万件」 and 「ちょうどの整数ドル」 are mechanical. The latter refers specifically to an exact whole-dollar amount.  
  Proposed fix: 「約187,000,000件の送金」および「その指標（ドルで表すと整数になる金額）」。
- **F99** (major, segment 250): 「平穏日のチェックを行います」 can read as a future plan. The check is part of the completed analysis.  
  Proposed fix: 価格の変動の影響を確認するため、平穏日に限ったチェックも行いました。
- **F100** (major, segment 250): 「2025 年と 2026 年のこれまで」 leaves the partial-year qualifier's scope unclear. 「10,000 sats の割合」「1,000 sats の割合」 also do not identify the exact-multiple measures in this statement of the new result.  
  Proposed fix: シンプルなトランザクションの小口出力では、2025年と、2026年の集計時点までのいずれでも、すべての日を対象にした場合と平穏日に限った場合の両方で、ドルで切りのいい正味の割合が10,000 sats の整数倍の割合を上回りますが、1,000 sats の整数倍の割合は上回りません。
- **F101** (major, segment 250): 「大口の出力ではビットコインで切りのいい割合がはるかに高い」 can be read as comparing large with small outputs. The large-output finding is the much higher bitcoin share relative to the dollar share.  
  Proposed fix: 金額区分による対比、つまり大口出力ではドルよりビットコインで切りのいい金額の割合がはるかに高いことも、新しい測定結果です。ただし、その一部は固定された sats の刻みによるものかもしれません。
- **F102** (minor, segment 256): 「レビューフォルダー」 translates the folder name “reviews,” making the named location harder to identify.  
  Proposed fix: すべての指摘と私たちの回答は reviews フォルダーにあります。
- **F103** (major, segment 270): 「25 件の知見」 turns the red team's review findings into research findings. The audit trail is counting review observations or issues answered by the authors.  
  Proposed fix: 完了（2026年12月10日）：25件の指摘、すべてに回答（第3層）
- **F104** (major, segment 272): 「15 件の知見」 mislabels review findings as research findings and conflicts with 「指摘」 in segment 256.  
  Proposed fix: 完了（2026年12月10日）：15件の指摘、すべてに回答（第3層）
- **F105** (major, segment 274): 「12 件の知見」 mislabels review findings as research findings and conflicts with 「指摘」 in segment 256.  
  Proposed fix: 完了（2026年12月10日）：12件の指摘、すべてに回答（第3層）
- **F106** (minor, segment 276): 「Kappos らによる共著」 describes a joint work rather than naming the authors. Match the author label in segment 249.  
  Proposed fix: <a href="https://arxiv.org/abs/2403.00523">Kappos ら</a>
- **F107** (major, segment 280): 「ライセンスを付け直せるものではありません」 is unclear about whether the barrier is technical or legal. The English discloses that the project does not hold the right to relicense the two series.  
  Proposed fix: 二つの価格系列について、私たちには別のライセンスを付与する権限がありません。
- **F108** (major, segment 281): 「修正のチェック」 can mean that the amendment itself was checked. The English refers to a check specified by the amendment.  
  Proposed fix: このページのすべての数値は、凍結した検定、修正で定めたチェック、または探索的と明示した計算のいずれかに結び付いています。
- **F109** (major, segment 283): 「25 件の知見」 and 「すべての知見」 label review findings as research findings, unlike the audit disclosure in segment 256.  
  Proposed fix: <b>レビュー：</b><a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">成果物のレビュー、AI レッドチーム（25件の指摘）、二回の外部 AI レビュー</a>。編集を加えず、すべての指摘に私たちの回答を付けています。
- **F110** (minor, segment 287): 「偶然分」 is mechanical and does not identify what is being subtracted as chance matches.  
  Proposed fix: <a href="/methods/measures/#round-usd-net">ドルで切りがいい割合（偶然の一致として見込まれる分を差し引いた値）</a>
- **F111** (minor, segment 305): 「言及したすべての情報源」 is broader than “every named source.” 「リンクの開放」 suggests unlocking previously restricted links, which is not stated.  
  Proposed fix: 「名称を挙げたすべての情報源にリンクを付け」および <span class="muted">理由：創設者が公開済みのページを見直し、読みやすさとリンク先へのアクセスを確認したためです。</span>

## Could not verify

- Segment 85: the supplied material does not establish whether the English link text is the destination page's formal title or descriptive link copy. The fix treats it as a title-like citation.
- Segment 256: the supplied material does not show the underlying directory listing, so the on-disk capitalization of the folder identified as “reviews” could not be checked.
