# Translation review: /id/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `426c0de10c98b65c45753c4528e89fb854b1aba549e801e042b7ac4580e62df6`; 38387 tokens in, 10392 out; about $0.09.

## Verdict

Only after the fixes below. The translation changes what several headline and technical figures refer to, leaves out part of the disclosure about the 2009 accounting error, and obscures some distinctions between what was measured and what the evidence can establish.

## Findings

- **F1** (critical, segment 1): “Koin kecil” drops “bitcoin,” and “bitcoin total lebih sedikit” says there is less bitcoin in total, not that less bitcoin moves.  
  Proposed fix: Koin bitcoin kecil lebih sering bergerak; secara keseluruhan lebih sedikit bitcoin yang bergerak
- **F2** (critical, segment 2): “Total yang dibelanjakan turun” does not say that the decline applies to bitcoin overall rather than to the small coins just mentioned. “Peran koin menua belum pasti” makes the role of aging itself sound uncertain; the English leaves its share of the decline unresolved.  
  Proposed fix: Koin bitcoin kecil (di bawah 0,01 BTC) lebih sering dibelanjakan daripada koin seusia pada 2013–16. Secara keseluruhan, lebih sedikit bitcoin yang dibelanjakan; belum dapat dipastikan seberapa besar penurunan itu dijelaskan oleh penuaan koin saja.
- **F3** (critical, segment 12): “Setiap tahun, bitcoin ... turun” can be read as saying the measure fell every year. The comparison is between annual rates in two periods, not a claim of a year-by-year decline.  
  Proposed fix: Porsi nilai koin yang sudah ada yang dibelanjakan per tahun turun dari kira-kira seluruh nilainya pada 2016–17 menjadi sekitar dua pertiga pada 2023–25.
- **F4** (major, segment 17): “Belanja berkurang” reads as less shopping or purchasing, whereas the heading asks about bitcoin spending as measured in the study, whether or not it is a payment.  
  Proposed fix: Pembelanjaan bitcoin berkurang, atau koin menua?
- **F5** (major, segment 18): “Menafsirkannya sebagai orang yang menahan bitcoin mereka” makes the people themselves the interpretation. The report interpreted the low velocity as a sign that people were continuing to hold their bitcoin.  
  Proposed fix: Laporan itu menafsirkan angka tersebut sebagai tanda bahwa orang tetap menyimpan bitcoin mereka.
- **F6** (critical, segment 38): “Data ini tidak dapat membedakan semuanya” leaves open that the data can distinguish some of the proposed explanations. The English says the data cannot tell those explanations apart.  
  Proposed fix: Data ini tidak dapat membedakan penjelasan-penjelasan tersebut.
- **F7** (major, segment 61): “Seberapa besar bagian ini” leaves the object of the comparison unclear: it is the share of the slowdown. “Terus dibelanjakan sesering” also loses the explicit requirement that the rate at each age stay exactly the same in the first comparison.  
  Proposed fix: Untuk melihat seberapa besar perlambatan yang dijelaskan oleh penuaan koin saja, kami membuat dua perbandingan. <b>Pertama, penuaan saja</b> (pertanyaan kedua, tentang koin yang lebih tua): misalkan frekuensi pembelanjaan koin pada tiap usia tetap sama persis seperti pada 2013–16, dan hanya komposisi usia koin yang berubah.
- **F8** (major, segment 64): “Kecepatan perputaran nilai aktual” can be read as turnover of an actual monetary value. The chart shows the observed spending rate for existing coins, measured by bitcoin value rather than coin count.  
  Proposed fix: laju pembelanjaan aktual koin yang sudah ada, diukur berdasarkan nilai bitcoin
- **F9** (major, segment 69): “Kecepatan perputaran nilai aktual” obscures the chart’s measure: the observed spending rate for existing coins, measured by bitcoin value rather than coin count.  
  Proposed fix: laju pembelanjaan aktual koin yang sudah ada, diukur berdasarkan nilai bitcoin
- **F10** (critical, segment 100): “Sehingga setiap total itu melebihi seluruh bitcoin yang pernah dibuat” applies the comparison to every starting total. In this segment, “more than all the bitcoin ever created” modifies the 352,633 bitcoin included in error.  
  Proposed fix: Jadi, setiap total sejak 2010 mencakup 352.633 bitcoin yang tidak lagi ada; jumlah yang keliru dimasukkan itu melebihi seluruh bitcoin yang pernah dibuat.
- **F11** (major, segment 101): “Koin lama dibelanjakan lebih banyak” can suggest that more individual coins were spent. The finding here is about a larger share of older coins’ bitcoin value being spent.  
  Proposed fix: Porsi nilai koin lama yang dibelanjakan lebih besar daripada sebelumnya
- **F12** (major, segment 102): “Koin yang lebih tua kini lebih banyak dibelanjakan” suggests a count of coins, and “memiliki sekitar 2% bitcoinnya dibelanjakan” makes the denominator hard to read. Both percentages refer to the share of the bitcoin value in that age group spent per year.  
  Proposed fix: Ada satu pola lagi yang bersifat deskriptif dan bukan bagian dari uji: porsi nilai koin yang lebih tua yang dibelanjakan kini lebih besar daripada sebelumnya. Untuk koin berusia empat hingga delapan tahun, sekitar 2% dari nilai bitcoinnya dibelanjakan per tahun selama 2013–16 dan sekitar 22% selama 2022–25 (periode ini sedikit berbeda dari periode yang diuji).
