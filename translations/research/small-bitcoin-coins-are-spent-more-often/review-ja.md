# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `047192c8ee436ee88ef6cc07fee244719a6fa4f450582be36502bbc211161c25`; 50751 tokens in, 15735 out; about $0.13.

## Verdict

Only after the fixes below. The main publication blockers are passages that turn a spending rate into a raw amount or a count, wording that blurs the distinction between exploratory estimates and final test results, and standalone chart text that does not identify the measure clearly enough.

## Findings

- **F1** (critical, segment 2): 「全体では使われる量が減り」 describes a fall in the raw amount moved, not in the share of existing bitcoin moved. The standalone description also leaves 「同じ年齢のコイン」 and the study's meaning of 「使われる」 unexplained.  
  Proposed fix: ビットコインでは、コイン（一つひとつに分かれたビットコインのかたまり）のうち、0.01 BTC未満の少額のコインが、2013–16年の同じ経過年数のコインより頻繁に使われています（ここで「使われる」とは、移動することです）。一方、ビットコイン全体で見ると、すでに存在していた量のうち一年で使われる割合は低下しました。その低下のうち、コインが古くなっただけで説明できる割合は、まだ確定していません。
- **F2** (major, segment 5): 「目にしたことがあるかもしれません」 weakens “have probably seen” to a mere possibility. The article also starts using 「コイン」 and 「使う」 without explaining the unit or distinguishing movement from payment until later.  
  Proposed fix: 「ビットコインはもう誰も使わず、ただ眠っている」という趣旨の主張を、おそらくどこかで目にしたことがあるでしょう。ビットコインでは、それを確かめられます。ビットコインはコインと呼ばれる一つひとつのかたまりに分かれていて、一枚一枚の移動がすべて公開記録に残るからです。ここでコインが「使われる」とは、移動することで、誰かに支払われるとは限りません。
- **F3** (critical, segment 6): 「すでに存在していたビットコインから使われる量は、減りました」 presents the slowdown as a decrease in raw bitcoin volume rather than a decrease relative to existing bitcoin.  
  Proposed fix: すでに存在していたビットコインのうち、一年で使われる割合は下がりましたが、まったく使われなくなったわけではありません。
- **F4** (critical, segment 7): 「使われた量は…少なくなりました」 makes the 2016–17 versus 2023–25 comparison one of raw amounts rather than annual shares of the existing stock.  
  Proposed fix: 鈍化はしました。すでに存在していたビットコインのうち一年で使われた割合は、2016–17年より2023–25年のほうが低くなりました。
- **F5** (critical, segment 11): 「既存のビットコインが使われる量は減りました」 changes the main value finding into a claim about the raw amount. The standalone sentence also does not explain what makes the comparison coins 「同じ年齢」.  
  Proposed fix: <b>ビットコインでは、2023–25年に少額のコインが、2013–16年の同じ経過年数のコインより頻繁に使われました。一方、すでに存在していたビットコインのうち一年で使われた割合は低下しました。その低下のうち、単にコインが古くなったことで説明できる割合は、まだ確定していません。</b>
- **F6** (major, segment 14): The reusable lead 「少額のコインは、より頻繁に使われました」 does not identify Bitcoin. Read alone in Japanese, 「少額のコイン」 can mean low-denomination physical coins.  
  Proposed fix: <b>ビットコインでは、2023–25年に少額のコインが、2013–16年の同じ経過年数のコインより頻繁に使われました。</b>
- **F7** (critical, segment 15): The bold lead says 「使われる量が減りました」, although the following figures compare the amount moved each year with the amount contained in the existing coins.  
  Proposed fix: <b>すでに存在していたビットコインのうち、一年で使われた割合は低下しました。</b>
