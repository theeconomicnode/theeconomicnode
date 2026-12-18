# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f24a06b8231b4fbd851500809553963193d6de934dca3d66ad2c5dd51d7e379c`; 27143 tokens in, 12993 out; about $0.09.

## Verdict

Only after the fixes below. The translation omits the reference to the next reset in the description, blurs the distinction between a timestamp recorded later and a clock running slowly, and makes parts of the statistical classification and audit trail liable to misreading.

## Findings

- **F1** (major, segment 1): “Reset kesulitan” drops Bitcoin from the title, and the passive “dimanfaatkan” leaves unclear whose action the study looked for.  
  Proposed fix: Reset kesulitan Bitcoin menggoda penambang. Tidak ada tanda mereka memanfaatkan peluang itu
- **F2** (critical, segment 2): “Agar reset kesulitan Bitcoin lebih ringan” drops “next.” “Tetap mungkin ada” expresses possibility rather than stating what the evidence cannot rule out.  
  Proposed fix: Untuk 2009–2026, tidak ada bukti bahwa penambang Bitcoin memperlambat penambangan atau menggeser waktu yang dicatat agar reset kesulitan berikutnya membuat penambangan lebih mudah; efek kecil atau terisolasi tidak dapat dikesampingkan.
- **F3** (major, segment 4): “Reset penambangan Bitcoin” sounds like a restart of mining itself rather than a reset of mining difficulty.  
  Proposed fix: Reset kesulitan Bitcoin menggoda penambang. Tidak ada tanda mereka memanfaatkan peluang itu
- **F4** (critical, segment 5): “Menulis waktu yang lebih lambat” can mean writing a time slowly or recording a lagging time. The source specifies a later time value.  
  Proposed fix: atau dengan mencantumkan cap waktu yang lebih akhir pada blok terakhir.
- **F5** (critical, segment 8): “Periode dua mingguan” can describe a recurrence rather than a duration, and “waktu yang tercatat nyaris tidak didorong” does not clearly state the direction of the measured shift.  
  Proposed fix: <b>Dalam 235 periode yang masing-masing berlangsung sekitar dua minggu sejak 2009, kami tidak menemukan tanda bahwa penambang melakukannya bersama-sama: laju kemunculan blok tidak melambat secara berarti sebelum reset, dan waktu yang tercatat nyaris tidak bergeser maju.</b>
- **F6** (critical, segment 11): “235 periode dua mingguan (selang-seling …)” does not clearly distinguish the duration of each period from the sampling rule of taking every other period.  
  Proposed fix: dalam 235 periode yang masing-masing berlangsung sekitar dua minggu (satu dari setiap dua periode antara Desember 2009 dan akhir November 2026)
- **F7** (critical, segment 12): “74 detik lebih lambat” can be read as a clock lag, and “jika tidak ada pendorongan” makes the baseline sound as though an act of pushing had been established.  
  Proposed fix: <b>Tidak ada pergeseran maju yang berarti pada waktu yang tercatat:</b> cap waktu terakhir suatu periode rata-rata tercatat 74 detik lebih akhir daripada perkiraan kami tentang waktu yang akan tercatat tanpa pergeseran itu, sekitar seperdelapan dari ambang 600 detik yang kami anggap berarti. Pergeseran kecil itu dapat diukur, tetapi bukan bukti manipulasi yang terkoordinasi.
- **F8** (major, segment 19): “Berapa lama blok-blok itu dibutuhkan” asks how long the blocks were needed, not how long they took to produce.  
  Proposed fix: Bitcoin memeriksa berapa lama waktu yang diperlukan untuk menghasilkan blok-blok tersebut dan mengatur ulang tingkat kesulitan penambangan.
- **F9** (major, segment 21): “Melepaskan blok miliknya” suggests surrendering blocks already obtained, and “dapat beruntung” makes a modelled net benefit sound like luck.  
  Proposed fix: Replace the first phrase with “kehilangan kesempatan menambang blok selama mesinnya tidak beroperasi” and the model sentence with “Dalam satu model, penambang yang cukup besar masih dapat memperoleh keuntungan bersih dengan bertindak sendiri.”
