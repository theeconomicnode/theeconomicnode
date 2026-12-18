# Translation review: /id/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b9ebd0f01a184d6a33b417b85b6eab49bbd0ae5d513299ef3b83f9e75891fb06`; 37587 tokens in, 9784 out; about $0.09.

## Verdict

Only after the fixes below. The translation sometimes turns a decline in the amount of bitcoin spent into a decline in spending frequency. It also obscures what several figures measure and what the post-publication correction changed.

## Findings

- **F1** (critical, segment 1): “total lebih jarang” leaves the second half without a clear subject and describes frequency rather than the amount of bitcoin moving.  
  Proposed fix: Koin bitcoin kecil lebih sering bergerak; secara keseluruhan, lebih sedikit bitcoin yang bergerak
- **F2** (critical, segment 2): “bitcoin total lebih jarang, peran usia belum pasti” leaves out what happens to bitcoin overall and makes it unclear that the unresolved question is how much of the decline older coins explain.  
  Proposed fix: Koin bitcoin kecil (di bawah 0,01 BTC) lebih sering dibelanjakan daripada koin seusia pada 2013–16. Secara keseluruhan, lebih sedikit bitcoin yang dibelanjakan; belum dapat dipastikan seberapa besar penurunan itu dijelaskan oleh penuaan koin saja.
- **F3** (critical, segment 4): “bitcoin lebih jarang bergerak” says bitcoin moves less frequently. The second half of the headline is about less bitcoin moving.  
  Proposed fix: Koin bitcoin kecil lebih sering bergerak; secara keseluruhan, lebih sedikit bitcoin yang bergerak
- **F4** (critical, segment 5): “bitcoin secara keseluruhan lebih jarang bergerak” changes the decline in the amount moving into a decline in frequency.  
  Proposed fix: meskipun secara keseluruhan lebih sedikit bitcoin yang bergerak
- **F5** (critical, segment 8): “lebih jarang dibelanjakan” substitutes frequency for amount, and “seberapa besar bagian itu” does not clearly refer to the share of the decline explained by older coins.  
  Proposed fix: <b>Koin bitcoin kecil kini lebih sering dibelanjakan daripada koin seusia di masa lalu, sementara secara keseluruhan lebih sedikit bitcoin yang dibelanjakan; belum dapat dipastikan seberapa besar penurunan itu dijelaskan oleh penuaan koin saja.</b>
- **F6** (critical, segment 12): “Bitcoin secara keseluruhan lebih jarang dibelanjakan” says spending is less frequent, but the figures compare the amount spent each year with the total value of the existing coins.  
  Proposed fix: <b>Secara keseluruhan, lebih sedikit bitcoin yang dibelanjakan:</b> jumlah bitcoin yang dibelanjakan setiap tahun dari koin yang sudah ada turun dari sekitar seluruh nilai koin tersebut pada 2016–17 menjadi sekitar dua pertiga nilainya pada 2023–25.
- **F7** (major, segment 19): “pertanyaan kedua dapat memperlambat segalanya” makes the question itself the cause of the slowdown. The cause under discussion is the stock of coins getting older.  
  Proposed fix: Koin yang lebih tua lebih jarang dibelanjakan, sehingga bertambahnya usia koin dalam persediaan dapat memperlambat pergerakan bitcoin meskipun jawaban atas pertanyaan pertama adalah &quot;tidak ada perubahan&quot;.
- **F8** (critical, segment 20): “sepersepuluh dari koin-koin itu” and “40% dari koin tersebut” can be read as fractions of the number of coins. Both refer to their total bitcoin value.  
  Proposed fix: Misalnya, jika jumlah bitcoin yang dibelanjakan selama kuartal itu setara dengan sepersepuluh nilai total koin tersebut, laju tahunannya adalah 0,4. Pada laju itu, bitcoin senilai 40% dari nilai total koin tersebut akan dibelanjakan dalam setahun.
- **F9** (critical, segment 20): “seperseratus juta bitcoin” can be parsed as one hundredth of a million bitcoin rather than one bitcoin divided by a hundred million.  
  Proposed fix: (satu sat adalah satu bitcoin dibagi seratus juta)
- **F10** (critical, segment 38): “belum terbukti kokoh” frames the caveat as a lack of proof of robustness. The English says the finding itself is not firmly established despite narrowly passing.  
  Proposed fix: Jadi, hasil untuk koin kecil hanya lolos tipis pada uji yang kami tetapkan, dan bukti yang ada belum cukup kuat untuk memantapkan temuan ini.
- **F11** (critical, segment 63): “sebagai porsi dari koin tersebut” does not identify the denominator as the coins’ total bitcoin value and can be read as a share of the coin count.  
  Proposed fix: Bitcoin yang dibelanjakan setiap tahun dari koin yang sudah ada, sebagai porsi dari nilai total koin tersebut, 2012 hingga 2026