- **F8** (critical, segment 18): 「使われ方が速くなったこと以外に」 treats faster spending as something that happened. The English presents it as one possible explanation for the small-coin result, not as an observed change in how comparable coins are used.  
  Proposed fix: 以下では、ビットコイン全体では動きが鈍る一方で、少額のコインがより頻繁に使われるという二つの結果がどう両立するのかを見ます。また、同じようなコインが以前より早く使われるようになったという説明のほかに、少額のコインの結果を説明しうる要因も見ます。
- **F9** (critical, segment 22): 「大部分だと確定したわけではありません」 can suggest that only a large majority remains unestablished. Here the distinction is whether ageing explains more than half.  
  Proposed fix: すでに存在するビットコインについては、コインが古くなったことは鈍化の一因ですが、鈍化の過半を説明するかどうかは確定していません。
- **F10** (major, segment 25): 「どれだけ多く使われたか」 can mean how much bitcoin was used, whereas the chart compares annual use frequency per coin.  
  Proposed fix: ビットコインのコインを金額帯別に分け、2013–16年の同じ経過年数のコインより一年に何回多く使われたかを比較。2014年から2026年。
- **F11** (major, segment 26): The standalone alt text uses 「枚数ベースの残差」 without saying what was subtracted or what 「+0.18」 measures. A reader cannot tell whether it means coins, bitcoin or a rate.  
  Proposed fix: ビットコインのコインを金額帯別に分け、一枚当たりの年間使用回数が2013–16年の同じ経過年数のコインと比べてどれだけ違ったかを示す折れ線グラフです。期間は2014年から2026年です。0.01 BTC未満では2018年以降ゼロを上回り、2023–25年には一枚当たり年約 +0.18回でした。それより大きい金額帯ではゼロ付近かそれ以下でした。
- **F12** (major, segment 31): The duplicate alt text again leaves 「枚数ベースの残差」 and the unit of 「+0.18」 unexplained.  
  Proposed fix: ビットコインのコインを金額帯別に分け、一枚当たりの年間使用回数が2013–16年の同じ経過年数のコインと比べてどれだけ違ったかを示す折れ線グラフです。期間は2014年から2026年です。0.01 BTC未満では2018年以降ゼロを上回り、2023–25年には一枚当たり年約 +0.18回でした。それより大きい金額帯ではゼロ付近かそれ以下でした。
- **F13** (major, segment 36): 「各線は一つのコインの大きさを表します」 reads as though each line shows the size of an individual coin. Each line represents a size group.  
  Proposed fix: <b>読み方：</b>各線は一つの金額帯を表します。ゼロより上なら、その金額帯のコインは2013–16年の同じ年齢のコインより頻繁に使われ、ゼロより下なら、使われる頻度が低かったことを示します。
- **F14** (major, segment 48): 「コインが使われることが減っている」 can be read as a finding about the number or frequency of coins used. This chart measures the share of existing bitcoin moved per year.  
  Proposed fix: ビットコインでは、既存のコインに含まれる量のうち一年で使われた割合が低下しました。一因は、コインが古くなったことです。
- **F15** (major, segment 49): 「既存のコインの量が一年に使われる回数」 sounds like a count of times the existing coins themselves were used. The unit is the amount moved per year as a multiple of the starting amount.  
  Proposed fix: 一年で使われたビットコインの量は、期初に存在したコインに含まれる量の何倍か：実測値と二つの比較
- **F16** (major, segment 50): The standalone alt text calls the measure 「使用速度」 and the model line 「古くなったことだけによる予測」 without identifying the annual ratio or stating what the comparison keeps unchanged.  
  Proposed fix: ビットコインで、期初のコインに含まれる量を基準に、一年で使われた量を示す三本の線です。期間は2012年から2026年です。実測値は2016–17年の約0.99倍から2023–25年の0.63倍に低下しました。年齢別の使用率は変わらず、年齢構成だけが変わったとした場合の推定値は0.79倍から0.60倍に低下しました。年齢構成を固定した場合の低下はさらに小幅でした。
