# Translation review: /id/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9d94322695e7eea7f0599bb80712746c1af4afc9388b440d1410266c39e9e1e3`; 8952 tokens in, 5863 out; about $0.04.

## Verdict

Only after the fixes below. The translation misstates the exact version identifier, obscures the distinction between a bibliographic citation and a quotation, and does not clearly preserve the disclosure about journal peer review.

## Findings

- **F1** (major, segment 2): “Kutipan siap pakai” can mean ready-made passages to quote. The page provides ready-made bibliographic citations.  
  Proposed fix: Replace “kutipan siap pakai” with “sitasi siap pakai”.
- **F2** (major, segment 5): “Kutipan siap salin” suggests excerpts rather than citations. “Kualifikasi yang sama” can mean the same credentials or classifications; the English means the same caveats that qualify the findings.  
  Proposed fix: Setiap studi disertai sitasi yang siap disalin, baik untuk studi secara keseluruhan, untuk datanya, maupun untuk setiap temuan bernomor. Dengan demikian, pembaca Anda dapat menemukan persis apa yang Anda baca: versi yang sama, angka yang sama, dan catatan pembatas yang sama.
- **F3** (critical, segment 9): “Versi 1,0” changes the exact identifier readers are told to put in a citation. The point in “1.0” is part of a version identifier, not a decimal separator to localize.  
  Proposed fix: Karena itu, setiap sitasi yang kami buat mencantumkan versi studi, dan sitasi Anda juga sebaiknya mencantumkannya: "versi 1.0" memberi tahu pembaca angka mana yang Anda lihat, bahkan setelah versi 2 tersedia.
- **F4** (major, segment 11): “Kutipan siap pakai” makes the heading sound as though the study page supplies excerpts rather than citations.  
  Proposed fix: Sitasi siap pakai di setiap halaman studi
- **F5** (major, segment 12): “Bagian lipat” does not tell readers that the section is initially collapsed, and “kutipan dalam tiga gaya” suggests three ways of quoting text rather than three citation formats.  
  Proposed fix: Setelah artikel, bagian <b>Cite this study</b> yang awalnya tertutup memuat sitasi dalam tiga format (format sederhana, APA, dan Chicago), tombol untuk menyalin sitasi, dan dua berkas:
- **F6** (critical, segment 16): “Versi 1,0” misidentifies the exact version represented by “v10” in the BibTeX key.  
  Proposed fix: Kunci itu memuat nomor studi dan versinya (1 dan v10 untuk versi 1.0), sehingga versi berikutnya mendapat kunci yang berbeda dan rujukan lama tidak diam-diam menunjuk ke angka baru.
- **F7** (major, segment 17): “Tag kutipan” suggests tags that mark quoted text; the tags supply bibliographic metadata to reference tools.  
  Proposed fix: Replace “tag kutipan standar” with “tag sitasi standar”.
- **F8** (major, segment 20): “Kutipan tidak diwajibkan” makes the legal statement sound like an exemption from quoting text rather than from citing the dataset. “Pada alamat /v1/” also makes the path segment sound like the complete address.  
  Proposed fix: Dataset kami dirilis dengan lisensi <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>, sehingga secara hukum Anda tidak wajib mencantumkan sitasi. Kami tetap meminta Anda mencantumkannya, karena itulah satu-satunya cara bagi pembaca Anda untuk menemukan tabel persis yang Anda gunakan. Versi dataset mengikuti versi studi: data di alamat yang memuat <code>/v1/</code> tidak pernah berubah, dan dataset yang direvisi mendapat jalur baru, sehingga sitasi untuk versi 1 tetap akurat.
- **F9** (major, segment 22): “Penurunan pembulatan bitcoin” can be read as a decline in the act of rounding bitcoin itself. The finding concerns round amounts when expressed in bitcoin.  
  Proposed fix: Dalam studi itu, berkurangnya kemunculan nilai bulat dalam satuan bitcoin adalah temuan F2, di <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>.
- **F10** (major, segment 23): “Diperhatikan” means that attention was paid to the finding, not that it was noticed. The definition distinguishes a finding that was noticed from one that was investigated.  
  Proposed fix: Temuan <b>eksploratori</b> teramati atau diselidiki tanpa rancangan konfirmasi sebelumnya.
