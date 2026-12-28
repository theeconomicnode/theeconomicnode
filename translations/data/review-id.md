# Translation review: /id/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7772d09e4b8e319a2ec214e8e5cf3225a1ae7b35c1748fce4411087f3565c4fd`; 26020 tokens in, 12973 out; about $0.09.

## Verdict

Only after the fixes below. The translation changes two headline findings, blurs several distinctions that readers need to interpret the datasets, and does not consistently preserve the English titles of linked studies.

## Findings

- **F1** (major, segment 1): “Data riset terbuka” adds an open-research label to the page title. It can be read as describing the research itself as open; the English title is simply “Data.”  
  Proposed fix: Data
- **F2** (major, segment 2): “Set data Bitcoin ekonomi CC0” does not clearly say that the datasets are about the economics of Bitcoin.  
  Proposed fix: Set data gratis tentang ekonomi Bitcoin dengan ketentuan CC0, untuk kelas ekonomi dan statistika. Setiap set data dilengkapi pertanyaan yang dijawabnya, penjelasan untuk setiap kolom, serta kode Python dan R.
- **F3** (major, segment 5): “Rantai blok Bitcoin publik” omits the required first-use pairing of “rantai blok” with “blockchain” and leaves “publik” awkwardly attached to “Bitcoin.”  
  Proposed fix: Berkas-berkas ini berisi data agregat yang disusun dari rantai blok (blockchain) Bitcoin yang dapat diakses publik; halaman studi menjelaskan cara setiap berkas dibuat dan apa yang tidak ditunjukkannya.
- **F4** (critical, segment 8): “Menanggung biaya jauh lebih banyak daripada nilainya” reads as saying the fees exceed the coins’ face value. The finding compares the coins’ share of fees with their share of value. This is also the first use of “koin,” without the required gloss.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Di Bitcoin, porsi biaya yang dialokasikan ke koin bernilai kecil (potongan bitcoin yang terpisah) jauh lebih besar daripada porsi koin tersebut dalam nilai total yang diukur]
- **F5** (major, segment 9): “Menanggung lebih dari bagiannya dalam biaya” leaves the basis for the comparison unclear: the fee share is compared with the share of value represented by those coins.  
  Proposed fix: <strong>Pertanyaannya.</strong> Di Bitcoin, apakah porsi biaya yang dialokasikan ke koin bernilai kurang dari 0,01 bitcoin lebih besar daripada porsi nilai yang diwakili koin tersebut?
- **F6** (major, segment 10): “Dibelanjakan” is not glossed at first use, so it can be read as purchasing or paying. “Dibelanjakan transaksinya sebanding dengan nilai” also obscures that each transaction’s fee is allocated among the coins it spends, in proportion to each coin’s value.  
  Proposed fix: <strong>Yang diukur.</strong> Koin (output transaksi yang dibelanjakan, yaitu dipindahkan di blockchain, tidak selalu sebagai pembayaran), menurut rentang nilai. Setiap biaya transaksi dibagi di antara koin yang dibelanjakan dalam transaksi itu, sebanding dengan nilai masing-masing koin; satu rasio per tahun kalender.
- **F7** (major, segment 29): “Biaya yang dikaitkan dengan koin kecil” suggests a general association, rather than fees allocated to those coins by the study’s measurement rule.  
  Proposed fix: Di Bitcoin, berapa bagian dari biaya yang dialokasikan ke koin bernilai kecil berasal dari transaksi bursa dan layanan lain yang memindahkan koin untuk banyak orang?
- **F8** (major, segment 30): “Bitcoin baru ... terus menyusut” can suggest that the bitcoin itself shrinks, and “biaya yang dikaitkan” obscures the allocation of fees.  
  Proposed fix: Seiring jumlah bitcoin baru yang diterbitkan untuk penambang terus berkurang, apakah porsi biaya yang dialokasikan ke koin bernilai kecil naik atau turun?
