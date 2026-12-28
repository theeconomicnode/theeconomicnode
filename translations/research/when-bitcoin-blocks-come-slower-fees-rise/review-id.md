# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f30d8e840cca8ee75c6a96626df9c37b986c81cad81302449767c8bc99fed4bd`; 40219 tokens in, 12377 out; about $0.20.

## Verdict

Only after the fixes below. The search description drops the unit of the main finding, and several passages obscure what was compared, how the tests were classified, or what the evidence could not establish.

## Findings

- **F1** (critical, segment 2): “Biaya Bitcoin” drops “per unit of space,” making the finding sound as if it concerns total fees. “Blok lambat” and “blok cepat” also drop the explanation that blocks are batches of transactions and that what changed was how often they arrived.  
  Proposed fix: Pada 2016–2024, biaya per satuan ruang di Bitcoin naik ketika kumpulan transaksi (blok) muncul lebih jarang dan turun ketika blok muncul lebih sering. Perubahan terbesar terjadi pada ruang bertarif terendah. Belum jelas apakah blok penuh atau penambang besar berperan.
- **F2** (major, segment 3): “Versi 1,1” treats the publication’s version identifier as a decimal number. The release is labelled “1.1,” as also shown in the download filename.  
  Proposed fix: <span class="badge b-study">Studi</span> <span class="muted">Versi 1.1 · Terbit 15 Desember 2026</span>
- **F3** (major, segment 10): “Blok yang lebih lambat berjalan bersama biaya” reads as though the blocks themselves move alongside fees. The finding concerns an association between how often blocks arrived and how high fees were.  
  Proposed fix: <b>Dari 2016 hingga 2024, blok yang muncul lebih jarang berkaitan dengan biaya yang lebih tinggi, dan biaya terendah mengalami kenaikan terbesar.</b>
- **F4** (critical, segment 15): “Kami tidak dapat memastikannya” says the authors could not be certain, rather than that they could not tell. In “blok lebih penuh (kumpulan transaksi),” the gloss is also detached from the word it defines.  
  Proposed fix: Apakah kenaikan biaya lebih besar ketika blok (kumpulan transaksi) lebih penuh? Atau ketika beberapa penambang besar menghasilkan sebagian besar blok? Tidak dapat kami katakan.
- **F5** (critical, segment 16): “Tidak dapat memastikan” presents the limitation as an inability to verify with certainty. The English says the study cannot tell whether any miner did this.  
  Proposed fix: Dari studi ini, tidak dapat kami katakan apakah ada penambang yang melakukannya.
- **F6** (major, segment 17): “Ujung yang murah mungkin bergerak paling besar” does not make clear that the possible explanation concerns the biggest change in fees at the low end of the market.  
  Proposed fix: Di bawah ini: mengapa biaya terendah mungkin mengalami perubahan terbesar, dan apa yang tidak dapat diketahui dari data.
- **F7** (major, segment 21): “Ujung yang murah bergerak paling besar” makes a segment of the market the thing that moved, leaving the reader to infer that the lowest fee rates changed most.  
  Proposed fix: Pada 2016 hingga 2024, tarif biaya naik pada periode ketika blok muncul lebih jarang daripada pada periode sebelumnya, dan kenaikan terbesar terjadi pada tarif terendah.
- **F8** (major, segment 25): In standalone alt text, “ujung murah” and “ujung mahal” do not tell the reader what is cheap or expensive. The chart compares fee rates at the low end, middle, and high end.  
  Proposed fix: Jumlah blok Bitcoin dan tarif biaya: diagram batang yang menunjukkan seberapa besar kenaikan tarif biaya pada periode dua minggu dengan jumlah blok per hari 10% lebih sedikit, dari 2016 hingga 2024. Masing-masing disertai interval 95%: tarif rendah +79% (46% hingga 104%), tarif tengah atau tipikal +36% (21% hingga 46%), dan tarif tinggi +16% (8% hingga 24%).
