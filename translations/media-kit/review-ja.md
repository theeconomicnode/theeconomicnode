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

Only after the fixes below. Several standalone texts lose their Bitcoin scope or obscure what was measured, and some translations change the strength, denominator, or interpretation of a finding.

- **F110** (major, segment 15): 「コインのほぼ半数」 drops the explicit population, “Bitcoin’s coins.” 「ビットコインの価値」 also invites a market-value reading where the model compares the bitcoin needed for the fee with the bitcoin in the coin.  
  Proposed fix: 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、移動の手数料に必要なビットコインの量が、そのコインに含まれる量を上回ることになります。
- **F111** (major, segment 16): 「コインのほぼ半数」 leaves the population unnamed. 「ビットコインの価値」 can be read as market value rather than the amount of bitcoin in each coin.  
  Proposed fix: <b>知見。</b> 手数料の単価を一定としたモデルでは、データ量が最も小さい新しい署名方式を使うと、ビットコインのコインのほぼ半数（いずれもごく少額）で、移動の手数料に必要なビットコインの量が、そのコインに含まれる量を上回ることになります。
- **F112** (critical, segment 17): 「新しい署名方式を使った場合に」 narrows the behavioral limitation to what people would do after using the new signature type. The English does not assume use: the study does not show what anyone would do.  
  Proposed fix: <b>示していないこと。</b> 人々がどう行動するか、コインの所有者が誰か、手数料がどう変わるかは、この研究からは分かりません。
- **F113** (major, segment 19): 「ビットコインの価値と同じか、それ以上」 can make the 46%–67% range sound as though it comes from a comparison with the coins’ market value. The threshold is the amount of bitcoin they contain.  
  Proposed fix: 新しい署名方式六つを比べた棒グラフです。手数料の単価を一定としたモデルでは、方式によって、コインの46%から67%で、移動の手数料に必要なビットコインの量が、そのコインに含まれる量と同じか、それ以上になる計算です。該当するコインに含まれるビットコインは、いずれもごく少量です。
- **F114** (major, segment 20): 「コインの割合」 does not name Bitcoin as the population in this standalone caption. 「ビットコインの価値」 can also be read as market value rather than the amount in the coin.  
  Proposed fix: 手数料の単価を一定とした場合、移動の手数料に必要なビットコインの量が、コインに含まれる量を上回ることになるビットコインのコインの割合を、新しい署名方式ごとに棒で示しています。
- **F115** (major, segment 56): 「単独で使われたコイン」 omits Bitcoin, leaving the subject of the percentages unnamed in standalone alt text. 「ロックを示した」 also makes it unclear that the percentages count locks visible in the record.  
  Proposed fix: 三つの期間それぞれに二本の棒があります。ビットコインのコインのうち、単独で使われたものについて、複数の鍵を指定するロックが記録上で見えた割合を示しています。ごく少額のコインでは5.0%、4.1%、0.5%、中程度の金額のコインでは21.0%、23.7%、11.1%でした。最後の期間では、一部のロックが見えていない可能性があります。
- **F116** (major, segment 57): 「単独で使われたコイン」 omits Bitcoin from the standalone caption. 「その四倍を超える頻度で示していました」 also leaves the measured comparison implicit: it is how often the record showed a lock naming several keys.  
  Proposed fix: ビットコインのコインのうち、単独で使われたごく少額のコインでは、複数の鍵を指定するロックが記録上で見えることはまれでした。2017年から2025年にかけて、中程度の金額のコインでそのようなロックが見えた頻度は、ごく少額のコインの四倍を超えていました。より新しい形式では、一部のロックが見えなくなることがあります。
- **F117** (critical, segment 73): 「ビットコインの使用が急に増えていました」 reads as an increase in general Bitcoin use. The chart is about the jump in the number of coins spent at about one hour, not broader use or adoption.  
  Proposed fix: 2015年から2026年までの月ごとの推移を一本の線で示しています。初めの数年には、ビットコインで、コインが届いてから約一時間後に使われるコインの数が急に増えていました。線は時とともに下がり、2026年にはその増加のごく一部しか残っていませんでした。破線は2018年11月を示しています。
