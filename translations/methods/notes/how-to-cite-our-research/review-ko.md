# Translation review: /ko/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c161b425e7dad8b9591f710afce2a882c797aa8c15b8b0ecc4b5902895f94a59`; 9536 tokens in, 3485 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear that downloading the RIS file replaces copying and pasting the citation, and that the rounding finding concerns observed amounts, not an act of rounding to whole BTC.

## Findings

- **F1** (major, segment 8): “같은 곳에서 <b>RIS</b> 파일을 내려받으세요” omits “instead.” Users of reference software may read the download as an extra step after copying and pasting the citation.  
  Proposed fix: Zotero, Mendeley, EndNote를 쓰시나요? 인용 표기를 복사해 붙여 넣는 대신 같은 곳에서 <b>RIS</b> 파일을 내려받으세요.
- **F2** (critical, segment 23): “비트코인 단위 반올림의 감소” can be read as a decline in the act of rounding amounts to whole BTC. The finding concerns how often amounts are round when expressed in bitcoin; it does not establish that anyone performed a rounding operation.  
  Proposed fix: 해당 연구에서 비트코인으로 표시했을 때 금액이 딱 떨어지는 경우가 줄었다는 점은 번호가 붙은 발견 중 하나이며, <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">고유한 링크</a>가 있습니다.

## Could not verify

- The BibTeX entries introduced in segments 16 and 20 and the Python example and its output introduced in segments 26 and 27 were not included, so their preservation could not be checked.
