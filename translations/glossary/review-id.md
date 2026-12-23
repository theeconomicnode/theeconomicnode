# Translation review: /id/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `900629fe908eeef55e2738236ad98031697508f1f0e36716c91120b72025b099`; 33127 tokens in, 10555 out; about $0.17.

## Verdict

Only after the fixes below. The Indonesian text drops the study period from five translated titles, changes three formulas that must remain verbatim, and uses wording that can make on-chain movements sound like payments or change the strength of a result label.

## Findings

- **F1** (major, segment 2): “Kata-kata kunci kami” reads like search keywords, not important terms used in the studies. “Rincian cara” also does not say that the counting rules are given exactly.  
  Proposed fix: Arti ukuran yang kami gunakan dalam studi Bitcoin dan istilah pentingnya, dijelaskan dengan bahasa sederhana, beserta cara persis kami menghitung setiap ukuran, keterbatasannya, dan cara mengutip setiap entri.
- **F2** (major, segment 8): “Pengeluaran” labels the topic as monetary outlays, although it covers on-chain movements whether or not anyone is paid.  
  Proposed fix: Replace the text inside the Spending button with “Perpindahan bitcoin”.
- **F3** (major, segment 25): “Laju pengeluaran terstandar usia” suggests expenses standardized by someone’s age, not the rate at which bitcoin coins are spent after adjusting for their age distribution.  
  Proposed fix: Laju pembelanjaan yang distandardisasi menurut usia koin bitcoin
- **F4** (major, segment 26): “Laju pengeluaran terstandar usia” gives the accessible link the same misleading expense label.  
  Proposed fix: Tautan ke Laju pembelanjaan yang distandardisasi menurut usia koin bitcoin
- **F5** (major, segment 27): “Pengeluaran” categorizes the measure as monetary outlays rather than on-chain movements.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F6** (major, segment 28): The first explanation of “koin” and “dibelanjakan” does not say that a coin is a separate piece of bitcoin or that spending it does not necessarily mean paying anyone.  
  Proposed fix: Cara membandingkan pembelanjaan koin bitcoin antartahun secara setara. Koin adalah satu bagian terpisah dari bitcoin. Dibelanjakan berarti dipindahkan, tidak selalu sebagai pembayaran. Proporsi koin yang sudah lama ada dan yang baru dibuat dijaga tetap sama agar bertambahnya jumlah koin yang sudah lama ada tidak memberi kesan bahwa lebih sedikit koin dibelanjakan.
- **F7** (major, segment 30): “Pita usia”, “Hanya-penuaan”, and “Campuran-tetap” obscure the distinction between changing the age distribution alone and applying observed rates to a fixed age distribution. “Pengeluaran” again suggests outlays.  
  Proposed fix: Kami membagi koin ke dalam kelompok usia dan menggunakan 2013–16 sebagai periode acuan. Jika komposisi usia berubah tetapi laju pembelanjaan setiap kelompok tetap pada tingkat 2013–16, kami akan memperoleh laju yang mencerminkan perubahan komposisi usia saja. Untuk perhitungan dengan komposisi usia tetap, kami menggunakan laju yang teramati dan komposisi usia 2013–16. Sisanya adalah residu.
- **F8** (major, segment 34): “Pita usia” does not clearly identify age groups as a choice that affects the results.  
  Proposed fix: Hasilnya bergantung pada periode acuan dan pembagian koin ke dalam kelompok usia. Residu bukan ukuran langsung perilaku.
- **F9** (critical, segment 90): “Pada periode studi” replaces the explicit 2014–25 period with a reference that depends on the linked study. “Lebih sering” also narrows the title’s general comparison to frequency.  
  Proposed fix: Replace the bracketed translation with “[Pada 2014–25, tingkat pembelanjaan koin bitcoin berukuran besar lebih tinggi, tetapi belakangan selisihnya menyempit]”.
- **F10** (major, segment 93): “Koin (output)” does not identify bitcoin in the heading, so “koin” can be read as an ordinary currency coin.  
  Proposed fix: Koin bitcoin (output)
- **F11** (major, segment 94): “Tautan ke Koin (output)” does not identify bitcoin and would not match the corrected heading.  
  Proposed fix: Tautan ke Koin bitcoin (output)