- **F10** (critical, segment 25): “Memberi tanggal” suggests assigning a calendar date. The two-hour limit applies to the time recorded in the block.  
  Proposed fix: Yang kedua lebih murah. Reset menggunakan waktu yang tercatat pada blok terakhir, dan aturan Bitcoin mengizinkan penambang mencantumkan cap waktu blok hingga dua jam lebih maju daripada jam jaringan. Mencantumkan cap waktu yang lebih akhir pada blok terakhir suatu periode membuat periode itu tampak lebih panjang tanpa mematikan apa pun.
- **F11** (critical, segment 26): “Blok di depannya” can mean the following block, but the proposed rule refers to the immediately preceding block. “Diberi tanggal” and “dorongan biasa” also obscure that the rule concerns the recorded timestamp.  
  Proposed fix: Use “cap waktu” rather than “tanggal” for the recorded values. In the proposed-rule sentence, use “dengan tidak mengizinkan cap waktu blok pertama suatu periode lebih dari dua jam lebih awal daripada cap waktu blok sebelumnya.” Then use “Pergeseran maju biasa sebesar dua jam pada cap waktu satu blok tetap diizinkan.”
- **F12** (major, segment 30): “Cap waktu terakhir didorong +74 s” reads as a push applied to the timestamp rather than the chart’s estimate of its forward shift.  
  Proposed fix: pergeseran maju cap waktu terakhir +74 s (+18 hingga +132 s)
- **F13** (major, segment 33): “Cap waktu terakhir didorong” presents the plotted quantity as an action rather than identifying the shift being estimated.  
  Proposed fix: <tspan font-weight="650">Pergeseran maju cap waktu terakhir, konfirmasi:</tspan> +74 s (+18 hingga +132 s)
- **F14** (major, segment 35): “Cap waktu terakhir didorong” obscures what the negative estimate means: a negative value on the forward-shift measure.  
  Proposed fix: <tspan font-weight="650">Pergeseran maju cap waktu terakhir, paruh eksplorasi:</tspan> −48 s (−103 hingga +5 s)
- **F15** (major, segment 36): “Cap waktu terakhir didorong +74 s” reads as a push applied to the timestamp rather than the chart’s estimate of its forward shift.  
  Proposed fix: pergeseran maju cap waktu terakhir +74 s (+18 hingga +132 s)
- **F16** (major, segment 39): “Cap waktu terakhir didorong” presents the plotted quantity as an action rather than identifying the shift being estimated.  
  Proposed fix: <tspan font-weight="650">Pergeseran maju cap waktu terakhir, konfirmasi:</tspan> +74 s (+18 hingga +132 s)
- **F17** (major, segment 41): “Cap waktu terakhir didorong” obscures what the negative estimate means: a negative value on the forward-shift measure.  
  Proposed fix: <tspan font-weight="650">Pergeseran maju cap waktu terakhir, paruh eksplorasi:</tspan> −48 s (−103 hingga +5 s)
- **F18** (critical, segment 42): “Suatu uji ‘dikesampingkan’” can mean the test itself was discarded. The English uses shorthand for the classification of the specified effect, not a decision to discard the test.  
  Proposed fix: Replace “235 periode dua mingguan” with “235 periode yang masing-masing berlangsung sekitar dua minggu” and the decision sentence with “Untuk suatu uji, efek sebesar ambang itu dinyatakan ‘dikesampingkan’ jika seluruh interval berada di sebelah kiri garis putus-putus.”
- **F19** (major, segment 52): “Cap waktu terakhir didorong” makes the table label sound like an action, not the signed shift measured in seconds.  
  Proposed fix: Pergeseran maju cap waktu terakhir (detik)
- **F20** (major, segment 58): “Cap waktu terakhir didorong” makes the table label sound like an action, not the signed shift measured in seconds.  
  Proposed fix: Pergeseran maju cap waktu terakhir (detik)
- **F21** (critical, segment 63): “Tidak melambat sebelum reset sampai mendekati ambang” can be read as saying there was no slowdown until the threshold was approached. The finding is that the slowdown was nowhere near the threshold.  
  Proposed fix: Perlambatan laju kemunculan blok sebelum reset sama sekali tidak mendekati ambang.
- **F22** (critical, segment 66): “Setiap periode selang-seling” does not clearly say that the tested periods were one out of every two.  
  Proposed fix: (satu dari setiap dua periode, dari Desember 2009 hingga November 2026)
