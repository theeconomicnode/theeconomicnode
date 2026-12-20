# Translation review: /id/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `28bce54ca8d572d7ae712c9043db1447f3b93c0d2854bcb9fece6e600853032c`; 37282 tokens in, 11835 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to distinguish the overall spending rate from the total supply or amount of bitcoin, make several standalone chart texts intelligible, and restore details about what the statistical comparisons and data corrections measured.

## Findings

- **F1** (critical, segment 1): “Koin kecil” omits bitcoin as the subject, and “bitcoin total lebih sedikit” drops the movement claim and can read as a decline in bitcoin supply.  
  Proposed fix: Koin bitcoin kecil lebih sering bergerak; secara keseluruhan, lebih sedikit bitcoin yang bergerak
- **F2** (critical, segment 2): “Total yang dibelanjakan turun” states a decline in the total volume spent rather than the overall spending result. “Peran koin menua belum pasti” leaves it unclear that the unresolved question is how much of the decline older coins alone explain.  
  Proposed fix: Koin bitcoin kecil (di bawah 0,01 BTC) lebih sering dibelanjakan daripada koin berusia sama pada 2013–16. Secara keseluruhan, bitcoin lebih jarang dibelanjakan; belum dapat dipastikan berapa bagian dari perlambatan itu yang semata-mata disebabkan oleh bertambahnya usia koin.
- **F3** (critical, segment 12): “Setiap tahun, bitcoin ... turun” can mean the amount declined every year. The source compares annual spending as a share of existing coin value in two periods, not a year-by-year decline.  
  Proposed fix: <b>Secara keseluruhan, lebih sedikit bitcoin yang dibelanjakan:</b> jumlah bitcoin yang dibelanjakan per tahun dari koin yang sudah ada turun dari sekitar seluruh nilai koin tersebut pada 2016–17 menjadi sekitar dua pertiganya pada 2023–25.
- **F4** (major, segment 17): “Belanja berkurang” ordinarily means less shopping or consumer expenditure. This heading asks about bitcoin coin spending, which need not involve a purchase.  
  Proposed fix: Pembelanjaan bitcoin berkurang, atau koinnya makin tua?
- **F5** (major, segment 25): “Tambahan pembelanjaan per koin” does not make clear that the chart counts spending events rather than measuring additional bitcoin spent.  
  Proposed fix: Selisih jumlah pembelanjaan per koin per tahun dibandingkan dengan koin berusia sama pada 2013–16, menurut ukuran koin, 2014 hingga 2026
- **F6** (major, segment 26): “Residu laju berdasarkan jumlah koin” leaves a standalone alt-text reader without a usable explanation of what zero and +0,18 measure.  
  Proposed fix: Pembelanjaan koin bitcoin menurut usia, 2014 hingga 2026: grafik garis menurut ukuran koin yang menunjukkan selisih jumlah pembelanjaan per koin per tahun dibandingkan dengan koin berusia sama pada periode acuan. Koin di bawah 0,01 BTC berada di atas nol sejak 2018, dengan selisih sekitar +0,18 kali per koin per tahun pada 2023–25; koin yang lebih besar berada di sekitar atau di bawah nol.
- **F7** (major, segment 30): “Berongga: 2026” uses a word for a physical cavity without making clear that the label points to unfilled chart markers.  
  Proposed fix: Penanda tanpa isian: 2026.
- **F8** (major, segment 31): “Residu laju berdasarkan jumlah koin” leaves a standalone alt-text reader without a usable explanation of what zero and +0,18 measure.  
  Proposed fix: Pembelanjaan koin bitcoin menurut usia, 2014 hingga 2026: grafik garis menurut ukuran koin yang menunjukkan selisih jumlah pembelanjaan per koin per tahun dibandingkan dengan koin berusia sama pada periode acuan. Koin di bawah 0,01 BTC berada di atas nol sejak 2018, dengan selisih sekitar +0,18 kali per koin per tahun pada 2023–25; koin yang lebih besar berada di sekitar atau di bawah nol.
- **F9** (critical, segment 38): “Data ini tidak dapat membedakan semuanya” can mean the data distinguish some of the proposed explanations, just not all. The source says the data cannot distinguish between those explanations.  
  Proposed fix: Data ini tidak dapat membedakan penjelasan-penjelasan tersebut.
