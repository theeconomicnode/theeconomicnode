# Translation review: /id/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b6122185f411ea5050ed8367737c3940540079ff6d31212b511c6a2c6af1caa2`; 22951 tokens in, 8912 out; about $0.07.

## Verdict

Only after the fixes below. Several glossary entries can be read as specifying a different calculation, unit or classification rule from the English, and three inline formulas do not preserve the source code text.

## Findings

- **F1** (major, segment 6): “Tidak pernah diubah di tempat” reads as a restriction on where edits are made. The English says that a new definition never overwrites an existing version.  
  Proposed fix: Rumusan setiap versi ukuran tetap sama. Setiap perubahan definisi dicatat sebagai versi baru yang diberi tanggal di <a href="/methods/measures/">registri ukuran</a> kami.
- **F2** (major, segment 9): “Kata dasar” means root words or uninflected forms, not basic vocabulary. The same category is mislabeled in segments 72 and 226.  
  Proposed fix: Replace “Kata dasar” with “Kosakata dasar” in segments 9, 72 and 226, leaving the button markup unchanged.
- **F3** (major, segment 18): “Mengambil sampel ulang dari potongan-potongan sejarah” does not make clear that stretches of historical data are themselves the units being resampled.  
  Proposed fix: Dalam studi kami, interval ini adalah rentang nilai yang konsisten dengan data, yang diperoleh dengan mengambil sampel ulang berupa segmen waktu dari data historis. Ini bukan berarti ada peluang 95% bahwa nilai sebenarnya berada di dalam rentang itu.
- **F4** (major, segment 24): “Salin kutipan” suggests copying a quotation. The button copies a bibliographic citation. The same label appears in segments 39, 54, 69, 81, 95, 109, 122, 135, 150, 164, 179, 194, 208, 222, 233, 245, 257, 269, 283, 297, 309, 324 and 339.  
  Proposed fix: Use “Salin sitasi” as the visible label on each listed button. Leave its tags and data-copy attribute unchanged.
- **F5** (critical, segment 31): “Mempertahankan lajunya pada 2013–16” can mean the rate stays fixed during 2013–16. The counterfactual instead holds each band's rate at its 2013–16 level while letting the age mix change.  
  Proposed fix: Komponen penuaan saja adalah pengeluaran yang akan terlihat jika laju setiap pita usia tetap sama seperti pada 2013–16, sementara komposisi usia berubah. Komponen komposisi tetap menggunakan laju aktual tiap pita dengan komposisi usia 2013–16.
- **F6** (critical, segment 37): “Bitcoin secara keseluruhan lebih jarang berpindah” makes the overall finding specifically about frequency. “Bitcoin overall moves less” does not say that movements occur less often. The same title translation appears in segments 79, 281 and 295.  
  Proposed fix: In all four segments, use the bracketed title translation “[Koin bitcoin kecil lebih sering berpindah; secara keseluruhan, laju perpindahan bitcoin lebih rendah]”. Leave the linked English title unchanged.
- **F7** (critical, segment 61): “Logaritma natural dari harga tertinggi harian dibagi harga terendah harian” can be read as taking the logarithm of the high and then dividing by the low. The logarithm applies to the ratio.  
  Proposed fix: Hari UTC ketika logaritma natural dari rasio harga tertinggi harian terhadap harga terendah harian (Kraken XBTUSD) tidak lebih dari 0,03, sehingga harga bergerak sekitar 3% atau kurang.
- **F8** (major, segment 73): “Transaksi berikutnya” suggests the immediately following transaction. The English says any later transaction that spends the output.  
  Proposed fix: Sepotong bitcoin yang terpisah. Satu transaksi membuat koin itu, lalu transaksi lain di kemudian waktu menggunakannya secara utuh. Saldo dompet biasanya terdiri dari beberapa koin.
- **F9** (major, segment 89): The inline code changes the source literals “100,000,000” and “10,000” to “100.000.000” and “10.000”. Localized grouping is for prose; inline code must be preserved verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F10** (major, segment 96): “Perputaran jumlah” does not say what is counted and can be read as turnover by monetary amount. The measure counts coins, unlike value turnover. The accessibility label in segment 97 has the same ambiguity.  
  Proposed fix: Use “Perputaran berdasarkan jumlah koin menurut pita ukuran” as the heading, and “Tautan ke Perputaran berdasarkan jumlah koin menurut pita ukuran” in segment 97. Leave the inline anchor unchanged.
- **F11** (critical, segment 101): “Lalu dirata-ratakan menurut tahun” reads as a further averaging of the quotient. The formula in segment 103 shows that the average across years is part of the denominator.  
  Proposed fix: Pembilangnya adalah jumlah koin yang digunakan habis per tahun. Untuk penyebutnya, kami menghitung rata-rata harian jumlah koin yang belum dibelanjakan dalam pita itu untuk setiap tahun, lalu merata-ratakan angka tersebut lintas tahun.
- **F12** (critical, segment 105): “Gelombang dust dan spam menggerakkannya” can refer back to the coin, suggesting that dust and spam move coins. The limitation is that waves of dust and spam affect the measured turnover.  
  Proposed fix: Setiap koin dihitung satu kali, berapa pun nilainya. Gelombang dust dan spam memengaruhi angka perputaran ini.
- **F13** (major, segment 120): “Reset penambangan” can mean that mining itself restarts. “Bertindak berdasarkan hal itu” also points back to the reset, rather than to miners acting on the temptation. The same title translation appears in segments 133, 148, 162 and 267.  
  Proposed fix: In all five segments, use the bracketed title translation “[Pengaturan ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka bertindak karena godaan itu]”. Leave the linked English title unchanged.
