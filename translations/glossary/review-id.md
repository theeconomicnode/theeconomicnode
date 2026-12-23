# Translation review: /id/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8e6f7800c404e8867163d74dc5b8342a4ea0a27a7b0292add066da075eb9d62c`; 38434 tokens in, 13161 out; about $0.21.

## Verdict

Only after the fixes below. The translation changes some quoted findings and result labels, blurs the distinction between on-chain spending and expenditure, and alters three formulas inside inline code.

## Findings

- **F1** (major, segment 2): In the standalone description, “metrik Bitcoin dan kata-kata kunci kami” sounds like technical performance metrics and search keywords, rather than the study measures and terms the glossary explains.  
  Proposed fix: Penjelasan sederhana tentang ukuran yang kami gunakan dalam studi Bitcoin dan istilah penting dalam studi tersebut, beserta cara tepat kami menghitung setiap ukuran, keterbatasannya, dan cara mengutip masing-masing entri.
- **F2** (major, segment 8): The filter “Pengeluaran” suggests monetary outlays. This category covers coins being moved on the network, not necessarily payments.  
  Proposed fix: Replace the visible button text “Pengeluaran” with “Pembelanjaan bitcoin”; leave the markup unchanged.
- **F3** (major, segment 17): “Mengambil sampel ulang dari rentang-rentang waktu” can mean resampling observations from within those periods. The English makes the stretches of history themselves the units resampled.  
  Proposed fix: Dalam studi kami, interval ini adalah rentang nilai yang sejalan dengan data, yang diperoleh dengan mengambil ulang segmen-segmen data historis sebagai sampel. Ini bukan peluang 95% bahwa nilai sebenarnya berada dalam rentang tersebut.
- **F4** (major, segment 25): “Laju pengeluaran” suggests a rate of expenditures, not the on-chain use of coins.  
  Proposed fix: Replace the visible heading with “Laju pembelanjaan yang distandardisasi menurut usia”.
- **F5** (major, segment 26): “Laju pengeluaran” gives the accessible label the same expenditure meaning and must match the corrected heading.  
  Proposed fix: Tautan ke Laju pembelanjaan yang distandardisasi menurut usia
- **F6** (major, segment 27): “Pengeluaran” mislabels the on-chain spending category as expenditure.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin”.
- **F7** (major, segment 28): “Pengeluaran” suggests expenditures rather than moves on Bitcoin's network, and the first use of “koin” does not explain what one coin is.  
  Proposed fix: Cara yang adil untuk membandingkan pembelanjaan antartahun. Di sini, dibelanjakan berarti dipindahkan di jaringan Bitcoin, tidak harus untuk membayar. Proporsi koin (bagian bitcoin yang terpisah) berusia lebih lama dan lebih singkat dijaga tetap sama agar lebih banyak koin berusia lama tidak membuat laju pembelanjaan tampak lebih rendah.
- **F8** (major, segment 30): “Pita usia” obscures that coins are grouped by age, “Hanya-penuaan” does not identify the changing age composition, and “Campuran-tetap” names the same calculation that is called “bauran tetap” elsewhere. “Pengeluaran” again suggests monetary outlays.  
  Proposed fix: Kami membagi koin ke dalam kelompok usia dan menggunakan 2013–16 sebagai periode dasar. Perubahan komposisi usia saja adalah pembelanjaan yang akan kami amati jika laju pembelanjaan tiap kelompok tetap pada tingkat 2013–16 sementara komposisi usianya berubah. Bauran tetap menggunakan laju yang benar-benar diamati dengan komposisi usia 2013–16. Sisanya adalah residu.
- **F9** (major, segment 34): “Pita usia” does not clearly refer to the groups into which the coins were sorted.  
  Proposed fix: Hasilnya bergantung pada periode dasar dan pembagian kelompok usia. Residu bukan ukuran langsung perilaku.
- **F10** (critical, segment 36): “Lebih sering atau lebih jarang” limits the cited question to frequency. The English leaves the comparison open to both measures, by coin count and by bitcoin value.  
  Proposed fix: Replace the bracketed title with “[Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]”.