- **F17** (major, segment 53): 「年齢は 2013–16年のまま」 suggests that individual coins' ages were held fixed. The line holds the distribution of ages fixed.  
  Proposed fix: 年齢構成を2013–16年のままに固定
- **F18** (major, segment 55): The duplicate alt text again leaves 「使用速度」 and the basis of the ageing-only comparison unexplained.  
  Proposed fix: ビットコインで、期初のコインに含まれる量を基準に、一年で使われた量を示す三本の線です。期間は2012年から2026年です。実測値は2016–17年の約0.99倍から2023–25年の0.63倍に低下しました。年齢別の使用率は変わらず、年齢構成だけが変わったとした場合の推定値は0.79倍から0.60倍に低下しました。年齢構成を固定した場合の低下はさらに小幅でした。
- **F19** (major, segment 58): The repeated label 「年齢は 2013–16年のまま」 again says ages rather than age composition.  
  Proposed fix: 年齢構成を2013–16年のままに固定
- **F20** (major, segment 60): 「古いコインだけが生み出したはずの動き」 and 「古いコインだけで」 make the dashed line sound like movement generated by a subset of old coins. It is a counterfactual for the whole existing stock, with only its age composition changing.  
  Proposed fix: 灰色の破線は、各年齢のコインが2013–16年と同じ頻度で使われ、年齢構成だけが変わったとした場合の推定値です。この仮定では、コインが古くなったことだけで、低下の約半分が説明されることになります（範囲は39%から96%）。
- **F21** (major, segment 65): 「年齢を固定」 describes freezing ages, not holding the stock's age composition constant.  
  Proposed fix: 年齢構成を固定
- **F22** (major, segment 70): In 「トランザクションの残りを戻す方法（おつりと呼ばれます）」 the parenthetical appears to name the method of returning the remainder. “Change” names the remainder returned, not the method.  
  Proposed fix: ウォレットがトランザクションの残り（おつり）を返す方法の変化は、その一例です。
- **F23** (major, segment 79): At its first use, 「チェーン」 is left unexplained in a central limitation about what the public record can show.  
  Proposed fix: 同じ所有者のウォレット間でコインが移動すると、年齢は再びゼロから始まります。チェーン（ビットコインの公開取引記録）を見ても、誰かがビットコインをどのくらいの期間保有していたかは分かりません。
- **F24** (critical, segment 80): 「結果を見る前に基準を決めた検定でもありません」 can say that the threshold was set after seeing the final test result. The disclosure is that rough exploratory estimates were seen before setting the threshold, not that the final run preceded it.  
  Proposed fix: <b>ぎりぎりの合格で、事前にデータを見ずに行った検定でもありません。</b>少額のコインの結果は私たちが設定した検定に合格しましたが、ぎりぎりであり、確立されているとは言えません。この検定の基準は、探索段階のおおまかな推定値を見たあとで決めたため、データを事前に見ずに立てた予測ではありませんでした。
- **F25** (major, segment 85): 「もっと後の時期」 drops “months” and could include simply a later week. The question contrasts the first weeks with later months of the same first year.  
  Proposed fix: コインが作られてから最初の一年のうち、使われる時期は、初めの数週間から同じ一年のもっと後の月に移ったのでしょうか。
- **F26** (major, segment 99): 「今後の改訂は…公開し」 can imply that a revision is planned. “Any later revision would” states a publication policy only if there is a revision.  
  Proposed fix: 今後改訂する場合は、日付を付けた新しいバージョンとして公開し、このバージョンも残します。
- **F27** (critical, segment 102): 「同じ年齢では少額のコインのほうが頻繁に」 invites a comparison with larger coins of the same age instead of the historical comparison with coins of the same age. 「この研究は」 also does not clearly distinguish the linked study from the current one.  
  Proposed fix: リンク先の研究では、コインの金額帯ごとに、その金額帯の残高に対する回転率を測っています。本研究では、既存のコインの年齢構成と各年齢での使用頻度を切り分け、少額のコインが過去の同じ年齢のコインより頻繁に使われたことを見いだしました。
