# Translation review: /id/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2a7baa4c6145c2b0313cb1535bd7d7679b46676bede0fc51646978e5b4873732`; 50978 tokens in, 18206 out; about $0.28.

## Verdict

Only after the fixes below. The Indonesian translation needs corrections to the headline finding, the distinction between coin movement and economic spending, the meaning of several ratios and chart labels, and the scope of the statistical bounds.

## Findings

- **F1** (critical, segment 1): “Kini kurang” can mean that large coins are now moved less often than small ones. The English says the gap narrowed, not that the ranking reversed. “BTC” also introduces an unexplained abbreviation in the standalone title.  
  Proposed fix: Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin kecil, tetapi belakangan selisihnya menyempit
- **F2** (major, segment 2): The opening question is omitted. “Berputar jauh lebih cepat” can describe speed rather than frequency, and “kesenjangannya” has no named comparison.  
  Proposed fix: Di Bitcoin, apakah ukuran koin menjadi petunjuk seberapa sering koin itu berpindah? Pada 2014–2025, koin besar berpindah jauh lebih sering daripada koin kecil, tetapi rasio frekuensinya turun dari sekitar 54 kali menjadi 6,5 kali pada 2023–25.
- **F3** (critical, segment 4): “Tetapi kini berkurang” leaves it unclear whether the frequency fell or the difference between large and small coins narrowed.  
  Proposed fix: Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin kecil, tetapi belakangan selisihnya menyempit
- **F4** (major, segment 5): “Ukuran lembar uang” points to the physical dimensions of the note. The comparison is about its denomination.  
  Proposed fix: Untuk uang tunai, pecahan uang kertas memberi petunjuk.
- **F5** (major, segment 6): “Transaksi berikutnya” implies the immediately following transaction; “a later one” can be any subsequent transaction. The movement gloss should also rule out the ordinary reading of “dibelanjakan” as a purchase.  
  Proposed fix: Bitcoin tidak tersimpan sebagai satu kesatuan. Bitcoin terbagi menjadi <a href="/glossary/#coin">koin</a> (bagian bitcoin yang terpisah). Koin adalah bitcoin yang belum dibelanjakan (artinya belum dipindahkan, bukan berarti harus dipakai untuk membayar): satu transaksi membuatnya, lalu suatu transaksi di kemudian hari menggunakan koin itu secara utuh. Koin bisa berukuran berapa pun. Ada yang sangat kecil. Ada yang sangat besar.
- **F6** (major, segment 11): The standalone finding opens with “selisihnya” before naming the comparison, and “untuk jumlah bitcoin yang sama” dangles after the last noun instead of clearly qualifying both groups.  
  Proposed fix: <b>Dalam perbandingan untuk jumlah bitcoin yang sama, selama dua belas tahun koin bitcoin besar lebih sering dibelanjakan daripada koin kecil, tetapi belakangan selisih frekuensinya menyempit.</b>
- **F7** (critical, segment 14): “39 kali lebih sering” leaves room for an additive reading, and “bitcoin per bitcoin” does not make clear that the comparison is normalized by the amount of bitcoin in each group, not made per individual coin.  
  Proposed fix: <b>Koin bitcoin besar dibelanjakan jauh lebih sering.</b> Koin adalah bitcoin yang belum dibelanjakan. Jika dibandingkan untuk jumlah bitcoin yang sama, frekuensi koin terbesar dibelanjakan adalah 39 kali frekuensi koin terkecil.
- **F8** (critical, segment 15): “54 kali lebih sering” can be read as an increment rather than a ratio, and “menjadi 6,5 kali” does not explicitly say what the second number measures.  
  Proposed fix: Pada periode awal, frekuensi koin besar dibelanjakan adalah 54 kali frekuensi koin kecil. Belakangan, rasionya menjadi 6,5 kali. Kami tidak menyertakan tahun-tahun di tengah karena kedua cara penghitungan memberi hasil berbeda untuk tahun-tahun itu.
- **F9** (critical, segment 16): “Koin besar dibelanjakan sekitar 18 kali setahun, bitcoin per bitcoin” does not clearly identify 18 as an annual rate relative to the amount in the group; it can sound like each coin was spent 18 times.  
  Proposed fix: Laju perpindahan bitcoin dari koin besar kini lebih rendah. Hingga awal Desember 2026, jumlah bitcoin yang dibelanjakan dari kelompok itu, jika dinyatakan untuk setahun, sekitar 18 kali jumlah bitcoin yang rata-rata ada dalam kelompok tersebut, seperti pada tahun-tahun belakangan.
- **F10** (major, segment 18): “Dari kedua ujung” leaves the reader guessing what the two ends are.  
  Proposed fix: Berikut ini: bagaimana perubahan pada koin besar maupun kecil mempersempit kesenjangan (<a href="#gap-two-ways">dua cara menghitungnya</a>), dan apa yang tidak dapat kita ketahui dari perubahan itu tentang para pemegang bitcoin.
- **F11** (major, segment 22): “Pemegang besar yang membelanjakan” does not identify what makes the holders large or what they are spending.  
  Proposed fix: Perpindahan koin besar tidak sama dengan pembelanjaan bitcoin oleh orang atau organisasi yang memegang bitcoin dalam jumlah besar.
- **F12** (major, segment 23): “Ukuran selembar uang kertas ditetapkan saat dicetak” can be read as a statement about the paper's physical size.  
  Proposed fix: Nilai nominal selembar uang kertas ditetapkan saat uang itu dicetak.
- **F13** (major, segment 24): The standalone chart title uses bare “koin” and can be read as referring to ordinary coins.  
  Proposed fix: Koin bitcoin besar lebih sering dibelanjakan daripada koin kecil, tetapi selisih frekuensinya menyempit
- **F14** (major, segment 25): “Berapa kali lebih sering … diestimasi dari delapan ukuran” obscures that the chart reports a ratio estimated across eight groups, not an extra number of movements.  
  Proposed fix: Rasio frekuensi koin bitcoin terbesar dan terkecil dibelanjakan, diestimasi dari delapan kelompok ukuran
- **F15** (major, segment 26): “Pembelanjaan koin … kesenjangan hasil estimasi dalam seberapa sering” is hard to parse in standalone alt text and can be read as describing purchases rather than movements.  
  Proposed fix: Dua batang menunjukkan rasio frekuensi perpindahan koin terbesar dan terkecil di Bitcoin, yang diestimasi dari delapan kelompok ukuran: sekitar 54 kali pada 2014–19 dan 6,5 kali pada 2023–25. Angka untuk 2020–22 bergantung pada cara menghitung rasio itu.
- **F16** (major, segment 29): “Pembelanjaan koin … kesenjangan hasil estimasi dalam seberapa sering” is hard to parse in standalone alt text and can be read as describing purchases rather than movements.  
  Proposed fix: Dua batang menunjukkan rasio frekuensi perpindahan koin terbesar dan terkecil di Bitcoin, yang diestimasi dari delapan kelompok ukuran: sekitar 54 kali pada 2014–19 dan 6,5 kali pada 2023–25. Angka untuk 2020–22 bergantung pada cara menghitung rasio itu.
- **F17** (critical, segment 32): “54 kali lebih sering” can be read as an increment instead of a ratio. “Garis yang melewati kedelapan ukuran” also suggests a line passing through every observed point, rather than a fit based on all eight groups.  
  Proposed fix: <b>Cara membaca ini:</b> setiap batang mewakili satu periode; makin panjang batangnya, makin besar kesenjangannya. Pada 2014–19, frekuensi bitcoin dalam koin terbesar dibelanjakan sekitar 54 kali frekuensi bitcoin dalam koin terkecil; pada 2023–25, rasionya sekitar 6,5 kali. Angka ini diestimasi dengan garis yang disesuaikan dengan data dari kedelapan kelompok ukuran, bukan hanya dari kelompok terbesar dan terkecil. Untuk 2020–22, kedua cara penghitungan memberi hasil berbeda, tetapi keduanya menunjukkan kesenjangan yang lebih kecil pada 2023–25: lihat <a href="#gap-two-ways">kesenjangan yang diukur dengan dua cara</a>.
- **F18** (major, segment 35): “Untuk jumlah bitcoin yang ada” does not say that each rate is relative to the stock of its own group.  
  Proposed fix: Rasio hasil estimasi antara laju koin terbesar dan terkecil, masing-masing dihitung terhadap jumlah bitcoin dalam kelompoknya
- **F19** (critical, segment 38): “Ukuran-ukuran koin bergerak saling mendekat” says coin sizes converged. It was the rates for those size groups that converged.  
  Proposed fix: Setelah 2022, laju perpindahan bitcoin pada berbagai ukuran koin makin mendekati satu sama lain, dan perubahan itu tidak hanya terjadi pada kelompok terbesar. Tiga perubahan terlihat antara 2014–19 dan 2023–25.
