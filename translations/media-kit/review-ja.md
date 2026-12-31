# Translation review: /ja/media-kit/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `eeeea02a8a38539d65c0fd5f9becc4c848b7de9a1ec38021dc81e582e442837e`; 37656 tokens in, 21058 out; about $0.14.

## Verdict

Only after the fixes below. The Japanese repeatedly turns assigned fees into costs borne by coins, obscures several chart measures and comparisons, and leaves the linked study titles inaccessible to Japanese readers. These changes affect what readers understand the studies to have measured and found.

## Findings

- **F1** (major, segment 2): 「知見とその条件」reads as conditions under which the findings apply, rather than qualifications readers should keep in mind when interpreting them.  
  Proposed fix: 記者・ライター向け：ビットコインの経済に関する主な知見と解釈上の留意点、無料で使えるチャート、出典の明記と引用の方法、メディア向けの連絡先。
- **F2** (major, segment 12): “On Bitcoin, small coins carry far more fees than value” is left entirely in English. Keep the linked title and add its Japanese translation in brackets.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [ビットコインでは、少額のコインに割り当てられた手数料の割合は、ビットコイン全体に占める割合を大きく上回りました]</a>
- **F3** (major, segment 15): The first explanatory use of 「コイン」 does not define it as a separate piece of bitcoin. 「そのコインが占めるビットコインの割合」also leaves the stock comparison less explicit than “their share of bitcoin held.”  
  Proposed fix: 2018–25年のうち検証した五つの年では、0.01ビットコイン未満のコイン（ビットコインを構成する個々のひとかたまり）に割り当てられた手数料の割合は、それらのコインに含まれる量がビットコイン全体に占める割合の約60〜140倍でした。
- **F4** (critical, segment 19): 「手数料全体の約12%から57%を負担していました」says the coins bore the fees. The percentages refer to fees attributed to the coins, not who bore them.  
  Proposed fix: ビットコインでは、2015年から2026年12月20日までの各年で、0.01ビットコイン未満のコインが占める量はビットコイン全体の半パーセント未満でしたが、それらのコインに割り当てられた手数料は全体の約12%から57%でした。コインは持ち主ではありません。
- **F5** (critical, segment 20): 「負担していました」turns the fee allocation into a claim about who bore the fees.  
  Proposed fix: ビットコインでは、2015年から2026年12月20日までの各年で、0.01ビットコイン未満のコインが占める量はビットコイン全体の半パーセント未満でしたが、それらのコインに割り当てられた手数料は全体の約12%から57%でした。コインは持ち主ではありません。
- **F6** (critical, segment 22): Both 「コインが負担した」 and 「より大きな部分を負担しています」attribute fee-bearing to coins instead of describing the allocation rule.  
  Proposed fix: 2015年から2026年12月20日までの各年について、0.01ビットコイン未満のコインに割り当てられた手数料が全手数料に占める割合と、それらのコインに含まれる量がビットコイン全体に占める割合を示します。金額の大きいコインほど、各手数料のうち大きな割合が割り当てられます。コインは持ち主ではありません。
- **F7** (critical, segment 23): 「負担した」and「負担しています」say coins bore costs; the chart compares assigned shares of fees with shares of bitcoin.  
  Proposed fix: 2015年から2026年12月20日までの各年について、0.01ビットコイン未満のコインに割り当てられた手数料が全手数料に占める割合と、それらのコインに含まれる量がビットコイン全体に占める割合を示します。金額の大きいコインほど、各手数料のうち大きな割合が割り当てられます。コインは持ち主ではありません。
- **F8** (major, segment 32): “Do bigger Bitcoin coins have locks with more keys?” has no Japanese translation.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [金額の大きいビットコインのコインには、より多くの鍵を指定するロックがかかっているのでしょうか]</a>
- **F9** (critical, segment 34): 「最小」makes “tiny” a superlative, changing the group to which the fourfold comparison refers. The same group is called 「ごく少額」in the finding.  
  Proposed fix: 四倍：中程度の金額のコインとごく少額のコインの比較
- **F10** (major, segment 35): At the first use of 「使われた」, there is no gloss distinguishing movement from payment. In this standalone finding, 「ロック」and「一部」also leave readers to infer what was visible and what may be hidden.  
  Proposed fix: 2017–25年のビットコインでは、単独で使われたコインについて、使用条件（ロック）に複数の鍵が記されていた割合は、中程度の金額のコインでごく少額のコインの四倍を超えていました。ここで「使われた」とは記録上で移動したという意味で、支払いとは限りません。一部のロックは記録から見えない可能性があります。
- **F11** (major, segment 36): 「複数の鍵を指定するロックを示す」obscures what was observed, and 「一部は見えていない」does not identify the potentially hidden locks.  
  Proposed fix: <b>知見。</b>2017–25年のビットコインでは、単独で使われたコインについて、使用条件（ロック）に複数の鍵が記されていた割合は、中程度の金額のコインでごく少額のコインの四倍を超えていました。一部のロックは記録から見えない可能性があります。
- **F12** (critical, segment 37): 「コインの大きさは誰かの資産ではなく」can be read as saying the coin is not anyone’s asset. The limitation is that its size does not measure anyone’s wealth.  
  Proposed fix: <b>示していないこと。</b>コインの金額から、誰かがどれほどの資産を持っていたかは分かりません。そのロックも、そのコインがどれほど安全だったかを測る指標ではありません。
- **F13** (critical, segment 39): 「ロックを示したのは、ごく少額のコインが5.0%…」can be read as the size composition of coins showing such a lock. The percentages are the share showing the lock within each size group.  
  Proposed fix: 三つの期間それぞれに二本の棒があります。使用条件（ロック）に複数の鍵が記されていた割合は、ごく少額のコインでは順に5.0%、4.1%、0.5%、中程度の金額のコインでは21.0%、23.7%、11.1%でした。最後の期間では、一部のロックが見えていません。
- **F14** (major, segment 46): “After an hour, was bitcoin spent more often than usual?” has no Japanese translation.  
  Proposed fix: <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual? [ビットコインは、記録に現れてから一時間後に、通常より頻繁に使われたのでしょうか]</a>
- **F15** (critical, segment 48): 「100件につき26件→4件」can be read as counts of transactions or events. The figures refer to coins in this finding.  
  Proposed fix: 100枚あたり26枚 → 4枚
- **F16** (critical, segment 49): 「盛り上がり」does not identify the excess coin count, and 「ごく一部」intensifies “a small part” to a very small part.  
  Proposed fix: ビットコインでは、2015年からの四年間、記録に現れてから約一時間後に使われたコインの数が、見込まれる数を上回っていました。2025年までには、その上回った分のうち、わずかな部分しか残っていませんでした。
- **F17** (critical, segment 50): 「盛り上がりのごく一部」obscures what diminished and strengthens “a small part.”  
  Proposed fix: <b>知見。</b>ビットコインでは、2015年からの四年間、記録に現れてから約一時間後に使われたコインの数が、見込まれる数を上回っていました。2025年までには、その上回った分のうち、わずかな部分しか残っていませんでした。
- **F18** (critical, segment 53): 「棒が高いほど…はるかに多かった」applies “far more” to the height comparison generally. The English reserves that reading for tall bars and contrasts them with very short bars.  
  Proposed fix: 2015年から2025年まで、一年につき一本の棒があります。高い棒は、ビットコインの記録に現れてから一時間後に使われたコインが、その直前や直後に使われたコインよりはるかに多かったことを示します。最初の四本は高く、最後の三本はとても短く、その差はほとんどなくなっていました。
- **F19** (major, segment 56): 「使用が増えていました」can be read as an increase in the amount of bitcoin used or in general usage. 「おおむね低く」does not say what was lower.  
  Proposed fix: 以前のビットコインでは、記録に現れてから一時間後に使われるコインの数が増えていました。月ごとの推移を示す線では、その増加分が2015年から縮小し、ほとんどなくなっています。2018年11月を示す破線より後では、増加分はおおむねそれ以前より小さくなっています。
- **F20** (critical, segment 57): 「六〜七ブロック前のコインが余分に使われる」obscures that six to seven blocks is the age when the coins were used and that the measure is an excess count. 「一段階の低下は…でした」can be read as dating an observed break rather than reporting a best fit.  
  Proposed fix: ビットコインでは、記録に現れてから六〜七ブロックが経過した時点で使われたコインの数が、前後の時点から見込まれる数を上回る幅は、月ごとに見ると2015年から2026年にかけて縮小しました。低下が一度だけ起きたとするモデルでは、2018年11月に低下を置いた場合がデータに最もよく合いました。
- **F21** (major, segment 63): “Do Bitcoin amounts match round dollar figures, like $50?” has no Japanese translation.  
  Proposed fix: <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50? [ビットコインの金額は、$50のようなきりのよいドル額に当たるのでしょうか]</a>
- **F22** (major, segment 65): 「ドルははっきり見つかりました」reads as finding dollars themselves rather than finding a clear pattern in the dollar equivalents of Bitcoin amounts.  
  Proposed fix: ドル換算では、はっきりした傾向が見られました。10,000ドル未満のビットコインの金額100件あたり、50ドルのようなきりのよいドル額に当たるものは、そのすぐ上下の金額から見込まれる件数より約2.7件多くありました。
- **F23** (critical, segment 66): 「はるかに少なくなっています」implies that the other currencies’ round figures became less common over time. The English says they are far less common, not that their frequency declined.  
  Proposed fix: <b>知見。</b>2020年以降の10,000ドル未満のビットコインの金額では、きりのよいドル額に当たるものが、そのすぐ上下の金額に当たるものより多く見られます。きりのよいユーロ、円、ポンド、人民元の額に当たるものは、はるかにまれです。
- **F24** (critical, segment 69): 「上乗せはまったくないことを意味します」is not explicitly limited to yen and pound and can be read as a conclusion about the whole series. 「近い金額より」also leaves the counts being compared unclear.  
  Proposed fix: 2023年から2026年11月までの棒グラフです。対象は10,000ドル未満のビットコインの金額だけです。きりのよい額に当たる件数と、そのすぐ上下の金額から見込まれる件数との差は、100件あたりドルで2.57件、ユーロで0.19件、人民元で0.15件（差が小さく確かなことは言えません）、円で−0.01件、ポンドで−0.09件でした。円とポンドでは、きりのよい額に当たる件数に上振れはありませんでした。
