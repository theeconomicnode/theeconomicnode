# Translation review: /id/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a43dd83e0d6ee74c9046cc577efa5ec80756218dce9fb6236ed7bc1489777d1a`; 38490 tokens in, 13311 out; about $0.21.

## Verdict

Only after the fixes below. The translation changes several measurement definitions and result labels, obscures the distinction between recorded coin movements and economic expenditure, and drops the study period from five translated citations.

## Findings

- **F1** (major, segment 2): The standalone description uses the unexplained term “metrik” for the English “measures,” and “rincian cara” does not convey that the page gives the exact counting rules.  
  Proposed fix: Penjelasan sederhana tentang ukuran dan istilah penting yang kami gunakan dalam studi Bitcoin, cara persis kami menghitung setiap ukuran, keterbatasannya, dan cara mengutip setiap entri.
- **F2** (major, segment 8): “Pengeluaran” suggests expenditure rather than the recorded movement of bitcoin, which may not involve a payment.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin” inside the existing button.
- **F3** (major, segment 25): “Laju pengeluaran terstandar usia” reads as an expenditure rate and does not make clear what is standardized.  
  Proposed fix: Laju pembelanjaan bitcoin dengan komposisi usia tetap<a class="perm" href="#age-standardized-spending-rate" aria-label="Link to Age-standardized spending rate">#</a>
- **F4** (major, segment 26): “Laju pengeluaran terstandar usia” repeats the misleading expenditure label in the accessible link text.  
  Proposed fix: Tautan ke laju pembelanjaan bitcoin dengan komposisi usia tetap
- **F5** (major, segment 27): “Pengeluaran” classifies this measure as expenditure rather than coin movement.  
  Proposed fix: Pembelanjaan bitcoin · Registri <a href="/methods/measures/#age-standardised-velocity">versi 1</a>, 13 Desember 2026
- **F6** (major, segment 28): “Pengeluaran” suggests purchases or expenses, and the first use of “koin” does not explain that it is one separate piece of bitcoin, not a whole bitcoin or a currency.  
  Proposed fix: Cara yang adil untuk membandingkan pembelanjaan bitcoin antartahun. Di sini, dibelanjakan berarti dipindahkan, tidak harus untuk pembayaran. Proporsi koin lama dan baru—masing-masing koin adalah satu bagian bitcoin yang terpisah—dijaga tetap sama. Dengan begitu, bertambahnya jumlah koin lama tidak memberi kesan bahwa laju pembelanjaan menurun.
- **F7** (major, segment 30): “Pita usia” and “Hanya-penuaan” obscure the calculation: it changes the proportions of coins in age groups, not the rate for each group, and does not measure coins physically aging.  
  Proposed fix: Kami mengelompokkan koin menurut usia dan memakai 2013–16 sebagai periode acuan. Dalam perhitungan «hanya komposisi usia yang berubah», kami menghitung pembelanjaan yang akan terlihat jika laju tiap kelompok tetap pada tingkat 2013–16 sementara komposisi usia berubah. Dalam perhitungan «komposisi tetap», kami memakai laju aktual tiap kelompok dengan komposisi usia 2013–16. Sisanya adalah residu.
- **F8** (major, segment 34): “Pita usia” obscures a methodological limitation: the result depends on how coins were grouped by age.  
  Proposed fix: Hasil bergantung pada periode acuan dan cara koin dikelompokkan menurut usia. Residu bukan ukuran langsung perilaku.
- **F9** (major, segment 36): “Lebih sering atau lebih jarang” limits the cited question to frequency, whereas “more or less” leaves room for measures by count and by value.  
  Proposed fix: Use the bracketed title “[Apakah tingkat pembelanjaan bitcoin lebih tinggi atau lebih rendah daripada dulu?]” after the unchanged link.
- **F10** (major, segment 40): “Proksi awal bin” leaves “bin” unexplained and does not tell a reader that the start of a block group is being used to approximate a creation time.  
  Proposed fix: Perkiraan waktu pembuatan dari awal kelompok blok<a class="perm" href="#bin-start-proxy" aria-label="Link to Bin-start proxy">#</a>
- **F11** (major, segment 41): The accessible label repeats the unexplained “Proksi awal bin.”  
  Proposed fix: Tautan ke perkiraan waktu pembuatan dari awal kelompok blok
- **F12** (major, segment 43): “Menentukan usia koin” describes calculating ages, whereas “dating coins” here means assigning their creation times. “Studi pengeluaran” also suggests a study of expenses.  
  Proposed fix: Cara singkat untuk memperkirakan waktu pembuatan koin yang mula-mula kami gunakan dalam studi pembelanjaan bitcoin, lalu kami ganti.
- **F13** (major, segment 45): “Memberi tanggal setiap output pada awal bin ... miliknya” can be read as saying when the dating operation happened rather than which time was assigned to each output. The untranslated “bin” further obscures the rule.  
  Proposed fix: Pemindaian pertama &quot;menggunakan waktu awal kelompok 1.000 blok yang memuat setiap output sebagai waktu pembuatan output itu (kelompok yang mencakup blok sebelum dan sesudah awal kuartal memasukkan output yang dibuat tepat setelah awal kuartal ke dalam stok awal kuartal tersebut)&quot;. Versi yang diterbitkan justru membagi setiap kelompok blok tepat pada awal setiap kuartal.
- **F14** (major, segment 49): “Lebih sering atau lebih jarang” narrows the cited question to frequency.  
  Proposed fix: Use “[Apakah tingkat pembelanjaan bitcoin lebih tinggi atau lebih rendah daripada dulu?]” after the unchanged link.
- **F15** (major, segment 90): “Dihargai dalam bitcoin” can mean valued in bitcoin rather than having a price set in bitcoin. The distinction matters to the study question.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F16** (critical, segment 102): “Selama tahun-tahun itu” removes 2014–25 from the Indonesian title and depends on the English text for its reference. “Belakangan berkurang” can describe an absolute decline rather than a narrowing gap. “Koin besar” also omits bitcoin from the translated title.  
  Proposed fix: Use “[Pada 2014–25, koin bitcoin berukuran besar lebih sering dibelanjakan, tetapi selisihnya belakangan mengecil]” after the unchanged link.
- **F17** (major, segment 108): “Jawabannya jatuh pada tahun yang sama” can sound as though the answer was obtained in the same calendar year, rather than that the recount returned the same year as its result.  
  Proposed fix: Replace the last sentence with “C1 berarti penghitungan ulang menghasilkan tahun yang sama dengan penghitungan sebelumnya.”
- **F18** (major, segment 110): “Dikonfirmasi pada hari tenang” can describe when confirmation took place instead of which days supplied the data. “Tahun pertama yang setiap tahun sesudahnya” also obscures the condition on later years.  
  Proposed fix: Replace the quoted consequence with &quot;Tahun persilangan boleh disebutkan sebagai tahun yang terkonfirmasi berdasarkan data hari tenang&quot;. Render the Y_calm definition as “Y_calm adalah tahun pertama yang menjadi titik awal perbandingan ini: pada setiap tahun sesudahnya, hasilnya &quot;dolar unggul&quot; jika hanya hari tenang yang dihitung.”
- **F19** (major, segment 112): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F20** (major, segment 115): “Koin (output)” leaves the heading open to an ordinary currency reading and omits the glossary-required subject, bitcoin.  
  Proposed fix: Koin bitcoin (output)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F21** (major, segment 116): The accessible label “Koin (output)” likewise fails to identify the heading as being about bitcoin coins.  
  Proposed fix: Tautan ke Koin bitcoin (output)
