# Translation review: /id/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `638ca52ae579b6afd9aa578928847df497d5d47365af0e47e152d11c8344930c`; 38444 tokens in, 11189 out; about $0.09.

## Verdict

Only after the fixes below. The Indonesian version needs to distinguish more clearly between predictions that matched the checks and claims that were proved, between exact sat multiples and minimum amounts, and between observed dollar rounding and the estimate after subtracting chance matches.

## Findings

- **F1** (critical, segment 11): “Porsi dolar bergerak antara 1,7% dan 5,1% per tahun” can be read as an annual rate of change or a share of dollar activity. The figures are the range of yearly shares of amounts that were round in dollars.  
  Proposed fix: Porsi jumlah yang bulat dalam dolar berkisar antara 1,7% dan 5,1% menurut tahun, dengan rata-rata sedikit lebih tinggi daripada pada 2015–19.
- **F2** (major, segment 16): “Jumlah bitcoin yang bulat telah memudar” makes the amounts themselves sound as if they have faded. The finding is that such amounts have become less frequent among small outputs.  
  Proposed fix: Jumlah yang bulat dalam bitcoin makin jarang ditemukan pada output kecil
- **F3** (critical, segment 19): “Output yang berada dalam 1% dari angka dolar bulat” does not clearly say that 1% is the maximum deviation from the round dollar figure. “Jumlah yang diperkirakan muncul di sana” also leaves unclear that what is subtracted is a count of outputs.  
  Proposed fix: Garis biru menghitung output yang, berdasarkan harga hari itu, bernilai dalam dolar dengan selisih paling banyak 1% dari angka dolar bulat, lalu mengurangi hitungan itu dengan banyaknya output yang diperkirakan masuk rentang tersebut secara kebetulan.
- **F4** (major, segment 26): “Ditampilkan terpisah untuk 2025” suggests that 2025 is shown separately from other years. The chart is for 2025 only, with the breakdown by output size.  
  Proposed fix: Porsi output dalam transaksi sederhana yang bulat dalam masing-masing mata uang pada 2025, menurut kelas nilai output dalam dolar berdasarkan harga penutupan harian
- **F5** (major, segment 40): “Ditampilkan terpisah untuk 2025” again suggests a comparison with other years. The groups are all from 2025 and are defined by the daily high–low price range.  
  Proposed fix: Porsi output kecil (di bawah $100) dalam transaksi sederhana yang bulat dalam masing-masing mata uang pada 2025, menurut rentang antara harga tertinggi dan terendah hari itu
- **F6** (critical, segment 58): “Mata uang yang dipikirkan seseorang” means a currency someone thinks about. The limitation is that rounding cannot identify the currency someone uses as their frame of reference for amounts.  
  Proposed fix: Penjelasan itu adalah gagasan yang tidak dapat diuji oleh studi ini: pembulatan tidak menunjukkan mana yang merupakan harga, dalam mata uang apa seseorang memikirkan suatu jumlah, ataupun tahap moneter yang berlaku.
- **F7** (critical, segment 61): “Salah satu dari kedua porsi itu dapat berubah” suggests that only one share can change. The limitation applies to each share: change outputs can affect the bitcoin measure or the dollar estimate.  
  Proposed fix: Output kembalian dapat masuk hitungan bitcoin, berada dekat angka dolar bulat, atau masuk pita latar, sehingga masing-masing porsi bisa terpengaruh. Data ini tidak dapat memisahkan output kembalian.
- **F8** (critical, segment 63): “Dapat menggeser salah satu porsi” likewise suggests an effect restricted to one share. The English cautions that each share can be affected by service conventions without a change in pricing.  
  Proposed fix: Konvensi layanan dapat memengaruhi masing-masing porsi tanpa perubahan apa pun dalam penetapan harga: penarikan dan pembayaran dari bursa, pengaturan bawaan dompet, pemotongan biaya, dan pemilihan koin.
- **F9** (major, segment 64): “Koreksi kebetulan” can mean an accidental correction. Here it is the adjustment for outputs expected to appear round in dollars by chance.  
  Proposed fix: Kami tidak memiliki bukti apakah pengurangan untuk output yang diperkirakan tampak bulat dalam dolar secara kebetulan mengimbangi efek ini.
