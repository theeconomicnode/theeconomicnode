# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c4d4d3cb8ce68a959082fe4ee3dc7880c830a93bd5160490bcef2ac60d45754e`; 39561 tokens in, 10518 out; about $0.09.

## Verdict

Only after the fixes below. The translation is not ready to publish as a labelled translation: several passages obscure which data were held out, and two passages make a statistical adjustment sound like a change to how transactions were built.

## Findings

- **F1** (major, segment 1): The standalone title 「金額の大きいコインのほうが」 drops “bitcoin,” leaving the subject unspecified.  
  Proposed fix: ビットコインでは、金額の大きいコインのほうが回転が速いが、その差は縮まった
- **F2** (major, segment 5): 「その金額は大小さまざまです」 says only that amounts vary, not that coins can be of any size. 「小口のお釣りだけ」 adds “only” and can be read as referring specifically to change outputs rather than small coins circulating. Both changes affect the opening comparison.  
  Proposed fix: ビットコインは、「コイン」と呼ばれる一つひとつのまとまりとして保有され、コインの金額に決まった大きさはありません。特に金額の大きいコインは動かず、小銭にあたる少額のコインは出回ると思うかもしれません。
- **F3** (major, segment 18): 「コインは一つずつトランザクションによって作られ」 suggests that transactions create coins one at a time. The English says that each coin is created by a transaction, not that each transaction creates only one.  
  Proposed fix: どのコインもトランザクションで作られ、後のトランザクションで丸ごと使われます。
- **F4** (major, segment 141): The construction 「ウォレットのコイン選択とお釣りの既定設定、…価格変動により、…どの帯に入るかが変わる」 makes all the listed mechanisms sound like causes of amounts shifting between bands. In the English, only the price-move hypothesis is described that way; the others are separate possible explanations for the narrowing.  
  Proposed fix: ほかにも、ウォレットでのコイン選択やお釣りの扱いに関する既定設定、まとめて送る処理（バッチ処理）、コインの統合（多数の小口コインを一つにまとめること）、あるいは固定されたビットコイン建ての帯のどこに金額が入るかを変える価格変動が、差の縮小につながった可能性があります。
- **F5** (major, segment 157): 「2014–19 年はそれ以前の記録」 leaves 「それ以前」 without a clear referent and can be read as referring to records from before 2014–19. The English identifies 2014–19 itself as the earlier period, before the 2020–22 peak.  
  Proposed fix: 2014–19 年はピーク前の記録、2020–22 年は最も大きいコインのピーク、2023–25 年はその後の期間です。
- **F6** (major, segment 168): 「背景となる研究」 makes the linked study sound like background for this one, reversing “Gives context to.” The bracketed title also turns the comparisons “move more” and “moves less” into the noncomparative 「よく動き」 and 「動きが少ない」.  
  Proposed fix: <b>この研究を背景として読める関連研究：</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less [ビットコインの小口コインの動きは増え、ビットコイン全体の動きは減った]</a>。
- **F7** (major, segment 172): 「結果を見る前に検定を固定する理由。」 replaces the cited methods page’s English title. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results. [結果を見る前に検定を固定する理由]</a>
- **F8** (critical, segment 183): 「2026 年の12月8日までは取っておいた」 can mean that the data were held out until December 8. The date instead specifies which 2026 data were held out.  
  Proposed fix: P009c（時期：2014–19、2020–22、2023–25。2026 年は12月8日までのデータを検定まで別に取っておいた）：
- **F9** (critical, segment 186): 「2026 年の12月8日までは取っておいた」 again makes December 8 sound like the date on which the holdout ended, rather than the cutoff for the held-out data.  
  Proposed fix: 検定は 2014–2025 年の 1,000 sats 以上の帯を対象とし、2026 年は12月8日までのデータを検定まで別に取っておいた
- **F10** (critical, segment 189): 「2026 年のすべての数字は見ていませんでした」 can mean “we had not seen all the 2026 figures,” allowing that some had been seen. The English says that none had been seen.  
  Proposed fix: 帯ごとの年間回転（2014–2025 年）は P009c より前に見ていましたが、10,000 BTC 以上のコインを除いた回転は見ておらず、2026 年の数字も一つも見ていませんでした。
- **F11** (critical, segment 296): 「組み立て方を調整しても」 reads as if the researchers changed how transactions were built. The result is that the gradient remains after accounting for differences in transaction construction.  
  Proposed fix: <b>トランザクションの組み立て方の違いを考慮しても勾配は残る</b>
- **F12** (critical, segment 309): The audit trail repeats 「組み立て方を調整しても」, implying that transaction construction itself was changed rather than accounted for in the analysis.  
  Proposed fix: 完了（2026年12月12日、19:08 UTC）：トランザクションの組み立て方の違いを考慮しても勾配は残る

## Could not verify

- The rendered charts and table cells not included in the segments, including which 2026 values, if any, appear in the chart described in segments 81 and 86 and discussed in segment 242.
