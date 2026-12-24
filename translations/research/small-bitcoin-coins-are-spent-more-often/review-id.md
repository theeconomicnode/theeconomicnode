# Translation review: /id/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fe57d2326e7dd45921a00017f96cc6b426c4804bdb204ad03ccbcbbe07e22ea0`; 45710 tokens in, 15261 out; about $0.24.

## Verdict

Only after the fixes below. The Indonesian translation is not ready to publish as a labelled translation: several passages confuse how often coins move with how much bitcoin moves, and others change a statistical comparison, a conditional result, or a disclosed limitation.

## Findings

- **F1** (critical, segment 1): “Kini lebih sering atau jarang” narrows the question to frequency and does not explicitly compare the present with the past. The title also leaves “dibelanjakan” open to the everyday reading of paying for something.  
  Proposed fix: Apakah kini lebih banyak atau lebih sedikit bitcoin yang dibelanjakan (dipindahkan) dibandingkan dulu?
- **F2** (critical, segment 2): “Bitcoin yang dibelanjakan menurun” does not clearly say that a smaller amount of bitcoin moved. “Peran usia belum jelas” also loses the specific uncertainty: how much of the decline age explains, not whether age plays a role.  
  Proposed fix: Belakangan, koin bitcoin bernilai kecil lebih sering dibelanjakan daripada koin seusia pada 2013–16. Jumlah bitcoin yang dibelanjakan lebih kecil; belum jelas seberapa besar penurunan itu dapat dijelaskan oleh usia koin.
- **F3** (critical, segment 4): “Kini lebih sering atau jarang” makes the question specifically about frequency and leaves out the explicit comparison with how much used to be spent.  
  Proposed fix: Apakah kini lebih banyak atau lebih sedikit bitcoin yang dibelanjakan (dipindahkan) dibandingkan dulu?
- **F4** (critical, segment 15): “Baru saja lolos” means it passed recently, not that it barely passed. The margin is the reason the result is described as thin.  
  Proposed fix: Bukti untuk hasil pada koin kecil ini terbatas: hasilnya hanya lolos tipis dari pemeriksaan yang kami gunakan untuk mengesampingkan faktor kebetulan.
- **F5** (critical, segment 16): “Seseorang yang memindahkan koinnya sendiri juga dihitung” says a person is counted. The study counts the movement, including movement between someone's own wallets.  
  Proposed fix: Replace “dan seseorang yang memindahkan koinnya sendiri juga dihitung” with “dan perpindahan koin oleh pemiliknya sendiri juga dihitung”.
- **F6** (major, segment 23): “Koin kecil” in the standalone chart title does not identify bitcoin and can be read as referring to small-denomination currency in general.  
  Proposed fix: Koin bitcoin bernilai kecil yang berusia dua tahun kini lebih sering dibelanjakan daripada pada 2013–16
- **F7** (major, segment 24): “Seberapa lebih sering ... dibandingkan 2013–16” is an unclear calque, and the standalone subtitle does not say what kind of coins it describes.  
  Proposed fix: Seberapa besar selisih frekuensi pembelanjaan koin bitcoin dibandingkan dengan 2013–16, menurut ukuran koin
- **F8** (critical, segment 25): “Berapa kali lebih banyak” can be read as a multiplier. The chart reports an additive difference in the number of times spent per coin per year.  
  Proposed fix: Grafik garis untuk 2014 sampai 2026 yang menunjukkan selisih jumlah perpindahan per koin bitcoin per tahun dibandingkan dengan koin seusia pada 2013–16, menurut ukuran koin. Koin di bawah 0,01 bitcoin berada di atas nol sejak 2018, dengan selisih sekitar +0,18 kali per koin per tahun pada 2023–25; koin yang lebih besar tetap mendekati atau berada di bawah nol.
- **F9** (major, segment 29): “Kosong: 2026” can indicate missing data rather than a hollow marker representing 2026.  
  Proposed fix: Penanda tanpa isian: 2026.
- **F10** (critical, segment 30): “Berapa kali lebih banyak” can be read as a multiplier rather than an additive difference in the number of times spent per coin per year.  
  Proposed fix: Grafik garis untuk 2014 sampai 2026 yang menunjukkan selisih jumlah perpindahan per koin bitcoin per tahun dibandingkan dengan koin seusia pada 2013–16, menurut ukuran koin. Koin di bawah 0,01 bitcoin berada di atas nol sejak 2018, dengan selisih sekitar +0,18 kali per koin per tahun pada 2023–25; koin yang lebih besar tetap mendekati atau berada di bawah nol.
