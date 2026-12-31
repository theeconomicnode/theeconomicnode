# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2f7f258ccddbb6a5fcbe5fd02171d1ce69eac08b2e2c444248d8488257ef1ed4`; 17354 tokens in, 8527 out; about $0.12.

## Verdict

Only after the fixes below. The Japanese drops part of the description and details from two study titles, obscures several comparisons, and changes the scope or strength of some findings and limitations.

## Findings

- **F1** (major, segment 2): 「素朴な問い」 omits “about money.” The bitcoin example remains, but the standalone description no longer says what kind of questions the page starts with.  
  Proposed fix: 初めての方へ。「ビットコインは使われる（支払いに限らず移動する）のか、貯められるのか」といった、お金についての素朴な問いから始め、研究で分かったことと、示せないことをご覧ください。
- **F2** (major, segment 7): 「少額の利用者」 attaches a monetary amount to the users themselves. “Small users” refers to users operating on a small scale.  
  Proposed fix: <a href="#fees">手数料は小口の利用者にとって公平ですか？</a>
- **F3** (major, segment 9): 「悪用」 frames the question as one about malicious misuse. “Game the rules” asks whether miners can turn the rules to their advantage, including without breaking them.  
  Proposed fix: <a href="#miners">マイナーはビットコインのルールを逆手に取って得をすることができるのでしょうか？</a>
- **F4** (major, segment 16): 「それぞれの研究は独立しています」 can be read as a claim that the studies were conducted independently. Here, “stands on its own” means each study can be read without first reading the others.  
  Proposed fix: どの研究も、ほかの研究を先に読まなくても理解できます。
- **F5** (critical, segment 21): 「ちょうどのドル額」 does not clearly convey “whole-dollar amounts”: amounts with no cents, not merely exact or round-looking dollar amounts.  
  Proposed fix: 2025年には、100ドル未満の少額のコインは、ドル換算でセントがつかない金額になることがよくありましたが、ビットコインで切りのよい金額になることも同じくらいよくありました。
- **F6** (critical, segment 24): The Japanese title drops “In 2014–25,” leaves “bitcoin” out of 「大きなコイン」, and uses 「より多く使われた」, which can suggest a larger quantity rather than more frequent spending.  
  Proposed fix: Replace only the bracketed translation with: [2014–25年、ビットコインでは少額のコインより高額のコインのほうが頻繁に使われましたが、最近はその差が縮まっています]
- **F7** (critical, segment 25): 「同じビットコイン量であれば」 can sound as though the individual large and small coins have the same value. The comparison is between the two groups per equal total amount of bitcoin.  
  Proposed fix: 最近は差が縮まっていますが、十二年間を通して見ると、同じ量のビットコインあたりでは、高額のコインのほうが少額のコインよりも頻繁に使われていました。
- **F8** (critical, segment 29): 「2013〜16年の同じ年齢のコイン」 can be read as coins dating from 2013–16 rather than coins observed at the same age during that period. 「全体として使われるビットコインは減っている」 also leaves the contrast between spending frequency and the total amount spent less explicit than in English.  
  Proposed fix: 最近の少額のコインは、作成から同じ時間が経過した2013–16年当時のコインよりも頻繁に使われていますが、使われるビットコインの量は全体では減っています。その理由は確定していません。
- **F9** (major, segment 30): 「既存のビットコイン全体がどのくらいの頻度で使われるか」 can sound like the study counts occasions when all existing bitcoin is spent together. “Overall” describes how the frequency is measured, not what moves in a single event.  
  Proposed fix: <b>このパスに入っている理由：</b>すでに存在するビットコインが使われる頻度を全体で調べ、コインの作成からの経過時間が長くなっただけなのかを問います。
- **F10** (major, segment 37): The bracketed Japanese title omits “like $50.” A reader of the Japanese title alone loses the example that explains what a round dollar figure means here.  
  Proposed fix: Replace only the bracketed translation with: [ビットコインの金額は、50ドルのような切りのよいドル額と一致するのでしょうか？]
- **F11** (critical, segment 38): 「そのすぐ隣の金額」 does not clearly point to values just above and below the round dollar figures. 「はるかに少なくなっています」 can also imply a decline over time; the English says round figures in the other currencies were far less common than round dollar figures.  
  Proposed fix: 2020年以降の10,000ドル未満のビットコインの金額は、ドル換算では、切りのよい金額のすぐ前後の額よりも、切りのよい金額そのものに当たることのほうが多くありました。ユーロ、円、ポンド、元で切りのよい金額に当たることは、ドルの場合よりはるかに少なく見られました。