- **F12** (major, segment 98): “Di bawah 1.000 sats” introduces the exclusion threshold before explaining the unit.  
  Proposed fix: Koin dengan jumlah di bawah 1.000 sats tidak diikutkan dalam studi kami. Satu sat adalah seperseratus juta dari satu bitcoin.
- **F13** (major, segment 105): “Kelas ukuran koin (dolar)” leaves the type of coin unnamed and makes a classification by dollar value sound like physical size.  
  Proposed fix: Kelas nilai koin bitcoin (dolar AS)
- **F14** (major, segment 106): “Kelas ukuran koin (dolar)” repeats the ambiguous heading in the accessible link label.  
  Proposed fix: Tautan ke Kelas nilai koin bitcoin (dolar AS)
- **F15** (critical, segment 112): The inline formula changes “100,000,000” and “10,000” to period-grouped forms. Number localization must not alter inline code.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F16** (major, segment 119): “Pita ukuran” reads like a measuring tape, not a group of coins with similar amounts.  
  Proposed fix: Perputaran per kelompok ukuran (berdasarkan jumlah koin bitcoin)
- **F17** (major, segment 120): “Pita ukuran” makes the grouping unclear in the accessible link label as well.  
  Proposed fix: Tautan ke Perputaran per kelompok ukuran (berdasarkan jumlah koin bitcoin)
- **F18** (major, segment 121): “Pengeluaran” makes a count of coins used up sound like monetary outlays.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F19** (major, segment 124): “Dimiliki pita itu” attributes ownership to a size band. The denominator is a count of unspent coins in that group, not anyone’s holdings.  
  Proposed fix: Jumlah koin yang digunakan seluruhnya per tahun dibagi dengan rata-rata lintas tahun dari rata-rata harian jumlah koin yang belum dibelanjakan dalam kelompok itu.
- **F20** (critical, segment 130): “Pada periode studi” removes the explicit 2014–25 period from the translated title, and “lebih sering” narrows the comparison to frequency.  
  Proposed fix: Replace the bracketed translation with “[Pada 2014–25, tingkat pembelanjaan koin bitcoin berukuran besar lebih tinggi, tetapi belakangan selisihnya menyempit]”.
- **F21** (critical, segment 164): “Efek terkecil yang akan berarti” reads as a future statement. The English describes a threshold set in advance for what would count as a meaningful effect.  
  Proposed fix: Pengujian, definisi, aturan lulus/gagal, dan besaran efek terkecil yang dianggap penting ditetapkan sebelum pengujian konfirmasi dijalankan. Jika memungkinkan, catatannya diberi cap waktu di Bitcoin.
- **F22** (major, segment 203): “Pengeluaran” misclassifies a measure of coin age at on-chain movement as a measure of outlays.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F23** (critical, segment 212): “Pada periode studi” removes the explicit 2014–25 period from the translated title, and “lebih sering” narrows the comparison to frequency.  
  Proposed fix: Replace the bracketed translation with “[Pada 2014–25, tingkat pembelanjaan koin bitcoin berukuran besar lebih tinggi, tetapi belakangan selisihnya menyempit]”.
- **F24** (major, segment 220): “Dijumlahkan dari semua penambang” can be read as saying that the timestamps themselves are summed. The measurements cover all miners collectively.  
  Proposed fix: Kami melihat blok, bukan orang di baliknya. Studi kami tentang penambangan mengukur laju penambahan blok dan waktu yang tercatat di dalamnya untuk semua penambang secara keseluruhan.
- **F25** (major, segment 228): “Bulat dalam bitcoin (1.000 sats)” does not say that 1.000 sats is the step for a round amount, rather than the only amount that qualifies.  
  Proposed fix: Jumlah bulat dalam bitcoin (kelipatan 1.000 sats)
- **F26** (major, segment 229): “Bulat dalam bitcoin (1.000 sats)” leaves the same ambiguity in the accessible link label.  
  Proposed fix: Tautan ke Jumlah bulat dalam bitcoin (kelipatan 1.000 sats)
- **F27** (critical, segment 235): The inline formula changes “1,000” to “1.000”. The prose may use Indonesian grouping, but the formula must remain verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F28** (major, segment 242): “Bulat dalam bitcoin (10.000 sats)” does not say that 10.000 sats is the step for a round amount, rather than the only amount that qualifies.  
  Proposed fix: Jumlah bulat dalam bitcoin (kelipatan 10.000 sats)
