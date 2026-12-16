# Translation review: /ja/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `366c9dd9215cce8e281234d093c9233a1c7f3fec2698d083507c33b21ab1d9f7`; 9482 tokens in, 5051 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve what was measured, which limits have actually been demonstrated, and what information the blockchain does not record.

## Findings

- **F1** (critical, segment 5): 「最も確かめられていない」 can describe how poorly the phrase has been substantiated. The English instead says that it is among the phrases that are checked least often.  
  Proposed fix: 「オンチェーンデータが示している」は、ビットコインについての文章で最もよく使われる言い回しの一つであると同時に、その裏付けが確かめられることが最も少ない言い回しの一つでもあります。
- **F2** (major, segment 5): After 「分類します」, 「これを観測可能性の境界と呼んでいます」 can name the act of classifying rather than the four kinds of limit taken together.  
  Proposed fix: 研究を設計する前に、私たちはその問いを四種類の限界のいずれかに分類します。この四種類の限界をまとめて「観測可能性の境界」と呼んでいます。
- **F3** (major, segment 25): 「最後の例」 points to the single last example, whereas the English refers to the examples in the closing section.  
  Proposed fix: 四種類の限界は互いに排他的ではありません。末尾に挙げる例が示すように、一つの問いが同時に複数の限界に当たることがあります。
- **F4** (critical, segment 40): 「2025年の最も平穏な日」 and 「最も変動の大きい日」 can be read as one day each. The percentages refer to groups of days at opposite ends of the price-volatility range.  
  Proposed fix: 2025年のうち価格変動が最も小さい日を集めたグループでは、少額の出力のうちドル換算で切りのよい金額だったものの割合は5.5%でした（偶然の分を差し引いた値）。価格変動が最も大きい日を集めたグループでは、1.2%でした。
- **F5** (critical, segment 40): 「ビットコインで切りのよい金額の割合」 leaves it unclear whether the share is of outputs or of monetary value. The English is still referring to a share of outputs.  
  Proposed fix: 変動の大きい日には、ビットコイン建てで金額が切りのよい出力の割合も上がっていたからです。
- **F6** (critical, segment 43): 「データで示せる限界もあります」 says that some limits can be shown. The English says that some have actually been demonstrated with data, in contrast to those that are only suspected.  
  Proposed fix: データによって実際に示された限界もあります。
- **F7** (major, segment 47): 「チェーンには国がありません」 can sound like a statement about the network having no national affiliation. The point is that the blockchain records no country information.  
  Proposed fix: チェーンには国を示す情報が記録されていません。
- **F8** (major, segment 48): 「その前の競り合いには保存された mempool のデータが必要」 reads as if the bidding itself requires archived data. The data is needed to examine the earlier bidding after the fact.  
  Proposed fix: それに先立つ手数料の入札状況を後から調べるには、別途保存された mempool のデータが必要です（三つ目の種類）。

## Could not verify

Nothing listed.