- **F9** (major, segment 32): “Kunci dengan lebih banyak kunci” uses the same word for the mechanism that locks a coin and the keys named by that mechanism. The distinction is essential to the standalone title.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [Apakah koin Bitcoin bernilai lebih besar memiliki pengaman dengan lebih banyak kunci?]
- **F10** (major, segment 33): “Kunci yang menyebut beberapa kunci” conflates the lock with the keys it names.  
  Proposed fix: <strong>Pertanyaannya.</strong> Apakah koin Bitcoin bernilai lebih besar lebih sering memiliki pengaman yang mencantumkan beberapa kunci?
- **F11** (major, segment 34): “Pembelanjaan satu koin” can be read as an expenditure, and “pita ukuran koin” can be read as a physical size range. The parenthesis explains that one coin is spent in the transaction, and the groups are by coin value.  
  Proposed fix: <strong>Yang diukur.</strong> Input dari transaksi dengan satu input (satu koin dibelanjakan dalam setiap transaksi), menurut kelompok nilai koin dan periode.
- **F12** (major, segment 63): “Dipindahkan ke kunci multisig” says the coins move into a key rather than into a lock that names multiple keys.  
  Proposed fix: Setelah pencurian Bitcoin atau kelemahan pada dompet yang banyak diberitakan, apakah lebih banyak koin dengan nilai tertentu dipindahkan ke pengaman multisig (pengaman dengan beberapa kunci), dan apakah perubahan itu bertahan?
- **F13** (major, segment 64): “Kunci multisig” conflates keys with locks, and “mengelola koin” replaces holding coins on behalf of others with the broader activity of managing them.  
  Proposed fix: Berapa bagian dari pola penggunaan pengaman multisig menurut nilai koin di Bitcoin yang berasal dari bursa dan layanan lain yang menyimpan koin untuk banyak orang?
- **F14** (major, segment 66): “Penambang Bitcoin bisa melambat bersama” says the miners themselves could slow down, not that they could slow Bitcoin down together. The linked study citation also drops the English title.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [Penambang Bitcoin bisa bersama-sama memperlambat jaringan Bitcoin. Apakah mereka melakukannya?]
- **F15** (major, segment 67): “Membawa waktu yang lebih lambat” suggests slower activity or a longer duration. The question is whether the recorded block times are later than expected.  
  Proposed fix: <strong>Pertanyaannya.</strong> Apakah blok yang muncul menjelang akhir periode dua minggu mencantumkan cap waktu yang lebih akhir daripada semestinya?
- **F16** (major, segment 68): “Waktu header blok” does not clearly identify the time recorded in the header as the measurement.  
  Proposed fix: <strong>Yang diukur.</strong> Periode kesulitan (2.016 blok); cap waktu yang tercatat di header blok.
- **F17** (major, segment 88): “Jam kumpulan” does not identify the clocks used by mining pools, and “pergeseran maju” does not clearly say that the recorded time shifts later.  
  Proposed fix: Apa yang membuat cap waktu terakhir dalam suatu periode bergeser sedikit ke waktu yang lebih akhir: perangkat lunak penambangan, jam yang digunakan kelompok penambangan, atau hal lain?
- **F18** (major, segment 90): The translated link replaces the English title of the cited study instead of retaining it and appending the translation in brackets.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [Ada kalanya jaringan Bitcoin berjalan lambat. Apakah biaya transaksinya naik pada saat-saat itu?]
- **F19** (major, segment 92): “Median periode dari tarif biaya persentil ... setiap blok” obscures which statistics are computed per block and which are aggregated across the period. The first occurrence also changes “sats” to “sat” and leaves the unit unexplained.  
  Proposed fix: <strong>Yang diukur.</strong> Periode kesulitan lengkap yang masing-masing terdiri atas 2.016 blok; jumlah blok per hari; untuk masing-masing persentil ke-10, ke-50, dan ke-90 dari tarif biaya transaksi, median dari hasil per blok dalam periode itu (semua transaksi; tarif dalam sats per byte virtual, dengan satu satoshi setara dengan seperseratus juta bitcoin); perubahan logaritmik antarperiode berurutan.