- **F9** (major, segment 29): “Rentang yang dibiarkan terbuka oleh data” can read as an open-ended interval or an unfinished range. The thin lines show the range of estimates that the data leave possible.  
  Proposed fix: Batang dimulai dari nol. Garis tipis: rentang nilai yang masih sesuai dengan data (interval 95%).
- **F10** (major, segment 30): The duplicated alt text again uses the unexplained labels “ujung murah” and “ujung mahal” rather than naming the fee rates being compared.  
  Proposed fix: Jumlah blok Bitcoin dan tarif biaya: diagram batang yang menunjukkan seberapa besar kenaikan tarif biaya pada periode dua minggu dengan jumlah blok per hari 10% lebih sedikit, dari 2016 hingga 2024. Masing-masing disertai interval 95%: tarif rendah +79% (46% hingga 104%), tarif tengah atau tipikal +36% (21% hingga 46%), dan tarif tinggi +16% (8% hingga 24%).
- **F11** (major, segment 34): “Rentang yang dibiarkan terbuka” can be read as an open-ended interval rather than the range of values the chart leaves possible.  
  Proposed fix: Garis tipis: rentang nilai yang masih mungkin (interval 95%).
- **F12** (major, segment 48): “Ujung yang murah bergerak jauh lebih besar” obscures what changed. The percentage comparison is between fee rates at the two ends of the market, not between amounts of block space.  
  Proposed fix: Kenaikan tarif biaya jauh lebih besar di bagian pasar bertarif rendah: sekitar 79% ketika jumlah blok per hari 10% lebih sedikit, dibandingkan dengan sekitar 16% di bagian pasar bertarif tinggi.
- **F13** (major, segment 50): “Memukul ujung murah” is a literal rendering that does not tell readers what would be affected first under this alternative explanation.  
  Proposed fix: Jika penambang menahan ruang, bagian pasar dengan tarif biaya terendah juga bisa terdampak lebih dahulu.
- **F14** (major, segment 52): “Dua minggu Bitcoin” is not idiomatic and makes the chart subtitle unclear about what each point compares.  
  Proposed fix: Setiap titik membandingkan data Bitcoin dari satu periode dua minggu dengan data dari dua minggu sebelumnya, 2016–2024
- **F15** (major, segment 87): “Pemilihan siapa yang masuk” suggests selection of people rather than transactions. “Memukul transaksi termurah” also obscures the proposed mechanism: the lowest-fee transactions could be affected first.  
  Proposed fix: Pengajuan tawaran, pemilihan transaksi yang masuk ke blok, dan penahanan ruang sama-sama mungkin menjadi mekanisme di sini; tidak satu pun teramati. Namun, hal lain bisa menghasilkan pola yang sama. Jika penambang atau pool menahan ruang, biaya juga bisa naik dan transaksi bertarif terendah bisa terdampak lebih dahulu.
- **F16** (critical, segment 88): “Pertengahan tahun-tahun yang diteliti” makes the comparison a point in time, not the median share of full blocks in the study window. “Data tidak memastikan keduanya” can also mean that the data did not establish both, leaving open the possibility that one was established.  
  Proposed fix: Apakah pengaruhnya lebih kuat ketika blok lebih penuh (ketika porsi blok penuh melampaui median selama rentang waktu yang diteliti)? Apakah pengaruhnya lebih kuat ketika beberapa pool penambangan besar menemukan sebagian besar blok? Data tidak menjawab satu pun dari kedua pertanyaan itu.
- **F17** (critical, segment 93): “Yang tidak dapat kami pastikan” is about what cannot be verified with certainty; the heading introduces what the authors cannot tell from the evidence.  
  Proposed fix: Apa yang tidak dapat kami katakan
- **F18** (critical, segment 97): “Pemeriksaan terencana pada 2027” can be read as scheduling the check for 2027. The year identifies the unseen data the check will use.  
  Proposed fix: Pemeriksaan yang direncanakan atas data 2027, yang belum dilihat siapa pun, belum dijalankan; aturannya akan ditetapkan sebelum kami melihat data itu.