- **F11** (critical, segment 42): “Selisih antara yang sebenarnya dan yang dilakukan koin” does not identify the two rates or make the direction of subtraction explicit. Coins are not actors performing the comparison activity.  
  Proposed fix: Jumlah perpindahan per koin per tahun: angka aktual dikurangi angka untuk koin seusia pada 2013–16.
- **F12** (major, segment 58): “Kosong: 2026” can imply that 2026 has no data instead of identifying the marker used for a partial year.  
  Proposed fix: Penanda tanpa isian: 2026, tahun yang belum penuh. Area berarsir: tahun-tahun yang dibandingkan.
- **F13** (critical, segment 59): “Koin yang lebih tua saja akan menjelaskan” reads as a future explanation rather than a result conditional on keeping spending rates by age at their 2013–16 levels. The following range also lacks an explicit subject.  
  Proposed fix: Jika koin pada tiap usia dibelanjakan sesering pada 2013–16, perubahan komposisi usia saja diperkirakan menjelaskan sekitar separuh penurunan, dengan kemungkinan antara dua perlima dan hampir seluruh penurunan.
- **F14** (major, segment 63): “Hanya usia” names a variable but omits the change in the age mix that this comparison isolates.  
  Proposed fix: Perubahan komposisi usia saja
- **F15** (major, segment 70): “Membawa serta kebiasaan masa itu” does not make clear that the choice of comparison period incorporates that period's habits into the comparison.  
  Proposed fix: Perbandingan dengan 2013–16 menjadikan kebiasaan pada masa itu bagian dari tolok ukur.
- **F16** (major, segment 78): “Rantai” is the first use of the shortened term, but the text has not identified it as the blockchain. An ordinary reader has no clear referent for what does not show the holding period.  
  Proposed fix: Replace “dan rantai tidak menunjukkan” with “dan rantai blok (blockchain) Bitcoin tidak menunjukkan”.
- **F17** (critical, segment 83): “Apakah kondisi biaya mengubah kapan koin itu bergerak?” asks whether fees cause the timing of movement to change. The English asks whether fee conditions change when the coins move.  
  Proposed fix: Dalam jenis transaksi apa koin kecil lebih sering dibelanjakan daripada sebelumnya, dan apakah kondisi biaya berubah saat koin itu dipindahkan?
- **F18** (major, segment 88): “Transaksi berikutnya” can mean the immediately next transaction. “A later one” means whichever subsequent transaction consumes that output, not necessarily the next one.  
  Proposed fix: Replace “dihabiskan utuh oleh transaksi berikutnya” with “dipakai seluruhnya oleh transaksi lain yang terjadi kemudian”.
- **F19** (major, segment 89): “Bitcoin berpindah tangan” uses a person-to-person expression with bitcoin as the subject. In this question it describes the outside definition, not the study's measurement of coin movement.  
  Proposed fix: Apakah ini sama dengan angka <dfn>velositas</dfn> (seberapa cepat orang saling memindahtangankan bitcoin) yang saya lihat di tempat lain?
- **F20** (major, segment 91): “Tidak lagi” adds “no longer,” implying that people had previously been holding bitcoin longer. The English does not make that claim.  
  Proposed fix: Apakah ini berarti orang tidak memegang bitcoin lebih lama?
- **F21** (critical, segment 92): “Koin pada setiap usia yang dibelanjakan lebih jarang” makes the second component a frequency claim. Here the unresolved breakdown is of the slowdown measured by amount of bitcoin.  
  Proposed fix: Untuk koin yang sudah ada, hasil ini belum dapat menentukan seberapa besar perlambatan berasal dari bertambahnya usia koin dan seberapa besar berasal dari berkurangnya jumlah bitcoin yang dibelanjakan dari koin pada tiap usia.
- **F22** (critical, segment 98): “Revisi berikutnya akan diterbitkan” presupposes a next revision. The English gives a publication policy if a later revision occurs.  
  Proposed fix: Jika ada revisi lagi, revisi itu akan diterbitkan sebagai versi baru bertanggal, dan versi ini tetap disimpan.
