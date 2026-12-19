# Translation review: /id/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7958974c176b92eb9703a8322e2e0ae1518d1f9138ee03291853e8db4305b695`; 37339 tokens in, 13916 out; about $0.11.

## Verdict

Only after the fixes below. The translation needs to identify Bitcoin in the standalone title, make clear what the spending rates and chart shares measure, and preserve the distinction between an estimated quantity and a bound established by the study.

## Findings

- **F1** (major, segment 1): “Koin besar” omits “bitcoin,” leaving the subject unspecified in the standalone title.  
  Proposed fix: Koin bitcoin besar bergerak lebih cepat, tetapi selisihnya menyempit
- **F2** (critical, segment 2): “Apakah ukuran koin memprediksi geraknya?” omits Bitcoin and asks about movement generally instead of how often a coin moves. “Dari sekitar 54 ke 6,5 kali” also leaves the unit implicit at the first endpoint.  
  Proposed fix: Apakah ukuran koin bitcoin memprediksi seberapa sering koin itu berpindah? Pada 2014–2025, laju perputaran koin besar jauh lebih tinggi daripada laju perputaran koin kecil, tetapi rasionya turun dari sekitar 54 kali menjadi 6,5 kali pada 2023–25.
- **F3** (major, segment 12): “Menarik satu garis melalui kedelapan ukuran” can imply that the line passes through all eight observed values. The reported comparison comes from fitting one line using all eight bands.  
  Proposed fix: Replace “dengan menarik satu garis melalui kedelapan ukuran” with “berdasarkan satu garis tren yang diestimasi dari data kedelapan kelompok ukuran”.
- **F4** (major, segment 25): “Pengeluaran koin Bitcoin” can be read as the issuance of Bitcoin coins. The heatmap measures the spending of existing coins.  
  Proposed fix: Replace “Pengeluaran koin Bitcoin menurut ukuran koin” with “Pembelanjaan koin Bitcoin menurut ukuran koin”.
- **F5** (major, segment 37): “Pengeluaran koin Bitcoin” can be read as coin issuance rather than the spending measured in the heatmap.  
  Proposed fix: Replace “Pengeluaran koin Bitcoin menurut ukuran koin” with “Pembelanjaan koin Bitcoin menurut ukuran koin”.
- **F6** (major, segment 56): “Pengeluaran koin Bitcoin” can be read as coin issuance rather than the spending measured in the dot plot.  
  Proposed fix: Replace “Pengeluaran koin Bitcoin menurut ukuran koin” with “Pembelanjaan koin Bitcoin menurut ukuran koin”.
- **F7** (major, segment 65): “Pengeluaran koin Bitcoin” can be read as coin issuance rather than the spending measured in the dot plot.  
  Proposed fix: Replace “Pengeluaran koin Bitcoin menurut ukuran koin” with “Pembelanjaan koin Bitcoin menurut ukuran koin”.
- **F8** (major, segment 76): “Dibelanjakan seperlima hingga sepertiga sesering pada” is an opaque calque that obscures the comparison: one fifth to one third is the fraction of the earlier rate. “Yang terbesar ... turun dari 44 per tahun” also leaves unclear what fell.  
  Proposed fix: Tiga hal terjadi sekaligus. Pada 2023–25, laju perputaran koin berukuran 0,01 hingga 1 BTC hanya seperlima hingga sepertiga dari lajunya pada 2014–19. Laju perputaran koin terkecil, 1.000 hingga 10.000 sats, naik dari kurang dari sekali setahun menjadi sekitar dua kali setahun. Laju perputaran koin terbesar, 100 BTC atau lebih, turun dari 44 kali setahun pada 2014–19 dan 74 kali setahun pada 2020–22 menjadi 17 kali setahun. Ini adalah temuan utama. Sepanjang 2014–2025, koin yang lebih besar lebih sering dibelanjakan. Namun, seberapa jauh lebih seringnya berubah banyak, sehingga selisih laju perputaran antarukuran koin bukanlah ciri tetap sistem ini.
