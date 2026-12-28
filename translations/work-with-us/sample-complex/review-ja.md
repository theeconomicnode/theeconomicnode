# Translation review: /ja/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cd8636481a701634f41c552a9988892f24f7ef69ce189a98c27e226ef55cebb4`; 25401 tokens in, 11641 out; about $0.08.

## Verdict

Only after the fixes below. The translation misstates the main cross-currency comparison and the placebo threshold comparison, obscures several count-based measures, and changes the scope or strength of some findings and limitations.

## Findings

- **F1** (major, segment 1): 「複雑な調査サンプル」 can read as a sample used in a complicated investigation, rather than an example of a report in the Complex investigation service tier.  
  Proposed fix: 「複雑な調査」の報告書サンプル：キリのよい金額
- **F2** (major, segment 5): The first use of 「チェーン」 is unglossed. The disclosure should make clear what was not analyzed anew.  
  Proposed fix: このサンプルのために、チェーン（ブロックチェーン）の新たな分析は依頼も実施もされていません。
- **F3** (major, segment 6): 「クライアントが依頼した問い」 can mean the client asked for a question to be supplied, rather than commissioning research to answer it.  
  Proposed fix: クライアントが調査を依頼した問い
- **F4** (major, segment 7): 「他の通貨のキリのよい値より、ドルのキリのよい値により近く並びますか」 is difficult to parse and does not clearly compare Bitcoin amounts after conversion into each currency.  
  Proposed fix: ビットコインの金額を換算すると、他の通貨よりもドルのほうが、キリのよい額に近い傾向が強いのでしょうか？
- **F5** (critical, segment 10): 「早い時期に」 leaves the immediate-publication trigger undefined. “Sooner” means before the six-month publication point just specified.  
  Proposed fix: 納品から六か月が経つ前にクライアントが結果を公に引用または使用した場合は、直ちに公表します。
- **F6** (critical, segment 14): 「キリのよいユーロ、円、ポンド、元の額よりもはるかに多く」 compares raw frequencies across currencies. The English compares how much more common round amounts were than nearby amounts in each currency.  
  Proposed fix: 2020年から2026年11月までの$10,000未満のビットコインの金額では、キリのよいドル額はその近くの金額より多く見られました。この差は、ユーロ、円、ポンド、元で、それぞれのキリのよい額を近くの金額と比べたときの差よりも、はるかに大きいものでした。
- **F7** (critical, segment 14): 「ゼロに近くなります」 states a change toward zero. The English describes the measured level in the $30,000-and-up band.  
  Proposed fix: $30,000以上では、超過分はゼロに近い値でした。
- **F8** (critical, segment 14): 「以前の研究を繰り返した」 says the earlier study itself was redone. The English says the result repeats the earlier finding on the same chain; it does not claim a new extraction or a full replication.  
  Proposed fix: $10,000未満で得られた結果は、同じブロックチェーンを対象とした当方の先行研究と同じです。したがって、これは整合性の確認であり、新しい証拠ではありません。
- **F9** (major, segment 18): 「ほとんど、あるいはまったく見つかりませんでした」 does not say what was measured as small or absent. 「読み取れる範囲」 sounds like a limit on legibility or data availability, not a restriction to currency-period results eligible for interpretation.  
  Proposed fix: 同じ指標で測ると、ユーロ、円、ポンド、元では、超過はほとんど、またはまったく見られませんでした。架空の為替レートとの比較で、解釈の対象となる通貨と期間の組み合わせのうち目立ったのは、2023年から2026年11月までのユーロだけで、その差もわずかでした。
- **F10** (critical, segment 18): 「ほとんどは」 can mean merely “most”; the finding is “almost all” of the estimated dollar excess.  
  Proposed fix: ドルの超過分のほぼすべては、$3,000未満の金額にあります。
- **F11** (major, segment 20): As standalone alt text, 「ドルの超過分」 can sound like a surplus of dollars, rather than a count above expectation near round dollar amounts. 「$10,000未満の合計」 can also be read as the sum of band estimates rather than the estimate for all amounts under $10,000.  
  Proposed fix: ビットコインの出力のうち、キリのよいドル額に近いものが周辺の金額から見込まれる件数をどれだけ上回ったかを、金額帯別に示します。期間は2020年から2026年11月までで、単位は集計対象の出力に対する割合（%）です。$3,000未満：2.81。$3,000〜$10,000：1.06。$10,000〜$30,000：1.18（合意した範囲外）。$30,000以上：0.04。$10,000未満全体の推定値は2.72、区間は2.57〜2.88です。
