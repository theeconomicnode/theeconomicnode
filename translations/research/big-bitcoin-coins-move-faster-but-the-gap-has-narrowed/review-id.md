# Translation review: /id/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `25e8801c44a93f3d9a595ba94a94055fca9d0341e3e5a071522faade33dc8767`; 38973 tokens in, 8762 out; about $0.08.

## Verdict

Only after the fixes below. The title and description need to say that the study measures how often coins move, not how fast a transfer happens. The chart text also needs to distinguish the two size thresholds in the spending comparison, and the technical definitions need to make clear what the 0,003% figure refers to.

## Findings

- **F1** (major, segment 1): “Koin bitcoin besar lebih cepat” says large coins are faster without saying what they do. As a standalone title, it can suggest faster transaction processing rather than more frequent coin movement.  
  Proposed fix: Koin bitcoin besar lebih sering berpindah, tetapi selisih frekuensinya menyempit
- **F2** (critical, segment 2): “Memprediksi geraknya” drops “how often,” changing what coin size is being tested as a predictor of. “Berputar” then leaves the reader without a clear reference for the 54-fold and 6,5-fold comparisons.  
  Proposed fix: Apakah ukuran koin bitcoin dapat memprediksi seberapa sering koin itu berpindah? Pada 2014–2025, koin besar berpindah jauh lebih sering daripada koin kecil, tetapi perbandingan frekuensinya turun dari sekitar 54 kali lipat menjadi 6,5 kali lipat pada 2023–25.
- **F3** (major, segment 4): “Koin bitcoin besar lebih cepat” leaves out the action and can be read as a claim about transfer speed rather than frequency of movement.  
  Proposed fix: Koin bitcoin besar lebih sering berpindah, tetapi selisih frekuensinya menyempit
- **F4** (major, segment 76): “Tetapi seberapa lebih sering itu berubah sangat besar” obscures the main finding: what changed substantially was how much more often large coins were spent relative to small ones, not simply how often large coins were spent.  
  Proposed fix: Namun, perbandingan laju perputaran koin besar dan koin kecil berubah banyak, sehingga kesenjangan antarukuran itu bukan ciri tetap sistem ini.
- **F5** (critical, segment 80): In “koin 100 BTC atau lebih yang berasal dari koin 10.000 BTC atau lebih,” the relative clause can describe the origin of the coins. The chart measures the share of spending from the 100 BTC-or-more group attributable to the 10.000 BTC-or-more subset.  
  Proposed fix: Dari seluruh bitcoin yang dibelanjakan dari koin 100 BTC atau lebih, porsi yang disumbangkan oleh koin 10.000 BTC atau lebih, beserta usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan
- **F6** (critical, segment 81): “Koin 100+ BTC yang berasal dari koin 10.000 BTC atau lebih” can make the percentages sound like a measure of where the coins originated, rather than the share of spent bitcoin attributable to the larger subset.  
  Proposed fix: Diagram kolom pembelanjaan koin Bitcoin menurut ukuran: dari seluruh bitcoin yang dibelanjakan dari koin 100 BTC atau lebih, koin 10.000 BTC atau lebih menyumbang 5% pada 2014-19, 54% pada 2020-22, dan 14% pada 2023-25. Usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan berturut-turut 31 hari, 0,7 hari, dan 19 hari.
- **F7** (critical, segment 86): “Koin 100+ BTC yang berasal dari koin 10.000 BTC atau lebih” can make the percentages sound like a measure of where the coins originated, rather than the share of spent bitcoin attributable to the larger subset.  
  Proposed fix: Diagram kolom pembelanjaan koin Bitcoin menurut ukuran: dari seluruh bitcoin yang dibelanjakan dari koin 100 BTC atau lebih, koin 10.000 BTC atau lebih menyumbang 5% pada 2014-19, 54% pada 2020-22, dan 14% pada 2023-25. Usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan berturut-turut 31 hari, 0,7 hari, dan 19 hari.