- **F25** (critical, segment 70): 「ドルの余分なきりのよい金額は、ユーロの約13倍」can be read as comparing monetary amounts. The ratio is between excess counts of round amounts.  
  Proposed fix: 2023年以降のビットコインでは、きりのよい額に当たる件数が周辺の金額から見込まれる件数を上回った分は、ドルでユーロの約13倍でした。円とポンドでは、そのような上振れはまったくありませんでした。
- **F26** (major, segment 72): 「きりのよいドルのビットコインの金額」does not clearly say that Bitcoin amounts are evaluated in dollars. The chart counts cases above chance, not additional dollar value.  
  Proposed fix: 2020年から2026年11月までの棒グラフです。ビットコインの金額をドルに換算したとき、きりのよいドル額に当たる件数が、偶然に見込まれる件数より100件あたりどれだけ多かったかを、金額帯別に示します。3,000ドル未満は2.81件、3,000ドルから10,000ドルは1.06件、10,000ドルから30,000ドルは1.18件、30,000ドル以上は0.04件です。
- **F27** (critical, segment 73): 「余分なきりのよいドルの金額」does not identify the excess over the expected count, so readers can take 97% to refer to all round-dollar amounts or to monetary value.  
  Proposed fix: ビットコインの金額がきりのよいドル額に当たる件数は、見込まれる件数を上回りました。その上回った分の97%は、3,000ドル未満の少額に集中していました。
- **F28** (major, segment 75): 「きりのよいドルの線」and「きりのよいユーロの線」do not tell a reader of the alt text what the lines or the values above zero measure.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額を年ごとに示したチャートです。きりのよい額に当たる件数と周辺の額から見込まれる件数との差は、ドルではどの年も明らかにゼロを上回り、100件あたり1.9〜3.2件でした。ユーロでは100件あたり0.4件未満で、2020年から2022年の値は不確かで、信頼できるものではありません。
- **F29** (major, segment 78): 「0.06の上乗せ」and「ユーロは0.19」do not identify what is being counted and can sound like additions to the amounts themselves.  
  Proposed fix: 2023年から2026年11月までのビットコインの金額を示す点グラフです。きりのよい額に当たる件数が見込みを上回った分は、十六の架空の通貨では100件あたり多くても0.06件で、これが偶然だけで生じる範囲です。ユーロは100件あたり0.19件で、それをはるかに上回っています。人民元と円は偶然で生じる範囲内で、ポンドはその範囲を下回ります。
- **F30** (critical, segment 79): 「ユーロの額の金額は…通貨すべてを上回りました」sounds like comparing monetary values with currencies. The comparison is between results under the same test. The page’s first use of 「チェーン」is also unglossed.  
  Proposed fix: ビットコインの公開記録（チェーン）では、きりのよいユーロ額に当たる件数が見込みを上回った分は、同じテストを行った16の架空の通貨のどれよりも大きいものでした。人民元、円、ポンドでは、きりのよい額に当たる件数について同じ比較をしても、16の架空の通貨すべてを上回ることはありませんでした。
- **F31** (major, segment 85): “Bitcoin’s miners could slow it down together. Did they?” has no Japanese translation.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [ビットコインのマイナーは、足並みをそろえればブロックの生成を遅らせることができました。実際にそうしたのでしょうか]</a>
- **F32** (critical, segment 88): 「この動機は共有されていて」attributes a shared motive to miners instead of describing an incentive they face. 「最後の日は…傾向の2%以内」also makes the day itself, rather than the measured deviation for that day, the subject of the comparison.  
  Proposed fix: マイナーに共通するインセンティブは二週間ごとに生じます。それでも、2009年12月以降の対象となる470期間では、難易度調整の前日の値が傾向からどれだけずれたかを調べ、期間の中ほどの値について求めた同じずれを差し引くと、データを二分したどちらの部分でも、平均のずれは2%以内でした（一方は−0.8%、もう一方は+1.6%）。
- **F33** (critical, segment 89): 「ブロックの時刻や、ブロックに書かれた時刻」renders both measures as timestamps. “Block times” here refers to the intervals between blocks, distinct from the times written on them.  
  Proposed fix: <b>知見。</b>ビットコインの二週間の期間235件についてネットワーク全体の平均を調べたところ、ブロックが生成される間隔にも、ブロックに記録された時刻にも、重要とみなせるほど大きなパターンは見られませんでした。
- **F34** (critical, segment 90): 「影響が出ると事前に決めた大きさ」turns the pre-set threshold for an effect that would matter into a threshold at which effects occur. The point is precisely that smaller effects cannot be ruled out.  
  Proposed fix: <b>示していないこと。</b>一者のマイナー、または一つのマイナー集団が単独で行動した可能性は排除できません。また、重要とみなす大きさを事前に定めましたが、その基準より小さな効果があった可能性も排除できません。
- **F35** (major, segment 92): 「ブロック…は…少し遅くなりました」and「14日目は通常より1.4%遅く」do not name what slowed. Readers can mistake slower block production for a delay in the times written on blocks, the separate measure used in another chart.  
  Proposed fix: 各二週間の期間の終わりには、ブロック（ビットコインの支払いのまとまり）が生成されるペースが少し落ちました。平均すると、14日目の生成ペースは通常より1.4%遅く、14日のうちで最も遅いものでした。破線は大きさの目安を示すだけです。
- **F36** (major, segment 93): 「ブロックは…1.4%遅く」leaves it unclear whether 1.4% describes the pace of block production or a delay in block timestamps.  
  Proposed fix: 検証した期間を平均すると、各二週間の期間の最終日には、ビットコインのブロックが生成されるペースが通常より1.4%遅くなっていました。5%の破線は大きさの目安です。
- **F37** (critical, segment 95): 「日時は…遅れていました」can be read as the blocks arriving late rather than being given late timestamps. 「影響が出る大きさ」also changes the threshold for what would matter into the point at which effects occur.  
  Proposed fix: 棒グラフです。各二週間を締めくくるブロックに記録された時刻の遅れは、2012年までは平均35秒、2013年から2017年は73秒、2018年から2021年は32秒、2022年から2026年は131秒でした。600秒の破線は、重要とみなす遅れの大きさを示します。どの棒も、その基準をはるかに下回っています。
- **F38** (critical, segment 96): 「影響が出るには小さすぎます」asserts there would be no effect. The English says the measured timestamp change was too small to matter.  
  Proposed fix: 各棒は複数年をまとめたものです。ブロックは支払いのまとまりで、各二週間を締めくくるブロックに記録された時刻の遅れは、平均で32〜131秒でした。重要とみなすには小さすぎる遅れです。
- **F39** (major, segment 102): “Bitcoin sometimes ran slow. Did its fees go up when it did?” has no Japanese translation.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [ビットコインではブロックの生成が遅いときがありました。そのとき手数料は上がったのでしょうか]</a>
- **F40** (critical, segment 104): 「ブロックが10%遅くなった」does not clearly attach 10% to the pace at which blocks came. The 36% comparison is for the median fee rate.  
  Proposed fix: 2016年から2024年には、ブロックの生成ペースが10%遅かったとき、代表的な手数料率（中央値）は約36%高く、その差は21%から46%の範囲でした。
- **F41** (critical, segment 105): 「ブロックが遅いほど手数料が高く」suggests a graded relationship and does not specify that block production was slower. The English reports that slower blocks went with higher fees.  
  Proposed fix: <b>知見。</b>2016年から2024年には、ブロックの生成ペースが遅かったときは手数料が高く、最も低い手数料の上がり幅が最も大きくなっていました。
- **F42** (critical, segment 108): 「単位あたりの領域に対する一般的な手数料」does not clearly express the measured unit, a typical fee per unit of block space.  
  Proposed fix: ビットコインは約十分ごとに、トランザクションのまとまりであるブロックを一つ加えます。棒は、一日あたりのブロック数が10%少なかったとき、ブロックスペース一単位あたりの代表的な手数料が約36%高かったことを示します。
- **F43** (critical, segment 109): 「単位あたりの領域に対する一般的な手数料」obscures the denominator of the fee comparison: one unit of block space.  
  Proposed fix: ビットコインは約十分ごとに、トランザクションのまとまり（ブロック）を一つ加えます。一日あたりのブロック数が10%少なかったとき、ブロックスペース一単位あたりの代表的な手数料は約36%高くなっていました。
- **F44** (critical, segment 111): 「単位あたりの領域に対する一般的な手数料」obscures the fee denominator, and 「遅い期間」does not tell a standalone reader what the rightward position means.  
  Proposed fix: ビットコインが一日に生成したブロック（トランザクションのまとまり）が少なかった二週間の期間124件のうち、78件では、ブロックスペース一単位あたりの代表的な手数料が上がりました。右にある点ほど、一日あたりのブロック数が少なかった期間を示します。
- **F45** (critical, segment 112): 「単位あたりの領域に対する一般的な手数料」does not clearly express the fee per unit of block space whose rise was counted.  
  Proposed fix: ビットコインが一日に生成したトランザクションのまとまり（ブロック）が少なかった二週間の期間124件のうち、78件では、ブロックスペース一単位あたりの代表的な手数料が上がりました。
- **F46** (critical, segment 114): 「実際の二週間の期間が、それを大きく上回ったり下回ったり」makes the periods themselves the comparison with 144 blocks per day. The measured comparison is their daily block production.  
  Proposed fix: ビットコインのルールは、一日あたり144ブロック（トランザクションのまとまり）という一定の数を目指しています。線は、実際の二週間ごとの一日あたりのブロック数が、その目安を大きく上回る場合も下回る場合もあったことを示します。
- **F47** (critical, segment 115): 「実際の二週間の期間は、それを大きく上回ったり下回ったり」does not state that the comparison with 144 is in blocks per day, not blocks per two weeks.  
  Proposed fix: ビットコインのルールは、トランザクションのまとまり（ブロック）が一日あたり144個になることを目指していますが、実際の二週間ごとの一日あたりのブロック数は、その目安を大きく上回ったり下回ったりしていました。
