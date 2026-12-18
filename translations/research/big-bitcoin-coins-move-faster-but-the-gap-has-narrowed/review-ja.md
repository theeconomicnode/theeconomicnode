# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2ae1e45ee9e911a14a9488cef8ebc3308372d308f23dd4d873bdd0fe20909c0d`; 39643 tokens in, 10568 out; about $0.09.

## Verdict

Only after the fixes below. The Japanese leaves the original prediction open to a reversed reading, blurs what some turnover ratios compare, and changes the wording of two audit-trail disclosures. The meaning of “outside review” in segment 242 needs to be resolved before publication.

## Findings

- **F1** (major, segment 5): 「どんな大きさの金額にもなります」 can read as saying a coin can change in value or size. The English says that the separate pieces in which bitcoin is held can be of any size.  
  Proposed fix: ビットコインは、「コイン」と呼ばれる個別のまとまりとして保有されます。コインの金額に決まった大きさはありません。
- **F2** (critical, segment 12): 「最も大きいコインにあるビットコインは最も小さいコインの約 54 倍の頻度」 compares bitcoin in the largest band with the smallest coins themselves. The fitted ratio compares the two bands’ turnover, measured relative to the amount held.  
  Proposed fix: 八つの金額帯すべてに一本の線を当てはめると、2014–19 年には、保有量に対して、最も大きいコインにあるビットコインは、最も小さいコインにあるビットコインの約 54 倍の頻度で使われていました。
- **F3** (major, segment 19): 「各大きさが、保有している量に対してどれだけ頻繁に使われるか」 makes the size itself sound like what is spent. This is the definition of the main measure: bitcoin spent relative to bitcoin held, calculated separately for each size band.  
  Proposed fix: 金額帯ごとに、保有量に対してビットコインがどれだけ頻繁に使われるかを測ります。
- **F4** (critical, segment 20): In 「この尺度では、そうではありません。それがデータを開く前に書き留めた私たちの予測でしたが、外れました」, 「それが」 can point to the immediately preceding rejection and make it sound as if the authors predicted that large coins would move more. The failed prediction was that large coins would move less.  
  Proposed fix: 現金になぞらえると、大口のコインほど動きが少ないと予想されます。私たちもデータを開く前にそう予測し、書き留めていました。しかし、この尺度では予測は外れました。コインが大きいほど、頻繁に使われていたのです。
- **F5** (critical, segment 53): 「最も小さいコインの約 54 倍の頻度」 leaves the comparison as one with the smallest coins themselves rather than with the turnover of bitcoin held in them. The same fitted turnover statistic also underlies the 38 and 6.5 figures that follow.  
  Proposed fix: 八つの金額帯すべてを使って測ると、2014–19 年には、保有量に対して、最も大きいコインにあるビットコインは、最も小さいコインにあるビットコインの約 54 倍の頻度で使われていました。
- **F6** (critical, segment 141): 「ここではどれも検定していません」 says only that none of these mechanisms underwent a formal statistical test. The English limitation is broader: none of the proposed mechanisms was tested here.  
  Proposed fix: これらのうち、使用額を変えるもの、保有量を変えるもの、その両方を変えるものがありますが、ここではどれも検証していません。
- **F7** (critical, segment 144): 「2019 年のユーロ紙幣の価値の約 80%」 can be read as referring to 2019-issued notes or to their purchasing power. The percentage refers to the total value of euro banknotes in 2019. The Japanese also puts the background statement about large notes inside what the ECB is said to have estimated.  
  Proposed fix: <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">欧州中央銀行</a>は、2019 年にはユーロ紙幣の総額の約 80% がユーロ圏内の支払いに使われていなかったと推計しました。高額紙幣は貯蓄として広く保有されていました。
- **F8** (critical, segment 161): 「いいえ、重要でした」 adds an affirmative assessment that the English does not state. Also, 「そのグループが使われる頻度」 can make the 47% sound like a reduction in how often the individual coins were used. The limit is on the band's turnover, distinct from its share of bitcoin spent.  
  Proposed fix: いいえ。2020–22 年に 100 BTC 以上のコインから使われたビットコインの総額のうち、半分を超える割合を占めていました。ただし、それらのコインを除いた場合、その帯の回転の低下幅は最大 47% で、事前に定めた半分という基準には届きません。したがって、活発だった時期がそれらのコインに依存していたとは、データからは言えません。
- **F9** (critical, segment 168): In the translated title, 「ほうがよく動き」 supplies a comparison with larger coins that the English title does not name, while 「全体はあまり動かない」 turns the comparative “overall moves less” into an absolute claim of low activity.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less [ビットコインでは小口のコインがより頻繁に動き、全体では動きが減っています]</a>
- **F10** (critical, segment 234): 「ストックの保守的な境界値でも…回転が ≥ 50% 下がる」 reads as a finding that turnover fell by at least 50%. This cell gives the condition for supporting H3, not the observed result.  
  Proposed fix: H3 最大級のコインへの感度：作成時の金額が 10,000 BTC 以上だったコインを除いたとき、ストックの保守的な境界値で 2020–22 年の b8 の回転の低下幅が ≥ 50% なら支持。もう一方の境界値でも低下幅が &lt; 50% なら不支持。
- **F11** (major, segment 242): 「外部レビュー」 commits to reading “outside review” as an external review. The English can also mean that the post-run check was done outside the review process, which would make this a different disclosure.  
  Proposed fix: If the check was separate from the review, use <b>実行後の上下限のチェック（レビューとは別に実施）：</b>. If “outside review” names an external review, retain <b>実行後の上下限のチェック（外部レビュー）：</b>.
- **F12** (major, segment 248): 「年ごとの比の単純平均とは一致しない」 says the values do not coincide. The English defines a different calculation; it does not claim that the two calculations must give different numbers in every band.  
  Proposed fix: （平均値どうしの比であり、下の表にある年ごとの比を単純平均したものではありません。b8 は 44.70 対 44.57、b1 は 1.14 対 1.03）
- **F13** (major, segment 298): 「各大きさのストックに対するコインの大きさ別の回転」 can read as dividing turnover by stock again. The stock is the denominator used to calculate turnover, not a second normalization.  
  Proposed fix: 私たちが調べた研究の中には、ビットコインの歴史全体にわたり、コインの金額帯ごとに、使用額をその帯のストックに対して測った回転の計測例は見当たりませんでした。
- **F14** (major, segment 314): 「タイムスタンプは後日」 says the timestamp was to come on a later calendar day. “To follow” specifies sequence but not a different day.  
  Proposed fix: 期間の検定 P009c を実行前にコミットで凍結（ビットコイン上でのタイムスタンプ付与はその後）。一回実行。

## Could not verify

- Whether “outside review” in segment 242 denotes an external review or a check performed separately from review.
- The rendered charts and tables, and the contents of linked files, publications and archives, were not supplied; only the provided text, attributes and link targets could be compared.