- **F23** (major, segment 101): The bracketed translation of the cited title omits “In 2014–25” and turns the title's broader “were spent more” into a frequency claim. The untranslated link text does not supply the missing meaning for Indonesian readers.  
  Proposed fix: [Pada 2014–25, tingkat pembelanjaan koin bitcoin besar lebih tinggi, tetapi belakangan selisihnya mengecil]
- **F24** (major, segment 101): “Seberapa banyak setiap ukuran koin bergerak” says that each size itself moves. The other study measures the movement of coins in each size group.  
  Proposed fix: Studi itu mengukur tingkat pergerakan koin pada setiap kelompok ukuran
- **F25** (major, segment 104): “Studi-studi kami sebelumnya yang belum diuji” can attach the limitation to the earlier studies themselves. What no study has tested is the proposed links.  
  Proposed fix: Belum ada studi yang menguji kemungkinan keterkaitan antara hasil ini dan studi-studi kami sebelumnya. Setiap keterkaitan itu diajukan sebagai pertanyaan, bukan temuan, dan masuk dalam daftar studi mendatang kami.
- **F26** (major, segment 105): “Naiknya seberapa banyak ukuran koin terkecil bergerak” is hard to parse and makes the size category, rather than the coins in it, the thing that moves. The bracketed title also omits 2014–25 and narrows “spent more” to frequency.  
  Proposed fix: Apakah peningkatan pergerakan pada kelompok koin berukuran paling kecil setelah 2022 mencerminkan perubahan yang sama dengan lebih seringnya koin kecil dibelanjakan daripada yang diperkirakan berdasarkan usianya? <span class="muted">Bersama studi <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Pada 2014–25, tingkat pembelanjaan koin bitcoin besar lebih tinggi, tetapi belakangan selisihnya mengecil].</span>
- **F27** (critical, segment 118): “÷ nilai itu” most readily points back to the value spent, which is the numerator. The denominator is the total value of the outputs present at the start of the quarter.  
  Proposed fix: 4 × nilai yang dibelanjakan selama kuartal dari output yang sudah ada pada awal kuartal ÷ nilai total output yang sudah ada pada awal kuartal.
- **F28** (critical, segment 118): In “memuat 352.633 BTC yang sudah dibelanjakan dan melebihi penerbitan terjadwal,” the second verb can attach to 352.633 BTC. It is each published stock total that exceeds scheduled issuance, not the amount erroneously included.  
  Proposed fix: sehingga setiap total persediaan yang diterbitkan sejak 2010 masih mencakup 352.633 BTC yang sudah dibelanjakan dan, akibatnya, total tersebut melebihi jumlah bitcoin yang semestinya telah diterbitkan menurut jadwal
- **F29** (major, segment 118): “Pendamping yang dikoreksi loader” makes the loader the agent of correction. The companion calculation uses a correction to the loader.  
  Proposed fix: versi pendamping dengan koreksi pada loader, yang mengurangkan nilai yang telah dibelanjakan pada 2009, menghasilkan
- **F30** (major, segment 118): “1.000 sats” is the first use of the unit, with no gloss. The definition much later on the page does not help a reader place this threshold here.  
  Proposed fix: untuk output sebesar 1.000 sats atau lebih (satu sat adalah seperseratus juta dari satu bitcoin)
- **F31** (major, segment 118): “Berkas yang persis” does not explain what is exact about the files that replaced the approximation: they record which outputs were present at each quarter start.  
  Proposed fix: dan proksi itu digantikan dengan berkas data yang mencatat secara tepat output mana yang sudah ada pada awal setiap kuartal.
- **F32** (critical, segment 118): “Selisih dengan yang lebih besar dari dua ukuran lainnya” can mean the gap to the physically larger class. The comparator is the greater residual of the other two size classes.  
  Proposed fix: output di bawah 0,01 BTC +0,18, dengan selisih +0,22 (+0,14 sampai +0,33) terhadap residu tertinggi di antara dua kelas ukuran lainnya
- **F33** (critical, segment 120): “Output yang lebih besar tidak dapat dibedakan dari nol” appears to compare the outputs themselves with zero. It is the spending result for the larger-output groups that is not distinguishable from zero.  
  Proposed fix: hasil untuk kelompok output yang lebih besar tidak dapat dibedakan dari nol
