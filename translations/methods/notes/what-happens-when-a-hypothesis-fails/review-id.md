# Translation review: /id/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `11e05a00f4bc32e60eeb74966e9933c36ab22acc2358472b18f83298bee26e30`; 7872 tokens in, 6253 out; about $0.04.

## Verdict

Only after the fixes below. The translation omits part of the description and needs to clarify how several results were measured, classified, and reported.

## Findings

- **F1** (major, segment 2): “studi kami” omits that these are the project's Bitcoin studies.  
  Proposed fix: Cara studi Bitcoin kami menangani
- **F2** (major, segment 2): The description ends at “yang dipublikasikan” and omits “and why they matter.”  
  Proposed fix: Add “, serta mengapa semua itu penting” before the final period.
- **F3** (major, segment 5): “pengujian tidak berhasil seperti yang kami prediksikan” suggests that the test itself failed. The English says that the test produced a result different from the prediction.  
  Proposed fix: Catatan ini menjelaskan apa yang kami lakukan ketika hasil pengujian tidak sesuai dengan prediksi kami, dengan menggunakan dua studi kami yang telah dipublikasikan.
- **F4** (major, segment 11): “hasilnya berlaku” makes the classification sound like a statement about where a result applies, rather than about the prediction holding in a more limited form.  
  Proposed fix: <b>Terkonfirmasi, lebih sempit:</b> prediksinya terbukti, tetapi hanya dalam cakupan yang lebih terbatas daripada cakupan pertanyaan penelitian.
- **F5** (critical, segment 12): “seharusnya dapat mendeteksinya” says the test should have been able to detect the effect. The null classification requires that the test actually had the ability to detect it if present.  
  Proposed fix: <b>Nihil (null):</b> efek yang diharapkan tidak ada, dan pengujian itu mampu mendeteksinya seandainya efek tersebut ada.
- **F6** (major, segment 14): “pengujian utamanya berhasil lebih sempit” is unclear: it is the result of the main test that was narrower, not the test's execution or success.  
  Proposed fix: Judul studi harus memuat jenis hasil yang diperolehnya; jika hasil pengujian utamanya lebih sempit, studi itu menyatakannya di baris-baris awal.
- **F7** (major, segment 16): The cited title “Big bitcoin coins move faster, but the gap has narrowed” lacks the required Indonesian translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Koin bitcoin berukuran besar lebih cepat berpindah, tetapi kesenjangannya telah menyempit]
- **F8** (major, segment 16): “Pengujian beku pertamanya” is a literal calque that does not convey that the test's rules were fixed.  
  Proposed fix: Dalam pengujian pertamanya, yang aturannya telah dibekukan, studi itu memprediksi hal yang sama untuk bitcoin: koin berukuran lebih kecil akan lebih sering dibelanjakan daripada koin besar.
- **F9** (major, segment 17): “Kedua hipotesis dilaporkan tidak didukung, dengan arah yang berlawanan” does not clearly say what was reversed. The observed results went in the opposite direction from the predictions; both hypotheses were classified as not supported.  
  Proposed fix: Kedua hipotesis dilaporkan sebagai tidak didukung; hasil pengujiannya justru berlawanan arah dengan prediksi.
- **F10** (critical, segment 18): “selisih ukuran” denotes a difference in the sizes of the coins themselves. The follow-up tests ask whether the gap in measured behavior across coin sizes persists and whether that gap changed over time.  
  Proposed fix: apakah kesenjangan menurut ukuran koin masih terlihat ketika komposisi jenis transaksi dibuat tetap (masih terlihat, meskipun mengecil), dan apakah kesenjangan itu berubah dari waktu ke waktu (kesenjangan itu menyempit tajam sejak 2023)?
- **F11** (major, segment 19): “Prediksi yang terbukti, tetapi lebih sempit” can describe the prediction itself as narrower. The qualification concerns the scope in which it held.  
  Proposed fix: Prediksi yang terbukti, tetapi hanya dalam cakupan yang lebih sempit
