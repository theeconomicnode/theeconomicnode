# Translation review: /id/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7a400f21cb20143da78ff7a93f1025ce2dd7cebe7a8813df44eab1d6d4c43ba2`; 16527 tokens in, 5764 out; about $0.09.

## Verdict

Only after the fixes below. The Indonesian version omits part of the page description, drops the years from a study title, and in several places changes or obscures what the studies measure.

## Findings

- **F1** (major, segment 2): The description drops “plain” and “see what our studies found.” The ending “dan apa yang tidak dapat ditunjukkan studi” gives readers the limitations but omits the invitation to see the findings.  
  Proposed fix: Baru di sini? Mulailah dengan pertanyaan sederhana tentang uang, misalnya apakah bitcoin dibelanjakan (dipindahkan) atau disimpan, lalu lihat apa yang ditemukan studi kami dan apa yang tidak dapat ditunjukkannya.
- **F2** (major, segment 10): “Jumlah yang tercatat di jaringan Bitcoin” broadens “bitcoin amounts” to any quantities recorded on the network. The question is about the currency in which amounts of bitcoin were set.  
  Proposed fix: <a href="#dollars">Dalam mata uang apa jumlah bitcoin ditetapkan?</a>
- **F3** (major, segment 21): “Koin kecil (di bawah $100) sering berjumlah dolar bulat” does not clearly identify the coins as pieces of bitcoin or make clear that $100 is a cutoff on each coin’s value. It can also sound as though the coins themselves were denominated in dollars.  
  Proposed fix: Pada 2025, koin bitcoin kecil (bernilai kurang dari $100) sering bernilai tepat sejumlah dolar tanpa sen, tetapi jumlahnya sama seringnya bulat jika dinyatakan dalam bitcoin.
- **F4** (critical, segment 24): The translated title replaces “In 2014–25” with “Dalam dua belas tahun,” preserving a duration but losing the actual study years. “Koin besar” also fails to identify bitcoin in the standalone translated title.  
  Proposed fix: [Pada 2014–25, koin bitcoin berukuran besar lebih sering dibelanjakan, tetapi selisihnya mengecil belakangan ini]
- **F5** (critical, segment 28): “Lebih sering atau lebih jarang” asks about frequency. “Is bitcoin spent more or less” refers to how much bitcoin is spent overall, which the study distinguishes from how often small coins are spent.  
  Proposed fix: [Apakah sekarang lebih banyak atau lebih sedikit bitcoin yang dibelanjakan dibandingkan dulu?]
- **F6** (major, segment 32): The heading substitutes “jumlah yang tercatat di jaringan Bitcoin” for “bitcoin amounts,” making it unclear that the question concerns amounts of bitcoin rather than any quantities recorded on the network.  
  Proposed fix: Dalam mata uang apa jumlah bitcoin ditetapkan?
- **F7** (major, segment 38): “Di bawah $10.000, jumlah bitcoin sejak 2020 lebih sering jatuh pada” leaves it unclear what the cutoff applies to and can sound like a fall in value. The result compares individual bitcoin amounts valued under $10,000 with round and nearby non-round dollar figures.  
  Proposed fix: Sejak 2020, jumlah bitcoin yang masing-masing bernilai kurang dari $10.000 lebih sering setara dengan angka bulat dalam dolar daripada dengan angka dolar di sekitarnya; angka bulat dalam euro, yen, pound, dan yuan jauh lebih jarang ditemukan.
- **F8** (major, segment 45): “Blok yang lebih lambat” can be read as individual blocks taking longer to process. The measured comparison was between longer intervals between blocks and higher fees.  
  Proposed fix: Dari 2016 hingga 2024, biaya transaksi Bitcoin lebih tinggi ketika jeda antarblok lebih panjang, dan kenaikan terbesar terjadi pada biaya terendah.
- **F9** (major, segment 47): “Menahan ruang blok” can suggest reserving space rather than withholding it from use. The limitation is that the combined figures might miss a single group deliberately making less block space available.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Studi ini tidak dapat menunjukkan bahwa kelompok penambang tidak pernah sengaja membatasi ruang blok yang tersedia; jika satu kelompok melakukannya, hal itu mungkin tidak terlihat dalam angka gabungan ini.
- **F10** (critical, segment 48): “Lebih sering atau lebih jarang” again changes the title’s comparison from the amount of bitcoin spent to the frequency of spending.  
  Proposed fix: [Apakah sekarang lebih banyak atau lebih sedikit bitcoin yang dibelanjakan dibandingkan dulu?]