- **F10** (critical, segment 88): “Output yang berada dalam 1% dari angka dolar bulat … setelah dikurangi jumlah” leaves both the tolerance and the subtraction unclear. The tolerance applies to the output’s dollar value; the chance subtraction applies to the aggregate count, not to individual amounts.  
  Proposed fix: Berdasarkan harga penutupan hari itu, kami menghitung output yang nilai dolarnya berselisih paling banyak 1% dari angka dolar bulat (1, 2, 2,5, atau 5, masing-masing dikalikan 10ⁿ dolar). Dari hitungan itu, kami mengurangi banyaknya output yang diperkirakan masuk rentang tersebut secara kebetulan. Kelipatan tepat 10.000 sats dihitung bulat dalam bitcoin. Kami juga melaporkan hasil pada tingkat 1.000 sats.
- **F11** (major, segment 92): “Kami menghitung jumlah dan tanggal” reads as though the amounts and dates themselves are calculated. They are the attributes used to tally eligible outputs; only totals are published.  
  Proposed fix: Tidak. Kami membuat tabulasi output yang memenuhi syarat menurut jumlah dan tanggal, lalu hanya menerbitkan totalnya. Tidak ada alamat, orang, atau perusahaan yang diidentifikasi.
- **F12** (major, segment 96): “Satu proses kode yang ditetapkan sebelumnya” blurs two separate facts: the code was fixed in advance, and the published numbers come from one execution of that code.  
  Proposed fix: Tidak. Angka yang diterbitkan berasal dari satu kali pelaksanaan kode yang telah ditetapkan sebelumnya, dengan data hingga 9 Desember 2026.
- **F13** (critical, segment 111): “Dikurangi garis dasar kebetulan dari pita 3–5% jauhnya” leaves the reference point and the chance adjustment unclear. The bands are 3–5% away from the same round dollar figures, and they are used to estimate the chance baseline for the measured share.  
  Proposed fix: Bulat dalam dolar berarti nilai output pada harga penutupan harian berada dalam rentang ±1% di sekitar angka bulat (1, 2, 2,5, atau 5, masing-masing dikalikan 10ⁿ USD). Porsi yang dilaporkan dikurangi dengan porsi yang diperkirakan masuk rentang itu secara kebetulan, berdasarkan pita yang berjarak 3–5% dari angka bulat tersebut.
- **F14** (major, segment 111): “Ukuran dolar” obscures that the split is by the size of the output measured in dollars, not a size or denomination of the dollar itself.  
  Proposed fix: Kami membagi output menurut bentuk transaksi dan besar nilai output dalam dolar.
- **F15** (critical, segment 111): “Keduanya didaftarkan sebelumnya” drops the formal pra-registrasi label. “Dalam sensitivitas penyebut eksploratif” does not clearly identify the separate exploratory check as a test of sensitivity to changing the denominator.  
  Proposed fix: Penurunan itu tetap terlihat ketika bulan-bulan spam 2015 dikeluarkan atau periode dimulai pada 2016 (keduanya tercantum dalam pra-registrasi), serta dalam pemeriksaan eksploratif yang menguji sensitivitas hasil terhadap perubahan penyebut untuk output token.
- **F16** (critical, segment 113): “Prediksi terbukti” on its own suggests proof of the predictions. The English says the predictions held in a narrower form in a specified check, explicitly not in a held-out confirmation.  
  Proposed fix: <b>Prediksi terbukti sesuai dengan hasil pemeriksaan, tetapi dalam cakupan yang lebih sempit. Ini adalah pemeriksaan yang ditetapkan sebelumnya pada data yang sudah dieksplorasi.</b>
- **F17** (critical, segment 117): “Terbukti” reads as a proof label rather than a statement that the listed predictions matched the results of the pre-specified check.  
  Proposed fix: <b>Prediksi terbukti sesuai dengan hasil pemeriksaan yang ditetapkan sebelumnya:</b>
- **F18** (critical, segment 118): “Tidak terbukti” can mean merely unproven. Here the prediction failed: the observed lead at the finer level was in the opposite direction.  
  Proposed fix: <b>Prediksi tidak terbukti dalam pemeriksaan:</b> keunggulan dolar pada tingkat 1.000 sats. Pada tingkat itu, pembulatan bitcoin justru tetap unggul.
- **F19** (major, segment 120): “Tidak ada keunggulan yang dapat ditentukan” gives the broad implication but omits the specific “tied” classification, labeled “seri” in the calm-day table and defined by an interval that includes zero.  
  Proposed fix: Jika hanya hari tenang yang dihitung, dolar juga unggul pada 2020–22 untuk transaksi sederhana, sedangkan hasil 2023–24 berstatus seri.