- **F19** (major, segment 103): “Setelah perjalanan waktu diperhitungkan” is a literal rendering that obscures the condition in the research question: the analysis would allow for the passage of time.  
  Proposed fix: Setelah memperhitungkan pengaruh waktu, apakah biaya naik ketika blok dibiarkan sebagian kosong?
- **F20** (critical, segment 110): “Pembatasan akan membuat biaya lebih sensitif” reads as a future effect rather than a conditional prediction being tested.  
  Proposed fix: Uji kami atas prediksi bahwa biaya akan lebih sensitif terhadap perubahan pasokan jika ruang dibatasi saat penambangan terkonsentrasi belum terjawab, dan tidak ada yang di sini mengukur niat siapa pun.
- **F21** (major, segment 116): “Pelaksana” reads as the person carrying out the 2027 test. “Runner” refers to the script that runs it.  
  Proposed fix: Uji atas periode 2027, dengan skrip pelaksana dan aturannya sendiri yang ditetapkan sebelum data periode tersebut dilihat, akan diterbitkan sebagai versi baru yang bertanggal; versi ini tetap disimpan.
- **F22** (critical, segment 130): “Ambang batas atas < −0,5” conflates the interval’s upper bound with the decision threshold. The upper bound is the statistic compared with the threshold.  
  Proposed fix: H1, kemiringan untuk median tarif biaya: -2,89 (interval 95%: -3,62 sampai -1,82; batas atas interval &lt; ambang −0,5): <b>didukung</b>.
- **F23** (major, segment 132): “Beragam” sounds like a description of diversity, not a mixed outcome in which some claims were supported and others remained unresolved.  
  Proposed fix: Hasilnya tidak seragam:
- **F24** (major, segment 136): “Bukan data yang disisihkan” describes what the data are rather than saying the test did not use held-out data. Later, “pelaksana satu tahunnya” reads as a person, not the script for a one-year test.  
  Proposed fix: Use <b>Bukan uji buta dan tidak menggunakan data yang disisihkan:</b> for the opening. Use “Skrip untuk menjalankan uji satu tahun, ukuran minimum sampel yang memenuhi syarat, dan aturan penafsiran hasil akan diberi versi, diuji, dan diberi cap waktu sebelum data dari periode mana pun pada 2027 diperiksa; skrip yang dibekukan, dalam bentuknya sekarang, tidak dapat menjalankan uji dengan rentang satu tahun.” for the final sentence.
- **F25** (critical, segment 139): “Urutan p10 terhadap median mana pun” can mean comparison with any median. The limitation is that any ranking of p10 against the median is based only on point estimates, not on the H1b test.  
  Proposed fix: H1b hanya menguji perbandingan p10 dengan p90 (penentuan apakah p10 lebih tinggi atau lebih rendah daripada median hanya didasarkan pada perbandingan estimasi titik).
- **F26** (major, segment 139): “Transaksi ... yang keluar dari blok terkonfirmasi” suggests transactions leaving blocks after confirmation. The proposed mechanism is that lower-fee transactions are left out of the blocks that get confirmed.  
  Proposed fix: Jika transaksi bertarif lebih rendah tidak lagi masuk ke blok yang dikonfirmasi, p10 blok dapat naik meskipun tidak ada yang mengubah tawarannya. Jadi, pengajuan tawaran dan seleksi transaksi sama-sama merupakan mekanisme yang mungkin.
- **F27** (major, segment 141): “Tarif biaya yang terkonfirmasi” makes the rates themselves the objects of confirmation. The rates belong to transactions that were confirmed.  
  Proposed fix: dapat mengubah komposisi tarif biaya transaksi yang dikonfirmasi atau kapasitas muat sebuah blok
- **F28** (major, segment 142): “Penarikan ... yang kekurangan peringkat” is not an intelligible description of rank-deficient bootstrap draws. The audit found no draws with undefined estimates or rank-deficient design matrices.  
  Proposed fix: Audit yang mengulang 2.000 pengambilan sampel ulang (serta varian panjang blok dan kepenuhan) tidak menemukan sampel yang menghasilkan estimasi tak terdefinisi atau matriks desain dengan rank tidak penuh. Karena itu, aturan protokol mengenai ambang 2,5% untuk sampel dengan hasil tak terdefinisi tidak terpicu dan tidak ada kelas hasil yang berubah.
