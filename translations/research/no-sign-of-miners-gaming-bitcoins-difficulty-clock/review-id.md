# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f45949c75311327da403a5f2008fc03338c4c782a8145214692b5426884113d4`; 39793 tokens in, 15901 out; about $0.24.

## Verdict

Only after the fixes below. The translation omits a limitation in the description, sometimes blurs the difference between when blocks arrived and the times recorded on them, and changes the force of several hypothetical or qualified claims. Some chart text and methods passages also need correction so readers can tell what the reported numbers measure.

## Findings

- **F1** (major, segment 1): “Penambang Bitcoin bisa melambat bersama” says the miners could slow down themselves, not that together they could slow Bitcoin down. “Apakah itu terjadi?” also drops the question of whether the miners did it.  
  Proposed fix: Penambang Bitcoin bisa bersama-sama memperlambat kemunculan blok Bitcoin. Apakah mereka melakukannya?
- **F2** (critical, segment 2): “Efek kecil tak dapat disingkirkan” omits isolated effects. “Agar kesulitan berikutnya turun” also implies an actual drop in difficulty rather than making the next adjustment easier than it otherwise would be.  
  Proposed fix: Dari 2009 hingga 2026, tidak ada bukti bahwa penambang Bitcoin memperlambat kemunculan blok atau menggeser waktu yang tercatat pada blok agar penambangan lebih mudah setelah penyesuaian kesulitan berikutnya. Efek kecil atau terisolasi tidak dapat dikesampingkan.
- **F3** (major, segment 5): “Dorongan pada waktu yang tercatat” is an opaque calque for a shift in the recorded times, one of the two things measured.  
  Proposed fix: Kami memeriksa data waktu blok dari seluruh jaringan. Secara rata-rata, kami tidak menemukan perlambatan maupun pergeseran maju pada waktu yang tercatat yang cukup besar untuk dianggap bermakna.
- **F4** (critical, segment 9): “Setiap periode selang-seling” does not clearly say that one out of every two periods was tested. “Tetap melambat” can mean the miners kept slowing down, rather than that they might have slowed down despite the cost just described.  
  Proposed fix: Catatan publik Bitcoin memungkinkan kami memeriksanya. Kami menguji 235 periode dua minggu, dengan mengambil satu dari setiap dua periode sejak Desember 2009 hingga akhir November 2026. Kami mencari tanda dalam data waktu blok di seluruh jaringan bahwa para penambang secara keseluruhan tetap memilih untuk melambat meski ada kerugian tersebut.
- **F5** (major, segment 12): In this standalone finding, “pola waktu blok” can mean the same thing as “pola waktu yang tertulis pada blok,” obscuring the distinction between the two measurements.  
  Proposed fix: <b>Dalam 235 periode dua minggu Bitcoin, rata-rata di seluruh jaringan tidak menunjukkan pola yang cukup besar untuk dianggap bermakna, baik pada laju kemunculan blok maupun pada waktu yang tertulis pada blok.</b>
- **F6** (critical, segment 15): “Belum cukup” introduces a not-yet qualification. “Kami menetapkan 5%” also fails to make clear that the threshold had already been set.  
  Proposed fix: Pada hari terakhir setiap periode dua minggu, blok muncul rata-rata hanya 1,6% lebih lambat dibandingkan dengan hari-hari di tengah periode. Angka itu tidak mencapai ambang 5% yang telah kami tetapkan sebelumnya.
- **F7** (major, segment 16): “Seberapa akhir” and “bertanggal 74 detik lebih akhir” make the finding read like a statement about a calendar date, without a clear reference for the 74-second difference.  
  Proposed fix: Seberapa jauh waktu yang tertulis pada blok bergeser maju? Rata-rata, cap waktu blok terakhir setiap periode dua minggu tercatat 74 detik lebih maju dari perkiraan. Sebelumnya, kami menetapkan 600 detik sebagai besaran yang akan dianggap bermakna jika tercapai.
- **F8** (critical, segment 23): “Sekelompok penambang tetap bisa menggeser rata-rata itu” describes a general ability, rather than the possibility that a group affected the average during the studied periods. “Menutup salah satunya” also leaves the purpose of the rule change unclear.  
  Proposed fix: Masih mungkin bahwa sekelompok penambang telah menggeser rata-rata itu, tetapi data ini tidak dapat menunjukkan apa yang dilakukan kelompok mana pun. Studi ini juga tidak menyatakan bahwa serangan terhadap aturan itu mustahil. Usulan perubahan aturan, <a href="https://bips.dev/54">BIP 54</a>, bertujuan mencegah salah satu bentuk serangan, yaitu penulisan cap waktu blok yang tidak sesuai dengan waktu sebenarnya oleh penambang yang menguasai sebagian besar daya komputasi. Studi ini tidak menguji serangan tersebut maupun apakah usulan itu akan berhasil jika diterapkan.
- **F9** (major, segment 25): “Kumpulan transaksi Bitcoin berjalan 1,4% lebih lambat” can be read as slower transaction processing, rather than longer intervals between batches.  
  Proposed fix: Selang kemunculan kumpulan transaksi Bitcoin 1,4% lebih panjang dari biasanya pada hari ke-14