- **F11** (major, segment 40): “Proksi awal bin” leaves “bin” unexplained and does not tell the reader what the start of the group is used to estimate.  
  Proposed fix: Replace the visible heading with “Perkiraan waktu berdasarkan awal kelompok blok”.
- **F12** (major, segment 41): The accessible label repeats the unexplained “Proksi awal bin”.  
  Proposed fix: Tautan ke Perkiraan waktu berdasarkan awal kelompok blok
- **F13** (major, segment 43): “Menentukan usia koin” describes determining a coin's age; the shortcut assigned an estimated creation time. “Studi pengeluaran” also suggests a study of expenditures.  
  Proposed fix: Cara praktis untuk memperkirakan waktu pembuatan koin yang mula-mula kami gunakan dalam studi pembelanjaan bitcoin, lalu kami ganti.
- **F14** (major, segment 45): “Memberi tanggal setiap output pada awal bin” can say when the dating was done, rather than which time was assigned to each output. “Bin” also remains unexplained.  
  Proposed fix: Pemindaian pertama &quot;menggunakan waktu awal kelompok 1.000 blok sebagai waktu pembuatan setiap output dalam kelompok itu (jika suatu kelompok mencakup awal kuartal, output yang dibuat tepat setelah awal kuartal itu masuk ke stok awal kuartal tersebut)&quot;. Sebagai gantinya, versi yang diterbitkan membagi setiap kelompok blok tepat pada awal setiap kuartal.
- **F15** (critical, segment 49): “Lebih sering atau lebih jarang” narrows the cited question to frequency and excludes the comparison by bitcoin value.  
  Proposed fix: Replace the bracketed title with “[Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]”.
- **F16** (major, segment 90): “Dihargai dalam bitcoin” can mean valued or quoted in bitcoin, rather than having a price set in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F17** (critical, segment 102): “Selama tahun-tahun itu” drops the explicit 2014–25 period from the Indonesian title. “Belakangan berkurang” can mean large coins' spending rate itself fell, rather than that the gap narrowed.  
  Proposed fix: Replace the bracketed title with “[Pada 2014–25, koin yang berisi lebih banyak bitcoin lebih sering dibelanjakan, tetapi belakangan selisihnya mengecil]”.
- **F18** (major, segment 108): “Jawabannya jatuh pada tahun yang sama” can be read as saying the answer was obtained in the same year. The recalculation identified the same year as the original calculation.  
  Proposed fix: C1 berarti hasil penghitungan ulang menunjuk ke tahun yang sama seperti hasil sebelumnya.
- **F19** (major, segment 112): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F20** (major, segment 115): “Koin (output)” does not identify the coin as bitcoin in a heading. “Koin” alone can refer to an ordinary coin or a currency.  
  Proposed fix: Replace the visible heading with “Koin bitcoin (output)”.
- **F21** (major, segment 116): The accessible label “Koin (output)” likewise does not name bitcoin.  
  Proposed fix: Tautan ke Koin bitcoin (output)
- **F22** (major, segment 120): The first use of “sats” leaves readers without the unit needed to understand the exclusion threshold. The definition comes much later.  
  Proposed fix: Koin yang berisi kurang dari 1.000 sats tidak diikutkan dalam studi kami. Satu sat adalah seperseratus juta bitcoin.
- **F23** (critical, segment 124): “Lebih sering atau lebih jarang” narrows the cited question to frequency and excludes the comparison by bitcoin value.  
  Proposed fix: Replace the bracketed title with “[Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]”.
- **F24** (major, segment 127): “Kelas ukuran koin (dolar)” could describe ordinary coins classified by denomination. The heading must identify the coins as bitcoin.  
  Proposed fix: Replace the visible heading with “Kelas ukuran koin bitcoin (dolar)”.
- **F25** (major, segment 128): The accessible label “Kelas ukuran koin (dolar)” likewise does not identify the coins as bitcoin.  
  Proposed fix: Tautan ke Kelas ukuran koin bitcoin (dolar)