- **F20** (major, segment 39): “Dibelanjakan seperlima sampai sepertiga sesering” is an English calque that makes the fraction hard to interpret.  
  Proposed fix: Untuk koin berukuran 0,01 sampai 1 bitcoin, laju pembelanjaan pada 2023–25 turun menjadi seperlima hingga sepertiga dari laju pada 2014–19.
- **F21** (critical, segment 40): “Koin terkecil mempercepat” suggests the coins sped up in transit or actively accelerated something. The figures are annual spending frequencies.  
  Proposed fix: Koin terkecil lebih sering dibelanjakan, dari kurang dari sekali setahun menjadi sekitar dua kali setahun.
- **F22** (critical, segment 41): “Koin 100 bitcoin atau lebih turun” makes the coin group, rather than its spending rate, sound like the quantity that fell.  
  Proposed fix: Laju pembelanjaan koin terbesar juga turun. Untuk koin berukuran 100 bitcoin atau lebih, lajunya berubah dari 44 kali setahun pada 2014–19 menjadi 74 kali pada 2020–22, lalu turun menjadi 17 kali setahun.
- **F23** (major, segment 43): “Sesering belakangan ini” makes the standalone title sound as though 2026 is being compared with itself. The comparison shown is to 2023–25.  
  Proposed fix: Hingga 8 Desember 2026, koin bitcoin besar dibelanjakan sesering pada 2023–25
- **F24** (critical, segment 45): “Kami menahan data 2026” can mean the researchers withheld the data from publication, rather than setting them aside from analysis until the end.  
  Proposed fix: Kami menyisihkan data 2026 dan baru memeriksanya pada tahap akhir studi.
- **F25** (critical, segment 48): “Kami menahan data 2026” can mean the researchers withheld the data from publication, rather than setting them aside from analysis until the end.  
  Proposed fix: Kami menyisihkan data 2026 dan baru memeriksanya pada tahap akhir studi.
- **F26** (major, segment 60): “Perubahan setiap ukuran … menjadi bitcoin yang dibelanjakan dan bitcoin yang ada” can read as a conversion of the coin sizes, not a breakdown of the change into two measured components.  
  Proposed fix: Rincian sederhana perubahan pada tiap kelompok ukuran antara 2016 dan 2025, yang memisahkan perubahan jumlah bitcoin yang dibelanjakan dari perubahan jumlah bitcoin yang ada, terdapat di <a href="#alternatives">Metode dan hasil lengkap</a>.
- **F27** (major, segment 62): “Bitcoin yang ada … pada hari rata-rata” obscures that the denominator is the average of the daily bitcoin stocks.  
  Proposed fix: Kami membagi jumlah itu dengan rata-rata jumlah bitcoin harian yang ada dalam kelompok ukuran tersebut.
- **F28** (major, segment 63): “Pita ukuran” is a literal calque that does not tell general readers these are groups defined by ranges of coin size. This is where the term is introduced.  
  Proposed fix: Kami melakukan hal yang sama untuk kedelapan <a href="/glossary/#size-band">kelompok ukuran</a>.
- **F29** (critical, segment 67): “Siapa yang memiliki suatu pita ukuran atau mengapa pita itu berpindah” makes the size category itself the object of ownership and movement, obscuring the limitation about the coins within it.  
  Proposed fix: Kami tidak dapat mengatakan siapa yang memegang koin dalam suatu kelompok ukuran atau mengapa koin-koin itu berpindah, dan kami tidak berusaha mengidentifikasi siapa pun. Cara pengukuran ini menghitung setiap perpindahan koin, termasuk perpindahan antardompet milik orang atau organisasi yang sama, kembalian, dan penggabungan koin.
- **F30** (major, segment 68): “Pita dalam bitcoin” does not clearly say that the size groups are defined in bitcoin, not in dollars.  
  Proposed fix: <b>Ukuran kelompok ditetapkan dalam bitcoin, bukan dolar.</b> Karena batas kelompok ditetapkan dalam bitcoin, nilainya dalam dolar berubah banyak dari waktu ke waktu.
- **F31** (major, segment 69): The first uses of “sats” and “Lightning Network” do not name the unit or explain what the network is. The numeric equivalence alone is not a plain-language first-use gloss for sats.  
  Proposed fix: <b>Yang tidak diikutkan.</b> Koin di bawah 1.000 sats (0,00001 bitcoin) tidak diikutkan berdasarkan aturan yang ditetapkan sebelumnya. Sats adalah satuan bitcoin: satu sat adalah seperseratus juta bagian dari satu bitcoin. Pembayaran di luar catatan utama Bitcoin, misalnya melalui Lightning Network, jaringan pembayaran di luar catatan utama itu, tidak muncul satu per satu; hanya transaksi yang mendanai atau menyelesaikan pembayaran tersebut yang bisa muncul.
- **F32** (major, segment 74): “Koin terkecil mempercepat” turns higher spending frequency into an unspecified action by the coins.  
  Proposed fix: Apakah koin terkecil lebih sering berpindah setelah 2022 karena kondisi biaya memungkinkan perpindahan itu, atau karena cara koin tersebut dibuat?
- **F33** (major, segment 77): “Transaksi berikutnya” implies the next transaction, and the untranslated “unspent transaction output” leaves the technical definition inaccessible in Indonesian.  
  Proposed fix: Bitcoin yang belum dibelanjakan: sejumlah bitcoin yang dibuat oleh satu transaksi dan digunakan secara utuh oleh suatu transaksi di kemudian hari. (Istilah teknisnya adalah “output transaksi yang belum dibelanjakan”.) Saldo dompet biasanya terdiri dari beberapa koin.
- **F34** (major, segment 80): “Pemegang besar sedang membelanjakan” does not identify the amount held or what is being spent, weakening the distinction between holders and coins.  
  Proposed fix: Apakah ini berarti pemegang bitcoin dalam jumlah besar sedang membelanjakan bitcoin mereka?
- **F35** (critical, segment 83): “Hanya akan turun paling banyak 47%” adds “only” to an already qualified upper bound, and “kelompok itu dibelanjakan” blurs what is measured.  
  Proposed fix: Namun, jika koin-koin itu dikeluarkan dari penghitungan, laju pembelanjaan kelompok tersebut akan turun paling banyak 47%, kurang dari separuh yang kami tetapkan sebagai ambang.
- **F36** (critical, segment 87): “Revisi apa pun akan diterbitkan” reads as a future statement. The English states what would happen if there were a revision, not that one is expected.  
  Proposed fix: Jika ada revisi, kami akan menerbitkannya sebagai versi baru bertanggal dan tetap menyimpan versi ini.
- **F37** (critical, segment 103): “Jumlah stok akhir hari pada periode itu” does not clearly specify a sum across days. “Eksponen dari” names an exponent, not the exponential function. “Kenaikan sepanjang 2014–19” puts the rise in the baseline period rather than measuring it relative to that period. “Pergolakan pada hari yang sama” loses the specific mechanism of same-day movement.  
  Proposed fix: Use “jumlah dan nilai harian output yang dibuat dan dibelanjakan”; “Perputaran nilai = 365,25 × jumlah sats yang dibelanjakan selama periode itu ÷ penjumlahan stok akhir hari dari semua hari dalam periode tersebut”; “rasio hasil estimasi antara kelompok terbesar dan terkecil (exp(7 × kemiringan ln perputaran pada b1–b8))”; “ini membatasi penurunan tingkat perputaran pada 2020–22, bukan bagian dari kenaikan dibandingkan dengan 2014–19 yang disebabkan oleh koin-koin itu”; and “Stok dihitung pada akhir hari, sehingga perpindahan bitcoin berulang pada hari yang sama menaikkan perputaran, sedangkan koin yang lama tidak berpindah menurunkannya.”
- **F38** (critical, segment 105): “Protokol P009c menyatakan untuk dijalankan” does not clearly convey the timing requirement, and “tidak menentukan tanggal pembekuan” obscures the distinction between what the public timestamp and the internal commit document.  
  Proposed fix: Protokol P009c menetapkan bahwa pengujian harus dijalankan setelah protokol diberi cap waktu di Bitcoin. Namun, pengujian dijalankan lebih dulu dan cap waktu baru diberikan sesudahnya. Karena itu, cap waktu tersebut tidak menunjukkan kapan protokol dibekukan; waktu pembekuannya tercatat dalam commit internal.
- **F39** (major, segment 106): “Agar dihitung” can mean that smaller effects were excluded from the calculation. The English defines a decision threshold.  
  Proposed fix: “Ambang” adalah besarnya efek yang harus dicapai agar memenuhi kriteria.