- **F10** (major, segment 26): “Blok baru lebih lambat” does not say that the blocks appeared more slowly, and “235 rentang” leaves the sample counted by 235 unclear.  
  Proposed fix: Apakah blok Bitcoin muncul lebih lambat menjelang akhir periode dua minggu? Rata-rata harian dari 235 periode.
- **F11** (major, segment 27): “Bitcoin tidak pernah berjalan lebih dari 1,4% lebih lambat” can be read as a claim about Bitcoin's overall operation rather than the average intervals plotted in this chart.  
  Proposed fix: Bagan garis dengan satu titik per hari selama 14 hari. Setiap titik adalah rata-rata dari 235 periode dua minggu. Pada grafik rata-rata ini, selang antarblok Bitcoin tidak pernah lebih dari 1,4% di atas biasanya dan paling panjang pada hari ke-14. Garis putus-putus pada 5% hanya sebagai acuan skala.
- **F12** (major, segment 33): The repeated alt text uses “Bitcoin tidak pernah berjalan” for a comparison of average intervals between blocks, leaving the plotted measurement unclear on its own.  
  Proposed fix: Bagan garis dengan satu titik per hari selama 14 hari. Setiap titik adalah rata-rata dari 235 periode dua minggu. Pada grafik rata-rata ini, selang antarblok Bitcoin tidak pernah lebih dari 1,4% di atas biasanya dan paling panjang pada hari ke-14. Garis putus-putus pada 5% hanya sebagai acuan skala.
- **F13** (major, segment 39): “Uji itu sendiri, yang diukur secara berbeda” says that the test is measured differently, rather than that the test measures the slowdown differently. “Garis ... adalah skala” also fails to explain the line's role as a visual reference.  
  Proposed fix: Garis putus-putus pada 5% ditampilkan sebagai acuan skala. Dalam uji itu sendiri, perlambatan diukur dengan cara berbeda dan hasilnya 1,6%.
- **F14** (major, segment 45): “Hari terakhir ... tetap dekat dengan trennya” obscures what stayed close to trend. “Dikurangi perbandingan yang sama dari tengah periode” leaves unclear which comparison is subtracted from which.  
  Proposed fix: Namun, dalam 470 periode yang memenuhi syarat sejak Desember 2009, laju kemunculan blok pada hari terakhir sebelum penyesuaian kesulitan tetap dekat dengan tren pada kedua paruh data. Setelah hasil perbandingan di tengah periode dikurangkan dari hasil perbandingan pada hari terakhir, angkanya −0,8% pada satu paruh dan +1,6% pada paruh lainnya, keduanya dalam batas 2%.
- **F15** (major, segment 46): “Mengangkat hari terakhir” literally says the slowdown would lift the day, not raise its plotted value.  
  Proposed fix: Jika terjadi perlambatan sebelum penyesuaian kesulitan, angka untuk hari terakhir akan cenderung naik, meskipun garis lurus itu menyerap sebagian kenaikannya.
- **F16** (critical, segment 48): “Blok penutup rentang Bitcoin berjalan 32 hingga 131 detik di belakang” reads as a delay in block arrival. The chart is about the recorded times on the last blocks of two-week periods.  
  Proposed fix: Cap waktu blok terakhir tiap periode dua minggu Bitcoin rata-rata 32 hingga 131 detik lebih maju dari perkiraan
- **F17** (major, segment 49): “Rata-rata detik keterlambatan” does not identify the delay as a difference in recorded times and can refer to blocks actually arriving late.  
  Proposed fix: Rata-rata selisih cap waktu blok terakhir tiap periode dua minggu dari waktu yang diperkirakan, dalam detik, menurut kelompok tahun
- **F18** (major, segment 50): “Bertanggal terlambat” is unclear in standalone alt text about differences measured in seconds. The bars show how far the recorded time was ahead of the expected time, not whether blocks arrived late.  
  Proposed fix: Bagan batang. Cap waktu blok terakhir tiap periode dua minggu Bitcoin rata-rata lebih maju dari perkiraan: 35 detik hingga 2012, 73 pada 2013 hingga 2017, 32 pada 2018 hingga 2021, dan 131 pada 2022 hingga 2026. Garis putus-putus pada 600 detik menandai ambang pergeseran yang dianggap bermakna. Semua batang jauh di bawahnya.
- **F19** (major, segment 61): The repeated alt text uses “bertanggal terlambat,” which does not clearly identify the bars as differences in recorded block times rather than delays in block arrival.  
  Proposed fix: Bagan batang. Cap waktu blok terakhir tiap periode dua minggu Bitcoin rata-rata lebih maju dari perkiraan: 35 detik hingga 2012, 73 pada 2013 hingga 2017, 32 pada 2018 hingga 2021, dan 131 pada 2022 hingga 2026. Garis putus-putus pada 600 detik menandai ambang pergeseran yang dianggap bermakna. Semua batang jauh di bawahnya.
- **F20** (major, segment 72): “Setiap kolom merata-ratakan satu rentang tahun” says the chart averages a range of years, not the measurements for periods in that range.  
  Proposed fix: Setiap kolom menunjukkan rata-rata pergeseran cap waktu untuk periode dalam satu rentang tahun pada paruh yang diuji. Rentang tersebut tidak diuji secara terpisah, dan paruh lainnya menghasilkan angka yang berbeda (−12 detik untuk 2022–26).