- **F26** (critical, segment 134): The translation changes numeric punctuation inside inline code: “100.000.000” and “10.000” are not the original formula literals. Localized separators belong in the surrounding prose, not the code.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F27** (major, segment 138): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F28** (major, segment 146): “Di samping hasil utama” moves the disclosure from beside the headline to beside the main result. “Dihitung pada 10.000 sats” also leaves it unclear that this is the rounding step, not simply a minimum coin size.  
  Proposed fix: Replace the quoted consequence with “&quot;Keunggulan dolar hanya berlaku jika kebulatan jumlah bitcoin dinilai dengan kelipatan 10.000 sats atau lebih; hasil dengan kelipatan 1.000 sats dicantumkan di samping judul utama. Trennya tetap berlaku.&quot;”
- **F29** (major, segment 150): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F30** (major, segment 153): “Pita ukuran” can suggest a measuring tape rather than a size category, and the heading does not identify the coins as bitcoin.  
  Proposed fix: Replace the visible heading with “Perputaran berdasarkan hitungan koin bitcoin per kelompok ukuran”.
- **F31** (major, segment 154): The accessible label repeats “pita ukuran” and leaves “koin” unqualified.  
  Proposed fix: Tautan ke Perputaran berdasarkan hitungan koin bitcoin per kelompok ukuran
- **F32** (major, segment 155): “Pengeluaran” mislabels the on-chain spending category as expenditure.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin”.
- **F33** (major, segment 156): “Yang dimiliki kelompok itu” treats the size category as a coin owner. The denominator describes the coins in the category.  
  Proposed fix: Jumlah koin dalam satu kelompok ukuran yang dibelanjakan dalam setahun, dibandingkan dengan jumlah koin dalam kelompok tersebut.
- **F34** (major, segment 158): “Koin yang digunakan habis per tahun dibagi” does not clearly say that the numerator is a count, and “yang dimiliki pita itu” makes the size category sound like a holder.  
  Proposed fix: Jumlah koin yang habis digunakan per tahun dibagi dengan rata-rata lintas tahun dari jumlah harian rata-rata koin yang belum dibelanjakan dalam kelompok ukuran tersebut.
- **F35** (critical, segment 164): “Selama tahun-tahun itu” drops 2014–25 from the Indonesian title. “Belakangan berkurang” can imply an absolute fall rather than a narrowing gap.  
  Proposed fix: Replace the bracketed title with “[Pada 2014–25, koin yang berisi lebih banyak bitcoin lebih sering dibelanjakan, tetapi belakangan selisihnya mengecil]”.
- **F36** (major, segment 198): “Fixed-mix” and “hanya-penuaan” do not connect this protocol description to the calculations defined elsewhere on the page. The latter also obscures that changing the age composition is the only change in M.  
  Proposed fix: Dari protokol: &quot;bauran tetap F (bauran dasar × hazard kuartal ini)&quot;, di samping &quot;aktual A&quot; dan &quot;perubahan komposisi usia saja M (bauran usia kuartal ini × H)&quot;, dengan &quot;hazard periode dasar H dan bauran usia dasar&quot;. Hazard adalah laju pembelanjaan dalam satu kelompok usia.
- **F37** (critical, segment 202): “Lebih sering atau lebih jarang” narrows the cited question to frequency and excludes the comparison by bitcoin value.  
  Proposed fix: Replace the bracketed title with “[Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]”.
- **F38** (critical, segment 210): “Efek terkecil yang akan berarti” presents the hypothetical importance threshold as a future fact. The protocol sets the smallest effect that would matter if observed.  
  Proposed fix: Pengujian, definisi, dan aturan lulus/gagal ditetapkan sebelum pengujian konfirmasi dijalankan, beserta besaran efek terkecil yang akan dianggap penting jika ditemukan.
- **F39** (major, segment 247): “Nol dengan laju yang dicocokkan” reads as numerical zeros matched by speed. These are placebo comparisons based on exchange rates.  
  Proposed fix: Replace the visible heading with “Pembanding dengan kurs yang dicocokkan (mata uang plasebo)”.