- **F13** (major, segment 103): “Koin lama dibelanjakan lebih banyak” can suggest a higher coin count. The chart beneath it measures the share of bitcoin value spent.  
  Proposed fix: Porsi nilai koin lama yang dibelanjakan lebih besar daripada sebelumnya
- **F14** (major, segment 141): “Diuji pada paruh pertama 2027” can give the date when the test is run rather than the period the test uses. The question is specifically about testing on data not yet seen.  
  Proposed fix: Jika diuji menggunakan data dari paruh pertama 2027, yang belum dilihat siapa pun, apakah koin yang lebih tua menjelaskan setidaknya separuh perlambatan?
- **F15** (critical, segment 178): “Mencakup 352.633 BTC” omits that this amount had already been spent. That is what makes its inclusion in the starting stock an accounting error.  
  Proposed fix: sehingga setiap stok yang diterbitkan sejak 2010 mencakup 352.633 BTC yang sudah dibelanjakan dan melebihi jumlah BTC yang seharusnya telah diterbitkan menurut jadwal
- **F16** (critical, segment 180): “Ambang ditetapkan setelah ... terlihat ... terhadap ambang” obscures which figures are exploratory estimates and which are the thresholds chosen after seeing them. “Dengan estimasi itu terlihat” also obscures the disclosure that those estimates informed the choice of threshold.  
  Proposed fix: Sebagaimana diungkapkan dalam protokol itu sendiri, setelah melihat estimasi eksploratif sekitar 0,7, 0,85, dan +0,18, kami menetapkan ambang pembanding masing-masing sebesar 0,5, 0,75, dan +0,05. Jadi, lolosnya H3 menunjukkan bahwa estimasinya tetap di atas ambang yang dipilih dengan memperhatikan estimasi yang telah dilihat; ambang itu tidak independen dari estimasi tersebut.
- **F17** (major, segment 183): “Kesalahan loader 2009” can identify the loader as a 2009 loader. The year refers to the spends the loader failed to deduct.  
  Proposed fix: pemeriksaan itu, yang dilakukan setelah terbit, menemukan bahwa loader tidak mengurangkan pembelanjaan yang terjadi pada 2009
- **F18** (major, segment 191): “Penurunan kecepatan nilai” does not identify the quantity that fell. The finding concerns the spending rate measured by bitcoin value, not the speed of a change in value.  
  Proposed fix: Penuaan saja memprediksi 0,54 (0,39–0,96) dari penurunan laju pembelanjaan berbasis nilai bitcoin dari 2016–17 ke 2023–25
- **F19** (major, segment 192): “Kecepatan nilai” obscures the measured rate. “Belum terbukti” frames the two classifications in terms of proof rather than whether the evidence establishes either one under the rule.  
  Proposed fix: Dengan komposisi usia 2013–16, laju pembelanjaan berbasis nilai bitcoin pada 2023–25 adalah 0,82 (0,68–0,99) kali laju pada 2016–17; bukti belum dapat memastikan baik “tidak ada penurunan berarti” (setidaknya 0,75) maupun “penurunan berarti”.
- **F20** (major, segment 193): “Porsi penuaan” can mean the fraction of coins that aged, rather than the share of the slowdown attributed to aging. “Hasil nilai” also fails to distinguish the value-based result from the count-based result.  
  Proposed fix: menggeser porsi perlambatan yang dijelaskan oleh penuaan koin dari 0,74 (didukung) ke 0,54 (belum terselesaikan): penafsiran ekonomi atas hasil berbasis nilai bitcoin bergantung pada pilihan pengukuran ini
- **F21** (major, segment 198): “Penurunan kecepatan nilai” does not say that H1 concerns a fall in the spending rate measured by bitcoin value.  
  Proposed fix: H1: porsi penurunan laju pembelanjaan berbasis nilai bitcoin dari 2016–17 → 2023–25 yang diprediksi oleh penuaan saja.
- **F22** (major, segment 201): “Kecepatan nilai komposisi tetap” can be read as a rate of change in value. The ratio is between value-based spending rates calculated with a fixed age mix.  
  Proposed fix: H2: laju pembelanjaan berbasis nilai bitcoin dengan komposisi usia tetap, 2023–25 ÷ 2016–17.
- **F23** (major, segment 207): “Kecepatan nilai” leaves the table's metric unidentified: it lists spending rates based on bitcoin value.  
  Proposed fix: Laju pembelanjaan berbasis nilai bitcoin menurut periode (awal kuartal yang tepat)