- **F21** (critical, segment 81): “Dalam kedua kasus, angka di seluruh jaringan tetap kecil” drops the conditional in “would stay small” and can present the consequences of the hypothetical scenarios as observed.  
  Proposed fix: Dalam kedua skenario itu, angka di seluruh jaringan akan tetap kecil.
- **F22** (major, segment 82): “Kebiasaan pool” introduces an unexplained English label in the general-reader discussion. Here it refers specifically to conventions used by mining groups.  
  Proposed fix: Perangkat lunak penambangan atau kebiasaan kelompok penambangan (mining pool) pada akhir periode bisa menghasilkan pergeseran itu.
- **F23** (critical, segment 84): “Mengukur waktu 144 blok” can mean reading the blocks' individual timestamps, not timing the full window. “Mengurangi perbandingan yang sama dari tengah periode” also obscures how the middle-period comparison is used.  
  Proposed fix: Untuk uji perlambatan, kami mengukur durasi 144 blok pada hari terakhir dan membandingkan lajunya dengan laju lima hari sebelumnya. Dari hasil itu, kami mengurangkan hasil perbandingan yang sama di tengah periode, saat penyesuaian kesulitan tidak berdekatan (<a href="/glossary/#last-day-slowdown">definisi</a>).
- **F24** (critical, segment 85): “Selang menuju blok terakhir dengan selang keluar darinya” does not make the two endpoints of each interval clear. “Tidak membaca kapan” also obscures the limit on what the measure can establish.  
  Proposed fix: Untuk uji cap waktu, kami membandingkan selang dari blok sebelumnya ke blok terakhir dengan selang dari blok terakhir ke blok berikutnya. Cap waktu yang dicatat terlalu jauh ke depan membuat selang pertama lebih panjang dan selang kedua lebih pendek (<a href="/glossary/#timestamp-shift">definisi</a>). Perbandingan ini memakai selang antara waktu yang tercatat; hasilnya tidak menunjukkan kapan blok benar-benar tiba atau seberapa jauh jam digeser.
- **F25** (critical, segment 99): “Belum tentu” answers whether the claim is necessarily true, whereas “Not obviously” says the payoff is not clear. “Melepaskan blok mereka sendiri” also sounds as though miners surrender blocks they already have, rather than forgoing blocks they could mine while their machines are off.  
  Proposed fix: Tidak jelas apakah memperlambat penambangan akan menguntungkan. ... Penambang yang mematikan mesin kehilangan kesempatan menambang blok selama mesin mereka mati, dan sebagian besar manfaatnya dinikmati penambang lain. ... Studi ini mengukur apa yang terjadi secara rata-rata, bukan apakah penambang akan untung jika melambat.
- **F26** (major, segment 100): “Perbaikan untuk serangan” can sound like an improvement to the attack rather than a fix intended to prevent it.  
  Proposed fix: Apakah ini berarti perbaikan untuk mencegah serangan time-warp tidak diperlukan?
- **F27** (major, segment 101): “Studi ini tidak dapat mengatakannya” can suggest the answer cannot be disclosed rather than determined. In the next sentence, “yang bisa menekan kesulitan” has an unclear antecedent, and “dorongan rata-rata” does not identify what shifted.  
  Proposed fix: Studi ini tidak dapat menjawab pertanyaan itu. <a href="https://bips.dev/54">BIP 54</a> diusulkan untuk mencegah serangan time-warp oleh penambang yang menguasai sebagian besar daya komputasi. Serangan itu bisa menurunkan tingkat kesulitan selama banyak periode. Studi ini tidak menguji serangan tersebut maupun apakah usulan itu akan berhasil jika diterapkan. Kami mengukur data waktu blok secara rata-rata di seluruh jaringan pada periode yang diuji dan tidak menemukan pergeseran maju rata-rata pada cap waktu yang cukup besar untuk dianggap bermakna.
- **F28** (critical, segment 103): “Hasilnya sudah ditetapkan” can mean that the researchers predetermined the results. The English says the results of this version will remain unchanged.  
  Proposed fix: Data blok mencakup catatan hingga 12 Desember 2026, paruh yang diuji berakhir pada 27 November 2026, dan hasil untuk versi ini tidak akan diubah.
- **F29** (major, segment 119): “Seberapa akhir blok terakhir bertanggal” is difficult to parse and does not clearly describe how far the last block's recorded time was shifted.  
  Proposed fix: Secara sederhana: untuk setiap periode dua minggu, kami mengukur seberapa lambat blok muncul pada hari terakhir dan seberapa jauh cap waktu blok terakhir lebih maju dari perkiraan. Kami membandingkan masing-masing hasil dengan ambang efek bermaknanya. Keduanya jauh di bawah ambang masing-masing.
- **F30** (critical, segment 121): “Data periode genap tidak ditahan secara fisik” reads like a statement about retaining data rather than whether the confirmation data were kept separate and unavailable. That qualification matters because the two halves share boundary timestamps.  
  Proposed fix: Tidak ada hasil dari periode genap yang dihitung sebelum pembekuan, tetapi data periode genap tidak disisihkan secara fisik.
