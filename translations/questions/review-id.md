# Translation review: /id/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9cc6ec366f2dae1c930174a0a8648aa7bc428a5348c21751f72c0b00c7dbf04d`; 14131 tokens in, 7277 out; about $0.05.

## Verdict

Only after the fixes below. Several passages change or obscure what the studies measured, what the comparisons mean, or what the evidence cannot establish. Some standalone questions also need clearer wording to avoid a misleading reading.

## Findings

- **F1** (critical, segment 2): “Apa yang tidak ditetapkannya” refers to what the study did not stipulate or decide, not what its evidence does not establish. The translation also leaves implicit that the restriction applies to each answer.  
  Proposed fix: Pertanyaan sederhana tentang Bitcoin sebagai uang. Setiap pertanyaan dijawab hanya berdasarkan pengujian yang telah kami publikasikan, dengan menjelaskan temuan studi dan apa yang tidak dapat disimpulkan dari studi itu.
- **F2** (critical, segment 5): “Apa yang tidak ditetapkannya” makes a limit on the evidence sound like something the study did not stipulate.  
  Proposed fix: Setiap jawaban menjelaskan temuan studi, apa yang tidak dapat disimpulkan dari studi itu, dan cara menafsirkan hasilnya.
- **F3** (critical, segment 9): “Dihargai” can mean valued rather than priced. “Kelipatan besar bitcoin” can suggest large multiples of one whole bitcoin, and “tetapi tidak dalam kelipatan kecil” can be read as saying round figures did not occur at small steps. It is the dollar-side advantage that did not hold in that comparison.  
  Proposed fix: Rantai blok tidak dapat menunjukkan mata uang yang digunakan untuk menetapkan harga. Hanya ada petunjuk yang lemah: di antara jumlah di bawah $100 pada 2025, angka bulat dalam dolar AS lebih sering muncul daripada jumlah yang merupakan kelipatan dari satuan bitcoin yang besar. Namun, angka bulat dalam dolar AS tidak lebih sering muncul jika dibandingkan dengan kelipatan dari satuan bitcoin yang kecil.
- **F4** (major, segment 12): The first use of “dibelanjakan” is unglossed. On its own, the question can be read as asking whether people make fewer purchases, rather than whether bitcoin is moved less.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">Apakah bitcoin kini lebih sedikit dibelanjakan (dipindahkan di rantai, tidak selalu untuk pembayaran) daripada dulu?</a>
- **F5** (critical, segment 17): “Koin berukuran 100 atau lebih” does not say that the threshold is 100 bitcoin per coin. “39 kali lebih sering” also leaves room for an additive reading instead of the stated ratio of about 39 to 1.  
  Proposed fix: Selama dua belas tahun, bitcoin dalam koin yang masing-masing memuat 100 bitcoin atau lebih dibelanjakan dengan frekuensi sekitar 39 kali lipat dibandingkan dengan bitcoin dalam koin terkecil. Selisihnya menyempit belakangan ini. Koin besar tetap berpindah lebih cepat.
- **F6** (major, segment 20): “Ketika blok lambat” does not tell a standalone reader what is slow. The question is about blocks arriving more slowly, not about the speed of processing inside a block.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">Apakah biaya Bitcoin naik ketika blok muncul lebih lambat?</a>
- **F7** (critical, segment 21): “Biaya umum” can mean general costs or overhead rather than the typical fee. “Per satuan ruang” should identify block space as the denominator.  
  Proposed fix: Dari 2016 sampai 2024, ketika Bitcoin menghasilkan lebih sedikit blok (kumpulan transaksi), biaya yang lazim per satuan ruang di dalam blok lebih tinggi. Kami tidak dapat memastikan alasannya.
- **F8** (critical, segment 25): “Menyingkirkan perlambatan yang terpisah-pisah atau satu penambang” sounds like removing fragmented slowdowns or removing a miner. The limitation is that the result cannot exclude isolated instances of slowing or the possibility of a miner acting alone.  
  Proposed fix: Hasil ini tidak menutup kemungkinan adanya perlambatan pada kejadian tertentu atau adanya satu penambang yang bertindak sendiri.
- **F9** (critical, segment 29): In “setelah tiba daripada tepat sebelum atau sesudahnya,” “sebelum atau sesudahnya” can attach to the coins' arrival. The comparison is with times just before or after the one-hour mark, not just before or after arrival.  
  Proposed fix: Rantai blok tidak dapat menunjukkan apakah ada yang menunggu. Pada 2015 sampai 2018, lebih banyak koin dibelanjakan sekitar satu jam (enam sampai tujuh blok) setelah tercatat di rantai daripada sedikit sebelum atau sesudah patokan satu jam itu. Pola itu kemudian sebagian besar menghilang. Yang dihitung adalah koin, bukan orang.
- **F10** (major, segment 32): Read on its own, “jumlah Bitcoin” can mean the total supply of bitcoin. The question concerns individual amounts and whether they look as though they were set in dollars.  
  Proposed fix: <a href="/questions/amounts-round-currency/">Apakah jumlah-jumlah bitcoin tampak ditetapkan dalam dolar AS?</a>
- **F11** (critical, segment 33): “Sekitar 2,7 lebih banyak dari setiap 100 ... daripada yang akan diberikan jumlah di sekitarnya” obscures the benchmark and can read as a raw rate. The finding is an excess of about 2.7 per 100 over the count expected from nearby values. “Jauh lebih sedikit” must refer to a smaller excess, not simply fewer round figures.  
  Proposed fix: Dari 2020 sampai November 2026, untuk setiap 100 jumlah bitcoin yang nilainya di bawah $10.000, ada sekitar 2,7 lebih banyak yang bernilai bulat dalam dolar AS daripada yang diperkirakan berdasarkan jumlah dengan nilai yang berdekatan. Selisihnya jauh lebih kecil untuk euro, yen, pound, atau yuan. Ini bukan peringkat penggunaan mata uang.