- **F23** (major, segment 79): “Memperhitungkan pertumbuhan daya komputasi” sounds as if growth was observed and accounted for directly. The fitted line allows for the possibility of growth.  
  Proposed fix: (yang mengakomodasi kemungkinan kenaikan daya komputasi selama periode)
- **F24** (critical, segment 85): “Diberi tanggal 74 detik lebih lambat” can be read as a lag or a delay in assigning the time. The estimate is for a later recorded timestamp.  
  Proposed fix: Rata-rata, cap waktu blok terakhir suatu periode tercatat 74 detik lebih akhir daripada yang diperkirakan (kemungkinan besar antara 18 dan 132 detik).
- **F25** (major, segment 111): “Paruh yang lebih awal” suggests an earlier set of dates, but the halves are interleaved. Here “earlier” refers to the half explored first.  
  Proposed fix: Era-era tersebut telah dijabarkan sebelumnya tetapi tidak diuji satu per satu, dan paruh yang dieksplorasi lebih dulu menghasilkan angka yang berbeda menurut era.
- **F26** (critical, segment 120): “Godaan itu dirasakan bersama” asserts that miners felt tempted. The English describes an incentive that applies to them all, not a measured reaction.  
  Proposed fix: Godaan itu berlaku bagi semua penambang dan muncul kembali setiap dua minggu.
- **F27** (major, segment 123): “Jeda yang lebih pendek keluar dari blok itu” does not clearly identify the interval from the last block to the following block. Both alternative gaps matter to the interpretation of the measure.  
  Proposed fix: Jeda yang lebih panjang dari blok sebelumnya ke blok terakhir, atau jeda yang lebih pendek dari blok terakhir ke blok berikutnya, menaikkan nilai ukuran itu. Perangkat lunak penambangan atau konvensi pool pada batas periode dapat menyebabkan salah satu dari kedua kondisi itu.
- **F28** (critical, segment 124): “Bukan motif yang terukur” can be read as saying the motive is not measurable. The point is that this explanation is not based on a measured motive.  
  Proposed fix: Penjelasan ini bukan hasil pengukuran motif penambang.
- **F29** (major, segment 125): “Membedakan keduanya” imposes a pair with no clear antecedent. The source refers back to the possibilities discussed above without specifying exactly two.  
  Proposed fix: Yang dapat membedakan berbagai kemungkinan ini:
- **F30** (critical, segment 127): “Hadiah bersama” can be mistaken for a shared block reward rather than the shared benefit of easier mining. “Cap waktu terakhir yang 74 detik lebih lambat” can be read as a timestamp lag rather than a later timestamp.  
  Proposed fix: Aturan kesulitan Bitcoin menawarkan manfaat bersama bagi semua penambang jika mereka memperlambat penambangan secara serempak, tetapi biayanya ditanggung oleh penambang yang melakukannya. Selama tujuh belas tahun penambang anonim saling bersaing, godaan itu rata-rata tidak menghasilkan respons kolektif yang bermakna secara ekonomi. Satu-satunya efek yang terukur, yakni cap waktu terakhir yang tercatat 74 detik lebih akhir, besarnya sekitar seperdelapan dari ambang dan belum diketahui penyebabnya.
- **F31** (critical, segment 128): “Bukti yang menentang koordinasi” sounds like opposition to coordination, and “tidak menyingkirkan manipulasi” can sound like failure to prevent it. Both statements concern what the evidence supports or rules out.  
  Proposed fix: Hasil ini menjadi bukti yang melemahkan dugaan adanya koordinasi sistematis yang bermakna seputar jam kesulitan. Hasil ini tidak dapat mengesampingkan kemungkinan manipulasi yang terisolasi atau efek di bawah ambang yang kami tetapkan sebelumnya.
- **F32** (critical, segment 130): “Tidak dapat menyingkirkan manipulasi” can mean the study cannot get rid of manipulation, rather than that the data cannot exclude the possibility.  
  Proposed fix: Studi ini tidak dapat mengesampingkan kemungkinan manipulasi terisolasi oleh satu penambang atau pool, maupun kemungkinan adanya efek di bawah ambang yang kami tetapkan sebelumnya.
- **F33** (major, segment 131): “Beberapa pool yang saling meniadakan” makes the pools themselves sound as if they cancel out. It is the effects of their actions that would cancel out in the aggregate.  
  Proposed fix: Tindakan satu pool yang bertindak sendiri, atau tindakan beberapa pool yang dampaknya saling meniadakan, tidak akan terlihat.