- **F40** (major, segment 109): “Bootstrap blok bulanan” can suggest one-month blocks, and “pengambilan ulang” can suggest collecting data again. The method resamples three-month blocks from the existing data.  
  Proposed fix: <b>Cara membaca interval:</b> interval bootstrap berdasarkan blok bulan (blok 3 bulan dalam setiap periode, dengan 1.000 pengambilan sampel ulang) menunjukkan seberapa peka suatu angka terhadap bulan-bulan tertentu, bukan ketidakpastian akibat pengambilan sampel dari suatu populasi.
- **F41** (major, segment 113): The first standalone use of “rantai” does not say what record it refers to. “Memberi kualifikasi” can mean conferring a qualification rather than limiting the scope of a finding.  
  Proposed fix: Use “observasi menghitung apa yang tercatat di rantai blok (blockchain)” and “Status hanya berubah ketika bukti berikutnya mereplikasi, membatasi cakupan, atau bertentangan dengan suatu temuan; laporan ini tidak pernah ditulis ulang.”
- **F42** (critical, segment 117): “Dikualifikasi” can mean deemed qualified or eligible. The label means the finding is subject to a qualification.  
  Proposed fix: <b>Dengan catatan</b>
- **F43** (critical, segment 118): “4,78 kali lebih tua” can be read as an additional age rather than a ratio. “Dan 4,40 kali dalam pengiriman” then leaves the quantity implicit.  
  Proposed fix: Dengan komposisi jenis transaksi yang sama, usia koin 1.000–9.999 sats saat dibelanjakan adalah 4,78 kali usia koin 100 BTC atau lebih (interval 95% 3,91–5,99; rasio tanpa penyesuaian 13,9). Untuk pengiriman sederhana dengan satu input saja, rasionya 4,40 (2,89–7,16). Periode: 2014–2025.
- **F44** (major, segment 119): “Disesuaikan dengan konstruksi” does not identify the adjustment and can sound as though the ages were adjusted to match a physical construction.  
  Proposed fix: Setelah disesuaikan menurut komposisi jenis transaksi, rasio usia saat dibelanjakan menyempit dari 9,63 kali pada 2014–2022 menjadi 1,98 kali pada 2023–2025 (rasio 0,21, interval 95% 0,15–0,30).
- **F45** (critical, segment 120): “Dikualifikasi” mislabels the status. “Transfer layanan” can mean the transfer of a service, rather than transfers made by service operators.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">Temuan 7</a> · Interpretasi · <b>Dengan catatan</b></span><br>Transfer oleh penyedia layanan, kembalian, pemilihan koin, dan biaya merupakan mekanisme yang mungkin, tetapi tidak satu pun diuji untuk perputaran. Standardisasi menurut jenis transaksi (P009b) memperkecil rasio usia saat dibelanjakan dari 13,9 kali menjadi 4,78 kali, tetapi tidak mengidentifikasi penyebab; pemegang tidak dapat diidentifikasi.
- **F46** (major, segment 122): “Rasio perputaran atas-ke-bawah” does not identify what is at the top and bottom or which rate is divided by the other.  
  Proposed fix: Rasio perputaran kelompok koin terbesar terhadap kelompok terkecil, berdasarkan estimasi, adalah 53,9 (2014–19), 38,5 (2020–22), dan 6,5 (2023–25); maks ÷ min 8,3 (5,9–11,3).
- **F47** (critical, segment 123): “Nilai yang dibelanjakan oleh koin” makes coins the spenders. More importantly, “kenaikan sepanjang 2014–19” changes the reference period for the rise that the bound does not cover.  
  Proposed fix: <span class="fmeta"><a href="#finding-F8">Temuan 10</a> · Observasi · <b>Didukung</b></span><br>Koin yang saat dibuat berisi 10.000 BTC atau lebih menyumbang 54% dari jumlah bitcoin yang dibelanjakan dari koin 100+ BTC pada 2020–22 (usia rata-rata berbobot koin 0,7 hari). Jika koin-koin itu dikeluarkan, perputaran kelompok 100+ BTC pada 2020–22 turun paling banyak 47% (batas ini berlaku untuk tingkat perputaran pada 2020–22, bukan untuk bagian kenaikan dibandingkan dengan 2014–19 yang disebabkan oleh koin-koin itu). Pemeriksaan dengan data harian memberi 47,2%, di bawah ambang 50%, dan data tidak menetapkan batas bawah untuk penurunan itu (H3 tidak didukung).
- **F48** (critical, segment 126): “Siapa yang memiliki suatu pita ukuran atau mengapa pita itu berpindah” replaces the coins with their size category in the limitation.  
  Proposed fix: Kami tidak dapat mengatakan siapa yang memegang koin dalam suatu kelompok ukuran atau mengapa koin-koin itu berpindah, dan kami tidak berusaha mengidentifikasi siapa pun.
- **F49** (major, segment 127): “Pita dalam bitcoin” obscures what is denominated in bitcoin, and “ukuran bitcoin dari koin baru” can be read as a change in bitcoin itself rather than in the amount in a new coin.  
  Proposed fix: <b>Ukuran kelompok ditetapkan dalam bitcoin, bukan dolar.</b> Karena batas kelompok ditetapkan dalam bitcoin, nilainya dalam dolar berubah banyak dari waktu ke waktu. Perubahan harga tidak memindahkan koin yang sudah ada ke kelompok lain; untuk jumlah dolar yang sama, perubahan itu mengubah jumlah bitcoin dalam koin baru.
- **F50** (critical, segment 131): “Dibagi koin yang dibelanjakan” does not state that the divisor is the number of spent coins, not the amount of bitcoin spent. “Jenis skrip” also alters the fixed Bitcoin term “script”.  
  Proposed fix: Use “jenis script nulldata” and “<b>Usia rata-rata saat dibelanjakan A:</b> total usia dalam blok dari semua koin yang dibelanjakan selama 2014–2025, dibagi jumlah koin yang dibelanjakan, lalu dibagi 144 blok per hari.”
- **F51** (major, segment 137): “Koin yang dibuat pada 10.000 BTC” is unclear about what was measured at creation. “Menentukan waktu pembuatan ke dalam bin” also obscures the different time resolutions of the records.  
  Proposed fix: Batas untuk koin yang saat dibuat berisi 10.000 BTC atau lebih berasal dari penelusuran terpisah atas seluruh rantai blok (hingga blok 979.718). Penelusuran itu mencatat pembuatan menurut kelompok 1.000 blok dan pembelanjaan menurut bulan.
- **F52** (major, segment 143): “Transaksi berikutnya” implies the immediately following transaction, and “dengan kembalian” can sound as though each transaction necessarily gives change.  
  Proposed fix: Setiap koin dibuat oleh satu transaksi dan digunakan secara utuh oleh suatu transaksi di kemudian hari. Jika ada kembalian, kembalian itu dikirim kembali kepada pengirim sebagai koin baru.
- **F53** (critical, segment 144): “Pita itu membelanjakan” makes a size group the spender. “Pada hari rata-rata” also obscures the denominator of the study's main measure.  
  Proposed fix: Untuk setiap kelompok ukuran, kami membagi jumlah bitcoin yang dibelanjakan dari kelompok itu dalam setahun dengan rata-rata jumlah bitcoin harian yang ada di kelompok tersebut. Para peneliti menyebut ukuran ini <b><dfn>perputaran</dfn></b>. Perputaran 10 berarti jumlah bitcoin yang dibelanjakan dalam setahun adalah sepuluh kali rata-rata jumlah bitcoin harian di kelompok itu. Ini tidak berarti setiap koin berpindah sepuluh kali: satu koin hanya bisa dibelanjakan sekali, dan banyak koin tidak pernah berpindah.
- **F54** (critical, segment 145): “Akan menjadi koin yang tenang” reads as a prediction about the future rather than an expectation conditional on the cash analogy. “39 kali lebih sering” also leaves the ratio open to an additive reading.  
  Proposed fix: Use “Jika polanya sama seperti uang tunai, koin besar semestinya paling jarang berpindah. Menurut cara pengukuran ini, hasilnya tidak demikian.” and “Selama seluruh periode itu, laju pembelanjaan kedelapan kelompok meningkat sesuai urutan ukurannya: laju kelompok terbesar sekitar 39 kali laju kelompok terkecil.”
- **F55** (major, segment 169): The title uses bare “koin” and “menyempit pada” can suggest the narrowing took place within 2023–25 rather than that the gap was already narrower by that period.  
  Proposed fix: Pada 2023–25, selisih frekuensi pembelanjaan koin bitcoin besar dan kecil sudah menyempit
- **F56** (critical, segment 171): “Koin besar dan kecil jauh lebih berdekatan” suggests the coin sizes became closer, not the rates plotted on the chart.  
  Proposed fix: Grafik titik membandingkan laju perpindahan koin bitcoin per tahun untuk delapan kelompok ukuran dalam tiga periode. Laju kelompok besar dan kecil jauh lebih berdekatan pada 2023–25.