- **F20** (major, segment 105): “Bagian blok periode” can be read as a part of a block. The statistic is the proportion of the period’s blocks that meet the weight threshold.  
  Proposed fix: proporsi blok dalam periode tersebut yang berbobot ≥ 3.998.000 WU (definisi utama keterisian blok)
- **F21** (major, segment 109): “Setiap blok ... dianggap penambang terpisah” treats blocks as miners, and “semuanya satu penambang” can be read as applying to all blocks in the period rather than only to untagged or unmatched blocks.  
  Proposed fix: indeks Herfindahl untuk blok dalam periode berdasarkan pemetaan blok ke kelompok penambangan: batas bawah (setiap blok tanpa label atau tanpa kecocokan dikaitkan dengan penambang yang berbeda) dan batas atas (semua blok tanpa label atau tanpa kecocokan dikaitkan dengan satu penambang yang sama)
- **F22** (major, segment 111): “Setiap blok ... dianggap penambang terpisah” treats blocks as miners, and “semuanya satu penambang” can be read as applying to all blocks in the period rather than only to untagged or unmatched blocks.  
  Proposed fix: indeks Herfindahl untuk blok dalam periode berdasarkan pemetaan blok ke kelompok penambangan: batas bawah (setiap blok tanpa label atau tanpa kecocokan dikaitkan dengan penambang yang berbeda) dan batas atas (semua blok tanpa label atau tanpa kecocokan dikaitkan dengan satu penambang yang sama)
- **F23** (major, segment 115): “Median atas blok-blok periode ... dari tarif biaya persentil” obscures the calculation: the percentiles are computed within each eligible block, then a separate median is taken across blocks for each percentile.  
  Proposed fix: untuk masing-masing persentil ke-10, ke-50, dan ke-90 dari tarif biaya transaksi, median dari hasil per blok dalam periode tersebut, dengan hanya menyertakan blok yang berisi sedikitnya dua transaksi; tarif dalam sats per byte virtual
- **F24** (major, segment 117): “Median atas blok-blok periode ... dari tarif biaya persentil” obscures the calculation: the percentiles are computed within each eligible block, then a separate median is taken across blocks for each percentile.  
  Proposed fix: untuk masing-masing persentil ke-10, ke-50, dan ke-90 dari tarif biaya transaksi, median dari hasil per blok dalam periode tersebut, dengan hanya menyertakan blok yang berisi sedikitnya dua transaksi; tarif dalam sats per byte virtual
- **F25** (major, segment 119): “Median atas blok-blok periode ... dari tarif biaya persentil” obscures the calculation: the percentiles are computed within each eligible block, then a separate median is taken across blocks for each percentile.  
  Proposed fix: untuk masing-masing persentil ke-10, ke-50, dan ke-90 dari tarif biaya transaksi, median dari hasil per blok dalam periode tersebut, dengan hanya menyertakan blok yang berisi sedikitnya dua transaksi; tarif dalam sats per byte virtual
- **F26** (major, segment 121): “Ketika blok lebih lambat” can refer to the processing speed of individual blocks. The proposed test concerns how often new blocks arrive.  
  Proposed fix: Jika diuji pada periode-periode tahun 2027, yang belum dilihat siapa pun, apakah biaya tetap naik ketika blok baru muncul lebih jarang?
- **F27** (major, segment 122): “Biaya berada di batas bawah” and “transaksi di atasnya” obscure that both comparisons are to the lowest observed fee rate, not to a total fee or transaction value.  
  Proposed fix: Ketika tarif biaya berada di batas bawah (tarif terendah yang teramati), berapa banyak ruang blok yang tidak terpakai, dan apa yang ditawarkan oleh transaksi dengan tarif di atas batas itu?
- **F28** (critical, segment 124): “Kini kurang” can mean that large coins are now spent less often, or that the comparison has reversed. The English says the difference narrowed. The link also omits the English study title.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Pada 2014–25, koin bitcoin bernilai besar lebih sering dibelanjakan (dipindahkan) daripada koin bernilai kecil, tetapi belakangan selisih frekuensinya menyempit]
- **F29** (major, segment 126): “Perputaran nilai dan jumlah” does not identify “jumlah” as a count of outputs, leaving it open to being read as another measure of the amount of bitcoin.  
  Proposed fix: <strong>Yang diukur.</strong> Output transaksi sebesar 1.000 sats atau lebih, menurut rentang nilai dalam sats (b1 1.000–9.999 … b8 100 BTC atau lebih); perputaran berdasarkan nilai dan berdasarkan jumlah output, serta usia rata-rata output saat dibelanjakan.
