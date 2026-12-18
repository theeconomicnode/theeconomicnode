# Translation review: /id/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `11180d5ade9df5b6206464e66a86563d4c3137a28a27ba734ca956b322357c86`; 8073 tokens in, 6617 out; about $0.04.

## Verdict

Only after the fixes below. The translation misidentifies what several ratios measure, obscures how the intervals and bounds are used, and weakens the distinction between a test that cannot answer a question and evidence of no effect.

## Findings

- **F1** (major, segment 5): “Mengubah cara siapa pun memahami Bitcoin” refers to changing how people actually understand Bitcoin. The English asks whether the difference warrants changing how they should understand it.  
  Proposed fix: Itu tidak menunjukkan apakah perbedaan tersebut cukup besar untuk mengubah cara orang semestinya memahami Bitcoin.
- **F2** (major, segment 10): “Secara material memperbaiki” and “secara material menetapkan” are literal calques that obscure the criterion. The result must make a substantive contribution by improving understanding or establishing what remains unknown.  
  Proposed fix: Hasil itu harus memberi sumbangan yang berarti: memperdalam pemahaman kita atau menunjukkan apa yang belum kita pahami.
- **F3** (major, segment 13): “Ukuran di bawah mana hasil” obscures the direction of the threshold, and “dipilih dari pertanyaan” sounds as though the value is taken from the question rather than chosen on the basis of it.  
  Proposed fix: Jika besaran efek berada di bawah ambang ini, hasilnya tidak akan mengubah cara pembaca semestinya menggambarkan perilaku tersebut, sekuat apa pun hasil itu secara statistik. Ambang ini ditetapkan berdasarkan pertanyaan penelitian, bukan berdasarkan data.
- **F4** (critical, segment 14): “Deteksi bergantung pada desain dan hasilnya” can be read as saying that detection capability depends on the result obtained. The English says it depends on the outcome being tested, not on the result the test returns.  
  Proposed fix: Apa yang dapat diungkap oleh desain ini untuk setiap hasil yang menjadi sasaran pengujian. Kemampuan deteksi bergantung pada desain dan pada hasil apa yang diuji, sehingga dinyatakan untuk setiap uji dalam bentuk yang sesuai (interval, batas, atau besaran efek yang sudah teramati), bukan sebagai satu ambang yang dapat dibandingkan antarstudi.
- **F5** (major, segment 15): “Persis sebesar yang berarti” obscures the post hoc decision the English warns against: treating the observed effect size as exactly the size that matters.  
  Proposed fix: Setelah jawabannya terlihat, terlalu mudah untuk memutuskan bahwa besaran efek yang kebetulan kami temukan itulah yang tepat untuk dianggap bermakna.
- **F6** (major, segment 15): The citation “Does anyone price in bitcoin?” lacks the bracketed Indonesian title required for citations of the project's own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Apakah ada yang menetapkan harga dalam bitcoin?]
- **F7** (major, segment 17): The citation “Big bitcoin coins move faster, but the gap has narrowed” lacks the bracketed Indonesian title required for citations of the project's own pages.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Koin bitcoin berukuran besar bergerak lebih cepat, tetapi kesenjangannya telah menyempit]
- **F8** (major, segment 17): “Berubah dalam tiga periode” can mean change within the three periods rather than change across them.  
  Proposed fix: dan apakah laju itu berubah ketika ketiga periode berikut dibandingkan: 2014–19, 2020–22, dan 2023–25.
- **F9** (critical, segment 17): “Faktor 2 untuk selisih ukuran” attaches the threshold to a difference in coin sizes. It applies to the gap in turnover between coin-size groups and to the change in that gap between periods.  
  Proposed fix: Uji antarperiode menetapkan <b>faktor 2</b> sebagai ambang efek yang bermakna, baik untuk kesenjangan laju perputaran antarkelompok ukuran koin maupun untuk perubahan kesenjangan itu antarperiode.
- **F10** (critical, segment 19): “Rasio hasil pencocokan antara ukuran koin terbesar dan terkecil” reads as a ratio of coin sizes, not of fitted turnover rates. “Periode tertinggi dan terendah” leaves the ranking metric unstated, and “Selisihnya 8,3” presents a multiplicative comparison as a subtraction.  
  Proposed fix: <b>Jelas di atas ambang.</b> Berdasarkan hasil pemodelan, rasio laju perputaran kelompok koin berukuran terbesar terhadap kelompok koin berukuran terkecil adalah sekitar 54 pada 2014–19, 38 pada 2020–22, dan 6,5 pada 2023–25. Uji ini menilai apakah rasio tertinggi antarperiode setidaknya 2 kali rasio terendah, dengan menggunakan batas bawah interval sebagai dasar penilaian. Faktor perbandingannya adalah 8,3, dengan interval 5,9 hingga 11,3. Bahkan batas bawah interval itu jauh di atas 2, sehingga "kesenjangannya menyempit" merupakan hasil yang bermakna, bukan sekadar hasil yang dapat terdeteksi.