- **F34** (major, segment 120): “Penuaan usia” and “kecepatan nilai” obscure which measured result is unresolved: the contribution of the changing coin-age mix to the decline in value-based spending velocity.  
  Proposed fix: kedua hasil berbasis nilai belum terjawab (perubahan komposisi usia koin menjelaskan sekitar separuh penurunan kecepatan pembelanjaan berdasarkan nilai, dengan interval yang membentang dari jauh di bawah hingga jauh di atas separuh; dengan komposisi usia tetap, kecepatannya sekitar 18% lebih rendah, dengan interval yang melintasi ambang 25%)
- **F35** (critical, segment 120): “H3 lolos hanya menunjukkan” adds an exclusive “only” to what passing shows. The English states what passing shows and then gives the separate limitation that the threshold was not independent.  
  Proposed fix: Jadi, lolosnya H3 menunjukkan bahwa perkiraan tersebut tetap di atas ambang yang dipilih setelah perkiraan eksplorasi itu diketahui; ambang tersebut tidak independen dari perkiraan itu.
- **F36** (critical, segment 121): “Selisih antara yang sebenarnya dan hanya usia” does not specify the sign of the residual. The English defines it as actual minus the prediction from aging alone.  
  Proposed fix: “Residu” adalah angka aktual dikurangi angka yang diprediksi dari perubahan komposisi usia saja.
- **F37** (major, segment 125): “Penanda coinbase” is the first use of “coinbase” without a gloss, leaving one of the validation grouping criteria unexplained.  
  Proposed fix: penanda coinbase (penanda apakah output berasal dari transaksi yang membayarkan imbalan blok)
- **F38** (critical, segment 125): “2.776 kunci berbeda” can mean there are 2.776 distinct keys rather than that the two sources disagree for 2.776 keys.  
  Proposed fix: dan hasil kedua sumber tidak cocok pada 2.776 kunci (kolom <code>validation_ok</code> pada pemindaian menghitung perbedaan; itu bukan tanda lolos)
- **F39** (major, segment 125): “Kesalahan loader 2009” can read as an error in a loader from 2009. The error was the failure to deduct spends made in 2009.  
  Proposed fix: pemeriksaan itu, yang dilakukan setelah penerbitan, menemukan bahwa loader tidak mengurangkan nilai yang telah dibelanjakan pada 2009
- **F40** (critical, segment 127): “Sebenarnya hanya sembilan” says there are actually only nine specifications. There are 27, effectively equivalent to nine because varying the minimum size barely changes the results.  
  Proposed fix: Ukuran minimum nyaris tidak berpengaruh, sehingga secara praktis ke-27 spesifikasi itu setara dengan sembilan; semuanya merupakan perkiraan titik, bukan uji interval atau replikasi independen.
- **F41** (major, segment 130): “Memberi catatan” means adding a comment, not qualifying the finding itself. The sentence gives the conditions under which a finding's status can change.  
  Proposed fix: Statusnya hanya berubah jika bukti yang muncul kemudian mereplikasi temuan, memperjelas batas berlakunya, atau membantahnya; laporan ini tidak pernah ditulis ulang.
- **F42** (critical, segment 131): “Yang lebih besar dari dua kelas ukuran lainnya” suggests the physically larger class. The +0.22 gap is measured against the higher result of the two other classes.  
  Proposed fix: selisih terhadap hasil tertinggi di antara dua kelas ukuran lainnya adalah +0,22 (+0,14 sampai +0,33).
- **F43** (critical, segment 135): “Menentukan tanggal output pada awal bin ... bukan tepat pada awal kuartal, menggeser porsi usia dari 0,74 ... menjadi 0,54” reads as though adopting the proxy lowered the estimate. The correction history establishes the reverse: replacing the proxy lowered the estimated share of the decline explained by aging. “Porsi usia” also leaves the denominator unidentified.  
  Proposed fix: Ketika proksi tanggal awal bin 1.000 blok diganti dengan penentuan yang tepat atas output yang sudah ada pada awal kuartal, porsi penurunan yang dijelaskan oleh perubahan komposisi usia turun dari 0,74 (didukung) menjadi 0,54 (belum terjawab): penafsiran ekonomi atas hasil berbasis nilai bergantung pada pilihan pengukuran ini.
- **F44** (critical, segment 137): “Menunjukkan bahwa” strengthens “suggests” to “shows,” overstating the evidence that most on-chain movement is of this kind.  
  Proposed fix: Penelitian yang menelusuri koin hingga ke bursa memberi indikasi bahwa sebagian besar pergerakan di rantai termasuk jenis ini:
