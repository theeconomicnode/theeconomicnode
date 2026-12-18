# Translation review: /id/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `549a0627a10d958ca8c9dec5c83b4c76297b20eb8ab504bbff6a52662ea5c01c`; 38582 tokens in, 9511 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish amounts that meet a rounding criterion from prices actually set in a currency, state precisely when the dollar lead began to persist, and describe which predictions held without implying that the study proved them.

## Findings

- **F1** (major, segment 8): “Dalam satuan bulat utama bitcoin” makes it sound as though the bitcoin units themselves are round. The comparison uses designated bitcoin increments to classify amounts as round.  
  Proposed fix: <b>Jumlah kecil yang tercatat di jaringan Bitcoin kini lebih sering bulat dalam dolar daripada menurut patokan utama pembulatan dalam bitcoin, terutama karena jumlah yang bulat dalam bitcoin menjadi jauh lebih jarang.</b>
- **F2** (critical, segment 19): “Yang nilai bawaannya yang umum persis 10.000 sats” leaves the referent of the default unclear. It is a common default value for inscription outputs, not a default for Bitcoin or for the data they carry.  
  Proposed fix: Porsi yang bulat dalam bitcoin pada 2023 mungkin tampak lebih tinggi karena output <dfn>inscription</dfn> (koin kecil yang membawa data, seperti gambar, yang ditulis ke dalam Bitcoin). Nilai bawaan yang lazim untuk output jenis ini adalah tepat 10.000 sats.
- **F3** (major, segment 36): “Uji bitcoin adalah langkah tetap” describes the test as a fixed procedural step. The fixed quantity is the interval between amounts that can pass the test.  
  Proposed fix: <b>Jarak tetap antarkelipatan dalam sats.</b> Uji bitcoin memakai jarak tetap sebesar 10.000 sats antarkelipatan. Seiring kenaikan harga bitcoin, jarak itu menjadi bagian yang lebih besar dari nilai pembayaran kecil. Pada tingkat harga tahun 2025, output bernilai kurang dari sekitar $10 sama sekali tidak bisa lolos. Karena cara kerjanya, uji itu menjadi lebih ketat untuk output kecil.
- **F4** (critical, segment 38): “Tahun pembalikan” suggests an outright reversal. Here the pre-set rule dates the start of the lasting dollar lead; it does not identify the first year dollars ever led.  
  Proposed fix: Pemeriksaan hari tenang menemukan bahwa porsi yang bulat dalam dolar berkaitan erat dengan rentang harga harian, tetapi tahun awal keunggulan dolar yang bertahan tidak berubah.
- **F5** (major, segment 58): “Untuk berbelanja” narrows the proposed spending stage to shopping. The essay's claim is about using the money to spend generally.  
  Proposed fix: berargumen bahwa uang berkembang melalui beberapa tahap: mula-mula digunakan untuk menyimpan nilai, lalu untuk melakukan pengeluaran, dan baru setelah itu sebagai satuan untuk menetapkan harga.
- **F6** (critical, segment 59): “Apa yang ditegaskan” asks what is asserted rather than what the evidence establishes. More importantly, “dihargai dalam dolar, atau dalam bitcoin” can mean valued in either currency, whereas the limitation concerns the currency in which prices are actually set.  
  Proposed fix: <b>Apa yang dapat dan tidak dapat disimpulkan dari hasil ini.</b> Buku besar menunjukkan dalam mata uang apa jumlah output tampak bulat. Hal itu konsisten dengan kemungkinan bahwa jumlah tersebut dipilih dalam mata uang itu, tetapi tidak membuktikannya. <b>Tidak ada hasil di sini yang menunjukkan bahwa harga barang atau jasa ditetapkan dalam dolar ataupun dalam bitcoin.</b> Untuk menunjukkannya, diperlukan bukti dari luar rantai, seperti daftar harga pedagang dan pengaturan bawaan dompet.
- **F7** (critical, segment 65): “Kapan dolar mulai unggul?” followed by “menempatkan keunggulan yang bertahan pada 2025” does not clearly say that 2025 dates the onset of the lasting lead, not the first lead or merely a year in which the lead persisted.  
  Proposed fix: Replace the rule sentence with: “Karena itu, aturan yang kami tetapkan sebelumnya menetapkan 2025 sebagai tahun awal keunggulan dolar yang bertahan.”
