# Translation review: /id/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f34910f046d471c8533b189c96d3f8b27b008dcfac221342e4cab941f9d75c32`; 35958 tokens in, 10987 out; about $0.09.

## Verdict

Only after the fixes below. Several passages confuse differences in coin turnover with differences in coin size, obscure how the turnover ratios were calculated, or fail to preserve a unit, test condition, or limitation.

## Findings

- **F1** (major, segment 1): “Koin besar” omits “bitcoin” from the standalone title, leaving the kind of coin unspecified.  
  Proposed fix: Koin bitcoin besar bergerak lebih cepat, tetapi selisihnya menyempit
- **F2** (critical, segment 2): “Memprediksi geraknya” loses the question about how often a bitcoin coin moves, and “berputar lebih cepat” drops the magnitude qualifier “far.”  
  Proposed fix: Apakah ukuran koin bitcoin memprediksi seberapa sering koin itu berpindah? Perputaran koin besar jauh lebih cepat pada 2014–2025, tetapi rasionya turun dari sekitar 54 kali menjadi 6,5 kali pada 2023–25.
- **F3** (critical, segment 11): “Seperseratus juta dari satu bitcoin” can be read as one hundredth of a million bitcoin, rather than one part in a hundred million of one bitcoin.  
  Proposed fix: (Satu sat adalah satu dari seratus juta bagian yang sama dari satu bitcoin.)
- **F4** (major, segment 23): “Bagian tengah melambat, selisih menutup” leaves both referents unclear and can suggest the gap disappeared rather than narrowed.  
  Proposed fix: Tahun demi tahun: perputaran koin berukuran menengah melambat, selisih perputaran menyempit
- **F5** (major, segment 49): “Kira-kira kelipatan yang sama lebih cepat” makes it unclear that equal steps in shade denote approximately equal multiplicative increases in turnover.  
  Proposed fix: Setiap kenaikan satu tingkat ke warna yang lebih gelap menunjukkan bahwa laju perputaran naik dengan faktor yang kurang lebih sama.
- **F6** (critical, segment 53): “Selisih ukuran menyusut” makes the coin sizes themselves sound closer. “Selisih antara periode tertinggi dan terendah” also leaves unclear that 6 to 11 is the ratio of the largest period-specific turnover gap to the smallest.  
  Proposed fix: Jika dua belas tahun itu dibagi menjadi tiga periode, kesenjangan laju perputaran antarukuran koin menyempit tajam pada periode terakhir. Jika kedelapan kelompok ukuran diperhitungkan, bitcoin dalam koin terbesar dibelanjakan dengan laju sekitar 54 kali laju bitcoin dalam koin terkecil pada 2014–19. Rasionya sekitar 38 kali pada 2020–22 dan sekitar 6,5 kali pada 2023–25. Jika hanya kelompok terkecil dan terbesar yang dibandingkan, rasionya sekitar 66, 115, dan 9 kali: urutan dua periode awal terbalik, tetapi dengan kedua cara pengukuran, kesenjangannya jauh lebih kecil pada 2023–25. Bahkan setelah memperhitungkan seberapa besar pengaruh bulan-bulan tertentu terhadap angka-angka ini, kesenjangan terbesar di antara ketiga periode tetap sekitar 6 hingga 11 kali kesenjangan terkecil. Itu jauh di atas faktor 2 yang sebelumnya kami tetapkan sebagai ambang yang bermakna.
- **F7** (critical, segment 54): “Selisih ukuran menyempit” says the difference in size narrowed rather than the difference in turnover across size bands.  
  Proposed fix: Kesenjangan laju perputaran antarukuran koin menyempit setelah 2022
- **F8** (critical, segment 76): “Selisih ukuran bukanlah ciri tetap” makes the main conclusion about the difference in coin sizes rather than how much more often larger coins were spent.  
  Proposed fix: Namun, seberapa besar perbedaan laju pembelanjaannya berubah tajam, sehingga kesenjangan laju perputaran antarukuran koin bukanlah ciri tetap sistem ini.
- **F9** (critical, segment 93): “Catatan bertanggal mingguan dan bulanan” can mean records issued weekly and monthly. The limitation is that the records date events only at week and month resolution.  
  Proposed fix: Untuk koin yang dibelanjakan kembali dalam hitungan jam, stok bitcoinnya sulit ditentukan karena catatan kami hanya mencatat waktu pada tingkat minggu dan bulan.