- **F12** (major, segment 20): The cited title “Does anyone price in bitcoin?” lacks the required Indonesian translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Apakah ada yang menetapkan harga dalam bitcoin?]
- **F13** (critical, segment 20): “pembulatan dolar memimpin” suggests a rounding operation rather than a measured frequency of round values. “ukuran bitcoin yang lebih halus” also obscures that the second comparison uses a smaller interval to determine what counts as round in bitcoin.  
  Proposed fix: Jika kelipatan tepat 10.000 sats dijadikan tolok ukur kebulatan dalam bitcoin, di antara output bernilai kecil pada 2025 lebih banyak yang bernilai bulat dalam dolar daripada dalam bitcoin. Jika tolok ukurnya memakai interval yang lebih kecil, yaitu kelipatan 1.000 sats, nilai dalam bitcoin masih lebih sering bulat daripada nilai dalam dolar.
- **F14** (major, segment 21): “kualifikasinya” does not clearly identify a qualification that limits the claim, and “ukuran bitcoin yang lebih halus” does not identify the finer criterion for round values used in the quoted finding.  
  Proposed fix: Namun, jenis hasilnya adalah "terkonfirmasi, lebih sempit", dan batasan klaimnya tercantum dalam temuan satu kalimat: "dengan tolok ukur kebulatan dalam bitcoin yang memakai interval lebih kecil, nilai dalam bitcoin masih lebih sering bulat daripada nilai dalam dolar."
- **F15** (major, segment 23): “ukuran” can be read as size, especially just before the coin-size example. “Measures” refers to the metrics used in the analysis.  
  Proposed fix: Ambang, kelompok, tahun, dan metrik tidak diganti setelah data konfirmasi diperiksa.
- **F16** (critical, segment 24): “berkas koreksi terpisah yang menjelaskan kesalahan itu dan bukan merupakan proses ulang” says the file is not itself a process. It does not clearly preserve the disclosure that the correction is not output from rerunning the analysis.  
  Proposed fix: Keluaran asli dipublikasikan tanpa perubahan, berdampingan dengan berkas koreksi terpisah yang menjelaskan kesalahan tersebut. Berkas koreksi itu bukan hasil menjalankan ulang analisis.
- **F17** (major, segment 25): In “protokolnya sendiri, dibekukan sebelum dijalankan ... dan dilaporkan sebagai tindak lanjut,” the clauses can all attach to the protocol. The protocol is frozen before the new test is run; the test is what is reported as a follow-up.  
  Proposed fix: Setiap pertanyaan baru memiliki protokol tersendiri yang dibekukan sebelum pengujian dilakukan dan mencatat apa yang sudah terlihat dalam eksplorasi. Pengujian atas pertanyaan baru itu dilaporkan sebagai tindak lanjut, bukan sebagai pengujian awal.
- **F18** (critical, segment 26): “tidak dapat dipastikan” can imply that an answer was available but could not be confirmed with certainty. “Could not tell” means the test could not determine the answer.  
  Proposed fix: hasilnya adalah "tidak dapat ditentukan", bukan "tidak ada efek"
- **F19** (major, segment 28): “temuan yang merupakan satu-satunya percobaan yang ditampilkan” makes the finding itself an attempt. The comparison is between a finding that survived many attempts and a finding for which only one attempt was shown.  
  Proposed fix: Pembaca tidak dapat membedakan temuan yang bertahan setelah berkali-kali diuji dari temuan yang laporannya hanya memperlihatkan satu upaya pengujian.
- **F20** (major, segment 44): The cited title “What we do when a prediction turns out wrong” lacks the required Indonesian translation in square brackets.  
  Proposed fix: What we do when a prediction turns out wrong [Apa yang kami lakukan ketika sebuah prediksi ternyata salah].
- **F21** (major, segment 44): “Methods note” is the publication-type label, not part of the English title, and should use the fixed Indonesian label.  
  Proposed fix: Catatan metode.

## Could not verify

Nothing listed.
