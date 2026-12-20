# Translation review: /id/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `edf8aaa539c3d1c3fdad68004a4cac781e6125bb90ecd1189d1e2aac26cfda97`; 38746 tokens in, 9487 out; about $0.09.

## Verdict

Only after the fixes below. The translation has material problems in standalone titles and chart descriptions, in how some ratios and rates are described, and in the wording of several findings and limitations.

## Findings

- **F1** (major, segment 1): “Koin besar” omits “bitcoin,” so the title on its own could refer to physical coins or to another currency.  
  Proposed fix: Koin bitcoin besar bergerak lebih cepat, tetapi selisihnya menyempit
- **F2** (major, segment 2): “Ukuran koin memprediksi geraknya” omits Bitcoin and asks about movement in general rather than how often a coin moves. “Koin besar berputar” can also be read as literal rotation.  
  Proposed fix: Apakah ukuran koin bitcoin dapat memprediksi seberapa sering koin itu berpindah? Pada 2014–2025, laju perputaran koin besar jauh lebih tinggi daripada koin kecil, tetapi rasionya turun dari sekitar 54 kali menjadi 6,5 kali pada 2023–25.
- **F3** (major, segment 12): “Menarik satu garis melalui kedelapan ukuran” suggests the line passes through all eight observed values. The comparison comes from a trend line fitted using all eight size groups.  
  Proposed fix: Replace “dengan menarik satu garis melalui kedelapan ukuran” with “berdasarkan satu garis tren yang diestimasi dari data kedelapan kelompok ukuran”.
- **F4** (major, segment 25): “Pengeluaran koin Bitcoin” can mean issuance. “Ukuran tengah … memudar” makes the sizes themselves fade, and “100+ BTC mencapai puncak 106,8” does not clearly attach the value to the annual turnover rate.  
  Proposed fix: Peta panas laju perputaran tahunan koin Bitcoin untuk delapan kelompok ukuran, dari 2014 hingga 2025, serta data 2026 hingga 8 Desember yang dinyatakan sebagai laju tahunan. Sel yang lebih gelap menandakan perputaran yang lebih cepat. Kelompok koin 100 BTC atau lebih memiliki laju tertinggi dalam 8 dari 12 tahun penuh dan tidak pernah berada di bawah peringkat ketiga. Sejak 2020, sel untuk ukuran menengah (0,01 hingga 1 BTC) memudar, sedangkan sel untuk ukuran terkecil sedikit menggelap. Laju perputaran kelompok 100 BTC atau lebih mencapai 106,8 kali per tahun pada 2022 dan berada pada kisaran 12,7 hingga 19,1 kali per tahun sejak 2023.
- **F5** (major, segment 37): “Pengeluaran koin Bitcoin” can mean issuance. “Ukuran tengah … memudar” makes the sizes themselves fade, and “100+ BTC mencapai puncak 106,8” does not clearly attach the value to the annual turnover rate.  
  Proposed fix: Peta panas laju perputaran tahunan koin Bitcoin untuk delapan kelompok ukuran, dari 2014 hingga 2025, serta data 2026 hingga 8 Desember yang dinyatakan sebagai laju tahunan. Sel yang lebih gelap menandakan perputaran yang lebih cepat. Kelompok koin 100 BTC atau lebih memiliki laju tertinggi dalam 8 dari 12 tahun penuh dan tidak pernah berada di bawah peringkat ketiga. Sejak 2020, sel untuk ukuran menengah (0,01 hingga 1 BTC) memudar, sedangkan sel untuk ukuran terkecil sedikit menggelap. Laju perputaran kelompok 100 BTC atau lebih mencapai 106,8 kali per tahun pada 2022 dan berada pada kisaran 12,7 hingga 19,1 kali per tahun sejak 2023.
- **F6** (major, segment 56): “Pengeluaran koin Bitcoin” can mean issuance rather than spending, and “plot titik perputaran” does not clearly tell a standalone reader what the dots measure.  
  Proposed fix: Diagram titik yang menunjukkan laju perputaran tahunan koin Bitcoin menurut ukuran dalam tiga periode. Pada 2023–25, titik-titik untuk semua kelompok ukuran jauh lebih berdekatan.