- **F28** (critical, segment 106): 「2022年以降」 includes 2022. “After 2022” excludes it.  
  Proposed fix: 2022年より後に、
- **F29** (critical, segment 121): 「結果を見る前に基準を定めたものではありません」 blurs whether the authors had already seen the final result. The source distinguishes prior exploration from the later run under a frozen test.  
  Proposed fix: 凍結した検定は一つ（P016c）です。事前にデータを見ずに行った検定ではなく、探索段階の推定値を見たうえで、実行前に基準を定めました。
- **F30** (major, segment 126): 「コインベースのフラグ」 is unglossed and can be read as a flag for the Coinbase exchange. This validation grouping uses whether the output came from a block's reward transaction.  
  Proposed fix: スキャンの最終残高は、ブロック 979,718 時点の UTXO スナップショットと、作成区間、大きさ、coinbase（採掘者がブロック報酬を受け取るトランザクション）の出力かどうかで分けて比較しました。
- **F31** (critical, segment 127): 「結果を見る前に基準を定めたものではない」 can imply that the thresholds followed the test result rather than the exploratory yearly tabulation.  
  Proposed fix: <b>事前にデータを見ずに行った検定ではない：</b>主要な年次系列は探索中に集計しており、閾値はその後に定めました。
- **F32** (critical, segment 134): 「基準…は満たされておらず、否定もされていません」 can mean that the validity of the threshold was not challenged. The result is unresolved because the interval does not support either verdict.  
  Proposed fix: 区間の下限は基準の0.5に達していませんが、区間の上限も0.5を下回ってはいないため、不支持とも判定されません。
- **F33** (critical, segment 135): 「立証されていません」 introduces a proof standard for “neither … is established,” changing how the reader can interpret the unresolved result.  
  Proposed fix: 「意味のある低下なし」（少なくとも 0.75）とも「意味のある低下」とも確定していません。
- **F34** (major, segment 172): 「その四半期中に使われた量」 narrows “the spending during the quarter” to amount only. The extraction records are also used to derive the count measure.  
  Proposed fix: それらの記録から、各四半期の期初ストックと、その四半期中に使われた出力の数およびビットコインの量が求まります。
- **F35** (critical, segment 179): 「バージョン 2 は…修正（2.1）、2.2 で加えた文献、2.3 で加えた…表を含みます」 assigns later additions to version 2. The English says the current version 2.4 incorporates them.  
  Proposed fix: <b>バージョン：</b>このページはバージョン 2.4 です。四半期の開始時点での厳密なデータに基づくバージョン 2 に、下記の修正（2.1）、2.2 で追加した文献、2.3 で追加した「代替設定でも残るもの」の表を反映したものです。
- **F36** (major, segment 187): The heading 「少額のコインは以前より頻繁に使われている」 does not say Bitcoin and can be read as a heading about ordinary low-denomination coins.  
  Proposed fix: ビットコインでは、少額のコインが以前より頻繁に使われています
- **F37** (major, segment 194): 「コインの量全体」 does not distinguish the amount of bitcoin from the number of coins. The chart shows how the existing bitcoin amount is distributed by coin age.  
  Proposed fix: 使われずに経過した期間別に見た、既存のコインに含まれるビットコインの量の内訳、2012–2026年
- **F38** (major, segment 195): In 「既存のコインの量（1,000 sats以上、各四半期の初めに数えたもの）」 the minimum appears to qualify the aggregate quantity, not each eligible coin. The alt text also does not clearly rule out a share of coin count.  
  Proposed fix: ビットコインの既存のコインを作られてからの期間で分け、各グループがビットコインの総量に占める割合を示す積み上げ面グラフです。2012年から2026年まで、各四半期の初めに存在した一枚当たり1,000 sats以上のコインが対象です。四年以上経ったコインに含まれる割合は2016年に21%、2025年に39%でした。
