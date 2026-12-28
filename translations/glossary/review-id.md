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