- **F22** (major, segment 118): “Satu jumlah bitcoin yang dibuat” can suggest that a transaction creates new bitcoin. The definition is about creating a discrete coin with an amount, not issuing currency.  
  Proposed fix: Replace the first sentence with “Satu bagian bitcoin yang terpisah, yang terbentuk sebagai output sebuah transaksi.”
- **F23** (major, segment 120): The exclusion threshold uses “1.000 sats” at the page’s first use of “sats” without saying what the unit is.  
  Proposed fix: Koin berukuran kurang dari 1.000 sats (satu sat adalah seperseratus juta dari satu bitcoin) tidak diikutkan dalam studi kami.
- **F24** (major, segment 124): “Lebih sering atau lebih jarang” narrows the cited question to frequency.  
  Proposed fix: Use “[Apakah tingkat pembelanjaan bitcoin lebih tinggi atau lebih rendah daripada dulu?]” after the unchanged link.
- **F25** (major, segment 127): “Kelas ukuran koin (dolar)” omits bitcoin and can be read as classifying ordinary coins in dollars.  
  Proposed fix: Kelas ukuran koin bitcoin (dalam dolar)<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F26** (major, segment 128): The accessible label “Kelas ukuran koin (dolar)” has the same missing subject as the heading.  
  Proposed fix: Tautan ke kelas ukuran koin bitcoin (dalam dolar)
- **F27** (critical, segment 134): “100.000.000” and “10.000” alter literals inside inline code. Localized thousands separators must not change the source formula or its thresholds.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F28** (major, segment 138): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F29** (critical, segment 146): “Di samping hasil utama” changes the protocol’s reporting requirement: the 1,000-sat result is to be stated next to the headline, not simply next to the main result.  
  Proposed fix: Replace “hasil pada 1.000 sats dinyatakan di samping hasil utama” with “hasil untuk 1.000 sats dicantumkan di samping judul utama”.
- **F30** (major, segment 150): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F31** (major, segment 153): “Pita ukuran” is a literal rendering that obscures the grouping by coin size. The heading also does not identify the coins as bitcoin.  
  Proposed fix: Perputaran berdasarkan jumlah koin bitcoin per kelompok ukuran<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F32** (major, segment 154): The accessible label repeats “pita ukuran” and omits bitcoin.  
  Proposed fix: Tautan ke perputaran berdasarkan jumlah koin bitcoin per kelompok ukuran
- **F33** (major, segment 155): “Pengeluaran” suggests expenditure, but this measure counts coins, regardless of their value or whether they moved as payment.  
  Proposed fix: Pembelanjaan bitcoin · Registri <a href="/methods/measures/#count-turnover-by-band">versi 1</a>, 11 Desember 2026
- **F34** (major, segment 156): “Jumlah koin yang dimiliki kelompok itu” makes a statistical group sound like an owner. The denominator is the count of coins in the group.  
  Proposed fix: Jumlah koin dari satu kelompok ukuran yang dibelanjakan dalam setahun, dibandingkan dengan jumlah koin dalam kelompok itu.
- **F35** (major, segment 158): “Dimiliki pita itu” obscures that the denominator is a daily count of unspent coins within a size group, not holdings owned by a group.  
  Proposed fix: Jumlah koin yang dibelanjakan per tahun dibagi dengan rata-rata jumlah harian koin yang belum dibelanjakan dalam kelompok ukuran itu. Rata-rata harian setiap tahun kemudian dirata-ratakan untuk seluruh tahun.
- **F36** (critical, segment 164): “Selama tahun-tahun itu” drops 2014–25 from the translated title, and “belakangan berkurang” can misstate the narrowing gap as an absolute fall.  
  Proposed fix: Use “[Pada 2014–25, koin bitcoin berukuran besar lebih sering dibelanjakan, tetapi selisihnya belakangan mengecil]” after the unchanged link.
- **F37** (major, segment 193): “Kecepatan perputaran bauran tetap” can read as the speed at which the mix itself circulates. The measure is the circulation rate calculated with the age mix held fixed.  
  Proposed fix: Laju perputaran bitcoin dengan komposisi usia tetap<a class="perm" href="#fixed-mix-velocity" aria-label="Link to Fixed-mix velocity">#</a>
- **F38** (major, segment 194): The accessible label repeats the misleading attachment in “kecepatan perputaran bauran tetap.”  
  Proposed fix: Tautan ke laju perputaran bitcoin dengan komposisi usia tetap
- **F39** (major, segment 198): “Fixed-mix,” “bauran dasar,” and “hanya-penuaan” obscure the connection to the fixed-composition and changing-composition calculations defined earlier. “Hanya-penuaan” in particular suggests aging rather than a change in age-group proportions.  
  Proposed fix: Dari protokol: &quot;komposisi tetap F (komposisi usia periode acuan × hazard kuartal ini)&quot;, di samping &quot;aktual A&quot; dan &quot;hanya komposisi usia yang berubah M (komposisi usia kuartal ini × H)&quot;, dengan &quot;hazard periode acuan H dan komposisi usia periode acuan&quot;. Hazard adalah laju pembelanjaan untuk satu kelompok usia.
- **F40** (major, segment 202): “Lebih sering atau lebih jarang” narrows the cited question to frequency.  
  Proposed fix: Use “[Apakah tingkat pembelanjaan bitcoin lebih tinggi atau lebih rendah daripada dulu?]” after the unchanged link.
- **F41** (major, segment 247): “Nol dengan laju yang dicocokkan” suggests numerical zeros with a matched speed. The label refers to comparison currencies with the same exchange-rate movements as the real currency.  
  Proposed fix: Pembanding dengan pola kurs yang sama (mata uang plasebo)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F42** (major, segment 248): The accessible label repeats the misleading literal wording “Nol dengan laju yang dicocokkan.”  
  Proposed fix: Tautan ke Pembanding dengan pola kurs yang sama (mata uang plasebo)
- **F43** (critical, segment 252): “16 nol” makes 16 refer to zeros rather than 16 comparison currencies, and “laju mata uang” does not identify what is multiplied by the constants: the currency’s exchange rate.  
  Proposed fix: Dari protokol: &quot;16 pembanding dengan pola kurs yang sama (kurs mata uang itu sendiri × konstanta tetap yang dipilih agar tidak ada angka bulat yang, setelah dikonversi, berada dekat angka bulat lain)&quot;. Kelebihan jumlah bulat pada suatu mata uang dibandingkan dengan ukuran yang sama untuk masing-masing dari 16 mata uang pembandingnya.
- **F44** (major, segment 261): “Pengeluaran” misclassifies the age-at-spending measure as a measure of expenses.  
  Proposed fix: Pembelanjaan bitcoin · Registri <a href="/methods/measures/#age-at-spending">versi 1</a>, 11 Desember 2026
- **F45** (critical, segment 270): “Selama tahun-tahun itu” drops 2014–25 from the translated title, and “belakangan berkurang” can misstate the narrowing gap as an absolute fall.  
  Proposed fix: Use “[Pada 2014–25, koin bitcoin berukuran besar lebih sering dibelanjakan, tetapi selisihnya belakangan mengecil]” after the unchanged link.