- **F9** (critical, segment 78): “Berapa banyak yang dibelanjakan dalam satu hari” can refer to the amount of bitcoin spent on a day. The limitation is that the mean does not tell us how many coins were spent within a day of being created.  
  Proposed fix: Koin dari kelompok itu yang dibelanjakan rata-rata berusia 0,7 hari. Ini adalah rata-rata sederhana dengan bobot yang sama untuk setiap koin, sehingga angka itu tidak menunjukkan berapa koin yang dibelanjakan dalam waktu satu hari sejak dibuat.
- **F10** (major, segment 80): In “dari koin 100 BTC atau lebih yang berasal dari koin 10.000 BTC atau lebih,” “yang berasal” can modify the coins, implying that the chart traces where coins came from. The chart compares spent value, and the mean age is for the 10,000+ BTC coins.  
  Proposed fix: Porsi pembelanjaan kelompok 100 BTC atau lebih yang disumbangkan oleh koin 10.000 BTC atau lebih, serta usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan
- **F11** (critical, segment 81): “Pengeluaran koin Bitcoin” can suggest issuance, and “koin 100+ BTC yang berasal dari koin 10.000 BTC atau lebih” can suggest coin ancestry. The percentages are shares of spent value, and the ages refer to the 10,000+ BTC coins.  
  Proposed fix: Pembelanjaan koin Bitcoin menurut ukuran koin: setiap kolom menunjukkan porsi total pembelanjaan kelompok 100+ BTC yang disumbangkan oleh koin 10.000 BTC atau lebih: 5% pada 2014-19, 54% pada 2020-22, dan 14% pada 2023-25. Usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan: 31 hari, 0,7 hari, dan 19 hari.
- **F12** (critical, segment 86): “Pengeluaran koin Bitcoin” can suggest issuance, and “koin 100+ BTC yang berasal dari koin 10.000 BTC atau lebih” can suggest coin ancestry. The percentages are shares of spent value, and the ages refer to the 10,000+ BTC coins.  
  Proposed fix: Pembelanjaan koin Bitcoin menurut ukuran koin: setiap kolom menunjukkan porsi total pembelanjaan kelompok 100+ BTC yang disumbangkan oleh koin 10.000 BTC atau lebih: 5% pada 2014-19, 54% pada 2020-22, dan 14% pada 2023-25. Usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan: 31 hari, 0,7 hari, dan 19 hari.
- **F13** (major, segment 91): “Koin 100 BTC atau lebih yang berasal dari koin 10.000 BTC atau lebih” can be read as a statement about coin ancestry rather than a share of the value spent. “Rata-rata atas koin” also leaves the basis of the average unclear.  
  Proposed fix: <b>Cara membaca:</b> setiap kolom menunjukkan porsi total bitcoin yang dibelanjakan dari kelompok 100 BTC atau lebih yang disumbangkan oleh koin 10.000 BTC atau lebih. Di bawah setiap kolom tercantum usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan, dengan bobot yang sama untuk setiap koin.
- **F14** (major, segment 93): “Angka itu tidak mencapai batas tersebut” comes immediately after the preset threshold and can refer back to that threshold rather than to the maximum estimated reduction.  
  Proposed fix: Bahkan penurunan maksimum itu tidak mencapai ambang tersebut.
- **F15** (major, segment 98): “Pengeluaran koin Bitcoin” can mean coin issuance, and “grafik kemiringan perputaran” suggests that the chart plots slopes. The lines connect turnover values across periods.  
  Proposed fix: Pembelanjaan koin Bitcoin menurut ukuran koin: grafik yang menghubungkan angka perputaran tiap kelompok ukuran dalam tiga periode, dengan skala logaritmik. Perputaran koin 100 BTC atau lebih berturut-turut 43,7, 74,4, dan 16,8; untuk koin terkecil, 0,66, 0,65, dan 1,95. Garis-garisnya saling mendekat pada 2023-25: rasio laju perputaran kelompok terbesar terhadap kelompok terkecil, yang diestimasi dari garis regresi untuk kedelapan kelompok, berturut-turut 54 kali, 38 kali, lalu 6,5 kali.
