# Translation review: /ja/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8ac9ceb0e67faa22bb6fd58a2a9d44b6b97d426adbc190bb42d0797973752f40`; 16989 tokens in, 6328 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish dollar conversion from dollar denomination, make clear that the spreadsheet calculation uses three separate column totals, and state explicitly that change outputs are included in the count.

## Findings

- **F1** (major, segment 1): In the standalone title, 「研究の背後にある数字」 is a literal rendering that can suggest hidden figures rather than the data underlying the study’s results.  
  Proposed fix: 研究結果のもとになったデータはダウンロードできますか？
- **F2** (major, segment 2): 「研究の背後にある数字を自分で確かめましょう」 makes the standalone description sound like an invitation to verify figures hidden behind the study. The English invites readers to look at the underlying data themselves.  
  Proposed fix: ビットコインの研究結果のもとになったデータを自分で見てみましょう。データをダウンロードし、公開された知見を数行のコードで再現したり、自分で考えた疑問を調べたりできます。
- **F3** (major, segment 4): 「研究の背後にある数字」 obscures the reference to the data underlying the research results. The heading should match the corrected page title.  
  Proposed fix: 研究結果のもとになったデータはダウンロードできますか？
- **F4** (major, segment 5): 「どんな目的にも無料でダウンロードできます」 attaches the permission to downloading. The English also says the downloaded data can be used for any purpose.  
  Proposed fix: データは無料でダウンロードでき、どんな目的にも使えます。
- **F5** (critical, segment 6): 「2025年の少額の行」 does not clearly identify the amount category, and 「三つの列を足し合わせ」 can instruct readers to add the columns together instead of totaling each column separately. Those separate totals are needed to reproduce 3.9%.  
  Proposed fix: 表計算ソフトで、2025年のデータのうち金額区分が少額の行を選び、三つの列をそれぞれ合計します。その合計値を使って簡単な計算を一つ行うと、研究が報告している値と同じ3.9%になります。
- **F6** (major, segment 9): 「研究の背後にある数字」「その背後にあるデータ」 obscure the reference to the data underlying the results, and 「自分の問いを試したい」 sounds like testing the question itself rather than using the data to explore it.  
  Proposed fix: 研究結果のもとになったデータを自分で見たり、自分で考えた疑問をそのデータで調べたりしてみたいと思いませんか。私たちが公開するすべての研究には、その結果のもとになったデータが付いており、登録なしで、どんな目的にも無料で使えます。
- **F7** (major, segment 10): 「Excel、Google スプレッドシート、LibreOffice のいずれか」 makes the three named programs an exhaustive list. The English says any spreadsheet program and gives those three as examples.  
  Proposed fix: お使いの表計算ソフト（たとえば Excel、Google スプレッドシート、LibreOffice）で <a href="/data/does-anyone-price-in-bitcoin/v1/econ_shape.csv">econ_shape.csv</a> を開いてください。
- **F8** (critical, segment 13): 「ドル建てで切りのよい額だった」 can imply the amounts were denominated or set in dollars. The calculation measures whether they were round when converted to dollars; it does not establish how they were priced.  
  Proposed fix: ドルに換算すると切りのよい額になった
- **F9** (major, segment 13): 「コイン」 appears without the required first-use gloss. A reader could take it to mean whole bitcoins rather than separate pieces of bitcoin that can be of any size.  
  Proposed fix: これらのコイン（ビットコインの個々のまとまり）
- **F10** (major, segment 25): The first use of 「sats」 gives no explanation of the unit, so a reader unfamiliar with Bitcoin cannot place the thresholds.  
  Proposed fix: Before the first threshold, add: sats は sat の複数形で、sat はビットコインの一億分の一です。
- **F11** (critical, segment 29): 「10,000 sats単位で切りがよかった」 can be read as rounding amounts to the nearest 10,000 sats. The 2.0% refers to outputs whose amounts were already exact multiples of 10,000 sats.  
  Proposed fix: 2.0%は10,000 satsの倍数でした。
- **F12** (major, segment 39): 「研究全体の再現版」 can sound like a copy or alternate edition of the study. The English refers to a notebook that reproduces the study’s results.  
  Proposed fix: ノートブックのほうがよければ、研究結果をすべて再現する <a href="https://jupyter.org/">Jupyter</a> ノートブックも公開しています。リンクはデータセットの README にあります。
- **F13** (major, segment 43): 「ドルが初めて先行する年」 can sound as though dollars came first in time. The decision rule concerns the first year in which the share of outputs round in dollars was higher.  
  Proposed fix: ドル換算で切りのよい出力の割合が、sats で見た場合の割合を初めて上回る年を判定するルールなど、研究自体の判定ルールは、その研究のプロトコルに記載されています。
- **F14** (critical, segment 44): 「おつりを含む出力を数え」 can sound as though the table counts outputs that contain change. The table counts outputs generally, including change outputs; this is a limitation on interpreting the counts as payments.  
  Proposed fix: このテーブルでは、おつりに当たる出力も含めて出力を数え、各出力の金額を日次の終値でドルに換算しています。
- **F15** (major, segment 62): 「研究の背後にある数字をダウンロードできますか」 carries the misleading title wording into the suggested citation. The bracketed Japanese title should match the corrected title.  
  Proposed fix: [研究結果のもとになったデータはダウンロードできますか？]

## Could not verify

- The linked Japanese study was not supplied, so I could not check whether the quotation in segment 29 matches the published Japanese finding verbatim or whether 「示していないこと」 in segment 44 matches the exact heading it references.