- **F29** (major, segment 243): “Bulat dalam bitcoin (10.000 sats)” leaves the same ambiguity in the accessible link label.  
  Proposed fix: Tautan ke Jumlah bulat dalam bitcoin (kelipatan 10.000 sats)
- **F30** (critical, segment 249): The inline formula changes “10,000” to “10.000”. The formula must remain verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F31** (critical, segment 261): “Kami mengurangi setengah dari proporsi yang ditemukan pada jarak 3–5%” can mean halving the outside-band share without subtracting it from the near-round share. The English specifies a subtraction.  
  Proposed fix: Dari proporsi koin yang nilainya berselisih paling banyak 1% dari angka acuan, kami mengurangkan separuh proporsi koin yang nilainya berselisih 3–5% dari angka acuan. Bagian yang dikurangkan itu merupakan taksiran proporsi yang memenuhi kriteria secara kebetulan.
- **F32** (major, segment 293): “Pita ukuran” suggests a measuring tape rather than a group defined by a range of coin amounts.  
  Proposed fix: Kelompok ukuran
- **F33** (major, segment 294): “Tautan ke Pita ukuran” repeats the misleading term in the accessible link label.  
  Proposed fix: Tautan ke Kelompok ukuran
- **F34** (major, segment 295): “Pengeluaran” presents the topic as outlays rather than on-chain movements.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F35** (major, segment 298): “Termasuk dalam satu pita” and “berpindah pita” do not clearly describe membership in a fixed size group.  
  Proposed fix: Setiap koin berukuran 1.000 sats atau lebih masuk ke satu kelompok ukuran berdasarkan jumlahnya saat dibuat. Koin tidak pernah berpindah kelompok.
- **F36** (major, segment 300): “Pita ditetapkan dalam sats” obscures that the group boundaries are fixed in sats and that their dollar equivalents change.  
  Proposed fix: Batas setiap kelompok tetap dalam sats, sehingga nilai batas itu dalam dolar berubah mengikuti harga bitcoin.
- **F37** (critical, segment 302): “Pada periode studi” removes the explicit 2014–25 period from the translated title, and “lebih sering” narrows the comparison to frequency.  
  Proposed fix: Replace the bracketed translation with “[Pada 2014–25, tingkat pembelanjaan koin bitcoin berukuran besar lebih tinggi, tetapi belakangan selisihnya menyempit]”.
- **F38** (critical, segment 310): “Mengesampingkan kemungkinan adanya” implies ruling out the existence of any effect. The criterion rules out an effect large enough to meet the pre-set threshold.  
  Proposed fix: Dituliskan dalam protokol yang dibekukan sebelum pengujian konfirmasi dijalankan. Suatu hasil &quot;mengesampingkan&quot; efek yang cukup besar untuk dianggap penting jika seluruh intervalnya berada di bawah ambang itu.
- **F39** (major, segment 317): “Laju pengeluaran berdasarkan jumlah koin” sounds like a rate of monetary outlays. This measure counts existing bitcoin coins that were spent, regardless of their value or whether anyone was paid.  
  Proposed fix: Laju pembelanjaan berdasarkan jumlah koin bitcoin (koin yang sudah ada)
- **F40** (major, segment 318): “Laju pengeluaran” gives the accessible link the same misleading outlay label.  
  Proposed fix: Tautan ke Laju pembelanjaan berdasarkan jumlah koin bitcoin (koin yang sudah ada)
- **F41** (major, segment 319): “Pengeluaran” misclassifies this count-based measure as one of outlays.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F42** (major, segment 331): “Laju pengeluaran menurut nilai” can be read as the value of purchases or other outlays. The measure uses the amount of bitcoin moved from existing coins.  
  Proposed fix: Laju pembelanjaan berdasarkan nilai koin bitcoin (koin yang sudah ada)
- **F43** (major, segment 332): “Laju pengeluaran menurut nilai” repeats the misleading outlay label in the accessible link.  
  Proposed fix: Tautan ke Laju pembelanjaan berdasarkan nilai koin bitcoin (koin yang sudah ada)
