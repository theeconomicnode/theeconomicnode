# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `412ef312d424d77376841df215e7dd61b8c9ba847d14f46a0336fa895edd8991`; 9711 tokens in, 2869 out; about $0.02.

## Verdict

Only after the fix below. The BibTeX instruction can be read as telling readers to cite the citation file itself rather than use it to cite the study.

## Findings

- **F1** (major, segment 16): 「このファイルを参考文献に加え」 suggests listing the .bib file as a cited work. In context, the file supplies the bibliography data, and the key cites the study.  
  Proposed fix: このファイルを文献データベースとして指定し、<code>\cite{economicnode1v10}</code> で研究を引用してください。

## Could not verify

- The BibTeX examples introduced in segments 15 and 19 were not supplied.
- The Python example and its output introduced in segments 25–26 were not supplied.