- **F30** (major, segment 127): “1 Januari 2026 sampai 8 Desember 2026 disisihkan” leaves unclear that the data for those dates were reserved separately, rather than discarded.  
  Proposed fix: <strong>Periode.</strong> Data arus dari 1 Januari 2014 sampai 31 Desember 2025 dibagi menjadi tiga periode (2014–19, 2020–22, 2023–25); data dari 1 Januari 2026 sampai 8 Desember 2026 dicadangkan secara terpisah.
- **F31** (major, segment 141): “Jumlah atas output ... dari” reads like a count of outputs and does not clearly convey that the differences in block height are added together.  
  Proposed fix: penjumlahan (tinggi blok saat output dibelanjakan − tinggi blok saat output dibuat) untuk semua output yang dibelanjakan tersebut
- **F32** (major, segment 143): “Pembelanjaan dikaitkan dengan pita output yang dihabiskannya” obscures the classification rule: the spend is counted in the value band of the pre-existing output it uses, not that of a newly created output.  
  Proposed fix: output yang dibelanjakan pada hari itu dan sebelumnya dibuat dalam kelompok nilai tersebut (setiap penggunaan output dicatat dalam kelompok nilai asal output yang digunakan), beserta nilainya
- **F33** (major, segment 145): “Pembelanjaan dikaitkan dengan pita output yang dihabiskannya” obscures the classification rule: the spend is counted in the value band of the pre-existing output it uses, not that of a newly created output.  
  Proposed fix: output yang dibelanjakan pada hari itu dan sebelumnya dibuat dalam kelompok nilai tersebut (setiap penggunaan output dicatat dalam kelompok nilai asal output yang digunakan), beserta nilainya
- **F34** (major, segment 147): “Bitcoin menetap dalam koin” gives bitcoin a human action and obscures the question about how the amount of bitcoin in that value range changed.  
  Proposed fix: Mengapa setelah 2020 jumlah bitcoin yang terkumpul dalam koin bernilai 0,001 sampai 1 BTC jauh lebih besar?
- **F35** (major, segment 148): “Koin terkecil menjadi lebih cepat” can be read as faster transfer processing, rather than faster turnover of coins in the smallest value group.  
  Proposed fix: Apakah laju perputaran koin bernilai paling kecil meningkat setelah 2022 karena kondisi biaya memungkinkan koin itu dipindahkan, atau karena cara koin itu dibuat?
- **F36** (critical, segment 150): “Lebih sering atau jarang” changes the question from the amount of bitcoin spent to how often spending occurs. The linked citation also drops the English title.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [Apakah jumlah bitcoin yang dibelanjakan (dipindahkan) kini lebih besar atau lebih kecil daripada sebelumnya?]
- **F37** (major, segment 152): “Kecepatan pembelanjaan ... berbobot jumlah” can suggest the speed of purchases, and does not say that the second annual rate is weighted by the count of outputs.  
  Proposed fix: <strong>Yang diukur.</strong> Output transaksi sebesar 1.000 sats atau lebih yang ada pada awal setiap kuartal kalender; tingkat perputaran tahunan berdasarkan pemindahan output, dengan pembobotan menurut nilai (sats) dan menurut jumlah output; kelompok usia sejak output dibuat; kelompok nilai di bawah 0,01 BTC, 0,01 sampai di bawah 1 BTC, dan 1 BTC atau lebih.
- **F38** (major, segment 167): “Dekade sat 0 sampai 2” reads as a time classification. The numbers label value groups by powers of ten in sats.  
  Proposed fix: Replace “di bawah 1.000 sat (0-2: dekade sat 0 sampai 2)” with “di bawah 1.000 sats (0-2: kelompok nilai berdasarkan orde besaran dalam sats, dari 0 sampai 2)”.