- **F10** (major, segment 64): “Kecepatan perputaran nilai aktual” does not tell a standalone reader that the line measures the annual share of bitcoin spent from existing coins. “Prediksi penuaan saja” and “garis komposisi usia tetap” are unexplained comparison labels.  
  Proposed fix: Pembelanjaan koin bitcoin menurut usia: grafik tiga garis, 2012 hingga 2026. Porsi bitcoin dalam koin yang sudah ada yang dibelanjakan per tahun turun dari sekitar 0,99 (2016–17) menjadi 0,63 (2023–25). Jika hanya komposisi usia yang berubah, porsi itu diperkirakan turun dari 0,79 menjadi 0,60. Jika komposisi usia dianggap tetap, penurunannya lebih kecil.
- **F11** (major, segment 68): “Jendela yang dibandingkan dalam uji” leaves the standalone chart note using “jendela” without saying that the shading identifies time periods.  
  Proposed fix: Penanda tanpa isian: data 2026 hingga 11 Desember, hanya sebagai gambaran. Arsiran: periode waktu yang dibandingkan dalam uji.
- **F12** (major, segment 69): “Kecepatan perputaran nilai aktual” does not tell a standalone reader that the line measures the annual share of bitcoin spent from existing coins. “Prediksi penuaan saja” and “garis komposisi usia tetap” are unexplained comparison labels.  
  Proposed fix: Pembelanjaan koin bitcoin menurut usia: grafik tiga garis, 2012 hingga 2026. Porsi bitcoin dalam koin yang sudah ada yang dibelanjakan per tahun turun dari sekitar 0,99 (2016–17) menjadi 0,63 (2023–25). Jika hanya komposisi usia yang berubah, porsi itu diperkirakan turun dari 0,79 menjadi 0,60. Jika komposisi usia dianggap tetap, penurunannya lebih kecil.
- **F13** (major, segment 73): “Berongga” and “jendela uji” do not identify the visual markers or explain that the shading marks comparison periods.  
  Proposed fix: Penanda tanpa isian: 2026 (hanya sebagai gambaran). Arsiran: periode yang dibandingkan dalam uji.
- **F14** (major, segment 82): “Tiga bulan pertama dipisah” and “enam bulan pertama dipisah” can refer to calendar periods. The ranges refer to different groupings of coins by age.  
  Proposed fix: dalam tiga baris menurut pengelompokan usia: 53–60% jika koin berusia kurang dari tiga bulan menjadi kelompok tersendiri, 47–51% jika koin berusia kurang dari enam bulan menjadi kelompok tersendiri, dan 37–43% jika semua koin berusia kurang dari satu tahun digabungkan
- **F15** (major, segment 84): “3 bulan pertama dipisah” can label the first three months of a calendar period rather than a group of coins below that age.  
  Proposed fix: Koin berusia kurang dari 3 bulan dipisahkan
- **F16** (major, segment 85): “6 bulan pertama dipisah” can label the first six months of a calendar period rather than a group of coins below that age.  
  Proposed fix: Koin berusia kurang dari 6 bulan dipisahkan
- **F17** (major, segment 88): “Tiga bulan pertama dipisah” and “enam bulan pertama dipisah” can refer to calendar periods. The ranges refer to different groupings of coins by age.  
  Proposed fix: dalam tiga baris menurut pengelompokan usia: 53–60% jika koin berusia kurang dari tiga bulan menjadi kelompok tersendiri, 47–51% jika koin berusia kurang dari enam bulan menjadi kelompok tersendiri, dan 37–43% jika semua koin berusia kurang dari satu tahun digabungkan
- **F18** (major, segment 90): “3 bulan pertama dipisah” can label the first three months of a calendar period rather than a group of coins below that age.  
  Proposed fix: Koin berusia kurang dari 3 bulan dipisahkan
- **F19** (major, segment 91): “6 bulan pertama dipisah” can label the first six months of a calendar period rather than a group of coins below that age.  
  Proposed fix: Koin berusia kurang dari 6 bulan dipisahkan
- **F20** (major, segment 96): “Dengan enam bulan pertama digabung” makes the months themselves sound like the things being pooled. It is the coins younger than six months that are grouped together.  
  Proposed fix: Jika koin berusia kurang dari enam bulan digabungkan dalam satu kelompok, angkanya 47% hingga 51%.
- **F21** (major, segment 101): “Koin lama dibelanjakan lebih banyak” can imply that a greater number of old coins were spent. The comparison is about the share of their bitcoin value spent.  
  Proposed fix: Porsi bitcoin yang dibelanjakan dari koin berusia tua lebih besar daripada sebelumnya