- **F34** (major, segment 136): “Bagaimana biaya bereaksi” leaves room for reading “biaya” as mining costs, rather than transaction fees. “Waktu adalah penyebabnya” and “membentuk waktu itu” also lose the reference to block timing.  
  Proposed fix: Studi ini menggunakan kembali catatan waktu setiap blok yang kami kumpulkan untuk studi mengenai bagaimana biaya transaksi berubah ketika blok muncul lebih lambat daripada biasanya. Dalam studi itu, waktu kemunculan blok adalah penyebabnya. Dalam studi ini, pertanyaannya adalah apakah penambang sendiri memengaruhi waktu blok. Secara rata-rata, kami tidak menemukan tanda berarti bahwa mereka melakukannya.
- **F35** (major, segment 142): “Perbaikan time-warp” does not clearly say that the proposed change is a fix for the attack, not a change to the attack itself.  
  Proposed fix: Usulan perbaikan aturan itu ditujukan untuk mencegah serangan time-warp.
- **F36** (major, segment 145): “Belum tentu” suggests that profitability is not guaranteed rather than not obvious. “Melepaskan blok mereka sendiri” suggests surrendering blocks already won, and “dapat beruntung” substitutes luck for net economic gain.  
  Proposed fix: Use “Tidak jelas apakah strategi itu menguntungkan.” Later use “Penambang yang mematikan mesin kehilangan kesempatan menambang blok selama mesinnya mati, dan sebagian besar manfaatnya dinikmati penambang lain. Dalam satu model, penambang yang cukup besar masih dapat memperoleh keuntungan bersih dengan bertindak sendiri.”
- **F37** (major, segment 146): “Perbaikan time-warp” does not clearly identify what the proposed fix is meant to prevent.  
  Proposed fix: Apakah ini berarti perbaikan untuk mencegah serangan time-warp tidak diperlukan?
- **F38** (critical, segment 149): “Hasil … sudah ditetapkan” suggests the findings were decided or set. The English commits to keeping the results for this version unchanged.  
  Proposed fix: Hasil hingga 12 Desember 2026 tidak akan diubah.
- **F39** (critical, segment 152): “Studi-studi kami sebelumnya yang belum diuji” can make the untested items sound like the earlier studies, rather than the proposed connections. The limitation is that no study has tested the connections.  
  Proposed fix: Belum ada studi yang menguji kaitan antara hasil ini dan studi-studi kami sebelumnya. Setiap kaitan merupakan pertanyaan, bukan temuan, dan masuk ke daftar studi mendatang kami.
- **F40** (major, segment 153): “Apakah biaya naik” can be read as asking about the costs miners incur rather than transaction fees. The same ambiguity appears in the bracketed title translation.  
  Proposed fix: Ketika blok muncul lebih lambat menjelang akhir suatu periode karena alasan di luar kendali penambang, apakah biaya transaksi naik seperti setelah perlambatan lain? <span class="muted">Dengan <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [Ketika blok bitcoin muncul lebih lambat, biaya transaksi naik].</span>
- **F41** (critical, segment 168): The technical summary obscures several reproducibility details: “tinggi” does not identify block height; “tidak ditahan secara fisik” does not clearly disclose that the data were not physically set aside; “dikurangi garis lurus … di jendela 14” fails to specify that a fitted value is subtracted; “blok terakhir periode h” attaches h to the period rather than the block; and “tidak dicocokkan” can mean not calibrated rather than not checked.  
  Proposed fix: Use “e = tinggi blok ÷ 2.016”; “tetapi data periode genap tidak disisihkan secara fisik”; “kelebihan akhir = ln durasi jendela terakhir dikurangi nilai pada jendela 14 dari garis lurus yang dipasangkan dengan data jendela 9 hingga 13”; “H2: blok h, yaitu blok terakhir periode tersebut, dengan rasio retarget dari aturan konsensus”; and “Rasio itu tidak diverifikasi terhadap target kesulitan dalam header blok.”
