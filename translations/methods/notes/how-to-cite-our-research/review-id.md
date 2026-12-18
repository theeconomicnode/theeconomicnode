# Translation review: /id/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0a2b96bd14b5c55b06095ec93cb84fc2809484a20f5660a4630675b30d1a9047`; 8990 tokens in, 3491 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the exact version identifiers, the availability of all earlier versions, and the scope of finding F2. It also needs to preserve the strength of the Zenodo deposit statement and follow the glossary in the sample citation.

## Findings

- **F1** (critical, segment 9): "versi 1,0" treats a version identifier as a decimal number. The citation must identify the version as 1.0.  
  Proposed fix: Replace "versi 1,0" with "versi 1.0".
- **F2** (major, segment 9): "versi berikutnya" and "versi sebelumnya" can be read as referring only to the next version and its immediate predecessor. The English refers to any later version and says all earlier versions stay available.  
  Proposed fix: Jika suatu versi yang lebih baru mengoreksi atau memperluas studi, versi itu mendapat nomor versi baru, dan semua versi terdahulu tetap tersedia dengan catatan bertanggal tentang apa yang berubah dan mengapa (<a href="/methods/">cara kerja metode kami</a>).
- **F3** (critical, segment 16): "versi 1,0" gives the wrong version identifier when explaining what v10 denotes.  
  Proposed fix: (1 dan v10 untuk versi 1.0)
- **F4** (critical, segment 22): "penurunan jumlah nilai bulat" says F2 found a decline in the count of round values. The English says rounding declined without specifying a count.  
  Proposed fix: Dalam studi itu, penurunan pembulatan dalam satuan bitcoin adalah temuan F2, di <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>.
- **F5** (critical, segment 29): "direncanakan untuk disimpan" presents the deposit as a plan, weakening the English statement that the studies are to be deposited. The next sentence separately says the automated deposit is not yet active.  
  Proposed fix: Studi kami akan disimpan di <a href="https://zenodo.org/">Zenodo</a>, repositori riset terbuka yang dijalankan CERN.
- **F6** (major, segment 49): The sample citation keeps the English title but omits the required bracketed Indonesian title. It also leaves the publication type "Methods note" in English rather than using "Catatan metode".  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [Cara mengutip riset kami dalam makalah atau artikel Anda]. Catatan metode. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- Whether "Cite this study" in segment 12 matches the label displayed on the Indonesian study page.
- The citation examples introduced in segments 15 and 19 and the Python example and output introduced in segments 25–26 were not supplied.
