# Translation review: /id/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `32b33eb7834dedbaf438e6624a449d9b7f0af23fb1bd8e32665503446e069ff2`; 16514 tokens in, 4910 out; about $0.08.

## Verdict

Only after the fixes below. The Indonesian title collapses the distinction between quoting a study and citing it, the description obscures that this is a citation guide, and the licence line does not clearly state that the note’s code is licensed under MIT.

## Findings

- **F1** (major, segment 1): “Mengutip” is used for both “quote” and “cite,” so the standalone title does not say that the guide covers both quoting a study and providing a reference to it.  
  Proposed fix: Bagaimana cara mengutip langsung salah satu studi kami atau mencantumkan rujukannya?
- **F2** (major, segment 2): “Cara mengutipnya, datanya, atau satu temuan bernomor” can be read as instructions for reproducing words or figures. The English offers instructions for citing each of those sources.  
  Proposed fix: Menulis tentang studi Bitcoin? Berikut cara mencantumkan rujukan ke studi tersebut, datanya, atau salah satu temuan bernomornya, dengan sitasi siap pakai, berkas BibTeX dan RIS, serta tautan ke temuan.
- **F3** (major, segment 4): “Mengutip” collapses “quote or cite” into one action, leaving the heading without an explicit reference to citing the study.  
  Proposed fix: Bagaimana cara mengutip langsung salah satu studi kami atau mencantumkan rujukannya?
- **F4** (major, segment 9): “Catatan batasan yang sama” suggests separate limitation notes. “The same qualifications” also covers wording that limits the scope or certainty of the claims themselves.  
  Proposed fix: versi yang sama, angka yang sama, serta keterangan yang sama tentang cakupan dan tingkat kepastian klaimnya
- **F5** (major, segment 23): “Bekerja dengan angka-angkanya sendiri” can sound like working with one’s own figures. The instruction applies when the reader works directly with the figures from the cited dataset.  
  Proposed fix: Gunakan entri ini saat Anda menggunakan langsung angka dari dataset tersebut, misalnya untuk membuat grafik baru, melakukan regresi, atau membandingkannya dengan sumber lain.
- **F6** (major, segment 35): “10.000 sat” introduces the unit without the required first-use gloss, leaving a general reader without the meaning of the unit in either comparison.  
  Proposed fix: After the sentence comparing the two multiples, insert: “Satu sat adalah seperseratus juta dari satu bitcoin.”
- **F7** (major, segment 51): “Kode dalam catatan MIT” can be read as “code in the MIT note,” rather than as a statement that the code in this note is licensed under MIT.  
  Proposed fix: Teks berlisensi <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; kode dalam catatan ini berlisensi MIT. <a href="/licence/">Rincian</a>
- **F8** (major, segment 55): The bracketed Indonesian title uses only “mengutip,” omitting the distinction between quoting and citing that the English title makes.  
  Proposed fix: [Bagaimana cara mengutip langsung salah satu studi kami atau mencantumkan rujukannya?]

## Could not verify

- The official Indonesian title of the linked study and the exact wording of its citation-section heading were not supplied.
- The BibTeX, dataset citation, and Python examples introduced in segments 18, 22, and 28–29 were not included, so their preservation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [9, 19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fixes below. Both are in segment 9; segment 19 needs no material changes.

- **F9** (critical, segment 9): “Keterangan yang sama tentang cakupan dan tingkat kepastian klaimnya” narrows “the same qualifications” to scope and certainty. The English also covers other caveats, such as conditions on how a finding can be interpreted.  
  Proposed fix: versi yang sama, angka yang sama, serta batasan dan catatan kehati-hatian yang sama.
- **F10** (major, segment 9): “Dihargai dalam bitcoin” can mean valued in bitcoin rather than having a price set in bitcoin, and “semuanya dolar” does not clearly say that the alternative is prices set in dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 19 is faithful enough to publish as a labelled translation. The rest of the page was outside the scope of this review.

None.

## Minimal-diff review, 2026-12-31

Segments [9, 19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below.

- **F11** (major, segment 9): “Keterangan yang sama tentang cakupan dan tingkat kepastian klaimnya” narrows “the same qualifications” to scope and certainty. The English also covers other caveats and conditions that affect how the findings should be read.  
  Proposed fix: versi yang sama, angka yang sama, serta catatan pembatas yang sama