- **F39** (major, segment 202): 「ビットコインの 2016年に 21%、2025年に 39%」 breaks the grammatical link between the two percentages and their denominator.  
  Proposed fix: 4年以上経ったコインに含まれるビットコインは、既存のコインに含まれる総量のうち、2016年に21%、2025年に39%を占めました。ラベル：2026年。
- **F40** (major, segment 203): The duplicate alt text again attaches 「1,000 sats以上」 to 「既存のコインの量」 rather than to the individual coins eligible for inclusion.  
  Proposed fix: ビットコインの既存のコインを作られてからの期間で分け、各グループがビットコインの総量に占める割合を示す積み上げ面グラフです。2012年から2026年まで、各四半期の初めに存在した一枚当たり1,000 sats以上のコインが対象です。四年以上経ったコインに含まれる割合は2016年に21%、2025年に39%でした。
- **F41** (major, segment 223): The chart name 「古いコインが鈍化の一部を説明する」 does not match the corresponding heading in the full chart notes at segment 292.  
  Proposed fix: 記事内のグラフ「ビットコインの動きが鈍化した一因は、コインが古くなったことです」は、この両方を示しています。
- **F42** (major, segment 224): 「未解決」 substitutes the formal outcome label for the prose hedge “not settled.” The heading asks how much ageing explains; that is not the same as the formal verdict on whether ageing explains at least half.  
  Proposed fix: 鈍化のうち、コインが古くなっただけで説明できるのはどれほどですか。まだ確定していません。
- **F43** (critical, segment 226): 「使われる量は 2016–17年より約 18% 低く」 attaches the 18% estimate to raw volume. The counterfactual compares the annual share of existing bitcoin moved at a fixed age mix.  
  Proposed fix: 二つ目：コインの年齢構成が2013–16年のままだったとしても、既存のビットコインのうち一年で使われる割合は大きく下がったでしょうか。その場合、その割合は2016–17年より約18%低くなっていたと推定され、低下率の範囲は1%から32%です。
- **F44** (major, segment 235): 「三つの起点期間」 sounds like three different starts to the observed time series. The dots compare three reference periods.  
  Proposed fix: 点：比較の基準とした三つの期間。網掛け：主な年齢区分を使った場合の95%区間。
- **F45** (major, segment 241): The repeated 「三つの起点期間」 obscures that the periods are alternative comparison baselines.  
  Proposed fix: 点：比較の基準とした三つの期間。網掛け：主な年齢区分を使った場合の95%区間。
- **F46** (major, segment 242): 「三つの異なる起点期間」 again suggests changing when the study starts, rather than changing the baseline against which spending by age is compared.  
  Proposed fix: 各点は一回の実行です（比較の基準とする三つの期間と、コインの最小額三通りの組み合わせです。最小額による違いはほとんどありません）。
- **F47** (major, segment 258): 「古いコインは以前より使われている」 lacks the glossary-required Bitcoin subject and can be read as a frequency finding. The following comparison is based on the share of bitcoin moved.  
  Proposed fix: ビットコインでは、古いコインに含まれる量のうち一年で使われた割合が以前より高くなりました
- **F48** (major, segment 260): 「若いコインよりはるかに少ない」 has no explicit measure and can mean that there are far fewer old coins. It is the share of bitcoin moved that is lower.  
  Proposed fix: ビットコインでは、古いコインに含まれる量のうち一年で使われた割合は、以前より高くなりましたが、若いコインよりはるかに低いままでした
- **F49** (major, segment 261): 「コインの年齢別に見た、毎年使われたビットコインの割合」 can mean the age breakdown of all bitcoin moved, rather than the share moved within each age group.  
  Proposed fix: 各年齢のコインに含まれるビットコインのうち、一年で使われた割合：三つの期間の比較