- **F11** (major, segment 24): “Dikualifikasi” and “mengualifikasi” can suggest determining whether a finding meets a standard, rather than adding a caveat that limits it. The last sentence also uses “kutipan” for the bibliographic citation immediately before discussing quoting a status.  
  Proposed fix: Use “<b>Status</b> sebuah temuan (didukung, diberi catatan pembatas, dibantah, dan seterusnya) berbeda dari versi studi.” and “Status adalah penilaian saat ini dan berubah jika studi berikutnya mereplikasi, memberi catatan pembatas pada, atau membantah temuan itu.” End with “Jadi, sitasi menunjukkan versi dan temuan yang dirujuk. Jika Anda mengutip status, sebutkan tanggal Anda membacanya, karena status itu mungkin sudah berubah.”
- **F12** (major, segment 25): “Kutipan siap pakainya” suggests a ready-made excerpt, even though the sentence has already said that the file reproduces the finding word for word. The citation is a separate item.  
  Proposed fix: Replace “beserta label, status, tautan, dan kutipan siap pakainya” with “beserta label, status, tautan, dan sitasi siap pakai untuk temuan tersebut”.
- **F13** (major, segment 30): “Tag kutipan” and “alamat web berversi dalam kutipan” refer to quotation rather than the citation metadata and the stable address supplied in the citation.  
  Proposed fix: Ketika DOI sebuah studi ditetapkan, DOI itu ditambahkan secara otomatis ke halaman, berkas BibTeX dan RIS, tag sitasi, dan berkas fakta. Sampai saat itu, alamat web yang mencantumkan versi dalam sitasi menjadi rujukan yang stabil.
- **F14** (major, segment 32): “Menghilangkan kualifikasi” does not clearly refer to dropping the caveat in the second half of the finding. “Output kecil” can also suggest size rather than amount.  
  Proposed fix: <b>Menghilangkan catatan pembatas.</b> Studi menemukan bahwa output bernilai kecil lebih sering memiliki nilai bulat dalam dolar daripada berupa kelipatan 10.000 sat, tetapi tidak lebih sering daripada berupa kelipatan 1.000 sat.
- **F15** (critical, segment 33): “Studi kami bukan tinjauan sejawat jurnal” says that the studies are not themselves a review. The disclosure is that the reviews described do not constitute journal peer review and that citations should not imply otherwise.  
  Proposed fix: <b>Menyebutnya telah ditinjau sejawat.</b> Studi kami diuji terhadap protokol yang ditetapkan sebelumnya, diterbitkan bersama data dan kodenya, dan diperiksa melalui tinjauan yang secara aktif mencari kelemahan. Pemeriksaan tersebut bukan peninjauan sejawat oleh jurnal, dan sitasi tidak boleh memberi kesan sebaliknya.
- **F16** (major, segment 34): “Uang kembalian dan transfer gabungan” obscures what is counted: transaction outputs, including change outputs and outputs from transfers grouped in one transaction. “Transfer gabungan” can suggest that the transfers themselves were merged.  
  Proposed fix: Yang kami hitung adalah output transaksi, termasuk output kembalian dan output dari transfer yang dikelompokkan dalam satu transaksi.
- **F17** (major, segment 36): “Kredit terlampir” can be read as financial credit rather than source attribution. “Koreksi ... diperbaiki” says the corrections themselves are corrected, and “berkas kutipan” suggests a file of excerpts.  
  Proposed fix: Mengunduh dan menganalisis data, menyematkan grafik dengan tetap mencantumkan atribusinya, dan bertanya kepada asisten AI tentang sebuah studi masing-masing dibahas dalam catatan tersendiri. Jika berkas sitasi salah atau tidak lengkap, <a href="/contact/">beri tahu kami</a>: perbaikan terkait cara menyitasi riset kami ditangani seperti koreksi lainnya.
- **F18** (major, segment 49): The citation omits the bracketed Indonesian title required when citing one of the project's own pages and leaves the publication type as “Methods note” instead of the glossary label “Catatan metode”.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [Cara mengutip riset kami dalam makalah atau artikel Anda]. Catatan metode. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The actual section label on the Indonesian study page was not supplied, so I could not verify whether readers will see “Cite this study” or a localized label.
- The bibliography entries, Python example, and example output introduced by the text were not included in the supplied segments.