- **F8** (critical, segment 70): “Menempatkan keunggulan yang bertahan pada 2025” does not explicitly date the start of the lasting lead, which is what the rule determines.  
  Proposed fix: sehingga, menurut aturan yang kami tetapkan sebelumnya, 2025 adalah tahun awal keunggulan dolar yang bertahan.
- **F9** (major, segment 73): “Waktunya sesuai dengan protokol token” can suggest compatibility with token protocols. The evidence is only that the timing of the jumps fits token-related activity; it does not identify token outputs.  
  Proposed fix: Waktu lonjakan itu selaras dengan aktivitas protokol token, tetapi data ini tidak dapat mengidentifikasi output dari protokol tersebut.
- **F10** (critical, segment 76): “Petunjuk yang tidak mendukung dugaan” weakens “pointed against” to a lack of support. The earlier study's result was evidence against the proposed development, not merely an absence of evidence for it.  
  Proposed fix: jumlah bitcoin ditulis dengan presisi yang makin tinggi, suatu petunjuk bahwa bitcoin tidak sedang berkembang menjadi satuan hitung,
- **F11** (critical, segment 77): “Berasal dari ukuran itu sendiri” can be read as referring to the size of the outputs. The open question is how much of the observed difference comes from the way rounding is measured.  
  Proposed fix: Output besar jauh lebih sering bulat dalam bitcoin daripada dalam dolar, tetapi belum diketahui seberapa besar perbedaan itu berasal dari cara pembulatan diukur.
- **F12** (major, segment 94): “Bukti penetapan harga ke arah mana pun” does not clearly identify the two alternatives: pricing in bitcoin and pricing in dollars.  
  Proposed fix: Jadi, kami tidak menafsirkan hasil ini sebagai bukti bahwa harga ditetapkan dalam bitcoin ataupun dalam dolar.
- **F13** (critical, segment 113): “Prediksi terbukti” can read as proof of the predictions themselves. Here “held” means the observed results matched the predictions within the narrower scope of the check. The glossary term “terbukti” needs that scope made explicit.  
  Proposed fix: <span class="label">Hasil riset</span> <b>Prediksi terbukti sesuai dengan hasil pemeriksaan dalam cakupan yang lebih sempit: pemeriksaan yang ditetapkan sebelumnya pada data yang sudah dieksplorasi.</b>
- **F14** (critical, segment 117): The standalone result label “Terbukti” can imply proof rather than agreement with the prediction in the pre-specified check.  
  Proposed fix: <b>Prediksi terbukti sesuai dengan hasil pemeriksaan yang ditetapkan sebelumnya:</b>
- **F15** (critical, segment 118): “Tidak terbukti” can suggest only a lack of proof. The finer comparison went the other way: bitcoin still led, so the predicted dollar lead did not hold.  
  Proposed fix: <b>Prediksi tidak terbukti dalam uji ini:</b> dolar diprediksi unggul pada tingkat 1.000 sats, tetapi pada tingkat itu porsi yang bulat dalam bitcoin justru tetap lebih tinggi.
- **F16** (critical, segment 119): “Uji bitcoin yang lebih halus tidak” makes the test itself the thing that failed to hold. It was the predicted dollar lead that did not hold at the finer level.  
  Proposed fix: <b>Mengapa "lebih sempit":</b> tabel hasil protokol memberikan label itu ketika peralihan ke keunggulan dolar pada perbandingan utama dan penurunan jumlah yang bulat dalam bitcoin sesuai dengan prediksi, tetapi dolar tidak unggul pada tingkat pembulatan bitcoin yang lebih halus.
- **F17** (critical, segment 152): “Porsi bitcoin mentah dikurangi 0,01%” can be read as a relative reduction rather than a subtraction from a share. “Keunggulan jumlah 1.000 sats atas dolar” also risks referring to amounts of exactly 1,000 sats rather than to the share of outputs at the 1,000-sat rounding level.  
  Proposed fix: Koreksi protokol untuk kelipatan sats yang muncul secara kebetulan, dengan asumsi sebaran seragam, mengurangi porsi mentah sebesar 0,01 poin persentase pada tingkat 10.000 sats dan 0,1 poin persentase pada tingkat 1.000 sats. Koreksi itu tidak membalikkan hasil apa pun, tetapi pada 2026 memperkecil keunggulan porsi kelipatan 1.000 sats atas porsi yang bulat dalam dolar menjadi 0,03 poin persentase.