- **F20** (major, segment 122): “Memberi kualifikasi” does not convey that later evidence can qualify a finding by limiting or refining its scope. This is one of the specified grounds for changing a finding’s status.  
  Proposed fix: Status berubah hanya ketika bukti baru mereplikasi suatu temuan, membatasi cakupannya, atau bertentangan dengannya; laporan ini tidak pernah ditulis ulang.
- **F21** (critical, segment 123): “Dikurangi kebetulan” does not specify the adjustment to the 3,9% observation: the reported share is net of the share expected to look round by chance.  
  Proposed fix: Di antara output kecil (di bawah $100) dalam transaksi sederhana pada 2025, porsi yang bulat dalam dolar adalah 3,9% setelah dikurangi porsi yang diperkirakan tampak bulat secara kebetulan, sedangkan 2,0% merupakan kelipatan tepat 10.000 sats.
- **F22** (major, segment 128): “Tidak ada keunggulan yang dapat ditentukan” loses the named “tied” status of the 2023–24 results. The status is “seri” under the study’s statistical rule, not a claim that the two shares were equal.  
  Proposed fix: Dalam perbandingan yang hanya mencakup hari tenang, dolar juga unggul pada 2020–22, sedangkan hasil 2023–24 berstatus seri.
- **F23** (critical, segment 142): “Porsi pita dekat ... di pita 3–5% jauhnya, yang lebarnya sekitar dua kali lipat” leaves the distance reference unclear and can imply that each chance band is about twice as wide. The subtraction uses half the share in the two bands combined, whose combined width is about twice that of the near band.  
  Proposed fix: Porsi yang dilaporkan adalah porsi output dalam pita dekat dikurangi setengah dari porsi output dalam kedua pita yang berjarak 3–5% dari angka dolar bulat tersebut. Lebar gabungan kedua pita itu sekitar dua kali lebar pita dekat.
- **F24** (critical, segment 149): “Dalam 1% dari angka bulat” does not clearly distinguish a tolerance around a round figure from a fraction of that figure. The relative tolerance is the point of the contrast with the fixed sat grid.  
  Proposed fix: Uji dolar bersifat relatif: selisih dari angka bulat paling banyak 1%, dengan tingkat keketatan yang sama untuk jumlah berapa pun.
- **F25** (major, segment 150): “Himpunan dolar sempit” does not identify what is restricted. The English refers to the limited set of dollar figures that the test treats as round.  
  Proposed fix: Daftar angka dolar yang dianggap bulat terbatas ($30, $40 dan $75 tidak dihitung), sedangkan setiap kelipatan 10.000 sats dihitung.
- **F26** (critical, segment 152): “Dikurangi latar belakang kebetulan” is opaque, and “kurangi 0,01% pada 10.000 sats, 0,1% pada 1.000” can be read as relative percentage cuts to the measured shares. These are background shares to subtract from the raw bitcoin shares at the two levels.  
  Proposed fix: Porsi dolar sudah dikurangi porsi yang diperkirakan tampak bulat secara kebetulan, sedangkan porsi bitcoin masih mentah. Dengan asumsi sebaran seragam, koreksi protokol mengurangi porsi bitcoin mentah dengan porsi yang diperkirakan muncul secara kebetulan: 0,01% dari seluruh output yang dihitung untuk tingkat 10.000 sats dan 0,1% untuk tingkat 1.000 sats. Koreksi ini tidak membalikkan hasil apa pun, tetapi memperkecil keunggulan porsi pada tingkat 1.000 sats atas porsi dolar pada 2026 menjadi 0,03 poin persentase.
- **F27** (critical, segment 155): “Pita kebetulan 1,933 kali selebar pita dekat” can be read as a width ratio for each band. The ratio used in the sensitivity check is for the combined width of the chance bands.  
  Proposed fix: Satu contoh yang dapat dihitung: pada skala logaritmik, lebar gabungan pita yang digunakan untuk memperkirakan kemunculan secara kebetulan adalah 1,933 kali lebar pita dekat, bukan tepat 2 kali.
- **F28** (critical, segment 192): “Dihitung pada 10.000 sats atau lebih” can be read as counting all outputs at or above a minimum amount. The finding is about the step size used to test for exact multiples.  
  Proposed fix: Keunggulan dolar hanya bertahan jika kriteria bulat dalam bitcoin memakai kelipatan tepat dengan langkah 10.000 sats atau lebih besar; hasil untuk langkah 1.000 sats dinyatakan di samping angka utama, dan penurunan tetap terlihat.