- **F46** (major, segment 278): “Dijumlahkan dari semua penambang” can be read as adding miners’ timestamps together. The source describes measuring block pace and timestamps across all miners, not summing clock readings.  
  Proposed fix: Kami melihat blok, bukan orang di baliknya. Studi penambangan kami mengukur laju blok dan waktu yang tercatat pada blok dengan menggunakan data dari semua penambang secara gabungan.
- **F47** (major, segment 295): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F48** (critical, segment 301): “Kelipatan ribuan sats” leaves the step vague. The measure counts exact multiples of one thousand sats.  
  Proposed fix: Proporsi koin yang jumlahnya merupakan kelipatan tepat seribu sats. Satu sat adalah seperseratus juta bitcoin.
- **F49** (critical, segment 305): “1.000 sats” modifies the inline-code literal for the modulo divisor.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F50** (major, segment 309): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F51** (critical, segment 315): “Jumlah genap 10.000 sats” can mean an even number or exactly 10,000 sats. The criterion is an exact multiple of 10,000 sats.  
  Proposed fix: Proporsi koin yang jumlahnya merupakan kelipatan tepat 10.000 sats, misalnya tepat 50.000 atau 120.000 sats. Satu sat adalah seperseratus juta bitcoin.
- **F52** (critical, segment 319): “10.000 sats” modifies the inline-code literal for the modulo divisor.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F53** (major, segment 323): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F54** (major, segment 337): “Dihargai dalam bitcoin” blurs valuation and setting a price in bitcoin.  
  Proposed fix: Use “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]” after the unchanged link.
- **F55** (major, segment 354): “Angka jumlah bulat utama kami” can sound as though the study’s reported figures are themselves round. The figures measure round amounts using this class of transaction.  
  Proposed fix: Replace the last sentence with “Angka utama kami tentang jumlah bulat dihitung menggunakan transaksi jenis ini.”
- **F56** (major, segment 363): “Pita ukuran” is an opaque calque. The entry names a group of coins with similar sizes, not a strip or measurement instrument.  
  Proposed fix: Kelompok ukuran koin bitcoin<a class="perm" href="#size-band" aria-label="Link to Size band">#</a>
- **F57** (major, segment 364): The accessible label repeats the opaque term “Pita ukuran.”  
  Proposed fix: Tautan ke Kelompok ukuran koin bitcoin
- **F58** (major, segment 365): “Pengeluaran” mislabels the category as expenses.  
  Proposed fix: Pembelanjaan bitcoin · Didefinisikan dalam teks studi
- **F59** (major, segment 368): “Termasuk dalam satu pita” and “berpindah pita” obscure the rule that each qualifying coin is assigned to one size group when created and never reclassified.  
  Proposed fix: Setiap koin berukuran 1.000 sats atau lebih masuk ke satu kelompok berdasarkan ukurannya saat dibuat. Koin itu tidak pernah berpindah kelompok.
- **F60** (major, segment 370): “Pita ditetapkan dalam sats” obscures what stays fixed as the dollar price changes: the size-group boundaries.  
  Proposed fix: Batas tiap kelompok ukuran ditetapkan dalam sats, sehingga nilai batas itu dalam dolar berubah mengikuti harga bitcoin.
- **F61** (critical, segment 372): “Selama tahun-tahun itu” drops 2014–25 from the translated title, and “belakangan berkurang” can misstate the narrowing gap as an absolute fall.  
  Proposed fix: Use “[Pada 2014–25, koin bitcoin berukuran besar lebih sering dibelanjakan, tetapi selisihnya belakangan mengecil]” after the unchanged link.
- **F62** (critical, segment 380): “Mengesampingkan kemungkinan adanya suatu efek” can be read as ruling out the existence of any effect. The criterion rules out an effect of a size that would matter, not all smaller effects.  
  Proposed fix: Dituliskan dalam protokol yang dibekukan sebelum pengujian konfirmasi dijalankan. Suatu hasil &quot;mengesampingkan&quot; efek yang mencapai ambang itu jika seluruh intervalnya berada di bawah ambang tersebut.
- **F63** (major, segment 387): “Laju pengeluaran” suggests money spent on expenses, whereas the numerator is a count of coins moved. The heading also uses “koin” without identifying bitcoin.  
  Proposed fix: Laju pembelanjaan berdasarkan jumlah koin bitcoin (koin yang sudah ada)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F64** (major, segment 388): “Laju pengeluaran” carries the same expenditure reading in the accessible label.  
  Proposed fix: Tautan ke laju pembelanjaan berdasarkan jumlah koin bitcoin (koin yang sudah ada)
- **F65** (major, segment 389): “Pengeluaran” mislabels the category as expenses.  
  Proposed fix: Pembelanjaan bitcoin · Registri <a href="/methods/measures/#count-velocity-existing-stock">versi 1</a>, 13 Desember 2026
- **F66** (major, segment 398): “Lebih banyak atau lebih sedikit dibelanjakan” can be read specifically as an amount of bitcoin and does not match the other Indonesian rendering of the same cited title. The English question does not choose between count and value.  
  Proposed fix: Use “[Apakah tingkat pembelanjaan bitcoin lebih tinggi atau lebih rendah daripada dulu?]” after the unchanged link.
- **F67** (major, segment 401): “Laju pengeluaran menurut nilai” suggests expenditure. The value is the bitcoin amount carried by the coins, and the heading must identify the coins as bitcoin.  
  Proposed fix: Laju pembelanjaan berdasarkan nilai koin bitcoin (koin yang sudah ada)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F68** (major, segment 402): The accessible label likewise presents the measure as “pengeluaran” rather than the rate of coin movement by value.  
  Proposed fix: Tautan ke laju pembelanjaan berdasarkan nilai koin bitcoin (koin yang sudah ada)
- **F69** (major, segment 403): “Pengeluaran” mislabels the category as expenses.  
  Proposed fix: Pembelanjaan bitcoin · Registri <a href="/methods/measures/#value-velocity-existing-stock">versi 1</a>, 13 Desember 2026
- **F70** (critical, segment 406): “Akan dibelanjakan selama setahun pada laju tersebut” reads as a forward projection unless the condition is explicit. The 40% is an annualized interpretation if the quarter’s pace were sustained.  
  Proposed fix: Replace the last sentence with “Nilai 0,4 berarti 40% dari jumlah bitcoin dalam koin-koin itu akan dibelanjakan dalam setahun jika lajunya tetap sama.”
- **F71** (major, segment 412): “Lebih banyak atau lebih sedikit dibelanjakan” can be read specifically as an amount of bitcoin, whereas the cited question covers measures by count as well as by value.  
  Proposed fix: Use “[Apakah tingkat pembelanjaan bitcoin lebih tinggi atau lebih rendah daripada dulu?]” after the unchanged link.
- **F72** (critical, segment 415): “Dapat dikesampingkan” changes an outcome that was ruled out to one that could be ruled out. “Belum dapat ditentukan” also departs from the fixed result label for “unresolved.”  
  Proposed fix: Didukung, belum terjawab, dan dikesampingkan<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F73** (critical, segment 416): The accessible label repeats the change from “ruled out” to “dapat dikesampingkan,” a possibility rather than a test outcome.  
  Proposed fix: Tautan ke Didukung, belum terjawab, dan dikesampingkan
