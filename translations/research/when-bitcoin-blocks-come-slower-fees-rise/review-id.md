# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8f9e6c4fb740e60a18d285d246491ea4a0f775d6a8a8413575017cc20154bdf6`; 26335 tokens in, 11847 out; about $0.09.

## Verdict

Only after the fixes below. Several summaries obscure that the largest change was in fee rates at the low end of the market. The translation also blurs the distinction between a completed test with an unresolved result and an unfinished test, and misstates several technical definitions and decision rules.

## Findings

- **F1** (major, segment 2): “Terbesar di ujung murah” leaves unclear what was greatest. The English says the fee-rate changes were largest at the low end.  
  Proposed fix: Pada 2016–2024, tarif biaya Bitcoin naik ketika blok datang lebih lambat dan turun ketika blok datang lebih cepat. Perubahan tarif biaya paling besar terjadi di segmen bertarif rendah. Pertanyaan tentang keterisian blok dan konsentrasi pool belum terjawab.
- **F2** (critical, segment 8): “Transaksi termurah bergerak paling besar” suggests that the transactions themselves moved, rather than that their fee rates changed the most.  
  Proposed fix: <b>Dari 2016 hingga 2024, ketika blok datang 10% lebih lambat, tarif biaya tipikal sekitar 36% lebih tinggi, dan kenaikan tarif biaya paling besar terjadi pada transaksi dengan tarif terendah.</b>
- **F3** (critical, segment 12): “Transaksi termurah bergerak paling besar” does not identify the measured change, and “79% lebih tinggi” and “16% lebih tinggi” have no clear referent. Both percentages describe fee rates.  
  Proposed fix: <b>Tarif biaya paling banyak naik pada transaksi dengan tarif terendah:</b> tarif biaya sekitar 79% lebih tinggi di segmen bertarif rendah (<dfn>interval 95%</dfn>: 46% hingga 104%) dan sekitar 16% lebih tinggi di segmen bertarif tinggi (<dfn>interval 95%</dfn>: 8% hingga 24%).
- **F4** (critical, segment 13): “Data tidak menyelesaikan keduanya” can mean the data did not resolve both questions, leaving open whether it resolved one. The English says it resolved neither.  
  Proposed fix: Data tidak memberikan jawaban pasti untuk satu pun dari kedua pertanyaan itu.
- **F5** (critical, segment 14): “Apa yang dimaksudkan penambang” can refer to what miners meant by something. The limitation is that the study cannot determine their intentions.  
  Proposed fix: <b>Perilaku, bukan niat:</b> studi ini tidak dapat menunjukkan niat penambang mana pun dan tidak mengesampingkan kemungkinan bahwa pool tertentu menahan ruang blok.
- **F6** (major, segment 23): “Periode berkisar dari sekitar 104 hingga 175 blok per hari” makes the periods themselves the subject of the range. The figures are the daily rates observed across periods, not period lengths.  
  Proposed fix: Grafik garis jumlah blok per hari dalam setiap periode kesulitan dua minggu, 2016 hingga 2024, dibandingkan dengan target 144 blok per hari; laju antarperiode berkisar dari sekitar 104 hingga 175 blok per hari.
- **F7** (major, segment 25): “Periode berkisar dari sekitar 104 hingga 175 blok per hari” does not clearly identify the daily block rates as what varies across periods.  
  Proposed fix: Grafik garis jumlah blok per hari dalam setiap periode kesulitan dua minggu, 2016 hingga 2024, dibandingkan dengan target 144 blok per hari; laju antarperiode berkisar dari sekitar 104 hingga 175 blok per hari.
- **F8** (major, segment 39): “Hubungan hasil pencocokan” can suggest that observations were matched. The orange line shows the relationship estimated by fitting the model.  
  Proposed fix: Garis oranye: hubungan yang diestimasi oleh model. 3 pasangan yang berada di luar batas grafik digambar pada tepinya.
- **F9** (major, segment 45): “Hubungan hasil pencocokan” can suggest matching observations rather than estimating the relationship shown by the line.  
  Proposed fix: Garis oranye: hubungan yang diestimasi oleh model. 3 pasangan yang berada di luar batas grafik digambar pada tepinya.
- **F10** (major, segment 46): “Hubungan hasil pencocokan” can be read as a relationship derived by matching the pairs, not the fitted relationship adjusted for bitcoin price.  
  Proposed fix: Garis itu menunjukkan hubungan yang diestimasi oleh model setelah memperhitungkan harga bitcoin.