- **F31** (critical, segment 121): “Dikurangi garis lurus yang dicocokkan pada jendela 9 hingga 13 di jendela 14” does not identify the subtracted quantity as the fitted line's value at window 14.  
  Proposed fix: Kelebihan akhir = ln durasi jendela terakhir dikurangi nilai pada jendela 14 dari garis lurus yang dipasang pada data jendela 9 hingga 13.
- **F32** (critical, segment 121): “Keduanya akan terbaca dikesampingkan” reads as a future result. The English gives a conditional classification, not a second confirmation result.  
  Proposed fix: Eksplorasi: H1 −0,0080, H2 −48 s; jika dinilai dengan aturan yang sama, keduanya akan masuk kategori “dikesampingkan”.
- **F33** (critical, segment 127): “Melaporkan angka yang sama” says the numbers are identical even though the listed values differ. The same detection benchmark is applied to a different spread.  
  Proposed fix: Analisis yang dibekukan juga melaporkan tolok ukur yang sama, tetapi dihitung dari sebaran paruh konfirmasi sendiri: 3,4% (0,033 dalam logaritma) dan 80 s. Kedua pasangan angka jauh di bawah ambang; selisih angkanya berasal dari perbedaan sebaran antara kedua paruh, bukan dari perubahan metode.
- **F34** (major, segment 144): After “periode berikutnya,” “periode itu” can refer to the new period. The definition uses the first and last blocks of the preceding period to set the new difficulty.  
  Proposed fix: <b>Periode kesulitan:</b> 2.016 blok berurutan yang dimulai pada tinggi blok yang habis dibagi 2.016; pada blok pertama periode berikutnya, kesulitan disesuaikan berdasarkan selang waktu antara blok pertama dan blok terakhir periode sebelumnya.
- **F35** (major, segment 149): “Mereproduksi kedua paruh byte demi byte” says the script reproduces the dataset halves, not the outputs for those halves.  
  Proposed fix: Menjalankan skrip yang dibekukan pada tabel yang diterbitkan menghasilkan kembali keluaran untuk kedua paruh secara identik, byte demi byte.
- **F36** (major, segment 150): “Menampilkan waktu blok terakhir ... dan kedua tetangganya” can say that the explorer displays the neighboring blocks, not their timestamps. “Selang menuju dan keluar” likewise leaves the intervals' endpoints implicit.  
  Proposed fix: Penjelajah blok mana pun menampilkan cap waktu blok terakhir suatu periode (tinggi blok yang habis dibagi 2.016, dikurangi satu), serta cap waktu blok tepat sebelum dan sesudahnya. Ketiga cap waktu itu memberikan dua selang: dari blok sebelumnya ke blok terakhir dan dari blok terakhir ke blok berikutnya. Namun, keduanya belum cukup untuk menghitung ukuran pergeseran cap waktu secara lengkap.
- **F37** (major, segment 157): “Cap waktu itu tercatat di blok” presents the timestamp itself as recorded in the block instead of conveying the attestation.  
  Proposed fix: <b>Semenit setelah pembekuan:</b> cap waktu manifes diajukan. Cap waktu itu disahkan melalui blok Bitcoin 980.194 sekitar 35 menit kemudian.
- **F38** (major, segment 158): “Melalui gerbang yang lebih dulu memeriksa pencatatan itu” is a literal rendering that obscures the prerequisite: the run checks the timestamp attestation first.  
  Proposed fix: <b>15 Desember 2026, sedikit lebih dari dua jam setelah pengesahan cap waktu:</b> percobaan pertama untuk menjalankan analisis pada paruh genap memakai mekanisme yang terlebih dahulu memverifikasi bukti cap waktu. Percobaan itu berhenti saat membuka berkas keluaran (folder keluaran tidak ada), setelah analisis selesai dijalankan di memori.
- **F39** (critical, segment 163): “Interval bootstrap persentil 95%” can be read as a reference to the 95th percentile rather than a 95% interval calculated with the percentile bootstrap method.  
  Proposed fix: Setiap baris tabel menggunakan 235 periode (genap atau ganjil). Interval 95% dihitung dengan metode bootstrap persentil atas periode (10.000 pengambilan sampel ulang).
- **F40** (critical, segment 207): “Tidak mencakup nol bukan keputusan beku yang terpisah” obscures the distinction between an observed interval and the decision criteria fixed in advance. “Perubahan jam yang mapan” suggests a lasting change rather than a change whose occurrence was established.  
  Proposed fix: Interval H2 tidak mencakup nol pada paruh konfirmasi, tetapi mencakup nol pada paruh eksplorasi. Apakah interval mencakup nol bukan kriteria keputusan tersendiri yang ditetapkan sebelum uji. Karena itu, kami melaporkannya sebagai pergeseran kecil di bawah ambang yang tidak terlihat pada paruh eksplorasi, tanpa menyimpulkan bahwa jam memang berubah atau bahwa penyebabnya diketahui.