- **F50** (critical, segment 278): 「低いほど、使われる頻度が低い」 substitutes frequency for the chart's value-based measure. The vertical axis is the fraction of bitcoin moved each year relative to the amount in coins of that age.  
  Proposed fix: 左から右へ、コインの年齢が高くなります。線が下にあるほど、その年齢のコインに含まれるビットコインのうち、一年で使われた割合が低かったことを示します。目盛りは格子線ごとに十倍になるため、ごく低い割合から高い割合までを一つのグラフに示せます。
- **F51** (major, segment 291): The reusable heading leaves 「少額のコイン」 unqualified, and 「各線は一つのコインの大きさを表します」 can say that each line represents the size of a single coin rather than a size group.  
  Proposed fix: <b>ビットコインでは、少額のコインは過去の同じ経過年数のコインより頻繁に使われています。</b>各線は一つの金額帯を表します。ゼロより上なら、その金額帯のコインは2013–16年の同じ年齢のコインより頻繁に使われ、ゼロより下なら、使われる頻度が低かったことを示します。
- **F52** (major, segment 292): 「古いコインは、鈍化の一部を説明します」 lacks the Bitcoin subject. 「古いコインが生み出したはずの動き」 also makes the model sound like a tally of movement generated by old coins alone rather than a comparison that varies the age composition of the whole stock.  
  Proposed fix: <b>ビットコインの動きが鈍化した一因は、コインが古くなったことです。</b>オレンジの線が実測値です。灰色の破線は一つ目の比較です。各年齢のコインが2013–16年と同じ頻度で使われ、年齢構成だけが変わったとした場合の推定値を示します。
- **F53** (critical, segment 294): 「各年齢での使われる頻度の低下」 turns the second explanation for the value-based slowdown into one about count frequency. Here the comparison is how much bitcoin moved relative to the amount in coins at each age.  
  Proposed fix: 動くビットコインの量については、結果は、コインが古くなったという説明とも、各年齢のコインに含まれるビットコインのうち使われた割合が低下したという説明とも整合的です。ただし、どちらがどれだけを説明するかは、証拠からは確定できません。
- **F54** (major, segment 300): 「以前より使われなくなっているのか」 can be read as asking whether those coins stopped being used. The source asks whether they were used less often.  
  Proposed fix: ある年齢のコインが以前より低い頻度で使われるようになったのか、コイン全体が古くなったのかを、別々に問うことができます。
- **F55** (major, segment 305): 「ライトニングネットワークのようなセカンドレイヤー」 leaves both terms unexplained at first use, making it hard for a general reader to understand which payments are missing from the record.  
  Proposed fix: <b>対象外のもの。</b>1,000 sats未満のコインは対象外です。また、ビットコインのブロックチェーンの外で支払いを処理するライトニングネットワークなどの仕組み（セカンドレイヤー）を通じた支払いは、公開記録に現れません。
- **F56** (critical, segment 306): The heading 「結果を見る前に基準を定めたものではありません」 suggests final-result knowledge may have preceded threshold setting, whereas the next sentence identifies prior exploratory figures.  
  Proposed fix: <b>事前にデータを見ずに行った検定ではありません。</b>
- **F57** (major, segment 345): 「金額ベース」 does not identify the value unit and can suggest a price or fiat-value measure. The linked measure weights by bitcoin amount, not currency prices or output count.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">既存ストックの使用速度（ビットコイン量ベース）</a> <span class="muted">（バージョン 1）</span>

## Could not verify

- I could not check the exact Japanese headings or measure names on linked pages not included in the submission, or inspect the rendered chart images and their labels.
- In segment 136, the English construction “at the start of their 1,000-block bin instead of exactly at quarter starts moved … from 0.74 … to 0.54” can be read as reversing the direction of the correction. The surrounding segments identify 0.74 as the proxy result and 0.54 as the corrected result; the translation follows that mapping.
