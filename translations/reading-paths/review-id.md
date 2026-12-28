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
