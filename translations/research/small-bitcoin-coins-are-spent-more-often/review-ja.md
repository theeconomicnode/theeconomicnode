# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9becbf29351f33e043b974e80b9f3f9fd4f97a49a07736b013363aaff3fab9cb`; 42322 tokens in, 10584 out; about $0.10.

## Verdict

Only after the fixes below and clarification of the comparison in segment 100. The Japanese needs to distinguish the amount of BTC moved from the number of outputs spent, and to preserve the study’s limits on what coin age can tell us.

## Findings

- **F1** (major, segment 5): 「ビットコインの手が替わる回数」makes it sound as though bitcoin itself has hands. The opening refers to reports that bitcoin changes owners less often, before distinguishing that claim from what the blockchain measures.  
  Proposed fix: ビットコインの持ち主が替わる頻度はますます下がっている、という話を読んだことがあるかもしれません。
- **F2** (major, segment 8): 「使われています。一方」splits the lead into two sentences, contrary to the one-sentence label in segment 7 and the format documented in segment 297.  
  Proposed fix: <b>ビットコインの小口コインは以前の同じ年齢のコインより頻繁に使われていますが、ビットコイン全体では使われる割合が下がっており、その低下のどこまでがコインが古くなったことだけで説明できるかは、まだ分かっていません。</b>
- **F3** (major, segment 17): 「コインが使われる頻度が下がった」narrows “less spending” to the frequency with which coins are spent. The heading also introduces the slowdown measured by the amount of BTC moved.  
  Proposed fix: ビットコインの使用が減ったのでしょうか。それとも、コインが古くなったためでしょうか？
- **F4** (critical, segment 19): 「年ごとに同じ年齢のコインどうしを比べます」can mean a separate comparison within each year. The method compares same-age coins across different years.  
  Proposed fix: この二つを見分けるために、人口研究の標準的な方法（<a href="https://doi.org/10.1080/01621459.1955.10501299">Kitagawa, 1955</a>）を使い、異なる年の同じ年齢のコインどうしを比較します。
- **F5** (major, segment 19): The first technical definition, 「未使用トランザクション出力」, omits the glossary’s required first-use form 「出力（アウトプット）」.  
  Proposed fix: （技術的には、コインは「未使用トランザクション出力（アウトプット）」です。）
- **F6** (major, segment 26): 「件数ベースの年間支出頻度の残差」does not identify what is counted. The chart shows extra spends per coin per year, not transactions or payments per year.  
  Proposed fix: コインの金額帯別に、コイン一枚当たりの年間使用回数の残差を示す折れ線グラフ（2014 年から 2026 年）
- **F7** (major, segment 31): The repeated alt text 「件数ベースの年間支出頻度の残差」again leaves the per-coin denominator unclear.  
  Proposed fix: コインの金額帯別に、コイン一枚当たりの年間使用回数の残差を示す折れ線グラフ（2014 年から 2026 年）
- **F8** (major, segment 61): 「変わったのはコインの年齢だけ」can suggest following the same individual coins as they age. The first comparison changes the stock’s age mix while holding age-specific spending rates fixed. In the second comparison, 「以前より使われなくなった」can suggest coins ceased to be spent rather than being spent less often.  
  Proposed fix: Replace 「変わったのはコインの年齢だけだった」 with 「変わったのはストックの年齢構成だけだった」 and 「同じ年齢のコインが以前より使われなくなったかどうか」 with 「同じ年齢のコインが以前より使われる頻度が下がったかどうか」.
- **F9** (major, segment 64): 「実際の価値流通速度」does not tell a reader relying on the alt text that this is the study’s BTC-amount-based spending rate. 「流通速度」is also used for the different, broader measure discussed in segment 18.  
  Proposed fix: Replace 「既存のコインの実際の価値流通速度」 with 「既存のコインの金額ベース（BTC 建て）の支出速度の実測値」.
- **F10** (major, segment 69): The repeated alt text 「実際の価値流通速度」again obscures the distinction between the study’s BTC-amount-based rate and the broader velocity measure.  
  Proposed fix: Replace 「既存のコインの実際の価値流通速度」 with 「既存のコインの金額ベース（BTC 建て）の支出速度の実測値」.
- **F11** (major, segment 96): 「最初の六か月をまとめると」can be read as pooling six months of observations. The sensitivity check instead puts coins less than six months old into one age group.  
  Proposed fix: 作成から六か月未満のコインを一つのグループにまとめると 47% から 51%、作成から一年未満のコインをすべて一つのグループにまとめると 37% から 43% です。
