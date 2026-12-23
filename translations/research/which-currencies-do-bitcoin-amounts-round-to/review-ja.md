# Translation review: /ja/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4df3a4bd6e3face41695d4a445ab93739605c9949bdf887fa63af706a97b95db`; 28250 tokens in, 13344 out; about $0.19.

Segments reviewed this round: [1, 2, 4, 6, 7, 12, 15, 16, 17, 23, 26, 27, 33, 39, 46, 55, 56, 61, 66, 69, 76, 79, 83, 93, 95, 99, 102, 106, 118, 120, 122, 123, 126, 127, 130, 136, 138, 139, 145, 154, 155, 163, 173, 186, 193, 199, 297, 301, 311, 312, 315, 318, 329, 330, 333, 344, 349, 364, 365, 366, 368, 369, 370, 373, 395, 397] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Japanese should preserve the distinction between observed counts and inferred currency patterns, identify what the chart and test values actually measure, and state the limits on interpretation and on changing the recorded outcome.

## Findings

- **F1** (critical, segment 2): 「主に米ドルで見られました」 replaces the English inference that the round amounts point mostly to the US dollar with a statement about where a pattern was observed.  
  Proposed fix: 2020年から2026年までの約十億件のビットコインのトランザクションに見られた切りのいい金額は、主に米ドルを指し示す手がかりです。円、ポンド、人民元のパターンは検出されませんでした。
- **F2** (major, segment 7): 「ドルは、はっきり見つかりました」 sounds like dollars themselves were found. 「隣り合う金額」 does not identify the round figures as the reference for the nearby amounts.  
  Proposed fix: ドルのパターンははっきり見つかりました。10,000ドル未満の金額では、切りのいいドルの額に当てはまった件数が、そのすぐ前後の額から予想される件数より、100件あたり約2.7件多くありました。
- **F3** (major, segment 12): 「隣り合う金額よりも」 leaves the comparison unanchored: the English compares the frequency at round dollar figures with the frequency at the figures immediately beside them.  
  Proposed fix: <b>2020年以降の10,000ドル未満のビットコインの金額をドルで見ると、切りのいい額に当てはまる件数は、そのすぐ前後の額に当てはまる件数より多くなっています。ユーロ、円、ポンド、人民元で切りのいい額に当てはまる件数は、はるかに少数です。</b>
- **F4** (critical, segment 15): 「件数より多くなりました」 implies that the count became higher over time. The English reports a higher count at round figures than at nearby figures, not a rise over time.  
  Proposed fix: 2020年以降、ビットコインの金額をドルで見ると、50ドルのような切りのいい額に当てはまった件数は、そのすぐ前後の額に当てはまった件数より多かったです。
- **F5** (major, segment 23): 「基本的な問いは、手がかりから読み取るしかありません」 makes the question itself what must be inferred. The English means that the answer—which unit people count in—must be inferred.  
  Proposed fix: 人々がどの単位で数えているかは、どんなお金にも共通する基本的な問いです。その答えは、手がかりから読み取るしかありません。
- **F6** (critical, segment 39): 「架空の為替レート16個のうち3個」 omits that these are the yuan’s own 16 comparison rates, not a common set for all currencies.  
  Proposed fix: ユーロの0.19は、ユーロ用の架空の為替レートで得られた値と比べると、やや目立ちます。人民元の0.15は目立ちません。人民元用の架空の為替レート16個のうち3個で、この値以上が出ました。
- **F7** (critical, segment 46): 「ユーロについては解釈できない2020〜22年」 attaches the limitation only to 2020–22, leaving 0.22% itself looking interpretable. The English can also be read as withholding interpretation of the displayed result because it includes those years.  
  Proposed fix: Until the scope is confirmed, keep the two statements separate: 0.22%（2020–22年を含みます。ユーロについては解釈できません）
- **F8** (major, segment 69): 「上乗せ件数の割合」 can be read as the share of all excess counts contributed by a size band. The label refers to the excess in the share of amounts that land on round dollar figures.  
  Proposed fix: 切りのいいドルの額に当てはまった割合の上乗せ分
- **F9** (major, segment 76): 「ソフトウェアの設定」 narrows the first hypothesis to settings. The English first allows for software more generally, then gives default settings as an example.  
  Proposed fix: ドルの優位は、部分的には、人ではなくソフトウェアの動作を反映しているのかもしれません。