- **F11** (critical, segment 20): “Yang dibuat pada 10.000 BTC atau lebih” does not clearly identify 10.000 BTC as the amount in each coin at creation, which defines the group excluded from the test.  
  Proposed fix: koin berukuran paling besar (yaitu koin dengan nominal 10.000 BTC atau lebih saat dibuat)
- **F12** (major, segment 20): “Uji ini dilaporkan sebagai tidak didukung” can imply that the test itself lacks support. The reported lack of support concerns the proposition that the reduction was at least half.  
  Proposed fix: Efek itu besar dan mendekati ambang, tetapi ambangnya 50%, sehingga hasil uji dilaporkan tidak mendukung dugaan bahwa perputaran turun setidaknya separuh. Hasil yang nyaris mencapai ambang tidak pernah dibulatkan ke atas setelah hasilnya diketahui.
- **F13** (critical, segment 21): “Tidak dapat dipastikan” can mean that an answer is available but cannot be confirmed with certainty. “Could not tell” means the test could not determine the answer.  
  Proposed fix: Deteksi: ketika "tidak ditemukan apa-apa" berarti "tidak dapat ditentukan"
- **F14** (critical, segment 22): “Hasil nol” does not use the fixed term for a null result, and “tidak dapat dipastikan” can suggest an answer that remains uncertain rather than a test that cannot determine whether a meaningful effect is present.  
  Proposed fix: Aturan kami: jika uji tidak dapat mendeteksi efek yang bermakna, hasil nihil (null) dilaporkan sebagai "tidak dapat ditentukan", tidak pernah sebagai "tidak ada efek".
- **F15** (critical, segment 24): “Pengambilan sampel ulang per bulan” suggests resampling within each month or doing it monthly. The months themselves are the units resampled.  
  Proposed fix: Intervalnya diperoleh dengan mengambil sampel ulang dengan bulan sebagai unitnya. Interval itu menggambarkan seberapa bergantung suatu angka pada bulan-bulan tertentu, bukan ketidakpastian akibat pengambilan sampel.
- **F16** (critical, segment 24): “Rasio ukuran sekitar 8 hingga lebih dari 100” identifies 8 to over 100 as ratios of coin sizes. Here they are the turnover ratios between coin-size groups seen during exploration.  
  Proposed fix: Protokolnya mencatat bahwa efek yang teramati selama eksplorasi (rasio laju perputaran antarkelompok ukuran koin dari sekitar 8 hingga lebih dari 100) jauh melampaui faktor 2, sehingga seandainya uji itu gagal, kegagalan tersebut tetap akan memberi informasi.
- **F17** (critical, segment 25): “Stok koin terbesar dibatasi, tidak tepat” can imply that the stock is subject to a cap or that its measurement is inaccurate. The limitation is that its exact value is unknown and only bounds are available. “Belum terselesaikan oleh batas” also sounds like a pending decision rather than an outcome the available bounds cannot resolve.  
  Proposed fix: <b>Batas.</b> Beberapa besaran hanya diketahui dalam batas tertentu. Dalam studi itu, hanya batas bawah dan batas atas stok koin berukuran paling besar yang diketahui, bukan nilai tepatnya. Karena itu, hasil uji ditentukan berdasarkan kedua batas tersebut, dan protokol sejak awal mencantumkan "tidak dapat ditentukan dari batas yang ada" sebagai salah satu kemungkinan hasil. Hasil yang berada di antara kedua batas dilaporkan sebagai tidak dapat ditentukan, tanpa memaksakan keputusan.
- **F18** (major, segment 29): “Ambang adalah penilaian yang dibuat lebih dulu” describes thresholds as assessments. The English says the choice of threshold is a decision made in advance using judgment.  
  Proposed fix: Ambang ditetapkan sebelumnya berdasarkan pertimbangan, bukan karena merupakan konstanta universal. Pembaca dapat memiliki alasan yang wajar untuk memilih ambang lain.

## Could not verify

Nothing listed.
