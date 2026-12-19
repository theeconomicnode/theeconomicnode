# Translation review: /id/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `de012627d6368e7bf44c51b39f628b24a1208e762b8cb3eaecceeb85f2b69973`; 8309 tokens in, 3606 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the full scope of reproduction, several passages change what the checks establish or detect, and one citation drops the English title.

## Findings

- **F1** (major, segment 2): “membangun ulang tabel dan grafik studi Bitcoin” omits “every,” so the description no longer says that every table and chart can be rebuilt. “Dari data dan kode terpublikasi” also leaves implicit that the materials are from that study.  
  Proposed fix: Anda tidak perlu percaya begitu saja pada angka kami: cara membangun ulang setiap tabel dan grafik dalam sebuah studi Bitcoin dari data dan kode yang dipublikasikan untuk studi tersebut, lalu membandingkan hasilnya.
- **F2** (major, segment 8): The citation gives only “mengobrol dengan AI tentang sebuah studi.” For a citation to one of the project's own pages, the glossary requires the English title followed by its translation in square brackets.  
  Proposed fix: (lihat <a href="/methods/notes/asking-an-ai-about-a-study/">chatting with an AI about a study</a> [mengobrol dengan AI tentang sebuah studi]).
- **F3** (critical, segment 10): “Masing-masing menunjukkan hal yang berbeda” says that each check shows something different, which is weaker than saying that each establishes something different.  
  Proposed fix: Ada tiga pemeriksaan yang berbeda, dan masing-masing memastikan hal yang berbeda:
- **F4** (critical, segment 27): “Tidak lagi dapat dibangun ulang” says the chart can no longer be rebuilt, rather than that it has stopped rebuilding in the automatic check. The one-week detection claim concerns a failure in that workflow, not whether reproduction is possible by other means.  
  Proposed fix: Kegagalan mencegah situs diperbarui, dan audit harian kami menandai kegagalan pemeriksaan mingguan. Dengan demikian, jika pemeriksaan otomatis tidak lagi berhasil membangun ulang grafik yang telah dipublikasikan, kegagalan itu akan terdeteksi dalam waktu satu minggu.
- **F5** (critical, segment 31): “Hasil yang dipublikasikan berasal dari data dan kode yang dipublikasikan” reads as a claim about how the original results were produced. The English says what reproduction establishes: that the published results can be obtained from the published data and code.  
  Proposed fix: Mereproduksi sebuah studi menunjukkan bahwa hasil yang dipublikasikan dapat diperoleh dari data dan kode yang dipublikasikan.

## Could not verify

- The script and example output introduced in segments 18–19 were not included in the supplied segments, so they could not be compared.