- **F22** (major, segment 102): “Koin yang lebih tua kini lebih banyak dibelanjakan” can be read as a coin count, and “memiliki sekitar 2% bitcoinnya dibelanjakan” obscures the share of each age group's bitcoin value spent per year.  
  Proposed fix: Satu pola lagi, yang hanya bersifat deskriptif dan bukan bagian dari uji: porsi bitcoin yang dibelanjakan dari koin berusia tua lebih besar daripada sebelumnya. Untuk koin berusia empat hingga delapan tahun, sekitar 2% dari bitcoin dalam koin tersebut dibelanjakan per tahun pada 2013–16, dan sekitar 22% pada 2022–25 (periode ini sedikit berbeda dari yang diuji).
- **F23** (major, segment 103): “Koin lama dibelanjakan lebih banyak” can imply that a greater number of old coins were spent. The comparison is about the share of their bitcoin value spent.  
  Proposed fix: Porsi bitcoin yang dibelanjakan dari koin berusia tua lebih besar daripada sebelumnya
- **F24** (major, segment 105): “Garis skala logaritmik dari nilai ... dibagi nilai yang dipegang” is a calque that leaves the alt-text reader unclear about the denominator: bitcoin value in coins of each age, not a person's holdings.  
  Proposed fix: Pembelanjaan koin bitcoin menurut usia: grafik garis berskala logaritmik untuk 2013–16, 2017–21, dan 2022–25. Untuk tiap kelompok usia, grafik menunjukkan porsi bitcoin dalam koin kelompok itu yang dibelanjakan per tahun. Untuk koin berusia empat hingga delapan tahun, porsinya sekitar 2% per tahun pada 2013–16 dan 22% pada 2022–25.
- **F25** (major, segment 113): “Garis skala logaritmik dari nilai ... dibagi nilai yang dipegang” is a calque that leaves the alt-text reader unclear about the denominator: bitcoin value in coins of each age, not a person's holdings.  
  Proposed fix: Pembelanjaan koin bitcoin menurut usia: grafik garis berskala logaritmik untuk 2013–16, 2017–21, dan 2022–25. Untuk tiap kelompok usia, grafik menunjukkan porsi bitcoin dalam koin kelompok itu yang dibelanjakan per tahun. Untuk koin berusia empat hingga delapan tahun, porsinya sekitar 2% per tahun pada 2013–16 dan 22% pada 2022–25.
- **F26** (major, segment 124): “Uang kembalian” can suggest change received in a retail payment. Here the example is bitcoin returned to the sender as transaction change, which need not represent a payment to anyone.  
  Proposed fix: perpindahan antardompet milik pemilik yang sama, bitcoin yang kembali kepada pengirim sebagai kembalian transaksi, dan penggabungan koin semuanya dihitung
- **F27** (critical, segment 177): “Tidak pernah mengurangi pembelanjaan” can mean the loader did not reduce spending itself. The explanation also omits “already spent” for the 352.633 BTC in the published stock totals.  
  Proposed fix: Versi 2.1: loader yang dibekukan tidak pernah mengeluarkan dari stok output yang sudah dibelanjakan pada 2009. Akibatnya, setiap total stok yang diterbitkan sejak 2010 mencakup 352.633 BTC yang sudah dibelanjakan dan melebihi jumlah bitcoin yang diterbitkan menurut jadwal. Hasil pendamping dari loader yang telah diperbaiki, setelah output tersebut dikeluarkan dari stok, memberikan
- **F28** (major, segment 179): “Ambang ditetapkan ... terhadap ambang” makes the disclosure hard to parse and obscures which values are exploratory estimates and which are the thresholds subsequently chosen.  
  Proposed fix: Setelah melihat estimasi eksploratif sekitar 0,7, 0,85, dan +0,18, kami menetapkan ambang masing-masing sebesar 0,5, 0,75, dan +0,05, sebagaimana diungkapkan dalam protokol itu sendiri.
- **F29** (critical, segment 188): “+0,18 kali per tahun lebih sering” can read as a multiplier for how much more frequently outputs were spent. This is an additive difference in the number of spends per output per year.  
  Proposed fix: Pada 2023–25, output di bawah 0,01 BTC lebih sering dibelanjakan daripada output berusia sama pada 2013–16, dengan selisih +0,18 pembelanjaan per output per tahun (+0,10 hingga +0,28);