- **F118** (critical, segment 74): 「ビットコインの使用の急増」 broadens the coin-spending measure to general Bitcoin use. 「各月を二つの水準に分けたとき」 also obscures the comparison: November 2018 is the dividing date that gives the best fit when the months on either side are represented by two levels.  
  Proposed fix: ビットコインでは、コインが届いてから約一時間後に使われるコインの数が急に増えていましたが、その増え方は2026年には2015年よりずっと小さくなっていました。月ごとの値を前後二つの期間に分け、それぞれに一つの水準を当てはめると、2018年11月で区切るのがデータに最もよく合います。破線はその区切りを示しています。
- **F119** (major, segment 92): 「ユーロ換算の線」 can be read as the dollar series converted into euros; it is a separate series for round euro amounts. 「2020年から2022年の点」 should explicitly identify the unreadable points as belonging to that series.  
  Proposed fix: ユーロ換算で切りのいい額に当たる件数が前後の額よりどれだけ多かったかを示す線は、100件あたり0.4件未満です。ユーロの線の2020年から2022年の点は、この手法ではその期間のユーロの結果にゆがみが生じるため、読み取れません。
- **F120** (major, segment 109): 「ブロックは、14日目に通常より1.4%遅く」 can be read as blocks arriving late relative to an expected time. The 1.4% describes the slower pace of block production.  
  Proposed fix: 検証した複数の二週間の期間で平均すると、ビットコインのブロック（トランザクションのまとまり）が生成されるペースは、14日目に通常より1.4%遅く、14日間で最も遅くなっていました。破線は、その差の大きさを見るための目安にすぎません。
- **F121** (major, segment 110): 「ブロックは……通常より1.4%遅く」 leaves it unclear whether the caption measures the pace of block production or the delay of individual blocks.  
  Proposed fix: 検証した二週間の期間の最終日には、ビットコインのブロックが生成されるペースは、平均して通常より1.4%遅くなっていました。5%の破線は、差の大きさを見るための目安です。
- **F122** (critical, segment 112): 「ブロックの日時」 does not make clear that the observation is the time recorded on the block. 「影響が出る大きさ」 turns the 600-second reference for a meaningful difference into a threshold at which an effect occurs.  
  Proposed fix: 棒グラフです。各二週間の最後のブロックに記録された時刻は、平均して予想より遅くなっていました。2012年までは35秒、2013年から2017年は73秒、2018年から2021年は32秒、2022年から2026年は131秒です（年の区切りはおおよそです）。600秒の破線は、意味のある差とみなす基準を示しています。
- **F123** (critical, segment 113): 「ブロックの日時」 can be read as when the block actually arrived rather than its recorded time. 「影響が出るには小さすぎます」 implies an effect was ruled out, whereas the English says the observed difference was too small to matter.  
  Proposed fix: 各棒は複数年をまとめた値を示しています。ブロックはトランザクションのまとまりです。各二週間の最後のブロックに記録された時刻は、平均して予想より32〜131秒遅くなっていました。意味のある差とみなすには小さすぎました。
- **F124** (critical, segment 122): 「手数料が低い場合」 can mean periods when fees generally were low. The finding compares fee levels: it was the fees at the low end that rose the most in percentage terms.  
  Proposed fix: 手数料のうち、低い水準のものが、割合で見ると最も大きく上がっていました。
- **F125** (critical, segment 128): 「数が少なかった」 can select periods with a low daily block count, rather than periods with fewer blocks per day than in the preceding period. That comparison determines which 124 periods were counted.  
  Proposed fix: 2016年から2024年までに、ビットコインの一日あたりのブロック（トランザクションのまとまり）数が前の期間より少なかった二週間の期間は124ありました。そのうち78の期間で、ブロック内のスペースの単位あたりの典型的な手数料が上がりました。右にある点ほど、ブロックが作られるペースが遅かった期間を表します。
- **F126** (critical, segment 129): 「ブロック）が少なかった」 can describe periods with a low absolute count. The 78 of 124 result is for periods in which the daily count was lower than in the preceding period.  
  Proposed fix: 2016年から2024年までに、ビットコインが一日あたりに作るトランザクションのまとまり（ブロック）の数が前の期間より少なかった二週間の期間は124あり、そのうち78の期間で、ブロック内のスペースの単位あたりの典型的な手数料が上がりました。
