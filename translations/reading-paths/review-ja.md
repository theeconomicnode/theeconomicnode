# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ac99de63c4955469be978bf747b9a9bea8750f60eeaf75ae195ed0431c528fa1`; 9900 tokens in, 6790 out; about $0.04.

## Verdict

Only after the fixes below. Several passages change what the studies measured or what the blockchain can show. In particular, the translation blurs the distinction between round amounts visible on-chain and how people choose or calculate those amounts.

## Findings

- **F1** (major, segment 6): 「証明された手順の連なり」 reads as a series of validated procedures. The English says the reading order is not a chain of established results that build on one another.  
  Proposed fix: 実証されたことを一つずつ積み上げていく順序ではありません。
- **F2** (major, segment 13): 「金額を考えるとき」 recasts the question about which unit people count in as a question specifically about how they think.  
  Proposed fix: <a href="#dollars">人々はビットコインとドルのどちらを金額の単位として使っているのか？</a>
- **F3** (critical, segment 18): 「使われる頻度が下がっており」 specifies a drop in spending frequency for bitcoin overall. The English says that bitcoin overall is spent less, without specifying a count or frequency of spending events in this clause.  
  Proposed fix: 少額のコインは、過去の同じ年齢のコインよりも頻繁に使われています。一方、ビットコイン全体では以前ほど使われておらず、その減少が、単にコインが古くなったことだけでどこまで説明できるかは、まだ分かっていません。
- **F4** (critical, segment 22): 「2014–19年以降」 can be read as saying the gap narrowed after 2019. The English uses the 2014–19 period as the reference for how much the gap has narrowed.  
  Proposed fix: その差は、2014–19年の水準から大きく縮まりました。
- **F5** (critical, segment 26): 「ビットコインの主な切りのよい単位に当てはまるもの」 can mean amounts that match the units themselves, rather than amounts that are round when expressed in those units. The finding compares roundness under two denominations.  
  Proposed fix: 現在、ビットコインのネットワークに記録された少額の金額では、ビットコインの主な切りのよい単位で表した場合よりも、ドルに換算した場合のほうが、切りのよい値になる割合が高いです。主な理由は、ビットコインで切りのよい金額が以前よりはるかにまれになったことです。
- **F6** (major, segment 29): 「金額を考えるとき」 recasts the question about which unit people count in as a question specifically about how they think. The next segment presents thinking in dollars as a possibility, not as the question's definition.  
  Proposed fix: 人々はビットコインとドルのどちらを金額の単位として使っているのか？
- **F7** (critical, segment 30): 「金額がどう丸められているか」 can imply that the blockchain reveals the procedure by which amounts were rounded. In context, the observation is which recorded amounts are round, not how anyone arrived at them.  
  Proposed fix: チェーンから分かるのは、記録された金額がドルやビットコインで見たときに切りのよい値になっているかどうかです。
- **F8** (critical, segment 32): 「ビットコインの主な切りのよい単位に当てはまるもの」 can mean amounts that match the units themselves, rather than amounts that are round when expressed in those units. The finding compares roundness under two denominations.  
  Proposed fix: 現在、ビットコインのネットワークに記録された少額の金額では、ビットコインの主な切りのよい単位で表した場合よりも、ドルに換算した場合のほうが、切りのよい値になる割合が高いです。主な理由は、ビットコインで切りのよい金額が以前よりはるかにまれになったことです。
- **F9** (major, segment 41): 「これらの合計」 reads as the sum of the preceding figures, rather than the aggregate results in which one pool's actions might not be detectable.  
  Proposed fix: また、一つのプールがそうしても、その影響が集計結果に表れるとは限りません。
- **F10** (critical, segment 43): 「使われる頻度が下がっており」 specifies a drop in spending frequency for bitcoin overall. The English says that bitcoin overall is spent less, without specifying a count or frequency of spending events in this clause.  
  Proposed fix: 少額のコインは、過去の同じ年齢のコインよりも頻繁に使われています。一方、ビットコイン全体では以前ほど使われておらず、その減少が、単にコインが古くなったことだけでどこまで説明できるかは、まだ分かっていません。
- **F11** (critical, segment 50): 「記録された時刻のずれ」 describes a generic discrepancy in recorded times. The English describes how little the recorded times were shifted in a test for manipulation, without finding signs that miners acted together.  
  Proposed fix: 記録された時刻をずらす動きもごくわずかでした。
- **F12** (major, segment 56): 「これらの合計」 reads as the sum of the preceding figures, rather than the aggregate results in which one pool's actions might not be detectable.  
  Proposed fix: また、一つのプールがそうしても、その影響が集計結果に表れるとは限りません。

## Could not verify

- The supplied excerpts do not specify whether “the cheapest transactions” in segments 39, 40 and 54 are ranked by total fee or by fee rate.
