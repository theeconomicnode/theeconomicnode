# Translation review: /ja/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `232a8a24577515c99ab3f5da202a8cba98d974c6aed467acc46d77045541b462`; 16692 tokens in, 9323 out; about $0.13.

## Verdict

Only after the fixes below. The title and description need to make sense to Japanese readers without the article, and several passages need corrections to preserve what the study counted, what the record cannot tell us, and which claims are hypothetical.

## Findings

- **F1** (major, segment 1): The standalone title leaves 「トランザクション」 unexplained. A reader unfamiliar with Bitcoin may not know how it differs from 「支払い」, the distinction the title is asking about.  
  Proposed fix: ビットコインで資金を動かす処理（トランザクション）が、必ずしも支払いではないのはなぜでしょうか？
- **F2** (major, segment 2): The standalone description leaves 「トランザクション」 and 「自分のコイン」 unexplained. In particular, 「コイン」 could be read as a currency rather than one separate piece of bitcoin.  
  Proposed fix: Replace 「一つのトランザクションで」 with 「一つのトランザクション（資金を動かす処理の単位）で」 and 「自分のコイン」 with 「自分のコイン（ひとまとまりのビットコイン）」.
- **F3** (major, segment 2): 「送り主におつりを戻す」 classifies the returned funds as change. The English description says only that money can go back to the sender.  
  Proposed fix: 送り主に資金を戻すことも
- **F4** (major, segment 4): The headline repeats 「トランザクション」 without giving a general reader enough context to distinguish it from 「支払い」.  
  Proposed fix: ビットコインで資金を動かす処理（トランザクション）が、必ずしも支払いではないのはなぜでしょうか？
- **F5** (major, segment 9): In 「トランザクションと、それが作る個別の金額であり、これを私たちは出力（アウトプット）またはコインと呼びます」, 「これ」 can refer to both transactions and amounts. Only the separate amounts are outputs or coins. This first use of 「コイン」 in the body also needs to identify it as a separate piece of bitcoin.  
  Proposed fix: ビットコインの記録には、トランザクションと、それぞれのトランザクションが作る個別の金額が載っています。私たちは、その一つひとつの金額を出力（アウトプット）またはコイン（ひとまとまりのビットコイン）と呼びます。
- **F6** (critical, segment 9): 「ほかの人なら『支払い』や『人』と言う」 makes other writers’ choice of words sound definite. The English says they might use those words.  
  Proposed fix: そのため私たちの研究では、ほかの人なら「支払い」や「人」と書くかもしれないところでも、「出力」や「トランザクション」と書きます。
- **F7** (major, segment 10): 「チェーン」 appears for the first time without identifying it as Bitcoin’s public record.  
  Proposed fix: チェーン（ビットコインの公開記録）に実際に載るもの
- **F8** (major, segment 11): The first use of 「使い」 for “spends” does not explain that this is an on-chain movement, not necessarily a payment. That distinction is central to the note.  
  Proposed fix: ビットコインのトランザクションは、以前の出力（その入力）を使い、新しい出力を作ります。ここで出力を「使う」とは、資金をオンチェーンで動かすことで、必ずしも誰かに支払うことではありません。
- **F9** (major, segment 13): 「100,000 sats」 introduces the unit without explaining what a sat is, leaving a reader unfamiliar with Bitcoin unable to place the amounts in the example.  
  Proposed fix: 100,000 sats（sat はビットコインの一億分の一）のコインから30,000 satsを支払うには
- **F10** (major, segment 15): 「小さなコイン」 and 「大きな出力」 can be read as referring to the size of the coins or output data rather than to the bitcoin amounts. The glossary specifies 「少額のコイン」.  
  Proposed fix: 少額のコインを多数持つウォレットは、それらを金額がより大きい一つの出力にまとめることができます。
- **F11** (major, segment 17): 「Lightning」 appears without its required first-use gloss, and 「カストディアル口座」 does not tell a general reader that a provider holds the funds. Together these terms obscure which payments are not directly visible in the record.  
  Proposed fix: さらに、オンチェーンにはまったく現れない支払いもあります。Lightning（個々の支払いをチェーンに記録せずにビットコインを送る仕組み）を使った支払いや、事業者が資金を預かる口座内での支払いは、そのための資金を供給したり決済したりするトランザクションを通じてしか見えません。
- **F12** (major, segment 19): The added gloss 「マイナーへの新規発行分を支払うトランザクション」 makes new issuance sound like the defining feature of the excluded transaction. A coinbase transaction is how the miner claims the block’s reward, which can include fees as well as newly issued bitcoin.  
  Proposed fix: コインベーストランザクション（ブロックを作ったマイナーが新規発行分や手数料を受け取るためのトランザクション）の出力でもないもの
- **F13** (major, segment 21): 「出力（百万）」 does not make clear that the column counts individual outputs rather than totaling the bitcoin they contain.  
  Proposed fix: 出力数（単位：百万件）
- **F14** (major, segment 26): 「ドル建て金額のバッチ出金」 can be read as withdrawals formally denominated in dollars. The alternative explanation concerns batched withdrawals with the relevant dollar values; it does not require that the withdrawal amounts were set in dollars.  
  Proposed fix: 単に、まとめて処理された出金のうち、ドルで見ると切りのよい金額のものが増えただけかもしれません。
- **F15** (major, segment 28): 「どのような用途のトランザクションが混在し得るかは絞れます」 implies that shape can rule out some purposes. The English says that grouping by shape narrows the mix, not that it determines which purposes are possible.  
  Proposed fix: 形で分類すれば、分析対象に含まれるトランザクションの構成を絞り込めます。ただし、個々のトランザクションの目的は特定できません。
- **F16** (critical, segment 31): 「それ自体が一つの傾向を持ち込んでしまいます」 presents a trend as a consequence that occurs. The English says it would be introduced if the study used those heuristics, which it does not.  
  Proposed fix: ウォレットのソフトウェアが変わるにつれて、誤り率も時間とともに変わります。そのような経験則を指標に使えば、誤り率の変化が指標に別の傾向を持ち込むことになります。
- **F17** (critical, segment 31): 「その経験則が結果を決めてしまうからです」 drops the explicit hypothetical force of “the rule would decide the result.”  
  Proposed fix: その経験則を使えば、経験則そのものが結果を決めることになるからです。

## Could not verify

- Segment 36: The translated studies’ headings were not supplied, so I could not verify that 「示していないこと」 exactly matches the heading used for “What it doesn’t show.”
- Segments 9 and 43: The linked study’s Japanese page was not supplied, so I could not verify that the bracketed Japanese title matches its published title.