- **F39** (major, segment 173): “Dari itu” does not clearly identify the starting population. The column includes only outputs already unspent in that class at the start of the quarter that were then spent during it.  
  Proposed fix: dari output yang belum dibelanjakan dalam kelas itu pada awal kuartal, output yang dibelanjakan selama kuartal tersebut, beserta nilainya dalam sats
- **F40** (major, segment 175): “Dari itu” does not clearly identify the starting population. The column includes only outputs already unspent in that class at the start of the quarter that were then spent during it.  
  Proposed fix: dari output yang belum dibelanjakan dalam kelas itu pada awal kuartal, output yang dibelanjakan selama kuartal tersebut, beserta nilainya dalam sats
- **F41** (major, segment 177): “Pembelanjaan tahun 2009 dikurangkan” reads as deducting expenditures rather than deducting the recorded spends of outputs made in 2009.  
  Proposed fix: Agregat yang sama, setelah dikurangi pemindahan output yang terjadi pada 2009, disusun dari berkas sumber yang sama pada tingkat kelompok data.
- **F42** (major, segment 190): “Dekade sat 0 sampai 2” reads as a time classification. The numbers label value groups by powers of ten in sats.  
  Proposed fix: Replace “di bawah 1.000 sat (0-2: dekade sat 0 sampai 2)” with “di bawah 1.000 sats (0-2: kelompok nilai berdasarkan orde besaran dalam sats, dari 0 sampai 2)”.
- **F43** (major, segment 196): “Dari itu” does not clearly identify the starting population. The column includes only outputs already unspent in that class at the start of the quarter that were then spent during it.  
  Proposed fix: dari output yang belum dibelanjakan dalam kelas itu pada awal kuartal, output yang dibelanjakan selama kuartal tersebut, beserta nilainya dalam sats
- **F44** (major, segment 198): “Dari itu” does not clearly identify the starting population. The column includes only outputs already unspent in that class at the start of the quarter that were then spent during it.  
  Proposed fix: dari output yang belum dibelanjakan dalam kelas itu pada awal kuartal, output yang dibelanjakan selama kuartal tersebut, beserta nilainya dalam sats
- **F45** (major, segment 203): “Dihargai dalam bitcoin” can refer to valuation rather than the unit in which a price is set. “Semuanya dolar AS” leaves that same comparison implicit, and the citation omits the English title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar AS?]
- **F46** (major, segment 204): “Tampak dihargai” can be read as appearing to have been valued in a currency. The question is whether the observed amounts look like prices set in that currency, not what currency someone used to value the coins.  
  Proposed fix: <strong>Pertanyaannya.</strong> Apakah nilai koin kecil pada 2025 tampak seperti harga yang ditetapkan dalam dolar AS, misalnya $20,00, atau seperti harga yang ditetapkan dalam bitcoin?
- **F47** (major, segment 205): “Bagian yang bulat ... setelah dikurangi kebetulan” does not identify the share as a proportion of outputs or explain what is subtracted. “Coinbase” also lacks its required first-use gloss.  
  Proposed fix: <strong>Yang diukur.</strong> Output transaksi sebesar 1.000 sats atau lebih (bukan OP_RETURN dan bukan bagian dari transaksi coinbase, yaitu transaksi khusus yang mencatat imbalan penambang dalam satu blok); proporsi output dengan nilai bulat dalam dolar AS setelah dikurangi proporsi yang diperkirakan muncul secara kebetulan, serta proporsi output dengan nilai kelipatan 10.000 atau 1.000 sats.
- **F48** (major, segment 216): “Pada penutupan USD hari itu” does not identify what closes or which price is used. The output is valued using the daily closing price of bitcoin in US dollars.  
  Proposed fix: nilai output berdasarkan harga penutupan bitcoin dalam dolar AS pada hari itu: small di bawah $100, mid $100 sampai $10.000, large di atas $10.000
- **F49** (critical, segment 218): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, not the sum of the output counts recorded in those columns.  
  Proposed fix: &quot;Kelipatan 10.000 sats&quot; diperoleh dengan menjumlahkan jumlah output yang tercatat pada kolom untuk 10.000 sats dan pada semua kolom untuk unit yang lebih besar.