- **F10** (critical, segment 99): 「そのまま残します」 says the test will be retained but does not say it is fixed. The English distinguishes locking the original test from retaining its version when a later update changes the verdict.  
  Proposed fix: 2026年11月30日までのデータを対象とする検定は固定し、変更しません。
- **F11** (major, segment 102): 「前提とする研究」 presents the prior study as a premise or prerequisite. “Builds on” says that the present study extends its work.  
  Proposed fix: <b>もとになった研究：</b>
- **F12** (major, segment 106): 「大きなビットコインのコインのほうが多く使われます」 leaves “big” open to physical size and “more” open to a larger quantity being spent. The linked title compares how often coins in the two value groups are spent.  
  Proposed fix: [金額の大きいビットコインのコインは、小さいコインより使われる割合が高いものの、その差は縮まりました]
- **F13** (critical, segment 120): After 「0.1パーセントポイントの下限を設けました」, 「これを満たします。ほかのセルは満たしません」 reads as saying only the euro clears that numerical floor. The euro is the only cell that meets the overall rule; clearing the floor alone is not enough.  
  Proposed fix: 比較の判定条件を満たしたのは、2023–26年の10kドル未満の金額におけるユーロだけです（0.19ポイント、95%区間0.12〜0.27）。
- **F14** (critical, segment 127): 「この期間の結果はそのまま残します」 promises retention but drops the statement that the original result is fixed.  
  Proposed fix: <b>鮮度：</b>検定の対象は2026年11月30日までのデータで、この結果は固定し、変更しません。
- **F15** (critical, segment 139): 「偶然を推定します」 obscures that the estimate is the count expected by chance. 「その規模」 can refer to the size of the amounts rather than the local scale around each round figure, changing the method’s assumption.  
  Proposed fix: <b>偶然に見込まれる件数の推定方法。</b>この方法では、切りのいい数のすぐ前後にある金額から、偶然に見込まれる件数を推定します。これは、切りのいい数の周辺をその幅で見たときに、金額が滑らかに分布していることを前提にしています。そうでなければ、切りのいい金額の上乗せ件数の推定にずれが生じることになります。
- **F16** (critical, segment 145): 「その日の終値と為替レートで換算したもの」 makes the round reference figures sound like the numbers being converted. The recorded amounts are converted and then compared with round figures in the resulting currency.  
  Proposed fix: <b>切りのいい金額：</b>その日の終値と為替レートで換算した額を、換算先の通貨で見たときの、十のべき乗の1、2、2.5、5倍にあたる金額（…、1、2、2.5、5、10、20、…）。
- **F17** (major, segment 154): 「どの通貨で決められたかもしれないことの手がかり」 is grammatically tangled and obscures the inference: the clue concerns which currency some amounts may have been set in.  
  Proposed fix: これにより、誰が送ったかを知らなくても、一部の金額が設定された通貨を推測する手がかりが得られます。
- **F18** (critical, segment 155): In 「偶然だけでどれだけそこに入るか」, 「そこ」 most naturally points to the 3%–5% band just mentioned. That band estimates how many would land in the near band, not in the 3%–5% band itself.  
  Proposed fix: 切りのいい数から3%〜5%離れた金額の件数をもとに、偶然だけでその数の1%以内に入ると見込まれる件数を求めます。
- **F19** (critical, segment 163): 「金額帯の組み合わせごとに」 can be read as a separate calculation for each currency–individual-bin pair. The English refers to a currency and a selected set of bins.  
  Proposed fix: 一つの通貨と、対象に含める金額帯の集合について、検定対象の全日を通算すると：
- **F20** (major, segment 297): 「上限が下限値より上」 can be read as comparing the upper and lower ends of the same interval, a condition that would not identify the intended cells. The lower comparator is the fixed 0.1-point threshold.  
  Proposed fix: 「区間の上限が基準値を上回る」は、0.1ポイントの基準値と同じ大きさのパターンを排除できないセルを示します。