- **F45** (major, segment 145): “Hazard dasar dan komposisi menggabungkan persediaan dan pembelanjaan” obscures how the reference parameters are calculated. The parenthetical after “pita yang lebih muda berikutnya” also makes 8+ years sound like the donor band, although it is the oldest band in the primary grouping.  
  Proposed fix: <b>Parameter acuan:</b> hazard dan komposisi usia periode dasar dihitung dengan menggabungkan data persediaan dan pembelanjaan dari semua kuartal dalam periode dasar. Kelompok usia yang memuat kurang dari 0,5% persediaan periode dasar menggunakan hazard dari kelompok usia yang tepat di bawahnya. Dalam pengelompokan utama, kelompok yang menggunakan hazard dari kelompok lain itu adalah kelompok 8+ tahun. Jika suatu kelompok usia tidak memiliki persediaan pada suatu kuartal, hazard-nya pada kuartal itu adalah nol.
- **F46** (major, segment 150): In “Setiap output dicatat menurut bin ... dipecah,” the object being split is unclear. The bins are split at quarter boundaries; individual outputs are not split.  
  Proposed fix: Setiap output dicatat menurut bin 1.000 blok tempat output itu dibuat, ukurannya, dan kuartal ketika output itu dibelanjakan. Bin tersebut dipecah tepat pada setiap awal kuartal kalender.
- **F47** (major, segment 151): “Memang berada di luar ukuran ini” does not explicitly retain “by design,” the fact that spending from later-created outputs is deliberately excluded by the definition of the measure.  
  Proposed fix: dan pembelanjaan dari output yang dibuat setelah awal kuartal, yang sengaja tidak dicakup dalam ukuran ini.
- **F48** (major, segment 152): “Pendamping yang dikoreksi loader” reverses what was corrected. The companion incorporates a correction to the loader.  
  Proposed fix: versi pendamping dengan koreksi pada loader
- **F49** (critical, segment 161): “Titiknya” does not identify the statistic used for the robustness criterion: the point estimate, not an interval bound.  
  Proposed fix: Kokoh jika perkiraan titiknya ≥ 0,5 pada sedikitnya 18 dari 27 spesifikasi
- **F50** (critical, segment 165): “Hanya titik” does not say that 27/27 refers only to point estimates, not to interval results.  
  Proposed fix: 0,82 (0,68–0,99); 27/27 (hanya berdasarkan perkiraan titik); <b>belum terjawab</b>
- **F51** (critical, segment 170): “Laju pembelanjaan tahunan” does not distinguish an annualised quarterly rate from a rate measured over a full year, and “dibelanjakan” alone is a verb rather than the quantity in the numerator.  
  Proposed fix: dan laju pembelanjaan yang disetahunkan h<sub>a</sub> = 4 × jumlah yang dibelanjakan<sub>a</sub> ÷ s<sub>a</sub>:
- **F52** (major, segment 175): “Hanya usia” does not identify the changing age mix and can be confused with the age-fixed comparison next to it.  
  Proposed fix: Perubahan komposisi usia saja
- **F53** (critical, segment 180): “Laju kuartalan yang dihitung setahun” can mean quarterly rates calculated over a full year. The figures are averages of rates calculated for each quarter and then annualised.  
  Proposed fix: Angka untuk tiap periode adalah rata-rata laju kuartalan yang disetahunkan, bukan hasil mengikuti satu persediaan selama setahun.
- **F54** (major, segment 184): “Keanggotaan awal kuartal” leaves it unclear what is assigned to what. The review point concerns which outputs belong in the starting stock.  
  Proposed fix: tinjauan eksternal study-16-v1-r1 (17 temuan; temuan 11: penentuan output yang sudah ada pada awal kuartal)
- **F55** (critical, segment 185): “Tinjauan metode AI eksternal” can be read as a review of external AI methods, rather than an outside AI review of the study's methods. This changes who conducted the review.  
  Proposed fix: tinjauan AI eksternal atas metode studi dan pemeriksaan terpisah oleh tim merah (red team), yang sama-sama menelaah data yang dikoreksi, kode pemindaian, dan hasil uji ulang
- **F56** (critical, segment 185): “Memuat 352.633 BTC (2.887 output) yang sudah dibelanjakan dan melebihi penerbitan terjadwal” makes it possible to read the erroneously included amount as exceeding issuance. It is the published stock total that exceeds issuance.  
  Proposed fix: sehingga setiap total persediaan yang diterbitkan sejak 2010 masih mencakup 352.633 BTC (2.887 output) yang sudah dibelanjakan dan, akibatnya, total tersebut melebihi jumlah bitcoin yang semestinya telah diterbitkan menurut jadwal.