- **F48** (major, segment 121): “In 2014–25, big coins were spent more, but less so lately” has no Japanese translation. The translated title also needs to name Bitcoin when it says 「コイン」.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25年には、金額の大きいビットコインのコインのほうが頻繁に使われましたが、最近は差が縮まりました]</a>
- **F49** (major, segment 123): 「八つの大きさすべてに一本の線を引いて見ると」does not clearly convey that the figures come from fitting one line using all eight size groups. 「保有量あたり」can be read as normalization by owners’ holdings rather than by the bitcoin contained in the coins.  
  Proposed fix: 金額別の八つの区分すべてのデータに一本の線を当てはめ、区分に含まれるビットコインの量をそろえて比べると、最大の区分のビットコインが使われた頻度は、最小の区分に比べて2014–19年には約54倍、2020–22年には38倍、2023–25年には6.5倍でした。
- **F50** (critical, segment 124): 「十二年間を通じて」can assert the pattern held throughout the period. The English describes the comparison over the twelve-year study span, without saying it held in every year.  
  Proposed fix: <b>知見。</b>最近は差が縮まりましたが、対象の十二年間で見ると、含まれるビットコインの量をそろえて比べた場合、金額の大きいコインは少額のコインより頻繁に使われていました。
- **F51** (critical, segment 130): 「106.8倍」makes 106.8 a multiplier against another value. Here “times” is a frequency, not a ratio to another size group.  
  Proposed fix: 濃い色ほど、その区分に含まれるビットコインの量あたり、年に使われた回数が多かったことを示します。最大のコイン（100ビットコイン以上）は、大半の年で最も色が濃く、2022年に年106.8回のピークに達しました。
- **F52** (critical, segment 131): 「2022年以降」includes 2022, but “after 2022” excludes it. 「最小のコインは上がりました」also leaves the frequency unstated.  
  Proposed fix: ビットコインでは、100ビットコイン以上のコインが、大半の年で最も頻繁に使われていました。2022年より後は、中程度の金額のコインが使われる頻度は下がり、最小のコインが使われる頻度は上がりました。
- **F53** (major, segment 133): 「大きなコインと少額のコインがはるかに近づいています」can be read as convergence in coin sizes rather than in how often the coins were used.  
  Proposed fix: 三つの期間について、コインの八つの金額区分それぞれが年に何回使われたかを示す点グラフです。2023–25年には、金額の大きいコインと少額のコインが使われる頻度の差が、はるかに小さくなっていました。
- **F54** (critical, segment 134): 「近い割合で使われていました」can mean similar shares of coins were used; the chart compares frequencies. The definition 「まだ使われていないビットコイン」also does not distinguish one coin from the whole stock of unspent bitcoin.  
  Proposed fix: コインとは、まだ使われていないビットコインのひとかたまりです。金額別の八つの区分を比べると、2023–25年には、金額の大きいコインと少額のコインが使われる頻度の差が、はるかに小さくなっていました。数えているのはコインであり、人ではありません。
- **F55** (major, segment 136): 「保有しているビットコインあたり」leaves open whose holdings are the denominator, and 「スロープチャート」leaves the standalone description dependent on an unexplained chart label.  
  Proposed fix: コインの金額区分ごとに、そこに含まれるビットコインの量あたり年に何回使われたかを、三つの期間で比べて点を線で結んだグラフです。100ビットコイン以上のコインは43.7、74.4、16.8、最小のコインは0.66、0.65、1.95です。二本の線は2023–25年に近づいています。
- **F56** (major, segment 139): 「コインによる使用」makes coins the agents of spending. 「最大級のコインが…半分を超えて」can then be read as a share of the coin population, not a share of spending.  
  Proposed fix: 三つの列で期間を比べています。2020–22年には、金額の大きいコインが使われた分のうち、半分を超える部分が最大級のコインに当たりました。ほかの二つの期間では、この割合ははるかに低いものでした。対象はコインであり、人ではありません。
- **F57** (major, segment 140): 「コインによる使用」makes coins the agents of spending and obscures the denominator of the share. The opening also presents unspent bitcoin in general as one coin.  
  Proposed fix: コインとは、まだ使われていないビットコインのひとかたまりです。2020–22年には、金額の大きいコインが使われた分のうち、半分を超える部分が最大級のコインに当たりました。その最大級のコインは、作られてから一日未満で使われていました。数えているのはコインであり、人ではありません。
- **F58** (critical, segment 142): 「2026年は、作業の最後まで取っておきました」does not clearly disclose that the 2026 data were withheld from the analysis until the end. The translation also leaves 18.0 and 16.8 without their frequency unit.  
  Proposed fix: ビットコインの最大のコイン（100ビットコイン以上）が年に何回使われたかを、含まれるビットコインの量をそろえて比べたチャートです。2026年は12月8日までのデータで年18.0回となり、2023–25年の年16.8回に近い値でした。2026年のデータは、分析作業の最後まで別に取っておきました。
- **F59** (critical, segment 143): 「直近の三年」can include 2026, the year being tested. The comparator is the preceding three years, as specified in the paired alt text.  
  Proposed fix: 最後に2026年の十二月上旬までを見ると、最大級のコインは年に約18回使われており、それに先立つ三年間の値に近いものでした。
- **F60** (major, segment 149): “Is bitcoin spent more or less than it used to be?” has no Japanese translation.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [ビットコインは以前より多く使われているのでしょうか。それとも、使われる量は減ったのでしょうか]</a>
- **F61** (major, segment 152): The first occurrence of 「sats」is unglossed, leaving readers without a way to place the lower bound of the measured group.  
  Proposed fix: 2023–25年には、金額が1,000 sats以上、0.01 BTC未満のコインが、2013–16年の同じ古さのコインより頻繁に使われました。satsは、ビットコインの一億分の一を単位とする表記です。
- **F62** (critical, segment 156): 「大きなコイン」can identify only a large-coin group. “Larger coins” here refers to the coins above the preceding under-0.01-bitcoin category.  
  Proposed fix: 0.01ビットコイン以上のコインは、ゼロ付近か、それを下回る水準にとどまります。
- **F63** (major, segment 157): 「一つの古さのコイン」is a calque that obscures the instruction to compare coins of the same age. 「よく使われています」does not specify frequency as clearly in that comparison.  
  Proposed fix: コインは、作られてからの年数をそろえて比べます。たとえば四年経ったコインでは、百分の一ビットコイン未満のものは、2013–16年当時の同じく四年経ったものより、今のほうが頻繁に使われています。
- **F64** (critical, segment 162): 「ビットコイン100のうち…ほぼ100が使われ」leaves the unit implicit and can be taken as counting 100 separate coins, especially before 「コインだけです」. The measure is an amount of bitcoin relative to the amount in existence.  
  Proposed fix: 2012年から2026年までの低下を示す折れ線グラフです。存在するビットコインの量を100とすると、一年に使われた量は2016–17年にはほぼ100、2023–25年には約67でした。古いコインはこの低下の一因です。対象はコインのみです。
- **F65** (critical, segment 163): 「毎年…低くなっています」can be read as a year-by-year decline. “Each year” defines the annual measure; the stated comparison is between the recent period and 2016–17.  
  Proposed fix: 一年に使われたビットコインの量が、存在するビットコイン全体に占める割合は、2016–17年より最近のほうが低くなっています。コインがより長く使われないままであることが、その理由の一部です。数えているのはコインです。
- **F66** (critical, segment 165): 「四年から八年使われていないコインは…約2%…22%」makes the percentages read as shares of coins. They are shares of the value in those coins used in a year.  
  Proposed fix: 四年から八年使われていなかったコインに含まれるビットコインの量のうち、一年に使われた割合は、2013–16年には約2%、2022–25年には22%でした。
- **F67** (major, segment 172): “Is anything priced in bitcoin, or is it all dollars?” has no Japanese translation.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars? [ビットコイン建てで値付けされるものはあるのでしょうか。それとも、すべてドル建てなのでしょうか]</a>
- **F68** (critical, segment 174): 「1,000 satsできりのよい年間の割合」does not identify the observations that make up the percentages or say that the rule is a multiple of 1,000 sats.  
  Proposed fix: 1,000 satsの倍数に当たるビットコインの金額の割合は以前より低く、年ごとの値を平均すると、2015–19年には21.5%、2022–26年には6.7%でした。
- **F69** (critical, segment 175): 「ちょうどのドル額」does not specify whole dollars and can be read as especially round amounts such as $50. The category includes any integer dollar amount.  
  Proposed fix: <b>知見。</b>2025年には、少額のコイン（100ドル未満）は、ドル換算で端数のない整数ドルの額になることが多くありましたが、ビットコイン単位できりのよい額になることも同じくらい多くありました。
- **F70** (major, segment 179): 「粗いビットコイン刻み」and「細かい刻み」leave a standalone reader comparing dollar values with increments, rather than comparing how often amounts meet each roundness rule.  
  Proposed fix: 最後の通年では、ドル換算できりのよい額に当たる割合は、ビットコインを大きめの単位で区切ったときのきりのよい額の割合より高く、小さめの単位で区切ったときの割合より低いものでした。タイトルにある各年の割合の平均は、小さめの単位で区切った場合のものです。
- **F71** (critical, segment 181): 「十ドルのビットコイン刻み」and「一ドル刻み」do not clearly identify two increments denominated in bitcoin and expressed by their dollar equivalents. The latter can be mistaken for a step in dollars.  
  Proposed fix: 2025年の金額帯別の棒グラフです。100ドル未満では、ドル換算できりのよい額に当たるものが3.9%、十ドル相当のビットコインの刻みの倍数に当たるものが2.0%、一ドル相当のビットコインの刻みの倍数に当たるものが5.6%でした。100ドルから10,000ドルでは順に3.0%、5.8%、8.4%、10,000ドル超では0.4%、10.9%、12.2%でした。
- **F72** (critical, segment 184): 「十ドルのビットコイン刻み」obscures what the second percentage in each pair counts: amounts round to a bitcoin increment expressed in dollar-equivalent terms.  
  Proposed fix: 2025年の100ドル未満の金額を、その日の価格変動幅別に示す棒グラフです。最も価格変動の小さい日（2%未満）では、ドル換算できりのよい額に当たるものが5.5%、十ドル相当のビットコインの刻みの倍数に当たるものが1.9%でした。2%から4%では順に4.1%と2.1%、4%から8%では2.0%と2.1%、8%超では1.2%と2.8%でした。