- **F11** (major, segment 49): “Transaksi termurah bergerak paling besar” does not say what moved. The heading describes a change in fee rates, not in the transactions themselves.  
  Proposed fix: Tarif biaya paling banyak berubah pada transaksi dengan tarif terendah
- **F12** (critical, segment 50): “Tarif biaya yang dibayar sepersepuluh termurah dari ruang setiap blok” makes the cheapest tenth of the space sound like the payer. The tenth refers to the share of each block’s space for which the rate was paid.  
  Proposed fix: Kami mengukur respons pada tiga titik: segmen bertarif rendah (tarif biaya yang dibayar untuk sepersepuluh ruang termurah di setiap blok), bagian tengah, dan segmen bertarif tinggi (tarif biaya untuk sepersepuluh ruang termahal).
- **F13** (major, segment 51): “Ujung murah bergerak jauh lebih besar” does not identify the response being compared. “Selisih antara ujung murah dan ujung mahal” can then be read as a gap in fee levels, rather than a gap in how strongly the two ends responded.  
  Proposed fix: Tarif biaya di segmen bertarif rendah berubah jauh lebih besar. Ketika blok datang 10% lebih lambat, tarif biaya di segmen bertarif rendah sekitar 79% lebih tinggi (rentang 46% hingga 104%); di tengah sekitar 36% lebih tinggi; dan di segmen bertarif tinggi sekitar 16% lebih tinggi (rentang 8% hingga 24%). Perbedaan respons antara segmen bertarif rendah dan tinggi tetap terlihat dalam setiap cara kami menjalankan pengujian.
- **F14** (major, segment 52): “Ujung murah pasar biaya bergerak paling besar” leaves unclear whether the heading describes a change in fee rates or a change in that market segment.  
  Proposed fix: Tarif biaya paling banyak berubah di segmen pasar bertarif rendah
- **F15** (critical, segment 66): “Yang benar-benar pertama” puts the emphasis on being genuinely first. The English qualifies the check as genuinely out of sample, in contrast to the tests on data the authors had already seen.  
  Proposed fix: Pemeriksaan pertama yang benar-benar menggunakan data di luar sampel akan menggunakan data dari 2027.
- **F16** (critical, segment 67): “Tidak terbukti” can read as a negative verdict on the effect. “Not established” means the evidence does not settle whether fullness strengthens the effect, and the authors report no direction.  
  Proposed fix: <b>Apakah blok yang penuh membuat efeknya lebih kuat?</b> Jika biaya naik semata-mata karena ruang menjadi langka, efeknya seharusnya lebih kuat ketika blok sudah penuh. Data belum dapat memastikan hal ini. Estimasinya terlalu tidak pasti untuk mengesampingkan kemungkinan bahwa tidak ada perbedaan sama sekali, dan definisi blok "penuh" yang sedikit berbeda membalik arah estimasi. Karena itu, kami tidak melaporkan arah efeknya: <b>belum dapat dipastikan</b>.
- **F17** (critical, segment 68): “Kalaupun ada perbedaan, lebih lemah” can be read as saying that any real difference must be in the weaker direction. The English describes the tendency of the estimates, not a conclusion about the direction of any real effect.  
  Proposed fix: Dengan kedua cara pengukuran, estimasi mengarah ke kebalikan dari prediksi pembatasan: respons cenderung lebih lemah, bukan lebih kuat, ketika penambangan lebih terkonsentrasi.
- **F18** (major, segment 74): “Konsentrasi (rendah)” reads as a subgroup with low concentration. The chart caption identifies this as the estimate using the lower-bound concentration scenario.  
  Proposed fix: Konsentrasi (batas bawah)
- **F19** (major, segment 75): “Konsentrasi (tinggi)” reads as a subgroup with high concentration, rather than the estimate using the upper-bound concentration scenario.  
  Proposed fix: Konsentrasi (batas atas)
- **F20** (major, segment 80): “Konsentrasi (rendah)” labels a concentration level rather than the lower-bound measurement scenario used for the estimate.  
  Proposed fix: Konsentrasi (batas bawah)
- **F21** (major, segment 81): “Konsentrasi (tinggi)” labels a concentration level rather than the upper-bound measurement scenario used for the estimate.  
  Proposed fix: Konsentrasi (batas atas)
- **F22** (critical, segment 83): “Ukuran tinggi” and “ukuran rendah” can be mistaken for high and low concentration levels. What lies wholly to the right of zero or crosses zero is the interval for each of the two measurement scenarios.  
  Proposed fix: Untuk konsentrasi, aturan kami mensyaratkan agar hasil dari kedua cara pengukuran sejalan: seluruh rentang estimasi untuk skenario batas atas berada di kanan nol (respons lebih lemah, kebalikan dari prediksi pembatasan), tetapi rentang untuk skenario batas bawah melintasi nol, sehingga pertanyaan itu juga tetap terbuka.
