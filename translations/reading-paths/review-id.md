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

Segments [29, 33, 35, 42, 44, 50, 51, 56, 57, 59, 60, 61, 63, 64, 65, 66, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed segments need to make the comparison groups explicit, preserve what the fee-rate study measured, and avoid overstating either the spending pattern under investigation or the effect of new signatures on fees.

- **F32** (critical, segment 33): “Porsi koin bernilai menengah … lebih dari empat kali porsi koin bernilai sangat kecil …” can be read as comparing two shares of all coins spent alone. The English compares how often the lock was visible within each size group.  
  Proposed fix: Di jaringan Bitcoin pada 2017–25, dari koin bernilai menengah yang dibelanjakan tanpa koin lain dalam transaksi yang sama, persentase yang memperlihatkan pengunci yang mencantumkan beberapa kunci lebih dari empat kali persentase yang memperlihatkan pengunci seperti itu di antara koin bernilai sangat kecil yang juga dibelanjakan sendiri. Sebagian pengunci seperti itu mungkin tersembunyi.
- **F33** (major, segment 50): “Blok ditambahkan lebih lambat” can refer to how long it took to add a block, rather than the pace at which blocks arrived. “Pada tarif yang rendah” also describes low rates generally rather than the low end of the fee-rate range.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menunjukkan bahwa dari 2016 sampai 2024, tarif biaya cenderung lebih tinggi dalam periode dua minggu ketika jeda antarblok lebih panjang daripada pada periode sebelumnya, dengan persentase kenaikan terbesar di bagian terbawah kisaran tarif.
- **F34** (major, segment 57): “Luar biasa sering” means extraordinarily often. The English asks whether spending was more frequent than usual, not whether the difference was extraordinary.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji pertanyaan berikut: Apakah bitcoin dibelanjakan lebih sering daripada biasanya satu jam setelah tercatat masuk, dan apakah pola itu bertahan?
- **F35** (critical, segment 66): “Bagaimana biaya akan berubah” assumes that fees would change if the new signatures were used. The English leaves the response unknown, including whether there would be any change.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> apa yang akan dilakukan orang jika tanda tangan baru digunakan, siapa pemilik koin, atau apa dampak penggunaan tanda tangan baru terhadap biaya.

## Minimal-diff review, 2026-12-28

Segments [10, 21, 29, 33, 35, 36, 42, 44, 49, 50, 51, 53, 56, 57, 59, 60, 61, 63, 64, 65, 66, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to distinguish individual amounts from the total supply, keep the reported fee comparison tied to recorded bitcoin value, and preserve the limits of what the studies show.

- **F36** (major, segment 10): In this standalone link, “jumlah bitcoin ditetapkan” can sound like a question about how the total supply is fixed. The English asks which currency is used to set individual amounts expressed in bitcoin.  
  Proposed fix: <a href="#dollars">Dalam mata uang apa jumlah yang dinyatakan dalam bitcoin ditetapkan?</a>
- **F37** (major, segment 21): “Ukuran langkah” and “langkah yang lebih halus” do not tell a standalone reader that the comparison uses two rounding intervals, with the second interval smaller than the first.  
  Proposed fix: Pada 2025, jumlah bulat dalam dolar lebih sering ditemukan daripada jumlah bulat dalam bitcoin pada satu interval pembulatan, tetapi lebih jarang ditemukan pada interval yang lebih kecil.
- **F38** (major, segment 33): “Terlihat memiliki pengunci yang mencantumkan beberapa kunci” can read as an apparent feature of a physical lock. The comparison is based on which transaction records visibly listed several keys in the conditions for spending a coin.  
  Proposed fix: Pada 2017–25 di jaringan Bitcoin, di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, proporsi koin bernilai menengah dengan catatan yang memperlihatkan syarat untuk membelanjakan koin itu dan mencantumkan beberapa kunci lebih dari empat kali proporsi koin bernilai sangat kecil dengan ciri tersebut; sebagian syarat seperti itu mungkin tersembunyi.
- **F39** (critical, segment 35): “Tidak menunjukkan kekayaan siapa pun” says that a coin's value gives no indication of anyone's wealth. The English makes the narrower point that the value of one coin is not itself someone's wealth.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Nilai satu koin tidak dapat disamakan dengan kekayaan seseorang, dan penguncinya bukan ukuran tingkat keamanan koin tersebut saat itu.
- **F40** (major, segment 36): As a standalone heading, “jumlah bitcoin ditetapkan” can be read as referring to the fixed total supply rather than to the currency used to set individual amounts.  
  Proposed fix: Dalam mata uang apa jumlah yang dinyatakan dalam bitcoin ditetapkan?
- **F41** (major, segment 53): “Setiap pembelanjaan” ordinarily suggests a purchase or expenditure. Here a spend means a recorded movement of bitcoin, not necessarily a payment.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menunjukkan seberapa sering koin kecil dibelanjakan (dipindahkan). Setiap kali koin dibelanjakan, ada biaya, tetapi studi ini tidak mengukur biaya.
- **F42** (critical, segment 57): “Luar biasa sering” turns a comparison with usual frequency into an intensifier meaning extraordinarily often. The question also asks whether that frequency pattern persisted, which “apakah itu bertahan?” leaves unclear.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji apakah bitcoin dibelanjakan lebih sering daripada biasanya satu jam setelah tercatat masuk dan apakah pola itu bertahan.
- **F43** (critical, segment 60): “Total bitcoin yang dipegang” makes the denominator sound like bitcoin known to be held by people. The ratio compares the assigned fee share with the share of recorded bitcoin value contained in those coins, not with identified holdings.  
  Proposed fix: Di jaringan Bitcoin, dalam lima tahun yang diuji dalam rentang 2018–25, porsi biaya yang dialokasikan ke koin bernilai kurang dari 0,01 bitcoin sekitar 60 hingga 140 kali porsi nilai koin-koin itu dari jumlah bitcoin secara keseluruhan.
- **F44** (critical, segment 64): “Biaya untuk membelanjakan” leaves the result open to being read as a comparison with the total cost of spending. The English says that transaction fees alone would exceed the value of the affected coins under the model's fixed fee price.  
  Proposed fix: Dalam model dengan satu tarif biaya tetap, jika tanda tangan baru yang paling sedikit memerlukan ruang digunakan, biaya transaksi untuk membelanjakan masing-masing dari hampir separuh koin Bitcoin—semuanya bernilai sangat kecil—akan melebihi nilai koin tersebut.
- **F45** (critical, segment 66): “Bagaimana biaya akan berubah” takes a change in fees for granted. The English leaves the fee response open, including whether fees would change at all.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> apa yang akan dilakukan orang jika tanda tangan baru digunakan, siapa pemilik koin, atau apa yang akan terjadi pada biaya jika tanda tangan itu digunakan.