- **F12** (critical, segment 100): 「期初合計はそれまでに発行されたビットコインの総量を上回っていました」makes the comparison apply to the entire starting total. In this English sentence, “more than all the bitcoin ever created” can attach to the immediately preceding 352,633 BTC, while segments 178, 228 and 289 explicitly compare the entire stock with issuance. The referent changes the numerical claim.  
  Proposed fix: Confirm the referent before publication. If the English compares the 352,633 BTC itself with issuance, replace the disputed clause with 「この 352,633 BTC は、これまでに作られたビットコインの総量を上回る額でした」. If it compares the entire starting total, retain the current Japanese wording.
- **F13** (major, segment 105): 「年間に使われた価値を保有価値で割った値」can be read as a ratio of market valuations. The numerator and denominator are amounts of bitcoin, not fiat valuations.  
  Proposed fix: Replace 「年間に使われた価値を保有価値で割った値」 with 「一年当たりに使われたビットコインの量を、対象のコインに含まれるビットコインの総量で割った値」.
- **F14** (major, segment 113): The repeated alt text 「年間に使われた価値を保有価値で割った値」again leaves it unclear that both quantities are measured in BTC.  
  Proposed fix: Replace 「年間に使われた価値を保有価値で割った値」 with 「一年当たりに使われたビットコインの量を、対象のコインに含まれるビットコインの総量で割った値」.
- **F15** (critical, segment 125): 「誰がどれだけ保有していたか」naturally reads as who held bitcoin and how much they held. The English limitation is specifically that the chain does not show how long anyone held bitcoin.  
  Proposed fix: Replace 「チェーンからは誰がどれだけ保有していたかは分かりません」 with 「ブロックチェーンからは、誰かがビットコインをどのくらいの期間保有していたかは分かりません」.
- **F16** (major, segment 140): 「作成後もっと月日がたった時期」only says “a later time.” It drops the contrast between the first few weeks and the later months of the coin’s first year.  
  Proposed fix: コインが作られてから最初の一年のうち、使用の中心は最初の数週間から、その後の月へと移ったのでしょうか？
- **F17** (critical, segment 143): 「大半だとは確定していません」can imply that only an overwhelming share remains unproven. The English says the evidence does not establish that aging accounts for most of the slowdown, even in the ordinary sense of more than half.  
  Proposed fix: すでに存在するビットコインについては、コインが古くなったことが鈍化の一部を説明しますが、過半を占めるとまでは確定していません。
- **F18** (major, segment 178): The two formulas use 「今四半期」, which can mean the current calendar quarter. Both formulas use the quarter being evaluated, for every quarter in the series. The H3 label 「件数ベース」also leaves the thing counted unspecified.  
  Proposed fix: Use 「M（当該四半期の年齢構成 × H）」 and 「F（基準期間の年齢構成 × 当該四半期のハザード）」. Replace 「件数ベースの支出速度の残差」 with 「出力数ベースの支出速度の残差」.
- **F19** (major, segment 180): 「件数の結果」and 「価値の結果」do not clearly identify the two weighting bases in the formal outcome label. The former counts outputs; the latter measures amounts of BTC.  
  Proposed fix: Replace 「混合：件数の結果は」 with 「結果は一様ではありません。出力数ベースの結果は」, 「価値の結果は二つとも未解決」 with 「BTC の金額ベースの結果は二つとも未解決」, and 「価値流通速度」 with 「金額ベースの支出速度」.
- **F20** (major, segment 189): 「出力は…年 +0.18 回多く使われました」can be read as individual outputs being spent repeatedly. The difference is in the annual spending rate per output across the two same-age groups.  
  Proposed fix: 2023–25 年、0.01 BTC 未満の出力の年間使用回数は、一つ当たりで見ると、2013–16 年の同じ年齢の出力より +0.18 回多くなりました（+0.10 から +0.28）。
- **F21** (major, segment 204): 「件数ベースの支出速度の残差」does not specify that H3(a) counts outputs, rather than transactions or payments.  
  Proposed fix: H3：(a) 2023–25 年の出力数ベースの支出速度の残差 ≥ 0.05。
- **F22** (major, segment 254): 「区間レベルの表」can be read as tables by time period, including the quarter-level tables that the sentence says are public. The withheld tables are the finer tables by creation-block bin.  
  Proposed fix: 作成ブロック区間ごとの表は、一部のセルが一つの出力だけを表すため公開していません

## Could not verify

- The intended comparison in segment 100: the 352,633 BTC itself versus the entire starting stock. The English admits both attachments, and the surrounding technical passages explicitly use the latter.
- The intended direction in segment 193 from that English sentence alone. Its “instead of” construction can imply the reverse of the correction documented in segments 99 and 274. The Japanese follows the documented direction.
- Which page version and terminal-block date should be shown. Segment 3 says version 2.2, while segments 225 and 305 say 2.3; segment 181 gives December 9, while segments 215 and 289 give December 11. The Japanese follows the English in each segment.
- The linked files, charts, review records and archives were not provided for inspection; their contents could not be checked against the supplied labels and descriptions.