- **F23** (critical, segment 85): “Apa yang dimaksudkan penambang mana pun” can refer to the meaning of a miner’s words or actions, rather than the miner’s intentions.  
  Proposed fix: Tidak satu pun dari hasil ini menunjukkan niat penambang mana pun.
- **F24** (critical, segment 87): “Tidak menghitungnya sebagai bukti ke salah satu arah” can suggest that the years are excluded as evidence in only one direction. The study counts them as evidence neither for nor against the relationship.  
  Proposed fix: Kami melaporkan kedua tahun ini secara terpisah sebagai deskripsi, bukan sebagai bukti yang mendukung ataupun menyangkal hubungan tersebut.
- **F25** (major, segment 91): “Kami membatasi ketidakpastian itu” suggests reducing the uncertainty. The study instead shows what different assignments of blocks yield without guessing which pool mined them.  
  Proposed fix: Alih-alih menebak, kami menggambarkan ketidakpastian itu dengan menghitung hasil berdasarkan dua skenario pengelompokan blok.
- **F26** (critical, segment 96): “Uji konsentrasi kami belum jelas” can mean the test itself is unclear, rather than that the completed test did not resolve the question. “Berlawanan dengan pembatasan” also leaves out that it was the prediction of restriction that the extra check ran counter to.  
  Proposed fix: Hasil uji konsentrasi kami belum menjawab pertanyaan itu, dan pemeriksaan tambahan yang memperhitungkan berlalunya waktu mengarah ke hasil yang berlawanan dengan prediksi pembatasan ruang.
- **F27** (major, segment 98): “Perlambatan blok yang sederhana” means a simple slowdown, not a modest one. “Berjalan bersama” also obscures the intended association between a small slowdown and a large rise.  
  Proposed fix: Perlambatan kecil dalam laju kedatangan blok disertai kenaikan besar pada tarif biaya, dan kenaikan persentase terbesar terjadi di segmen pasar bertarif rendah.
- **F28** (critical, segment 100): “Pengujian akhir tidak menetapkan keduanya” can mean the final test failed to establish both answers together, rather than that it established neither.  
  Proposed fix: Eksplorasi awal kami mengarah pada kemungkinan jawaban atas pertanyaan tentang keterisian dan konsentrasi, tetapi pengujian akhir tidak memberikan jawaban pasti untuk satu pun dari kedua pertanyaan itu.
- **F29** (major, segment 107): “Sedang datang lambat” changes the condition from a recent pattern of slow block arrivals to what is happening at the instant of sending. “Apa yang dimaksudkan” also makes the disclaimer sound like it is about what miners meant rather than what they intended.  
  Proposed fix: Jika Anda mengirim bitcoin ketika belakangan ini blok datang lebih lambat, perkirakan bahwa Anda akan membayar lebih, terutama jika biasanya Anda membayar biaya minimum. Temuan ini tidak menunjukkan niat penambang mana pun dan bukan pandangan tentang bitcoin sebagai investasi.
- **F30** (critical, segment 114): “Pengujian kami ... belum terselesaikan” says the test has not been completed. The test was completed; its result did not settle the prediction.  
  Proposed fix: Hasil pengujian kami belum menjawab apakah pembatasan ruang membuat biaya lebih sensitif ketika penambangan terkonsentrasi, dan tidak ada bagian dari studi ini yang mengukur niat siapa pun.
- **F31** (critical, segment 116): “Tidak menghitungnya sebagai bukti ke salah satu arah” leaves room for a reading in which the years are excluded as evidence in just one direction.  
  Proposed fix: Kami menampilkan kedua tahun itu secara terpisah dan tidak menggunakannya sebagai bukti yang mendukung ataupun menyangkal hubungan tersebut.
- **F32** (major, segment 120): “Pelaksana” suggests a person or organization. Here “runner” is the script for running the new test.  
  Proposed fix: Pengujian pada periode 2027 akan menggunakan skrip pengujian dan aturan tersendiri yang ditetapkan sebelum periode-periode itu diperiksa. Pengujian tersebut akan diterbitkan sebagai versi baru bertanggal, dan versi ini akan tetap disimpan.
- **F33** (critical, segment 135): “Log imbal hasil harga BTC” reads as taking the logarithm of the price return. The model uses the logarithmic return of the BTC price.  
  Proposed fix: Untuk periode yang berurutan, Δlog biaya<sub>q</sub> = a + b·Δlog(blok/hari) + c·(imbal hasil logaritmik harga BTC) dengan OLS, 2016–2024 (241 pasangan).