- **F12** (major, segment 42): 「少額の利用者」 describes the users themselves as a small amount rather than referring to small-scale users.  
  Proposed fix: 手数料は小口の利用者にとって公平ですか？
- **F13** (major, segment 43): 「少額の利用者」 attaches the amount to the users themselves and obscures whose fee burden is in question.  
  Proposed fix: 小口の利用者は、手数料を不相応に多く負担することになっていないでしょうか。
- **F14** (critical, segment 45): 「遅いときほど手数料が高く」 suggests that fees were progressively higher the slower blocks came. “Slower blocks went with higher fees” states an association without that added gradation.  
  Proposed fix: 2016年から2024年まで、ブロックの生成が遅かったときには手数料が高く、最も低い手数料の上昇幅が最も大きくなりました。
- **F15** (critical, segment 47): 「ブロックの容量を絞る」 suggests reducing block capacity itself. The limitation concerns miners leaving some available block space unused.  
  Proposed fix: <b>示していないこと：</b>マイナーのグループが利用できるブロックスペースの一部を意図的に使わずに残すことは決してない、とは言えません。一つのグループがそうしていても、この集計には表れないかもしれません。
- **F16** (major, segment 52): 「悪用」 implies malicious misuse rather than asking whether miners can turn the rules to their own advantage.  
  Proposed fix: マイナーはビットコインのルールを逆手に取って得をすることができるのでしょうか？
- **F17** (critical, segment 54): 「協力してブロックの生成を遅らせることができました」 can read as saying the miners succeeded in slowing block production. “Could” introduces a possibility; the next sentence asks whether it happened.  
  Proposed fix: Replace only the bracketed translation with: [ビットコインのマイナーが協力すれば、ブロックの生成を遅らせることは可能でした。実際にそうしたのでしょうか？]
- **F18** (major, segment 55): 「ブロック時間」 can mean either elapsed time or a block timestamp. The finding distinguishes the intervals between blocks from the times recorded on the blocks.  
  Proposed fix: ビットコインの二週間単位の期間を235回分調べたところ、ネットワーク全体の平均では、ブロックができる間隔にも、ブロックに記録された時刻にも、意味があると言えるほど大きなパターンは見られませんでした。
- **F19** (major, segment 56): 「ルールを操作した」 can imply that miners altered the rule itself. The study tests whether they coordinated to make the existing difficulty adjustment work to their advantage.  
  Proposed fix: <b>このパスに入っている理由：</b>マイナーが協力して、マイニングの難しさを二週間ごとに設定し直す仕組みが自分たちに有利に働くよう仕向けたかどうかを検証しています。
- **F20** (critical, segment 59): 「高い水準にありました」 says fee rates were at a high level. “Were higher” is a comparison with periods when blocks came faster, not a claim about an absolute level.  
  Proposed fix: <b>このパスに入っている理由：</b>ブロックの生成ペースを利用者の側から見ています。ブロックの生成が遅かったときのほうが、手数料率は高くなっていました。
- **F21** (major, segment 60): 「少額の利用者」 obscures the group in the linked question and should match the corrected section heading.  
  Proposed fix: この研究の知見と限界は、<a href="#fees">手数料は小口の利用者にとって公平ですか？</a>にまとめています。
- **F22** (major, segment 67): 「価格予測は決して行いません」 reads as a project-wide pledge never to make price predictions. The English describes what subscribers receive: an email for each new study, never a price prediction.  
  Proposed fix: 新しい研究は毎回、メールでお届けします。一つの問い、一文の答え、一つのグラフです。購読は無料で、メールに価格予測が載ることはありません。<a href="/feed.xml">RSS</a>や<a href="/subscribe/">その他の配信先</a>でフォローすることもできます。

## Could not verify

- Whether the rendered page uses the translated strings in segments 13–15 as the button tooltips. The title attributes in the supplied markup for segment 12 remain in English.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation changes several findings or limitations, notably the distinction between keys named and keys required, the comparison between fee share and bitcoin share, and the conditional result of the signature model.

- **F23** (critical, segment 21): 「より細かい刻みでは少なくなりました」can read as a drop in the frequency of round dollar amounts. The finding is that the comparison with round bitcoin amounts reversed at the finer step size.  
  Proposed fix: 2025年には、ある刻み幅ではドルで切りのよい金額のほうがビットコインで切りのよい金額よりよく見られましたが、より細かい刻み幅では逆でした。
