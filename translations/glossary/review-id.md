# Translation review: /id/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `41732972d1629e83dfbc85f24a47572148aeed712a40a52a23903cab07727ebd`; 23133 tokens in, 5833 out; about $0.05.

## Verdict

Only after the fixes below. Three formulas alter protected inline code, and the wording of several definitions blurs the distinction between an effect being ruled out, a result being unresolved, and an effect being absent.

## Findings

- **F1** (critical, segment 89): The inline formula changes `100,000,000` and both instances of `10,000` to period-grouped forms. Indonesian number formatting applies to prose, not to the protected formula containing the conversion factor and class boundaries.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F2** (major, segment 186): “Koin yang jumlahnya dibagi 1.000 sats tidak menyisakan sisa” can be read as saying that dividing a coin's amount by 1,000 sats always leaves no remainder. The English selects only coins for which the division leaves no remainder.  
  Proposed fix: Koin yang jumlahnya habis dibagi 1.000 sats.
- **F3** (critical, segment 188): The protected inline formula changes the divisor from `1,000 sats` to `1.000 sats`, which can be read as one sat in the formula's original notation.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F4** (major, segment 200): “Koin yang jumlahnya dibagi 10.000 sats tidak menyisakan sisa” can be read as saying that division by 10,000 sats always leaves no remainder, rather than selecting only coins whose amounts are exactly divisible by 10,000 sats.  
  Proposed fix: Koin yang jumlahnya habis dibagi 10.000 sats. Koin di bawah 10.000 sats tidak bisa lolos.
- **F5** (critical, segment 202): The protected inline formula changes the divisor from `10,000 sats` to `10.000 sats`, which can be read as ten sats in the formula's original notation.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F6** (critical, segment 263): “Mengesampingkan kemungkinan adanya” can imply ruling out the existence of an effect altogether. The English defines what is ruled out by reference to the minimum effect size, not to whether any effect exists.  
  Proposed fix: Dituliskan dalam protokol yang dibekukan sebelum pengujian konfirmasi dijalankan. Suatu hasil &quot;mengesampingkan&quot; suatu efek jika seluruh intervalnya tetap di bawah ambang tersebut.
- **F7** (critical, segment 298): “Dapat dikesampingkan” means “can be ruled out.” The English label “ruled out” names a result already reached, not a possibility.  
  Proposed fix: Didukung, belum dapat ditentukan, dan dikesampingkan<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F8** (major, segment 299): The standalone link label repeats “dapat dikesampingkan,” referring to a possible exclusion rather than the actual result category.  
  Proposed fix: Tautan ke Didukung, belum dapat ditentukan, dan dikesampingkan
- **F9** (critical, segment 303): “Dapat dikesampingkan” makes the outcome sound merely possible even when the entire interval meets the stated rule. “Ruled out” is the outcome assigned in that case.  
  Proposed fix: Dikesampingkan: seluruh rentang tetap di bawah efek terkecil yang berarti.
- **F10** (critical, segment 305): “Kami tidak dapat memastikannya” can mean that the authors reached a tentative determination but could not be certain. “We could not tell” says they could not determine the answer.  
  Proposed fix: Belum dapat ditentukan tidak sama dengan tidak ada efek. Artinya, kami tidak dapat menentukannya dari data yang ada.
- **F11** (major, segment 314): “Apa yang dibayar” asks what was paid, rather than what rate was paid for block space. It can be read as asking about the form or total amount of the payment.  
  Proposed fix: Tarif yang dibayar untuk ruang dalam blok oleh sepersepuluh transaksi termurah, transaksi di posisi tengah, atau sepersepuluh transaksi termahal, selama periode dua minggu.
- **F12** (major, segment 316): The construction “nilai tengah, dari blok-blok …, dari tarif biaya setiap blok” obscures what the median is taken over. The English takes one fee rate at the chosen percentile from each eligible block, then takes the median of those rates.  
  Proposed fix: Untuk satu periode kesulitan dan satu persentil (ke-10, ke-50, atau ke-90), kami mengambil tarif biaya pada persentil tersebut dari setiap blok dalam periode itu yang berisi setidaknya dua transaksi, lalu mengambil median dari tarif-tarif tersebut. Tarif biaya dinyatakan dalam sats per virtual byte, yaitu satuan ruang dalam blok.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.10.