- **F73** (critical, segment 187): 「上回った分」can make the chart sound as though it shows only positive differences. 「すべての日で」also suggests that the result held separately on every day, rather than in the all-days comparison.  
  Proposed fix: 2018年から2026年までの年ごとの棒グラフです（2026年は途中まで）。少額のコイン100枚あたりで、ドル換算できりのよい額に当たる枚数と、ビットコインを大きめの単位で区切ったときのきりのよい額に当たる枚数との差を示します。ドルのほうが多かったのは2021年、2022年、2025年、2026年です。2025年にすべての日をまとめて集計すると、小さめのビットコイン単位でのきりのよい額のほうが、ドル換算できりのよい額より多くありました。
- **F74** (critical, segment 188): 「ドル建ての値札」reads as actual prices on goods, which this study explicitly does not establish. 「すべての日で」adds a day-by-day claim to a comparison between the all-days and calm-days samples.  
  Proposed fix: 最後の通年についてすべての日をまとめて集計すると、ビットコインを小さめの単位で区切ったときのきりのよい額は、ドル換算できりのよい額より多くありました。一方、大きめのビットコイン単位でのきりのよい額より、ドル換算できりのよい額のほうが多く、この比較は、すべての日を対象にした集計でも、価格変動の小さい日だけを対象にした集計でも同じでした。
- **F75** (critical, segment 200): 「推奨」narrows “endorse” to recommending the use. The notice also prohibits implying that The Economic Node approves or supports that use.  
  Proposed fix: 私たちの研究成果の利用について、The Economic Nodeがその利用を支持しているかのような表示はしないでください。
- **F76** (major, segment 204): 「取引所、カストディ、分析の製品」can read as products made by exchanges or other providers, rather than the categories of products and services the project studies and does not sell.  
  Proposed fix: <b>売るものはありません。</b>私たちは、研究対象である金融商品や、取引所・カストディ（資産の管理・保管）・分析のサービスを販売しておらず、独自のトークンもありません。プロジェクトは自己資金で運営され、編集上も独立しています。<a href="/independence/">独立性に関する方針</a>と<a href="/about/">About</a>のページをご覧ください。
- **F77** (critical, segment 205): 「何を除外でき、何を除外できないか」can read as what observations the researchers can exclude from the data. The disclosure concerns which possibilities the evidence can and cannot rule out.  
  Proposed fix: 何も見つからなかった研究も、結果からどの可能性を否定でき、どの可能性を否定できないかを明記して公開し、すべての訂正を一覧にしています。
- **F78** (major, segment 206): 「読み方を変える限界を見える位置に置いています」can be read as a statement about page layout. The English says the limitations that affect interpretation are kept in view when presenting the finding.  
  Proposed fix: 各研究は、分かりやすい問いと一文で示した知見から始まり、その知見の解釈を左右する限界も明示します。
- **F79** (major, segment 208): 「メディアからの取材」narrows the heading to reporting or interview requests, while “Media inquiries” also covers other questions from media.  
  Proposed fix: メディアからのお問い合わせ
- **F80** (critical, segment 211): 「価格の見通し」limits the disclosure to forecasts or outlooks. “Price views” also covers opinions on prices that are not forecasts.  
  Proposed fix: 当サイトの知見と方法については説明できます。投資助言、価格に関する見解、売買シグナルは提供しません。

## Could not verify

- The linked Japanese study pages were not supplied, so I could not check that quoted section headings such as 「示していないこと」 and the interface label “Embed this chart” match the labels on those pages.
- Segment 88 does not name the underlying measure whose last-day deviation is reported. The proposed wording preserves that ambiguity rather than substituting a particular measure.
- The chart for segment 165 was not supplied, so I could not verify the gridline scale or its unit.

## Minimal-diff review, 2026-12-28

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 30, 83, 86, 87, 90, 92, 95, 121, 122, 125, 126, 128, 129, 131, 132, 170, 173, 174, 176, 179, 180, 183, 192, 195, 196, 198, 199, 201, 202, 204, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The reviewed segments need corrections to the modelled fee comparisons, several chart measures and denominators, and the distinction between observed results and what the studies do not establish.

- **F81** (major, segment 12): The link replaces TEN’s English study title rather than retaining it with a bracketed translation. 「小さなコインが持つ価値」 also suggests physical size and describes the coins as holding value, instead of comparing the fee with the value of the bitcoin they contain.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [ビットコインで新しい署名方式を使うと、ごく少額のコインを移す手数料は、そのコインに含まれるビットコインの価値を上回るのでしょうか？]</a>
- **F82** (critical, segment 15): 「上回ります」 states the result outright rather than preserving the modelled conditional. 「手数料の価格」 obscures that the model fixes a unit price, and 「コインの持つ価値」 should identify the value of the bitcoin in each coin.  
  Proposed fix: 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、コインを移す手数料が、そのコインに含まれるビットコインの価値を上回ることになります。
- **F83** (critical, segment 16): 「上回ります」 loses the modelled conditional. 「手数料の価格」 does not clearly identify the fixed unit price, and 「コインの持つ価値」 should identify the value of the bitcoin in each coin.  
  Proposed fix: <b>知見。</b> 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、コインを移す手数料が、そのコインに含まれるビットコインの価値を上回ることになります。
- **F84** (critical, segment 17): 「誰が何をするか」 introduces the question of who performs each action, whereas the English limitation is about how people would act. 「コインを誰が持っているか」 can mean who has custody, not who owns the coins.  
  Proposed fix: <b>示していないこと。</b> 新しい署名方式を使った場合に人々がどう行動し、手数料がどう変わるかは分かりません。コインの所有者が誰かも分かりません。
- **F85** (critical, segment 19): 「手数料が持つ価値と同じかそれ以上」 attaches the value to the fee and obscures what 46% to 67% counts. The threshold is a fee equal to or greater than the value of the bitcoin in the coin; the range is the modelled share of coins meeting that threshold across the six signature types.  
  Proposed fix: 新しい署名方式六つを比べた棒グラフです。手数料の単価を一定としたモデルでは、方式によって、ビットコインのコインの46%から67%で、コインを移す手数料が、そのコインに含まれるビットコインの価値と同じか、それ以上になるという計算です。該当するコインに含まれるビットコインは、いずれもごく少量です。
- **F86** (critical, segment 20): 「この割合は、手数料が持つ価値を上回ります」 says the share exceeds a value attributed to the fee. Each bar instead shows the share of coins for which the fee would exceed the value of the bitcoin in the coin.  
  Proposed fix: 手数料の単価を一定とした場合に、コインを移す手数料が、そのコインに含まれるビットコインの価値を上回ることになるコインの割合を、新しい署名方式ごとに棒で示しています。
- **F87** (major, segment 22): 「手数料の価格を一つに固定」 can be read as fixing the fee itself, although the chart compares different fees at one fixed unit price.  
  Proposed fix: 七つの署名方式を比べた棒グラフです。手数料の単価を一定としたモデルでは、記録された典型的な少額に対する手数料の割合は、現在使われている中で最も新しい方式で3%、ML-DSAで23%、データ量が最も大きい方式で96%です。
- **F88** (major, segment 23): 「手数料価格を固定」 can be read as fixing the transaction fee itself. The model fixes the unit price and compares the resulting fee as a share of the same typical small amount.  
  Proposed fix: 手数料の単価を一定としたモデルで、標準的なビットコインのトランザクションの手数料が、典型的な少額の金額（約11ドル）の何パーセントに当たるかを、七つの署名方式について示しています。
- **F89** (major, segment 83): 「上乗せ分ははるかに少数」 does not clearly say what was more numerous. The finding compares the excess number of observations at round amounts relative to nearby amounts, not an addition to the amounts themselves.  
  Proposed fix: <b>知見。</b> 2020年から2026年11月まで、10,000ドル未満のビットコインの金額は、ドル換算で切りのいい額に当たる件数のほうが、そのすぐ前後の額に当たる件数より多くなっていました。ユーロ、円、ポンド、人民元では、切りのいい額での件数の上振れは、ドルに比べてはるかに小さくなっていました。
- **F90** (major, segment 87): Read on its own, 「切りのいい額でのドルの上乗せ」 can suggest that dollar amounts were increased. The roughly 13-fold comparison concerns the excess count at round amounts.  
  Proposed fix: 2023年から2026年11月まで、10,000ドル未満のビットコインの金額では、切りのいい額に当たる件数が前後の額に比べてどれだけ多かったかをみると、ドルはユーロの約13倍でした。円とポンドでは切りのいい額での件数の上振れは見つかりませんでしたが、小さな上振れは検出できなかった可能性があります。
- **F91** (critical, segment 92): 「偶然だけで見込まれる件数」 adds a chance-only baseline the English does not claim. 「切りのいい額の近くに入った件数」 also changes observations at round figures to observations near them.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額について、年別の結果を示すグラフです。ドル換算で切りのいい額に当たる件数が前後の額よりどれだけ多かったかを示す線は、毎年はっきりとゼロを上回り、100件あたり1.9〜3.2件でした。ユーロ換算の線は同じ単位で0.4件未満です。2020年から2022年の点は、この手法ではその期間のユーロの結果にゆがみが生じるため、読み取れません。
- **F92** (major, segment 95): 「レートをすべて上回りました」 sounds like the excess count was compared with exchange rates themselves, rather than with the results obtained using those rates. 「ポンドはそれらを下回りました」 can point to the yuan’s and yen’s rates rather than the pound’s own.  
  Proposed fix: 2023年から2026年11月までの、10,000ドル未満のビットコインの金額を示す点グラフです。確認のため、通貨ごとに用意した16通りの架空の為替レートでも同じ集計を行いました。ユーロでは、切りのいい額に当たる件数が前後の額より100件あたり0.19件多く、この差はユーロ用の架空のレート16通りすべてで得られた値を上回りました。人民元と円は、それぞれの架空のレートで得られた値をすべて上回ったわけではなく、ポンドはポンド用の架空のレートで得られた値を下回りました。
