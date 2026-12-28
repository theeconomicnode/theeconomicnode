# Translation review: /id/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6e8fc0e90f50f1c297152fafe32dbe3d77709e536b10af83aee1719db4e163bc`; 11934 tokens in, 4382 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish fees allocated to coins from fees paid or borne by people, and to make clear that the bitcoin shares refer to all qualifying coins together. The description also needs its missing English ending before it can be approved.

## Findings

- **F1** (major, segment 1): “Berapa bagian biaya Bitcoin berasal dari koin terkecil?” can be read as asking how many parts the fees have rather than what share comes from the smallest bitcoin coins.  
  Proposed fix: Berapa porsi biaya transaksi yang berasal dari koin bitcoin terkecil?
- **F2** (critical, segment 2): “Dikaitkan dengan sekitar 57% biaya” describes an association rather than an allocation of fees. “Berisi kurang dari setengah persen bitcoin” leaves implicit that the coins together contained that share of all bitcoin in 2025.  
  Proposed fix: Pada 2025, sekitar 57% biaya transaksi Bitcoin dialokasikan ke koin yang masing-masing memuat kurang dari 0,01 bitcoin, meskipun seluruh koin dalam kelompok itu hanya memuat kurang dari setengah persen dari seluruh bitcoin pada tahun tersebut.
- **F3** (major, segment 2): “Bukan siapa pembayarnya” is a standalone fragment that does not translate the visible source, “That shows where”. The English cuts off before the rest of the claim can be checked.  
  Proposed fix: Remove “Bukan siapa pembayarnya” from the draft. Obtain the complete English sentence and translate it before publishing the description.
- **F4** (major, segment 5): “Berapa bagian biaya Bitcoin” can ask for a count of parts rather than the proportion of fees.  
  Proposed fix: Berapa porsi biaya transaksi yang berasal dari koin bitcoin terkecil?
- **F5** (major, segment 6): In “kumpulan transaksi Bitcoin, ditambahkan sekitar setiap sepuluh menit”, it is unclear whether blocks or transactions are added at that interval.  
  Proposed fix: Dua istilah yang digunakan di bawah ini: blok adalah kumpulan transaksi Bitcoin. Satu blok ditambahkan kira-kira setiap sepuluh menit. Koin adalah satu bagian terpisah dari bitcoin yang belum dibelanjakan (dipindahkan).
- **F6** (critical, segment 8): “Dikaitkan dengan” turns the 16% and 57% allocations into associations. “Koin itu berisi kurang dari setengah persen” can also be read as a statement about an individual coin, rather than the combined share of all qualifying coins averaged over each year.  
  Proposed fix: Sekitar 16% biaya pada 2018 dan sekitar 57% biaya pada 2025 dialokasikan ke koin yang masing-masing memuat kurang dari 0,01 bitcoin. Jika dihitung sebagai rata-rata untuk masing-masing tahun, seluruh koin dalam kelompok itu secara bersama-sama memuat kurang dari setengah persen dari seluruh bitcoin.
- **F7** (major, segment 9): “Apa yang tidak ditetapkan” reads as what was not set or prescribed, rather than what the study does not establish.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F8** (critical, segment 10): “Uang siapa yang membayar” makes the money the payer, while “ke mana biaya dikaitkan” obscures the distinction between allocating a fee by coin value and identifying who actually bore it. “Pemegang besar” also leaves unclear that size refers to the amount of bitcoin held.  
  Proposed fix: Ini tentang koin, bukan orang. Bursa, layanan pembayaran, dan pemegang bitcoin dalam jumlah besar juga membelanjakan koin yang masing-masing memuat kurang dari 0,01 bitcoin, sehingga studi ini tidak dapat menentukan milik siapa uang yang digunakan untuk membayar biaya mana pun. Biaya melekat pada transaksi. Karena itu, membagi biaya menurut nilai koin menunjukkan ke koin mana biaya dialokasikan, bukan siapa yang menanggungnya. Studi ini tidak menjelaskan sebabnya.
- **F9** (major, segment 12): “Ke mana biaya jatuh” does not clearly convey a distribution of fees by coin size, and “pemegang kecil” does not say that the holders have small amounts of bitcoin.  
  Proposed fix: Temuan ini menunjukkan bagaimana biaya dialokasikan menurut ukuran koin, bukan bahwa pemegang bitcoin dalam jumlah kecil membayar lebih.
- **F10** (critical, segment 12): “Bukan perkiraan” can exclude estimates of past values as well as forecasts. The English excludes only forecasts.  
  Proposed fix: Ini gambaran masa lalu, bukan prediksi.