- **F34** (critical, segment 135): “Batas atas ambang” assigns the upper bound to the decision threshold. It is the interval’s upper bound that must be below the threshold.  
  Proposed fix: H1 kemiringan untuk tarif biaya median -2,89 (interval 95%: -3,62 hingga -1,82; kriteria: batas atas interval &lt; −0,5): <b>didukung</b>.
- **F35** (critical, segment 135): “Selisih keterisian” makes -49% a difference in fullness. H2 measures the difference in slopes between fuller and slacker periods, scaled by the absolute slope.  
  Proposed fix: H2 selisih kemiringan antara periode dengan blok lebih penuh dan periode dengan blok lebih longgar, sebagai proporsi dari |kemiringan|: -49% (-144% hingga +14%), <b>belum terselesaikan</b>.
- **F36** (major, segment 137): “Analisis sejarah yang sama” can be read as repeating the same historical analysis. “Same-history” means that the frozen analysis used the same data already examined during exploration.  
  Proposed fix: Satu analisis (P020) yang dibekukan menggunakan kembali data historis dari tahap eksplorasi. Ini bukan uji buta dan bukan konfirmasi dengan data yang disisihkan: setiap blok sudah diperiksa pada tahap eksplorasi.
- **F37** (major, segment 140): “Tidak buta, tidak disisihkan” does not say that it was the data that were not held out, obscuring the status of the test.  
  Proposed fix: <b>Bukan uji buta, tanpa data yang disisihkan:</b>
- **F38** (major, segment 140): “Pelaksana satu tahun” sounds like a person appointed for one year. The text refers to a script designed to run the check on a one-year window.  
  Proposed fix: Skrip untuk menjalankan pengujian pada data satu tahun, ukuran minimum sampel yang memenuhi syarat, dan aturan penafsiran hasil akan diberi versi, diuji, dan diberi cap waktu sebelum satu pun periode 2027 diperiksa; dalam bentuknya saat ini, skrip yang dibekukan tidak dapat menjalankan pengujian untuk jendela satu tahun.
- **F39** (critical, segment 143): “Keluar dari blok terkonfirmasi” suggests transactions being removed after confirmation. The mechanism is that lower-fee transactions are no longer selected for inclusion.  
  Proposed fix: Jika transaksi bertarif lebih rendah tidak lagi masuk ke blok, p10 blok dapat naik meskipun tidak ada yang mengubah tawarannya. Jadi, perubahan tawaran dan seleksi transaksi sama-sama merupakan mekanisme yang mungkin.
- **F40** (major, segment 145): “Bawaan biaya dompet” can be read as an inherent wallet charge rather than a default fee setting. “Tarif biaya yang terkonfirmasi” also attaches confirmation to rates rather than to the transactions whose rates are measured.  
  Proposed fix: <b>Alternatif yang belum diuji:</b> pengaturan tarif biaya bawaan dompet dan penetapan ulang tarif, pengelompokan transaksi oleh bursa dan permintaan layanan, penaikan biaya dan pemilihan paket, serta perubahan protokol seperti SegWit dapat mengubah komposisi tarif biaya transaksi yang terkonfirmasi atau kapasitas blok. Sebagian faktor ini terutama berpengaruh di segmen bertarif rendah.
- **F41** (critical, segment 145): “Tidak mengendalikan permintaan transaksi” can read as a claim about what the price return does to demand. The English states a limitation of the statistical control.  
  Proposed fix: Memasukkan imbal hasil harga bitcoin pada periode kedua tidak berarti model telah memperhitungkan permintaan transaksi, volatilitas, atau perubahan rezim.
- **F42** (major, segment 146): “Penarikan ... kekurangan peringkat” suggests a problem with rankings. “Rank-deficient” refers to the rank of the regression matrix in a bootstrap draw.  
  Proposed fix: Audit yang mengulang 2.000 pengambilan sampel ulang (beserta variasi panjang blok bootstrap dan definisi keterisian) tidak menemukan sampel ulang dengan hasil tak terdefinisi atau matriks regresi yang tidak berpangkat penuh. Karena itu, aturan protokol dengan ambang 2,5% untuk sampel ulang yang hasilnya tak terdefinisi tidak terpicu, dan tidak ada klasifikasi yang berubah.