- **F93** (critical, segment 122): 「手数料が高くなる傾向」 suggests that fees tended to become higher when blocks slowed. The first clause reports an association with higher fee levels, not a change induced by slower blocks.  
  Proposed fix: <b>知見。</b> 2016年から2024年にかけて、ビットコインがトランザクションのまとまりを追加するペースが遅かったときは、手数料が高い傾向にありました。上昇率が最も大きかったのは、手数料が低い場合でした。
- **F94** (major, segment 126): 「スペース単位あたり」 leaves the denominator unclear in a standalone caption. The estimate concerns the typical fee per unit of space in a Bitcoin block.  
  Proposed fix: 2016年から2024年に、ビットコインが一日に追加するブロック（トランザクションのまとまり）が前の期間より10%少なかったとき、ブロック内のスペースの単位あたりの典型的な手数料は、私たちの推定では約36%高くなっていました。
- **F95** (critical, segment 128): 「単位あたりの領域に対する一般的な手数料」 does not express the fee per unit of block space. 「遅い期間」 also leaves the reader to guess that the dots represent the pace at which blocks were made.  
  Proposed fix: 2016年から2024年までで、ビットコインの一日あたりのブロック（トランザクションのまとまり）数が少なかった二週間の期間は124あり、そのうち78の期間で、ブロック内のスペースの単位あたりの典型的な手数料が上がりました。右にある点ほど、ブロックが作られるペースが遅かった期間を表します。
- **F96** (critical, segment 129): 「単位あたりの領域に対する一般的な手数料」 garbles the measure that rose in 78 of the 124 periods: the typical fee per unit of space, not a fee for an unspecified area.  
  Proposed fix: 2016年から2024年までで、ビットコインが一日に作るトランザクションのまとまり（ブロック）が少なかった二週間の期間は124あり、そのうち78の期間で、ブロック内のスペースの単位あたりの典型的な手数料が上がりました。
- **F97** (critical, segment 131): 「二週間の期間が、それを大きく上回ったり下回ったり」 compares a period with the target count. The line shows how the actual number of blocks per day in those periods compared with the daily target.  
  Proposed fix: ビットコインのルールは、一日あたり144ブロック（トランザクションのまとまり）という一定のペースを目指しています。線は、2016年から2024年の実績を二週間ごとに示しており、一日あたりのブロック数が目標を大きく上回った期間も、大きく下回った期間もありました。
- **F98** (critical, segment 132): 「実際の二週間の期間は、それを大きく上回ったり下回ったり」 makes the periods themselves exceed or fall below 144. The comparison is between the actual daily block count in each period and the target daily count.  
  Proposed fix: ビットコインのルールは、一日あたり144のトランザクションのまとまり（ブロック）という一定のペースを目指していますが、2016年から2024年の実績を二週間ごとに見ると、一日あたりのブロック数が目標を大きく上回った期間も、大きく下回った期間もありました。
- **F99** (critical, segment 170): 「使われた量は減りました」 reads as a drop in the absolute quantity spent. The comparison is relative to the bitcoin that already existed.  
  Proposed fix: <b>知見。</b> 2023–25年には、少額のコインは2013–16年に同じだけの年数がたっていたコインよりも頻繁に使われました。一方、すでに存在していたビットコインの量に対する、使われたビットコインの量の割合は低くなりました。その理由は確定していません。
- **F100** (critical, segment 173): 「0.01ビットコイン未満のコインは…年に約+0.18です」 gives a bare value without saying it is the difference in uses per coin per year. 「より大きなコインは2017年に最も高く」 likewise leaves unclear what peaked.  
  Proposed fix: 2014年から2026年まで、コインに含まれるビットコインの量ごとに、コインが一年あたりに使われた回数を、2013–16年の同じ年数がたったコインと比べた折れ線グラフです。0.01ビットコイン未満のコインでは、回数の差は2018年からゼロを上回り、2023–25年には一年あたり約+0.18回でした。より多くのビットコインを含むコインでは、この差は2017年に最も大きく、2022年からはゼロに近いか、ゼロを下回っています。
- **F101** (major, segment 176): 「これはコインであり、人ではありません」 leaves 「これ」 pointing to the chart or the reported share. The limitation is that the chart describes coins, not people.  
  Proposed fix: 図が示しているのはコインについてのデータで、人についてのデータではありません。
- **F102** (critical, segment 179): 「100につき」 leaves the denominator unnamed: it is 100 units of already-existing bitcoin, not 100 coins or spending events. 「古いコインが一部を説明する」 also leaves unclear that the hypothesis concerns part of the decline.  
  Proposed fix: 2012年から2026年までの推移を示す折れ線グラフで、線は下降しています。すでに存在していたビットコインの量100に対して、一年間に使われたビットコインの量は、2016–17年には約99、2023–25年には約63でした。一部のビットコインは複数回使われ、そのたびに計上されています。長い間使われていないコインが、この低下の一因かもしれません。
- **F103** (critical, segment 183): 「年に使われたのは」 does not clearly attach a one-year measurement window to each percentage, so the figures can be misread as totals for the two multiyear periods.  
  Proposed fix: 四年から八年使われていないコインに含まれるビットコインのうち、一年間に使われた割合は、2013–16年には約2%、2022–25年には約22%でした。
- **F104** (critical, segment 192): 「より細かい刻みでは少なくなりました」 can mean that round dollar amounts themselves became less frequent. The finding is that the ranking reverses when round bitcoin amounts are measured at the finer step.  
  Proposed fix: <b>知見。</b> 2025年には、ある刻み幅で比べると、ドルで切りのいい金額のほうが、ビットコインで切りのいい金額より多く見られました。ビットコインの刻み幅をより細かくすると、逆にビットコインで切りのいい金額のほうが多く見られました。
- **F105** (major, segment 196): 「きりのよいドル額は、大きいほうのビットコイン刻みを上回りました」 reads as a comparison between a dollar value and a bitcoin increment. It is a comparison of the shares of amounts that were round.  
  Proposed fix: 2025年には、ドルで切りのいい額の割合は、ビットコインで切りのいい額の割合を、刻み幅が大きい場合には上回り、刻み幅が小さい場合には下回りました。タイトルに示した年ごとの平均は、小さいほうの刻み幅で求めた値です。
- **F106** (major, segment 199): 「きりのよいビットコインの金額が大きく上回りました」 can read as a comparison of the monetary amounts themselves, not how often they were round. 「場合は別です」 leaves the result at the finer step implicit.  
  Proposed fix: 2025年、大きな金額では、ビットコインで切りのいい額の割合が、ドルで切りのいい額の割合を大きく上回りました。ドルの割合が上回ったのは少額の場合だけで、ビットコインの刻み幅を細かいほうにすると、少額でもドルの割合は上回りませんでした。
- **F107** (major, segment 201): 「ビットコインは0.0001の刻みで数えています」 can be read as counting bitcoin in fixed increments. The increment is the rule for classifying a recorded amount as round in bitcoin.  
  Proposed fix: ビットコインで切りのいい金額かどうかは、0.0001ビットコインの刻み幅で判定しています。
- **F108** (major, segment 204): In standalone alt text, 「穏やかな日」 does not identify low price movement. 「ビットコインは0.0001の刻みで数えています」 also makes the step sound like a unit for counting bitcoin rather than the criterion for classifying amounts as round.  
  Proposed fix: 2018年から2026年12月8日までの年ごとの棒グラフです。棒がゼロより上なら、ドルで切りのいい金額のほうが、ビットコインで切りのいい金額より多かったことを示します。2025年と2026年は棒がゼロより上で、価格の値動きが小さい日に限ると、2020年から2022年もゼロより上でした。ビットコインで切りのいい金額かどうかは、0.0001ビットコインの刻み幅で判定しています。
- **F109** (critical, segment 205): 「すべての日でも」 can be read as saying the dollar led on every individual day. The source compares two pooled samples: all days together, and calm days together.  
  Proposed fix: 2025年の少額の金額では、全日をまとめて見ても、価格の値動きが小さい日に限って見ても、ドルで切りのいい額の割合が、ビットコインで切りのいい額の割合を上回りました。ビットコインの刻み幅を細かいほうにすると、全日をまとめた比較では、ビットコインで切りのいい額の割合のほうが高くなりました。

## Minimal-diff review, 2026-12-28

Segments [13, 15, 16, 17, 19, 20, 23, 50, 56, 57, 64, 65, 73, 74, 81, 83, 92, 103, 109, 110, 112, 113, 120, 122, 126, 128, 129, 131, 132, 139, 140, 145, 147, 148, 154, 157, 160, 167, 170, 173, 176, 179, 183, 190, 192, 196, 199, 205] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The changed segments need corrections to several measured quantities, the scope of a limitation, and wording that makes some chart text harder to understand on its own.

- **F110** (major, segment 15): 「コインのほぼ半数」 does not explicitly identify the population as Bitcoin’s coins, and 「ビットコインの価値」 can be read as market value rather than the amount of bitcoin in each coin.  
  Proposed fix: 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、移動に必要な手数料のビットコイン量が、そのコインに含まれるビットコインの量を上回ることになります。
- **F111** (major, segment 16): 「コインのほぼ半数」 leaves the population implicit, and 「ビットコインの価値」 shifts the comparison from the amount in each coin to its possible market valuation.  
  Proposed fix: <b>知見。</b> 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、移動に必要な手数料のビットコイン量が、そのコインに含まれるビットコインの量を上回ることになります。
- **F112** (critical, segment 17): 「新しい署名方式を使った場合に」 narrows the behavioral limitation to what happens if the new signature type is used. The English does not put that condition on what the study leaves unknown about people’s actions.  
  Proposed fix: <b>示していないこと。</b> この研究からは、人々がどう行動するか、コインの所有者が誰か、手数料がどう変わるかは分かりません。
- **F113** (major, segment 19): 「そのコインに含まれるビットコインの価値」 can mean its market value. The bars compare the amount of bitcoin needed for the fee with the amount the coin contains.  
  Proposed fix: 新しい署名方式六つを比べた棒グラフです。手数料の単価を一定としたモデルでは、移動に必要な手数料のビットコイン量が、コインに含まれるビットコインの量と同じかそれ以上になるコインの割合は、方式によって46%から67%です。該当するコインに含まれるビットコインは、いずれもごく少量です。