- **F16** (major, segment 108): “Pengeluaran koin Bitcoin” can mean coin issuance, and “grafik kemiringan perputaran” suggests that the chart plots slopes. The lines connect turnover values across periods.  
  Proposed fix: Pembelanjaan koin Bitcoin menurut ukuran koin: grafik yang menghubungkan angka perputaran tiap kelompok ukuran dalam tiga periode, dengan skala logaritmik. Perputaran koin 100 BTC atau lebih berturut-turut 43,7, 74,4, dan 16,8; untuk koin terkecil, 0,66, 0,65, dan 1,95. Garis-garisnya saling mendekat pada 2023-25: rasio laju perputaran kelompok terbesar terhadap kelompok terkecil, yang diestimasi dari garis regresi untuk kedelapan kelompok, berturut-turut 54 kali, 38 kali, lalu 6,5 kali.
- **F17** (major, segment 122): “Koin terkecil tetap sekitar 2 per tahun” can be read as a count of coins per year, rather than annual turnover for the smallest band.  
  Proposed fix: Laju perputaran koin terkecil tetap sekitar 2 kali setahun, seperti pada 2023–25.
- **F18** (major, segment 125): “Pengeluaran koin Bitcoin” can be read as coin issuance rather than the spending measured in the chart.  
  Proposed fix: Replace “Pengeluaran koin Bitcoin menurut ukuran koin” with “Pembelanjaan koin Bitcoin menurut ukuran koin”.
- **F19** (major, segment 128): “Pengeluaran koin Bitcoin” can be read as coin issuance rather than the spending measured in the chart.  
  Proposed fix: Replace “Pengeluaran koin Bitcoin menurut ukuran koin” with “Pembelanjaan koin Bitcoin menurut ukuran koin”.
- **F20** (critical, segment 147): “Memperkirakan batas atas” says the study estimates an upper bound. The English says the study establishes a bound; it does not present the bound itself as a tentative estimate.  
  Proposed fix: Studi ini juga menetapkan batas atas kontribusi koin-koin terbesar terhadap laju perputaran pada puncak 2020–22.
- **F21** (major, segment 172): “Mengapa kami menetapkan pengujian sebelum melihat hasilnya” replaces the English title of the linked project page instead of giving the English title followed by the bracketed translation.  
  Proposed fix: <b>Baru mengenal cara kerja kami?</b> <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results</a> [Mengapa kami menetapkan pengujian sebelum melihat hasilnya].
- **F22** (major, segment 195): “Urutannya naik secara ketat” does not clearly say what increased or in which order. The finding is that turnover rose at every step from a smaller band to the next larger one only in the listed years.  
  Proposed fix: Replace “urutannya naik secara ketat hanya pada 2016, 2017, dan 2019 (eksploratif)” with “perputaran meningkat dari setiap kelompok ukuran ke kelompok berikutnya yang lebih besar hanya pada 2016, 2017, dan 2019 (hasil eksplorasi)”.
- **F23** (critical, segment 240): “Stoknya hanya dapat dibatasi” can mean that the stock itself can be limited. The English states a measurement limitation: the stock is known only within bounds.  
  Proposed fix: Replace “stoknya hanya dapat dibatasi” with “stoknya hanya diketahui dalam suatu rentang”.
- **F24** (major, segment 243): “Memberi bobot sama pada dua belas rata-rata jumlah yang dipegang tahunan” describes equal weighting without clearly stating that P09 computes the mean of twelve annual mean holdings.  
  Proposed fix: P09 menghitung rata-rata dari dua belas angka rata-rata stok tahunan, dengan bobot yang sama untuk setiap tahun; P009c membobot stok menurut hari kalender.