- **F42** (critical, segment 173): “Angka yang sama” says the numerical values are the same, although the listed pairs differ. “Selisihnya adalah sebaran kedua paruh” equates the difference with the spreads instead of attributing it to the difference in spread.  
  Proposed fix: Analisis yang dibekukan juga melaporkan ukuran kemampuan deteksi yang sama, kali ini dihitung dari sebaran paruh konfirmasi sendiri: 3,4% (0,033 dalam logaritma) dan 80 s. Kedua pasangan angka itu jauh di bawah ambang; perbedaannya berasal dari perbedaan sebaran antara kedua paruh, bukan dari perubahan metode.
- **F43** (critical, segment 176): “Rasio logaritma” can mean a ratio of logarithms rather than the logarithm of a ratio. “Persen waktu” can mean a share of time rather than a percentage difference in duration.  
  Proposed fix: <b>Satuan:</b> H1 dinyatakan sebagai logaritma suatu rasio (halaman ini mengonversinya menjadi persentase perubahan durasi: batas atas 0,0386 setara dengan 3,94%); H2 dinyatakan dalam detik. Grafik ambang menampilkan masing-masing sebagai proporsi terhadap ambangnya sendiri (H1 dalam skala logaritmik), sehingga proporsi yang sama tidak berarti efek ekonomi yang sama.
- **F44** (major, segment 178): “Mengualifikasi” can suggest meeting a qualification. Here later evidence can qualify a finding by placing limits on it.  
  Proposed fix: Statusnya berubah hanya jika bukti baru mereplikasi suatu temuan, memberi batasan pada cakupannya, atau bertentangan dengannya; laporan ini tidak pernah ditulis ulang.
- **F45** (critical, segment 184): “Tinggi” omits the fixed term “tinggi blok.” “Jeda keluar darinya” leaves the endpoint unclear, and “cap waktu yang ditulis lebih lambat” can refer to when the timestamp was written rather than the time value recorded.  
  Proposed fix: Use “yang dimulai pada tinggi blok yang habis dibagi 2.016” and replace the final definition with “<b>Pergeseran cap waktu:</b> setengah dari selisih antara jeda dari blok sebelumnya ke blok terakhir dan jeda dari blok terakhir ke blok berikutnya (jeda kedua diskalakan ke tingkat kesulitan lama), sehingga cap waktu yang mencantumkan waktu lebih akhir daripada waktu sebenarnya menaikkan nilai ukuran ini.”
- **F46** (critical, segment 188): “Hingga 21:29” can read as an activity that continued until that exact time. “By 21:29” specifies the latest time by which the exploration had taken place.  
  Proposed fix: <b>14 Desember, paling lambat pukul 21:29:</b> eksplorasi dilakukan hanya pada paruh ganjil, menggunakan draf skrip analisis (dilaporkan di bawah).
- **F47** (major, segment 191): “Memeriksa pengesahan” suggests checking an approval. The execution gate checked the timestamp attestation.  
  Proposed fix: melalui mekanisme yang terlebih dahulu memeriksa bukti cap waktu
- **F48** (critical, segment 237): “Tidak direplikasi” can mean no replication was attempted. The comparison shows that the small shift was not reproduced in the exploration half.  
  Proposed fix: Tidak tercakupnya nol bukan kriteria keputusan yang dibekukan, sehingga kami melaporkan pergeseran itu sebagai pergeseran kecil di bawah ambang yang tidak terulang pada paruh eksplorasi.
- **F49** (critical, segment 238): “Rentang tinggi pada 225.000, 500.000, dan 700.000” does not identify those values as boundaries of block-height ranges. “Era tunggal itu berderau” applies the warning to the one era just discussed, whereas the English warns about estimates for individual eras generally.  
  Proposed fix: Use “(blok 500.000 hingga 699.999; era ditentukan oleh rentang tinggi blok dengan batas pada 225.000, 500.000, dan 700.000)” and “Estimasi untuk masing-masing era mengandung banyak derau; hasil konfirmasi berasal dari uji gabungan.”
- **F50** (major, segment 240): “Jeda yang lebih pendek keluar darinya” leaves unclear that the second gap runs from the last block to the next block. “Di batas” also leaves the period boundary implicit in a sentence listing alternative explanations.  
  Proposed fix: <b>Faktor lain yang memengaruhi H2:</b> jeda yang lebih panjang dari blok sebelumnya ke blok terakhir, atau jeda yang lebih pendek dari blok terakhir ke blok berikutnya, menaikkan nilai ukuran itu tanpa perubahan jam. Hal yang sama dapat terjadi karena perubahan daya komputasi pada batas periode, konvensi penetapan waktu pada pool atau template blok, atau galat pada salah satu cap waktu blok tetangga.