- **F57** (critical, segment 181): “Koin besar dan kecil jauh lebih berdekatan” suggests the coin sizes became closer, not the rates plotted on the chart.  
  Proposed fix: Grafik titik membandingkan laju perpindahan koin bitcoin per tahun untuk delapan kelompok ukuran dalam tiga periode. Laju kelompok besar dan kecil jauh lebih berdekatan pada 2023–25.
- **F58** (critical, segment 191): “Kedelapan ukuran berada jauh lebih berdekatan” gives the wrong quantity as converging. “Untuk jumlah bitcoin yang ada” also leaves the rate denominator unclear.  
  Proposed fix: <b>Cara membaca ini:</b> pada 2023–25 (titik yang paling tebal), laju perpindahan pada kedelapan kelompok ukuran jauh lebih berdekatan daripada sebelumnya. Setiap baris mewakili satu ukuran koin dan setiap titik satu periode. Makin ke kanan, makin sering bitcoin dibelanjakan dibandingkan dengan jumlah bitcoin yang ada dalam kelompok itu. Berdasarkan estimasi dari kedelapan kelompok, rasio antara kelompok terbesar dan terkecil turun dari sekitar 54 kali pada 2014–19 menjadi 6,5 kali pada 2023–25.
- **F59** (major, segment 202): “Nilai dalam koin berukuran itu” points to an unspecified single size. The English label applies to each size group.  
  Proposed fix: Berapa kali setahun jumlah bitcoin yang ada dalam masing-masing kelompok ukuran dibelanjakan.
- **F60** (critical, segment 205): “Garis lurus melalui ln perputaran kedelapan pita” can be read as an exact line through eight observations rather than a fitted line used to estimate the endpoint ratio.  
  Proposed fix: Statistik yang diuji adalah rasio hasil estimasi dari kelompok terkecil ke terbesar, berdasarkan garis lurus yang disesuaikan dengan nilai ln perputaran kedelapan kelompok (nomor kelompok 1 sampai 8).
- **F61** (major, segment 212): “Garis yang melewati kedelapan pita” suggests exact interpolation. The explanation depends on the fitted line reflecting all eight groups.  
  Proposed fix: … sementara perputaran kelima kelompok dari 0,001 BTC sampai 100 BTC turun. Akibatnya, garis yang diestimasi dari data kedelapan kelompok menjadi lebih landai meskipun ujung atasnya lebih tinggi.
- **F62** (critical, segment 221): “Eksponen dari” misstates the exponential function, and “berbeda ≥ 2” can be read as a difference of two units instead of a factor of two.  
  Proposed fix: H2 ketergantungan pada periode: rasio hasil estimasi antara kelompok terbesar dan terkecil (exp(7 × kemiringan ln perputaran pada b1–b8)) berbeda antarperiode dengan faktor ≥ 2, berdasarkan batas bawah interval 95% untuk rasio terbesar ÷ rasio terkecil
- **F63** (major, segment 224): “Koin yang dibuat pada 10.000 BTC atau lebih” does not clearly identify initial coin size as the exclusion criterion.  
  Proposed fix: H3 sensitivitas terhadap koin berukuran ekstrem: jika koin yang saat dibuat berisi 10.000 BTC atau lebih dikeluarkan, perputaran b8 pada 2020–22 turun ≥ 50% pada batas stok konservatif; tidak didukung jika batas lainnya pun memberi penurunan &lt; 50%
- **F64** (critical, segment 230): “Pembelanjaan oleh koin … tepat per bulan” makes coins the actors and obscures the contrast between an exact monthly spent amount and a stock known only within bounds.  
  Proposed fix: <b>Stok koin terbesar:</b> jumlah bitcoin yang dibelanjakan dari koin yang saat dibuat berisi 10.000 BTC atau lebih diketahui secara tepat untuk setiap bulan. Stoknya hanya diketahui sebagai rentang karena catatan seluruh rantai blok mencatat pembuatan menurut kelompok 1.000 blok dan pembelanjaan menurut bulan.
- **F65** (critical, segment 231): “Menulis "didukung" … dan "benar"” changes the literal values reported as having been written by the script.  
  Proposed fix: Skrip analisis kemudian menulis "supported" untuk H3 dan "true" untuk pemeriksaan sekunder.
- **F66** (major, segment 234): “Menentukan waktu pembuatan … ke awal bin” sounds like establishing an exact creation time. The bias arises because the records assign the start of the block group as the creation time.  
  Proposed fix: Catatan itu menganggap setiap koin dibuat pada awal kelompok 1.000 bloknya. Akibatnya, koin yang dibuat lalu dibelanjakan kembali dalam kelompok blok yang sama tampak berada dalam stok hingga sekitar seminggu. Ini membuat stok tampak lebih besar dan paling banyak menekan angka perputaran untuk koin yang paling cepat berpindah.
- **F67** (critical, segment 239): “Penerbitan pada blok 979.414” can refer to issuance in that block alone. The test uses cumulative issuance through that block.  
  Proposed fix: T0: stok yang direkonstruksi harus berada di antara 99,9% dan 100% dari seluruh bitcoin yang diterbitkan hingga blok 979.414, dan jumlah koin pada b1–b8 tidak boleh negatif pada hari mana pun; jika tidak, pengujian dihentikan. Pemeriksaan ini lolos (99,9996%).
- **F68** (major, segment 243): “Perputaran jumlah” can mean turnover by bitcoin amount, which would erase the distinction from value turnover in the adjacent column.  
  Proposed fix: Perputaran berdasarkan jumlah koin per tahun
- **F69** (critical, segment 272): “Kesenjangan ukuran menyusut” points to coin sizes rather than rates. “54 kali lebih sering” leaves the first ratio open to an additive reading, and “selisih antara periode tertinggi dan terendah” can be mistaken for subtraction.  
  Proposed fix: Jika dua belas tahun itu dibagi menjadi tiga periode, kesenjangan laju pembelanjaan antarkelompok ukuran menyempit tajam pada periode terakhir. Berdasarkan estimasi dari kedelapan kelompok ukuran, frekuensi bitcoin dalam koin terbesar dibelanjakan sekitar 54 kali frekuensi bitcoin dalam koin terkecil pada 2014–19. Rasionya sekitar 38 kali pada 2020–22 dan sekitar 6,5 kali pada 2023–25. Jika hanya kelompok terkecil dan terbesar yang dibandingkan, rasionya sekitar 66, 115, dan 9 kali. Urutan dua periode awal terbalik, tetapi kedua cara menunjukkan rasio yang jauh lebih kecil pada 2023–25. Bahkan setelah memperhitungkan pengaruh bulan-bulan tertentu, rasio tertinggi antarkelompok tetap sekitar 6 sampai 11 kali rasio terendah. Itu jauh di atas faktor 2 yang kami tetapkan sebelumnya sebagai ambang yang bermakna.
- **F70** (critical, segment 273): “Seperlima sampai sepertiga sesering” obscures the fraction of the previous rate. “Koin terkecil … mempercepat” and “yang terbesar … turun” make the coins or the size groups themselves sound like the quantities changing.  
  Proposed fix: Tiga perubahan terlihat antara 2014–19 dan 2023–25. Pada 2023–25, laju pembelanjaan koin 0,01 sampai 1 BTC adalah seperlima hingga sepertiga dari laju pada 2014–19. Laju untuk koin terkecil, 1.000 sampai 10.000 sats, naik dari kurang dari sekali setahun menjadi sekitar dua kali setahun. Laju untuk koin terbesar, 100 BTC atau lebih, turun menjadi 17 kali setahun, dari 44 kali pada 2014–19 dan 74 kali pada 2020–22. Ini temuan utamanya: selama 2014–2025, koin yang lebih besar dibelanjakan lebih sering, tetapi selisih frekuensinya banyak berubah dan bukan ciri tetap sistem ini.
- **F71** (critical, segment 289): “Gradien bertahan setelah konstruksi” suggests a sequence in time after the transactions were constructed. The outcome is that the gradient persisted after adjustment for transaction construction. “Sisi yang dibelanjakan” does not clearly preserve the scope restriction.  
  Proposed fix: Use “Kelas hasil yang ditetapkan sebelumnya: <b>gradien tetap terlihat setelah penyesuaian menurut jenis transaksi</b>.” and “Pemeriksaan ini hanya mencakup koin yang dibelanjakan; perputaran (arus ÷ stok), ukuran utama studi ini, tidak dihitung ulang di sini.”
- **F72** (major, segment 292): “Bawaan pemilihan koin” does not read as wallet defaults, and “batching” is left unexplained alongside consolidation, a different operation.  
  Proposed fix: Kemungkinan lain adalah pengaturan bawaan dompet untuk memilih koin dan menentukan kembalian, penggabungan beberapa pengiriman dalam satu transaksi, konsolidasi (menggabungkan banyak koin kecil menjadi satu), serta perubahan harga yang membuat jumlah dolar yang sama setara dengan jumlah bitcoin di kelompok ukuran lain.
