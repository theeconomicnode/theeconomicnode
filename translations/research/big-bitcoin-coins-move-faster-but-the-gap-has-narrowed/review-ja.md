# Translation review: /ja/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e9bd7d6bec92cee11e8c94cc5934cef4a77e813dece2100c7699b404b63c920b`; 40949 tokens in, 8574 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to clarify what several results refer to, distinguish the 2026 test criterion from a descriptive comparison, and preserve the audit trail’s distinction between a planned timestamp and a completed one.

## Findings

- **F1** (major, segment 78): 「使われたものは平均 0.7 日」 leaves both the coin group and the period implicit after a sentence that mentions two groups and two periods. The 0.7-day mean is for coins of 10,000 BTC or more spent in 2020–22.  
  Proposed fix: 2020–22 年に使われた 10,000 BTC 以上のコインは、作られてから使われるまで平均 0.7 日でした。これはコイン単位の単純平均なので、1 日以内に使われたコインがいくつあったかはわかりません。
- **F2** (critical, segment 138): 「短時間で使われるコイン」 can mean coins whose use takes little time. The limitation concerns coins spent soon after creation: they contribute to spending without appearing in end-of-day holdings.  
  Proposed fix: <b>逆方向に働く二つの作用。</b>同じ日に作られて使われたコインは、使われた金額には含まれますが、日末の保有量には一度も含まれません。そのため、作られてすぐに使われるコインの回転率は高くなります。失われたコインや長く動いていないコインは保有量に残るため、回転率を押し下げます。
- **F3** (major, segment 140): 「保有されたままの中くらいの大きさのコインに、より多くのビットコインがたまった」 suggests that bitcoin accumulated inside existing coins. The hypothesis is that more bitcoin came to be held in the form of middle-sized coins, not that individual coins grew.  
  Proposed fix: あるいは、誰も支出の頻度を変えていないのに、中間の大きさのコインとして保有されるビットコインの量が増えたのかもしれません。
- **F4** (major, segment 168): 「小口のコインがより多く動き、全体ではより動きが少ない」 can be read as a comparison of how much bitcoin moves, rather than how often it moves.  
  Proposed fix: <b>この研究が背景を示す研究：</b><a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less [ビットコインの小口コインは動く頻度が上がり、ビットコイン全体では動く頻度が下がる]</a>。
- **F5** (critical, segment 183): 「2020–22 年の 74.4、2023–25 年の 16.8 と比べて、支持」 reads as though both comparisons determine the H4 verdict. The 2023–25 value is descriptive context; the criterion uses the 2020–22 level.  
  Proposed fix: H4：2026 年の b8 の回転は 18.0（2020–22 年は 74.4、2023–25 年は 16.8）。判定は支持（記述的）。
- **F6** (major, segment 185): 「検定まで取っておいたデータを使ったのは H4（2026 年）だけです：P09…」 makes the three-protocol list read as an elaboration of the held-out-data statement. The list summarizes all three tests; only H4 used held-out data.  
  Proposed fix: 検定まで取っておいたデータを使ったのは H4（2026 年）だけです。三つの検定の概要は次のとおりです。P09（紙幣の予測は不支持、符号は逆）、P009b（トランザクションの組み立て方の違いを考慮しても勾配は残る）、P009c（時期：H1、H2、H4 は支持、H3 は不支持）。
- **F7** (major, segment 195): 「順序が厳密に単調増加」 does not identify what increased or along which ordering. The observation is that turnover rose at every step from the smallest to the largest band in only the three named years.  
  Proposed fix: 帯を金額の小さい順に並べたとき、回転が隣り合う帯の間で毎回上がっていたのは、2016 年、2017 年、2019 年だけです（探索的）。
- **F8** (critical, segment 198): 「大部分は説明しない」 can mean that construction does not explain the overwhelming bulk, leaving open that it explains more than half. “Part but not most” rules out a majority.  
  Proposed fix: トランザクションの組み立て方は検定しました（P009b）。組み立て方は年齢差の一部を説明しますが、半分を超える部分までは説明しません。保有者は特定できません。
- **F9** (critical, segment 314): 「タイムスタンプ付与はその後」 can be read as saying the timestamp was subsequently applied. “Bitcoin timestamp to follow” records it as pending, not completed.  
  Proposed fix: 期間の検定 P009c を実行前にコミットで凍結しました（ビットコイン上でのタイムスタンプ付与は後日予定）。実行は 1 回です。
- **F10** (major, segment 369): 「審査」 suggests a formal adjudication rather than the review described elsewhere. 「受け入れられた審査への回答」 also leaves it unclear whether the review or the response was accepted.  
  Proposed fix: 最大級のコインのチャートの文章による説明（スクリーンリーダーとチャートのページで使われます）から、10,000 BTC 以上のコインの 2026 年の割合（22%）と年齢（11 日）を外しました。レビューへの回答では、これらの値は削除済みだとしていました。チャート画像からはすでに外れていましたが、説明には残っていました。<span class="muted">理由：2026 年のコホートの打ち切り日に関して、採用されたレビュー回答にチャートの説明を合わせるため（サイトの外部監査、2026年12月18日）。</span>

## Could not verify

- Any Japanese text embedded in the chart images that was not included in the supplied segments.