Only after the fixes below. Several translated link titles change what was measured or omit the study period, and two glossary definitions do not clearly specify the required multiples of sats.

- **F13** (major, segment 4): “Anda dapat menautkan entri mana pun” can mean attaching or linking an entry to something else. The English says that any individual entry can be the destination of a link.  
  Proposed fix: Anda dapat membuat tautan langsung ke entri mana pun.
- **F14** (major, segment 21): “Biayanya” can mean the cost of running or using Bitcoin generally, rather than its transaction fees.  
  Proposed fix: [Bitcoin kadang berjalan lambat. Apakah biaya transaksinya naik saat itu?]
- **F15** (major, segment 28): “Pengeluaran” suggests purchases or outlays. Here, spending means coins were moved, not necessarily paid to anyone.  
  Proposed fix: Cara yang adil untuk membandingkan pembelanjaan koin dari tahun ke tahun. Proporsi koin yang sudah lama ada dan koin yang lebih baru dijaga tetap sama, sehingga lebih banyak koin lama tidak memberi kesan bahwa lebih sedikit koin yang dibelanjakan.
- **F16** (critical, segment 36): “Lebih sering atau lebih jarang” narrows “more or less” to frequency. The English question does not specify frequency as the measure.  
  Proposed fix: [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]
- **F17** (major, segment 49): “Biayanya” can mean general costs rather than Bitcoin transaction fees.  
  Proposed fix: [Bitcoin kadang berjalan lambat. Apakah biaya transaksinya naik saat itu?]
- **F18** (major, segment 63): “Biayanya” can mean general costs rather than Bitcoin transaction fees.  
  Proposed fix: [Bitcoin kadang berjalan lambat. Apakah biaya transaksinya naik saat itu?]
- **F19** (major, segment 78): “Dihargai dalam bitcoin” can mean valued in bitcoin, even if the price itself was set in dollars. The question is about the unit in which prices are set.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F20** (critical, segment 90): “Selama tahun-tahun itu” drops the period 2014–25 and depends on surrounding text. “Belakangan berkurang” can mean large coins were spent less often in absolute terms, rather than that the gap narrowed. “Koin besar” also fails to identify the coins as bitcoin in the translated title.  
  Proposed fix: [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin bitcoin kecil, tetapi selisihnya belakangan menyempit]
- **F21** (major, segment 96): “Satu jumlah bitcoin yang dibuat” can suggest that the transaction creates new bitcoin, rather than that it creates one separate piece of bitcoin of a particular amount.  
  Proposed fix: Satu bagian terpisah dari bitcoin, dengan jumlah tertentu, yang terbentuk dari sebuah transaksi.
- **F22** (critical, segment 102): “Lebih sering atau lebih jarang” makes the question specifically about frequency, which the English does not do.  
  Proposed fix: [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]
- **F23** (major, segment 116): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F24** (major, segment 122): “Jumlah koin yang dimiliki kelompok itu” makes the size group sound like an owner. The denominator is the number of coins in that size group.  
  Proposed fix: Jumlah koin yang dibelanjakan dalam setahun dari satu kelompok berdasarkan ukuran, dibandingkan dengan jumlah koin dalam kelompok tersebut.
- **F25** (critical, segment 130): “Selama tahun-tahun itu” omits 2014–25. “Belakangan berkurang” does not say that it was the gap that narrowed, and “koin besar” does not name bitcoin.  
  Proposed fix: [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin bitcoin kecil, tetapi selisihnya belakangan menyempit]
- **F26** (major, segment 156): “Biayanya” can mean general costs rather than Bitcoin transaction fees.  
  Proposed fix: [Bitcoin kadang berjalan lambat. Apakah biaya transaksinya naik saat itu?]
- **F27** (major, segment 189): “Seberapa lebih akhir waktu pada blok terakhir” obscures what is being compared: the time recorded on the last block, not when that block was observed.  
  Proposed fix: Seberapa jauh waktu yang tertera pada blok terakhir dalam rentang dua minggu melampaui waktu yang kami perkirakan.