- **F57** (major, segment 185): “Pendamping yang dikoreksi loader” makes the loader the agent of correction. The published companion incorporates a correction to the loader.  
  Proposed fix: versi pendamping dengan koreksi pada loader (data dan keluaran) diterbitkan bersamanya
- **F58** (critical, segment 185): “Paparan kuartal terakhir berakhir tiga hari sebelum pembelanjaannya” says the exposure ended before spending took place. The three-day discrepancy is between the end of the exposure period and the cutoff for counted spends.  
  Proposed fix: dan bahwa periode yang dipakai untuk menghitung laju kuartal terakhir berakhir tiga hari sebelum batas akhir pencatatan pembelanjaannya.
- **F59** (critical, segment 188): After a figure explicitly measured in bitcoin, “nilai yang dibelanjakan dalam setahun bergeser dari 0,99 ke 1,01” can be read as another absolute amount. These figures are rates relative to the value of the existing stock.  
  Proposed fix: dan rasio nilai yang dibelanjakan dalam setahun terhadap total nilai koin yang sudah ada berubah dari 0,99 menjadi 1,01 pada 2016–17 dan dari 0,63 menjadi 0,64 pada 2023–25.
- **F60** (critical, segment 192): “Sebagian besar persediaan” means most of the stock. “Much of the stock” says a substantial portion, without claiming a majority.  
  Proposed fix: karena sebagian besar translates too strongly here; use “karena bagian yang cukup besar dari persediaan berada pada perantara”.
- **F61** (major, segment 192): “Output awal-kuartal” can mean outputs created at quarter start; the study covers eligible outputs already present then. “Penanggalan usia” also obscures that the sensitivity is to how the outputs are dated.  
  Proposed fix: Replace “kecepatan output awal-kuartal yang memenuhi syarat” with “kecepatan pembelanjaan output yang memenuhi syarat dan sudah ada pada awal kuartal”, and “pengelompokan dan penanggalan usia” with “pengelompokan menurut usia dan penentuan tanggal pembuatan output”.
- **F62** (major, segment 195): “Bitcoin makin jarang berpindah tangan” uses a person-to-person expression with bitcoin as the subject. “Laporan itu membacanya sebagai orang yang menahan bitcoin mereka” also makes it unclear that continued holding is the report's interpretation, not something measured here.  
  Proposed fix: Replace the opening sentence with “Anda mungkin pernah membaca bahwa orang makin jarang memindahtangankan bitcoin.” Replace “Laporan itu membacanya sebagai orang yang menahan bitcoin mereka” with “Laporan itu menafsirkan angka tersebut sebagai tanda bahwa orang tetap memegang bitcoin mereka”.
- **F63** (major, segment 196): “Transaksi berikutnya” can imply the immediately next transaction. “Pertanyaan kedua bisa memperlambat keadaan” then makes the question itself the cause of the slowdown, instead of the changing age mix it asks about.  
  Proposed fix: Replace “dihabiskan utuh oleh transaksi berikutnya” with “dipakai seluruhnya oleh transaksi lain yang terjadi kemudian”. Replace “sehingga pertanyaan kedua bisa memperlambat keadaan” with “sehingga bertambahnya usia koin secara keseluruhan bisa memperlambat pergerakan bitcoin”.
- **F64** (major, segment 198): The heading “Koin kecil” does not identify bitcoin. Read on its own, it can be taken as a finding about small-denomination currency generally.  
  Proposed fix: Koin bitcoin bernilai kecil lebih sering dibelanjakan daripada dulu
- **F65** (critical, segment 201): “Di depan yang lebih besar dari dua ukuran lainnya” points readers to the larger coin size. The comparator is whichever of the other two size groups had the higher result.  
  Proposed fix: (hasil koin kecil lebih tinggi +0,22 per tahun daripada hasil tertinggi di antara dua kelompok ukuran lainnya, dengan rentang +0,14 sampai +0,33)
- **F66** (critical, segment 201): In the four-quarter counterfactual, “hasilnya belum jelas” presents the unresolved result without marking it as the outcome under that alternative. The English keeps both the bound and the verdict conditional.  
  Proposed fix: Jika rentangnya dihitung dari blok empat kuartal, bukan dua, batas bawahnya akan menjadi 0,042 dan hasilnya akan tergolong belum terjawab.
