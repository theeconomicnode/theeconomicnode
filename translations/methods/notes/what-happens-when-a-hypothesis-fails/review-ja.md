# Translation review: /ja/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ef7282c464bfffe40248c107d5d66a86b391a6755f925b603949ff75bffbf79f`; 8589 tokens in, 6446 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish the comparison in the cited title from the finding across the eight size bands, make clear that the exploration disclosure is part of the frozen protocol, and preserve who or what produces the benefits of publishing failed results.

## Findings

- **F1** (critical, segment 16): The bracketed title says 「金額の大きいコインほど速く動く」, which claims that the larger a coin is, the faster it moves. The English title compares large coins with smaller ones without making that claim across the full range of sizes.  
  Proposed fix: [ビットコインでは、金額の大きいコインは小さいコインより速く動くが、その差は縮まっている]
- **F2** (critical, segment 17): 「金額別の八つの区分すべてについて、コインの金額が大きいほど回転率が高く」 can read as a finding that turnover rose with size within each band. The English compares turnover across the eight bands, with the annual rates referring to the smallest and largest bands.  
  Proposed fix: 金額別の八つの区分を比べると、コインの金額が大きい区分ほど回転率が高く、最小の区分では年に約1.1回、最大の区分では年に約45回でした。
- **F3** (critical, segment 25): 「実行前に凍結して、探索ですでに見ていたことを明記します」 can be read as freezing the protocol first and documenting the exploratory observations afterward. The English requires the disclosure to be in the protocol that is frozen before the test is run.  
  Proposed fix: 新しい問いごとに、探索ですでに観察していたことを明記したプロトコルを用意し、検定を実行する前に凍結します。
- **F4** (major, segment 28): In 「読者は…見ることができ、…繰り返すのを防ぎ、…記録を正直に保てます」, 「読者は」 can carry through all three clauses, making readers responsible for preventing repeat tests and keeping the record accurate. In English, publishing the results does both.  
  Proposed fix: 予測を支持しなかった結果や、予測がより限定的な形で成り立った結果を、検定した予測とともに公開すれば、読者は各知見が実際にどの程度裏づけられているかを確かめられます。こうした公開は、すでに予測を支持しなかった検定をほかの人が繰り返すのを防ぎ、後の研究が同じ問いを改めて検討するときにも、記録の正確さを保ちます。

## Could not verify

Nothing listed.