- **F40** (major, segment 248): The accessible label repeats “nol” and “laju” for the placebo comparisons and their exchange rates.  
  Proposed fix: Tautan ke Pembanding dengan kurs yang dicocokkan (mata uang plasebo)
- **F41** (critical, segment 252): “16 nol” makes the 16 comparisons sound like zero values. “Laju mata uang” misidentifies the exchange rate that is multiplied by the fixed constants.  
  Proposed fix: Dari protokol: &quot;16 pembanding dengan kurs yang dicocokkan (kurs mata uang itu sendiri × konstanta tetap yang dipilih agar tidak ada angka bulat yang, setelah dikalikan, mendekati angka bulat lain)&quot;. Kelebihan kemunculan jumlah bulat pada suatu mata uang dibandingkan dengan ukuran yang sama pada masing-masing dari 16 pembandingnya.
- **F42** (major, segment 256): “Lima puluh dolar” omits the written figure “$50” from the Indonesian title, even though the title uses that figure to show readers what a round dollar amount looks like.  
  Proposed fix: Replace the bracketed title with “[Apakah jumlah Bitcoin cocok dengan angka dolar yang bulat, seperti $50?]”.
- **F43** (critical, segment 270): “Selama tahun-tahun itu” drops 2014–25 from the Indonesian title. “Belakangan berkurang” can imply an absolute fall rather than a narrowing gap.  
  Proposed fix: Replace the bracketed title with “[Pada 2014–25, koin yang berisi lebih banyak bitcoin lebih sering dibelanjakan, tetapi belakangan selisihnya mengecil]”.
- **F44** (major, segment 278): “Waktu yang tertulis di dalamnya, dijumlahkan dari semua penambang” suggests literally summing timestamps. The measurements aggregate block data across miners.  
  Proposed fix: Kami melihat blok, bukan orang di baliknya. Studi kami tentang penambangan mengukur laju blok dan waktu yang tercatat pada blok dengan menggabungkan data blok dari semua penambang.
- **F45** (major, segment 295): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F46** (critical, segment 301): “Bilangan bulat kelipatan ribuan sats” does not clearly specify 1,000 sats as the divisor. The definition is the share of coins whose amounts are exact multiples of one thousand sats.  
  Proposed fix: Proporsi koin yang jumlahnya merupakan kelipatan tepat dari seribu sats. Satu sat adalah seperseratus juta bitcoin.
- **F47** (critical, segment 305): The inline formula replaces the original divisor “1,000” with “1.000”. The localized form must not replace the source literal in code.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F48** (major, segment 309): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F49** (critical, segment 315): “Jumlah genap 10.000 sats” says or suggests an even number. The criterion is exact divisibility by 10,000 sats, including odd multiples such as 50,000 sats.  
  Proposed fix: Proporsi koin yang jumlahnya merupakan kelipatan tepat dari 10.000 sats, misalnya tepat 50.000 atau 120.000 sats. Satu sat adalah seperseratus juta bitcoin.
- **F50** (critical, segment 319): The inline formula replaces the original divisor “10,000” with “10.000”. The localized form must not replace the source literal in code.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F51** (major, segment 323): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F52** (major, segment 331): “Sebuah koin dihitung jika” can make the 1% rule sound like a condition for inclusion in the total. It is the rule for counting a coin as round.  
  Proposed fix: Replace “Sebuah koin dihitung jika” with “Sebuah koin dihitung sebagai bulat jika”.
- **F53** (major, segment 337): “Dihargai dalam bitcoin” does not distinguish a price set in bitcoin from a value expressed in bitcoin.  
  Proposed fix: Replace the bracketed title with “[Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]”.
- **F54** (major, segment 363): “Pita ukuran” suggests a physical measuring strip, not a group of similarly sized coins.  
  Proposed fix: Replace the visible heading with “Kelompok ukuran”.
- **F55** (major, segment 364): The accessible label repeats “Pita ukuran” for the size category.  
  Proposed fix: Tautan ke Kelompok ukuran