- **F67** (major, segment 201): “Koin kecil berperilaku berbeda” gives the coins behaviour. The observation is about their pattern of movement, not the behaviour or motives of anyone moving them.  
  Proposed fix: Ini menunjukkan bahwa pola perpindahan koin kecil berbeda. Ini tidak menunjukkan penyebabnya.
- **F68** (critical, segment 234): “Apakah koin seusia dibelanjakan lebih jarang” makes the second counterfactual a frequency measure. In this comparison the age mix is fixed to see whether the amount of bitcoin spent relative to the stock fell.  
  Proposed fix: Perbandingan itu menunjukkan apakah, pada komposisi usia yang sama, jumlah bitcoin yang dibelanjakan relatif terhadap persediaannya lebih kecil daripada sebelumnya.
- **F69** (major, segment 239): The standalone chart title “Bertambahnya usia koin ... penurunan pembelanjaan” does not identify bitcoin or tell the reader what declined.  
  Proposed fix: Bertambahnya usia koin bitcoin bisa menjelaskan 37% sampai 60% penurunan jumlah bitcoin yang dibelanjakan
- **F70** (major, segment 240): “Porsi penurunan ... usia koin” leaves the standalone subtitle without a named subject or a clear quantity that declined.  
  Proposed fix: Porsi penurunan jumlah bitcoin yang dibelanjakan yang bisa dijelaskan oleh bertambahnya usia koin, dalam 27 pengelompokan
- **F71** (major, segment 253): “Tiga ukuran koin minimum, yang nyaris tidak berbeda” says the three minimum size thresholds are almost identical. What barely differs is the result when the minimum threshold is varied.  
  Proposed fix: setiap titik mewakili satu putaran (dengan tiga pilihan periode awal dan tiga pilihan ukuran minimum koin; variasi ukuran minimum hampir tidak mengubah hasil)
- **F72** (major, segment 256): “Dijelaskan oleh usia saja” omits the aging of the stock and can be read as the effect of the age of an individual coin.  
  Proposed fix: Porsi terendah yang dijelaskan oleh perubahan komposisi usia saja
- **F73** (critical, segment 266): “Koin lama dibelanjakan lebih sering” states a frequency result and does not name bitcoin in the heading. The following evidence is about the share of bitcoin in older coins spent per year.  
  Proposed fix: Porsi bitcoin yang dibelanjakan dari koin berusia lebih tua lebih besar daripada dulu
- **F74** (critical, segment 267): “Koin yang lebih tua dibelanjakan lebih sering” claims greater frequency. The 2% and 22% figures measure how much of the bitcoin in those coins was spent per year, not how frequently individual coins were spent.  
  Proposed fix: Ada satu pola deskriptif lain yang bukan bagian dari uji: porsi bitcoin yang dibelanjakan dari koin berusia lebih tua lebih besar daripada dulu. Dari koin berusia empat sampai delapan tahun, sekitar 2% bitcoinnya dibelanjakan per tahun selama 2013–16 dan sekitar 22% selama 2022–25 (periode ini sedikit berbeda dari periode yang diuji).
- **F75** (critical, segment 268): “Lebih sering ... lebih jarang” makes the two comparisons about frequency. The chart compares the annual share of bitcoin value spent for each age group.  
  Proposed fix: Porsi yang dibelanjakan dari bitcoin yang tidak berpindah selama bertahun-tahun lebih besar daripada dulu, tetapi masih lebih kecil daripada porsi bitcoin baru yang dibelanjakan
- **F76** (major, segment 269): “Koin yang sudah menunggu” makes the coins agents that waited. The time variable is how long they had gone unspent.  
  Proposed fix: Porsi bitcoin yang dibelanjakan dalam setahun dari koin yang sebelumnya tidak dibelanjakan selama empat sampai delapan tahun
- **F77** (critical, segment 286): “Makin rendah berarti makin jarang dibelanjakan” tells readers that the vertical position measures frequency. It measures the share of bitcoin value spent per year.  
  Proposed fix: Dari kiri ke kanan, usia koin makin tinggi; makin rendah posisi garis, makin kecil porsi bitcoin yang dibelanjakan dalam setahun.