- **F10** (major, segment 95): “Ukuran-ukuran koin bergerak saling mendekat” suggests the coin sizes themselves changed. It is the turnover rates that converged, and not just in the largest bands.  
  Proposed fix: Setelah 2022, laju perputaran antarukuran koin makin mendekati satu sama lain, bukan hanya pada kelompok ukuran terbesar.
- **F11** (major, segment 96): “Koin besar dan kecil saling mendekat” suggests that coins or their sizes came closer together, rather than that their turnover rates converged.  
  Proposed fix: Laju perputaran koin besar dan kecil makin mendekati satu sama lain
- **F12** (major, segment 98): “Rasio kelompok terbesar terhadap terkecil menurut garis terpasang” does not clearly distinguish the modeled turnover ratio from the observed ratio of the two end bands.  
  Proposed fix: Garis-garisnya saling mendekat pada 2023-25: rasio laju perputaran kelompok terbesar terhadap kelompok terkecil, yang diestimasi dari garis regresi untuk kedelapan kelompok, berturut-turut 54 kali, 38 kali, dan 6,5 kali.
- **F13** (major, segment 107): “Menurut garis terpasang” obscures that these figures are estimated from a fitted line, not calculated directly from the two end bands.  
  Proposed fix: Rasio laju perputaran kelompok terbesar terhadap kelompok terkecil, diestimasi dari garis regresi untuk kedelapan kelompok: 54× pada 2014–19, 38× pada 2020–22, 6,5× pada 2023–25.
- **F14** (major, segment 108): “Rasio kelompok terbesar terhadap terkecil menurut garis terpasang” does not clearly distinguish the modeled turnover ratio from the observed ratio of the two end bands.  
  Proposed fix: Garis-garisnya saling mendekat pada 2023-25: rasio laju perputaran kelompok terbesar terhadap kelompok terkecil, yang diestimasi dari garis regresi untuk kedelapan kelompok, berturut-turut 54 kali, 38 kali, dan 6,5 kali.
- **F15** (major, segment 117): “Menurut garis terpasang” obscures that these figures are estimated from a fitted line, not calculated directly from the two end bands.  
  Proposed fix: Rasio laju perputaran kelompok terbesar terhadap kelompok terkecil, diestimasi dari garis regresi untuk kedelapan kelompok: 54×, 38×, 6,5×.
- **F16** (critical, segment 140): “Atau lebih banyak bitcoin mengendap” no longer explicitly marks the third explanation as a possibility, unlike “could have settled.”  
  Proposed fix: Atau, mungkin lebih banyak bitcoin tersimpan dalam koin berukuran menengah tanpa ada perubahan dalam seberapa sering orang membelanjakan bitcoin.
- **F17** (major, segment 141): “Pengelompokan transaksi (batching)” suggests grouping existing transactions, rather than combining multiple payments in one transaction.  
  Proposed fix: penggabungan beberapa pembayaran dalam satu transaksi (batching)
- **F18** (major, segment 144): “Studi kami adalah tampilan menurut ukuran koin” reads like a description of a display, obscuring the contrast between studying holders and studying coin sizes.  
  Proposed fix: Temuan itu menyangkut pemegang, bukan ukuran koin; studi kami menelaah Bitcoin menurut ukuran koin sepanjang sejarahnya.
- **F19** (critical, segment 146): “Melaporkan selisih ukuran” makes the original figure sound like a difference in coin size. “Ledakan koin yang sangat besar” suggests a surge in coins rather than a surge in spending them shortly after creation.  
  Proposed fix: Awalnya kami melaporkan kesenjangan laju perputaran antarukuran koin sebagai satu angka untuk 2014 hingga 2025. Analisis per periode menunjukkan bahwa kesenjangan itu sendiri berubah. Kesenjangannya sangat besar sebelum 2023 dan jauh lebih kecil sejak itu. Pada periode tersibuk bagi kelompok koin terbesar, terjadi lonjakan pembelanjaan koin yang sangat besar tak lama setelah koin-koin itu dibuat.