- **F114** (major, segment 20): 「コインの割合」 does not name Bitcoin’s coins as the population, and 「価値」 can be read as market value. The standalone caption should identify both the population and the quantity being compared.  
  Proposed fix: 手数料の単価を一定とした場合に、移動に必要な手数料のビットコイン量が、そのコインに含まれるビットコインの量を上回ることになるビットコインのコインの割合を、新しい署名方式ごとに棒で示しています。
- **F115** (major, segment 56): 「単独で使われたコイン」 drops Bitcoin from the standalone alt text. 「複数の鍵を指定するロックを示した」 also leaves the reader to guess what the lock does and what was visible in the record.  
  Proposed fix: 三つの期間それぞれに棒が二本あります。ビットコインで単独で使われた（移動した）コインのうち、移動の条件として複数の鍵が指定されていると読み取れた割合は、ごく少額のコインでは5.0%、4.1%、0.5%、中程度の額のコインでは21.0%、23.7%、11.1%でした。最後の期間では、一部の移動条件が見えない可能性があります。
- **F116** (major, segment 57): 「単独で使われたコイン」 omits Bitcoin, and 「ロックを示す」「示していました」 make the finding hard to interpret without the surrounding text. The comparison is about how often a condition naming several keys was visible.  
  Proposed fix: 2017年から2025年に、ビットコインで単独で使われたコインのうち、ごく少額のものでは、移動の条件として複数の鍵が指定されていると読み取れた例はまれでした。中程度の額のコインでは、その割合がごく少額のコインの四倍を超えていました。新しい形式では、一部の移動条件が見えない可能性があります。
- **F117** (major, segment 65): 「ポイント」 leaves the unit of the standalone figure unclear. The supplied English also abbreviates the unit, so the chart’s unit needs to be checked before it is spelled out.  
  Proposed fix: If the chart confirms that the unit is percentage points: 26 → 4パーセントポイント
- **F118** (major, segment 73): 「ビットコインの使用が急に増えていました」 can mean a rise in general Bitcoin use. The alt text is describing a jump in coins being moved at about one hour after arrival.  
  Proposed fix: 2015年から2026年まで、月ごとの推移を一本の線で示しています。初めの数年は、ビットコインで、届いてから約一時間のところで使われた（移動した）コインの数が急に増えていました。線は時とともに下がり、2026年にはその増加の一部しか残っていませんでした。破線は2018年11月を示します。
- **F119** (critical, segment 74): 「各月を二つの水準に分けた」 can mean splitting each individual month. November 2018 is the single split between two groups of months, each fitted at a different level. 「ビットコインの使用の急増」 also risks reading as a jump in general Bitcoin use.  
  Proposed fix: ビットコインでは、コインが届いてから約一時間後に使われる件数の跳ね上がりが、2026年には2015年よりずっと小さくなっていました。破線は2018年11月を示します。月ごとの値は、ここを境に前後で別々の水準を当てはめたときに、最もよく当てはまります。
- **F120** (major, segment 109): 「ブロックは、14日目に通常より1.4%遅く、14日間で最も遅い日でした」 makes blocks the subject of 「最も遅い日でした」 and can suggest that individual blocks were late rather than that blocks were produced more slowly.  
  Proposed fix: 検証した二週間の期間を平均すると、ビットコインのブロック（トランザクションのまとまり）が作られるペースは、14日目には通常より1.4%遅く、14日間で最も遅くなっていました。破線は大きさの目安にすぎません。
- **F121** (major, segment 110): 「ブロックは…通常より1.4%遅くなっていました」 does not clearly say what slowed. The percentage describes the pace of block production, not the lateness of a block.  
  Proposed fix: 検証した二週間の期間では、最後の日にビットコインのブロックが作られるペースが、平均で通常より1.4%遅くなっていました。5%の破線は大きさの目安です。
- **F122** (critical, segment 112): 「影響が出る大きさ」 treats 600 seconds as a level that produces an effect, rather than a benchmark for a difference large enough to matter. 「ブロックの日時は…遅くなっていました」 also leaves it unclear that the comparison concerns the time recorded on the block.  
  Proposed fix: 棒グラフです。各二週間を締めくくるブロックに記録された時刻は、平均して予想より後でした。その差は、2012年までは35秒、2013年から2017年は73秒、2018年から2021年は32秒、2022年から2026年は131秒でした（年の区切りはおおよそです）。600秒の破線は、意味のある差とみなす水準を示しています。
- **F123** (critical, segment 113): 「ブロックの日時は…遅れていました」 can be read as a delay in block production rather than a later recorded time. 「影響が出るには小さすぎます」 implies the difference was too small to have any effect, not just too small to matter.  
  Proposed fix: 棒はそれぞれ複数年の期間を表します。ブロックはトランザクションのまとまりです。各二週間を締めくくるブロックに記録された時刻は、平均して予想より32〜131秒後でした。意味のある差とみなすには小さすぎます。
- **F124** (major, segment 122): 「手数料が低い場合」 can refer to periods of generally low fees. The English says that low fees themselves showed the largest percentage increase.  
  Proposed fix: 上がり幅を割合で見ると、低い水準の手数料で最も大きくなっていました。
- **F125** (major, segment 140): 「八つの大きさすべてに一本の線を引いた」 can sound like joining the plotted points, rather than fitting one line to all eight size groups. 「保有量あたり」 can also suggest people’s holdings rather than the amount of bitcoin contained in the coins.  
  Proposed fix: コインの大きさの八区分すべてに一本の線を当てはめて推定しました。同じ量のビットコインで比べると、最大の区分のコインに含まれるビットコインは、最小の区分のコインに含まれるものより、2014–19年には約54倍、2020–22年には38倍、2023–25年には6.5倍の頻度で使われていました。
- **F126** (critical, segment 147): 「106.8倍」 presents the peak as a multiple of an unstated comparison rather than an annual rate normalized by the amount of bitcoin held. 「ほとんどの年」 also suggests nearly all years, whereas the English says most.  
  Proposed fix: ヒートマップです。2014年から2025年までの各年と、12月8日までの2026年を一行ずつ、コインの大きさを一列ずつ示しています。色が濃いほど、その区分に含まれるビットコインの量に対して、年間に使われたビットコインの量が多かったことを示します。最大のコイン（100ビットコイン以上）は半数を超える年で最も濃く、2022年に年106.8回でピークに達しました。
- **F127** (critical, segment 157): 「100ビットコイン以上のコインのうち」 can attach only to the subject, leaving 「使われたビットコインの半分超」 open to a reading in which the denominator is all bitcoin spent. The denominator is bitcoin spent in coins of 100 bitcoin or more.  
  Proposed fix: 2020–22年に使われた100ビットコイン以上のコインに含まれるビットコインの量のうち、半分超は10,000ビットコイン以上のコインに含まれていました。こうした10,000ビットコイン以上のコインは、作られてから使われるまで平均で一日未満でした。
- **F128** (critical, segment 170): 「すでに存在していたビットコインの量に対する、使われたビットコインの量」 restricts only the denominator to pre-existing bitcoin and can include newly produced bitcoin in the numerator. 「同じだけの年数」 can also suggest matching by years rather than by elapsed age.  
  Proposed fix: <b>知見。</b> 2023–25年には、ビットコインの少額のコインは、2013–16年に作られてから同じ長さの時間がたっていたコインよりも頻繁に使われました。一方、すでに存在していたビットコインのうち、使われた分の割合は低くなっていました。その理由は確定していません。
- **F129** (critical, segment 173): 「コインが一年あたりに使われた回数」 can be read as the total for a size group. The chart measures an annual difference per coin, compared with coins of the same elapsed age, not necessarily the same 「年数」.  
  Proposed fix: 2014年から2026年までの折れ線グラフです。コインに含まれるビットコインの量ごとに、コイン一つあたりの年間使用回数が、2013–16年の同じ経過時間のコインに比べて何回多かったかを示しています。0.01ビットコイン未満のコインでは、回数の差は2018年からゼロを上回り、2023–25年には一年あたり約+0.18回でした。より多くのビットコインを含むコインでは、この差は2017年に最も大きく、2022年からはゼロに近いか、ゼロを下回っています。
- **F130** (critical, segment 179): 「長い間使われていないコインが、この低下の一因」 turns a possible partial explanation involving older coins into a possible causal claim about coins that have been unused for a long time.  
  Proposed fix: 作られてから時間のたったコインで、この低下の一部を説明できるかもしれません。
- **F131** (major, segment 183): 「四年から八年使われていないコイン…一年間に使われた」 can read as if the coins remained unspent while their spending was being measured. The four-to-eight-year period defines the coins before the annual spending measurement.  
  Proposed fix: 四年から八年にわたって使われずにいたコインに含まれるビットコインのうち、その後の一年間に使われた割合は、2013–16年には約2%、2022–25年には約22%でした。
- **F132** (major, segment 192): 「ある刻み幅で比べると」 does not identify whose step changes. A standalone reader can take it to mean a common step applied to both currencies, rather than the spacing between bitcoin amounts counted as round.  
  Proposed fix: <b>知見。</b> 2025年には、ビットコインで切りがいいと数える金額の間隔を広いほうにすると、ドルで切りのいい金額のほうが多く見られました。その間隔を狭いほうにすると、ビットコインで切りのいい金額のほうが多く見られました。
- **F133** (major, segment 196): 「刻み幅が大きい場合」「刻み幅が小さい場合」 leave it unclear whether the dollar rule or the bitcoin rule changes. The English explicitly assigns both steps to bitcoin.  
  Proposed fix: 2025年には、ドルで切りのいい金額の割合は、ビットコインで切りがいいと数える金額の間隔が広い場合にはビットコインの割合を上回り、間隔が狭い場合には下回りました。タイトルに示した年ごとの平均には、ビットコインの間隔が狭いほうの集計を使っています。
- **F134** (major, segment 199): 「ビットコインの刻み幅を細かいほうにすると」 sounds like changing a feature of Bitcoin rather than changing which bitcoin amounts count as round in the analysis.  
  Proposed fix: ドルで切りのいい額の割合が上回ったのは少額の場合だけで、ビットコインで切りがいいと数える金額の間隔を狭いほうにすると、少額でもドルの割合は上回りませんでした。