- **F56** (major, segment 365): “Pengeluaran” mislabels the on-chain spending category as expenditure.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin”.
- **F57** (major, segment 368): “Termasuk dalam satu pita” and “berpindah pita” obscure that membership in a size group is fixed at creation.  
  Proposed fix: Setiap koin berukuran 1.000 sats atau lebih masuk ke satu kelompok ukuran berdasarkan ukurannya saat dibuat. Koin tidak pernah berpindah kelompok ukuran.
- **F58** (major, segment 370): “Pita ditetapkan dalam sats” obscures what is fixed: the size groups are defined in sats, so their dollar equivalents vary.  
  Proposed fix: Kelompok ukuran ditetapkan dalam sats, sehingga nilai dolarnya bergeser mengikuti harga.
- **F59** (critical, segment 372): “Selama tahun-tahun itu” drops 2014–25 from the Indonesian title. “Belakangan berkurang” can imply an absolute fall rather than a narrowing gap.  
  Proposed fix: Replace the bracketed title with “[Pada 2014–25, koin yang berisi lebih banyak bitcoin lebih sering dibelanjakan, tetapi belakangan selisihnya mengecil]”.
- **F60** (critical, segment 380): “Mengesampingkan kemungkinan adanya suatu efek” says the result rules out the existence of an effect. An interval below the threshold rules out an effect large enough to matter, not every smaller effect.  
  Proposed fix: Suatu hasil &quot;mengesampingkan&quot; efek yang cukup besar untuk dianggap penting jika seluruh intervalnya tetap di bawah ambang tersebut.
- **F61** (major, segment 387): “Laju pengeluaran” suggests expenditure, and the heading does not say that the coins being counted are bitcoin coins.  
  Proposed fix: Replace the visible heading with “Laju pembelanjaan berdasarkan hitungan koin bitcoin (koin yang sudah ada)”.
- **F62** (major, segment 388): The accessible label repeats the expenditure wording and leaves the coins unqualified.  
  Proposed fix: Tautan ke Laju pembelanjaan berdasarkan hitungan koin bitcoin (koin yang sudah ada)
- **F63** (major, segment 389): “Pengeluaran” mislabels the on-chain spending category as expenditure.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin”.
- **F64** (major, segment 392): “4 × (koin yang dibelanjakan ...)” leaves the numerator's unit implicit in Indonesian. It must be the count of qualifying coins, not the amount of bitcoin they contain.  
  Proposed fix: Untuk setiap kuartal tiga bulanan: 4 × (jumlah koin yang sudah ada pada awal kuartal dan dibelanjakan selama kuartal itu) ÷ (jumlah seluruh koin yang sudah ada pada awal kuartal).
- **F65** (major, segment 401): “Laju pengeluaran menurut nilai” suggests spending money on purchases, and the heading does not identify the existing coins as bitcoin.  
  Proposed fix: Replace the visible heading with “Laju pembelanjaan menurut nilai (koin bitcoin yang sudah ada)”.
- **F66** (major, segment 402): The accessible label repeats the expenditure wording and leaves the coins unqualified.  
  Proposed fix: Tautan ke Laju pembelanjaan menurut nilai (koin bitcoin yang sudah ada)
- **F67** (major, segment 403): “Pengeluaran” mislabels the on-chain spending category as expenditure.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin”.
- **F68** (critical, segment 406): “Akan dibelanjakan selama setahun pada laju tersebut” can read as a forecast. The 40% figure is a hypothetical annual equivalent if that pace were sustained.  
  Proposed fix: Nilai 0,4 berarti bahwa, jika laju itu bertahan selama setahun, 40% dari jumlah bitcoin dalam koin-koin itu akan dibelanjakan.
- **F69** (critical, segment 415): “Dapat dikesampingkan” means “can be ruled out,” weakening the actual outcome label “ruled out.” “Belum dapat ditentukan” also departs from the fixed unresolved label.  
  Proposed fix: Replace the visible heading with “Didukung, belum terjawab, dan dikesampingkan”.
- **F70** (critical, segment 416): The accessible label repeats the weaker “dapat dikesampingkan” and must match the corrected result labels.  
  Proposed fix: Tautan ke Didukung, belum terjawab, dan dikesampingkan
