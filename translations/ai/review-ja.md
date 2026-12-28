# Translation review: /ja/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ea24f832f65e6532369c4dce233b20c4e6be908055a07d239c1a7f8f86ec7cb7`; 13306 tokens in, 4704 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to clarify what users can connect and cite, what the research examples ask for, and which service the no-storage assurance applies to.

## Findings

- **F1** (major, segment 2): 「Claude、ChatGPT、コーディングアシスタントを」 can read as a list of tools to connect together rather than alternatives. In this standalone description, 「コーディングアシスタント」 also leaves the tool’s role unexplained, and 「出典として示します」 leaves unclear that readers can cite the underlying studies.  
  Proposed fix: Claude、ChatGPT、またはコード作成を支援するAIツールを、ビットコインの経済を扱う当サイトの研究資料に接続すると、研究を検索し、知見をその限界とともに引用し、元の研究を出典として示せます。
- **F2** (major, segment 18): 「少額のコイン」 is the first use of コイン on the page, but it does not say that a coin is a separate piece of bitcoin. A reader could take it to mean a low-value currency or token.  
  Proposed fix: 「少額のコイン（ビットコインの一つひとつのまとまり）を調べた研究の元データから、2025年の行を見せてください。」
- **F3** (major, segment 19): 「ブロックが遅くなること」 can suggest that blocks themselves slow down rather than that the intervals between blocks are longer. 「BibTeX形式の引用」 also blurs the distinction between a quotation and a bibliographic entry.  
  Proposed fix: 「ブロックの生成間隔が長い場合の手数料を調べた研究について、BibTeX形式の文献情報を示してください。」
- **F4** (major, segment 20): 「各研究はどう応えていますか」 adds a requirement to explain the response of each individual study. The English asks how The Economic Node’s research responds without requiring a study-by-study account.  
  Proposed fix: 「マイニングに関する外部の論文のうち、The Economic Nodeが読んだのはどれですか。また、同プロジェクトの研究は、それらの論文にどのように応答していますか。」
- **F5** (major, segment 23): 「各数字の正確な定義」 makes the definition sound as though it applies to the number itself. What the assistant receives is the exact definition of what each published figure measures.  
  Proposed fix: <b>指標</b>：公表した数値がそれぞれ何を表すのか、その正確な定義を当サイトの<a href="/methods/measures/">指標のページ</a>から提供します。
- **F6** (major, segment 25): The label 「引用」 can be read as quoted excerpts. The items offered in plain text, BibTeX and RIS are bibliographic references, not excerpts from the studies.  
  Proposed fix: <b>出典情報</b>：プレーンテキスト、BibTeX、RISの各形式で、DOI付きです。
- **F7** (critical, segment 28): 「送った内容は何も保存しません」 omits where the content was sent and who does not store it. Readers could take this as an assurance about what their AI assistant stores, whereas the English limits the assurance to content sent to The Economic Node’s connection.  
  Proposed fix: この接続先では、そこに送信された内容を一切保存しません。

## Could not verify

- Whether the Japanese study pages display the button label 「Ask your AI」 exactly as quoted, and whether the English menu labels in the instructions match what users see in Japanese-language interfaces.