- **F21** (major, segment 312): In standalone alt text, 「切りのいいドルの線」 and 「切りのいいユーロの線」 do not clearly identify the series as Bitcoin amounts that were round in those currencies. The figures can be read as raw counts rather than excesses above the comparison.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額を年別に示すグラフです。ドルで切りのいい額に当てはまった件数は、どの年も予想をはっきり上回り、100件につき1.9〜3.2件多くありました。ユーロでの上乗せは100件につき0.4件未満で、2020〜2022年の値は信頼できません。
- **F22** (major, segment 315): In standalone alt text, 「切りのいいドルの線」 and 「切りのいいユーロの線」 do not clearly identify the series as Bitcoin amounts that were round in those currencies. The figures can be read as raw counts rather than excesses above the comparison.  
  Proposed fix: 2020年から2026年11月までの、10,000ドル未満のビットコインの金額を年別に示すグラフです。ドルで切りのいい額に当てはまった件数は、どの年も予想をはっきり上回り、100件につき1.9〜3.2件多くありました。ユーロでの上乗せは100件につき0.4件未満で、2020〜2022年の値は信頼できません。
- **F23** (critical, segment 330): 「影響から切り離しています」 claims that the influence of dollar rounding was isolated. The English describes separating the observations from dollar-round amounts, not establishing that all influence was removed.  
  Proposed fix: この研究では、2020年から2026年についてそうした検定を行い、ドル以外の通貨を調べる際には、ドルで切りのいい金額を除きました。
- **F24** (critical, segment 349): 「実際のレートの値以上」 explicitly compares exchange-rate levels. The table counts invented rates whose resulting estimate was at least as large as the estimate obtained with the real rate.  
  Proposed fix: 実際の為替レートで得た推定値以上の値が出た架空の為替レートの数
- **F25** (critical, segment 364): 「これらの後の年」 can mean years after the just-mentioned 2020–2026 period, rather than the later years within it.  
  Proposed fix: （ドルの数値は、2020年から2026年の全期間では2.7%、そのうち後半の2023年から2026年11月までは2.57%です。）
- **F26** (critical, segment 364): 「見分けられるパターンではありません」 turns what the study could not distinguish into an unqualified statement. 「わずかです」 can describe the euro estimate itself rather than how slightly it stands out from the comparisons.  
  Proposed fix: 人民元の0.15%は、今回の比較ではパターンとして見分けられませんでした（16個の架空の為替レートのうち3個で、この値以上の結果が出ました）。架空の為替レートで得られた値と比べて目立ったのはユーロの0.19%だけで、その差もわずかでした。
- **F27** (major, segment 369): 「ビットコイン自身の切りのいい単位に偏っていました」 sounds like a preference for particular units of denomination. The earlier finding was a tendency for large amounts to land on round numerical values when expressed in bitcoin.  
  Proposed fix: その研究では、大きな金額は、ビットコイン建てで切りのいい額に当てはまる傾向が見られました。
- **F28** (major, segment 370): 「ソフトウェアの設定」 narrows the hypothesis to settings, although the passage also discusses amounts generated by large services and affected by other software operations.  
  Proposed fix: ドルの優位は、部分的には、人ではなくソフトウェアの動作を反映しているのかもしれません。
- **F29** (major, segment 370): 「どの金額が現れるかは変わり得ます」 leaves the listed mechanisms without a working grammatical link to the change. 「どちらの方向」 also suggests two predefined directions, when the English leaves the direction unspecified.  
  Proposed fix: おつり、手数料の差し引き、バッチ、取引所の出金ルールによって、どの金額が現れるかは変わり得ますが、どう変わるかはデータからは分かりません。
- **F30** (major, segment 373): 「ユーロは架空のレートから目立ちますが、わずかです」 compares the euro itself with exchange rates and does not make clear that the small difference is between the measured result and results obtained using invented rates.  
  Proposed fix: 探索用の標本に含まれない99%のデータを、調べる前に規則を固定して分析したところ、2023〜2026年のユーロの推定値は、架空の為替レートで得られた値をわずかに上回りました。
- **F31** (critical, segment 395): 「どれも研究結果を変えられません」 can read as saying that the checks cannot alter the empirical findings. The English limits what the post-run checks can do to the formal research outcome.  
  Proposed fix: いずれの確認によっても、この研究の結果区分が変更されることはありません。

## Could not verify

- Segment 6: The antecedent of “those” was not supplied, so I could not verify whether 「そうした送金」 preserves it or introduces the idea of transfers.
- Segment 46: The table heading and neighboring cells were not supplied. The English is ambiguous about whether “not readable for the euro” applies only to 2020–22 or to the displayed 0.22% because it includes those years.
