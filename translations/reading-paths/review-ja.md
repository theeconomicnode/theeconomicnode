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