- **F127** (major, segment 140): 「八つの大きさすべてに一本の線を引いた」 can sound like connecting the observations, rather than fitting one line using all eight size groups. 「保有量あたり」 can also be read as referring to people’s holdings rather than equal amounts of bitcoin in the coins.  
  Proposed fix: コインの八つの大きさの区分すべてに一本の線を当てはめた推定では、同じ量のビットコインで比べると、最大のコインに含まれるビットコインは、最小のコインに含まれるビットコインに比べ、2014–19年には約54倍、2020–22年には38倍、2023–25年には6.5倍の頻度で使われていました。
- **F128** (critical, segment 147): 「ほとんどの年」 suggests almost every year. “Most years” means a majority here, not nearly all; segment 148 gives 8 of 12 years for 2014 to 2025.  
  Proposed fix: 最大のコイン（100ビットコイン以上）は、過半数の年で最も色が濃く、2022年に106.8倍でピークになりました。
- **F129** (critical, segment 157): In 「2020〜22年に使われたビットコインの半分超」, the denominator can be read as all bitcoin spent. The English limits it to bitcoin spent from coins containing at least 100 bitcoin.  
  Proposed fix: 2020–22年に100ビットコイン以上のコインから使われたビットコインのうち、半分超が10,000ビットコイン以上のコインからのものでした。10,000ビットコイン以上のこれらのコインは、作られてから平均で一日未満で使われていました。
- **F130** (critical, segment 170): 「同じだけの年数」 suggests matching by years rather than by elapsed time since creation. Separately, 「使われたビットコインの量」 is not explicitly restricted to bitcoin that already existed, making it possible to read the sentence as total spending divided by existing supply.  
  Proposed fix: <b>知見。</b> 2023–25年には、少額のコインは、作られてから同じだけ時間がたった2013–16年のコインよりも頻繁に使われました。一方、すでに存在していたビットコインのうち、使われた量の割合は低くなっていました。その理由は確定していません。
- **F131** (major, segment 173): 「同じ年数」 suggests an age comparison measured in years, and 「回数を……比べた折れ線グラフ」 does not say up front that the chart plots the difference in annual spends per coin, rather than the two sets of counts.  
  Proposed fix: 2014年から2026年まで、コインの大きさ別に、作られてから同じだけ時間がたった2013–16年のコインと比べて、一枚あたり一年に何回多く使われたかを示す折れ線グラフです。
- **F132** (critical, segment 179): 「長い間使われていないコイン」 turns the relative category “older coins” into an absolute long-unspent category. 「低下の一因」 also suggests a causal claim where the English offers only a possible partial explanation.  
  Proposed fix: 作られてからの経過時間がより長いコインを考慮すると、この低下の一部を説明できるかもしれません。
- **F133** (major, segment 192): 「ある刻み幅で比べると」 can be read as applying one common step size to both currencies. The comparison changes the step used to classify round bitcoin amounts.  
  Proposed fix: <b>知見。</b> 2025年には、ビットコインのある刻み幅で比べると、ドルで切りのいい金額のほうが、ビットコインで切りのいい金額より多く見られました。ビットコインの刻み幅をより細かくすると、逆にビットコインで切りのいい金額のほうが多く見られました。

## Minimal-diff review, 2026-12-28

Segments [12, 13, 14, 15, 16, 17, 19, 20, 22, 23, 30, 36, 37, 39, 40, 50, 51, 56, 57, 64, 65, 66, 67, 73, 74, 81, 83, 86, 87, 90, 92, 95, 103, 106, 109, 110, 112, 113, 120, 121, 122, 125, 126, 128, 129, 131, 132, 139, 140, 145, 147, 148, 154, 156, 157, 160, 167, 170, 173, 174, 176, 179, 180, 183, 190, 192, 195, 196, 198, 199, 201, 202, 204, 205, 228] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. Several findings and chart descriptions lose their measurement scope, obscure what was counted, or change the comparison or unit.