- **F44** (major, segment 333): “Pengeluaran” misclassifies this value-based measure as one of outlays.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F45** (critical, segment 336): “Rata-rata kuartalnya” does not clearly say that the quarterly estimates are averaged. “Akan dibelanjakan selama setahun pada laju tersebut” can read as a forecast rather than an annualized interpretation conditional on the pace staying the same.  
  Proposed fix: Untuk setiap kuartal tiga bulanan: 4 × (jumlah sats yang dibelanjakan selama kuartal itu dari koin yang sudah ada pada awal kuartal) ÷ (jumlah sats dalam koin tersebut pada awal kuartal). Angka untuk beberapa tahun adalah rata-rata angka dari semua kuartal dalam rentang itu. Nilai 0,4 berarti bahwa jika laju tersebut tetap sama selama setahun, 40% dari jumlah bitcoin dalam koin-koin itu akan dibelanjakan.
- **F46** (critical, segment 345): “Dapat dikesampingkan” means that a result could be ruled out, not that it was ruled out. “Belum dapat ditentukan” also departs from the fixed unresolved label.  
  Proposed fix: Didukung, belum terjawab, dan dikesampingkan
- **F47** (critical, segment 346): The accessible link repeats “dapat dikesampingkan”, weakening a result already reached to a possibility.  
  Proposed fix: Tautan ke Didukung, belum terjawab, dan dikesampingkan
- **F48** (critical, segment 350): “Dapat dikesampingkan” weakens the classification from ruled out to could be ruled out. “Belum dapat ditentukan” should use the same fixed label as the heading.  
  Proposed fix: Didukung: hasilnya memenuhi aturan yang kami tuliskan sebelum pengujian dijalankan. Belum terjawab: rentangnya terlalu lebar atau melintasi ambang, sehingga datanya tidak cukup untuk menentukan hasilnya. Dikesampingkan: seluruh rentang tetap di bawah efek terkecil yang berarti.
- **F49** (major, segment 352): “Belum dapat ditentukan” does not match the fixed result label, and “tidak dapat memastikannya” can suggest a tentative answer that merely lacks confirmation, rather than that the data did not answer the question.  
  Proposed fix: Belum terjawab tidak berarti tidak ada efek. Artinya, data yang ada tidak cukup bagi kami untuk menjawabnya.
- **F50** (major, segment 373): “Perputaran nilai menurut pita ukuran” does not clearly identify turnover calculated separately for groups of similarly sized coins.  
  Proposed fix: Perputaran per kelompok ukuran (berdasarkan nilai)
- **F51** (major, segment 374): “Pita ukuran” makes the grouping unclear in the accessible link label as well.  
  Proposed fix: Tautan ke Perputaran per kelompok ukuran (berdasarkan nilai)
- **F52** (major, segment 375): “Pengeluaran” makes coin turnover sound like a measure of outlays.  
  Proposed fix: Replace “Pengeluaran” with “Perpindahan bitcoin”.
- **F53** (major, segment 378): “Dimiliki pita itu” and “pita itu membelanjakan” turn a size group into an owner and spender. The ratio describes sats in a category, not an actor’s spending.  
  Proposed fix: Jumlah sats yang dibelanjakan dalam setahun dari koin dalam kelompok itu dibagi dengan rata-rata jumlah sats yang ada dalam kelompok tersebut setiap hari. Angka perputaran 10 berarti jumlah sats yang dibelanjakan dalam setahun adalah sepuluh kali rata-rata saldo harian kelompok itu. Ini tidak berarti setiap koin berpindah sepuluh kali.
- **F54** (critical, segment 384): “Pada periode studi” removes the explicit 2014–25 period from the translated title, and “lebih sering” narrows the comparison to frequency.  
  Proposed fix: Replace the bracketed translation with “[Pada 2014–25, tingkat pembelanjaan koin bitcoin berukuran besar lebih tinggi, tetapi belakangan selisihnya menyempit]”.
- **F55** (major, segment 395): “Dimiliki dompet” attributes ownership to a wallet. The limitation concerns whether coins can be associated with the same wallet or the same person.  
  Proposed fix: Tidak dapat kami katakan koin mana yang terkait dengan dompet yang sama atau orang yang sama. Karena itu, perpindahan antardompet milik orang yang sama terlihat seperti transaksi lain.

## Could not verify

- Whether the separately supplied Indonesian accessibility labels replace the English aria-label values in the rendered page.
- Whether the bracketed Indonesian study titles match the titles used on the linked Indonesian pages; those pages were not supplied.