- **F74** (critical, segment 420): “Dapat dikesampingkan” weakens the outcome label. “Belum dapat ditentukan” does not match the fixed label “belum terjawab.”  
  Proposed fix: Didukung: hasil memenuhi aturan yang kami tuliskan sebelum pengujian. Belum terjawab: rentangnya terlalu lebar atau melintasi ambang, sehingga data tidak dapat menjawab pertanyaannya. Dikesampingkan: seluruh rentang berada di bawah efek terkecil yang berarti.
- **F75** (major, segment 422): “Tidak dapat memastikannya” can imply that the data points to an answer that cannot be confirmed. “We could not tell” leaves the question open, and the result label should match the heading.  
  Proposed fix: Belum terjawab tidak sama dengan tidak ada efek. Artinya, dari data yang ada, tidak dapat kami katakan apakah efeknya mencapai ambang yang berarti.
- **F76** (major, segment 433): “Pertukaran” means exchanges, whereas “trade-offs” means accepting a disadvantage in return for an advantage. These are constraints, not transactions.  
  Proposed fix: Replace “Biaya, batas, dan pertukaran yang melekat pada sistem” with “Biaya, batas, dan kompromi yang melekat pada sistem”.
- **F77** (major, segment 445): The repeated “dari” in “nilai tengah, dari blok-blok ... dari tarif biaya setiap blok” obscures that the percentile is calculated within each eligible block and then the median is taken across those block-level values.  
  Proposed fix: Untuk satu periode kesulitan dan satu persentil (ke-10, ke-50, atau ke-90), kami mengambil tarif biaya pada persentil itu di setiap blok yang memuat setidaknya dua transaksi, lalu mengambil nilai tengah dari semua nilai tersebut. Tarif biaya dinyatakan dalam sats per virtual byte, satuan ruang blok.
- **F78** (major, segment 455): “Pita ukuran” obscures that the turnover is measured separately for groups of bitcoin coins of similar size.  
  Proposed fix: Perputaran berdasarkan nilai per kelompok ukuran koin bitcoin<a class="perm" href="#value-turnover" aria-label="Link to Value turnover by size band">#</a>
- **F79** (major, segment 456): The accessible label repeats “pita ukuran” rather than identifying the coin-size groups.  
  Proposed fix: Tautan ke perputaran berdasarkan nilai per kelompok ukuran koin bitcoin
- **F80** (major, segment 457): “Pengeluaran” mislabels the category as expenses.  
  Proposed fix: Pembelanjaan bitcoin · Registri <a href="/methods/measures/#value-turnover-by-band">versi 1</a>, 11 Desember 2026
- **F81** (major, segment 458): “Kelompok itu membelanjakan ... dari yang dimilikinya” presents a statistical group as an owner making expenditures. This is a ratio of bitcoin amounts, not a measure of an actor’s spending.  
  Proposed fix: Jumlah bitcoin dalam koin yang dibelanjakan dari satu kelompok ukuran selama setahun, dibagi dengan jumlah bitcoin dalam koin di kelompok itu. Angka 10 berarti jumlah bitcoin yang dibelanjakan dalam setahun adalah sepuluh kali jumlah bitcoin yang menjadi pembaginya.
- **F82** (major, segment 460): “Pita itu membelanjakan ... rata-rata kepemilikannya” again turns a size group into an owner. The comparison is between sats moved and the average daily amount in the group.  
  Proposed fix: Jumlah sats dalam koin yang dibelanjakan dari kelompok ukuran itu selama setahun, dibagi dengan rata-rata jumlah sats yang tercakup dalam kelompok itu setiap hari. Perputaran sebesar 10 berarti jumlah sats yang dibelanjakan adalah sepuluh kali rata-rata jumlah sats harian tersebut. Ini tidak berarti setiap koin berpindah sepuluh kali.
- **F83** (critical, segment 466): “Selama tahun-tahun itu” drops 2014–25 from the translated title, and “belakangan berkurang” can misstate the narrowing gap as an absolute fall.  
  Proposed fix: Use “[Pada 2014–25, koin bitcoin berukuran besar lebih sering dibelanjakan, tetapi selisihnya belakangan mengecil]” after the unchanged link.
- **F84** (major, segment 477): “Dimiliki dompet” makes the wallet an owner. The limitation concerns whether coins are associated with the same wallet or owned by the same person.  
  Proposed fix: Tidak dapat kami katakan koin mana yang terkait dengan dompet yang sama atau dimiliki orang yang sama. Karena itu, perpindahan antardompet milik orang yang sama tampak seperti transaksi lain.

## Could not verify

- The exact published Indonesian titles of the linked studies and wording of quoted headings or protocol labels, including “Metode dan hasil lengkap”; the destination pages and protocols were not supplied.
- Whether the deployed page uses the separately translated accessibility labels and whether its jump-to-letter index is rebuilt for the Indonesian headings.

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The changed segments blur several distinctions the glossary is meant to preserve: an allocated share of fees versus a coin’s own value, a locking rule versus a key, and moving a coin versus making a payment. Some limitations and comparison thresholds also need correction, and three inline formulas need to be restored verbatim.

- **F85** (major, segment 193): “Porsi yang dimuat” does not say what the denominator is. The heading also says “koin” without identifying them as bitcoin coins.  
  Proposed fix: Replace the heading text before the link with “Rasio porsi biaya terhadap porsi dari seluruh bitcoin, menurut ukuran koin”.
- **F86** (major, segment 194): “Porsi yang dimuat” leaves the denominator unclear in the accessible link label.  
  Proposed fix: Tautan ke Rasio porsi biaya terhadap porsi dari seluruh bitcoin, menurut ukuran koin
- **F87** (critical, segment 196): “Kelompok koin memegang” casts coins as holders, while “1 dari setiap 100 biaya” can be read as one fee event out of 100 rather than a share of the total fee amount.  
  Proposed fix: Jika suatu kelompok koin memuat 1 dari setiap 100 bitcoin, Anda mungkin memperkirakan bahwa 1 dari setiap 100 bagian total biaya juga akan dialokasikan ke kelompok itu. Angka ini menunjukkan berapa kali lipat porsi biaya yang benar-benar dialokasikan dibandingkan dengan perkiraan itu: 100 berarti porsi biaya tersebut 100 kali lipat dari perkiraan.
- **F88** (critical, segment 198): “Seluruh bitcoin yang dimuat” and “nilai yang dimuat” obscure what is counted in the denominator and what is measured at each block end: bitcoin value in coins that remain unspent.  
  Proposed fix: Untuk setiap tahun kalender: porsi biaya transaksi tahun itu yang dialokasikan ke koin bernilai di bawah 0,01 bitcoin, dibagi dengan porsi koin tersebut dari total nilai bitcoin dalam koin yang belum dibelanjakan. Biaya setiap transaksi dialokasikan ke koin yang dibelanjakan dalam transaksi itu, sebanding dengan nilai masing-masing koin. Nilai bitcoin dalam koin yang belum dibelanjakan dihitung pada akhir setiap blok dan dirata-ratakan sepanjang tahun.
- **F89** (major, segment 200): “0,01 BTC” changes both literals inside protected inline code. The prose number convention does not apply inside this formula.  
  Proposed fix: <code class="f">R = (fees assigned to coins under 0.01 BTC ÷ all fees) ÷ (time-weighted value held in coins under 0.01 BTC ÷ all value held)</code>
- **F90** (critical, segment 202): “Pembelanjaan” suggests purchases, and “sisi yang dimuat menghitung koin yang diam” suggests a count of inactive coins rather than the bitcoin value in unspent coins. This obscures why the ratio is not a bill per person.  
  Proposed fix: Koin bukan pemilik, dan biaya melekat pada transaksi. Sisi biaya menghitung pemindahan koin, sedangkan sisi nilai menghitung bitcoin dalam koin yang belum dibelanjakan. Jadi, rasio ini bukan tagihan biaya per orang.