- **F12** (critical, segment 82): “perlambatan adalah bitcoin yang dibelanjakan … sebagai porsi dari koin tersebut” defines the slowdown as the share itself, not a decline in that share, and leaves the value denominator unclear.  
  Proposed fix: dengan perlambatan yang diukur sebagai penurunan porsi nilai total koin yang sudah ada yang dibelanjakan setiap tahun
- **F13** (critical, segment 88): “perlambatan adalah bitcoin yang dibelanjakan … sebagai porsi dari koin tersebut” defines the slowdown as the share itself, not a decline in that share, and leaves the value denominator unclear.  
  Proposed fix: dengan perlambatan yang diukur sebagai penurunan porsi nilai total koin yang sudah ada yang dibelanjakan setiap tahun
- **F14** (critical, segment 100): “352.633 bitcoin yang tidak lagi ada, lebih banyak daripada seluruh bitcoin yang pernah dibuat” can make the comparison with all bitcoin ever created refer to the 352.633 bitcoin rather than to each inflated total.  
  Proposed fix: Jadi, setiap total sejak 2010 masih mencakup 352.633 bitcoin dari koin yang sudah dibelanjakan. Akibatnya, setiap total itu melebihi jumlah seluruh bitcoin yang telah dibuat.
- **F15** (critical, segment 121): “lebih rendah berarti lebih jarang dibelanjakan” tells readers to interpret the vertical axis as coin-spending frequency. The chart shows the share of bitcoin value spent per year.  
  Proposed fix: Dari kiri ke kanan, usia koin bertambah; posisi yang lebih rendah berarti porsi nilai bitcoin yang dibelanjakan per tahun lebih kecil.
- **F16** (major, segment 125): In “berapa lama seseorang menyimpannya,” the most immediate referent of “-nya” is the individual coin. The limitation is that the blockchain does not show how long anyone held bitcoin, even when it shows the age of an individual output.  
  Proposed fix: dan blockchain tidak menunjukkan berapa lama seseorang memegang bitcoin.
- **F17** (major, segment 130): “sejalan dengan koin yang lebih tua maupun dengan belanja yang lebih sedikit” makes the first explanation unclear and can make the second sound like fewer purchases. The English distinguishes two explanations for the observed movement of bitcoin.  
  Proposed fix: Untuk jumlah bitcoin yang bergerak, hasilnya konsisten dengan kedua penjelasan: usia koin bertambah dan lebih sedikit bitcoin dibelanjakan dari koin pada tiap usia. Bukti yang ada tidak cukup untuk menentukan porsi masing-masing.
- **F18** (major, segment 136): “separuh yang belum terselesaikan” leaves it unclear whether half is the estimate or part of the work that remains unfinished. The estimate fell to about half, but the evidence did not settle the question.  
  Proposed fix: Eksekusi pertama menunjukkan bahwa penuaan koin menjelaskan sebagian besar perlambatan. Penghitungan tepat atas koin yang ada pada awal setiap periode menurunkan estimasi itu menjadi sekitar separuh, tetapi besarnya porsi tersebut belum dapat dipastikan.
- **F19** (major, segment 146): “unspent transaction output” leaves the FAQ’s technical definition untranslated and departs from the Indonesian terms already used for it in segment 19.  
  Proposed fix: (secara teknis, output transaksi yang belum dibelanjakan)
- **F20** (critical, segment 178): “352.633 BTC yang sudah dibelanjakan dan melebihi penerbitan terjadwal” can attach both statements to the 352.633 BTC. It is the published stock total, not the amount already spent, that exceeds scheduled issuance.  
  Proposed fix: Versi 2.1: loader yang dibekukan tidak pernah mengeluarkan dari stok awal BTC yang sudah dibelanjakan pada 2009. Akibatnya, setiap total stok yang diterbitkan sejak 2010 masih mencakup 352.633 BTC yang sudah dibelanjakan, dan total stok itu melebihi jumlah yang seharusnya telah diterbitkan menurut jadwal;
- **F21** (critical, segment 178): “residu laju berdasarkan jumlah” does not say what is counted. In a paragraph that also reports value-based results, the H3 figure can be mistaken for a residual based on the amount of bitcoin.  
  Proposed fix: H3: residu laju pembelanjaan berdasarkan jumlah output pada 2023–25 +0,13 (+0,05 hingga +0,21)
- **F22** (major, segment 181): “Wilayah: Struktur moneter” reads as a geographic field. The label identifies the study’s subject area.  
  Proposed fix: Bidang: Struktur moneter
- **F23** (major, segment 182): “loop berbenih yang sama” is a literal rendering that obscures the reproducibility detail: the extra sampling window is drawn inside the same loop, which uses a random-number seed.  
  Proposed fix: Kode utama juga mengambil sampel untuk periode 2020–22 dalam loop yang sama, yang menggunakan seed untuk pembangkitan angka acak (temuan tinjauan eksternal 3);
