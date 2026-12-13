# Translation review: /ja/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `f3e802da7e614187fd9d5cdd7bded5bb79cce8167c985f80b5eea6f898c8b7d0`; 7441 tokens in, 5639 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish more clearly between what the chain records, how output amounts are measured in dollars or bitcoin, and what those measurements may suggest about how people chose amounts.

## Findings

- **F1** (critical, segment 5): 「他の人なら『支払い』や『人』と言うところで」 says what others would call these records, rather than what they might call them.  
  Proposed fix: 他では「支払い」や「人」と呼ぶこともあるところを、私たちの研究では「出力」や「トランザクション」と呼びます。
- **F2** (major, segment 9): 「使用条件（通常は鍵）に結び付けられた」 describes an association with a condition but does not say that the bitcoin cannot be spent unless that condition is met.  
  Proposed fix: 各出力は、使用条件（通常は鍵に基づく条件）を満たさなければ使えないようにロックされたビットコインの金額です。
- **F3** (major, segment 11): 「どちらが支払いなのか、そもそもどちらかが支払いなのか」 asks whether either output is itself a payment. The English asks whether either output represents a payment.  
  Proposed fix: チェーンには二つの出力が記録されますが、どちらかが支払いを表しているのか、表しているとすればどちらなのかは判別できません。
- **F4** (major, segment 12): 「サービス（たとえば出金処理）」 makes withdrawal processing an example of a service, rather than an example of what the service is doing when it pays many customers. 「入れることがあります」 also describes what happens sometimes rather than what the service can do.  
  Proposed fix: たとえば出金処理などで多くの顧客に一度に支払うサービスは、手数料を節約するために、数十から数百の出力を一つのトランザクションにまとめることができます。
- **F5** (critical, segment 13): 「まとめることがあります」 says that wallets sometimes consolidate. The English states that they can consolidate, and that when they do, it is typically when fees are low.  
  Proposed fix: 少額のコインを多数持つウォレットは、それらを金額の大きな一つの出力にまとめることができます。通常、これは手数料が低いときに行われます。
- **F6** (critical, segment 24): 「すべての出力を平均した指標」 reads as a measure that averages the outputs themselves, suggesting an average output amount. The English makes a broader point about any measure averaged across the full output population.  
  Proposed fix: 全出力を対象に平均を取る指標は、これらのグループをまとめて扱うため、どのグループ内でも何も変わっていなくても、グループの構成比が変わるだけで変化することがあります。
- **F7** (critical, segment 24): 「ドル建てで切りのよい出力」 can imply that the outputs themselves were denominated in dollars. The observation is only that their dollar-equivalent values are round; choosing amounts in dollars is one possible explanation.  
  Proposed fix: 「ドル換算額が切りのよい出力」の増加
- **F8** (major, segment 25): 「すべてのドル規模を通じて」 does not clearly say that the percentages pool outputs across all dollar-value classes, rather than applying separately in every class.  
  Proposed fix: 同じテーブルの2025年分で、ドル換算額の全区分を合わせると、
- **F9** (critical, segment 29): 「ドル建ての割合とビットコイン建ての割合」 reads as shares by denomination and omits what each share measures: whether an output's amount is round when expressed in the respective unit. The preceding 「ビットコイン建てで切りがよいのかドル建てで切りがよいのか」 introduces the same ambiguity.  
  Proposed fix: 金額がビットコインで表すと切りがよいのか、ドルに換算すると切りがよいのかを問う研究では、切りのよさを基準にどの出力が支払いを表すかを判定する経験則は使えません。その経験則が結果を決めてしまうからです。そこで研究#1では、お釣りを含むすべての出力を数えています。また、お釣りは、ドル換算額が切りのよい出力の割合にも、ビットコインで表した金額が切りのよい出力の割合にも影響し得ること、そしてデータからはお釣りを切り分けられないことを明記しています。
- **F10** (critical, segment 33): 「100ドル未満の出力」 drops “worth,” leaving it unclear that the cutoff applies to the dollar-equivalent value of a Bitcoin output, not its denomination.  
  Proposed fix: 「シンプルなトランザクションに含まれる、ドル換算額が100ドル未満の出力」
- **F11** (major, segment 35): 「ドル建てで選ばれた金額と整合的」 can read as agreement with particular amounts already known to have been chosen in dollars. The English presents choosing amounts in dollars as an interpretation of the observations.  
  Proposed fix: 「金額がドルで決められたという見方と整合的」
- **F12** (major, segment 37): 「ドル規模の区分」 leaves it unclear what is grouped by size. The file counts outputs by the class of each output's dollar-equivalent value.  
  Proposed fix: このファイルは、UTCの日付、トランザクションの形、出力のドル換算額の区分ごとに出力数を集計しています。

## Could not verify

- The table's data rows and the Python script referred to in the text were not included in the supplied segments.