- **F135** (major, segment 205): 「ビットコインの刻み幅」 can be mistaken for a denomination or protocol setting. Here it is the spacing between the bitcoin amounts counted as round.  
  Proposed fix: ビットコインで切りがいいと数える金額の間隔を狭いほうにすると、全日をまとめた比較では、ビットコインで切りのいい額の割合のほうが高くなりました。

## Minimal-diff review, 2026-12-28

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 30, 36, 37, 39, 40, 50, 51, 56, 57, 64, 65, 66, 67, 73, 74, 81, 83, 86, 87, 90, 92, 95, 103, 106, 109, 110, 112, 113, 120, 121, 122, 125, 126, 128, 129, 131, 132, 139, 140, 145, 147, 148, 154, 156, 157, 160, 167, 170, 173, 174, 176, 179, 180, 183, 190, 192, 195, 196, 198, 199, 201, 202, 204, 205, 228] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. Several findings and chart descriptions lose the population or denominator, and the block-timing captions blur the difference between when a block was produced and the time recorded on it.

- **F136** (major, segment 12): The link gives only a Japanese title, but citations to the site's own studies must retain the exact English title. 「小さなコイン」 also suggests physical size rather than a very small amount of bitcoin.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [ビットコインの新しい署名方式では、ごく少額のコインに含まれるビットコインの価値よりも手数料のほうが高くなるのでしょうか？]</a>
- **F137** (critical, segment 15): 「コインのほぼ半数」 drops 'Bitcoin’s' from the measured population. The later 「ビットコインの価値」 identifies what is in a coin, not which coins form the denominator.  
  Proposed fix: 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、コインを移す手数料が、そのコインに含まれるビットコインの価値を上回ることになります。
- **F138** (critical, segment 16): 「コインのほぼ半数」 leaves out that the denominator is Bitcoin’s coins.  
  Proposed fix: <b>知見。</b> 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、コインを移す手数料が、そのコインに含まれるビットコインの価値を上回ることになります。
- **F139** (critical, segment 17): 「新しい署名方式を使った場合に」 narrows the limitation to what happens if a new signature type is used. The English does not determine what anyone would do, including whether they would use it.  
  Proposed fix: <b>示していないこと。</b> 人々がどう行動するか、コインの所有者が誰か、手数料がどう変わるかは、この結果からは分かりません。
- **F140** (critical, segment 20): 「コインの割合」 omits that the share is of Bitcoin’s coins.  
  Proposed fix: 手数料の単価を一定とした場合に、移す手数料が中に含まれるビットコインの価値を上回ることになるコインが、ビットコインのコイン全体に占める割合を、新しい署名方式ごとに棒で示しています。
- **F141** (major, segment 22): 「手数料の価格を一つに固定」 can be read as fixing the total fee rather than its unit price. 「最も重い種類」 also leaves a standalone reader guessing whether it means data size or computing load.  
  Proposed fix: 七つの署名方式を比べた棒グラフです。手数料の単価を一定としたモデルでは、記録された典型的な少額の金額に対する手数料の割合は、実際に使われている中で最も新しい方式で3%、ML-DSAで23%、データ量が最も大きい方式で96%です。
- **F142** (major, segment 39): 「コインに割り当てられたビットコインの手数料全体の割合」 obscures the denominator: it is the share of all Bitcoin fees assigned to those coins, not a share within the fees already assigned to them.  
  Proposed fix: 2015年から2026年12月20日までの各年について、ビットコインの手数料全体のうち、0.01ビットコイン未満のコインに割り当てられた割合と、それらのコインがビットコイン全体に占める割合を示します。大きなコインほど、各手数料のより大きな部分が割り当てられます。ここで見ているのはコインであり、その所有者ではありません。
- **F143** (major, segment 40): 「コインに割り当てられたビットコインの手数料全体の割合」 does not clearly identify all Bitcoin fees as the denominator.  
  Proposed fix: 2015年から2026年12月20日までの各年について、ビットコインの手数料全体のうち、0.01ビットコイン未満のコインに割り当てられた割合と、それらのコインがビットコイン全体に占める割合を示します。大きなコインほど、各手数料のより大きな部分が割り当てられます。ここで見ているのはコインであり、その所有者ではありません。
- **F144** (major, segment 51): 「中程度とごく少額」 merely lists two categories. It does not clearly say that the mid-sized group is at four times the tiny group’s level.  
  Proposed fix: 中程度の金額のコインは、ごく少額のコインの四倍
- **F145** (major, segment 56): 「単独で使われたコイン」 drops Bitcoin from the standalone alt text. 「ロックを示した」 also leaves unclear that what was observed was a condition for moving the coin that listed several keys.  
  Proposed fix: 三つの期間それぞれに二本の棒があります。ビットコインで単独で使われた（移動した）コインのうち、移動の条件に複数の鍵が明記されていた割合は、ごく少額のコインで5.0%、4.1%、0.5%、中程度の金額のコインで21.0%、23.7%、11.1%でした。最後の期間では、こうした条件の一部が記録から見えない可能性があります。
- **F146** (major, segment 57): The caption drops Bitcoin and leaves 「ロックを示す」 unexplained, so a reader seeing it alone cannot readily identify what was observed.  
  Proposed fix: ビットコインで単独で使われた（移動した）コインのうち、ごく少額のコインでは、移動の条件に複数の鍵が明記されている例はまれでした。2017年から2025年には、中程度の金額のコインでその割合がごく少額のコインの四倍を超えていました。より新しい形式では、こうした条件の一部が記録から見えない可能性があります。
- **F147** (major, segment 66): 「その盛り上がりの小さな部分」 reads like the remainder of a general surge, not what remained of the excess above the expected coin count.  
  Proposed fix: ビットコインでは、2015年からの四年間に、届いてから約一時間後に使われたコインの枚数が、見込まれた枚数を上回っていました。2025年には、その上振れはわずかしか残っていませんでした。
- **F148** (major, segment 67): 「その盛り上がりの小さな部分」 obscures that the quantity that mostly disappeared was the excess number of coins spent at about one hour.  
  Proposed fix: <b>知見。</b> ビットコインでは、2015年からの四年間に、届いてから約一時間後に使われたコインの枚数が、見込まれた枚数を上回っていました。2025年には、その上振れはわずかしか残っていませんでした。
- **F149** (critical, segment 73): 「ビットコインの使用が急に増えていました」 can describe a jump in overall Bitcoin use. The chart shows an excess in the number of coins moved at about one hour after arrival.  
  Proposed fix: 2015年から2026年までの結果を月ごとに一本の線で示しています。初めの数年は、ビットコインで、届いてから約一時間後に使われたコインの枚数に目立った上振れがありました。線は次第に下がり、2026年にはその上振れはわずかしか残っていませんでした。破線は2018年11月を示しています。
- **F150** (critical, segment 74): 「ビットコインの使用の急増」 suggests a surge in overall Bitcoin use, rather than the excess count of coins moved at around one hour.  
  Proposed fix: ビットコインで、届いてから約一時間後に使われたコインの枚数の上振れは、2026年には2015年よりずっと小さくなっていました。
- **F151** (major, segment 74): 「各月を二つの水準に分けたとき」 can mean sorting months into two groups by value. The dashed line marks the date that gives the best fit when one level is fitted before it and another after it.  
  Proposed fix: 破線は2018年11月を示しています。この月を境に前後の期間にそれぞれ一つの水準を当てはめると、データに最もよく合います。
- **F152** (major, segment 87): 「切りのいい額でのドルの上乗せ」 can sound like a surcharge on round dollar amounts. The comparison is between excess counts at round amounts.  
  Proposed fix: 2023年から2026年11月までの10,000ドル未満のビットコインの金額では、切りのいい額に当たる件数の上振れは、ドル換算でユーロ換算の約13倍でした。円換算とポンド換算では件数の上振れは見つかりませんでしたが、小さな上振れは見逃している可能性があります。
- **F153** (critical, segment 95): 「ポンドはそれらを下回りました」 points back to the yuan and yen’s invented rates instead of the pound’s own. Also, 「上乗せ」 is not identified as an excess count, and 「検定」 adds a formal statistical-test label absent from 'as a check.'  
  Proposed fix: 2023年から2026年11月までの10,000ドル未満のビットコインの金額を対象とした点グラフです。結果を確かめるため、各通貨について架空の為替レートを16通り用意し、同じ計算を繰り返しました。ユーロ換算で切りのいい額に当たる件数の上振れは100件あたり0.19件で、ユーロの架空のレート16通りで得た値をすべて上回りました。人民元と円では、それぞれの通貨の架空のレートで得た値を上回らず、ポンドでは、ポンドの架空のレートで得た値を下回りました。
- **F154** (critical, segment 106): 「影響が出るほど」 turns 'big enough to matter' into a claim about whether a pattern would cause an effect.  
  Proposed fix: <b>知見。</b> ビットコインの二週間ごとの期間を235期分調べたところ、ネットワーク全体で平均すると、ブロックができる間隔にも、ブロックに記録された時刻にも、意味のある大きさのパターンは見られませんでした。
- **F155** (major, segment 109): 「ブロックは、14日目に通常より1.4%遅く、14日間で最も遅い日でした」 makes the blocks themselves the subject of 'was the slowest day' and leaves unclear that the percentage refers to the pace of block production.  
  Proposed fix: 検証した二週間の各期間を平均すると、14日目にビットコインのブロック（トランザクションのまとまり）ができるペースは通常より1.4%遅く、14日間のうちで最も遅いペースでした。破線は差の大きさの目安にすぎません。
- **F156** (major, segment 110): 「ブロックは…通常より1.4%遅く」 can be read as a delay in the blocks themselves. The figure refers to how slowly blocks were produced, not how late they were.  
  Proposed fix: 検証した二週間の各期間を平均すると、最終日にビットコインのブロックができるペースは通常より1.4%遅くなっていました。5%の破線は差の大きさの目安です。
- **F157** (critical, segment 112): 「ブロックの日時は…遅くなっていました」 does not distinguish the time written on the block from its actual production time. 「影響が出る大きさ」 also recasts the 600-second benchmark as a threshold for causing an effect.  
  Proposed fix: 棒グラフです。二週間の各期間を締めくくるブロックに記録された時刻は、平均して予想より後でした。差は、2012年までは35秒、2013年から2017年は73秒、2018年から2021年は32秒、2022年から2026年は131秒でした（年の区切りはおおよそです）。600秒の破線は、意味のある差とみなす基準を示しています。