- **F24** (critical, segment 191): “penurunan kecepatan nilai” does not identify the declining measure as spending velocity weighted by bitcoin value. The figure 0,54 is a share of that decline, not a share of a change in bitcoin’s value.  
  Proposed fix: Penuaan saja diperkirakan menjelaskan 0,54 (0,39–0,96) dari penurunan laju pembelanjaan berbasis nilai bitcoin dari 2016–17 ke 2023–25;
- **F25** (critical, segment 192): “kecepatan nilai” obscures what the ratio 0,82 compares: value-based spending rates at the same age mix, not bitcoin values.  
  Proposed fix: Dengan komposisi usia 2013–16, laju pembelanjaan berbasis nilai bitcoin pada 2023–25 adalah 0,82 (0,68–0,99) kali lajunya pada 2016–17;
- **F26** (critical, segment 193): “porsi penuaan” does not identify what 0,74 and 0,54 are shares of. They are estimates of the share of the slowdown explained by aging.  
  Proposed fix: mengubah estimasi porsi perlambatan yang dijelaskan oleh penuaan koin dari 0,74 (didukung) menjadi 0,54 (belum dapat dipastikan)
- **F27** (critical, segment 198): “kecepatan nilai” leaves the measure in the H1 rule unclear; the rule concerns a fall in spending velocity weighted by bitcoin value.  
  Proposed fix: H1: porsi penurunan laju pembelanjaan berbasis nilai bitcoin dari 2016–17 ke 2023–25 yang diprediksi oleh penuaan saja.
- **F28** (critical, segment 201): “kecepatan nilai komposisi tetap” does not say that the H2 ratio compares spending rates by value while holding the age mix fixed.  
  Proposed fix: H2: rasio laju pembelanjaan berbasis nilai bitcoin dengan komposisi usia tetap, 2023–25 ÷ 2016–17.
- **F29** (major, segment 207): “Kecepatan nilai menurut jendela” leaves both the measure and the comparison periods unclear in a standalone table heading.  
  Proposed fix: Laju pembelanjaan berbasis nilai bitcoin menurut periode (berdasarkan stok pada awal kuartal yang ditentukan secara tepat)
- **F30** (critical, segment 221): The placement of “(8+ tahun pada dasar utama)” can make 8+ years look like the younger donor band. It is the band that borrows the hazard in the primary base period.  
  Proposed fix: Kelompok usia yang mencakup kurang dari 0,5% stok periode dasar memakai hazard kelompok usia tepat di bawahnya. Pada periode dasar utama, aturan ini berlaku untuk kelompok usia 8+ tahun.
- **F31** (critical, segment 228): “352.633 BTC (2.887 output) yang sudah dibelanjakan dan melebihi penerbitan terjadwal” can make the amount already spent, rather than each published stock total, the amount that exceeds scheduled issuance.  
  Proposed fix: Akibatnya, setiap total stok yang diterbitkan sejak 2010 masih mencakup 352.633 BTC (2.887 output) yang sudah dibelanjakan, dan total stok itu melebihi jumlah yang seharusnya telah diterbitkan menurut jadwal.
- **F32** (critical, segment 228): “paparan kuartal terakhir berakhir tiga hari sebelum pembelanjaannya” can mean that the exposure ended three days before spending occurred. The difference is between two cutoffs: the end of the exposure period and the last spending included.  
  Proposed fix: dan bahwa periode paparan untuk kuartal terakhir berakhir tiga hari sebelum batas akhir pencatatan pembelanjaan.
- **F33** (major, segment 230): “hasil jumlah yang terpisah” does not say what is counted and can be read as another result about the amount of bitcoin.  
  Proposed fix: serta temuan terpisah berdasarkan jumlah output.
- **F34** (critical, segment 274): “Porsi penuaan” leaves the figures 0,74 and 0,54 without a clear denominator. They represent the share of the slowdown attributed to aging.  
  Proposed fix: Ya. Porsi perlambatan yang dijelaskan oleh penuaan koin: 0,74 didukung -&gt; 0,54 belum dapat dipastikan;
- **F35** (critical, segment 289): “352.633 BTC yang sudah dibelanjakan dan melebihi penerbitan terjadwal” can attach the comparison with scheduled issuance to the 352.633 BTC rather than to the inflated stock totals.  
  Proposed fix: Akibatnya, setiap total stok yang diterbitkan sejak 2010 masih mencakup 352.633 BTC yang sudah dibelanjakan, dan total stok itu melebihi jumlah yang seharusnya telah diterbitkan menurut jadwal.
- **F36** (critical, segment 290): “kecepatan nilai deskriptif” does not identify what was corrected from 0,66 to 0,65. The numbers refer to descriptive value-based spending velocity.  
  Proposed fix: laju pembelanjaan berbasis nilai bitcoin untuk 2026 (deskriptif) 0,66 -&gt; 0,65

## Could not verify

- Segment 139: “do fee conditions change when they move?” can ask either whether fee conditions change at the time coins move or whether fee conditions change the timing of those moves. The translation selects the causal reading; the English does not settle which was intended.