- **F24** (critical, segment 29): 「使われた量は減りました」commits to a decline in absolute volume. The English compares how much of the bitcoin that already existed was spent in the two periods without explicitly specifying an absolute volume.  
  Proposed fix: 2023–25年には、ビットコインの少額のコインは、2013–16年のコインと作られてから同じだけ時間がたった時点で比べると、より頻繁に使われました。一方、すでに存在していたビットコインのうち使われた分は、2013–16年より少なかったです。その理由は確定していません。
- **F25** (critical, segment 32): 「より多くの鍵が必要な」means more keys are required to open the lock. The study title concerns how many keys the lock names, not how many must be used.  
  Proposed fix: Replace the bracketed translation with: ［ビットコインでは、金額の大きいコインに、より多くの鍵を指定するロックがかかっているのでしょうか］
- **F26** (major, segment 33): 「単独で使われた中規模のコインは、ごく小さなコインの四倍を超える頻度で」does not make clear that the comparison is between two amount groups within coins spent alone. 「一部」also leaves a standalone reader guessing what may be hidden.  
  Proposed fix: ビットコインでは、2017–25年に単独で使われたコインのうち、複数の鍵を指定するロックが見つかった割合は、中程度の金額のコインで、ごく少額のコインの四倍を超えていました。そのようなロックの一部は、記録からは見えない可能性があります。
- **F27** (major, segment 34): 「大きなコインは、…ロックがかかっていることが、より多い」does not clearly distinguish a higher proportion of coins with such locks from a larger number of coins or locks.  
  Proposed fix: <b>このパスに入っている理由：</b>次の問いを検証しています。ビットコインでは、複数の鍵を指定するロックがかかっている割合は、金額の大きいコインのほうが高いのでしょうか。
- **F28** (major, segment 35): 「コインの大きさ」can mean physical or data size. The limitation concerns the bitcoin amount in one coin, which is not a measure of anyone’s wealth.  
  Proposed fix: <b>示していないこと：</b>コインの金額は誰かの資産額を示すものではなく、そのロックも、コインがどれだけ安全だったかを測るものではありません。
- **F29** (critical, segment 42): 「上乗せ分ははるかに少数でした」does not say what was higher or what the other currencies are being compared with. Each currency’s excess is relative to nearby amounts, and that excess was much smaller than for US dollars.  
  Proposed fix: 2020年から2026年11月まで、10,000米ドル未満に相当するビットコインの金額を米ドルで見ると、切りのよい額のほうが、そのすぐ前後の額よりも多く見られました。ユーロ、円、ポンド、人民元でも切りのよい額とその前後の額を比べると、出現頻度の差は米ドルの場合よりはるかに小さかったです。
- **F30** (critical, segment 49): 「ペースが遅いときには、手数料が高くなる傾向」reads as a tendency for fees to rise when the pace slows. The English reports that fees tended to be higher during the slower periods studied.  
  Proposed fix: 2016年から2024年にかけて、ビットコインにトランザクションのまとまりが追加されるペースが遅かったときは、手数料が高い傾向にありました。上昇率が最も大きかったのは、低い手数料でした。
- **F31** (critical, segment 50): 「手数料率が高くなる傾向」turns higher fee-rate levels into a tendency for rates to rise. 「安い側」also leaves it unclear that the largest percentage rise was at the low end of the fee-rate distribution.  
  Proposed fix: <b>このパスに入っている理由：</b>2016年から2024年までのデータでは、ブロックが追加されるペースが直前の期間より遅かった2週間には、手数料率が高い傾向にありました。上昇率が最も大きかったのは、手数料率の低い層でした。
- **F32** (critical, segment 51): 「ブロックの容量を絞っている」suggests miners reduced block capacity itself. The limitation is that the totals cannot rule out miners deliberately leaving some available block space unused.  
  Proposed fix: <b>示していないこと：</b>利用できるブロックのスペースの一部をあえて空けておくマイナーがいないとは示せません。一つのグループがそうしていたとしても、これらの合計には表れないかもしれません。
- **F33** (major, segment 56): 「到着」does not say what arrived or where, and 「その盛り上がり」can sound like a general surge in activity rather than the number of coins spent above what was expected.  
  Proposed fix: 2015年からの四年間、ビットコインの記録に現れてから約一時間後に使われたコインの数は、予想を上回りました。2025年までには、その予想を上回った分はわずかしか残っていませんでした。