- **F73** (critical, segment 296): “Apa yang akan diubahnya” presents the effect as future rather than conditional on the proposed explanation being right.  
  Proposed fix: Apa yang berubah jika penjelasan ini benar?
- **F74** (major, segment 297): Untranslated “batching” leaves readers without the distinction between combining several sends and consolidating coins.  
  Proposed fix: Komposisi jenis transaksi (penggabungan beberapa pengiriman dalam satu transaksi, konsolidasi, dan pengiriman sederhana)
- **F75** (major, segment 302): “Pembelanjaan oleh koin terbesar” says the coins do the spending.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan dari koin terbesar
- **F76** (major, segment 305): “Pembelanjaan oleh koin terkecil” says the coins do the spending.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan dari koin terkecil
- **F77** (major, segment 306): “Bawaan pemilihan koin dan kembalian” does not identify configurable wallet defaults.  
  Proposed fix: Pengaturan bawaan dompet untuk memilih koin dan menentukan kembalian
- **F78** (major, segment 309): “Menggeser jumlah melintasi pita bitcoin” can suggest that existing coins change groups when the price moves. The next row identifies the amount as a given dollar amount.  
  Proposed fix: Perubahan harga yang membuat jumlah dolar yang sama setara dengan jumlah bitcoin di kelompok ukuran lain
- **F79** (major, segment 316): “Studi ini juga membatasi” suggests the study restricts the contribution itself rather than placing a bound on its size.  
  Proposed fix: Studi ini juga memberi batas atas seberapa besar puncak 2020–22 bertumpu pada koin yang paling besar.
- **F80** (critical, segment 317): “Perputaran diri” does not convey internal movement; “seri full node terbuka” can describe an open node rather than public data series derived from a full node. “Dasbor berbayar tidak dicari” changes the search limitation: their contents were not searched, not that the authors did not look for the dashboards.  
  Proposed fix: Use “menggolongkan koin yang dikirim ulang dalam waktu sekitar satu jam sebagai perpindahan internal”; “menerbitkan deret data terbuka dari full node tentang lama koin tidak berpindah dan usia koin, tanpa pengelompokan menurut ukuran”; and “isi dasbor berbayar tidak ditelusuri.”
- **F81** (major, segment 318): “Kesenjangan ukuran yang kuat” sounds like a difference in the sizes of coins, rather than a large difference in rates by size.  
  Proposed fix: Laju perpindahan koin berbeda jauh menurut ukurannya, dari tahun ke tahun
- **F82** (major, segment 320): The standalone chart title uses bare “koin” and does not identify Bitcoin.  
  Proposed fix: Koin bitcoin besar paling sering dibelanjakan pada 8 dari 12 tahun
- **F83** (major, segment 342): “Kelipatan yang sama lebih cepat” is hard to read and suggests physical speed rather than a multiplicative step in the spending rate.  
  Proposed fix: Setiap tingkat warna yang lebih gelap menunjukkan bahwa laju pembelanjaan dikalikan dengan faktor yang kira-kira sama.
- **F84** (major, segment 354): “Nilai dalam koin berukuran itu” points to an unspecified single size, whereas the label applies to each size group.  
  Proposed fix: Berapa kali setahun jumlah bitcoin yang ada dalam masing-masing kelompok ukuran dibelanjakan.
- **F85** (critical, segment 359): “Lebih dari separuh pembelanjaan” can be read as a share of spending events or purchases. The finding is a share of the amount of bitcoin moved.  
  Proposed fix: Pada 2020–22, lebih dari separuh jumlah bitcoin yang dipindahkan dari koin besar berasal dari kelompok koin terbesar
- **F86** (critical, segment 360): “Semua yang dibelanjakan koin besar, menghitung koin” makes coins the spenders and suggests that the plotted share is a count of coins rather than a share of bitcoin value.  
  Proposed fix: Bagian dari jumlah bitcoin yang dipindahkan dari koin besar yang berasal dari kelompok koin terbesar; yang diamati adalah koin bitcoin, bukan orang
- **F87** (critical, segment 361): “Separuh seluruh pembelanjaan koin besar” does not distinguish a share of bitcoin value from a share of transactions or spending events.  
  Proposed fix: Tiga kolom membandingkan tiga periode. Pada 2020–22, lebih dari separuh jumlah bitcoin yang dipindahkan dari koin besar berasal dari kelompok koin terbesar. Porsinya jauh lebih kecil pada dua periode lainnya. Grafik ini mengamati koin bitcoin, bukan orang.
- **F88** (critical, segment 366): “Separuh seluruh pembelanjaan koin besar” does not distinguish a share of bitcoin value from a share of transactions or spending events.  
  Proposed fix: Tiga kolom membandingkan tiga periode. Pada 2020–22, lebih dari separuh jumlah bitcoin yang dipindahkan dari koin besar berasal dari kelompok koin terbesar. Porsinya jauh lebih kecil pada dua periode lainnya. Grafik ini mengamati koin bitcoin, bukan orang.
- **F89** (critical, segment 374): “Porsi pembelanjaan” could mean a share of spending events. The table reports a share of bitcoin value.  
  Proposed fix: Persentase jumlah bitcoin yang dibelanjakan dari koin 100+ BTC yang berasal dari koin 10.000+ BTC
- **F90** (critical, segment 382): “Ukuran-ukuran koin bergerak saling mendekat” says coin sizes converged, not that the rates for different sizes converged.  
  Proposed fix: Setelah 2022, laju perpindahan bitcoin pada berbagai ukuran koin makin mendekati satu sama lain, dan perubahan itu tidak hanya terjadi pada kelompok terbesar.
- **F91** (critical, segment 385): “Garis-garisnya bertemu” says the lines meet; they only grow closer. “Grafik lereng” is also an opaque label in standalone alt text.  
  Proposed fix: Grafik garis membandingkan laju pembelanjaan tahunan untuk tiap ukuran koin bitcoin dalam tiga periode, dihitung per bitcoin yang ada di masing-masing kelompok. Untuk koin berukuran 100 bitcoin atau lebih: 43,7, 74,4, dan 16,8 kali. Untuk koin terkecil: 0,66, 0,65, dan 1,95 kali. Garis-garisnya saling mendekat pada 2023–25.
- **F92** (critical, segment 395): “Garis-garisnya bertemu” says the lines meet; they only grow closer. “Grafik lereng” is also an opaque label in standalone alt text.  
  Proposed fix: Grafik garis membandingkan laju pembelanjaan tahunan untuk tiap ukuran koin bitcoin dalam tiga periode, dihitung per bitcoin yang ada di masing-masing kelompok. Untuk koin berukuran 100 bitcoin atau lebih: 43,7, 74,4, dan 16,8 kali. Untuk koin terkecil: 0,66, 0,65, dan 1,95 kali. Garis-garisnya saling mendekat pada 2023–25.
- **F93** (major, segment 405): “Ukuran-ukuran itu berperilaku lebih mirip” makes the size categories actors and does not name the measured rate.  
  Proposed fix: Garis yang saling mendekat menunjukkan bahwa laju pembelanjaan kelompok-kelompok itu makin mirip.
- **F94** (major, segment 416): “Nilai dalam koin berukuran itu” points to an unspecified single size, whereas the label applies to each size group.  
  Proposed fix: Berapa kali setahun jumlah bitcoin yang ada dalam masing-masing kelompok ukuran dibelanjakan.
- **F95** (critical, segment 418): “Itu menjelaskan” can turn the accounting contribution into a causal explanation. “Koin terkecil mempercepat” leaves out the rate that rose, and “ukuran menengah … berusia” assigns age to the size category rather than the spent coins.  
  Proposed fix: Use “Secara aritmetis, kenaikan stok itu menyumbang sekitar separuh atau lebih dari penurunan laju kelompok tersebut.” and “Laju pembelanjaan koin terkecil naik karena jumlah bitcoin yang dibelanjakan dari kelompok itu tumbuh lebih cepat daripada jumlah bitcoin yang ada di dalamnya. Koin juga lebih tua saat dibelanjakan: pada 2023–25, koin berukuran menengah rata-rata berusia 39 sampai 45 hari saat dibelanjakan, dibandingkan 10 sampai 25 hari pada 2014–19.”
- **F96** (critical, segment 422): “Ukuran itu berubah banyak” and “ukuran-ukuran itu berada jauh lebih berdekatan” describe changes in size. The dots show changes and convergence in spending frequency.  
  Proposed fix: <b>Selisih laju pembelanjaan koin bitcoin menurut ukurannya menyempit setelah 2022.</b> Setiap baris mewakili satu kelompok ukuran koin; setiap titik menunjukkan laju pembelanjaannya dalam satu periode. Titik yang berjauhan berarti laju kelompok itu banyak berubah. Tiap langkah pada skala menunjukkan perkalian: 1, 3, 10, 30, 100. Pada 2023–25 (titik gelap), laju antarkelompok jauh lebih berdekatan daripada sebelumnya.