- **F29** (critical, segment 146): “Tarif biaya blok median” can make “median” modify the block, rather than the fee rate. The reported slope is for the median block fee rate, not for a median block.  
  Proposed fix: Pada 2016–2024, median tarif biaya blok berubah sebesar -2,89 poin log untuk setiap perubahan satu poin log pada jumlah blok per hari antara dua periode kesulitan yang berurutan (-3,62 sampai -1,82), setelah memperhitungkan imbal hasil harga.
- **F30** (critical, segment 148): “Kemiringan periode lebih penuh dikurangi periode lebih longgar” grammatically subtracts a period from a slope. The numerator is the difference between two slopes.  
  Proposed fix: Kemiringan untuk periode dengan blok lebih penuh dikurangi kemiringan untuk periode dengan blok lebih longgar, sebagai porsi dari kemiringan median: -49% (-144% sampai +14%).
- **F31** (critical, segment 154): “Pemeriksaan terencana pada 2027” can again be read as the date of the check rather than the year of the unseen data to be tested.  
  Proposed fix: Pemeriksaan yang direncanakan atas data 2027, yang belum dilihat siapa pun, belum dijalankan; aturannya akan ditetapkan sebelum kami melihat data itu.
- **F32** (major, segment 160): “Daftar pool yang dicatat” drops that the list was committed, not merely noted, before any fee result.  
  Proposed fix: dari tag coinbase yang ditulis oleh pool sendiri dan dicocokkan dengan daftar pool yang disimpan dalam commit sebelum ada hasil apa pun terkait biaya
- **F33** (major, segment 163): “Bitcoin Core (versi 31,1)” alters a software version identifier. The release is “31.1,” not a decimal quantity.  
  Proposed fix: Bitcoin Core (versi 31.1)
- **F34** (critical, segment 186): “Keduanya berlawanan arah” can mean that the two estimates point in opposite directions from each other. The decision rule refers to a direction opposite to the restriction prediction.  
  Proposed fix: Lima kelas yang saling lepas untuk setiap skenario. Secara keseluruhan, hasilnya “konsisten” hanya jika interaksi pada kedua skenario cukup besar dan searah dengan prediksi pembatasan; hasilnya “tidak didukung” hanya jika keduanya menunjukkan arah yang berlawanan dengan prediksi pembatasan atau tidak menunjukkan interaksi yang material. Selain itu, hasilnya belum terjawab.
- **F35** (critical, segment 191): “−2,82 sampai 0,01 (mutlak)” can be read as an absolute-value interval, even though the endpoint is signed. “Absolute” here means the difference is in slope units, not a proportion of the slope.  
  Proposed fix: selisih kemiringan menurut kepenuhan -2,82 sampai 0,01 (dalam satuan kemiringan, bukan sebagai porsi)
- **F36** (critical, segment 194): “Porsi kepenuhan -29% sampai -68%” can be read as the proportion of blocks that were full. The percentages summarize the slope difference by fullness, expressed relative to the median slope.  
  Proposed fix: selisih kemiringan menurut kepenuhan, sebagai porsi dari |kemiringan median|: -29% sampai -68%
- **F37** (critical, segment 197): “Untuk setiap 1% ukuran blok efektif yang lebih besar” does not clearly identify the denominator as a 1% increase in effective block size, rather than 1% of a larger size.  
  Proposed fix: dan menemukan bahwa biaya sekitar 7,7% lebih rendah untuk setiap kenaikan 1% pada ukuran efektif blok
- **F38** (major, segment 198): “Pasangan dua minggu” can be read as a pair covering two weeks in total. The study pairs periods that each last about two weeks.  
  Proposed fix: pada pasangan periode dua minggu yang memenuhi syarat dari 2016 sampai 2024