- **F25** (major, segment 248): “Output transaksi yang dapat dibelanjakan sebesar 1.000 sats atau lebih” attaches the threshold to what can be spent rather than to the value of the output. The definition requires both spendability and a minimum output value.  
  Proposed fix: <b>Koin:</b> output transaksi yang dapat dibelanjakan dan bernilai 1.000 sats atau lebih, dari transaksi apa pun termasuk coinbase.
- **F26** (critical, segment 248): “Tempat mereka 0,003% darinya” does not clearly identify the denominator. The three outputs account for 0.003% of the 10–100 BTC band's stock.  
  Proposed fix: Tiga output coinbase awal yang tidak akan pernah dapat dibelanjakan, yaitu output genesis dan dua output coinbase duplikat tahun 2010 (total 150 BTC), tetap tercatat dalam stok kelompok 10–100 BTC. Ketiganya menyumbang 0,003% dari stok kelompok tersebut dan tidak mengubah hasil apa pun.
- **F27** (major, segment 296): “Setelah penyesuaian konstruksi transaksi” can imply that the researchers changed how transactions were built. They adjusted the comparison to account for transaction construction.  
  Proposed fix: <b>gradien bertahan setelah konstruksi transaksi diperhitungkan</b>
- **F28** (critical, segment 298): “Memperkirakan batas atas” presents the upper bound as an estimate. The English says that the study establishes a bound on the contribution.  
  Proposed fix: Studi ini juga menetapkan batas atas kontribusi koin-koin terbesar terhadap laju perputaran pada puncak 2020–22.
- **F29** (major, segment 299): “Mempelajari umur menurut kohort usia” reduces “lifespans” to age, obscuring the distinction between the outcome studied and the age cohorts used to group it.  
  Proposed fix: Replace “mempelajari umur menurut kohort usia” with “mempelajari masa hidup koin menurut kohort usia”.
- **F30** (major, segment 299): “Agen yang diidentifikasi melalui pengelompokan ... memiliki velositas lebih tinggi jika lebih kaya” can suggest that real agents were identified and that an agent's velocity changes if it becomes wealthier. The English reports a comparison between wealthier and less wealthy agents inferred by clustering.  
  Proposed fix: Replace “agen yang diidentifikasi melalui pengelompokan (clustering) memiliki velositas lebih tinggi jika lebih kaya” with “agen hasil pengelompokan (clustering) yang lebih kaya memiliki velositas lebih tinggi”.
- **F31** (major, segment 304): “Kumpulan pemindaian-2” can be read as a collection of scans rather than the data batch from the second scan. This obscures what was frozen with P09.  
  Proposed fix: Protokol P09 dibekukan bersama kumpulan data dari pemindaian kedua dan diberi cap waktu di Bitcoin sebelum data dibuka.
- **F32** (major, segment 309): “Setelah penyesuaian konstruksi transaksi” can imply that the researchers changed transaction construction. The result is that the gradient persisted after accounting for construction in the comparison.  
  Proposed fix: Selesai (12 Desember 2026, 19:08 UTC): gradien bertahan setelah konstruksi transaksi diperhitungkan
- **F33** (major, segment 349): “Kutipan dikoreksi” says that quotations were corrected. The revision corrected bibliographic references, specifically author and title details.  
  Proposed fix: Replace “Kutipan dikoreksi:” with “Rujukan dikoreksi:”.
- **F34** (major, segment 374): “Semua berkas keluaran dibangun ulang” reads as a statement that the files were rebuilt. The English states the reproducibility property: every output can be regenerated byte for byte.  
  Proposed fix: Replace “semua berkas keluaran dibangun ulang persis sama byte demi byte” with “setiap berkas keluaran dapat dihasilkan ulang dengan hasil yang identik byte demi byte”.

## Could not verify

- Text embedded in the chart images or contained in linked materials was not supplied; only the extracted labels, captions, and descriptions could be checked.
- The destination pages were not supplied, so descriptive internal link text could not always be distinguished from formal page titles.
