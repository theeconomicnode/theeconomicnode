# Translation review: /ja/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e062eb3d373a1300b9776f1062169e64b262a52bf048b45050f68ece6884104d`; 15953 tokens in, 5449 out; about $0.09.

## Verdict

Only after the fixes below. The translation should state the founder’s current holdings and the limits on funder and client control more explicitly, and preserve the scope of the testing and timestamp disclosures.

## Findings

- **F1** (major, segment 19): 「ビットコイン関連企業にも投資しています」 can describe an investment activity without clearly disclosing that the founder currently holds investments in those companies.  
  Proposed fix: 創設者の保有資産には、ビットコインに加え、ビットコイン関連企業への投資も含まれます。
- **F2** (critical, segment 20): 「研究の方法、知見、公開を支配することは決してありません」 can be read as ruling out domination while still allowing funders or clients to make some of those decisions. The English rules out their control over all three.  
  Proposed fix: 資金提供者やクライアントは問いを提案したり調査に資金を提供したりできますが、研究の方法、知見、公開について決定権を持つことはありません。
- **F3** (major, segment 24): 「検定の計画」 suggests a plan specifically for formal statistical tests. The English says “test plan” without that restriction, and the heading correctly uses 「テスト」.  
  Proposed fix: 各研究のテスト計画は、結果を確認するための実行に先立って文書化・固定され、研究とともに公開されます。
- **F4** (major, segment 24): In 「記録した場合（タイムスタンプ）」, the parenthesis follows the condition rather than the dated proof. This obscures what the timestamp is.  
  Proposed fix: 計画の日付入りの証明（タイムスタンプ）をビットコインの公開台帳にも記録した場合は、その証明でいつ記録したかを確認できます。
- **F5** (major, segment 47): 「固定した検定の計画は現在稼働しています」 both narrows the tests to formal statistical tests and makes the plans themselves sound like running software. The point is that the fixed plans are already being put into practice.  
  Proposed fix: 現在、フルノードを稼働させ、データをスキャンし、固定済みの計画に沿ってテストを実施しています。

## Could not verify

- Segment 18: The English phrase “an early-stage investor in Bitcoin and technology companies” does not unambiguously say whether “Bitcoin” is a separate investment or modifies “companies.” The Japanese can likewise be read as referring to bitcoin itself and technology companies; the intended scope needs author confirmation.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation changes what the study run does and narrows the scope of the product and attribution statements.

- **F6** (major, segment 5): 「取引商品」 reads as a product that is itself traded, such as a financial instrument. The English “a trading product” does not make that distinction.  
  Proposed fix: ビットコインや取引向けの商品を売る会社ではなく、小さな独立した研究プロジェクトです。
- **F7** (critical, segment 24): 「結果を確認するための実行」 says that confirming the result was the purpose of the run, whereas “the run that confirms the result” says what the run does.  
  Proposed fix: 「結果を確認するための実行の前に」を「結果が確認される実行の前に」に置き換えます。
- **F8** (major, segment 24): 「検定の計画」 narrows “test plan” to a plan for statistical hypothesis tests. The English does not limit the plan to those tests, and the translated heading already uses 「テスト」.  
  Proposed fix: 「各研究の検定の計画は」を「各研究のテスト計画は」に置き換えます。
- **F9** (major, segment 24): 「記録した場合（タイムスタンプ）」 makes the gloss attach to the act or condition of recording. The English uses “a timestamp” to identify the dated proof put on the ledger.  
  Proposed fix: さらに、計画の日付入りの証明（タイムスタンプ）をビットコインの公開台帳に記録した場合は、その証明からいつ記録したかが分かります。
- **F10** (major, segment 37): 「先行研究」 restricts “earlier work” to prior research, leaving out other prior work the project may use and credit.  
  Proposed fix: 「使用したデータや先行研究の出典を明記しています」を「利用したデータや先行する成果の出典を明記しています」に置き換えます。