- **F91** (critical, segment 204): “Koin kecil menanggung biaya jauh lebih banyak daripada nilainya” reads as a claim that fees borne by small coins exceed their value. The study compares two shares, not fees with face value. The internal citation also omits the exact English title.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [Di Bitcoin, porsi biaya yang dialokasikan ke koin kecil jauh melebihi porsi koin tersebut dari seluruh bitcoin]</a>
- **F92** (major, segment 312): “Porsi multisig yang terungkap” can mean the fraction of all multisig cases that were revealed. The measure instead classifies coins by what their revealed locking rules show. The heading also omits “bitcoin” alongside “koin”.  
  Proposed fix: Replace the heading text before the link with “Porsi koin bitcoin dengan aturan penguncian yang terungkap sebagai multisig, menurut ukuran koin”.
- **F93** (major, segment 313): “Porsi multisig yang terungkap” gives the accessible link label the same misleading denominator as the heading.  
  Proposed fix: Tautan ke Porsi koin bitcoin dengan aturan penguncian yang terungkap sebagai multisig, menurut ukuran koin
- **F94** (major, segment 314): “Pengeluaran” labels this as an expenditure category, although the measure concerns movements of coins, not necessarily payments.  
  Proposed fix: Replace “Pengeluaran” with “Pemindahan koin”.
- **F95** (major, segment 315): “Kuncinya menyebut beberapa kunci” and “Kunci adalah aturan” use “kunci” for both the locking rule and the keys named by that rule.  
  Proposed fix: Dari koin dalam satu kelompok ukuran yang dibelanjakan sebagai satu-satunya input dalam transaksi, yang dihitung adalah porsi koin yang aturan pengunciannya mencantumkan beberapa kunci. Aturan penguncian menetapkan syarat yang harus dipenuhi agar koin dapat dibelanjakan.
- **F96** (critical, segment 317): “Pembelanjaan satu koin yang kuncinya ... digolongkan sebagai multisig” makes a key, rather than the revealed locking rule, the object of classification. “Pengklasifikasi beku” can also sound like a stalled classifier rather than one kept fixed.  
  Proposed fix: Untuk setiap periode dan rentang ukuran: dari semua koin yang dibelanjakan sebagai satu-satunya input dalam transaksi, dihitung porsi koin yang aturan pengunciannya, setelah terungkap, digolongkan sebagai multisig (2-dari-2, 2-dari-3, atau pola m-dari-n lain) oleh pengklasifikasi studi yang telah dibekukan. Rentang berdasarkan nilai koin dalam bitcoin: di bawah 0,01, 0,01 hingga 0,1, 0,1 hingga 1, 1 hingga 10, 10 hingga 100, dan 100 atau lebih. Setiap pemindahan tersebut dihitung satu kali.
- **F97** (critical, segment 321): “Kunci yang tertulis” loses the distinction between the written locking rule and the keys actually used to sign. “Pembelanjaan multisig” suggests purchases, and “koin bukan kepemilikan” makes the limitation sound like a statement about legal ownership rather than the distinction between a coin and a holding.  
  Proposed fix: Replace the first sentence with “Ukuran ini membaca aturan penguncian yang tertulis, bukan menghitung berapa kunci yang digunakan untuk menandatangani transaksi.” Replace “pembelanjaan multisig” with “pemindahan koin dengan multisig” and the last sentence with “Satu koin tidak sama dengan saldo bitcoin yang dimiliki, dan hanya koin yang sudah dibelanjakan yang terlihat.”
- **F98** (major, segment 323): “Kunci dengan lebih banyak kunci” conflates the locking rule with the keys it names. The internal citation also omits the exact English title.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [Apakah koin bitcoin yang lebih besar memiliki aturan penguncian yang mencantumkan lebih banyak kunci?]</a>
- **F99** (major, segment 326): “Proporsi yang lolos” introduces an unexplained pass/fail test into the heading. The adjustment subtracts the share expected to be near a round value by chance.  
  Proposed fix: Replace the heading text before the link with “Nilai bulat dalam suatu mata uang (setelah dikurangi porsi yang diperkirakan muncul karena kebetulan)”.
- **F100** (major, segment 327): “Proporsi yang lolos” makes the accessible link label depend on an unspecified test.  
  Proposed fix: Tautan ke Nilai bulat dalam suatu mata uang (setelah dikurangi porsi yang diperkirakan muncul karena kebetulan)
- **F101** (critical, segment 335): “Angka yang menyerupai dolar” does not identify what is excluded: coins whose dollar values are near round figures. “Taksiran kebetulan” also makes it unclear how the estimate corrects for the part of the value window removed.  
  Proposed fix: Yang dihitung adalah koin, bukan pembayaran. Hasilnya adalah selisih bersih di atas jumlah yang diperkirakan muncul secara kebetulan, bukan jumlah koin tertentu yang kami identifikasi. Menyisihkan koin yang nilainya mendekati angka bulat dalam dolar AS menghilangkan sebagian rentang nilai di sekitar angka bulat untuk tiap mata uang; taksiran jumlah yang muncul secara kebetulan memperhitungkan bagian rentang yang dihilangkan itu.
- **F102** (major, segment 393): “Bagian koin” can mean part of a coin rather than a proportion of coins. The heading also does not identify the coins as bitcoin coins.  
  Proposed fix: Replace the heading text before the link with “Proporsi koin bitcoin yang biaya penambahannya ke transaksi melebihi nilainya”.
- **F103** (major, segment 394): “Bagian koin” leaves the accessible link label open to a part-of-a-coin reading rather than a proportion-of-coins reading.  
  Proposed fix: Tautan ke Proporsi koin bitcoin yang biaya penambahannya ke transaksi melebihi nilainya
- **F104** (critical, segment 396): “Setiap koin dihargai” suggests revaluing the coins, rather than estimating their input cost at a fixed fee rate. “Bagian yang baru melewati batas” does not identify which side of the threshold newly qualifies and can suggest that coin value rises above the fee.  
  Proposed fix: Untuk setiap jenis tanda tangan dan tarif biaya: proporsi koin yang nilainya tidak melebihi biaya penambahan satu input jenis itu ke transaksi (tarif biaya dikalikan ukuran virtual input). Proporsi itu dihitung dari kumpulan output yang belum dibelanjakan pada satu blok, dengan biaya untuk setiap koin dihitung menggunakan satu tarif biaya tetap. Dihitung pula porsi dari seluruh bitcoin yang termuat dalam koin-koin itu, serta proporsi koin yang baru memenuhi syarat nilai tidak melebihi biaya, dibandingkan dengan skenario ketika biaya untuk setiap koin dihitung seolah-olah koin itu berjenis Taproot atau berdasarkan jenisnya sendiri saat ini.