- **F12** (major, segment 27): The caption's 「ドルの超過分」 does not stand alone as a description of what was counted. 「合計」 suggests a sum of band estimates, and 「推定値のみを示しています」 does not make clear that only the individual bands lack intervals.  
  Proposed fix: ビットコインの出力のうち、キリのよいドル額に近いものが周辺の金額から見込まれる件数をどれだけ上回ったかを、金額帯別に、集計対象の出力に対する割合（%）で示します（ゼロはパターンなし）。色付きの帯は、$10,000未満全体の推定値の95%区間です。この報告書では個々の金額帯の区間を報告していないため、それらについては推定値だけを示しています。
- **F13** (critical, segment 27): 「超過分のほとんど」 can mean simply most of the excess, rather than almost all of it.  
  Proposed fix: 超過分のほぼすべては$3,000未満の金額にあります。
- **F14** (major, segment 31): 「ドルのキリのよい値により近く並ぶか」 sounds like amounts are arranged in a sequence. The question compares how closely Bitcoin amounts align with round values when converted into different currencies.  
  Proposed fix: <strong>問い。</strong>ビットコインの金額を換算すると、他の通貨よりもドルのほうが、キリのよい額に近い傾向が強いのでしょうか？
- **F15** (major, segment 32): The bracketed title omits “like $50.” In addition, 「プロトコル、コード、データとともに読み取った」 attaches those materials to the act of reading rather than identifying them as accompanying research materials.  
  Proposed fix: <strong>証拠。</strong>当方の公表済みの研究「Do Bitcoin amounts match round dollar figures, like $50?」 [ビットコインの金額は、$50のようなキリのよいドル額に一致しますか？]（2026年12月19日公表）が読み取った公開ブロックチェーンです。この研究の凍結したプロトコル、コード、データも根拠資料に含まれます。
- **F16** (critical, segment 34): 「出力から…数を引き、…出力で割った」 uses outputs themselves as arithmetic operands. The measure subtracts one count from another and divides by the total count of eligible outputs, not by their monetary value.  
  Proposed fix: <strong>指標。</strong>超過割合（パーセントポイント）：その日の終値で換算し、キリのよい金額（十のべき乗の1、2、2.5、5倍）の1%以内に入る出力の件数から、3%〜5%離れた帯に基づく予測件数を引き、その差を集計対象の全出力の件数で割ったものです。$10,000未満全体と、金額帯別の値を報告します。
- **F17** (major, segment 38): 「何を除き」 does not distinguish data set aside from data discarded. This distinction matters in a log that includes a discovery sample kept separate from the analysis.  
  Proposed fix: <strong>データ整理のログを確認しました</strong>（下記）。何を残し、何を別に取り分け、何に手を付けなかったかを確認しました。
- **F18** (major, segment 44): 「どの通貨に丸められますか」 reads as asking which currency is the target of a rounding operation, rather than which currency yields amounts close to round figures.  
  Proposed fix: 「Which currencies do Bitcoin amounts round to?」 [ビットコインの金額は、どの通貨で換算するとキリのよい額に近くなるのでしょうか？]
- **F19** (critical, segment 44): 「一回の分析の実行」 identifies a run but does not clearly retain “the single analysis run.” The record is saying there was only one such run.  
  Proposed fix: 分析を実行したのは一度だけで、その時刻は同日の04:41 UTCと記録されています。
- **F20** (critical, segment 45): 「5%でまとめて補正する」 can read as applying a 5% adjustment. The 5% refers to the significance level for the three tests corrected together by Holm's method.  
  Proposed fix: 三つの検証。いずれも片側検定とし、三つを一組としてHolm法で多重性を補正し、有意水準は5%とします：
- **F21** (major, segment 47): 「呼べるようになる前の0.1ポイントの下限」 sounds temporal. The floor is a minimum estimate required for classifying a secondary result as a signature.  
  Proposed fix: 比較用に通貨ごとに16通りの架空の為替レートを設け、副次的な結果を固有のパターンと判定するための下限を0.1パーセントポイントとすること。
- **F22** (critical, segment 66): 「出力と、0.001 BTCの倍数は、件数から除き」 lists outputs and numerical amounts as separate things that are removed from a count. The second exclusion is also a class of outputs, defined by their amounts.  
  Proposed fix: キリのよいドル額の5%以内に入る出力と、金額が0.001 BTCの倍数である出力を、件数の集計から除きます。背景の帯にも同じ除外を反映させます。ドルでは、対象となるすべての出力を使います。
- **F23** (major, segment 70): 「一人の所有者」 narrows a common owner to an individual person. 「バッチを分けていません」 can mean batches were not split up, rather than that batching was not separated out in the analysis.  
  Proposed fix: 送信者に戻るおつりと、同じ所有者のウォレット間の移動も数えています。研究では、取引所、決済サービス、バッチに関連する出力を分けて集計していません。