- **F41** (critical, segment 208): “Era adalah rentang tinggi blok pada 225.000, 500.000, dan 700.000” does not say that the three heights are boundaries between ranges.  
  Proposed fix: (blok 500.000 hingga 699.999; era ditentukan berdasarkan rentang tinggi blok dengan batas pada 225.000, 500.000, dan 700.000)
- **F42** (major, segment 210): “Perubahan jarak blok yang sebenarnya di batas” can mean a change in distance measured in blocks rather than a change in the actual time between blocks at the period boundary.  
  Proposed fix: Perubahan selang waktu aktual antarblok di batas periode dan perubahan daya komputasi yang tidak terkait juga bisa memengaruhi kedua ukuran itu tanpa tindakan strategis apa pun.
- **F43** (major, segment 212): “Setelah pencatatan itu” replaces attestation with simple recording. “Kode, data, dan perintah beku yang sama” can also say that the command was frozen, whereas the point is that both attempts used the frozen code and the same data and command.  
  Proposed fix: Gunakan “sedikit lebih dari dua jam setelah pengesahan cap waktu” dan “Percobaan kedua yang identik dimulai sepuluh detik kemudian, menggunakan kode yang telah dibekukan tanpa perubahan serta data dan perintah yang sama, lalu menulis hasilnya.”
- **F44** (critical, segment 215): “Hanya menemukan jeda setelah beberapa halving lagi” can sound like an empirical finding from later halvings rather than a model result. “Akan membatasi” states the proposed rule's effect without making adoption conditional.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç dan Akar</a> memodelkan kapan jeda penambangan yang bergantung pada biaya akan muncul. Model mereka tidak menunjukkan jeda dalam kondisi 2026; dalam model itu, jeda baru akan muncul setelah beberapa halving lagi. Jika diterapkan, <a href="https://bips.dev/54">usulan Consensus Cleanup (BIP 54)</a> akan membatasi seberapa jauh cap waktu blok pertama suatu periode boleh mendahului cap waktu blok terakhir periode sebelumnya. Usulan itu dimaksudkan untuk mencegah serangan time-warp oleh pihak yang menguasai mayoritas daya komputasi; kami tidak menguji apakah usulan itu akan berhasil.
- **F45** (critical, segment 221): “Melepaskan blok miliknya sendiri” suggests surrendering blocks already mined. “Semua orang menginginkan” also renders the hypothetical incentive as a plain assertion about people's motives.  
  Proposed fix: Penambang yang mematikan mesin kehilangan kesempatan menambang blok selama mesinnya menganggur. ... Para ekonom menyebutnya masalah tindakan kolektif: dalam situasi seperti ini, setiap peserta akan menginginkan manfaat bersama itu, tetapi tidak seorang pun ingin menanggung biayanya.
- **F46** (critical, segment 226): “Blok di depannya” can mean the following block, but the proposed rule refers to the preceding block. “Dorongan biasa selama dua jam” describes a shift lasting two hours rather than a timestamp shifted by two hours.  
  Proposed fix: Ganti “lebih dari dua jam sebelum blok di depannya” dengan “lebih dari dua jam sebelum cap waktu blok sebelumnya”. Ganti kalimat berikutnya dengan “Jika usulan ini diterapkan, pergeseran maju biasa sebesar dua jam pada cap waktu satu blok tetap akan diizinkan.”
- **F47** (major, segment 228): “Perlambatan Bitcoin” can mean the network as a whole slowed, and “keterlambatan waktu tercatat” can mean a delay in recording. Neither clearly names the chart's two measures.  
  Proposed fix: Perlambatan kemunculan blok Bitcoin dan pergeseran maju cap waktunya sama-sama jauh di bawah ambang masing-masing
- **F48** (major, segment 229): “Persentase dari ukuran yang akan berarti yang dicapai setiap hasil” is difficult to parse and does not clearly identify the denominator for each result.  
  Proposed fix: Hasil dari 235 periode yang diuji, sebagai persentase dari ambang efek bermakna untuk masing-masing ukuran
- **F49** (critical, segment 230): “Blok yang lebih lambat mencapai 32%” can read as 32% of blocks being slow, or a 32% slowdown. Likewise, “waktu blok yang terlambat mencapai 12%” does not identify the percentage as a share of its own threshold.  
  Proposed fix: Setiap batang menunjukkan hasil sebagai persentase dari ambangnya sendiri. Garis putus-putus pada 100% menandai ambang yang telah ditetapkan sebelumnya. Perlambatan kemunculan blok mencapai 32% dari ambangnya, dan pergeseran maju cap waktu mencapai 12% dari ambangnya. Satuan kedua ukuran berbeda, sehingga persentase itu tidak dapat dibandingkan langsung.
- **F50** (critical, segment 236): The repeated alt text makes “32%” and “12%” sound like rates or shares of blocks rather than percentages of the respective thresholds.  
  Proposed fix: Setiap batang menunjukkan hasil sebagai persentase dari ambangnya sendiri. Garis putus-putus pada 100% menandai ambang yang telah ditetapkan sebelumnya. Perlambatan kemunculan blok mencapai 32% dari ambangnya, dan pergeseran maju cap waktu mencapai 12% dari ambangnya. Satuan kedua ukuran berbeda, sehingga persentase itu tidak dapat dibandingkan langsung.