- **F43** (major, segment 149): “Memberi kualifikasi” can suggest certifying or validating a finding. Here later evidence can qualify a finding by narrowing or limiting what it supports.  
  Proposed fix: Status hanya berubah ketika bukti berikutnya mereplikasi suatu temuan, menunjukkan bahwa klaimnya perlu dibatasi, atau bertentangan dengannya; laporan ini tidak pernah ditulis ulang.
- **F44** (critical, segment 150): “Tarif biaya blok median” can mean the fee rate of a median block. The median is a statistic of block fee rates, not a block chosen as the median.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">F1</a> · Observasi · <b>Didukung</b></span><br>Pada 2016–2024, median tarif biaya blok berubah sebesar -2,89 poin log untuk setiap satu poin log perubahan jumlah blok per hari antara periode kesulitan yang berurutan (-3,62 hingga -1,82), setelah memperhitungkan imbal hasil harga.
- **F45** (critical, segment 164): “Median pangsa blok penuh jendela (≥ 3.998.000 WU)” can attach the weight threshold to the median share. The threshold defines which individual blocks count as full; the periods are split at the median share of such blocks.  
  Proposed fix: H2: kemiringan untuk periode yang lebih penuh dikurangi kemiringan untuk periode yang lebih longgar, sebagai proporsi dari |kemiringan median|. Periode dibagi pada median pangsa blok penuh dalam jendela pengujian; blok dihitung penuh jika bobotnya ≥ 3.998.000 WU. Didukung jika batas atas ≤ −25%; kelas lain ditetapkan dalam protokol.
- **F46** (critical, segment 167): “Keduanya berlawanan” can mean the two estimates oppose each other. The comparison is with the restriction prediction. “Arah pembatasan yang material” also attaches materiality to the direction rather than to the size of the interaction.  
  Proposed fix: Lima kelas yang saling lepas untuk setiap batas. Secara keseluruhan, hasil disebut "konsisten" hanya jika kedua batas menunjukkan interaksi material searah dengan prediksi pembatasan; hasil disebut "tidak didukung" hanya jika keduanya menunjukkan arah yang berlawanan dengan prediksi pembatasan atau tidak menunjukkan interaksi material. Selain itu, hasilnya belum terselesaikan.
- **F47** (critical, segment 175): “Bagian keterisian -29% hingga -68%” can be read as a share of blocks that were full. The percentages describe the difference in slopes scaled by the absolute median slope. “Menghapus satu tahun setiap kali” also leaves unclear that each run drops a different single year, rather than dropping years cumulatively.  
  Proposed fix: <b>Mengulang analisis dengan mengeluarkan satu tahun yang berbeda pada tiap pengujian (2016–2024):</b> kemiringan untuk tarif biaya median -2,41 hingga -3,11; selisih kemiringan antara segmen bertarif rendah dan tinggi -3,55 hingga -4,41; selisih kemiringan menurut keterisian sebagai proporsi dari nilai absolut kemiringan median -29% hingga -68%; konsentrasi (kedua batas) +17% hingga +119%.
- **F48** (critical, segment 180): “Persentil biaya nol” can be read as a zero percentile of total fees. The exclusion rule uses the defined fee-rate percentile.  
  Proposed fix: Pasangan tanpa data imbal hasil harga atau dengan persentil tarif biaya bernilai nol dikeluarkan.
- **F49** (critical, segment 185): “Pengujian itu belum terselesaikan” implies an unfinished test. The test was run but did not resolve the prediction.  
  Proposed fix: Kami menguji satu prediksi dari mekanisme mereka, yaitu bahwa respons tarif biaya terhadap pasokan menguat ketika konsentrasi meningkat. Hasil uji itu belum menjawab apakah prediksi tersebut berlaku.
- **F50** (major, segment 199): “Diajukan setelah dijalankan” leaves the subject of “dijalankan” unstated and can attach it to the timestamp or manifest. The disclosure refers specifically to submission after the test run.  
  Proposed fix: Cap waktu Bitcoin untuk manifes P020, diajukan setelah pengujian dijalankan (17:01:47 UTC)
- **F51** (major, segment 205): “Persentil biaya” labels the data as percentiles of fee amounts rather than percentiles of fee rates.  
  Proposed fix: persentil tarif biaya
- **F52** (major, segment 234): “Meskipun situs ini tidak” leaves the condition incomplete: it does not explicitly say that the copies remain available even if the site becomes unavailable.  
  Proposed fix: Saat diterbitkan, halaman ini beserta data dan kodenya disimpan di arsip publik independen agar tetap tersedia sekalipun situs ini tidak lagi dapat diakses.

## Could not verify

- Which axis labels appear on the rendered scatterplot. Segment 38 describes changes, whereas segment 44 describes levels; each translation follows its own English segment.