- **F30** (major, segment 190): “Penurunan kecepatan nilai” omits spending from the quantity being measured. It can be read as a change in value rather than a change in the spending rate measured by bitcoin value.  
  Proposed fix: Berdasarkan penuaan koin saja, porsi penurunan laju pembelanjaan berbasis nilai bitcoin dari 2016–17 ke 2023–25 yang diperkirakan dapat dijelaskan adalah 0,54 (0,39–0,96);
- **F31** (major, segment 191): “Kecepatan nilai” does not identify a spending rate and can be read as referring to changes in bitcoin value.  
  Proposed fix: Dengan komposisi usia 2013–16, laju pembelanjaan berbasis nilai bitcoin pada 2023–25 adalah 0,82 (0,68–0,99) dari tingkatnya pada 2016–17;
- **F32** (critical, segment 192): “Menanggali output pada awal bin ... bukan tepat pada awal kuartal, menggeser ... dari 0,74 ... ke 0,54” makes using the bin-start proxy sound like what produced 0,54. The source sentence is ambiguous about the direction of the change, but the version history and results table assign 0,74 to the proxy and 0,54 to the exact quarter-start data.  
  Proposed fix: Porsi perlambatan yang dijelaskan oleh penuaan koin adalah 0,74 (didukung) dengan proksi awal bin 1.000 blok dan 0,54 (belum dapat dipastikan) ketika output yang sudah ada pada awal kuartal ditentukan secara tepat: penafsiran ekonomi atas hasil berbasis nilai bitcoin bergantung pada pilihan pengukuran ini.
- **F33** (major, segment 197): “Penurunan kecepatan nilai” leaves out the key term “spending” in the definition of H1.  
  Proposed fix: H1: porsi penurunan laju pembelanjaan berbasis nilai bitcoin dari 2016–17 ke 2023–25 yang diprediksi berdasarkan penuaan koin saja.
- **F34** (major, segment 200): “Kecepatan nilai komposisi tetap” does not identify the measured spending rate or say which composition is fixed.  
  Proposed fix: H2: laju pembelanjaan berbasis nilai bitcoin dengan komposisi usia tetap, 2023–25 ÷ 2016–17.
- **F35** (major, segment 206): “Kecepatan nilai menurut jendela” leaves the table heading unclear about both what is measured and what the rows represent.  
  Proposed fix: Laju pembelanjaan berbasis nilai bitcoin menurut periode (berdasarkan data awal kuartal yang tepat)
- **F36** (major, segment 216): “Kuartal pertama dipisah” suggests a calendar quarter. The primary specification instead puts coins younger than three months into their own age band.  
  Proposed fix: Kelompok usia {koin berusia kurang dari 3 bulan dipisahkan (utama: di bawah 3 bulan, 3–12 bulan, 1–2, 2–4, 4–8, 8+ tahun);
- **F37** (critical, segment 226): “Varian berlabel yang juga mengurangi pembelanjaan 2009” can mean the variant reduced spending in 2009. The variant deducted outputs already spent in 2009 from the stock used in the analysis.  
  Proposed fix: Varian berlabel yang juga mengeluarkan dari stok output yang sudah dibelanjakan pada 2009 tidak mengubah apa pun yang berarti (H1 0,54, H2 0,81).
- **F38** (critical, segment 227): “Tidak pernah mengurangi pembelanjaan” misstates the deduction, and “mencakup 352.633 BTC (2.887 output)” omits that the outputs had already been spent. That fact explains why they should not have been in the stock.  
  Proposed fix: sama-sama menemukan bahwa loader yang dibekukan tidak pernah mengeluarkan dari stok output yang sudah dibelanjakan pada 2009. Akibatnya, setiap total stok yang diterbitkan sejak 2010 mencakup 352.633 BTC (2.887 output) yang sudah dibelanjakan dan melebihi jumlah bitcoin yang diterbitkan menurut jadwal.
- **F39** (major, segment 229): “75% volume riil” uses a term that in Indonesian economics can mean inflation-adjusted volume. The percentage refers to the volume associated with economically meaningful transactions.  
  Proposed fix: sekitar 75% dari volume yang terkait dengan transaksi yang bermakna secara ekonomi berkaitan dengan bursa atau perantara serupa

## Could not verify

- Segment 139: “do fee conditions change when they move?” can ask either whether fee conditions affect when coins move or whether fee conditions themselves change when coins move. The Indonesian chooses the first reading, which fits the surrounding discussion but is not unambiguous in the English.