- **F158** (critical, segment 113): 「ブロックの日時は…遅れていました」 can be read as an actual delay rather than a later recorded time. 「影響が出るには」 adds a claim about causing an effect.  
  Proposed fix: 棒はそれぞれ複数年のまとまりを示しています。ブロックはトランザクションのまとまりです。二週間の各期間を締めくくるブロックに記録された時刻は、平均して予想より32〜131秒後でした。意味のある差とみなすには小さすぎます。
- **F159** (major, segment 128): 「ブロック数が少なかった」 can define the 124 periods by a low block count. The English selects periods in which the daily count was lower, not periods below an absolute threshold.  
  Proposed fix: 2016年から2024年までに、ビットコインで一日あたりにできるブロック（トランザクションのまとまり）の数が減った二週間の期間は124あり、そのうち78の期間で、ブロック内のスペースの単位あたりの典型的な手数料が上がりました。右にある点ほど、ブロックができるペースが遅かった期間を表します。
- **F160** (major, segment 129): 「まとまり（ブロック）が少なかった」 can be read as an absolute low-count category instead of the comparative condition 'made fewer.'  
  Proposed fix: 2016年から2024年までに、ビットコインで一日あたりにできるトランザクションのまとまり（ブロック）の数が減った二週間の期間は124あり、そのうち78の期間で、ブロック内のスペースの単位あたりの典型的な手数料が上がりました。
- **F161** (major, segment 140): 「保有量あたり」 can mean normalization by owners’ holdings. The denominator is the amount of bitcoin contained in the coins being compared. 「八つの大きさすべてに一本の線を引いた」 also obscures that one line was fitted using all eight size groups.  
  Proposed fix: コインの大きさの全八区分に一本の線を当てはめ、同じ量のビットコインで比べると、最大のコインに含まれるビットコインが使われた頻度は、最小のコインに含まれるビットコインに比べて、2014–19年には約54倍、2020–22年には38倍、2023–25年には6.5倍と推定されました。
- **F162** (critical, segment 147): 「ほとんどの年」 implies almost all years, stronger than 'most years.' 「106.8倍」 makes the peak a multiplier against another value, whereas it is the peak annual spending frequency on the chart’s per-bitcoin basis.  
  Proposed fix: ヒートマップです。2014年から2025年までの各年と2026年12月8日までの分を一行ずつ、コインの大きさの区分を一列ずつ示しています。同じ量のビットコインで比べたとき、色が濃いほど頻繁に使われたことを示します。最大のコイン（100ビットコイン以上）は半数を超える年で最も濃く、2022年に年106.8回でピークに達しました。
- **F163** (critical, segment 156): 「最大級のコインが、大きなコインによる使用全体の半分を超えていました」 puts the coins themselves in the numerator. The finding is about how much of the bitcoin moved from large coins came from the very largest coins.  
  Proposed fix: 三つの列は三つの期間を比べています。2020–22年には、大きなコインから使われたビットコインの量のうち、最大級のコインから使われた分が半分を超えました。他の二つの期間では、その割合ははるかに低くなっていました。ここで見ているのはコインであり、人ではありません。
- **F164** (critical, segment 157): 「使われたビットコインの半分超」 can be read as more than half of all bitcoin spent in 2020–22. The denominator is only bitcoin spent from coins of 100 bitcoin or more.  
  Proposed fix: 2020–22年に100ビットコイン以上のコインから使われたビットコインのうち、半分を超える量が10,000ビットコイン以上のコインから使われていました。10,000ビットコイン以上のコインは、作られてから使われるまで平均で一日未満でした。
- **F165** (critical, segment 170): 「すでに存在していたビットコインの量に対する、使われたビットコインの量の割合」 restricts the denominator to existing bitcoin but leaves the numerator open to newly created bitcoin. The English limits the spending to bitcoin that already existed.  
  Proposed fix: <b>知見。</b> 2023–25年には、少額のコインは、2013–16年の同じ経過年数のコインよりも頻繁に使われました。一方、すでに存在していたビットコインのうち、使われた量の割合は低くなりました。その理由は確定していません。
- **F166** (critical, segment 173): 「コインが一年あたりに使われた回数」 leaves out 'each coin,' so the difference of about +0.18 can be read as a total for the size group rather than an annual difference per coin.  
  Proposed fix: 2014年から2026年まで、コインの大きさの区分ごとに、コイン一枚あたりの年間使用回数が、2013–16年の同じ経過年数のコインに比べてどれだけ多かったかを示す折れ線グラフです。
- **F167** (critical, segment 179): 「すでに存在していたビットコインの量100に対して、一年間に使われたビットコインの量」 restricts only the denominator to existing bitcoin, while the English also restricts the counted spending to that bitcoin.  
  Proposed fix: すでに存在していたビットコインの量100に対し、そのビットコインが一年間に使われた量は、2016–17年には約99、2023–25年には約63でした。
- **F168** (critical, segment 198): 「粗いビットコイン刻み…が2.0%、細かい刻み…が5.6%」 assigns the percentages to the step sizes. They are the shares of amounts that were round at those steps.  
  Proposed fix: 2025年の金額を大きさ別に示した棒グラフです。100ドル未満では、ドルで切りのいい金額が3.9%、ビットコインで切りのいい金額は、粗い刻み幅（0.0001ビットコイン）で2.0%、細かい刻み幅（0.00001ビットコイン）で5.6%でした。100ドルから10,000ドルでは同じ順に3.0%、5.8%、8.4%、10,000ドル超では0.4%、10.9%、12.2%でした。
- **F169** (major, segment 204): 「穏やかな日」 does not identify low price movement and can read as a reference to the weather in the standalone alt text.  
  Proposed fix: 棒がゼロより上だったのは2025年と2026年で、価格の値動きが小さい日に限ると、2020年から2022年もゼロより上でした。

## Minimal-diff review, 2026-12-29

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 25, 26, 168] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The Japanese repeatedly makes successive receipts sound like repetitions of the same numerical amount, obscuring what the study compares. A few other passages need to distinguish the timing of receipts, a halving of the price, and comparisons between periods.

- **F170** (major, segment 14): 「繰り返し現れるビットコインの金額」 sounds as though the same numerical amounts recur. The label refers to amounts received on separate occasions, whether or not they match.  
  Proposed fix: 繰り返し受け取ったビットコインの金額
- **F171** (major, segment 16): 「同じビットコインアドレスへの繰り返しの金額」 makes it sound as though the amounts themselves recur. What recurs is receipt at the same address; whether the amounts match is the finding.  
  Proposed fix: <b>知見。</b> 同じビットコインアドレスで繰り返し受け取った金額を比べると、価格が変動してもドルでの価値が保たれた割合は2011–15年より2024–26年のほうが高く、ビットコインの量が同じだった割合は逆に低くなっていました。
- **F172** (major, segment 19): 「一つのビットコインアドレスへの繰り返しの金額」 does not clearly tell a reader of the alt text that each pair consists of two receipts at the same address, rather than two already-matching amounts.  
  Proposed fix: 同じビットコインアドレスでの二度の受け取りを比べると、その間に価格が大きく変動してもドルでの価値が保たれた割合は、時とともに高くなりました。100組あたりで偶然だけで見込まれる数を上回った分は、2011–15年に約0.2組、2016–20年に1.8組、2021–23年に2.9組、2024–26年に5.8組です。100組あたり1組の位置にある破線は、意味があるとあらかじめ判断した最小の差を示します。
- **F173** (major, segment 20): 「繰り返しのビットコイン金額のペア」 can be read as pairs selected because their bitcoin amounts already match. The caption is counting pairs of separate receipts with a price swing between them.  
  Proposed fix: 同じビットコインアドレスでの二度の受け取りの間に価格が大きく変動したペアを比べると、2024–26年にドルでの価値が保たれたのは、100組あたりで偶然だけで見込まれる数より約6組多くなりました。
- **F174** (major, segment 22): 「一つのビットコインアドレスへの繰り返しの金額」 can be read as amounts that are already equal in bitcoin, although equality in bitcoin is the outcome being counted.  
  Proposed fix: 同じビットコインアドレスでの二度の受け取りを比べると、その間に価格が大きく変動してもビットコインの量が同じだった割合は、時とともに低くなりました。100組あたりで偶然だけで見込まれる数を上回った分は、2011–15年に約43組、2016–20年に29組、2021–23年に22組、2024–26年に18組です。
- **F175** (major, segment 23): 「繰り返しのビットコイン金額のペア」 makes it sound as though the pairs were selected for having the same bitcoin amount. The caption reports how often the amounts matched, among pairs of receipts separated by a large price swing.  
  Proposed fix: 同じビットコインアドレスでの二度の受け取りの間に価格が大きく変動したペアを比べると、ビットコインの量が同じだったのは、100組あたりで偶然だけで見込まれる数より、2011–15年には約43組、2024–26年には18組多くなりました。
- **F176** (major, segment 25): 「一つのアドレスへの二つの金額の間に価格が倍になった」 places a change over time between two numerical amounts. The price doubled in the interval between the two receipts.  
  Proposed fix: 2024–26年に、同じアドレスでの二度の受け取りの間にビットコインの価格が倍になった場合、二度目の受け取り額がビットコインでもドルでも最初の受け取り額と一致しなかった例は、価格が20–30%上がった場合より100件あたり約20件多くありました。価格が半分になった場合は約24件多く、この値は62組だけに基づきます。いずれも単純な割合で、偶然だけで見込まれる割合との比較ではありません。
- **F177** (major, segment 26): 「半減のあとのペア」 can be read as pairs after a Bitcoin mining-reward halving. The 62 pairs followed a halving of the market price.  
  Proposed fix: 価格が半分になったあとのペアは62組だけでした。
- **F178** (major, segment 168): 「2020年から使われる頻度が下がり」 and 「2023〜25年に使われる頻度が上がりました」 suggest a decline beginning in 2020 and a rise taking place within 2023–25. The English reports lower and higher spending frequencies for those periods, not trends within them.  
  Proposed fix: 中程度の大きさのコインが使われた頻度は2020年以降のほうが低く、調べた中で最小のコインが使われた頻度は2023–25年のほうが高くなっていました。
