# Translation review: /id/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a9981f088abb0a0ed4aab0d3d18e834151c964d65a2c472480bd742c5c8fb26b`; 15613 tokens in, 9134 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to distinguish on-chain movement from payment, preserve the scope of the fee and timing comparisons, and state the untested explanations and model results with the same qualifications as the English.

## Findings

- **F1** (critical, segment 11): “Apa yang tidak dapat disampaikannya kepada Anda” sounds like a limit on what the study can communicate. The English means a limit on what can be learned from the study.  
  Proposed fix: lalu menjelaskan temuannya dan apa yang tidak dapat diketahui dari studi itu.
- **F2** (major, segment 37): “Pada satu ukuran langkah” and “pada langkah yang lebih halus” do not tell a standalone reader what varies: the spacing between the round amounts being compared.  
  Proposed fix: Pada 2025, dengan satu pilihan jarak antarangka bulat, jumlah yang bulat dalam dolar AS lebih sering muncul daripada jumlah yang bulat dalam bitcoin; dengan jarak yang lebih rapat, kebalikannya.
- **F3** (major, segment 39): “Kini lebih sering atau jarang” does not explicitly compare both directions with the past and takes the English “more or less” to mean frequency alone. This is also the first use of “dibelanjakan,” without the required gloss distinguishing movement from payment.  
  Proposed fix: Apakah aktivitas membelanjakan bitcoin kini lebih tinggi atau lebih rendah daripada dulu? Di sini, “dibelanjakan” berarti dipindahkan di jaringan Bitcoin, tidak harus sebagai pembayaran.
- **F4** (major, segment 40): The first use of “koin kecil” does not define a coin as a separate piece of bitcoin. Without the gloss, readers can mistake the pieces counted in the first comparison for the quantity of bitcoin in the second.  
  Proposed fix: Pada 2023–25, koin bitcoin bernilai kecil (koin adalah potongan bitcoin yang terpisah) lebih sering dibelanjakan daripada koin dengan usia yang sama pada 2013–16, sementara dari jumlah bitcoin yang sudah ada, bagian yang dibelanjakan lebih kecil; alasannya belum jelas.
- **F5** (critical, segment 42): “Untuk jumlah bitcoin yang sama” can be read as saying the individual coins had the same value. The comparison is between groups with equal total amounts of bitcoin.  
  Proposed fix: Belakangan selisihnya menyusut, tetapi selama dua belas tahun koin bitcoin bernilai besar lebih sering dibelanjakan daripada koin bernilai kecil jika kedua kelompok dibandingkan dengan jumlah total bitcoin yang sama.
- **F6** (major, segment 48): “Pola waktu blok, atau pola waktu yang tertulis pada blok” does not clearly distinguish the intervals between blocks from the times written on them. The wording should also make clear that the size qualification applies to both.  
  Proposed fix: Dalam 235 periode dua minggu Bitcoin, rata-rata di seluruh jaringan tidak menunjukkan pola yang cukup besar untuk dianggap berarti, baik pada jeda antarblok maupun pada waktu yang tercantum pada blok.
- **F7** (major, segment 54): “Kepemilikan” means ownership. “Holding” here is possession or control, which does not establish who owns the bitcoin.  
  Proposed fix: Penguasaan dan kustodi
- **F8** (major, segment 56): “Pengunci” can read as a locking device. The finding is about visible locking rules that list several keys; the same concept is already rendered as “aturan penguncian” in the question.  
  Proposed fix: Pada 2017–25 di jaringan Bitcoin, di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, aturan penguncian yang mencantumkan beberapa kunci terlihat lebih dari empat kali sesering pada koin bernilai menengah dibandingkan pada koin bernilai sangat kecil; sebagian aturan semacam itu mungkin tidak terlihat.
- **F9** (critical, segment 57): “Porsi biaya yang tidak sebanding” can mean a disproportionately small or large share; “outsized” specifies a larger share. “Menanggung” also suggests the bitcoin itself bears the expense rather than having fees assigned to it.  
  Proposed fix: Apakah porsi biaya yang dialokasikan ke potongan kecil bitcoin jauh lebih besar daripada porsi potongan itu dari seluruh bitcoin?
- **F10** (major, segment 59): “Apakah biayanya” can be read as asking about a charge for the signatures themselves. The question compares the fee cost of spending the tiny coins under new signatures with the value those coins contain.  
  Proposed fix: Jika tanda tangan baru digunakan di Bitcoin, apakah biaya untuk membelanjakan koin bernilai sangat kecil akan melebihi nilai bitcoin yang termuat di dalamnya?
- **F11** (major, segment 65): “Kelompok ukuran dolar” obscures the basis for grouping: ranges of monetary value in dollars, applied here to entire transactions.  
  Proposed fix: Studi tentang biaya menggunakan rentang nilai dalam dolar yang sama, tetapi menerapkannya pada transaksi utuh.