- **F50** (critical, segment 220): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, not the sum of the output counts recorded in those columns.  
  Proposed fix: &quot;Kelipatan 10.000 sats&quot; diperoleh dengan menjumlahkan jumlah output yang tercatat pada kolom untuk 10.000 sats dan pada semua kolom untuk unit yang lebih besar.
- **F51** (critical, segment 222): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, not the sum of the output counts recorded in those columns.  
  Proposed fix: &quot;Kelipatan 10.000 sats&quot; diperoleh dengan menjumlahkan jumlah output yang tercatat pada kolom untuk 10.000 sats dan pada semua kolom untuk unit yang lebih besar.
- **F52** (critical, segment 224): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, not the sum of the output counts recorded in those columns.  
  Proposed fix: &quot;Kelipatan 10.000 sats&quot; diperoleh dengan menjumlahkan jumlah output yang tercatat pada kolom untuk 10.000 sats dan pada semua kolom untuk unit yang lebih besar.
- **F53** (critical, segment 226): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, not the sum of the output counts recorded in those columns.  
  Proposed fix: &quot;Kelipatan 10.000 sats&quot; diperoleh dengan menjumlahkan jumlah output yang tercatat pada kolom untuk 10.000 sats dan pada semua kolom untuk unit yang lebih besar.
- **F54** (critical, segment 228): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, not the sum of the output counts recorded in those columns.  
  Proposed fix: &quot;Kelipatan 10.000 sats&quot; diperoleh dengan menjumlahkan jumlah output yang tercatat pada kolom untuk 10.000 sats dan pada semua kolom untuk unit yang lebih besar.
- **F55** (critical, segment 232): “Pangsa dolar AS bersih” reads as a share of US dollars. The formula gives the share of eligible outputs near round dollar amounts after correcting for chance.  
  Proposed fix: output dalam rentang pembanding yang berjarak 3–5% dari nominal tersebut (sekitar dua kali selebar rentang di sekitar nominal), digunakan untuk memperkirakan bagian yang muncul secara kebetulan: proporsi output yang nilainya mendekati nominal bulat dalam dolar AS setelah koreksi = (usd_near − usd_bg / 2) / n
- **F56** (major, segment 237): “Pembayaran berulang tetap dalam dolar AS atau dalam bitcoin” asks which currency payments continue to use. The English asks in which currency the amount stays fixed.  
  Proposed fix: Apakah jumlah pembayaran berulang tetap sama jika dinyatakan dalam dolar AS, atau jika dinyatakan dalam bitcoin?

## Could not verify

- Segment 177: The destination heading for “Validation” was not supplied, so its exact wording in Indonesian could not be checked.
- Segment 200: “Do fee conditions change when they move?” can ask whether fee conditions affect when the coins move, as translated, or whether fee conditions change at the time the coins move. The supplied English does not resolve that ambiguity.
- Segments 218, 220, 222, 224, 226 and 228: The English and Indonesian both end at “bt” in the explanation of multiples of 1,000 sats. The missing text could not be checked.
- The linked study pages and data READMEs were not supplied. The review could check the citations and descriptions against the English segments, but not verify the exact titles at the destinations or the README contents.

## Minimal-diff review, 2026-12-28

Segments [6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 154, 155, 188, 210, 214, 267] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to preserve the hypothetical signature-cost questions and distinguish amounts of bitcoin from counts of outputs more clearly.

- **F57** (critical, segment 9): “Apakah … akan lebih mahal” reads as a question about future costs rather than a hypothetical comparison. “Isi koin-koin kecil” does not identify the comparison as the bitcoin value in very small coins. The link also omits the required English title.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [Jika Bitcoin menggunakan tanda tangan baru, apakah biayanya akan melebihi nilai koin bitcoin yang sangat kecil?]</a>
- **F58** (critical, segment 10): “Akan membuat menambahkan” turns the hypothetical into a question about a future effect and obscures what costs more: adding the coin to a transaction, not the coin itself.  
  Proposed fix: <strong>Pertanyaannya.</strong> Jika Bitcoin menggunakan tanda tangan baru, apakah biaya untuk memasukkan satu koin bitcoin bernilai kecil ke dalam transaksi akan melebihi nilai koin itu?