- **F29** (critical, segment 194): “Lebih dari sepertiga tahun berada di luar 0,8–1,25. Tidak ada yang demikian” does not clearly say that the range applies to the ratio, or that no individual year falls outside it. The English reports more than just the flag not triggering.  
  Proposed fix: Sesuai amandemen, penanda komposisi akan aktif jika rasio tersebut berada di luar rentang 0,8–1,25 pada lebih dari sepertiga tahun yang diteliti. Tidak satu pun tahun memiliki rasio di luar rentang itu.
- **F30** (critical, segment 243): “Dolar pertama kali unggul di setiap tahun berikutnya mulai 2025” can be read as saying that the dollar share never led before 2025. The rule dates the start of the uninterrupted lead, not the first lead ever.  
  Proposed fix: Jika semua bentuk kecuali konsolidasi digabung, keunggulan dolar yang bertahan pada setiap tahun berikutnya dalam data bermula pada 2025, baik jika semua hari dihitung (3,66% dibandingkan 2,34%) maupun jika hanya hari tenang yang dihitung (4,74% dibandingkan 2,30%), dan penanda komposisi tidak aktif.
- **F31** (major, segment 243): “Hari-hari paling awal Kraken ... tipis” does not convey what was thin: trading activity in the earliest days of Kraken’s data.  
  Proposed fix: Aktivitas perdagangan pada hari-hari paling awal dalam data <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> (Oktober 2013) rendah, dan hari dengan hanya satu transaksi perdagangan digolongkan sebagai hari tenang.
- **F32** (critical, segment 245): “Bulat pada 1.000 sats” can mean an amount of exactly 1.000 sats rather than any exact multiple of 1.000 sats.  
  Proposed fix: Setiap baris membandingkan porsi output kecil yang merupakan kelipatan tepat 1.000 sats pada periode awal dengan porsi yang sama pada 2022–26.
- **F33** (critical, segment 259): “Tidak satu pun dari pemeriksaan ini menjawab langkah sat yang tetap” obscures the limitation: none of the checks addresses the effect of using a fixed step.  
  Proposed fix: Tidak satu pun pemeriksaan ini menguji pengaruh penggunaan langkah tetap dalam sats.
- **F34** (critical, segment 261): “Kemungkinan besar berada di bentuk batch dan bentuk lain” keeps the hedge but drops “mostly,” which qualifies the share of fixed-denomination CoinJoin outputs expected to occur outside simple transactions.  
  Proposed fix: Sebagian besar output CoinJoin berdenominasi tetap kemungkinan berada dalam transaksi berbentuk batch atau bentuk lain di luar transaksi sederhana, meskipun sebagian dapat muncul dalam transaksi sederhana.
- **F35** (major, segment 264): “Still somewhat of a fantasy” is left untranslated. This is the cited work’s conclusion, not its title; leaving it in English makes both the conclusion and its hedge inaccessible to readers who do not read English.  
  Proposed fix: Karya itu menelusuri anomali awal ke hadiah coinbase, judi dadu, dan serangan pembanjiran Juli 2015, lalu menyimpulkan bahwa status bitcoin sebagai satuan hitung “masih agak bersifat angan-angan”.
- **F36** (major, segment 265): “Users frequently think in terms of dollars” is left untranslated. It is an assumption of the cited study, including the qualifier “frequently,” not a title or a finding.  
  Proposed fix: Bertolak dari asumsi bahwa “pengguna sering memikirkan jumlah dalam dolar”
- **F37** (critical, segment 334): “Keterangan tentang ukuran efek, yang disusun setelah analisis” can say the statement has already been drafted. The disclosure is that the promised retrospective statement is still forthcoming.  
  Proposed fix: Halaman itu menyatakan bahwa keterangan retrospektif tentang ukuran efek yang dijanjikan pada halaman metode kami masih akan ditambahkan (versi 1.1);
- **F38** (major, segment 338): “Makalah stablecoin bulat dolar” can describe the stablecoin itself as round in dollars. The subject of the removed paper was round-dollar amounts involving stablecoins.  
  Proposed fix: Makalah tentang jumlah bulat dalam dolar pada stablecoin (Applied Economics Letters, 2026)

## Could not verify

- In segment 128, “first lead in 2025” is ambiguous alongside the earlier calm-day leads stated in the same sentence. The translation’s reading of 2025 as the start of the lasting lead is supported by segments 65, 70 and 242.
- The supplied segments do not establish whether the linked descriptions in segments 100–101 reproduce official page titles, or whether “reviews folder” in segment 273 is a literal directory name.