- **F97** (critical, segment 423): “Tahun yang belum kami lihat” obscures that the researchers had not examined the data, and “0,24 darinya” leaves the reference level unclear in a note naming several periods.  
  Proposed fix: Titik tanpa isian menunjukkan data 2026 hingga 8 Desember yang dinyatakan sebagai laju setahun. Data itu belum kami periksa ketika pengujian ditetapkan. Pemeriksaan yang ditetapkan sebelumnya adalah apakah laju tahunan hingga 8 Desember paling banyak separuh dari laju 2020–22. Hasilnya adalah 0,24 kali laju 2020–22.
- **F98** (major, segment 425): “Saldo kerja” can be read as working capital or a work account rather than a balance kept for making payments.  
  Proposed fix: Jadi, ukuran koin saja tidak dapat dipakai untuk membedakan saldo yang disiapkan untuk pembayaran dari saldo yang disimpan sebagai tabungan. Jika analisis mengandaikan hubungan yang tetap, hasilnya akan menyesatkan.
- **F99** (major, segment 429): “Studi ini juga membatasi” suggests the study restricts the contribution itself rather than placing a bound on its size.  
  Proposed fix: Studi ini juga memberi batas atas seberapa besar puncak 2020–22 bertumpu pada koin yang paling besar.
- **F100** (critical, segment 461): “Gradien bertahan setelah konstruksi” changes the result into a temporal statement, rather than persistence after adjustment for transaction construction.  
  Proposed fix: Selesai (12 Desember 2026): gradien tetap terlihat setelah penyesuaian menurut jenis transaksi
- **F101** (major, segment 472): “Red team AI” leaves the review type in English and omits the fixed Indonesian term. The explicit distinction from peer review should remain.  
  Proposed fix: Tinjauan artefak teknis, tinjauan oleh tim merah AI (red team), dan tinjauan AI eksternal atas metode versi 1.0 (tinjauan AI, bukan tinjauan sejawat)
- **F102** (major, segment 479): The link label is untranslated and does not explain the value-based measure to an Indonesian reader.  
  Proposed fix: <a href="/methods/measures/#value-turnover-by-band">Perputaran berdasarkan nilai menurut kelompok ukuran output</a> <span class="muted">(versi 1)</span>
- **F103** (major, segment 480): The link label is untranslated and does not explain that this measure uses counts rather than bitcoin value.  
  Proposed fix: <a href="/methods/measures/#count-turnover-by-band">Perputaran berdasarkan jumlah koin menurut kelompok ukuran output</a> <span class="muted">(versi 1)</span>
- **F104** (major, segment 481): The measure name is untranslated despite being given in Indonesian in the study.  
  Proposed fix: <a href="/methods/measures/#age-at-spending">Usia rata-rata saat dibelanjakan</a> <span class="muted">(versi 1)</span>

## Could not verify

- The Indonesian headings and measure labels on pages not supplied, including exact matches at cross-page links.
- Which chart notes are reused separately and where first-use glosses appear in the rendered page and chart embeds.
- Whether “outputs” in segment 450 is a literal directory name or a section label.
- What “its batch” in segment 456 refers to; the supplied English does not identify the batch.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 98 is faithful enough to publish as a labelled translation without changes.

None.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 3, 4, 6, 14, 15, 16, 32, 38, 39, 40, 41, 43, 45, 48, 55, 60, 62, 67, 68, 69, 73, 74, 77, 83, 87, 100, 101, 103, 105, 106, 109, 113, 117, 118, 120, 122, 123, 126, 127, 128, 131, 137, 143, 144, 145, 157, 169, 171, 174, 181, 184, 191, 196, 202, 204, 205, 212, 221, 224, 230, 231, 234, 239, 243, 244, 249, 265, 272, 273, 289, 292, 296, 297, 302, 305, 306, 309, 316, 317, 319, 322, 332, 342, 347, 353, 354, 359, 360, 361, 366, 374, 382, 383, 385, 389, 395, 399, 405, 410, 416, 418, 422, 423, 425, 429, 461, 463, 465, 472, 475, 479, 480, 481] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.10.

Only after the fixes below. The translation needs to make the Bitcoin subject and the comparison clear in standalone text, distinguish turnover ratios from counts of coin movements, and preserve the methods and limitations without ambiguity.

- **F105** (major, segment 1): “Koin besar” does not name Bitcoin in the standalone title, and “selisih susut” omits the timing in “lately.”  
  Proposed fix: 2014–25: koin bitcoin besar lebih sering dibelanjakan, tetapi selisihnya menyempit belakangan ini
- **F106** (critical, segment 2): “Apakah koin bitcoin besar lebih sering dibelanjakan?” drops “than small ones.” The later figures are ratios between the two frequencies, not an unspecified difference.  
  Proposed fix: Apakah koin bitcoin besar lebih sering dibelanjakan daripada koin kecil? Ya, dari 2014 sampai 2025. Namun, menurut perkiraan kami, rasio frekuensinya turun dari 54 kali pada 2014–19 menjadi 6,5 kali pada 2023–25.
- **F107** (critical, segment 14): “39 kali lebih sering … bitcoin per bitcoin” leaves the denominator unclear and can be read as an individual coin moving repeatedly. The comparison is between spending frequencies for equal amounts of bitcoin.  
  Proposed fix: Untuk jumlah bitcoin yang sama, frekuensi pembelanjaan koin terbesar mencapai 39 kali frekuensi pembelanjaan koin terkecil yang diuji.
- **F108** (major, segment 15): “54 kali lebih sering” does not state the exact ratio unambiguously, and “kami melewati tahun-tahun di tengah” does not clearly say the middle years are excluded from this comparison.  
  Proposed fix: Pada 2014–19, frekuensi pembelanjaan koin besar diperkirakan mencapai 54 kali frekuensi koin kecil; pada 2023–25, rasionya 6,5 kali. Kami tidak menyertakan tahun-tahun di antara kedua periode itu karena kedua cara penghitungan memberikan hasil yang berbeda.
- **F109** (critical, segment 16): “Koin besar … lebih tenang” obscures what was lower, and “18 kali setahun, bitcoin per bitcoin” can be read as a movement count per coin instead of an annual rate relative to the bitcoin in that size group.  
  Proposed fix: Laju pembelanjaan koin besar juga lebih rendah pada 2026. Hingga 8 Desember, laju tahunannya sekitar 18 kali jumlah bitcoin yang ada dalam kelompok itu, mendekati laju pada 2023–25.
- **F110** (major, segment 32): “54 kali lebih sering daripada” leaves room for an additive reading. The chart gives the ratio of the two frequencies.  
  Proposed fix: Pada 2014–19, frekuensi pembelanjaan bitcoin dalam koin terbesar sekitar 54 kali frekuensi pembelanjaan bitcoin dalam koin terkecil; pada 2023–25, rasionya sekitar 6,5 kali.
- **F111** (major, segment 43): “Koin besar” does not identify Bitcoin in this standalone chart title.  
  Proposed fix: Pada 2026 hingga 8 Desember, koin bitcoin besar dibelanjakan lebih jarang daripada pada 2020–22
- **F112** (major, segment 60): “Perubahan setiap ukuran” sounds like a change in the coin sizes themselves. “Siapa yang melakukan salah satunya” also obscures the limitation: the breakdown cannot identify who spent or held the bitcoin.  
  Proposed fix: Perubahan pada tiap kelompok ukuran antara 2016 dan 2025 dirinci secara sederhana menjadi dua bagian—bitcoin yang dibelanjakan dan bitcoin yang ada dalam kelompok itu—di <a href="#alternatives">Metode dan hasil lengkap</a>. Rincian itu hanya membandingkan dua tahun, sehingga tidak menunjukkan kapan perubahan terjadi atau siapa yang membelanjakan atau memegang bitcoin tersebut.
- **F113** (major, segment 67): After “pita ukuran,” “Ukuran ini menghitung” can refer to coin size rather than the study’s measure.  
  Proposed fix: Pengukuran ini menghitung setiap perpindahan koin, termasuk perpindahan antardompet milik satu pemilik, kembalian, dan penggabungan koin.
- **F114** (major, segment 68): “Pita dalam bitcoin” and “Pita-pita itu dalam bitcoin” do not clearly say that the boundaries of the coin-size groups are defined in bitcoin.  
  Proposed fix: <b>Ukuran koin dikelompokkan berdasarkan jumlah bitcoin, bukan dolar.</b> Karena itu, nilai dalam dolar yang setara dengan tiap rentang ukuran berubah banyak dari waktu ke waktu.