- **F105** (critical, segment 398): “Dihargai” again presents the calculation as coin valuation rather than input-cost estimation, and “baru melewati batas” leaves the direction of the threshold unclear.  
  Proposed fix: Untuk setiap jenis tanda tangan dan tarif biaya: proporsi koin yang nilainya tidak melebihi biaya penambahan satu input jenis itu ke transaksi (tarif biaya dikalikan ukuran virtual input). Proporsi itu dihitung dari kumpulan output yang belum dibelanjakan pada satu blok, dengan biaya untuk setiap koin dihitung menggunakan satu tarif biaya tetap. Dihitung pula porsi dari seluruh bitcoin yang termuat dalam koin-koin itu, serta proporsi koin yang baru memenuhi syarat nilai tidak melebihi biaya, dibandingkan dengan skenario ketika biaya untuk setiap koin dihitung seolah-olah koin itu berjenis Taproot atau berdasarkan jenisnya sendiri saat ini.
- **F106** (major, segment 400): “Bagian(skema, tarif biaya)” and the rest of the translated formula replace protected inline code, including its identifiers and count notation.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F107** (critical, segment 402): “Satu harga biaya tetap” suggests a flat fee rather than one fixed fee rate. “Tata letak pembelanjaan” obscures that the assumed layout is the structure of the spending transaction.  
  Proposed fix: Biaya marginal untuk menambahkan satu input, bukan biaya membelanjakan satu koin sebagai satu-satunya input dalam transaksi; satu tarif biaya tetap; ukuran tanda tangan berdasarkan draf dan susunan transaksi yang diasumsikan; koin bukan pemilik.
- **F108** (critical, segment 404): “Akan lebih mahal” without an explicit condition reads as a future cost question rather than the hypothetical comparison in “would”. The internal citation also omits the exact English title.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [Jika tanda tangan baru digunakan di Bitcoin, apakah biayanya akan melebihi nilai koin yang sangat kecil?]</a>
- **F109** (major, segment 410): “Angka jumlah bulat utama kami” can be read as the authors’ main rounded figures. It refers to their main calculations about amounts with round values.  
  Proposed fix: Replace the second sentence with “Perhitungan utama kami atas jumlah bernilai bulat menggunakan transaksi seperti ini.”
- **F110** (major, segment 421): “Pengeluaran” labels the measure as expenditure, but it counts movements of coins, not necessarily payments.  
  Proposed fix: Replace “Pengeluaran” with “Pemindahan koin”.
- **F111** (major, segment 422): “Usia di kedua sisinya” is an opaque literal rendering that leaves the comparison ages unclear. The estimate comes from spending counts at ages immediately before and after the six-to-seven-block interval.  
  Proposed fix: Dalam poin persentase, seberapa besar kelebihan jumlah koin yang dibelanjakan enam atau tujuh blok setelah dibuat dibandingkan dengan perkiraan berdasarkan jumlah koin yang dibelanjakan tepat sebelum dan sesudah rentang usia tersebut?
- **F112** (major, segment 424): “Kelebihan pembelanjaan” can be read as extra expenditure rather than an excess count of coin movements. “Usia yang ... mengalami penumpukan” also makes the ages themselves sound like what builds up.  
  Proposed fix: Untuk setiap tahun atau bulan: kelebihan jumlah pemindahan koin pada usia enam dan tujuh blok dibandingkan dengan jumlah yang diperkirakan berdasarkan pemindahan pada usia lima dan delapan blok, dikurangi kelebihan yang dihitung dengan cara yang sama pada usia plasebo 4, 9, 10, dan 11 blok. Usia plasebo adalah usia ketika pemindahan koin tidak diperkirakan terkonsentrasi.
- **F113** (critical, segment 428): “Pembelanjaan” suggests purchases, and “pembelanja otomatis berukuran besar” makes the alternative explanation sound like an automated spender of large physical size. The limitation is that one source moving many coins automatically can create the pattern.  
  Proposed fix: Yang dihitung adalah pemindahan koin, bukan keputusan. Hasilnya bergantung pada acuan pembanding: dengan acuan kedua, hasilnya 3 hingga 4 poin persentase lebih rendah pada 2022 hingga 2025. Satu sistem otomatis yang memindahkan banyak koin dapat membuat pemindahan terkonsentrasi pada usia tertentu, dan nilai koin bukan nilai pembayaran.
- **F114** (major, segment 430): The link gives only “Setelah satu jam, apakah bitcoin lebih sering dibelanjakan daripada biasanya?” and omits the exact English title required for an internal citation.  
  Proposed fix: <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual? [Setelah satu jam, apakah bitcoin lebih sering dibelanjakan daripada biasanya?]</a>
- **F115** (major, segment 452): “3.000”, “10.000” and “30.000” localize the separators inside an otherwise English inline formula. Its cutoff notation must be preserved verbatim.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F116** (major, segment 527): “Di ujung yang murah, di tengah, atau di ujung yang mahal” is a literal rendering that can suggest positions within the block. The comparison is between low, middle and high prices for block space.  
  Proposed fix: Dalam periode dua minggu, berapa biaya yang lazim untuk ruang blok Bitcoin pada tingkat harga rendah, menengah, atau tinggi?
- **F117** (major, segment 533): “Batas yang dihitung atas ruang blok” can read as a limit on block capacity. The cutoffs are fee rates determined by weighting transactions according to the space they occupy.  
  Proposed fix: Yang ditampilkan adalah tarif yang ditawarkan untuk ruang blok, bukan total biaya yang dibayar oleh pengguna mana pun. Batas tarif rendah dan tinggi ditentukan dengan memperhitungkan ruang blok yang ditempati setiap transaksi, sehingga transaksi besar mendapat bobot lebih besar daripada transaksi kecil.

## Minimal-diff review, 2026-12-28

Segments [8, 25, 26, 27, 28, 30, 43, 155, 193, 194, 196, 198, 202, 204, 261, 262, 266, 275, 312, 313, 314, 317, 321, 323, 335, 393, 394, 396, 398, 402, 404, 421, 422, 428, 430, 435, 459, 471, 472, 473, 485, 486, 487, 499, 500, 504, 506, 529, 533, 541] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. Several entries change what a measure counts, what it compares, or what the evidence rules out. The spending labels also need to distinguish movements of bitcoin coins from purchases.

- **F118** (major, segment 8): The filter label “Pembelanjaan” reads as spending on purchases. This category also covers coins moved without a payment.  
  Proposed fix: Replace the button text “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F119** (major, segment 25): “Laju pembelanjaan terstandar usia” sounds like an expenditure rate and does not clearly say what is kept constant.  
  Proposed fix: Replace the heading text with “Laju pemindahan koin bitcoin dengan komposisi usia tetap”.
- **F120** (major, segment 26): “Laju pembelanjaan terstandar usia” gives the accessible link the same misleading expenditure label as the heading.  
  Proposed fix: Tautan ke Laju pemindahan koin bitcoin dengan komposisi usia tetap
- **F121** (major, segment 27): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F122** (major, segment 28): “Membandingkan pembelanjaan antartahun” and “pembelanjaan yang lebih sedikit” suggest a comparison of expenditures, not of coin movements.  
  Proposed fix: Cara untuk membandingkan laju pemindahan koin antartahun secara adil. Proporsi koin berusia lebih lama dan lebih singkat dibuat tetap, agar bertambahnya koin berusia lebih lama tidak memberi kesan bahwa laju pemindahan menurun.
- **F123** (major, segment 30): “Pita usia”, “Hanya-penuaan”, and “Campuran-tetap adalah laju yang sebenarnya” obscure the two calculations: one fixes the rates within age groups, while the other fixes the proportions of those groups.  
  Proposed fix: Kami mengelompokkan koin menurut rentang usia dan menggunakan 2013–16 sebagai acuan. Ukuran yang hanya mencerminkan perubahan komposisi usia menunjukkan laju pemindahan yang akan terlihat jika laju di setiap rentang tetap sama seperti pada 2013–16, sementara komposisi usia berubah. Ukuran dengan komposisi usia tetap menggunakan laju yang teramati di setiap rentang dan komposisi usia 2013–16. Sisanya adalah residu.