- **F20** (critical, segment 147): “Selisih ukuran menyempit” names the wrong quantity, and “membatasi seberapa besar” reads as imposing a limit on the contribution rather than estimating a bound on it.  
  Proposed fix: Studi ini menunjukkan bahwa kesenjangan laju perputaran antarukuran koin menyempit tajam pada 2023–25. Studi ini juga menetapkan batas atas bagi besarnya kontribusi koin yang paling besar terhadap puncak 2020–22.
- **F21** (major, segment 155): The key technical definition is left entirely in English as “unspent transaction output,” rather than explaining it in Indonesian with the glossary terms “output” and “transaksi.”  
  Proposed fix: (Secara teknis, “output transaksi yang belum dibelanjakan”.)
- **F22** (critical, segment 160): “Koin 10.000 BTC” can read as coins worth exactly 10,000 BTC. The question refers back to the previously defined group of coins worth 10,000 BTC or more.  
  Proposed fix: Apakah koin-koin bernilai 10.000 BTC atau lebih itu tidak penting?
- **F23** (critical, segment 183): “Jumlah stok akhir hari pada periode itu” can mean the stock level rather than the sum of all daily stock levels. The denominator explicitly sums the end-of-day stock over the period.  
  Proposed fix: Perputaran nilai = 365,25 × sats yang dibelanjakan dalam suatu periode ÷ hasil penjumlahan stok akhir hari untuk semua hari dalam periode itu.
- **F24** (major, segment 183): “Rasio kelompok terbesar terhadap terkecil menurut garis terpasang” obscures the distinction between the fitted turnover ratio in H2 and the observed end-band ratios reported separately.  
  Proposed fix: H2 rasio laju perputaran kelompok terbesar terhadap kelompok terkecil yang diestimasi dari garis regresi (exp dari 7 × kemiringan garis regresi ln perputaran untuk kelompok b1–b8)
- **F25** (major, segment 186): “Wilayah: Struktur moneter” sounds like a geographic label. “Territory” here identifies the study's subject area.  
  Proposed fix: Bidang: Struktur moneter
- **F26** (major, segment 191): “Memberi catatan” suggests that adding a comment can change a finding's status. The English says later evidence must qualify the finding itself.  
  Proposed fix: Status hanya berubah jika bukti yang muncul kemudian mereplikasi temuan, menunjukkan batas keberlakuannya, atau bertentangan dengannya; laporan ini tidak pernah ditulis ulang.
- **F27** (major, segment 200): “Menurut garis terpasang” does not clearly identify the reported ratio as the estimate from fitting across the size bands rather than the raw end-band comparison.  
  Proposed fix: Rasio perputaran kelompok terbesar terhadap kelompok terkecil, yang diestimasi dari garis regresi untuk kedelapan kelompok, adalah 53,9 (2014–19), 38,5 (2020–22), dan 6,5 (2023–25); maks ÷ min 8,3 (5,9–11,3).
- **F28** (critical, segment 201): “54% nilai yang dibelanjakan dari 100+ BTC” leaves it unclear that the denominator is the total spent value from the coin band of 100 BTC or more.  
  Proposed fix: Koin yang bernilai 10.000 BTC atau lebih saat dibuat menyumbang 54% dari total nilai yang dibelanjakan dari kelompok koin 100 BTC atau lebih pada 2020–22
- **F29** (major, segment 231): “Rasio kelompok terbesar terhadap terkecil menurut garis terpasang” obscures which statistic H2 tests. It is the fitted turnover ratio, not the division of the two observed end-band rates.  
  Proposed fix: H2 ketergantungan era: rasio laju perputaran kelompok terbesar terhadap kelompok terkecil yang diestimasi dari garis regresi (exp dari 7 × kemiringan garis regresi ln perputaran untuk kelompok b1–b8) berbeda dengan faktor ≥ 2 antarperiode (batas bawah interval 95% untuk maks ÷ min)
- **F30** (major, segment 240): “Pembelanjaan oleh koin ... tepat menurut bulan; stoknya hanya diketahui dalam batas” does not clearly convey the contrast: monthly spending totals are known exactly, whereas the stock can only be bounded.  
  Proposed fix: <b>Stok koin terbesar:</b> jumlah yang dibelanjakan dari koin yang bernilai 10.000 BTC atau lebih saat dibuat diketahui secara pasti untuk setiap bulan; stoknya hanya dapat dibatasi, karena catatan seluruh blockchain hanya menunjukkan rentang 1.000 blok untuk waktu pembuatan dan bulan untuk waktu pembelanjaan.
