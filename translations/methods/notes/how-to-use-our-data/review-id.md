# Translation review: /id/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4967928f29fb6479da2875324b5988126c811a08685ff45d58ac16c43fbb84e0`; 9131 tokens in, 3834 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish a new way of slicing existing data from an analysis of new data, and use clearer wording for reproducing findings, versioned data, and citation.

## Findings

- **F1** (major, segment 2): "bangun ulang temuan" reads like an instruction to reconstruct the finding itself rather than reproduce it from the data. "coba pertanyaan Anda sendiri" is a literal rendering that does not clearly tell readers to investigate their own questions.  
  Proposed fix: Lihat sendiri angka di balik studi Bitcoin: unduh datanya, hasilkan kembali temuan yang telah dipublikasikan dengan beberapa baris kode, dan coba jawab pertanyaan Anda sendiri.
- **F2** (major, segment 5): "mencoba pertanyaan Anda sendiri" and "membangun ulang temuan yang sudah terbit" obscure the two actions described: investigating a question and reproducing a published finding.  
  Proposed fix: Replace "mencoba pertanyaan Anda sendiri" with "mencoba menjawab pertanyaan Anda sendiri" and "cara membangun ulang temuan yang sudah terbit dalam beberapa baris" with "cara mereproduksi temuan yang telah dipublikasikan dengan beberapa baris kode".
- **F3** (major, segment 20): "angka yang menjadi dasar penulisannya" says the numbers were the basis for writing the code. The English says the code keeps returning the numbers it was originally written to retrieve.  
  Proposed fix: sehingga kode yang menunjuk ke versi 1 tetap mengembalikan angka yang sejak awal dimaksudkan untuk diambil oleh kode tersebut.
- **F4** (major, segment 26): "Bangun ulang temuan" suggests reconstructing the finding itself. This heading introduces a reproduction of the published result from the data.  
  Proposed fix: Hasilkan kembali temuan yang telah dipublikasikan
- **F5** (critical, segment 41): "Pemilahan data yang baru" can be read as slicing new data because "yang baru" can modify "data". The caution applies to a new way of slicing the existing data.  
  Proposed fix: <b>Pemilahan data dengan cara baru bersifat eksploratif.</b>
- **F6** (major, segment 42): "Keterbatasan ikut bersama data" is a literal calque that does not clearly state that the study's limitations still apply when the data are reused. In the last sentence, "Anda bangun darinya" also leaves the reference to the data unclear.  
  Proposed fix: <b>Keterbatasan studi tetap berlaku saat data digunakan kembali.</b> Tabel ini menghitung output, termasuk kembalian, menilainya dengan harga penutupan harian, dan tidak dapat mengamati pembayaran melalui Lightning atau melalui kustodian. Setiap keterbatasan yang dijelaskan dalam bagian "What it doesn't show" pada studi berlaku untuk apa pun yang Anda hasilkan dari data tersebut.
- **F7** (major, segment 43): "Mengutip apa yang Anda bangun" sounds like an instruction to quote or cite your own work. The English heading is compressed; the following paragraph makes clear that the section is about citation in work that uses the data.  
  Proposed fix: Sitasi dalam karya yang menggunakan data ini
- **F8** (major, segment 44): "membangun ulang suatu hasil" obscures what readers should report: a different answer when they try to reproduce a result.  
  Proposed fix: atau mencoba mereproduksi suatu hasil dan mendapatkan jawaban yang berbeda

## Could not verify

- The code examples and the contents of linked files and pages were not supplied. The review covers the supplied prose, link text, URLs, and inline code.
