# Translation review: /ja/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7554ae6d2958719b709a680c8a0f2dd76940883710f1cdd24e2538c57d0fe961`; 24352 tokens in, 6463 out; about $0.06.

## Verdict

Only after the fixes below. The description should retain the promise of exact counting rules, and the entries should make clear what changes class, what is measured per year, and how the timestamp shift is calculated relative to other blocks.

## Findings

- **F1** (major, segment 2): 「数え方」 omits “exactly.” The English promises the precise counting rules, not just a general description of how the measures are counted.  
  Proposed fix: 当サイトのビットコインの指標と主要な用語の意味を平易な言葉で説明し、何をどのように数えるかを正確に示します。各項目の限界と引用方法も示します。
- **F2** (major, segment 91): 「値動きの大きい日」 interprets the ambiguous “busy day” specifically as a day with large price movements. 「区分が入れ替わる」 can also suggest that the classes swap, rather than that a coin moves into a different class.  
  Proposed fix: 日々の終値を使うため、市場が活発な日には、境界に近いコインが別の区分に移ることがあります。
- **F3** (major, segment 101): 「一年間に使い切られたコインの数」 can be read as the count for one particular year rather than the count per year. The sentence also makes it hard to see that the two stages of averaging apply to the daily stock in the denominator.  
  Proposed fix: 分母は、そのサイズ帯にある未使用コインの日ごとの個数を年ごとに平均し、その年平均を対象期間の全年度でさらに平均した値です。一年あたりに使い切られたコインの数を、この値で割ります。
- **F4** (major, segment 156): 「一期間あたりの秒数で測り、…同じ値と比べます」 presents the comparison as a separate step after measurement. In the English, the comparison with other blocks is part of the measure: the value in seconds per period is the shift relative to that baseline.  
  Proposed fix: 最後のブロックとその前後のブロックとの間隔から求めた値を、同じ期間内のほかのブロックについて同じ方法で求めた値と比較し、そのずれを一期間あたりの秒数で表します。

## Could not verify

- Whether the separately supplied Japanese accessibility labels are applied on the rendered page.
- The contents of the linked studies and measures registry were not supplied.
