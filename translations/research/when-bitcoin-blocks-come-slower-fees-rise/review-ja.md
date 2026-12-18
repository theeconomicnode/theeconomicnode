# Translation review: /ja/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `56b59c9670b2d381cadd97b9caedfdef38c50eded2f7ee3f60eee0216247ea32`; 30803 tokens in, 10172 out; about $0.08.

## Verdict

Only after the fixes below. The main numerical results and the unresolved conclusions are preserved, but the translation needs to clarify which changes the independence caveat applies to, how the study defines its measures and applies its decision rules, and which version will be retained.

## Findings

- **F1** (critical, segment 20): In 「それがブロックスペースへの需要に影響するあらゆるものから独立している保証はありません」, 「それ」 can point to the immediately preceding variation in block-space supply. The English applies this limitation specifically to changes in mining power.  
  Proposed fix: こうしたマイニング能力の変化は、ブロックスペースの供給に有用な変動をもたらします。ただし、こうした変化が、ブロックスペースへの需要に影響するあらゆる要因から独立している保証はありません。
- **F2** (major, segment 51): 「実際に行ったどの検定でも」 suggests several distinct tests. The English says the gap held across different ways of running the same test.  
  Proposed fix: 検定の実施方法を変えても、安い側と高い側の差は保たれました。
- **F3** (major, segment 68): 「同じ一人のマイナー」 makes the assumed miner a single person. The English specifies one miner for counting purposes, not one identified or assumed human being.  
  Proposed fix: ラベルのない各ブロックを別々のマイナーに割り当てる方法と、それらすべてを単一のマイナーに割り当てる方法です。
- **F4** (major, segment 83): 「二つの測り方が一致する」 makes the agreement sound like a requirement for the methods themselves to match. The rule requires the results from the two measures to support the same conclusion.  
  Proposed fix: 集中度については、二つの測り方で得た結果が同じ結論を裏付けることを、判定ルールで求めていました。
- **F5** (major, segment 96): 「マイナーがスペースを制限したのかどうか」 can be read as a question about miners collectively. The English leaves open whether even an individual miner restricted space, and why if so.  
  Proposed fix: したがって、未解決の問いは、スペースを制限したマイナーがいたのか、いたとすればなぜ制限したのか、ということです。
- **F6** (major, segment 120): After introducing the new version, 「このバージョンも残します」 can point to that new version. The English explicitly promises to retain the current version alongside it.  
  Proposed fix: 2027年の検定は日付入りの新しいバージョンとして公開し、現行版も残します。
- **F7** (major, segment 138): 「ブロック 979,892 まで」 does not clearly identify 979,892 as a block height rather than a block count. The cutoff is a height, as specified in segment 135.  
  Proposed fix: すべての完全な難易度期間、ブロック高 979,892 まで（2026年12月）
- **F8** (major, segment 140): 「分析に必要な適格ペアの最小数」 specifies that the planned 2027 minimum will be expressed in pairs. The English commits to setting a minimum eligible sample but does not specify its unit here.  
  Proposed fix: 適格なサンプルの最小規模
- **F9** (major, segment 179): 「累積ブロックウェイトの第 10、50、90 パーセンタイル」 can read as percentiles of cumulative weight itself. The reported values are fee-rate percentiles within each block, with transaction weight determining the percentile positions.  
  Proposed fix: <b>手数料率：</b>getblockstats の手数料率パーセンタイル（Bitcoin Core が coinbase を除外し、各ブロック内のトランザクションのウェイトで重み付けした手数料率の第 10、50、90 パーセンタイルを算出。単位は sat/vB）。
- **F10** (major, segment 182): 「プールごとに集計したハーフィンダール指数」 can be read as an index calculated separately for each pool. The English defines one index per period, calculated across the shares of blocks assigned to the pools.  
  Proposed fix: <b>集中度：</b>期間内のブロックを割り当て先のプール別に集計し、各プールのブロック占有率からハーフィンダール指数を算出します。
- **F11** (major, segment 195): 「979,892 までのすべてのブロック」 leaves the unit of the cutoff implicit. It is block height, not the number of blocks collected.  
  Proposed fix: （ブロック高 979,892 までのすべてのブロック）

## Could not verify

- Whether the rendered scatterplot axes match their captions. The English in segment 38 labels both axes as changes, while segment 44 labels them as levels; the Japanese follows each corresponding source segment.