- **F11** (critical, segment 49): “Setiap koin yang dibelanjakan dikenai biaya” says that each coin incurs a fee. The English attaches the fee to each spend, not to each of the coins involved.  
  Proposed fix: Setiap kali bitcoin dibelanjakan, ada biaya transaksi, tetapi studi ini tidak mengukur biaya.
- **F12** (major, segment 55): “Waktu blok” is vague enough to mean the times written on the blocks, obscuring the distinction between when blocks arrived and the times recorded on them.  
  Proposed fix: Dalam 235 periode dua minggu Bitcoin, rata-rata di seluruh jaringan tidak menunjukkan pola yang cukup besar untuk dianggap bermakna, baik pada waktu kedatangan blok maupun pada waktu yang tercatat pada blok.

## Could not verify

- Whether the Indonesian tooltip text in segments 13–15 is applied to the rendered buttons; the HTML in segment 12 retains the English title attributes.
- Whether the bracketed Indonesian study titles match the titles on the linked Indonesian pages, which were not supplied.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to distinguish locks from keys, preserve the comparison between fee share and bitcoin share, and make clear that the signature-cost results are conditional, not forecasts.

- **F13** (major, segment 21): “Ukuran langkah” and “langkah yang lebih halus” do not explain that the comparison changes when the spacing between the multiples treated as round amounts gets smaller.  
  Proposed fix: Pada 2025, ketika kelipatan yang digunakan untuk menentukan angka bulat berjarak tertentu, jumlah dalam dolar AS lebih sering bulat daripada jumlah dalam bitcoin. Ketika jarak antarkelipatannya lebih kecil, jumlah dalam dolar AS lebih jarang bulat daripada jumlah dalam bitcoin.
- **F14** (critical, segment 29): “Lebih sedikit dari bitcoin yang sudah ada” can be read as a smaller absolute amount. The finding concerns the share of the already-existing bitcoin that was spent.  
  Proposed fix: Pada 2023–25, koin bitcoin bernilai kecil lebih sering dibelanjakan daripada koin dengan usia yang sama pada 2013–16, sementara porsi bitcoin yang sudah ada dan kemudian dibelanjakan lebih kecil; sebabnya belum jelas.
- **F15** (major, segment 32): “Kunci dengan lebih banyak kunci” uses the same word for the lock and its keys, obscuring the title’s question.  
  Proposed fix: [Apakah koin Bitcoin yang bernilai lebih besar memiliki pengunci dengan lebih banyak kunci?]
- **F16** (critical, segment 33): “Dibelanjakan sendirian” does not clearly identify coins spent without other coins in the same transaction. “Kunci yang menyebut beberapa kunci” conflates the lock with its keys, and “lebih dari empat kali lebih sering” leaves the exact frequency ratio unclear.  
  Proposed fix: Pada 2017–25 di jaringan Bitcoin, di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, proporsi koin bernilai menengah yang terlihat memiliki pengunci yang mencantumkan beberapa kunci lebih dari empat kali proporsi koin bernilai sangat kecil yang terlihat memiliki pengunci seperti itu; sebagian pengunci seperti itu mungkin tersembunyi.
- **F17** (major, segment 34): “Kunci yang menyebut beberapa kunci” conflates the locking mechanism with the keys it specifies.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Apakah koin Bitcoin yang bernilai lebih besar lebih sering memiliki pengunci yang mencantumkan beberapa kunci?
- **F18** (major, segment 35): “Kuncinya” can mean the coin’s key rather than its lock. The limitation concerns what the lock can tell us about the coin’s safety at the time.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Nilai sebuah koin tidak menunjukkan kekayaan siapa pun, dan penguncinya bukan ukuran tingkat keamanan koin tersebut saat itu.
- **F19** (critical, segment 42): “Menarik kelebihan yang jauh lebih kecil” does not convey that the excess frequency at round figures, compared with nearby figures, was much smaller in the other currencies.  
  Proposed fix: Dari 2020 hingga November 2026, jumlah bitcoin senilai kurang dari $10.000 lebih sering tercatat tepat pada angka bulat dalam dolar daripada pada angka lain di dekatnya; selisih frekuensi itu jauh lebih kecil untuk angka bulat dalam euro, yen, pound, dan yuan.