- **F7** (major, segment 65): “Pengeluaran koin Bitcoin” can mean issuance rather than spending, and “plot titik perputaran” does not clearly tell a standalone reader what the dots measure.  
  Proposed fix: Diagram titik yang menunjukkan laju perputaran tahunan koin Bitcoin menurut ukuran dalam tiga periode. Pada 2023–25, titik-titik untuk semua kelompok ukuran jauh lebih berdekatan.
- **F8** (major, segment 74): “Laju ukuran itu” and “ukuran-ukuran itu berada jauh lebih berdekatan” blur the distinction between coin sizes and their plotted turnover rates. It is the rates, not the sizes, that converged.  
  Proposed fix: <b>Cara membaca:</b> setiap baris mewakili satu kelompok ukuran koin; setiap titik menunjukkan seberapa sering koin dalam kelompok itu dibelanjakan dalam satu periode. Titik-titik yang berjauhan pada satu baris berarti laju perputaran kelompok itu banyak berubah. Skala bertambah secara perkalian: 1, 3, 10, 30, 100. Pada 2023–25 (titik gelap), laju perputaran antarkelompok ukuran jauh lebih berdekatan daripada sebelumnya.
- **F9** (critical, segment 76): “Dibelanjakan seperlima hingga sepertiga sesering pada 2014–19” is a calque that makes the quantitative comparison hard to parse. The later rate was one-fifth to one-third of the earlier rate.  
  Proposed fix: Pada 2023–25, laju perputaran koin 0,01 hingga 1 BTC hanya seperlima hingga sepertiga dari laju perputarannya pada 2014–19.
- **F10** (major, segment 78): “Rata-rata sederhana atas koin” does not clearly convey the distinction that matters to the limitation: each spent coin has equal weight, regardless of how much bitcoin it contains.  
  Proposed fix: Koin-koin tersebut rata-rata telah ada selama 0,7 hari saat dibelanjakan, dengan bobot yang sama untuk setiap koin. Angka itu tidak menunjukkan berapa banyak koin yang dibelanjakan dalam waktu satu hari sejak dibuat.
- **F11** (major, segment 79): In a standalone title, “ledakan pembelanjaan ulang” can suggest a surge in the same coins being spent more than once. The chart concerns very large coins being spent soon after they were created.  
  Proposed fix: Koin Bitcoin terbesar: lonjakan pembelanjaan tak lama setelah koin dibuat
- **F12** (major, segment 80): “Usia rata-rata mereka” leaves two possible groups for the age measure. It refers to the coins of 10,000 BTC or more, not the entire group of coins of 100 BTC or more.  
  Proposed fix: Dari seluruh bitcoin yang dibelanjakan dari koin 100 BTC atau lebih, berapa persen yang berasal dari koin 10.000 BTC atau lebih, dan berapa usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan?
- **F13** (critical, segment 81): “Pengeluaran koin Bitcoin” can suggest issuance; “porsi seluruh pembelanjaan” does not clearly identify the denominator as bitcoin value spent, and “usia rata-rata mereka” leaves unclear which group the ages describe.  
  Proposed fix: Diagram kolom pembelanjaan koin Bitcoin. Dari total bitcoin yang dibelanjakan dari koin 100+ BTC, porsi yang berasal dari koin 10.000 BTC atau lebih adalah 5% pada 2014-19, 54% pada 2020-22, dan 14% pada 2023-25. Pada ketiga periode itu, usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan berturut-turut adalah 31 hari, 0,7 hari, dan 19 hari.
- **F14** (major, segment 85): “Rata-rata sederhana atas koin” does not clearly say that the average gives each coin equal weight.  
  Proposed fix: Baris kedua: usia rata-rata koin-koin itu saat dibelanjakan, dengan bobot yang sama untuk setiap koin.
- **F15** (critical, segment 86): “Pengeluaran koin Bitcoin” can suggest issuance; “porsi seluruh pembelanjaan” does not clearly identify the denominator as bitcoin value spent, and “usia rata-rata mereka” leaves unclear which group the ages describe.  
  Proposed fix: Diagram kolom pembelanjaan koin Bitcoin. Dari total bitcoin yang dibelanjakan dari koin 100+ BTC, porsi yang berasal dari koin 10.000 BTC atau lebih adalah 5% pada 2014-19, 54% pada 2020-22, dan 14% pada 2023-25. Pada ketiga periode itu, usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan berturut-turut adalah 31 hari, 0,7 hari, dan 19 hari.