- **F124** (major, segment 43): In “usia koin yang pertama dipakai studi pembelanjaan kami”, the relative clause can attach to the coins rather than to the shortcut. The shortcut was what the study first used and then replaced.  
  Proposed fix: Studi kami tentang pemindahan koin mula-mula memakai jalan pintas ini untuk menentukan usia koin, lalu kami mengganti cara tersebut.
- **F125** (major, segment 155): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F126** (critical, segment 193): “Porsi yang dimuat” does not identify the denominator: the size group's share of all bitcoin held.  
  Proposed fix: Replace the heading text with “Rasio porsi biaya terhadap porsi dari seluruh bitcoin, menurut ukuran koin bitcoin”.
- **F127** (major, segment 194): The accessible label “Rasio porsi biaya terhadap porsi dari seluruh bitcoin, menurut ukuran koin” identifies the denominator but does not match the visible heading.  
  Proposed fix: Tautan ke Rasio porsi biaya terhadap porsi dari seluruh bitcoin, menurut ukuran koin bitcoin
- **F128** (major, segment 202): “Sisi biaya menghitung pemindahan koin” sounds as if the numerator counts movements. It accounts for fees associated with coins when spent.  
  Proposed fix: Replace “Sisi biaya menghitung pemindahan koin, sedangkan sisi nilai menghitung bitcoin dalam koin yang belum dibelanjakan” with “Sisi biaya memperhitungkan biaya yang dialokasikan saat koin dibelanjakan, sedangkan sisi nilai memperhitungkan bitcoin dalam koin yang belum dibelanjakan”.
- **F129** (major, segment 261): “Nihil (null) dengan laju yang dicocokkan” suggests null results and a speed or pace. These are placebo comparisons constructed from exchange rates.  
  Proposed fix: Replace the heading text with “Pembanding dengan kurs yang dipadankan (mata uang plasebo)”.
- **F130** (major, segment 262): “Nihil (null) dengan laju yang dicocokkan” carries the same misleading result and rate labels into the accessible link.  
  Proposed fix: Tautan ke Pembanding dengan kurs yang dipadankan (mata uang plasebo)
- **F131** (critical, segment 266): “Laju mata uang” does not mean the currency's exchange rate here, and “16 nihil (null)” names the 16 comparators as if they were null outcomes. “Kelebihan jumlah bulat” can also be read as a statement about the size of the amounts rather than how often round amounts occur.  
  Proposed fix: Dari protokol: &quot;16 pembanding dengan kurs yang dipadankan untuk mata uang itu (kurs mata uang itu sendiri × konstanta tetap yang dipilih agar tidak ada angka bulat yang terpetakan ke nilai yang mendekati angka bulat lain)&quot;. Kelebihan kemunculan nominal bulat dalam suatu mata uang dibandingkan dengan ukuran yang sama untuk masing-masing dari 16 pembandingnya.
- **F132** (major, segment 275): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F133** (critical, segment 312): “Porsi multisig yang terungkap” reads as the fraction of multisig that was revealed. The measure is the share of spends whose revealed lock is classified as multisig.  
  Proposed fix: Replace the heading text with “Porsi pemindahan koin bitcoin yang mengungkap aturan penguncian multisig, menurut ukuran koin”.
- **F134** (critical, segment 313): “Porsi koin bitcoin dengan aturan penguncian yang terungkap sebagai multisig” can be read as a share of all coins in the size group, rather than a share of spends.  
  Proposed fix: Tautan ke Porsi pemindahan koin bitcoin yang mengungkap aturan penguncian multisig, menurut ukuran koin
- **F135** (major, segment 314): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F136** (critical, segment 317): “Sebagai satu-satunya input dalam transaksi” makes the sample restriction explicitly transaction-wide. The English says “single-coin spends”; the excerpt does not establish that this excludes every input from a transaction with multiple inputs.  
  Proposed fix: Replace the first sentence with “Untuk setiap periode dan rentang ukuran: porsi pemindahan satu koin yang aturan pengunciannya, setelah terungkap, digolongkan sebagai multisig (2-dari-2, 2-dari-3, atau pola m-dari-n lain) oleh pengklasifikasi studi yang telah dibekukan.”
- **F137** (major, segment 393): “Bagian koin yang lebih mahal ditambahkan” can mean part of a coin and does not tell a reader seeing the heading alone that the comparison is with the cost of adding a coin to a Bitcoin transaction.  
  Proposed fix: Replace the heading text with “Porsi koin bitcoin yang biaya penambahannya ke transaksi melebihi nilainya”.
- **F138** (critical, segment 398): “Setiap koin dihargai pada satu tarif biaya tetap” and “dihargai sebagai Taproot” suggest that the method prices the coin itself. It calculates the fee for adding the coin as an input and compares that fee with the coin's value.  
  Proposed fix: Untuk setiap jenis tanda tangan dan tarif biaya: porsi koin yang nilainya tidak melebihi biaya penambahan satu input jenis itu ke transaksi (tarif biaya dikalikan ukuran virtual input). Porsi itu dihitung dari kumpulan output yang belum dibelanjakan pada satu blok, dengan biaya untuk setiap koin dihitung menggunakan satu tarif biaya tetap. Dihitung pula porsi dari seluruh bitcoin yang termuat dalam koin-koin itu, serta porsi koin yang baru memenuhi syarat nilai tidak melebihi biaya, dibandingkan dengan skenario ketika biaya untuk setiap koin dihitung seolah-olah koin itu berjenis Taproot atau berdasarkan jenisnya sendiri saat ini.
- **F139** (major, segment 421): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F140** (critical, segment 422): “Tepat sebelum dan sesudah” restricts the comparison to ages immediately adjacent to the six-to-seven-block range. The English says only that the estimate uses ages on either side.  
  Proposed fix: Replace “tepat sebelum dan sesudah rentang usia tersebut” with “pada usia-usia di kedua sisi rentang tersebut”.
- **F141** (critical, segment 428): “Dengan acuan kedua, hasilnya 3 hingga 4 poin persentase lebih rendah” assigns the difference to the result obtained using the second baseline. The English assigns it to the second baseline.  
  Proposed fix: Hasilnya bergantung pada acuan pembanding: acuan kedua berada 3 hingga 4 poin persentase lebih rendah pada 2022 hingga 2025.
- **F142** (major, segment 435): The label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Pemindahan koin bitcoin · Didefinisikan dalam teks studi
- **F143** (major, segment 471): “Laju pembelanjaan berdasarkan jumlah koin” can be read as a purchasing measure. The heading also leaves “koin” unanchored to Bitcoin when read by itself.  
  Proposed fix: Replace the heading text with “Laju pemindahan berdasarkan hitungan koin bitcoin yang sudah ada”.
- **F144** (major, segment 472): “Laju pembelanjaan berdasarkan jumlah koin” repeats the misleading purchasing label in the accessible link and does not identify Bitcoin.  
  Proposed fix: Tautan ke Laju pemindahan berdasarkan hitungan koin bitcoin yang sudah ada