- **F28** (critical, segment 212): “Selama tahun-tahun itu” omits 2014–25. “Belakangan berkurang” does not say that it was the gap that narrowed, and “koin besar” does not name bitcoin.  
  Proposed fix: [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin bitcoin kecil, tetapi selisihnya belakangan menyempit]
- **F29** (critical, segment 231): “Bilangan bulat kelipatan ribuan sats” does not clearly identify the exact increment. The test is whether the amount in each coin is a multiple of one thousand sats.  
  Proposed fix: Proporsi koin dengan jumlah sats yang merupakan kelipatan seribu. Satu sat adalah seperseratus juta bitcoin.
- **F30** (major, segment 239): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F31** (critical, segment 245): “Jumlah genap 10.000 sats” suggests an even amount or an amount of exactly 10,000 sats. The examples show that the rule is an exact multiple of 10,000 sats, including odd multiples.  
  Proposed fix: Proporsi koin dengan jumlah yang merupakan kelipatan 10.000 sats, misalnya tepat 50.000 atau 120.000. Satu sat adalah seperseratus juta bitcoin.
- **F32** (major, segment 253): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F33** (major, segment 267): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F34** (major, segment 278): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F35** (major, segment 284): “Angka jumlah bulat utama kami memakai transaksi ini” reads as if particular whole-number amounts use these transactions. The English says transactions of this kind are used to calculate the main statistics about round amounts.  
  Proposed fix: Kami menggunakan transaksi seperti ini untuk menghitung statistik utama tentang jumlah berangka bulat.
- **F36** (major, segment 290): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F37** (critical, segment 302): “Selama tahun-tahun itu” omits 2014–25. “Belakangan berkurang” does not say that it was the gap that narrowed, and “koin besar” does not name bitcoin.  
  Proposed fix: [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin bitcoin kecil, tetapi selisihnya belakangan menyempit]
- **F38** (critical, segment 328): “Lebih sering atau lebih jarang” makes the question specifically about frequency, which the English does not do.  
  Proposed fix: [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]
- **F39** (critical, segment 342): “Lebih sering atau lebih jarang” makes the question specifically about frequency, which the English does not do.  
  Proposed fix: [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]
- **F40** (critical, segment 348): “Tidak dapat dipastikan” frames the result as a lack of certainty or confirmation. “Could not tell” says the test did not let the researchers determine the answer.  
  Proposed fix: Label sederhana untuk hasil pengujian: lolos pengujian kami, tidak dapat kami katakan berdasarkan hasil pengujian, atau terlalu kecil untuk dianggap penting.
- **F41** (major, segment 354): “Biayanya” can mean general costs rather than Bitcoin transaction fees.  
  Proposed fix: [Bitcoin kadang berjalan lambat. Apakah biaya transaksinya naik saat itu?]
- **F42** (major, segment 369): “Biayanya” can mean general costs rather than Bitcoin transaction fees.  
  Proposed fix: [Bitcoin kadang berjalan lambat. Apakah biaya transaksinya naik saat itu?]
- **F43** (major, segment 376): “Bitcoin yang dimilikinya” and “kelompok itu membelanjakan” turn a group of coins classified by size into an owner and spender. The ratio compares bitcoin amounts, not the behavior of a group of people.  
  Proposed fix: Jumlah bitcoin yang dibelanjakan dalam setahun dari koin dalam satu kelompok ukuran, dibagi dengan jumlah bitcoin yang terkandung dalam koin di kelompok itu. Angka 10 berarti jumlah bitcoin yang dibelanjakan dalam setahun adalah sepuluh kali jumlah bitcoin dalam kelompok tersebut.
- **F44** (critical, segment 384): “Selama tahun-tahun itu” omits 2014–25. “Belakangan berkurang” does not say that it was the gap that narrowed, and “koin besar” does not name bitcoin.  
  Proposed fix: [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan daripada koin bitcoin kecil, tetapi selisihnya belakangan menyempit]
- **F45** (major, segment 397): “Dihargai dalam bitcoin” blurs the distinction between valuing something in bitcoin and setting its price in bitcoin.  
  Proposed fix: [Apakah ada harga yang ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