- **F20** (major, segment 44): “Ini adalah jumlah” can sound as if the study reports a total. The limitation contrasts the recorded amounts with the unknown identities of those who chose them.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Yang tercatat adalah jumlah bitcoin. Siapa yang memilih jumlah-jumlah itu tidak dapat kami katakan.
- **F21** (major, segment 50): “Di ujung murah” is an opaque calque. The largest percentage increase was at the low end of the fee-rate range.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menunjukkan bahwa dari 2016 sampai 2024, tarif biaya cenderung lebih tinggi dalam periode dua minggu ketika blok ditambahkan lebih lambat daripada pada periode sebelumnya, dengan persentase kenaikan terbesar pada tarif yang rendah.
- **F22** (critical, segment 51): “Menahan ruang” leaves the action in the limitation unclear: miners might deliberately leave some block space unused, and the totals might not reveal it.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Kami tidak dapat menunjukkan bahwa tidak ada penambang yang sengaja membiarkan sebagian ruang dalam blok tidak terpakai. Jika satu kelompok penambang melakukannya, angka total ini mungkin tidak memperlihatkannya.
- **F23** (critical, segment 56): “Setelah tiba pada empat tahun sejak 2015” attaches the four-year period to arrival rather than clearly dating the observation. “Lonjakan” can suggest a surge over calendar time, whereas the finding is an excess over the expected number of coins spent at about one hour.  
  Proposed fix: Selama empat tahun sejak 2015, di jaringan Bitcoin lebih banyak koin dibelanjakan sekitar satu jam setelah tercatat masuk daripada yang diperkirakan; pada 2025, hanya sebagian kecil dari selisih itu yang tersisa.
- **F24** (critical, segment 59): “Menanggung biaya jauh lebih banyak daripada nilainya” says the fees exceed the coins’ value and makes the coins bear the fees. The finding compares the share of fees assigned to small coins with their share of total bitcoin value.  
  Proposed fix: [Di Bitcoin, porsi biaya yang dialokasikan ke koin bernilai kecil jauh lebih besar daripada porsi nilai koin tersebut dalam jumlah bitcoin secara keseluruhan]
- **F25** (critical, segment 60): “Porsinya dari bitcoin yang dimuat” obscures the denominator of the 60-to-140-times comparison. “Lima tahun yang diuji, 2018–25” also reads as if the entire range were five years rather than containing five tested years.  
  Proposed fix: Di jaringan Bitcoin, dalam lima tahun yang diuji dalam rentang 2018–25, porsi biaya yang dialokasikan ke koin bernilai kurang dari 0,01 bitcoin sekitar 60 hingga 140 kali porsi nilai koin-koin itu dalam total bitcoin yang dipegang.
- **F26** (major, segment 61): “Menanggung lebih dari porsi biayanya” makes coins bear fees and leaves the benchmark for their share unstated. The question compares the assigned fee share with the coins’ share of bitcoin value.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Di Bitcoin, apakah porsi biaya yang dialokasikan ke koin bernilai kurang dari 0,01 bitcoin lebih besar daripada porsi nilai koin tersebut dalam jumlah bitcoin secara keseluruhan?
- **F27** (critical, segment 63): “Akan lebih mahal” reads as a future outcome without an explicit condition, and “koin-koin kecil” loses “tiny.” The linked citation also replaces the required English title instead of retaining it with a bracketed translation.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Jika tanda tangan baru digunakan di Bitcoin, apakah biayanya akan melebihi nilai koin yang sangat kecil?]
- **F28** (critical, segment 64): “Satu harga biaya tetap” can be mistaken for a fixed total fee rather than the model’s fixed fee price. State the model condition explicitly so that “akan” introduces a calculated consequence, not a prediction.  
  Proposed fix: Jika tarif biaya dalam model ditetapkan pada satu tingkat dan tanda tangan baru yang paling ringan digunakan, biaya untuk membelanjakan masing-masing dari hampir separuh koin Bitcoin—semuanya bernilai sangat kecil—akan melebihi nilai koin tersebut.
- **F29** (critical, segment 65): “Akan membuat” without a stated condition makes the question sound prospective. The English asks what the cost would be if new signatures were used.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Jika tanda tangan baru digunakan di Bitcoin, apakah biaya untuk memasukkan satu koin bernilai kecil ke dalam transaksi akan melebihi nilai koin tersebut?
- **F30** (critical, segment 66): “Apa yang akan dilakukan siapa pun” and “bagaimana biaya akan bereaksi” read as unknown future outcomes. The limitation concerns what people and fees would do under the hypothetical change; the ownership limitation is separate.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> siapa pemilik koin, serta apa yang akan dilakukan orang dan bagaimana biaya akan berubah jika tanda tangan baru digunakan.
- **F31** (critical, segment 73): “Tidak dapat menyingkirkan pengaruh” can mean the study cannot eliminate smaller effects. The limitation is that the study cannot rule out their existence below the threshold set in advance.  
  Proposed fix: Studi ini juga tidak dapat mengesampingkan kemungkinan adanya efek yang besarnya di bawah ambang yang sebelumnya kami tetapkan sebagai batas efek yang dianggap berarti.