- **F115** (critical, segment 69): In “satu sat adalah …; sama dengan 0,00001 bitcoin,” the implied subject of “sama dengan” is one sat. The conversion is for 1.000 sats, the exclusion threshold.  
  Proposed fix: Koin di bawah 1.000 sats (0,00001 bitcoin) tidak diikutkan berdasarkan aturan yang ditetapkan sebelumnya. Satu sat adalah seperseratus juta bagian dari satu bitcoin.
- **F116** (major, segment 77): “Unspent transaction output” leaves an ordinary technical expression untranslated, even though both “transaction” and “output” have fixed Indonesian terms.  
  Proposed fix: (Istilah teknisnya adalah “output transaksi yang belum dibelanjakan”.)
- **F117** (major, segment 103): “Jumlah harian dan nilai output” does not clearly distinguish the number of outputs from their bitcoin value.  
  Proposed fix: Dari penelusuran penuh kedua (blok 0 sampai 979.414), jumlah output dan nilainya ditabulasikan setiap hari menurut pita ukuran (b1 1.000–9.999 sats … b8 100 BTC atau lebih), baik untuk output yang dibuat maupun untuk output yang dibelanjakan.
- **F118** (critical, segment 103): “54% dari pembelanjaan b8” leaves open whether the denominator is the number of spends or the value spent. It is the value.  
  Proposed fix: (54% dari nilai bitcoin yang dibelanjakan pada b8 pada 2020–22, dengan usia rata-rata 0,7 hari)
- **F119** (major, segment 105): “Sensitivitas koin ekstrem” reads as a property of the coins. The test concerns the sensitivity of turnover to excluding those coins.  
  Proposed fix: sensitivitas perputaran terhadap pengeluaran koin berukuran ekstrem dari perhitungan tidak didukung
- **F120** (major, segment 105): “P009b (konstruksi, gradien bertahan)” does not identify what is being constructed or what the gradient survives.  
  Proposed fix: P009b (susunan transaksi, gradien tetap ada setelah penyesuaian menurut jenis transaksi)
- **F121** (major, segment 109): “Bootstrap blok bulanan” suggests one-month blocks, although the stated resampling unit is a three-month block.  
  Proposed fix: <b>Cara membaca interval:</b> interval bootstrap dengan blok 3 bulan dalam setiap periode (1.000 pengambilan sampel ulang) menggambarkan seberapa sensitif suatu angka terhadap bulan-bulan tertentu, bukan ketidakpastian akibat pengambilan sampel dari suatu populasi.
- **F122** (critical, segment 117): “Urutannya naik secara ketat” leaves the axis of increase unclear after “pada setiap tahun.” The qualification is about turnover increasing at every step in coin size within a year, not about turnover increasing over time.  
  Proposed fix: Setiap tahun, pita ukuran terkecil memiliki perputaran terendah dan perputaran pita terbesar lebih tinggi; perputaran naik pada setiap kenaikan ukuran hanya pada 2016, 2017, dan 2019 (eksploratif).
- **F123** (major, segment 122): “Rasio perputaran kelompok terbesar terhadap terkecil hasil estimasi” can be read as a comparison of the two end groups alone. The finding is the ratio read from the fit across all eight sizes.  
  Proposed fix: Rasio perputaran dari pita ukuran terbesar ke terkecil, berdasarkan garis yang dicocokkan dengan kedelapan pita, adalah 53,9 (2014–19), 38,5 (2020–22), dan 6,5 (2023–25); rasio maksimum ÷ minimum adalah 8,3 (5,9–11,3).
- **F124** (major, segment 123): “Usia rata-rata berbobot koin” can be read as weighting by how much bitcoin each coin contains. The source weights by coin, not by value.  
  Proposed fix: (usia rata-rata 0,7 hari, dengan bobot yang sama untuk setiap koin)
- **F125** (major, segment 126): “Ukuran ini menghitung” can refer to coin size, and “pita yang ramai” does not make clear that the group has a high measured turnover, not that all its coins move.  
  Proposed fix: Pengukuran ini menghitung setiap perpindahan koin, termasuk perpindahan antardompet milik satu pemilik, kembalian, dan penggabungan koin. Yang diukur adalah perpindahan koin, bukan perpindahan uang dari satu orang ke orang lain. Pita ukuran dengan perputaran tinggi tetap bisa berisi banyak koin yang tidak pernah berpindah.
- **F126** (major, segment 127): “Pita dalam bitcoin” and “pita-pita itu dalam bitcoin” obscure the distinction between fixed bitcoin size boundaries and their changing dollar equivalents.  
  Proposed fix: <b>Ukuran koin dikelompokkan berdasarkan jumlah bitcoin, bukan dolar.</b> Karena itu, nilai dalam dolar yang setara dengan tiap rentang ukuran berubah banyak dari waktu ke waktu.
- **F127** (major, segment 131): “Rasio dari rata-rata yang sama” can mean reusing the same numerical averages. The calculation uses the same method but recomputes the averages using coin counts instead of sats.  
  Proposed fix: <b>Perputaran jumlah koin (eksploratif):</b> rasio dua rata-rata yang dihitung dengan cara yang sama, tetapi menggunakan jumlah koin, bukan sats.
- **F128** (major, segment 137): “Pemeriksaan konstruksi” obscures that the check is about how transactions are put together.  
  Proposed fix: pemeriksaan atas susunan transaksi membaca setiap transaksi non-coinbase pada blok 276.000–931.000 di luar sampel eksplorasi 1 dari 100 (1.251.096.310 transaksi)
- **F129** (major, segment 145): “Semestinya menjadi koin yang tenang” can sound normative and does not clearly state the prediction about spending frequency.  
  Proposed fix: Pola pada uang tunai mengisyaratkan bahwa koin besar akan lebih jarang dibelanjakan. Menurut pengukuran ini, hasilnya tidak demikian.
- **F130** (critical, segment 145): “Sepanjang periode itu” can imply that the eight groups were in strict size order throughout the period. The English reports that ordering for the pooled period, not for each year.  
  Proposed fix: Jika seluruh periode dihitung sekaligus, perputaran kedelapan pita naik sesuai urutan ukuran: frekuensi pembelanjaan koin terbesar sekitar 39 kali frekuensi koin terkecil.
- **F131** (major, segment 169): The standalone title says “koin besar dan kecil” without identifying Bitcoin.  
  Proposed fix: Selisih frekuensi pembelanjaan koin bitcoin besar dan kecil menyempit pada 2023–25
- **F132** (major, segment 171): The standalone chart description identifies only “ukuran koin,” not Bitcoin.  
  Proposed fix: Grafik titik yang menunjukkan berapa kali setahun koin bitcoin dari masing-masing ukuran dibelanjakan, untuk delapan ukuran dalam tiga periode. Titik untuk koin besar dan kecil jauh lebih berdekatan pada 2023–25.
- **F133** (major, segment 181): The standalone chart description identifies only “ukuran koin,” not Bitcoin.  
  Proposed fix: Grafik titik yang menunjukkan berapa kali setahun koin bitcoin dari masing-masing ukuran dibelanjakan, untuk delapan ukuran dalam tiga periode. Titik untuk koin besar dan kecil jauh lebih berdekatan pada 2023–25.
- **F134** (major, segment 202): “Berapa kali setahun nilai dalam koin … dibelanjakan” can sound like a count of repeated spends rather than annual spending as a multiple of the amount present in each group.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan setahun, sebagai kelipatan jumlah bitcoin yang ada di tiap kelompok ukuran.
- **F135** (major, segment 205): “Dibaca dari bawah ke atas” sounds like an instruction to read a graph vertically rather than a comparison of the fitted values at the smallest and largest size bands.  
  Proposed fix: Statistik yang diuji adalah rasio perputaran hasil estimasi untuk pita terbesar terhadap pita terkecil. Estimasi itu diperoleh dengan mencocokkan garis lurus dengan ln perputaran kedelapan pita (nomor pita 1 sampai 8).
- **F136** (critical, segment 221): “Batas bawah 95% dari maks ÷ min” can be read as 95% of the ratio. The 95% refers to the interval whose lower bound is used.  
  Proposed fix: (batas bawah interval 95% untuk rasio maksimum ÷ minimum)
- **F137** (major, segment 224): “Sensitivitas koin ekstrem” makes the sensitivity sound like a property of the coins, not of the turnover measure when those coins are removed.  
  Proposed fix: H3 sensitivitas perputaran terhadap pengeluaran koin berukuran ekstrem dari perhitungan:
- **F138** (major, segment 230): “Berbobot koin” can suggest weighting by coin size, while “batas waktu” can suggest a deadline rather than the data cutoff.  
  Proposed fix: Usia rata-rata saat dibelanjakan adalah 31, 0,7, dan 19 hari, dengan bobot yang sama untuk setiap koin. Angka 2026 untuk koin-koin ini dalam keluaran yang dibekukan memakai batas akhir data yang tidak sama dengan batas studi, sehingga tidak digunakan.