- **F31** (critical, segment 242): “Tinjauan eksternal” presents the post-run check as an external review. If “outside review” means that the check was performed outside the review process, the translation reverses the disclosure. The English parenthetical is ambiguous in isolation.  
  Proposed fix: <b>Pemeriksaan batas setelah pengujian (di luar proses tinjauan):</b>
- **F32** (major, segment 243): “Rata-rata kepemilikan tahunan” and “membobot kepemilikan” can be read as measuring ownership rather than the amount of bitcoin held. The two methods weight stock differently.  
  Proposed fix: <b>Rumus perputaran:</b> P09 menghitung rata-rata dari dua belas nilai rata-rata stok tahunan dengan bobot yang sama; P009c membobot stok menurut hari kalender.
- **F33** (critical, segment 248): “Rasio rata-rata,” used twice, can mean an average ratio. The definition specifies a ratio of two means, explicitly contrasted with averaging the yearly ratios.  
  Proposed fix: Replace both instances of “rasio rata-rata” with “rasio antara dua nilai rata-rata”.
- **F34** (critical, segment 250): “Penerbitan pada blok 979.414” can mean issuance in that single block rather than cumulative issuance through that height. “Jika tidak berhenti” can also read as “if it does not stop,” obscuring the stop rule.  
  Proposed fix: T0: stok hasil rekonstruksi harus berada antara 99,9% dan 100% dari jumlah bitcoin yang telah diterbitkan hingga blok 979.414, dan stok tidak boleh negatif pada kelompok mana pun di hari mana pun. Jika salah satu syarat tidak terpenuhi, pengujian dihentikan. Hasil: lolos (99,9996%).
- **F35** (major, segment 283): “Campuran gabungan 2014–2025 jenis transaksi” places the year range where it can be read as modifying the number of transaction types. It is the period over which the mix was pooled.  
  Proposed fix: distandardisasi berdasarkan komposisi jenis transaksi gabungan untuk periode 2014–2025
- **F36** (major, segment 295): “Didukung (melemah)” can mean the support weakened. The verdict is that the predicted weakening of the gradient was supported.  
  Proposed fix: Didukung (pelemahan gradien)
- **F37** (critical, segment 298): “Selisih ukuran menyempit” names the wrong quantity, and “membatasi seberapa besar” reads as imposing a limit on the contribution rather than estimating a bound on it.  
  Proposed fix: Studi ini menunjukkan bahwa kesenjangan laju perputaran antarukuran koin menyempit tajam pada 2023–25. Studi ini juga menetapkan batas atas bagi besarnya kontribusi koin yang paling besar terhadap puncak 2020–22.
- **F38** (major, segment 299): “Agen berkluster” can suggest that the agents themselves operate in clusters. “Clustered agents” refers to analytic units formed by clustering.  
  Proposed fix: menemukan pada empat blockchain lain bahwa agen yang diidentifikasi melalui pengelompokan memiliki laju perputaran lebih tinggi jika kekayaannya lebih besar
- **F39** (critical, segment 299): “Dasbor berbayar tidak dicari” says the dashboards were not sought out. The limitation is that their contents were not included in the search.  
  Proposed fix: Catatan pencarian bukan bukti bahwa tidak ada yang sebanding; penelusuran tidak mencakup dasbor yang hanya dapat diakses dengan membayar.
- **F40** (major, segment 327): “Ukuran yang digunakan” can be read as a list of the coin sizes used in the study. This heading introduces the study's measurement metrics.  
  Proposed fix: Metrik yang digunakan
- **F41** (major, segment 328): “Halaman ukuran” sounds like a page about coin sizes, rather than the page that defines the metrics and lists the studies that use them.  
  Proposed fix: Di <a href="/methods/measures/">halaman metrik</a> kami, setiap definisi bersama dicantumkan beserta daftar studi yang menggunakannya.

## Could not verify

- Whether “outside review” in segment 242 means a check outside the review process or a check by an external reviewer. The proposed fix assumes the former.
- The rendered charts and tables, including whether the 2026 share and age appear in the graphic itself. Only the supplied text and attributes were available.
