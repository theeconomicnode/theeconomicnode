# Translation review: /id/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d1c108aea2c3e44063de9723d50d4a04d78a192455b9d0d1cff0b88c3cdbf237`; 7832 tokens in, 2922 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to make clear that cropping must not remove the credit band, preserve the scope of the finding card’s caveat, and avoid implying that the chart shows a decline in nominal bitcoin amounts.

## Findings

- **F1** (major, segment 17): “Mohon jangan memotong pita itu” can read as an instruction not to cut through the band. The English specifically asks readers not to crop the band out of the image.  
  Proposed fix: Mohon jangan menghilangkan pita kredit saat memotong gambar.
- **F2** (major, segment 28): “Apa yang tidak ditunjukkan oleh temuan ini” makes the finding the explicit subject of the caveat. The English label, “what this does not show,” does not specify that referent.  
  Proposed fix: Setiap studi juga memiliki kartu temuan: satu gambar dengan angka utama, baris "apa yang tidak ditunjukkan di sini", dan kredit.
- **F3** (critical, segment 32): “Jumlah yang bulat jika dinyatakan dalam bitcoin menurun” can be read as saying that the nominal values of those amounts went down. The English describes a decline for bitcoin-round amounts without specifying in this sentence which statistic declined.  
  Proposed fix: Grafik utama studi itu menunjukkan penurunan pada kategori jumlah yang bulat dalam satuan bitcoin
- **F4** (major, segment 34): “Bekerja dengan datanya sendiri” can be read as working with one’s own data. “Working with the data itself” refers to working directly with the study’s data, as distinct from citing it.  
  Proposed fix: Cara mengutip studi, kumpulan datanya, atau satu temuan secara tertulis dibahas dalam catatan tersendiri. Cara menggunakan data studi itu sendiri juga dibahas dalam catatan tersendiri.

## Could not verify

- Whether the English control labels match those displayed on the study page.
- The credit band, code examples, and alt text referred to but not reproduced in the supplied segments.
- Which statistic declines in segment 32; the supplied English does not identify it.