- **F11** (critical, segment 13): “Koin kecil menanggung biaya jauh lebih banyak daripada nilainya” makes the coins bear the fees and can be read as saying that the fees exceed the coins’ value. The comparison is between the share of fees allocated to small coins and their share of all bitcoin.  
  Proposed fix: Ditulis berdasarkan studi <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Di jaringan Bitcoin, porsi biaya yang dialokasikan ke koin kecil jauh lebih besar daripada porsi koin kecil dari seluruh bitcoin], 24 Desember 2026.

## Could not verify

- Segment 2: The English description ends at “That shows where”, so the intended final sentence cannot be verified.
- Segment 8: The English does not specify what “in advance” is relative to. It does not say that the five years were selected in advance.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 10, 12, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to make clear that the study allocated shares of transaction fees to coins for the analysis; it did not identify who paid or bore those fees.

- **F12** (critical, segment 2): In the standalone description, “koin di bawah 0,01 bitcoin dialokasikan sekitar 57% biaya Bitcoin” makes the coins sound like what was allocated. The study allocated a share of fees to coins, and the cutoff applies to the value of each coin.  
  Proposed fix: Pada 2025, sekitar 57% dari biaya Bitcoin dialokasikan ke koin yang masing-masing bernilai kurang dari 0,01 bitcoin, meskipun koin-koin tersebut memuat kurang dari setengah persen dari seluruh bitcoin pada tahun itu.
- **F13** (major, segment 8): “Pada tiap dari lima tahun yang diuji sebelumnya” reads as a reference to five previously tested years. It does not clearly convey that the testing was done in advance or that the fee split was calculated for each year.  
  Proposed fix: Untuk masing-masing dari lima tahun yang diuji terlebih dahulu, setiap biaya dibagi di antara koin yang dibelanjakan dalam transaksi terkait, secara proporsional menurut nilai masing-masing koin.
- **F14** (critical, segment 8): “Koin di bawah 0,01 bitcoin dialokasikan sekitar 16% biaya” puts the coins in the grammatical role of what was allocated. The percentages are shares of fees allocated to those coins, not shares of the coins themselves.  
  Proposed fix: Sekitar 16% dari biaya pada 2018 dan sekitar 57% pada 2025 dialokasikan ke koin yang masing-masing bernilai kurang dari 0,01 bitcoin.
- **F15** (critical, segment 9): “Apa yang tidak ditunjukkan” means “What it does not show.” The English sets a higher evidentiary bar: the study may show something relevant without establishing a conclusion.  
  Proposed fix: Apa yang tidak dapat dipastikan dari studi ini
- **F16** (major, segment 10): “Pemegang besar” leaves unclear what makes the holders large, and “uang siapa yang membayar suatu biaya” is a literal construction that obscures the question of whose funds were used to pay any given fee.  
  Proposed fix: Bursa, layanan pembayaran, dan pemegang bitcoin dalam jumlah besar juga membelanjakan koin bernilai kurang dari 0,01 bitcoin, sehingga studi ini tidak dapat menentukan uang siapa yang digunakan untuk membayar biaya mana pun.
- **F17** (major, segment 10): “Sebuah biaya milik sebuah transaksi” sounds like a statement of ownership. The point is that the fee is associated with the transaction as a whole; the split assigns it to coins for the analysis.  
  Proposed fix: Biaya melekat pada transaksi, sehingga membaginya menurut nilai koin menunjukkan ke koin mana biaya dialokasikan, bukan siapa yang menanggungnya.
- **F18** (major, segment 12): “Ke mana biaya jatuh menurut ukuran koin” is an opaque literal rendering that does not plainly convey allocation by coin value. “Bukan sebagai pemegang kecil yang membayar lebih” also fails to express that the result should not be read as a conclusion about people who hold small amounts of bitcoin.  
  Proposed fix: Bacalah hasil ini sebagai gambaran tentang bagaimana biaya dialokasikan menurut nilai koin, bukan sebagai kesimpulan bahwa pemegang bitcoin dalam jumlah kecil membayar lebih.
- **F19** (major, segment 13): “Pemotongan data” suggests cutting or truncating the data rather than selecting or grouping it differently for the analysis.  
  Proposed fix: Ingin hal ini diuji untuk periode lain atau dengan cara lain untuk memilah data?
- **F20** (major, segment 14): “Melakukan analisis satu pertanyaan pada blockchain Bitcoin” can sound as if the analysis itself is performed on-chain. The English describes analyses that use the public Bitcoin blockchain as their data source, with one question per analysis.  
  Proposed fix: Setiap analisis kami membahas satu pertanyaan dengan menggunakan data dari blockchain publik Bitcoin.
- **F21** (major, segment 15): “Lihat ukuran” does not tell readers that the link lists options for the scope of commissioned analyses; “ukuran” can be read as a physical size.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan cakupan analisis dan contoh pertanyaan</a>