- **F134** (major, segment 12): The link omits the authoritative English title required for a citation to a TEN page. 「小さなコインが持つ価値」 also loses the very small bitcoin amounts at issue and does not make clear that the cost is the fee to move a coin.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [ビットコインの新しい署名方式では、ごく少額のコインを移す手数料が、そのコインに含まれるビットコインの価値を上回るのでしょうか？]</a>
- **F135** (critical, segment 15): 「コインのほぼ半数」 leaves the denominator unnamed. The English says nearly half of Bitcoin's coins, not nearly half of an unspecified set of coins or of the amount of bitcoin.  
  Proposed fix: Replace 「コインのほぼ半数（いずれもごく少額）で」 with 「ビットコインのコイン全体のほぼ半数（いずれもごく少額）で」.
- **F136** (critical, segment 16): 「コインのほぼ半数」 omits the explicit denominator, Bitcoin's coins.  
  Proposed fix: Replace 「コインのほぼ半数（いずれもごく少額）で」 with 「ビットコインのコイン全体のほぼ半数（いずれもごく少額）で」.
- **F137** (critical, segment 20): 「コインの割合」 does not identify the population as Bitcoin's coins. Mentioning the bitcoin contained in each coin does not define the chart's denominator.  
  Proposed fix: ビットコインのコインのうち、手数料の単価を一定とした場合に、移すための手数料がそのコインに含まれるビットコインの価値を上回ることになるものの割合を、新しい署名方式ごとに棒で示しています。
- **F138** (critical, segment 22): 「手数料の価格を一つに固定した」 can mean the total fee is fixed. The model fixes the unit price, while the total fee differs by signature type. 「最も重い種類」 also leaves the reader guessing what 'heavy' measures.  
  Proposed fix: 七つの署名方式を比べた棒グラフです。手数料の単価を一定としたモデルでは、記録された典型的な少額の金額に対する手数料の割合は、現在使われている中で最も新しい方式で3%、ML-DSAで23%、データ量が最も大きい方式で96%です。
- **F139** (major, segment 39): 「コインに割り当てられたビットコインの手数料全体の割合」 can be read as a share of the fees already allocated to those coins. The denominator is all Bitcoin fees.  
  Proposed fix: 2015年から2026年12月20日までの各年について、0.01ビットコイン未満のコインに割り当てられた手数料がビットコインの手数料全体に占める割合と、それらのコインに含まれるビットコインがビットコイン全体に占める割合を示しています。含まれるビットコインの量が多いコインほど、各手数料のより大きな部分が割り当てられます。コインは持ち主ではありません。
- **F140** (major, segment 40): 「コインに割り当てられたビットコインの手数料全体の割合」 leaves it unclear that the allocated fees are the numerator and that all Bitcoin fees are the denominator.  
  Proposed fix: 2015年から2026年12月20日までの各年について、0.01ビットコイン未満のコインに割り当てられた手数料がビットコインの手数料全体に占める割合と、それらのコインに含まれるビットコインがビットコイン全体に占める割合を示しています。含まれるビットコインの量が多いコインほど、各手数料のより大きな部分が割り当てられます。コインは持ち主ではありません。
- **F141** (major, segment 56): 「単独で使われたコイン」 drops Bitcoin from the standalone alt text. 「ロックを示した」 also does not tell a general reader that the lock is a visible condition for using the coin.  
  Proposed fix: 三つの期間にそれぞれ二本の棒があります。ビットコインで単独で使われたコインのうち、複数の鍵を明記したロック（コインを使うための条件）が見えていた割合は、ごく少額のコインで5.0%、4.1%、0.5%、中程度の大きさのコインで21.0%、23.7%、11.1%でした。最後の期間では、一部のロックが見えていない可能性があります。
- **F142** (major, segment 57): 「単独で使われたコイン」 drops Bitcoin from the standalone caption, and 「ロックを示す」 leaves the spending condition unexplained.  
  Proposed fix: ビットコインで単独で使われたコインのうち、ごく少額のコインで、複数の鍵を明記したロック（コインを使うための条件）が見えることはまれでした。2017年から2025年には、中程度の大きさのコインでそのロックが見えた割合は、ごく少額のコインの四倍を超えていました。より新しい形式では、一部のロックが見えなくなっている可能性があります。