- **F16** (major, segment 90): “Rata-rata sederhana atas koin” does not clearly say that the average gives each coin equal weight.  
  Proposed fix: Baris kedua: usia rata-rata koin-koin itu saat dibelanjakan, dengan bobot yang sama untuk setiap koin.
- **F17** (major, segment 91): “Seberapa tua … rata-rata atas koin” obscures what the label below each column reports and how that average is calculated.  
  Proposed fix: Di bawah setiap kolom tercantum usia rata-rata koin yang sangat besar itu saat dibelanjakan, dengan bobot yang sama untuk setiap koin.
- **F18** (major, segment 98): “Grafik kemiringan perputaran” sounds like a graph of a calculated slope, and “koin … bergerak dari 43,7, 74,4, ke 16,8” fails to identify those figures as rates.  
  Proposed fix: Diagram garis yang membandingkan laju perputaran tahunan koin Bitcoin menurut ukuran dalam tiga periode, dengan skala logaritmik. Laju kelompok 100 BTC atau lebih berturut-turut adalah 43,7, 74,4, dan 16,8 kali per tahun; laju kelompok terkecil adalah 0,66, 0,65, dan 1,95 kali per tahun. Garis-garisnya saling mendekat pada 2023-25. Berdasarkan garis tren untuk semua kelompok ukuran, rasio laju kelompok terbesar terhadap kelompok terkecil berturut-turut adalah 54 kali, 38 kali, dan 6,5 kali.
- **F19** (major, segment 108): “Grafik kemiringan perputaran” sounds like a graph of a calculated slope, and “koin … bergerak dari 43,7, 74,4, ke 16,8” fails to identify those figures as rates.  
  Proposed fix: Diagram garis yang membandingkan laju perputaran tahunan koin Bitcoin menurut ukuran dalam tiga periode, dengan skala logaritmik. Laju kelompok 100 BTC atau lebih berturut-turut adalah 43,7, 74,4, dan 16,8 kali per tahun; laju kelompok terkecil adalah 0,66, 0,65, dan 1,95 kali per tahun. Garis-garisnya saling mendekat pada 2023-25. Berdasarkan garis tren untuk semua kelompok ukuran, rasio laju kelompok terbesar terhadap kelompok terkecil berturut-turut adalah 54 kali, 38 kali, dan 6,5 kali.
- **F20** (major, segment 125): “Pengeluaran koin Bitcoin” can mean issuance, and the untranslated “grafik lollipop” leaves the chart form unexplained for a standalone Indonesian reader.  
  Proposed fix: Diagram dengan titik di ujung setiap garis yang menunjukkan laju perputaran koin Bitcoin berukuran 100 BTC atau lebih: 43,7 kali per tahun pada 2014-19, 74,4 pada 2020-22, 16,8 pada 2023-25, dan 18,0 pada 2026 hingga 8 Desember. Data 2026 disisihkan sampai pengujian.
- **F21** (major, segment 128): “Pengeluaran koin Bitcoin” can mean issuance, and the untranslated “grafik lollipop” leaves the chart form unexplained for a standalone Indonesian reader.  
  Proposed fix: Diagram dengan titik di ujung setiap garis yang menunjukkan laju perputaran koin Bitcoin berukuran 100 BTC atau lebih: 43,7 kali per tahun pada 2014-19, 74,4 pada 2020-22, 16,8 pada 2023-25, dan 18,0 pada 2026 hingga 8 Desember. Data 2026 disisihkan sampai pengujian.
- **F22** (critical, segment 147): “Memperkirakan batas atas” says the study estimates an upper bound, whereas “bounds” says it establishes a bound. The translation weakens the methodological claim.  
  Proposed fix: Studi ini juga menetapkan batas bagi besarnya kontribusi koin-koin terbesar terhadap puncak pada 2020–22.
- **F23** (major, segment 152): “Pemegang besar yang membelanjakan” does not clearly identify the comparison as spending by holders with large total bitcoin holdings, regardless of the size of any individual coin.  
  Proposed fix: Perpindahan koin besar tidak sama dengan pembelanjaan bitcoin oleh pihak yang memiliki bitcoin dalam jumlah besar, dan pola dari satu periode mungkin tidak berlaku pada periode berikutnya.