- **F139** (critical, segment 239): “Jika tidak berhenti: lolos” can mean “if it does not stop, it passes.” The rule is to stop if either validation condition fails.  
  Proposed fix: T0: stok hasil rekonstruksi berada di antara 99,9% dan 100% dari total penerbitan hingga blok 979.414, dan tidak ada hari dengan jumlah koin negatif pada b1–b8. Jika salah satu syarat tidak terpenuhi, analisis dihentikan. T0 lolos (99,9996%).
- **F140** (critical, segment 272): “Kesenjangan antara periode tertinggi dan terendah” does not say what is highest or lowest. The 6-to-11-fold comparison is between the highest and lowest estimated turnover ratios, not between period lengths or absolute turnover levels.  
  Proposed fix: Bahkan setelah memperhitungkan pengaruh bulan-bulan tertentu terhadap estimasi dari garis itu, rasio perputaran koin terbesar terhadap terkecil pada periode dengan estimasi tertinggi tetap sekitar 6 sampai 11 kali rasio pada periode dengan estimasi terendah.
- **F141** (major, segment 289): “Gradien bertahan setelah penyesuaian konstruksi” can sound as if the transaction construction itself was changed. The check standardized the mix of transaction kinds.  
  Proposed fix: Kelas hasil yang ditetapkan sebelumnya: <b>gradien tetap ada setelah penyesuaian menurut jenis transaksi</b>.
- **F142** (major, segment 292): “Jumlah dolar yang sama masuk ke pita bitcoin lain” makes a dollar amount sound like a member of a bitcoin size group. The mechanism concerns the sizes of new coins, not existing coins changing groups.  
  Proposed fix: serta perubahan harga yang dapat membuat koin baru dengan nilai yang sama dalam dolar masuk ke kelompok ukuran yang berbeda, meskipun batas setiap kelompok tetap dalam bitcoin
- **F143** (major, segment 309): “Jumlah dolar yang sama masuk ke pita bitcoin lain” obscures what is grouped: the bitcoin amount in a newly created coin, not the dollar amount itself.  
  Proposed fix: Perubahan harga yang membuat koin baru dengan nilai yang sama dalam dolar masuk ke kelompok ukuran yang berbeda tanpa mengubah batas kelompok dalam bitcoin
- **F144** (major, segment 317): “Pembelanjaan on-chain mentah” sounds like raw purchases rather than unadjusted data on recorded coin movements; “on-chain” also departs from the fixed Indonesian wording.  
  Proposed fix: Data mentah tentang bitcoin yang dibelanjakan di rantai mencakup perpindahan internal oleh operator:
- **F145** (major, segment 319): “Yang paling tenang” and “pita yang paling ramai” obscure the annual ranking by turnover.  
  Proposed fix: Arahnya sama setiap tahun: dari 2014 sampai 2025, koin terkecil yang kami uji memiliki perputaran terendah setiap tahun. Kami tidak menguji apakah beberapa tahun yang tidak biasa menentukan besarnya kesenjangan. Pita koin 100 BTC atau lebih memiliki perputaran tertinggi pada 8 dari 12 tahun dan tidak pernah berada di bawah peringkat ketiga.
- **F146** (critical, segment 319): “Konstruksi menyebabkan bagian mana pun dari kesenjangan” leaves the causal limitation opaque: standardizing transaction kinds did not show that transaction construction explains any of the turnover gap.  
  Proposed fix: Hasil itu tidak menunjukkan bahwa cara transaksi disusun menyebabkan bagian apa pun dari kesenjangan frekuensi pembelanjaan antarkelompok ukuran.
- **F147** (major, segment 354): “Berapa kali setahun nilai dalam koin … dibelanjakan” can be read as a count of repeated spends. The unit is annual spending relative to the bitcoin present in each group.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan setahun, sebagai kelipatan jumlah bitcoin yang ada di tiap kelompok ukuran.
- **F148** (critical, segment 360): “Koin terbesar sebagai porsi dari seluruh bitcoin” mixes coins in the numerator with bitcoin value in the denominator. Both parts of the share are measured in bitcoin.  
  Proposed fix: Porsi bitcoin yang dibelanjakan dari koin bitcoin besar yang berasal dari koin berukuran paling besar. Yang diukur adalah perpindahan koin, bukan aktivitas orang.
- **F149** (major, segment 361): “Jauh lebih sedikit” can refer to a lower absolute amount instead of a smaller share, and the standalone alt text does not identify the coins as Bitcoin coins.  
  Proposed fix: Tiga kolom membandingkan tiga periode. Pada 2020–22, koin bitcoin berukuran paling besar menyumbang lebih dari separuh bitcoin yang dibelanjakan dari koin besar. Porsinya jauh lebih kecil pada dua periode lain. Yang diukur adalah perpindahan koin, bukan aktivitas orang.
- **F150** (major, segment 366): “Jauh lebih sedikit” can refer to a lower absolute amount instead of a smaller share, and the standalone alt text does not identify the coins as Bitcoin coins.  
  Proposed fix: Tiga kolom membandingkan tiga periode. Pada 2020–22, koin bitcoin berukuran paling besar menyumbang lebih dari separuh bitcoin yang dibelanjakan dari koin besar. Porsinya jauh lebih kecil pada dua periode lain. Yang diukur adalah perpindahan koin, bukan aktivitas orang.
- **F151** (major, segment 416): “Berapa kali setahun nilai dalam koin … dibelanjakan” can be read as a count of repeated spends. The unit is annual spending relative to the bitcoin present in each group.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan setahun, sebagai kelipatan jumlah bitcoin yang ada di tiap kelompok ukuran.
- **F152** (major, segment 418): “Memperlambat ukuran menengah dan teratas” makes the sizes themselves sound slower. “Jumlah yang ada” later leaves room to read the stock increase as a rise in the number of coins rather than in the amount of bitcoin.  
  Proposed fix: Laju pembelanjaan turun dengan cara yang berbeda pada kelompok koin berukuran menengah dan terbesar. Kami menguraikan perubahan pada tiap kelompok ukuran antara 2016 dan 2025 menjadi dua komponen: jumlah bitcoin yang dibelanjakan dan jumlah bitcoin yang ada dalam kelompok itu. … Untuk koin 0,001 sampai 1 BTC, jumlah bitcoin yang ada meningkat menjadi sekitar 2,7 hingga 4,6 kali jumlah awal.
- **F153** (major, segment 422): “Kesenjangan ukuran menyempit” can say the coin sizes themselves converged. The chart shows that their spending frequencies converged.  
  Proposed fix: <b>Selisih frekuensi pembelanjaan antarkelompok ukuran koin bitcoin menyempit setelah 2022.</b>
- **F154** (major, segment 423): “Titik kosong” can mean a missing observation, rather than a hollow marker. “Tahun yang belum kami lihat” also obscures what was held back: the 2026 data.  
  Proposed fix: Titik tanpa isian menunjukkan laju berdasarkan data 2026 hingga 8 Desember, yang disetarakan dengan laju setahun penuh. Kami belum melihat data 2026 ketika pengujian ditetapkan.
- **F155** (major, segment 425): “Entitas terestimasi” does not clearly convey that the entities were inferred rather than directly observed. That distinction matters to the contrast with this study’s coin-size analysis.  
  Proposed fix: menemukan bahwa kelompok yang diperkirakan sebagai satu entitas memindahkan koinnya lebih cepat jika memegang lebih banyak koin.
- **F156** (major, segment 461): “Setelah penyesuaian konstruksi” sounds like a change to the construction itself, not a check that standardizes the mix of transaction kinds.  
  Proposed fix: Selesai (12 Desember 2026): gradien tetap ada setelah penyesuaian menurut jenis transaksi
- **F157** (major, segment 480): “Perputaran jumlah” does not distinguish an output count from an amount of bitcoin, the distinction between this measure and the preceding value-turnover measure.  
  Proposed fix: <a href="/methods/measures/#count-turnover-by-band">Perputaran berdasarkan jumlah output menurut pita ukuran output</a> <span class="muted">(versi 1)</span>

## Minimal-diff review, 2027-01-01

Segments [435, 436] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fixes below. Both segments must distinguish the first run of a test from the first test so that the timestamp is compared with the correct event.

- **F158** (critical, segment 435): “pengujian pertama” means “the first test.” In the English, “first” refers to the run, not to the test itself. The label therefore changes the reference event for the timestamp comparison.  
  Proposed fix: Cap waktu dibandingkan dengan pelaksanaan pertama pengujian
- **F159** (critical, segment 436): “Sebelum pengujian pertama” says the timestamp came before the first test, rather than before the first run of the test. This changes what the timing statement refers to.  
  Proposed fix: Sebelum pelaksanaan pertama pengujian