- **F34** (critical, segment 59): 「価値よりはるかに多くの手数料を負担している」says the fee amount exceeds the coins’ value and makes the coins bear the fees. The finding compares the share of fees assigned to those coins with the share of bitcoin they contain.  
  Proposed fix: Replace the bracketed translation with: ［ビットコインでは、少額のコインに割り当てられた手数料の割合は、それらのコインに含まれるビットコインの量が全体に占める割合をはるかに上回っていました］
- **F35** (critical, segment 61): 「持ち分を超える手数料を負担」can mean the fees exceed the coins’ own value, and it makes the coins the fee payers. The question concerns the share of fees assigned to the coins relative to their share of bitcoin.  
  Proposed fix: <b>このパスに入っている理由：</b>次の問いを検証しています。ビットコインでは、0.01 ビットコイン未満のコインに割り当てられる手数料の割合は、それらのコインに含まれるビットコインの量が全体に占める割合より高いのでしょうか。
- **F36** (major, segment 63): The link replaces the required exact English title with Japanese only. 「小さなコインが持つ価値」also obscures that the comparison is with the bitcoin amount in a very small-value coin and applies if the new signatures are used.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a>［ビットコインで新しい署名を使うとしたら、ごく少額のコインでは、手数料がコイン自体の金額を上回るのでしょうか］
- **F37** (critical, segment 64): 「上回ります」states the modeled result outright rather than preserving “would.” 「手数料の価格」and「最も軽い」also leave the fixed fee price and the signature’s size unclear, while「コインの持つ価値」obscures the amount of bitcoin in the coin.  
  Proposed fix: 手数料の単価を一つに固定したモデルで、新しい署名のうち最もデータ量が少ないものを使うと仮定すると、ビットコインのコインの半数近くで、手数料がコイン自体の金額を上回ることになります。該当するコインはすべてごく少額です。
- **F38** (major, segment 65): 「新しいビットコインの署名では」does not clearly state the hypothetical use of the new signatures, and「そのコインの持つ価値」can suggest a valuation rather than the bitcoin amount in the coin.  
  Proposed fix: <b>このパスに入っている理由：</b>この問いを検証しています。ビットコインで新しい署名を使うとしたら、少額のコインをトランザクションに加えるコストが、そのコイン自体の金額を上回ることになるのでしょうか。
- **F39** (critical, segment 66): 「誰が何をするか」can read as a question about identifying future actors. The limitation is that the model does not show how people would act or how fees would change under the proposed signature scenario.  
  Proposed fix: <b>示していないこと：</b>新しい署名が使われた場合に、人々がどう行動するか、手数料がどう変化するかは示していません。また、コインを誰が所有しているかも示していません。
- **F40** (major, segment 73): 「一つのマイナー」can be read as one mining device. The limitation concerns an individual miner or one group acting independently.  
  Proposed fix: マイナー一人またはマイナーの一グループが、ほかと協調せずに行動した可能性は排除できません。
- **F41** (major, segment 85): 「毎週月曜日に…短いメールをお送りします」gives the day but does not preserve the explicit promise of one email each Monday.  
  Proposed fix: 毎週月曜日に、その週の新しいビットコイン研究をまとめた短いメールを一通お送りします。ワンクリックで配信を停止できます。アドレスを販売することはありません。

## Minimal-diff review, 2026-12-28