- **F78** (major, segment 299): The repeated chart title “Koin kecil berusia dua tahun ...” again fails to identify bitcoin.  
  Proposed fix: <b>Koin bitcoin bernilai kecil yang berusia dua tahun kini lebih sering dibelanjakan daripada pada 2013–16.</b>
- **F79** (critical, segment 300): “Koin yang lebih tua saja akan menjelaskan” presents the estimate as a future explanation before giving the condition separately. The approximate half is a model result under unchanged spending rates by age.  
  Proposed fix: Jika koin pada tiap usia dibelanjakan sesering pada 2013–16, perubahan komposisi usia saja diperkirakan menjelaskan sekitar separuh penurunan (rentang 39% sampai 96%).
- **F80** (critical, segment 302): “Pembelanjaan yang lebih jarang pada setiap usia” changes the second explanation from less bitcoin spent at each age to a lower frequency. The sentence explicitly concerns the amount of bitcoin moving.  
  Proposed fix: Untuk jumlah bitcoin yang bergerak, hasilnya sejalan dengan dua penjelasan: koin bertambah tua dan jumlah bitcoin yang dibelanjakan dari koin pada tiap usia berkurang. Bukti yang ada belum dapat menentukan besarnya kontribusi masing-masing.
- **F81** (critical, segment 310): “Menurunkannya menjadi separuh yang belum terjawab” attaches the unresolved verdict to “half” and does not clearly distinguish the revised estimate from the classification.  
  Proposed fix: Putaran pertama menunjukkan bahwa sebagian besar perlambatan berasal dari bertambahnya usia koin. Setelah dihitung secara tepat koin mana yang sudah ada pada setiap awal periode, perkiraan porsi tersebut turun menjadi sekitar separuh dan hasilnya tergolong belum terjawab.
- **F82** (major, segment 331): “Pendamping yang dikoreksi loader” suggests the loader corrected the companion, rather than the companion incorporating the loader correction.  
  Proposed fix: versi pendamping dengan koreksi pada loader (nilai yang dibelanjakan pada 2009 dikurangkan; versi 2.1) beserta keluarannya
- **F83** (major, segment 333): “Pada pendamping yang dikoreksi loader” misidentifies what was corrected and leaves it unclear that the script runs on the companion's data.  
  Proposed fix: pada data versi pendamping dengan koreksi pada loader
- **F84** (critical, segment 335): “Tidak menunjukkan urutannya” means the timestamp does not show the order at all. The English makes the narrower evidentiary claim that it does not prove the order.  
  Proposed fix: sehingga cap waktu itu tidak membuktikan urutan tersebut.
- **F85** (major, segment 352): “Kesalahan loader 2009” can be read as an error in a loader from 2009. The defect was that spending in 2009 was not deducted.  
  Proposed fix: keduanya menemukan bahwa loader tidak mengurangkan nilai yang dibelanjakan pada 2009
- **F86** (critical, segment 354): “Belum selesai” can imply that the reconciliation has started. “Jika ada hal material yang berubah” also loses the specific trigger for a new version: a material change resulting from that reconciliation.  
  Proposed fix: Belum dilakukan. Jika rekonsiliasi itu menghasilkan perubahan yang substantif, versi baru akan diterbitkan.
- **F87** (major, segment 360): “Kecepatan pembelanjaan nilai” reads like the speed of spending value, rather than a spending measure calculated by value and distinguished from the count measure.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">Kecepatan pembelanjaan persediaan yang sudah ada berdasarkan nilai</a> <span class="muted">(versi 1)</span>
- **F88** (major, segment 361): “Kecepatan pembelanjaan hitungan” does not tell readers what is counted or distinguish this measure clearly from the value-based one.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">Kecepatan pembelanjaan persediaan yang sudah ada berdasarkan jumlah koin</a> <span class="muted">(versi 1)</span>

## Could not verify

- The rendered axes are not supplied. In segments 270, 278, and 286, the English “jumps by ten” is ambiguous between an additive increment and a tenfold step. The Indonesian “melompat sepuluh” does not resolve this; the rendered scale or chart data are needed before choosing the wording.
- The exact Indonesian headings referenced in segments 182 and 234 could not be checked. The heading for “What survives the alternatives” is not included, and the quoted chart title “Older coins explain part of the slowdown” does not match a supplied English title verbatim.
- The official Indonesian title of the related study cited in segments 101 and 105 is not supplied. The proposed bracketed wording restores the meaning of the English title; it could not be checked against the target page's published title.