- **F39** (major, segment 221): “Periode dua minggu yang nyata berjalan jauh di atas dan jauh di bawah target” makes the periods themselves run above or below the target. What the line shows is the observed number of blocks per day in each period.  
  Proposed fix: Aturan Bitcoin menargetkan laju tetap 144 blok (kumpulan transaksi) per hari. Garis menunjukkan bahwa jumlah blok per hari yang tercatat dalam periode dua minggu bisa jauh di atas atau jauh di bawah target itu.
- **F40** (major, segment 223): The duplicated alt text again makes “periode dua minggu” rather than the observed daily block count the thing above or below the 144-block target.  
  Proposed fix: Aturan Bitcoin menargetkan laju tetap 144 blok (kumpulan transaksi) per hari. Garis menunjukkan bahwa jumlah blok per hari yang tercatat dalam periode dua minggu bisa jauh di atas atau jauh di bawah target itu.
- **F41** (critical, segment 231): “Sepersepuluh blok per hari yang lebih sedikit” can mean a reduction of one-tenth of a single block per day. The comparison is with a daily block count that is one-tenth lower.  
  Proposed fix: Kenaikan tarif biaya sekitar sepertiga ketika jumlah blok per hari berkurang sepersepuluh merupakan kenaikan yang besar.
- **F42** (major, segment 232): “Transaksi termurah bergerak paling besar” says the transactions moved, rather than the fee rates for the cheapest transactions changing most.  
  Proposed fix: Tarif biaya transaksi termurah paling banyak berubah
- **F43** (major, segment 234): “Ujung murah bergerak jauh lebih besar” leaves the measured quantity unclear. The larger change is in the fee rate at the low end.  
  Proposed fix: Tarif biaya di bagian pasar bertarif rendah naik jauh lebih besar.
- **F44** (major, segment 235): “Pasar ... akan memukul transaksi termurah” obscures the hypothetical implication: if miners withheld space, the transactions offering the lowest fee rates would also be affected first.  
  Proposed fix: Pola ini tidak menunjukkan apakah yang terjadi adalah persaingan biasa atau sesuatu yang lain: jika penambang menahan ruang, transaksi dengan tarif biaya terendah juga akan terdampak lebih dahulu.
- **F45** (major, segment 237): “Sekitar 26 pasangan dua minggu” can mean that each pair spans two weeks. The sample-size limitation is about pairs of two-week periods.  
  Proposed fix: satu tahun hanya menghasilkan sekitar 26 pasangan periode dua minggu, sehingga hasil pemeriksaan itu mungkin tidak konklusif.
- **F46** (major, segment 240): “Tidak jelas menaikkan biaya lebih besar” is hard to parse as a standalone title and can suggest that a larger increase occurred but was hard to see. The result leaves open whether it occurred.  
  Proposed fix: Tidak jelas apakah biaya Bitcoin naik lebih besar ketika blok lebih penuh
- **F47** (major, segment 241): “Blok yang lebih penuh tidak jelas berarti” does not clearly convey the subtitle’s uncertainty about whether fuller blocks went with higher fees.  
  Proposed fix: Blok adalah kumpulan transaksi Bitcoin. Tidak jelas apakah biaya lebih tinggi ketika blok lebih penuh.
- **F48** (major, segment 242): “Biaya tidak jelas naik lebih besar” is hard to parse on its own, and “menghasilkan sebagian besar blok” is not stated in the translation’s second condition. The alt text needs to make both unresolved comparisons clear.  
  Proposed fix: Diagram titik dengan interval 95%, 2016–2024. Tidak ada rentang yang menjawab apakah biaya Bitcoin naik lebih besar ketika blok (kumpulan transaksi) lebih penuh atau ketika beberapa penambang besar menghasilkan sebagian besar blok.
- **F49** (major, segment 248): The duplicated alt text again obscures the two unresolved comparisons with “biaya tidak jelas naik lebih besar” and does not expressly name blocks after “menghasilkan sebagian besar.”  
  Proposed fix: Diagram titik dengan interval 95%, 2016–2024. Tidak ada rentang yang menjawab apakah biaya Bitcoin naik lebih besar ketika blok (kumpulan transaksi) lebih penuh atau ketika beberapa penambang besar menghasilkan sebagian besar blok.