Segments [21, 29, 32, 34, 35, 42, 49, 50, 51, 56, 57, 59, 61, 64, 66, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The changed segments need corrections to the comparison periods, the scope of the on-chain measurements, and the wording of two findings and a limitation.

- **F42** (critical, segment 29): 「2013〜16年のコイン」 can mean coins created in 2013–16. The English uses 2013–16 as the period in which spending was observed, comparing coins at the same age.  
  Proposed fix: ビットコインでは、コインが作られてからの経過時間をそろえて比べると、2023–25年の少額のコインは、2013–16年に観察されたコインより頻繁に使われました。
- **F43** (critical, segment 29): 「使われた分は減りました」 can read as a decline in the absolute amount spent. The comparison is with the stock of bitcoin that already existed.  
  Proposed fix: 一方、すでに存在していたビットコインのうち、使われた割合は低くなりました。
- **F44** (major, segment 32): In the standalone title, 「より多くの鍵を指定するロック」 does not make clear that the lock sets the conditions for using the coin. A reader should not have to know Bitcoin's locking terminology to understand the question.  
  Proposed fix: ［ビットコインでは、金額の大きいコインのほうが、使うための条件に記されている鍵の数が多いのでしょうか］
- **F45** (critical, segment 42): 「出現頻度の差」 gives an undirected gap. The English compares the excess at round figures over nearby figures, not just how far apart the frequencies were.  
  Proposed fix: 同じ範囲で比べると、切りのよい額の出現頻度がそのすぐ前後の額を上回る度合いは、ユーロ、円、ポンド、人民元では米ドルの場合よりはるかに小さかったです。
- **F46** (major, segment 49): 「ビットコインにトランザクションのまとまりが追加される」 reads as though batches are added to the currency. The standalone summary needs to make clear that Bitcoin records transactions in batches and that the pace of recording is what varied.  
  Proposed fix: 2016年から2024年にかけて、ビットコインでトランザクションがひとまとまりずつ記録されるペースが遅かったときは、手数料が高い傾向にありました。
- **F47** (major, segment 56): 「ビットコインの記録に現れてから約一時間後に使われた」 puts the arrival on Bitcoin's record but leaves the later use unspecified. The English also locates the measured spending on Bitcoin.  
  Proposed fix: 2015年からの四年間、ビットコインでは、記録に現れてから約一時間後に使われた（記録上で移動した）コインの数が予想を上回りました。
- **F48** (major, segment 57): 「届いてから」 can imply receipt by a person, and 「いつになく」 can suggest a comparison with other calendar periods. The question is whether spending at the one-hour mark after bitcoin appeared in the record was unusually frequent, and whether that pattern persisted.  
  Proposed fix: <b>このパスに入っている理由：</b>次の問いを検証しています。ビットコインでは、記録に現れてから一時間後に使われる頻度が通常より高かったのでしょうか。その傾向は続いたのでしょうか。
- **F49** (critical, segment 64): 「コインの半数近く」 omits what the fraction is of: Bitcoin's coins, not an unspecified set of coins.  
  Proposed fix: ビットコインの全コインのうち半数近くで、手数料がコイン自体の金額を上回ることになります。
- **F50** (critical, segment 73): 「マイナー一人」 narrows the limitation to an individual person. The English does not rule out a single miner acting independently, whether that miner is a person or an organization.  
  Proposed fix: <b>示していないこと：</b>単独のマイナーがほかと協調せずに行動した可能性も、マイナーの一グループがほかと協調せずに行動した可能性も排除できません。また、意味があるとあらかじめ定めた大きさより小さい影響も、除外できません。

## Minimal-diff review, 2026-12-28

Segments [21, 24, 29, 32, 34, 35, 42, 49, 50, 51, 56, 57, 59, 61, 63, 64, 65, 66, 70, 73, 75, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The revised segments need to preserve the stated periods and comparison measures, distinguish observed results from possibilities, and restore the required citation format for the translated study title.

- **F51** (critical, segment 24): 「この期間」 replaces the explicit 2014–25 period with a reference that the Japanese title cannot resolve on its own. 「より多く使われた」 can mean a greater quantity was used rather than a higher frequency, and 「大きなコイン」 does not identify Bitcoin in the Japanese title.  
  Proposed fix: <a class="pt" href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [ビットコインでは、2014–25年に金額の大きいコインのほうが頻繁に使われましたが、最近はその差が縮まっています]
- **F52** (critical, segment 29): 「使われた分は減りました」 can be read as a decrease in the absolute amount of bitcoin moved. The finding is about the share of already-existing bitcoin that was moved.  
  Proposed fix: 一方、すでに存在していたビットコインのうち、使われたビットコインが占める割合は、以前の期間より低くなりました。
- **F53** (critical, segment 42): 「出現頻度の差」 leaves the direction of the comparison unstated. The English describes a smaller excess at round figures in the other currencies, not just a smaller gap in either direction.  
  Proposed fix: ユーロ、円、ポンド、人民元では、切りのよい額がそのすぐ前後の額より多く見られる度合いは、米ドルの場合よりはるかに小さかったです。
- **F54** (critical, segment 50): 「遅かった二週間には」 can read as a single two-week stretch. The finding compares two-week periods, each against the immediately preceding period.  
  Proposed fix: <b>このパスに入っている理由：</b>2016年から2024年までを二週間単位で比べると、ブロックの追加ペースが直前の期間より遅かった期間には、手数料率が高い傾向にありました。上昇率が最も大きかったのは、手数料率の低い層でした。
- **F55** (major, segment 57): 「届いてから」 can suggest receipt by a person, although the study measures movement in Bitcoin's record. 「いつになく」 can also suggest a historical comparison rather than an unusually high frequency at the one-hour mark.  
  Proposed fix: <b>このパスに入っている理由：</b>次の問いを検証しています。ビットコインが記録に現れてから一時間後に使われる（移動する）頻度は、見込まれる水準を上回っていたのでしょうか。その傾向は続いたのでしょうか。
- **F56** (major, segment 63): The link replaces the study's exact English title instead of retaining it and appending the Japanese title in square brackets. In the Japanese title, 「小さなコインが持つ価値」 obscures that the coins contain tiny amounts of bitcoin and that the comparison is with those amounts.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [ビットコインで新しい署名を使うと、ごく少額のコインでは手数料がコイン自体の金額を上回るのでしょうか]
- **F57** (critical, segment 64): 「コインの半数近く」 omits the denominator's scope: the English says nearly half of Bitcoin's coins, not nearly half of an unspecified set of coins.  
  Proposed fix: 手数料の単価を一つに固定したモデルで、新しい署名のうち最もデータ量が少ないものを使うと仮定すると、ビットコインのコインの半数近くで、手数料がコイン自体の金額を上回ることになります。該当するコインはすべてごく少額です。
- **F58** (major, segment 65): 「小さなコイン」 does not clearly identify a coin with a small bitcoin amount, and 「そのコインの持つ価値」 can suggest market value rather than the amount the coin contains.  
  Proposed fix: ビットコインで新しい署名を使うと、少額のコインをトランザクションに加える費用が、そのコイン自体の金額を上回るのでしょうか。
- **F59** (critical, segment 70): 「遅らせることができました」 can be read as saying that miners managed to slow block production. The English states that they had the ability to do so together and separately asks whether they did.  
  Proposed fix: <a class="pt" href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [ビットコインのマイナーが協調すれば、ブロックの生成を遅らせることは可能でした。実際に遅らせたのでしょうか]
- **F60** (critical, segment 73): 「マイナー一人」 narrows the limitation to an individual person. The English covers any single miner acting alone, including a mining operator that is not a person.  
  Proposed fix: 単独のマイナー、または一つのマイナー集団が、ほかと協調せずに行動した可能性は排除できません。
- **F61** (major, segment 75): 「ブロックの生成が遅かった」 can mean that producing an individual block took longer. The comparison is about the pace at which blocks arrived, and the finding is that fee rates were higher at the slower pace.  
  Proposed fix: <b>このパスに入っている理由：</b>ブロックが追加されるタイミングを利用者の視点から調べています。ブロックの追加ペースが遅かったときは、手数料率がより高い水準にありました。
- **F62** (critical, segment 85): 「毎週月曜日に……短いメールをお送りします」 gives the schedule but does not explicitly preserve the promise of one email each Monday.  
  Proposed fix: 毎週月曜日に、その週の新しいビットコイン研究をまとめた短いメールを1通お送りします。

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39, 63, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to distinguish repeated receipts from repeated numerical amounts and make clear that the study does not show how people or fees would respond if new signatures were used.

- **F63** (critical, segment 37): 「繰り返しの金額」 can be read as amounts with the same numerical value recurring. The study compares amounts sent repeatedly to the same address to see how often their dollar value or bitcoin amount stayed the same; it does not assume the amounts were identical.  
  Proposed fix: 同じビットコインアドレスに繰り返し送られた金額を比べると、2011–15年より2024–26年のほうが、価格が変動してもドルでの価値が保たれた割合は高く、ビットコインの量が保たれた割合は低いという結果でした。
- **F64** (major, segment 38): 「繰り返し現れるビットコインの金額」 suggests that the same figures recur, making the research question sound as if it assumes what it tests.  
  Proposed fix: <b>このパスに入っている理由：</b>次の問いを検証しています。ビットコインの価格が変動したとき、繰り返し送られた金額について、ドルでの価値とビットコインの量のどちらが保たれるのでしょうか。
- **F65** (critical, segment 70): 「人々がどう行動するか、手数料がどう変化するか」 can be read as referring to actual behavior or future changes in general. The English limits both to hypothetical responses; coin ownership is a separate limitation.  
  Proposed fix: <b>示していないこと：</b>仮に新しい署名が使われた場合に、人々がどう行動するか、手数料がそれに応じてどう変わるかは示していません。コインを誰が所有しているかも示していません。