- **F24** (major, segment 215): “Paparannya” does not identify the observation period used to calculate the rate, and “output berputar cepat” can suggest the same output circulates repeatedly. The issue is that newly created outputs were counted and then spent soon after creation.  
  Proposed fix: Replace “paparannya kini berakhir” with “periode pengamatan yang digunakan untuk menghitung laju itu kini berakhir”; replace “yang mengakhiri paparan pada 6 Desember” with “yang menggunakan periode pengamatan hingga 6 Desember”; replace “proksi itu kira-kira menggandakan levelnya dengan menghitung output berputar cepat yang dibuat tepat setelah setiap awal kuartal” with “proksi itu kira-kira menggandakan laju tersebut karena memasukkan output yang dibuat tepat setelah awal setiap kuartal dan segera dibelanjakan”.
- **F25** (major, segment 217): “Kuartal pertama dipisah” sounds like a calendar quarter is separated, which is particularly misleading in a study organized around calendar quarters. Here the rule separates coins in their first three months of age.  
  Proposed fix: Kelompok usia {koin berusia di bawah 3 bulan dipisahkan sebagai kelompok tersendiri (utama: di bawah 3 bulan, 3–12 bulan, 1–2, 2–4, 4–8, 8+ tahun)
- **F26** (major, segment 222): “Menskalakannya dengan waktu bin” does not say what is scaled and can imply the timestamp itself is the scaling factor. The timestamp sets the endpoint of the exposure period used to scale the last quarter’s rate.  
  Proposed fix: <b>Kuartal terakhir:</b> untuk menghitung laju kuartal terakhir, uji yang dibekukan menggunakan lama periode pengamatan hingga waktu bin 1.000 blok terakhir (6 Desember 2026), meskipun pembelanjaan dicatat hingga 11 Desember; grafik dan baris 2026 di atas menggunakan 11 Desember (versi 2.1). 2026 bersifat deskriptif.
- **F27** (critical, segment 228): “Mencakup 352.633 BTC (2.887 output)” omits that the amount and outputs included in the stock had already been spent.  
  Proposed fix: sehingga setiap stok yang diterbitkan sejak 2010 mencakup 352.633 BTC (2.887 output) yang sudah dibelanjakan dan melebihi jumlah BTC yang seharusnya telah diterbitkan menurut jadwal
- **F28** (major, segment 249): “Kesalahan loader 2009” can be read as a fault in a loader dating from 2009. The date identifies the spends that were not deducted.  
  Proposed fix: keduanya menemukan bahwa loader tidak mengurangkan pembelanjaan yang terjadi pada 2009
- **F29** (major, segment 254): “Pendamping yang dihasilkan dengan loader yang sudah diperbaiki” does not identify the companion as a separate version of the data. This list distinguishes that dataset and its output from the corrected output and the archived first run.  
  Proposed fix: versi data pendamping yang dibuat dengan loader yang telah diperbaiki (pembelanjaan yang terjadi pada 2009 dikurangkan; versi 2.1), beserta keluarannya
- **F30** (critical, segment 289): “Mencakup 352.633 BTC” drops “already spent” from the published description of the correction. Without that qualifier, it is unclear why those bitcoin had to be removed.  
  Proposed fix: sehingga setiap stok yang diterbitkan sejak 2010 mencakup 352.633 BTC yang sudah dibelanjakan dan melebihi jumlah BTC yang seharusnya telah diterbitkan menurut jadwal
- **F31** (major, segment 290): “Kecepatan nilai deskriptif 2026” leaves unclear what the corrected 0,66 and 0,65 figures measure. They are descriptive spending rates based on bitcoin value.  
  Proposed fix: laju pembelanjaan berbasis nilai bitcoin untuk 2026 (deskriptif) 0,66 -&gt; 0,65
- **F32** (critical, segment 301): “Secara keseluruhan bitcoin lebih jarang bergerak” changes the quoted headline’s overall result to a claim about frequency. The English contrasts more frequent movement of small coins with less bitcoin moving overall.  
  Proposed fix: [Koin kecil lebih sering bergerak, sementara secara keseluruhan lebih sedikit bitcoin yang bergerak]
- **F33** (major, segment 317): “Lamanya seseorang memegangnya” can refer to holding that particular coin, rather than to how long a person held bitcoin. The latter is the limitation being preserved in the reader question.  
  Proposed fix: usia koin bukanlah lamanya seseorang menyimpan bitcoin
- **F34** (critical, segment 322): “Dibangun ulang byte demi byte” describes how rebuilding is done. “Rebuilds byte for byte” claims that the rebuilt output is byte-for-byte identical.  
  Proposed fix: dan setiap keluaran dapat dihasilkan ulang dengan hasil yang identik hingga ke setiap byte.

## Could not verify

- The rendered chart images and labels shown only inside the images were not supplied; the review covers the chart text and alt text in the segments.
- In segment 139, the English “do fee conditions change when they move?” can ask whether fees affect when coins move or whether fee conditions change at the time of movement. The Indonesian takes the first reading, which fits the surrounding discussion.
- In segment 167, the supplied text does not establish whether the linked wording is the methods note’s formal English title or a descriptive link label. The glossary requires the English title to be retained if it is a title citation.
- The intended direction of the dating comparison in segment 193 could not be verified: its English associates the bin-start choice with the move from 0.74 to 0.54, while segments 99, 152 and 274 associate the decrease with replacing the proxy. The proposed fix preserves segment 193’s stated direction.