- **F50** (critical, segment 254): “Ukuran yang tinggi” and “ukuran yang rendah” sound like larger and smaller values. The comparison concerns the intervals for two concentration-assignment scenarios; the interval, not the estimate itself, lies wholly to one side of or crosses zero.  
  Proposed fix: Untuk konsentrasi, aturan kami mensyaratkan kedua skenario memberikan hasil yang sejalan, dengan pengaruh yang cukup besar dan searah dengan prediksi. Seluruh rentang pada skenario batas atas berada di kanan nol (respons lebih lemah, berlawanan dengan prediksi pembatasan), tetapi rentang pada skenario batas bawah melintasi nol. Jadi, pertanyaan itu juga masih terbuka.
- **F51** (critical, segment 267): “Apa yang dimaksudkan penambang” usually means what miners meant, as if interpreting their words. The limitation is that the data do not reveal miners’ intentions.  
  Proposed fix: Tidak satu pun hasil ini menunjukkan apa niat penambang mana pun.
- **F52** (major, segment 269): “Batas dasar bersifat mengikat” can suggest a binding rule. The limitation is that the counts do not show the observed floor actually kept rates from falling further.  
  Proposed fix: Tidak satu pun dari kedua hitungan itu menunjukkan bahwa tarif terendah tersebut benar-benar menahan tarif agar tidak turun lebih jauh.
- **F53** (major, segment 271): “Setelah pelaksanaan yang dibekukan” sounds like the run itself was paused. The disclosure is that the counts were added after the test was run under the frozen protocol.  
  Proposed fix: Hitungan mentah ditambahkan setelah uji dengan protokol yang dibekukan selesai dijalankan. Hitungan itu hanya mendeskripsikan data, bukan merupakan uji baru.
- **F54** (major, segment 273): “Perlambatan blok yang sederhana berjalan bersama kenaikan” is a literal rendering that obscures both the modest size of the slowdown and the association between block arrival and fee rates.  
  Proposed fix: Pada tahun-tahun yang diteliti, sedikit penurunan laju kemunculan blok berkaitan dengan kenaikan besar pada tarif biaya, dan kenaikan persentase terbesar terjadi pada bagian pasar bertarif rendah.
- **F55** (major, segment 274): “Pemilihan siapa yang masuk” suggests selection of people. The proposed selection mechanism concerns which transactions are included in blocks.  
  Proposed fix: Pengajuan tawaran, pemilihan transaksi yang masuk ke blok, dan penahanan ruang sama-sama mungkin menjadi mekanisme di sini; tidak satu pun teramati.
- **F56** (major, segment 275): “Memukul transaksi termurah” does not clearly convey that transactions offering the lowest fee rates could be affected first if space were withheld.  
  Proposed fix: Jika penambang atau pool menahan ruang, biaya juga bisa naik dan transaksi bertarif terendah bisa terdampak lebih dahulu.
- **F57** (critical, segment 278): “Uji akhir tidak menetapkan keduanya” can mean that the final test did not establish both, while leaving open the possibility that it established one. The English rules that out for both.  
  Proposed fix: Eksplorasi awal kami mengarah pada kemungkinan jawaban tentang kepenuhan dan konsentrasi, tetapi uji akhir tidak menetapkan jawaban untuk salah satu pun dari kedua pertanyaan itu.
- **F58** (major, segment 327): “Walaupun situs ini tidak” leaves the condition grammatically incomplete. The archived copies remain available even if this site ceases to be available.  
  Proposed fix: Saat diterbitkan, halaman, data, dan kodenya disimpan di arsip publik independen agar tetap tersedia sekalipun situs ini tidak lagi dapat diakses.

## Could not verify

- The linked methods note’s exact published English and Indonesian titles are not supplied, so I could not verify whether the link text in segments 95 and 151 is a descriptive phrase or a title citation subject to the glossary’s bracketed-title rule.
- The rendered charts are not supplied. I could review the wording of their text segments, but not how the labels and captions read together in the published embeds.