- **F143** (major, segment 66): 「予想より多くなっていました」 can sound like an increase over time, and 「盛り上がり」 can suggest a surge in general activity. The finding is an excess over the expected number of coins used at about one hour.  
  Proposed fix: ビットコインでは、2015年からの四年間、届いてから約一時間後に使われたコインの数が予想を上回っていました。2025年までには、その上振れはわずかしか残っていませんでした。
- **F144** (major, segment 67): 「盛り上がりの小さな部分」 obscures what remained in 2025: a small part of the excess over the expected coin count.  
  Proposed fix: <b>知見。</b> ビットコインでは、2015年からの四年間、届いてから約一時間後に使われたコインの数が予想を上回っていました。2025年までには、その上振れはわずかしか残っていませんでした。
- **F145** (major, segment 73): 「ビットコインの使用が急に増えていました」 reads as a jump in general Bitcoin use or in the amount used, rather than a bump in the number of coins moved at about one hour.  
  Proposed fix: 2015年から2026年までの月ごとの推移を一本の線で示しています。初めの数年は、ビットコインで、届いてから約一時間後に使われたコインの数が、その前後の時点より多くなっていました。線は時とともに下がり、2026年にはその上振れはわずかしか残っていません。破線は2018年11月を示します。
- **F146** (major, segment 74): 「ビットコインの使用の急増」 obscures the coin-count measure. 「各月を二つの水準に分けた」 also sounds as if each month is split, rather than the monthly series being split at one date and fitted at two levels.  
  Proposed fix: ビットコインでは、届いてから約一時間後に使われたコインの数の上振れは、2026年には2015年よりずっと小さくなっていました。2018年11月の破線は、月ごとの推移を前後二つの期間に分け、それぞれを一つの水準で表したときに、データに最もよく当てはまる区切りを示しています。
- **F147** (major, segment 87): 「切りのいい額でのドルの上乗せ」 can read as a markup in dollars. The 13-fold comparison is between excess counts of round amounts, not monetary markups.  
  Proposed fix: 2023年から2026年11月まで、10,000ドル未満のビットコインの金額では、ドル換算で切りのいい額に当たった件数の上振れは、ユーロ換算での上振れの約13倍でした。円とポンドでは件数の上振れは見つかりませんでしたが、小さな上振れは見逃している可能性があります。
- **F148** (critical, segment 95): In 「ポンドはそれらを下回りました」, 「それら」 points back to the yuan and yen's invented rates. The English compares the pound with its own invented rates.  
  Proposed fix: Replace the final sentence with 「人民元と円では、それぞれの仮の為替レートすべてを上回る結果にはなりませんでした。ポンドの結果は、ポンド用の仮の為替レートで得られた結果を下回りました。」
- **F149** (critical, segment 106): 「二週間の期間235」 can read as period number 235 rather than a sample of 235 periods. 「影響が出るほど」 also makes the threshold sound like a demonstrated effect rather than a pattern large enough to matter.  
  Proposed fix: <b>知見。</b> ビットコインの二週間の期間を235区間調べたところ、ネットワーク全体の平均では、ブロックができる間隔にも、ブロックに記された時刻にも、意味のある大きさのパターンは見られませんでした。
- **F150** (critical, segment 112): 「ブロックの日時は、平均して予想より遅くなっていました」 can be read as actual block production being late. The measurement is the time written on the block. 「影響が出る大きさ」 also suggests an observed effect rather than a reference threshold.  
  Proposed fix: 棒グラフです。各二週間の最後のブロックに記された時刻は、平均して予想より後でした。その差は、2012年までは35秒、2013年から2017年は73秒、2018年から2021年は32秒、2022年から2026年は131秒です（年の区切りはおおよそです）。600秒の破線は、意味のあるずれとみなす水準を示します。
- **F151** (critical, segment 113): 「ブロックの日時は、平均して予想より32〜131秒遅れていました」 can imply that blocks actually arrived late. The 32–131 seconds refer to the time written on the closing block.  
  Proposed fix: 各棒は複数年をまとめたものです。ブロックはトランザクションのまとまりで、各二週間の最後のブロックに記された時刻は、平均して予想より32〜131秒後でした。意味のあるずれとみなすには小さすぎます。
- **F152** (major, segment 122): 「手数料が低い場合」 can mean periods or circumstances when fees were low. The English compares the percentage increases for lower and higher fees.  
  Proposed fix: Replace the last sentence with 「上昇率が最も大きかったのは、低い水準の手数料でした。」