- **F51** (critical, segment 246): “Bandingkan setiap titik hanya dengan batangnya sendiri” treats “bar” as a graphical bar. The instruction is to compare each result against its own threshold.  
  Proposed fix: Kedua uji memakai ukuran yang berbeda (perlambatan dalam logaritma dan pergeseran cap waktu dalam detik), jadi bandingkan setiap titik hanya dengan ambang untuk ukuran tersebut. Persentase itu tidak membandingkan dampak ekonominya.
- **F52** (critical, segment 267): “Tidak melambat sebelum reset sampai mendekati ambang” can be read as “did not slow until it approached the threshold.” The result is that the magnitude of the slowdown was nowhere near the threshold.  
  Proposed fix: Perlambatan kemunculan blok menjelang penyesuaian kesulitan jauh di bawah ambang.
- **F53** (major, segment 268): “Mengangkat hari terakhir” leaves the reader guessing what would rise. The English refers to the value plotted for the last day.  
  Proposed fix: Jika terjadi perlambatan sebelum penyesuaian kesulitan, nilai yang diplot untuk hari terakhir akan cenderung naik. Namun, garis lurus itu mencakup hari tersebut dan menyerap sebagian kenaikan yang hanya terjadi di akhir periode. Kenaikan yang tersebar pada hari-hari sebelumnya bisa terserap oleh tren.
- **F54** (critical, segment 270): “Tidak mencakup nol bukan keputusan beku yang terpisah” obscures the qualification that exclusion of zero was not a separately pre-specified decision criterion.  
  Proposed fix: Interval itu tidak mencakup nol. Namun, apakah interval mencakup nol bukan kriteria keputusan tersendiri yang ditetapkan sebelum uji, dan paruh eksplorasi tidak menunjukkan pola yang sama (−48 detik, dengan interval yang mencakup nol).
- **F55** (critical, segment 273): “Memperhitungkan daya komputasi yang tumbuh” implies that computing power was known to have grown. The fitted line allows for possible growth; the chart does not establish that growth occurred.  
  Proposed fix: (garis ini mengakomodasi kemungkinan bahwa daya komputasi meningkat selama periode tersebut)
- **F56** (critical, segment 274): “Paruh yang lebih awal” suggests the earlier half chronologically, rather than the alternating half explored first.  
  Proposed fix: Angka per era bersifat deskriptif dan tidak diuji secara terpisah. Paruh yang dieksplorasi lebih dulu menghasilkan angka yang berbeda untuk tiap era.
- **F57** (critical, segment 278): “Mengapa efek yang lebih besar tidak ada” asserts that a larger effect is absent. The English says it might be absent and offers collective action only as a possible explanation.  
  Proposed fix: Jika memang tidak ada efek yang lebih besar, masalah tindakan kolektif bisa menjadi salah satu alasannya. Ini bukan motif yang diukur, dan studi ini tidak menunjukkan mengapa efeknya kecil.
- **F58** (major, segment 283): “Usulan perbaikan time-warp” can read as a proposal to improve the attack, and “ditujukan untuk itu” does not clarify the intended target.  
  Proposed fix: <a href="https://bips.dev/54">BIP 54</a> adalah usulan perubahan aturan untuk mencegah serangan time-warp, dan studi ini tidak menguji usulan tersebut.
- **F59** (major, segment 305): “Kode yang menjalankan ulang setiap angka” does not clearly convey that the code can reproduce the reported figures.  
  Proposed fix: kode untuk menghasilkan kembali setiap angka yang dilaporkan
- **F60** (major, segment 311): “Bukti itu tercatat di blok Bitcoin” substitutes recording the proof itself for attesting it through the block.  
  Proposed fix: Bukti itu disahkan melalui blok Bitcoin 980.194 sebelum analisis pada paruh konfirmasi dijalankan.
- **F61** (major, segment 318): “Bukti cap waktu tercatat di blok” says the proof itself was recorded in the block, rather than describing the block as the attestation.  
  Proposed fix: Selesai (14 Desember 2026; cap waktu disahkan melalui blok 980.194)

## Could not verify

- Whether the Indonesian names of sections and shared measures match the headings on linked pages not supplied here.
- The rendered chart layouts and the size or placement of corrected labels, since only the text segments were supplied.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The two chart descriptions must make clear that the 1,4% refers to how slowly Bitcoin blocks appeared, not to how slowly the day passed. The related-research entry should also state what was tested using the glossary term for timestamp.

- **F62** (critical, segment 27): “Hari ke-14 berjalan 1,4% lebih lambat” attaches the percentage to the day itself. The English compares how slowly Bitcoin blocks appeared on day 14 with their usual pace and with the other days.  
  Proposed fix: Blok Bitcoin (kumpulan pembayaran) muncul sedikit lebih lambat pada akhir setiap periode dua minggu. Pada hari ke-14, blok rata-rata muncul 1,4% lebih lambat daripada biasanya, paling lambat di antara 14 hari tersebut.
- **F63** (major, segment 27): “Memberi gambaran ukuran” does not tell a standalone reader what the dashed line helps them gauge; “ukuran” can suggest physical size.  
  Proposed fix: Garis putus-putus hanya memberi gambaran tentang besarnya perlambatan.