- **F145** (major, segment 473): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F146** (major, segment 485): “Laju pembelanjaan menurut nilai” can be read as a purchasing measure. The heading also leaves “koin” unanchored to Bitcoin when read by itself.  
  Proposed fix: Replace the heading text with “Laju pemindahan berdasarkan nilai koin bitcoin yang sudah ada”.
- **F147** (major, segment 486): “Laju pembelanjaan menurut nilai” repeats the misleading purchasing label in the accessible link and does not identify Bitcoin.  
  Proposed fix: Tautan ke Laju pemindahan berdasarkan nilai koin bitcoin yang sudah ada
- **F148** (major, segment 487): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.
- **F149** (critical, segment 499): “Dikesampingkan” can mean set aside or disregarded. “Ruled out” is an evidentiary outcome, distinct from leaving the question unresolved.  
  Proposed fix: Replace the heading text with “Didukung, belum terjawab, dan disingkirkan oleh data”.
- **F150** (critical, segment 500): “Dikesampingkan” repeats the weaker, potentially discretionary result label in the accessible link.  
  Proposed fix: Tautan ke Didukung, belum terjawab, dan disingkirkan oleh data
- **F151** (critical, segment 504): “Data tidak memberikan jawaban yang pasti” can suggest that the data nevertheless gave a tentative answer; the English says they could not settle it. “Dikesampingkan” also weakens the separate outcome of ruling out an effect large enough to matter.  
  Proposed fix: Didukung: hasilnya memenuhi aturan yang kami tuliskan sebelum pengujian dijalankan. Belum terjawab: rentangnya terlalu lebar atau melintasi ambang, sehingga data tidak dapat menjawab pertanyaan itu. Disingkirkan oleh data: seluruh rentang tetap di bawah efek terkecil yang berarti.
- **F152** (critical, segment 506): “Tidak dapat memastikannya” can mean that the authors had an answer but could not confirm it with certainty. “We could not tell” says they could not determine the answer.  
  Proposed fix: Belum terjawab tidak sama dengan tidak ada efek. Artinya, kami tidak dapat menentukan jawabannya dari data yang ada.
- **F153** (major, segment 541): The category label “Pembelanjaan” suggests purchases rather than coin movements and should match the topic filter.  
  Proposed fix: Replace “Pembelanjaan” with “Pemindahan koin bitcoin”.

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 335] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The revised entries need to distinguish the two measures, make the pair-selection and percentage thresholds unambiguous, and preserve the inline formula.

- **F154** (critical, segment 180): “Mempertahankan nilai dolar AS dan jumlah bitcoin” reads as if the same repeated amounts stayed stable in both units. The heading names two separate proportions, each measured against its own chance level.  
  Proposed fix: Replace the heading text before the link with: “Jumlah bitcoin yang berulang saat harga bergejolak: selisih dari tingkat kebetulan untuk proporsi pasangan dengan nilai dolar AS yang stabil dan, secara terpisah, untuk proporsi pasangan dengan jumlah bitcoin yang stabil”.
- **F155** (critical, segment 181): The link label repeats “mempertahankan nilai dolar AS dan jumlah bitcoin”, making the two measures sound like one joint condition.  
  Proposed fix: Tautan ke Jumlah bitcoin yang berulang saat harga bergejolak: selisih dari tingkat kebetulan untuk proporsi pasangan dengan nilai dolar AS yang stabil dan, secara terpisah, untuk proporsi pasangan dengan jumlah bitcoin yang stabil
- **F156** (critical, segment 183): “4 sampai 500 output yang dihitung di atas 1.000 sats” does not clearly attach the sats threshold to each output’s amount. “Pasangan output berurutan yang dihitung dengan harga” can also read as pairs calculated using the price, rather than pairs formed from successive counted outputs and then selected by the price change between them.  
  Proposed fix: Untuk rangkaian output berulang ke script penerima yang sama (4 sampai 500 output yang dihitung, masing-masing dengan jumlah lebih dari 1.000 sats; output tersebut berjarak sedikitnya tujuh hari menurut aturan bergulir dan jumlah dalam sats hampir tidak berubah ketika harga tenang: median perubahan logaritmik absolut paling banyak 0,02 pada sedikitnya dua pasangan dengan perubahan harga di bawah 5%), pasangkan setiap output yang dihitung dengan output berikutnya yang juga dihitung. Pilih pasangan yang dari output pertama ke output kedua harga penutupan harian BTC/USD-nya naik 20% atau lebih atau turun 16,67% atau lebih (|Δlog p| ≥ log 1,2).
- **F157** (critical, segment 185): The opening repeats “output yang dihitung di atas 1.000 sats” and “pasangan output berurutan yang dihitung dengan harga”, obscuring what the sats threshold applies to and which outputs are paired before the price filter is applied.  
  Proposed fix: Replace the opening through “(‖Δlog p‖ ≥ log 1,2)” with the corrected opening in segment 183, retaining the single absolute-value bars in the expression.
- **F158** (critical, segment 185): “Tetap dalam rentang 0,5%” and “tetap dalam rentang 2%” do not clearly say that these are maximum changes between the two outputs, not ranges for the amounts or values themselves.  
  Proposed fix: Sisi bitcoin: proporsi pasangan tersebut yang besarnya perubahan jumlah dalam sats paling banyak 0,5%. Sisi dolar: dari pasangan yang tersisa, proporsi yang besarnya perubahan nilai dalam USD paling banyak 2%.
- **F159** (critical, segment 185): “Semua perubahan sebesar ini” can imply identical price changes rather than one bucket for all changes meeting the threshold. “Inilah tingkat kebetulan” can point to that bucket instead of the average across permutations, and “pasangan perubahan” does not identify the output pairs to which the percentage-point differences refer.  
  Proposed fix: Kurangi setiap proporsi teramati dengan rata-rata proporsi yang sama dari 100 permutasi, yaitu tingkat kebetulan untuk proporsi tersebut. Dalam tiap permutasi, acak perubahan harga antarpasangan dalam strata yang sama menurut tahun kalender, usia rangkaian, jeda waktu antar-output, dan kategori besarnya perubahan harga (semua perubahan harga yang memenuhi ambang tadi masuk dalam satu kategori). Nyatakan selisihnya dalam poin persentase untuk pasangan output yang memenuhi ambang perubahan harga tersebut.
- **F160** (major, segment 187): The protected inline formula was altered: “porsi”, “rerata_perm”, “harga” and the localized decimal separators replace text and notation that must remain unchanged inside the code element.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F161** (critical, segment 189): “Jumlah yang tidak diubah oleh apa pun” reads as a claim that nothing acted on the amounts. The limitation is observational: the bitcoin side includes amounts that did not change.  
  Proposed fix: Replace the final clause with: “dan sisi bitcoin mencakup jumlah dalam bitcoin yang tidak berubah”.
- **F162** (major, segment 191): In the standalone linked title, “apakah nilai dolar AS-nya cocok?” can ask whether a dollar value is suitable, rather than whether the two receipts have the same dollar value.  
  Proposed fix: Keep the linked English title and replace the bracketed translation with “[Satu alamat menerima bitcoin dua kali: apakah nilai keduanya dalam dolar AS sama?]”.
- **F163** (major, segment 335): “Pembelanjaan multisig” can read as purchases made with multisig. The English refers to coins being spent in the technical sense, not necessarily used to make a payment.  
  Proposed fix: Replace the clause before the comma with: “Taproot dapat menyembunyikan penggunaan multisig saat koin dibelanjakan”.