- **F18** (critical, segment 192): “Barang atau jasa dihargai dalam dolar” can refer to valuation rather than price-setting. “Penurunan 10.000 sats” can also be read as a fall of 10,000 sats, rather than a fall in the share of outputs that are exact multiples of 10,000 sats.  
  Proposed fix: Tidak ada hasil di sini yang menunjukkan bahwa harga barang atau jasa ditetapkan dalam dolar. Penurunan porsi output yang merupakan kelipatan tepat 10.000 sats (16,24% pada 2015–19 dibandingkan 2,99% pada 2022–26) bukan bagian dari uji yang dibekukan dan hanya bersifat deskriptif.
- **F19** (major, segment 194): “Interval bootstrap hari 95%” can be misread as using 95% of days. “10.000 penarikan” does not clearly name the resampling operation. The 95% describes the interval, and days are the units resampled.  
  Proposed fix: "Seri" berarti interval 95% untuk selisih, yang dihitung dengan bootstrap pada tingkat hari (10.000 pengambilan sampel ulang dengan seed tetap), mencakup nol; itu tidak berarti kedua porsinya sama. Bootstrap menggunakan tiap hari sebagai satu unit pengambilan sampel ulang, sehingga keterkaitan antarhari yang bersebelahan diabaikan dan intervalnya agak terlalu sempit.
- **F20** (critical, segment 242): “Pada semua hari, bitcoin yang unggul” can be read as saying bitcoin led on every individual day in 2020. The finding is about the yearly comparison when all days are pooled.  
  Proposed fix: Jika hanya hari tenang yang dihitung, dolar unggul pada 2020; jika semua hari digabung, bitcoin yang unggul.
- **F21** (critical, segment 256): “Semua output yang melebihi batas jumlah itu” can be read as a filter on the value of each output. The cap applies to the number of outputs, and the assumption applies to the excess outputs above that count.  
  Proposed fix: Untuk setiap tahun dalam 2022–26, jumlah output kecil dalam transaksi sederhana dibatasi pada tingkat 2022 (60,0 juta per tahun, disesuaikan secara proporsional untuk 343 hari pada 2026). Jika jumlah output melampaui batas itu, output selebihnya diasumsikan tidak bulat dalam bitcoin. Ini memperkecil penyebut untuk tahun-tahun terkini sehingga porsi pada tahun-tahun itu naik.
- **F22** (major, segment 273): “Folder tinjauan” translates the location identifier “reviews”, making the audit materials harder to locate under the name used in the source.  
  Proposed fix: setiap temuan beserta tanggapan kami ada di folder reviews.
- **F23** (critical, segment 334): The revision log says “Terkonfirmasi” was replaced by the unqualified “Terbukti”, which reads as stronger rather than limiting the result to whether the prediction matched the test. The quoted labels should match the scoped labels in the results list.  
  Proposed fix: "Terkonfirmasi" dan "Tidak terkonfirmasi" dalam daftar hasil diganti dengan "Prediksi terbukti sesuai dengan hasil pemeriksaan yang ditetapkan sebelumnya" dan "Prediksi tidak terbukti dalam uji ini";
- **F24** (major, segment 350): “Kutipan dikoreksi” says a quotation was corrected. The correction was to the bibliographic citation, specifically the authors' names.  
  Proposed fix: Sitasi dikoreksi: arXiv 2403.00523 ditulis oleh Hugo Schnoering, Pierre Porthaux, dan Michalis Vazirgiannis, bukan "Kappos et al." seperti yang semula tercantum.

## Could not verify

- In segment 128, the English says “first lead in 2025” but also says dollars were ahead on calm days in 2020–22. The translation reads “first” as the start of the lasting lead, consistent with the rule explained elsewhere on the page.
- The rendered charts, downloadable files, linked pages and archive copies were not supplied. Their contents and the exact on-site folder names could not be checked independently of the supplied text and links.