- **F64** (critical, segment 33): “Hari ke-14 berjalan 1,4% lebih lambat” attaches the percentage to the day itself. The English compares how slowly Bitcoin blocks appeared on day 14 with their usual pace and with the other days.  
  Proposed fix: Blok Bitcoin (kumpulan pembayaran) muncul sedikit lebih lambat pada akhir setiap periode dua minggu. Pada hari ke-14, blok rata-rata muncul 1,4% lebih lambat daripada biasanya, paling lambat di antara 14 hari tersebut.
- **F65** (major, segment 33): “Memberi gambaran ukuran” does not tell a standalone reader what the dashed line helps them gauge; “ukuran” can suggest physical size.  
  Proposed fix: Garis putus-putus hanya memberi gambaran tentang besarnya perlambatan.
- **F66** (major, segment 106): “Dibangun di atas” is a literal calque that obscures the label’s purpose: identifying the earlier study this one builds on.  
  Proposed fix: <b>Bertumpu pada:</b>
- **F67** (major, segment 106): “Diuji untuk perlambatan dan pergeseran stempel waktu” does not clearly say that the analysis checked whether either change occurred at the difficulty reset. It also uses “stempel waktu” instead of the glossary and page term “cap waktu.”  
  Proposed fix: Studi ini memakai ulang tabel blok yang pertama kali dikumpulkan untuk studi tentang biaya dan pasokan blok. Blok dan periode kesulitan dua minggunya tetap sama. Analisis kali ini memeriksa dua hal saat reset kesulitan: apakah blok muncul lebih lambat dan apakah cap waktunya bergeser.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation turns one finding into a claim of absence, obscures the distinction between recorded block times and the speed of block production, and leaves several threshold and subgroup comparisons open to misreading.

- **F68** (critical, segment 2): “Rata-rata tak ada” states that the effects were absent rather than saying the study found none large enough to matter. “Tanggal blok terlambat” suggests calendar dates rather than times recorded on blocks.  
  Proposed fix: Dalam 235 periode dua minggu Bitcoin dari 2009 hingga 2026, kami tidak menemukan perlambatan rata-rata ataupun keterlambatan waktu yang tercatat pada blok dalam besaran yang dianggap berarti.
- **F69** (critical, segment 2): “Efek kecil atau terpisah mungkin ada” recasts a limit on what the study can rule out as a statement about what might exist. “Terpisah” also fails to say that an effect may be confined to isolated cases.  
  Proposed fix: Efek kecil atau efek pada kasus-kasus tertentu tidak dapat dikesampingkan.
- **F70** (major, segment 15): “Yang ditunjukkan hari-hari sebelumnya” obscures that the comparison is with an expectation based on earlier days. “Pemeriksaan serupa” adds that the mid-period check was similar to another check.  
  Proposed fix: Dalam periode yang kami uji, penambahan blok pada hari terakhir setiap periode dua minggu rata-rata hanya 1,6% lebih lambat daripada yang diperkirakan berdasarkan hari-hari sebelumnya, setelah penyesuaian berdasarkan pemeriksaan di tengah periode.
- **F71** (critical, segment 15): “5% akan berarti” leaves the condition unstated and can read as a prediction rather than the threshold for a slowdown to matter.  
  Proposed fix: Perlambatan akan dianggap berarti jika mencapai 5%.
- **F72** (critical, segment 16): “Blok terakhir setiap dua minggu bertanggal 74 detik lebih akhir” describes a block's date rather than the time written on it. The 74 seconds are a difference in recorded time, not a delay in the block's arrival.  
  Proposed fix: Seberapa terlambat waktu yang tercatat pada blok? Waktu yang tercatat pada blok terakhir setiap periode dua minggu rata-rata 74 detik lebih akhir daripada yang diperkirakan.
- **F73** (critical, segment 16): “Kami menetapkan bahwa 600 detik akan berarti” omits that the authors had already stated the threshold and leaves “akan berarti” sounding like a forecast.  
  Proposed fix: Sebelumnya kami telah menyatakan bahwa selisih akan dianggap berarti jika mencapai 600 detik.
- **F74** (major, segment 27): “Blok Bitcoin ... berjalan 1,4% lebih lambat” sounds as though blocks themselves move or run. The alt text needs to identify block production as what slowed. “Gambaran ukuran” does not identify the magnitude the dashed line illustrates.  
  Proposed fix: Dalam periode dua minggu yang kami uji, blok Bitcoin (kumpulan transaksi) rata-rata ditambahkan 1,4% lebih lambat daripada biasanya pada hari ke-14. Dari 14 hari, penambahan blok paling lambat pada hari itu. Garis putus-putus hanya memberi gambaran besarnya selisih.
- **F75** (major, segment 33): “Blok Bitcoin ... berjalan 1,4% lebih lambat” sounds as though blocks themselves move or run. The alt text needs to identify block production as what slowed. “Gambaran ukuran” does not identify the magnitude the dashed line illustrates.  
  Proposed fix: Dalam periode dua minggu yang kami uji, blok Bitcoin (kumpulan transaksi) rata-rata ditambahkan 1,4% lebih lambat daripada biasanya pada hari ke-14. Dari 14 hari, penambahan blok paling lambat pada hari itu. Garis putus-putus hanya memberi gambaran besarnya selisih.