- **F59** (major, segment 11): “Masing-masing dihargai dengan biaya tetap” can suggest that the coins are valued at the fixed fee. The fee is used to calculate the cost of adding each coin as one more input.  
  Proposed fix: dengan biaya untuk memasukkan tiap koin dihitung berdasarkan biaya tetap untuk satu input tambahan
- **F60** (critical, segment 11): “Jumlah output yang tercatat” reads as a count of recorded outputs, not the amounts recorded in those outputs. The bare “pita” also leaves the grouping variable unclear.  
  Proposed fix: jumlah bitcoin yang tercatat pada output, menurut bentuk dan pita nilai
- **F61** (critical, segment 12): “Jumlah yang tercatat” leaves it unclear whether the date range covers a count or the bitcoin amounts recorded in the outputs.  
  Proposed fix: <strong>Periode.</strong> 8 Desember 2025 sampai 10 Desember 2026 (jumlah bitcoin yang tercatat pada output); kumpulan koin pada 10 Desember 2026
- **F62** (major, segment 68): “Bagaimana biaya dan cara transaksi disusun akan bereaksi” is hard to parse: “disusun” can appear to apply to fees as well as transactions. The question asks about two effects, one on fees and one on how transactions are built.  
  Proposed fix: Jika transaksi memuat tanda tangan yang lebih besar, apa dampaknya terhadap biaya transaksi dan cara penyusunan transaksi?
- **F63** (major, segment 69): “Memindahkan koin-koin lama ke tanda tangan baru” makes a signature sound like the destination of the coins. “Biaya sekali bayar” can also read as a billing arrangement rather than a one-time cost for each coin.  
  Proposed fix: Jika koin lama dipindahkan agar dapat dibelanjakan dengan tanda tangan baru, berapa biaya pemindahan satu kali untuk tiap koin?
- **F64** (major, segment 154): After “Bitcoin membuat blok,” the bare “biayanya” can refer to the cost of producing blocks rather than the fees on transactions.  
  Proposed fix: <strong>Pertanyaannya.</strong> Ketika Bitcoin lebih jarang membuat blok (kumpulan transaksi), apakah biaya transaksi naik?
- **F65** (major, segment 155): “Perubahan log antarperiode berurutan” can be read as changes to a log or record. The measure is the change on a logarithmic scale between successive periods.  
  Proposed fix: perubahan logaritmik dari satu periode ke periode berikutnya
- **F66** (major, segment 155): “Sat per virtual byte” changes the specified unit label. The glossary requires “sats” unchanged, as in the dataset labels.  
  Proposed fix: sats per virtual byte
- **F67** (critical, segment 210): “Jumlah yang tersimpan dalam koin 0,001 sampai 1 BTC” leaves the measured quantity unclear: the question is about the total bitcoin in that band, not the number of coins. The range is the value of each coin in the band.  
  Proposed fix: Mengapa jumlah bitcoin dalam koin yang masing-masing bernilai 0,001 sampai 1 BTC meningkat begitu banyak antara 2016 dan 2025?
- **F68** (critical, segment 214): “Lebih sering untuk usianya” does not clearly convey that the frequency comparison takes coin age into account.  
  Proposed fix: Lalu mengapa koin bitcoin bernilai kecil lebih sering dibelanjakan setelah usia koin diperhitungkan?
- **F69** (major, segment 267): “Jumlah kecil … tampak dihargai dalam dolar AS” can suggest that small quantities were valued in dollars. The question is whether the observed bitcoin amounts looked as though they had been set in dollars or in bitcoin.  
  Proposed fix: <strong>Pertanyaannya.</strong> Apakah jumlah bitcoin yang kecil pada 2025 tampak ditetapkan dalam dolar AS, misalnya $20,00, atau dalam bitcoin?

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as part of the labelled Indonesian translation.

None.