- **F71** (critical, segment 420): “Dapat dikesampingkan” weakens the result classification to a possibility. “Data tidak memberikan jawaban yang pasti” can also imply that the data gave an answer that simply lacked certainty, rather than that the test left the question unresolved.  
  Proposed fix: Didukung: hasilnya memenuhi aturan yang kami tuliskan sebelum pengujian dijalankan. Belum terjawab: rentangnya terlalu lebar atau melintasi ambang, sehingga data tidak dapat menjawab pertanyaannya. Dikesampingkan: seluruh rentang tetap di bawah ambang efek terkecil yang dianggap penting.
- **F72** (major, segment 422): “Belum dapat ditentukan” does not match the fixed result label, and “tidak dapat memastikannya” can suggest an answer was available but could not be confirmed.  
  Proposed fix: Belum terjawab tidak sama dengan tidak ada efek. Artinya, kami tidak dapat menentukannya dari data yang ada.
- **F73** (major, segment 433): “Pertukaran” means exchanges, not trade-offs. This changes the description of the Economic constraints research area.  
  Proposed fix: Kendala ekonomi: &quot;Biaya, batas, dan keharusan mengorbankan satu hal untuk memperoleh hal lain yang melekat pada sistem.&quot;
- **F74** (major, segment 455): “Perputaran nilai menurut pita ukuran” leaves the grouping unclear and can suggest a measuring tape.  
  Proposed fix: Replace the visible heading with “Perputaran menurut nilai per kelompok ukuran”.
- **F75** (major, segment 456): The accessible label repeats “pita ukuran” for the grouping.  
  Proposed fix: Tautan ke Perputaran menurut nilai per kelompok ukuran
- **F76** (major, segment 457): “Pengeluaran” mislabels the on-chain spending category as expenditure.  
  Proposed fix: Replace “Pengeluaran” with “Pembelanjaan bitcoin”.
- **F77** (major, segment 458): “Bitcoin yang dimilikinya” and “kelompok itu membelanjakan” turn an analytical size group into an owner and spender. The ratio compares amounts of bitcoin associated with that group.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan dari koin dalam satu kelompok ukuran selama setahun, dibagi jumlah bitcoin yang terkandung dalam koin kelompok tersebut. Angka 10 berarti jumlah yang dibelanjakan mencapai sepuluh kali jumlah yang terkandung dalam kelompok itu.
- **F78** (major, segment 460): “Pita itu membelanjakan” and “rata-rata kepemilikannya” make the size category sound like an economic actor. The denominator is the average daily amount of bitcoin in the category, measured in sats.  
  Proposed fix: Jumlah sats yang dibelanjakan dari koin dalam kelompok ukuran itu selama setahun, dibagi jumlah rata-rata harian sats yang terkandung dalam koin kelompok itu. Angka perputaran 10 berarti jumlah sats yang dibelanjakan mencapai sepuluh kali rata-rata harian tersebut. Ini tidak berarti setiap koin berpindah sepuluh kali.
- **F79** (critical, segment 466): “Selama tahun-tahun itu” drops 2014–25 from the Indonesian title. “Belakangan berkurang” can imply an absolute fall rather than a narrowing gap.  
  Proposed fix: Replace the bracketed title with “[Pada 2014–25, koin yang berisi lebih banyak bitcoin lebih sering dibelanjakan, tetapi belakangan selisihnya mengecil]”.
- **F80** (major, segment 477): “Dimiliki dompet atau orang” treats a wallet as a possible owner. The limitation concerns whether coins can be linked to the same wallet or attributed to the same person.  
  Proposed fix: Tidak dapat kami katakan koin mana yang terkait dengan dompet yang sama atau dimiliki orang yang sama. Karena itu, perpindahan antardompet milik orang yang sama terlihat seperti transaksi lain.

## Could not verify

- Whether the Indonesian titles and quoted section and table names match the wording on the destination pages, which were not supplied.
- Whether the separate translated attribute segments replace the English aria-label attributes in the rendered page.