- **F12** (major, segment 36): “Memakai multisig” leaves the standalone question dependent on an unexplained English technical term and frames the coins as users rather than describing how they are locked.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">Apakah koin Bitcoin yang lebih besar lebih sering dikunci dengan beberapa kunci sekaligus (multisig)?</a>
- **F13** (critical, segment 37): “Lebih dari empat kali lebih sering” can be read as an additive increase rather than a frequency ratio greater than four. “Menyembunyikan hal ini” leaves unclear that what may be hidden is the use of multiple keys, and “tidak menunjukkan keamanan” can sound like a finding of insecurity rather than a limit on what was measured.  
  Proposed fix: Dari 2017 sampai 2025, proporsi koin berukuran menengah yang dikunci dengan beberapa kunci sekaligus lebih dari empat kali lipat proporsi pada koin yang sangat kecil. Pada jenis koin yang lebih baru, penggunaan beberapa kunci sekaligus bisa tidak terlihat. Yang dihitung adalah koin, bukan orang. Data ini tidak menunjukkan seberapa aman penguncian itu.
- **F14** (critical, segment 41): “Dikaitkan” suggests an association rather than an allocation in the study's calculation. “Koin itu berisi kurang dari setengah persen” also leaves it unclear that the share refers to all the coins below the threshold taken together.  
  Proposed fix: Dalam perhitungan untuk 2025, sekitar 57% biaya Bitcoin dialokasikan ke koin yang masing-masing memuat kurang dari 0,01 bitcoin, meskipun koin-koin tersebut secara keseluruhan memuat kurang dari setengah persen dari seluruh bitcoin pada tahun itu. Ini menunjukkan ke koin mana biaya dialokasikan, bukan siapa yang membayarnya.
- **F15** (major, segment 47): “Dompet Bitcoin lama berpindah” can be read as the wallet itself moving or changing owners. The question is about bitcoin moving from an old wallet.  
  Proposed fix: <span>Ketika bitcoin dari dompet lama dipindahkan, apakah itu berarti ada yang menjualnya?</span><span class="qst qst-in-progress">Uji sedang berjalan</span>
- **F16** (major, segment 48): The standalone question leaves “halving” unexplained, so a general Indonesian reader cannot tell what is halved. “Biaya membayar keamanan” also obscures the question of whether fees can fund network security.  
  Proposed fix: <span>Dapatkah biaya transaksi mendanai keamanan jaringan Bitcoin setelah jumlah bitcoin baru yang diterima penambang per blok berkurang separuh (halving)?</span><span class="qst qst-planned">Direncanakan</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The frequency comparisons need to be unambiguous, the lock must be distinguished from the keys it lists, and the quantum-upgrade question and fee-model answer need to preserve the English framing.

- **F17** (critical, segment 17): “Sekitar 39 kali lebih sering daripada” can be read as an increase over the comparison group rather than a ratio. The English says the spending frequency was about 39 times as high, not that the excess was 39 times the comparison frequency.  
  Proposed fix: Selama dua belas tahun, frekuensi bitcoin dibelanjakan dari koin yang berisi 100 bitcoin atau lebih adalah sekitar 39 kali frekuensinya dari koin terkecil.
- **F18** (critical, segment 37): “Kunci yang menyebut beberapa kunci” turns the lock into a key. The measured feature was a lock that listed several keys. “Lebih dari empat kali lebih sering” also leaves the comparison open to being read as an excess rather than a frequency ratio.  
  Proposed fix: Dari 2017 sampai 2025, frekuensi ditemukannya aturan penguncian yang mencantumkan beberapa kunci pada koin bernilai menengah lebih dari empat kali frekuensinya pada koin bernilai sangat kecil.
- **F19** (major, segment 44): “Peningkatan kuantum” can sound like an advance in quantum computing rather than an upgrade to Bitcoin. The standalone question does not make clear what would be upgraded.  
  Proposed fix: Replace “peningkatan kuantum” with “pembaruan Bitcoin untuk menghadapi risiko dari komputer kuantum”.
- **F20** (critical, segment 44): “Apakah … akan membuat” reads as a question about what a future upgrade will do. The English asks what would happen if Bitcoin were upgraded.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">Jika Bitcoin diperbarui untuk menghadapi risiko dari komputer kuantum, apakah koinnya yang bernilai kecil akan menjadi terlalu mahal untuk dibelanjakan?</a>
- **F21** (major, segment 45): “Tanda tangan” on its own can suggest a handwritten signature. The standalone answer refers to a digital signature that authorizes spending a Bitcoin coin.  
  Proposed fix: Tanda tangan digital membuktikan bahwa Anda boleh membelanjakan sebuah koin Bitcoin.
- **F22** (critical, segment 45): “Harga biaya tetap” obscures what the model holds constant: the fee rate, not the total fee to spend each coin.  
  Proposed fix: Replace “Dalam sebuah model dengan harga biaya tetap” with “Dalam model dengan tarif biaya transaksi yang tetap”.
- **F23** (major, segment 45): “Yang paling ringan membuat … memakan biaya” leaves both the signature being compared and the action incurring the fee implicit. The result is about the fee to spend each affected coin using the smallest signature, not a cost of holding the coins.  
  Proposed fix: Dalam model dengan tarif biaya transaksi yang tetap, jika tanda tangan berukuran paling kecil digunakan, biaya untuk membelanjakan hampir separuh dari semua koin Bitcoin akan melebihi nilai masing-masing koin tersebut. Semua koin yang terkena dampak ini bernilai sangat kecil.