- **F153** (major, segment 140): 「保有量あたり」 can suggest normalization by people's holdings. The comparison is made for equal amounts of bitcoin contained in the coin-size groups.  
  Proposed fix: 八つの大きさの区分すべてに一本の線を当てはめて推定しました。同じ量のビットコインあたりで比べると、最大のコインに含まれるビットコインは、最小のコインに含まれるビットコインより、2014–19年には約54倍、2020–22年には38倍、2023–25年には6.5倍の頻度で使われていました。
- **F154** (critical, segment 147): 「ほとんどの年」 strengthens 'most years' to almost all years. 「106.8倍」 makes the annual spending frequency per amount of bitcoin into a multiple of an unstated benchmark.  
  Proposed fix: ヒートマップです。2014年から2025年までと、2026年の12月8日までを各年一行で示し、列はコインの大きさ別です。色が濃いほど、含まれるビットコインの量あたりで使われた頻度が高いことを示します。最大のコイン（100ビットコイン以上）は、半数を超える年で最も色が濃く、2022年に年106.8回でピークに達しました。
- **F155** (major, segment 148): 「調べた中で最小のコインは2023〜25年に上がりました」 makes the coins themselves the subject of 'rose' and can be read as a price increase. What rose was how often they were used.  
  Proposed fix: Replace 「調べた中で最小のコインは2023〜25年に上がりました」 with 「調べた中で最小のコインが使われる頻度は2023–25年に上がりました」.
- **F156** (critical, segment 156): 「大きなコインによる使用全体の半分」 makes the coins the doers and leaves it unclear whether the share is of spending events or of the amount of bitcoin used.  
  Proposed fix: 三つの列で期間を比べています。2020–22年に大きなコインから移されたビットコインの量のうち、最大級のコインから移された分が半分を超えていました。他の二つの期間では、その割合ははるかに低くなっていました。図が示しているのはコインであり、人ではありません。
- **F157** (critical, segment 157): 「2020〜22年に使われたビットコインの半分超」 can be read as half of all bitcoin spent in the period. The denominator is only bitcoin spent from coins of 100 bitcoin or more.  
  Proposed fix: 2020–22年に100ビットコイン以上のコインから移されたビットコインのうち、10,000ビットコイン以上のコインから移された分が半分を超えました。10,000ビットコイン以上のコインは、作られてから平均で一日未満で使われていました。
- **F158** (major, segment 195): 「37.5%、その後5.6%」 leaves the years of the finer-step values unclear. The English gives the pair in parallel with the preceding 2014 and 2025 values.  
  Proposed fix: Replace 「小さいほうの刻み（0.00001）：37.5%、その後5.6%。」 with 「細かいほうのビットコインの刻み幅（0.00001）：2014年に37.5%、2025年に5.6%。」
- **F159** (major, segment 198): 「粗いビットコイン刻み（0.0001ビットコイン）が2.0%」 equates the step itself with a percentage. The percentages are shares of amounts that were round at each step.  
  Proposed fix: 2025年の金額を大きさ別に比べた棒グラフです。100ドル未満では、ドルで切りのいい金額の割合は3.9%、ビットコインで切りのいい金額の割合は0.0001ビットコイン刻みで2.0%、0.00001ビットコイン刻みで5.6%でした。同じ順に、100ドルから10,000ドルでは3.0%、5.8%、8.4%、10,000ドル超では0.4%、10.9%、12.2%でした。
- **F160** (major, segment 204): 「きりのよいドルの金額がきりのよいビットコインの金額より多かった」 can be read as comparing the sizes of the amounts rather than how frequently they occurred. 「穏やかな日」 also leaves the standalone reader guessing what was calm.  
  Proposed fix: 2018年から2026年12月8日までの年ごとの棒グラフです。棒がゼロより上なら、ドルで切りのいい額に当たる件数が、ビットコインで切りのいい額に当たる件数より多かったことを示します。棒がゼロより上だったのは2025年と2026年で、価格の値動きが小さい日に限ると2020年から2022年もそうでした。ビットコインは0.0001の刻み幅で数えています。