- **F8** (critical, segment 91): “Koin 100 BTC atau lebih yang berasal dari koin 10.000 BTC atau lebih” can be read as describing coin origins rather than defining the numerator. The second sentence also gives the weighting but does not explicitly say that the number below each column is an average.  
  Proposed fix: <b>Cara membaca:</b> setiap kolom menunjukkan berapa persen dari seluruh bitcoin yang dibelanjakan dari koin 100 BTC atau lebih disumbangkan oleh koin 10.000 BTC atau lebih. Di bawah setiap kolom tercantum usia rata-rata koin 10.000 BTC atau lebih saat dibelanjakan, dengan bobot yang sama untuk setiap koin.
- **F9** (major, segment 98): “Grafik kemiringan” can sound like a chart that plots slopes, rather than one whose lines connect turnover values across periods. The standalone alt text also adds “garis regresi,” where it can explain the fitted comparison in plain language.  
  Proposed fix: Grafik garis perputaran koin Bitcoin menurut ukuran dalam tiga periode, dengan skala logaritmik. Untuk koin 100 BTC atau lebih, perputarannya berturut-turut 43,7, 74,4, dan 16,8 kali per tahun; untuk koin terkecil, 0,66, 0,65, dan 1,95 kali per tahun. Garis-garisnya saling mendekat pada 2023-25. Berdasarkan satu garis tren yang merangkum kedelapan kelompok ukuran pada tiap periode, rasio perputaran koin terbesar terhadap koin terkecil berturut-turut 54 kali, 38 kali, dan 6,5 kali.
- **F10** (major, segment 108): “Grafik kemiringan” can sound like a chart that plots slopes, rather than one whose lines connect turnover values across periods. The standalone alt text also adds “garis regresi,” where it can explain the fitted comparison in plain language.  
  Proposed fix: Grafik garis perputaran koin Bitcoin menurut ukuran dalam tiga periode, dengan skala logaritmik. Untuk koin 100 BTC atau lebih, perputarannya berturut-turut 43,7, 74,4, dan 16,8 kali per tahun; untuk koin terkecil, 0,66, 0,65, dan 1,95 kali per tahun. Garis-garisnya saling mendekat pada 2023-25. Berdasarkan satu garis tren yang merangkum kedelapan kelompok ukuran pada tiap periode, rasio perputaran koin terbesar terhadap koin terkecil berturut-turut 54 kali, 38 kali, dan 6,5 kali.
- **F11** (major, segment 141): “Penggabungan beberapa pembayaran dalam satu transaksi” narrows “batching” to payments. The English names a way of combining sends without classifying those sends as economic payments.  
  Proposed fix: penggabungan beberapa pengiriman dalam satu transaksi (batching)
- **F12** (major, segment 153): “Memberi tahu bahwa uang itu sedang disimpan atau dibelanjakan” turns “tells you whether” into “tells you that.” The question is whether size lets the reader distinguish saving from spending.  
  Proposed fix: Jika Anda tidak menggunakan Bitcoin, pertanyaan yang lebih luas adalah apakah ukuran sepotong uang menunjukkan apakah uang itu disimpan atau dibelanjakan.
- **F13** (critical, segment 247): “Output transaksi yang dapat dibelanjakan sebesar 1.000 sats atau lebih” makes the threshold sound like an amount that can be spent. It is the value of the output itself; being spendable is a separate requirement.  
  Proposed fix: <b>Koin:</b> output transaksi bernilai 1.000 sats atau lebih yang dapat dibelanjakan, dari transaksi apa pun termasuk coinbase.
- **F14** (critical, segment 247): In “stok kelompok 10–100 BTC, yang merupakan 0,003% dari stok kelompok itu,” the relative clause attaches to the stock. The 0,003% is the share of that stock represented by the three unspendable outputs.  
  Proposed fix: Tiga output coinbase awal yang tidak akan pernah dapat dibelanjakan, yakni output genesis dan dua output coinbase duplikat tahun 2010 (total 150 BTC), tetap dihitung dalam stok kelompok 10–100 BTC. Ketiga output itu mencakup 0,003% dari stok kelompok tersebut dan tidak mengubah hasil apa pun.
- **F15** (critical, segment 294): “Gradien melemah” can be read as a finding about the gradient across all eight size groups. H3 tests the weakening of R, the age ratio between the smallest and largest groups.  
  Proposed fix: Didukung (rasio usia R menurun)

## Could not verify

- The rendered charts and linked materials were not provided. The review covers the supplied labels, captions, alt text and link markup, but not chart layout or the contents of linked files.