- **F76** (critical, segment 46): “Dalam kisaran sekitar 1,5% dari tren periode” can mean that daily values were around 1.5% of the trend. About 1.5% is the maximum distance from the trend, in either direction.  
  Proposed fix: Dilihat hari demi hari, profil dua minggu itu hampir datar: nilai setiap hari menyimpang dari tren periode itu tidak lebih dari sekitar 1,5%.
- **F77** (major, segment 46): “Mengangkat hari terakhir” does not tell the reader what would rise. It is the plotted value for the final day, not the day itself.  
  Proposed fix: Jika terjadi perlambatan sebelum reset, nilai yang diplot untuk hari terakhir akan cenderung naik, meskipun garis tren lurus itu menyerap sebagian kenaikan tersebut.
- **F78** (major, segment 48): “Blok terakhir Bitcoin bertanggal sedikit terlambat” can be read as late dating rather than a recorded time slightly later than expected. The chart title should make that distinction on its own.  
  Proposed fix: Dalam periode dua minggu yang diuji, waktu yang tercatat pada blok terakhir Bitcoin rata-rata sedikit lebih akhir daripada yang diperkirakan
- **F79** (critical, segment 49): “Detik lebih lambat” can describe slower block production. The unit here is seconds by which the recorded time was later than expected.  
  Proposed fix: Rata-rata keterlambatan waktu yang tercatat pada blok terakhir setiap periode dua minggu dibandingkan dengan waktu yang diperkirakan, dalam detik, menurut kelompok tahun untuk periode yang kami uji
- **F80** (critical, segment 50): “Bertanggal lebih lambat” does not identify the figures as differences in recorded time. “Menunjukkan apa yang akan berarti” fails to identify 600 seconds as the threshold for a difference to matter.  
  Proposed fix: Diagram batang. Waktu yang tercatat pada blok penutup setiap periode dua minggu rata-rata lebih akhir daripada yang diperkirakan: 35 detik hingga 2012, 73 pada 2013 hingga 2017, 32 pada 2018 hingga 2021, dan 131 pada 2022 hingga 2026 (rentang tahun bersifat perkiraan). Garis putus-putus pada 600 detik menandai ambang agar selisih waktu dianggap berarti.
- **F81** (critical, segment 61): “Bertanggal lebih lambat” does not identify the figures as differences in recorded time. “Menunjukkan apa yang akan berarti” fails to identify 600 seconds as the threshold for a difference to matter.  
  Proposed fix: Diagram batang. Waktu yang tercatat pada blok penutup setiap periode dua minggu rata-rata lebih akhir daripada yang diperkirakan: 35 detik hingga 2012, 73 pada 2013 hingga 2017, 32 pada 2018 hingga 2021, dan 131 pada 2022 hingga 2026 (rentang tahun bersifat perkiraan). Garis putus-putus pada 600 detik menandai ambang agar selisih waktu dianggap berarti.
- **F82** (major, segment 72): “Setiap kolom merata-ratakan satu rentang tahun” makes the range of years sound like the thing being averaged. Each column gives the mean time difference for that range in the tested half of the data.  
  Proposed fix: Setiap kolom menunjukkan rata-rata selisih waktu untuk satu rentang tahun pada paruh data yang diuji; rentang itu tidak diuji secara terpisah, dan paruh data lainnya menghasilkan angka yang berbeda (−12 detik untuk 2022–26).
- **F83** (critical, segment 211): “Era dipotong pada tinggi” drops the unit in “block height” and makes the grouping rule hard to follow. “Rata-rata kelebihan hari terakhir ... adalah 5,1% lebih lambat” does not identify what was slower and can suggest an extra day.  
  Proposed fix: <b>Satu era di atas 5% menurut ukuran H1:</b> pada 2018 hingga 2021 (batas era ditetapkan pada tinggi blok 225.000, 500.000, dan 700.000 berdasarkan blok pertama setiap periode, sehingga era ini mencakup blok 501.984 hingga 701.567), penambahan blok pada hari terakhir di paruh data yang diuji rata-rata 5,1% lebih lambat daripada yang diperkirakan (49 periode).
- **F84** (critical, segment 211): “Era yang sama adalah 0,8%” makes 0.8% sound like a share of the sample. It is the same last-day slowdown measure for that era in the explored half.  
  Proposed fix: Pada paruh data eksplorasi, rata-rata perlambatan pada hari terakhir untuk era yang sama adalah 0,8%.
- **F85** (major, segment 211): “Satu era saja berderau” reads as though the era itself were noisy. The limitation concerns variability in estimates for individual eras.  
  Proposed fix: Estimasi untuk satu era saja rentan terhadap variasi acak;
- **F86** (major, segment 232): “Ukuran yang cukup besar untuk berarti (100%)” can make 100% look like an effect size. It marks the threshold against which each result is scaled.  
  Proposed fix: Seberapa dekat setiap hasil dengan ambang yang dianggap berarti (100% menandai ambang itu), ditampilkan untuk kedua paruh data