- **F24** (major, segment 74): 「フルノードと…ファイルがあるとき」 presents the node and files as things to have, without stating that the chain read must run on the full node using those files.  
  Proposed fix: チェーンの読み取りを再実行できるのは、ご自身で用意した価格とレートのファイルを使い、フルノード上で実行する場合に限られます。
- **F25** (critical, segment 86): 「ドルから、ほかの四つを引いたもの」 does not identify the quantities being subtracted. H2 subtracts the signed sum of the other four currencies' excesses from the dollar excess.  
  Proposed fix: H2：$10,000未満で、ドルの超過分から他の四通貨の超過分の符号付き合計を引いた差
- **F26** (critical, segment 89): 「$3,000未満のドルから、$30,000以上を引いたもの」 reads as subtracting dollar amounts or size ranges. H3 compares dollar excess estimates for two size bands.  
  Proposed fix: H3：$3,000未満のドルの超過分から、$30,000以上のドルの超過分を引いた差
- **F27** (critical, segment 93): 「ビットコインの金額全体の中での割合」 can be read as a share of total bitcoin value. The 97% refers to the count of estimated extra round-dollar amounts, not to the count of all Bitcoin amounts or to their value.  
  Proposed fix: 約97%とは、推定された超過件数のうち$3,000未満が占める割合であり、ビットコインの金額の全件数に対する割合ではありません。
- **F28** (critical, segment 93): 「ほとんど」 can weaken “almost all” to “most,” and 「ゼロに近くなります」 turns a measured near-zero level into a change toward zero.  
  Proposed fix: したがって、パターンのほぼすべては$3,000未満の金額に集中しており、$30,000以上での超過分はゼロに近い値でした。
- **F29** (critical, segment 102): 「同じ大きさ」 counts only equal placebo estimates. “As large” here means at least as large as the estimate for the actual currency.  
  Proposed fix: 実際の通貨の推定値以上だったプラセボの数
- **F30** (critical, segment 137): 「3個が同じ大きさ」 says three placebo estimates tied the yuan estimate. The test counts all placebo estimates that equaled or exceeded it.  
  Proposed fix: 元の区間は全体がゼロより上にありますが、16個のプラセボのうち3個の推定値が元の推定値以上だったため、「検出なし」と判定しています。
- **F31** (major, segment 138): 「よく使われるビットコインの金額」 suggests observed use by people. “Common bitcoin amounts” refers to frequently occurring amounts, without saying what they were used for.  
  Proposed fix: 0.01 BTCや0.05 BTCなど、よく見られるビットコインの金額がキリのよいドル額に当たったため、研究が印を付けた95日間では、$10,000未満のドルの超過分は3.94%でした。
- **F32** (critical, segment 139): In 「ビットコインの金額は、その両隣の金額よりも」, 「その」 can refer to the Bitcoin amounts rather than the round dollar figure. This is the quoted finding sentence, so the comparison must be unambiguous.  
  Proposed fix: 「$10,000未満では、2020年以降のビットコインの金額は、キリのよいドル額の近くにある別の額よりも、キリのよいドル額に当たることのほうが多く見られました。キリのよいユーロ、円、ポンド、元の額に当たることは、はるかに少ないものでした。」
- **F33** (critical, segment 148): 「何を基準に考えているか」 broadens a limitation about which currency people think in to what they think by reference to generally. 「何で値付け」 also leaves the pricing currency implicit.  
  Proposed fix: 誰かがどこに住んでいるか、どの通貨を基準に考えているか、商品にどの通貨で値段が付けられていたか。
- **F34** (critical, segment 150): 「何で決められていたか」 can mean how or why the amounts were set. The limitation is specifically that the evidence cannot identify the currency in which they were set.  
  Proposed fix: $30,000を超える金額が、どの通貨を基準に設定されていたか。この金額帯ではドルのパターンがほぼ見られませんが、それだけではどの通貨が基準だったかはわかりません。
- **F35** (critical, segment 154): 「役立ちます」 turns “would also help” into an unqualified statement that the proposed step helps.  
  Proposed fix: ここで扱った問いについては、より小規模な検証でも、理解を進める助けになるでしょう。
- **F36** (major, segment 158): 「偶然の水準」 does not clearly identify the expected baseline, and 「その規模」 can refer to the size of the amounts rather than the narrow neighborhood around a round figure where smoothness is assumed.  
  Proposed fix: 偶然だけで見込まれる水準は、それぞれのキリのよい額のすぐ近くにある金額から推定しています。この推定は、その狭い範囲で金額が滑らかに分布していることを前提にしています。そうでなければ、超過分の推定値はずれることになります。

## Could not verify

- Whether the Japanese title cited in segment 32 and the Japanese label for the Complex investigation service tier match the wording used on the other pages; those pages were not supplied.
- In segment 142, the English says there are five tables but names four table descriptions. The package was not supplied, so it is not possible to tell whether one description covers two tables. The translation retains the stated count.