- **F14** (major, segment 129): “Sebelum penjalanan konfirmasi” does not clearly identify the event before which all the rules and the effect threshold are fixed: the execution of the confirmatory test.  
  Proposed fix: Pengujian, definisi, aturan lulus/gagal, dan besaran efek terkecil yang dianggap penting ditetapkan sebelum pengujian konfirmasi dijalankan. Jika memungkinkan, catatannya diberi cap waktu di Bitcoin.
- **F15** (major, segment 188): The inline code changes “1,000” to “1.000”. Its numeric literal must match the English code.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F16** (major, segment 202): The inline code changes “10,000” to “10.000”. Its numeric literal must match the English code.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F17** (major, segment 204): “Langkahnya tetap” can mean that a procedural step stays the same. The constraint that stays fixed is the spacing between amounts that qualify. “Pada langkah 10.000 sats” has the same problem in segment 190.  
  Proposed fix: Segment 204: “Jarak antarjumlah yang memenuhi syarat tetap, sehingga kriterianya makin ketat bagi koin kecil seiring kenaikan harga.” Segment 190: “Lebih banyak koin memenuhi syarat secara kebetulan daripada jika digunakan kelipatan 10.000 sats, dan tidak ada koreksi untuk kecocokan yang terjadi secara kebetulan.”
- **F18** (major, segment 209): “Setelah dikurangi kebetulan” does not identify the quantity being subtracted. The measure subtracts an estimate of the share that qualifies by chance; it does not remove individual coins identified as chance matches. The same wording appears in segment 210.  
  Proposed fix: Use “Bulat dalam dolar (setelah dikurangi taksiran proporsi yang lolos secara kebetulan)” in the heading and after “Tautan ke” in segment 210. Leave the inline anchor unchanged.
- **F19** (critical, segment 214): “Berada dalam 1% dari” does not clearly express a tolerance on either side of a round target, and the wording permits “× 10ⁿ” to be read as applying only to 5. The rule tests the distance from each target generated by the listed multipliers.  
  Proposed fix: Koin dihitung sebagai bulat jika nilainya pada harga penutupan hari itu berselisih paling banyak 1% dari salah satu nilai acuan, yaitu 1, 2, 2,5, atau 5 yang masing-masing dikalikan dengan 10ⁿ dolar, mulai dari $0,50. Kami mengurangkan separuh proporsi koin yang nilainya berjarak 3–5% dari nilai acuan, sebagai taksiran proporsi yang lolos secara kebetulan. Koin bernilai kurang dari $0,50 tetap masuk dalam total, tetapi tidak pernah dihitung sebagai bulat.
- **F20** (critical, segment 227): “Seperseratus juta bitcoin” can be parsed as one hundredth of a million bitcoin. The denominator is one hundred million: a sat is one of that many equal parts of one bitcoin.  
  Proposed fix: Satuan kecil bitcoin: satu sat adalah satu dari seratus juta bagian yang sama besar dalam satu bitcoin.
- **F21** (critical, segment 237): In “transaksi dengan satu atau dua output yang bukan konsolidasi”, the exclusion can attach to the outputs. The definition excludes consolidation transactions, not a type of output.  
  Proposed fix: Transaksi nonkonsolidasi dengan satu atau dua output. Angka utama kami tentang jumlah bulat dihitung dari transaksi semacam ini.
- **F22** (major, segment 263): “Sebelum penjalanan konfirmasi” obscures the timing requirement: the threshold is recorded before the confirmatory test is run.  
  Proposed fix: Dicatat dalam protokol yang dibekukan sebelum pengujian konfirmasi dijalankan.
- **F23** (critical, segment 265): “Setelah kejadian” can refer to the events being studied. The disclosure is that some older protocols state the threshold after the test has already been run.  
  Proposed fix: Ambang itu mencerminkan penilaian tentang besaran efek yang dianggap penting. Beberapa protokol lama baru menyatakan ambang itu setelah pengujian dilakukan, dan mengungkapkan hal tersebut.
- **F24** (major, segment 270): “Menurut jumlah” can mean by monetary amount. The label must distinguish a count of coins from the value-based rate in segment 284. Segment 271 repeats the ambiguous label.  
  Proposed fix: Use “Laju pengeluaran berdasarkan jumlah koin (koin yang sudah ada)” in the heading and after “Tautan ke” in segment 271. Leave the inline anchor unchanged.
- **F25** (critical, segment 303): “Melewati batas” can mean the interval is above the threshold. “Crossed the bar” means the interval extends to both sides of the threshold; an interval entirely above it does not meet that unresolved condition.  
  Proposed fix: Belum terselesaikan: rentangnya terlalu lebar atau mencakup nilai di kedua sisi ambang, sehingga data tidak cukup untuk menarik kesimpulan.
- **F26** (critical, segment 305): “Kami tidak dapat memastikan” can suggest a conclusion was reached but could not be confirmed. “We could not tell” says the available data did not let the authors draw a conclusion.  
  Proposed fix: Belum terselesaikan tidak berarti tidak ada efek. Artinya, data tidak cukup untuk menarik kesimpulan.

## Could not verify

- The supplied title in segments 37, 79, 281 and 295 does not specify the measure behind “bitcoin overall moves less”. The proposed wording avoids interpreting it as a count of how often bitcoin moves.