- **F24** (major, segment 159): “Pemegang besar” leaves unclear what makes a holder ‘big,’ and “sedang membelanjakan” omits the object needed to make the question clear in Indonesian.  
  Proposed fix: Apakah ini berarti pihak yang memiliki bitcoin dalam jumlah besar sedang membelanjakan bitcoin?
- **F25** (critical, segment 184): “Ketergantungan era” does not say what depends on the period, and “sensitivitas koin ekstrem” reads as sensitivity of the coins rather than sensitivity of turnover to those coins. This obscures two research outcomes.  
  Proposed fix: <b>Gradien menurut ukuran didukung; ketergantungan selisih laju perputaran pada periode didukung; sensitivitas laju perputaran terhadap koin berukuran ekstrem tidak didukung; hasil 2026 konsisten dengan 2023–25.</b>
- **F26** (major, segment 230): “Ketergantungan era” is unclear about the direction of dependence. This hypothesis tests whether the fitted turnover ratio depends on the period.  
  Proposed fix: Replace “H2 ketergantungan era” with “H2 ketergantungan rasio perputaran pada periode”.
- **F27** (major, segment 233): “Sensitivitas koin ekstrem” makes the coins sound like what is sensitive. The test concerns the sensitivity of turnover to removing those coins.  
  Proposed fix: Replace “H3 sensitivitas koin ekstrem” with “H3 sensitivitas laju perputaran terhadap koin berukuran ekstrem”.
- **F28** (major, segment 239): “Stoknya hanya dapat dibatasi” can mean the stock itself can be restricted. The limitation is that the records identify its size only within bounds.  
  Proposed fix: Replace “stoknya hanya dapat dibatasi” with “besarnya stok hanya diketahui dalam suatu rentang”.
- **F29** (critical, segment 240): “Pemeriksaan sekunder belum terselesaikan” suggests the check was not completed. The written rule leaves its result unresolved.  
  Proposed fix: Aturan keputusan tertulis yang menentukan: H3 tidak didukung, dan hasil pemeriksaan sekunder belum dapat disimpulkan.
- **F30** (critical, segment 244): “Pemeriksaan sekunder, belum terselesaikan” suggests an unfinished check rather than an unresolved result. “Masih luar biasa” can also sound like praise rather than a comparison with other periods.  
  Proposed fix: <b>Pemeriksaan sekunder, hasil belum dapat disimpulkan:</b> apakah laju perputaran pada 2020–22 masih tergolong tidak biasa jika koin terbesar dikeluarkan (rasio terhadap 2014–19 ≤ 1,25).
- **F31** (critical, segment 247): “Tempat mereka 0,003% darinya” leaves the denominator of 0,003% unclear. It is the stock of the 10–100 BTC band.  
  Proposed fix: Tiga output coinbase awal yang tidak akan pernah dapat dibelanjakan—output genesis dan dua output coinbase duplikat tahun 2010 (total 150 BTC)—tetap berada dalam stok kelompok 10–100 BTC. Ketiganya mencakup 0,003% dari stok kelompok itu dan tidak mengubah hasil apa pun.
- **F32** (critical, segment 297): “Memperkirakan batas atas” says the study estimates an upper bound, whereas “bounds” says it establishes a bound. The translation weakens the methodological claim.  
  Proposed fix: Studi ini juga menetapkan batas bagi besarnya kontribusi koin-koin terbesar terhadap puncak pada 2020–22.
- **F33** (critical, segment 316): “Pemeriksaan sekunder belum terselesaikan” suggests the check was unfinished, even though the record is marked done. It is the result that remained unresolved.  
  Proposed fix: Selesai (12 Desember 2026, setelah eksekusi): H3 tidak didukung; hasil pemeriksaan sekunder belum dapat disimpulkan.

## Could not verify

- Segment 241: The English parenthetical “outside review” could refer to an external review or mean that the check was performed outside the review. The Indonesian chooses the external-review reading.
- The supplied segments do not identify which charts are designated page-only or show how the translated labels fit in the rendered charts.