- **F51** (major, segment 242): “Pengesahan” can be mistaken for administrative approval rather than timestamp attestation, and “tidak ada yang dicetak” can be mistaken for a claim about printing rather than program output.  
  Proposed fix: Use “setelah bukti cap waktu tercatat pada 22:13 UTC tanggal 14 Desember” and “tidak ada keluaran yang ditampilkan atau dilihat.”
- **F52** (major, segment 243): “Tabel blok yang lebih lebar” does not clearly refer to a table with additional columns. “Kolom tinggi dan waktunya” does not identify the height as block height.  
  Proposed fix: Analisis yang dibekukan membaca tabel blok dengan lebih banyak kolom dari studi pasokan blok kami. Kami menerbitkan kolom tinggi blok dan waktu, yaitu satu-satunya kolom yang dibaca oleh analisis. Menjalankan kembali analisis dengan kedua kolom itu menghasilkan keluaran yang identik untuk kedua paruh.
- **F53** (major, segment 245): “Dapat beruntung” substitutes luck for potential profit. “Bergantung pada biaya” can refer to mining costs instead of transaction fees. “Diberi tanggal sebelum” again suggests a calendar date rather than a comparison of block timestamps.  
  Proposed fix: Use “dapat memperoleh keuntungan dengan mematikan mesin selama sebagian dari setiap periode”; “memodelkan kapan jeda penambangan yang bergantung pada biaya transaksi akan muncul”; and “membatasi seberapa jauh cap waktu blok pertama suatu periode boleh mendahului cap waktu blok terakhir periode sebelumnya.”
- **F54** (major, segment 247): “Keluaran penjalanan” does not clearly identify the output produced by executing the analysis.  
  Proposed fix: <span class="lt">Bahan riset, kode, dan data</span><span class="ld">Keluaran dari eksekusi analisis, kode, protokol yang diberi cap waktu, dan setiap tinjauan beserta tanggapan kami, serta cara mengutip studi ini.</span>
- **F55** (major, segment 256): “Dibuktikan di blok” does not say what was attested. This audit entry refers to the manifest’s timestamp evidence, not proof of the protocol or results themselves.  
  Proposed fix: Selesai (14 Desember 2026; bukti cap waktu tercatat di blok 980.194)
- **F56** (major, segment 257): “Penjalanan konfirmasi” obscures that the recorded step is an execution of the confirmation analysis.  
  Proposed fix: Analisis konfirmasi dijalankan satu kali pada paruh genap, tanpa perubahan
- **F57** (major, segment 261): “Keluaran penjalanan” does not clearly identify the published analysis output used to rebuild the tables and charts.  
  Proposed fix: Pembuatan ulang setiap tabel dan grafik dari keluaran eksekusi analisis yang diterbitkan
- **F58** (major, segment 262): “Dari keluaran penjalanan” obscures the source from which the exact rebuild was made.  
  Proposed fix: Selesai (15 Desember 2026): persis sama, dari keluaran eksekusi analisis
- **F59** (major, segment 269): “Tinggi” does not name the block-height field, and “keluaran penjalanan konfirmasi” does not clearly identify resultsf19.json as the output of the confirmation analysis.  
  Proposed fix: Use “tabel blok (tinggi blok dan waktu header setiap blok, data blockchain publik)” and “keluaran eksekusi analisis konfirmasi (resultsf19.json).”
- **F60** (major, segment 294): “Meskipun situs ini tidak” leaves the condition incomplete in Indonesian. The archive copies remain available even if the site itself becomes unavailable.  
  Proposed fix: Pada saat penerbitan, halaman ini, datanya, dan kodenya disimpan di arsip publik independen agar tetap tersedia meskipun situs ini tidak lagi dapat diakses.

## Could not verify

- Chart and table content not included in the segment pairs, or how the supplied text renders on the live page.
- Whether “height” and “time” in segments 243 and 269 are literal dataset column names that must remain in English.
- Whether the linked wording in segments 157 and 276–277 is an official title that must be retained in English with a bracketed translation, or descriptive link text.
