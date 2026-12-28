# Translation review: /ja/licence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7087dc7f6e0f59eaa06744426ff29a1d04b6bd38d6c6543b97cf67a2ca94c146`; 12292 tokens in, 3040 out; about $0.03.

## Verdict

Only after the fixes below. The Japanese needs to state more precisely what reuse is allowed, when MIT notices must be retained, and what users may not imply about The Economic Node’s endorsement.

## Findings

- **F1** (major, segment 2): 「再利用する方法」 frames the standalone description as instructions for how to reuse the research, rather than describing what reuse the licenses permit.  
  Proposed fix: The Economic Nodeの研究は、次のライセンスの条件で再利用できます。文章とチャートはCC BY 4.0、コードはMIT、データセットはCC0 1.0です。
- **F2** (major, segment 4): 「発展させる」 reads as developing the original research further. In a statement of reuse rights, it does not clearly convey that readers may use the research as a basis for new work, including for profit.  
  Proposed fix: 営利目的であっても、無料で複製・共有したり、この研究をもとに新たなものを作ったりできます。
- **F3** (critical, segment 13): 「実質的な複製」 can mean something that is effectively a copy. The English makes the notice requirement depend on how much of the code is copied.  
  Proposed fix: コードの全体または相当な部分を複製する場合は、著作権表示とライセンス表示を複製物に残してください。
- **F4** (major, segment 16): 「引用していただけると」 can be read as asking users to quote or reproduce part of the dataset. The English asks them to cite the dataset as a source, while making clear this is optional.  
  Proposed fix: 条件はありません。出典を明記していただけるとありがたいですが、必須ではありません。
- **F5** (major, segment 20): 「推奨している」 narrows endorsement to active recommendation, leaving out implied approval or support. 「当サイトの仕事の利用」 also obscures that the sentence refers to reuse of the project’s work.  
  Proposed fix: 私たちが、利用者ご本人や、その方による私たちの成果物の利用を支持しているかのような表現はお控えください。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [13] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The Japanese should state that the existing notices must stay with substantial copies of the code.

- **F6** (major, segment 13): 「複製する場合は、…表示を付けてください」 tells readers to add notices when making a copy. The English tells them to retain the existing copyright and license notices with substantial copies.  
  Proposed fix: コードの相当な部分を含む複製には、元の著作権表示とライセンス表示を残してください。