- **F12** (critical, segment 65): “Yang tidak diuji oleh kedua studi” can mean that the two studies did not both test the explanation, leaving open whether one did. The English explicitly says neither did.  
  Proposed fix: Hal itu berkaitan dengan kemungkinan penjelasan lain atas hasil studi ini: pembayaran bernilai kecil mungkin beralih ke luar jaringan Bitcoin ketika biaya naik. Tak satu pun dari kedua studi itu menguji kemungkinan tersebut.
- **F13** (major, segment 68): “Periode kesulitan” and “pada saat penyetelan ulang” leave unclear what is reset: Bitcoin's mining difficulty, not the blocks or the table. “Stempel waktu” also departs from the fixed term “cap waktu.”  
  Proposed fix: Menggunakan kembali tabel blok yang mula-mula dikumpulkan untuk studi tentang biaya dan pasokan blok: blok dan periode dua minggu yang sama, kali ini diperiksa untuk melihat apakah terjadi perlambatan dan pergeseran cap waktu saat tingkat kesulitan penambangan disetel ulang.
- **F14** (critical, segment 69): “Pembelanjaan tambahan” sounds like additional expenditure, rather than a count of spends above the expected count. “Tidak pada keduanya” can also mean “not at both,” whereas “at neither” rules out each of the two timings.  
  Proposed fix: Dulu, di jaringan Bitcoin, jumlah koin yang dibelanjakan sekitar satu jam, atau enam blok, setelah koin itu tercatat masuk melebihi perkiraan. Ketika enam blok membutuhkan waktu lebih dari satu jam, apakah jumlah koin yang dibelanjakan masih melebihi perkiraan? Jika ya, apakah kelebihan itu muncul setelah enam blok, setelah satu jam, atau tidak pada salah satu pun dari kedua patokan itu?
- **F15** (major, segment 70): “Dibelanjakan lebih cepat” can be read as faster transaction processing. “Spent sooner” asks whether less time elapses between creation and spending.  
  Proposed fix: Apakah selang waktu dari pembuatan hingga pembelanjaan lebih singkat untuk koin yang nilainya saat dibuat bulat dalam dolar AS daripada untuk koin yang nilainya tidak bulat?
- **F16** (critical, segment 72): “Tanda tangan baru yang paling ringan akan membuat” leaves the condition implicit and can read as a forecast. The English gives a conditional result under the fixed-fee model, and compares the cost of spending each coin with what it contains.  
  Proposed fix: Jika tanda tangan baru yang paling ringan digunakan dalam model dengan satu tarif biaya tetap, biaya untuk membelanjakan masing-masing dari hampir separuh koin Bitcoin—semuanya bernilai sangat kecil—akan melebihi nilai bitcoin yang termuat di dalamnya.
- **F17** (major, segment 75): “Lebih banyak jatuh pada angka dolar AS bulat daripada pada jumlah di sebelahnya” obscures the comparison: the observed dollar values occurred more often at round figures than at nearby dollar values.  
  Proposed fix: Studi itu menemukan bahwa jumlah bitcoin yang diamati secara terpisah dan bernilai di bawah $10.000 lebih sering bernilai tepat pada angka bulat dalam dolar AS daripada pada nilai dolar di sekitarnya.
- **F18** (critical, segment 76): “Pembayaran rutin tetap dalam dolar atau dalam bitcoin” can mean that payments continue to be made in one currency. The open question is whether the amount stays unchanged when expressed in dollars or in bitcoin as the price moves.  
  Proposed fix: Studi pertama belum menjawab apakah, ketika harga berubah, jumlah pembayaran berulang tetap sama jika dinyatakan dalam dolar atau jika dinyatakan dalam bitcoin.
- **F19** (major, segment 77): “Kelas ukuran dolar pada penutupan harian yang sama dengan studi” can attach “yang sama” to the daily close rather than the value bands, and “ukuran dolar” does not clearly denote ranges of monetary value.  
  Proposed fix: Menggunakan rentang nilai dalam dolar yang sama dengan studi tentang jumlah bulat, berdasarkan harga penutupan harian. Di sini, rentang itu diterapkan pada transaksi utuh untuk mengukur bagian nilai setiap transaksi yang terserap oleh biaya.
- **F20** (major, segment 79): “Jumlah dolar bulat berada dalam transaksi” can imply that the transactions contain dollars. The English asks about amounts whose values in dollars are round.  
  Proposed fix: Apakah jumlah yang nilainya bulat dalam dolar terdapat dalam transaksi yang porsi biayanya terhadap nilai total lebih besar daripada pada transaksi lain dengan nilai total yang sama?
- **F21** (major, segment 80): In “aktivitas di rantai bernilai dolar kecil,” the value descriptor can attach to the chain rather than the activity. The bare first use of “rantai” also lacks the required blockchain gloss.  
  Proposed fix: Ketika blok datang lebih lambat dan biaya lebih tinggi, apakah tingkat aktivitas bernilai kecil dalam dolar di rantai blok (blockchain) lebih rendah setahun kemudian dibandingkan pada saat itu?

## Could not verify

Nothing listed.