## Minimal-diff review, 2026-12-28

Segments [29, 33, 35, 42, 44, 50, 51, 56, 57, 59, 60, 61, 63, 64, 65, 66, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. Segment 33 must make clear that the study compared rates within each coin-size group. Segments 57 and 60 need wording that preserves the study question’s strength and keeps the measured amount of bitcoin separate from any claim about who holds it.

- **F32** (critical, segment 33): “Porsi koin bernilai menengah … lebih dari empat kali porsi koin bernilai sangat kecil” can be read as comparing the two groups’ shares of all coins spent alone. The English compares how often the lock was visible within each size group.  
  Proposed fix: Pada 2017–25 di jaringan Bitcoin, di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, persentase yang memperlihatkan pengunci yang mencantumkan beberapa kunci pada kelompok koin bernilai menengah lebih dari empat kali lipat persentase pada kelompok koin bernilai sangat kecil; sebagian pengunci seperti itu mungkin tersembunyi.
- **F33** (major, segment 57): “Luar biasa sering” suggests an extraordinary frequency. “Unusually often” asks whether spending was more frequent than usual, without implying that the difference was large.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Apakah bitcoin lebih sering daripada biasanya dibelanjakan satu jam setelah tercatat masuk, dan apakah pola itu bertahan?
- **F34** (major, segment 60): “Total bitcoin yang dipegang” can be read as bitcoin held by people. The comparison is between the share of fees assigned to the small coins and the share of all bitcoin contained in those coins, not a measure of anyone’s holdings.  
  Proposed fix: Di jaringan Bitcoin, dalam lima tahun yang diuji pada rentang 2018–25, porsi biaya yang dialokasikan ke koin bernilai kurang dari 0,01 bitcoin sekitar 60 hingga 140 kali porsi seluruh bitcoin yang termuat dalam koin-koin tersebut.

## Minimal-diff review, 2026-12-28

Segments [10, 21, 29, 33, 35, 36, 42, 44, 49, 50, 51, 53, 56, 57, 59, 60, 61, 63, 64, 65, 66, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The main publication blockers are ambiguous comparison groups, a narrowed limitation about miners withholding space, and wording that overstates the one-hour spending pattern.

- **F35** (major, segment 21): “Ukuran langkah” and “langkah yang lebih halus” are literal calques that do not tell a general reader that the two comparisons use different multiples to identify round amounts.  
  Proposed fix: Pada 2025, jika angka bulat ditentukan berdasarkan kelipatan tertentu, jumlah yang bulat dalam dolar AS lebih sering muncul daripada jumlah yang bulat dalam bitcoin. Jika kelipatannya lebih kecil, jumlah yang bulat dalam bitcoin lebih sering muncul.
- **F36** (critical, segment 29): “Porsi bitcoin yang sudah ada dan kemudian dibelanjakan” can make prior existence and subsequent spending two conditions for inclusion in a share of all bitcoin. The English uses bitcoin that already existed as the denominator.  
  Proposed fix: sementara dari bitcoin yang sudah ada, porsi yang dibelanjakan lebih kecil; sebabnya belum jelas.
- **F37** (critical, segment 33): After “di antara koin yang dibelanjakan tanpa koin lain,” the two uses of “porsi koin” can be read as shares of all coins spent alone. The fourfold comparison is between the frequency within mid-sized coins and the frequency within tiny coins, considering only coins spent alone in each group.  
  Proposed fix: Pada 2017–25 di jaringan Bitcoin, jika hanya koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama yang dihitung, pengunci yang mencantumkan beberapa kunci lebih sering terlihat pada koin bernilai menengah daripada pada koin bernilai sangat kecil: proporsi dalam kelompok pertama lebih dari empat kali proporsi dalam kelompok kedua. Sebagian pengunci seperti itu mungkin tersembunyi.
- **F38** (critical, segment 51): “Sengaja membiarkan sebagian ruang dalam blok tidak terpakai” narrows “hold space back” to deliberately leaving space unused inside a block. The English does not specify how miners might withhold space.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Kami tidak dapat menunjukkan bahwa tidak ada penambang yang membatasi ruang blok yang mereka sediakan untuk transaksi. Jika satu kelompok penambang melakukannya, angka total ini mungkin tidak memperlihatkannya.
- **F39** (major, segment 53): “Setiap pembelanjaan” reads as each purchase or expenditure. Here a spend is a movement of a coin, not necessarily a purchase or payment.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menunjukkan seberapa sering koin bernilai kecil dibelanjakan (dipindahkan). Setiap perpindahan itu dikenai biaya, tetapi studi ini tidak mengukur biaya.
- **F40** (critical, segment 57): “Luar biasa sering” suggests an extraordinarily high frequency. “Unusually often” asks whether the frequency was above what would be expected, without specifying that the excess was large.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Apakah bitcoin lebih sering daripada yang diperkirakan dibelanjakan satu jam setelah tercatat masuk, dan apakah pola itu bertahan?
- **F41** (major, segment 60): “Total bitcoin yang dipegang” can suggest a pool defined by what people hold. The comparison is with the share of the overall bitcoin stock contained in the coins below the cutoff.  
  Proposed fix: Di jaringan Bitcoin, dalam lima tahun yang diuji dalam rentang 2018–25, porsi biaya yang dialokasikan ke koin bernilai kurang dari 0,01 bitcoin sekitar 60 hingga 140 kali proporsi jumlah bitcoin secara keseluruhan yang termuat dalam koin-koin itu.

## Minimal-diff review, 2026-12-29

Segments [35, 36, 37, 38, 39, 68, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish the dollar value of a bitcoin amount from the value of the dollar itself, identify the fee attributable to adding one coin to a transaction, and preserve the scope of the study’s limitations.

- **F42** (critical, segment 35): “Nilai sebuah koin tidak sama dengan kekayaan seseorang” reads as a numerical inequality. The limitation is that the amount of bitcoin in a coin does not tell us how wealthy anyone is.  
  Proposed fix: Replace “Nilai sebuah koin tidak sama dengan kekayaan seseorang” with “Jumlah bitcoin yang termuat dalam sebuah koin tidak menunjukkan seberapa besar kekayaan seseorang”.
- **F43** (major, segment 36): In the standalone title, “apakah nilai dolar AS-nya cocok?” can ask whether a value is suitable or matches an unstated reference. The English asks whether the two receipts have the same dollar value.  
  Proposed fix: [Sebuah alamat menerima bitcoin dua kali: apakah nilai kedua kiriman itu dalam dolar AS sama?]
- **F44** (major, segment 37): “Jumlah berulang ke alamat Bitcoin yang sama” does not clearly say what went to the address: amounts of bitcoin, not counts. “Melewati perubahan harga” also obscures that the amounts were compared across fluctuations in bitcoin’s price.  
  Proposed fix: Untuk jumlah yang berulang dalam kiriman ke alamat Bitcoin yang sama, nilainya dalam dolar AS lebih sering tetap sama di tengah fluktuasi harga bitcoin pada 2024–26 dibandingkan dengan 2011–15, sedangkan jumlah bitcoinnya lebih jarang tetap sama.
- **F45** (critical, segment 38): “Berubah tajam” restricts the question to sharp price changes. The English asks about price swings without specifying a threshold for their size or speed.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Ketika harga bitcoin berfluktuasi, apakah jumlah yang berulang dalam kiriman bitcoin tetap sama jika diukur dalam dolar AS atau dalam bitcoin?
- **F46** (critical, segment 39): “Bertahannya nilai dolar AS” reads as the U.S. dollar itself retaining its value. The English refers to a bitcoin amount retaining its value when measured in dollars.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Nilai yang tetap sama jika diukur dalam dolar AS tidak menunjukkan bahwa ada orang yang berpikir tentang nilai dengan dolar AS sebagai acuan.
- **F47** (critical, segment 68): “Biaya transaksi untuk membelanjakan masing-masing” can be read as the full fee for a transaction spending each coin. The comparison is between the fee attributable to including one coin in a transaction and the amount of bitcoin that coin contains.  
  Proposed fix: Dalam model dengan satu tarif biaya tetap, jika tanda tangan baru yang paling ringan digunakan, biaya untuk memasukkan masing-masing dari hampir separuh koin Bitcoin—semuanya bernilai sangat kecil—ke dalam transaksi akan melebihi jumlah bitcoin yang termuat dalam koin tersebut.
- **F48** (critical, segment 70): “Jika tanda tangan baru digunakan” narrows what the study cannot tell about behavior to what people would do after adoption. The English does not condition that limitation on adoption; it also leaves open what people would do about adoption itself.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> apa yang akan dilakukan orang, siapa pemilik koin tersebut, atau bagaimana biaya akan berubah dalam skenario yang dimodelkan.
