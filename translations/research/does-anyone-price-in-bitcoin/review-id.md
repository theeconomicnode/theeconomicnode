# Translation review: /id/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `314981e7dab43066c3d00e63a018a4ff51ce4caa718fdf7c15006439836a4340`; 38270 tokens in, 9161 out; about $0.08.

## Verdict

Only after the fixes below. The translation is not ready to publish as labelled: several passages blur the distinction between measured round amounts and deliberate rounding, and some descriptions of the tests obscure what was checked or how strongly the results support the predictions.

## Findings

- **F1** (major, segment 2): In the standalone description, “prediksi yang dibekukan” can suggest that the predictions were put on hold, rather than fixed before the data were opened and then tested.  
  Proposed fix: Dalam satuan mana jumlah bitcoin bernilai kecil kini tampak bulat: dolar atau bitcoin? Kami memeriksa setiap blok Bitcoin sejak 2010 untuk menguji prediksi yang sudah ditetapkan sebelum data dibuka dan tidak diubah saat pengujian.
- **F2** (major, segment 8): “Satuan bulat utama bitcoin” sounds like a denomination of bitcoin, rather than the study’s main criterion for counting an amount as round. That distinction matters when the finding is read on its own.  
  Proposed fix: <b>Jumlah kecil yang tercatat di jaringan Bitcoin kini lebih sering bulat dalam dolar daripada bulat menurut patokan utama untuk bitcoin, yaitu kelipatan 10.000 sats (0,0001 BTC). Ini terutama karena jumlah yang bulat dalam bitcoin menjadi jauh lebih jarang.</b>
- **F3** (major, segment 11): “Yang membayarkan satu atau dua jumlah” makes the definition of a simple transaction sound like a count of payments. The English counts the amounts a transaction produces, which can include change.  
  Proposed fix: dalam transaksi sederhana (yang menghasilkan satu atau dua output, yaitu koin yang dibuat oleh transaksi)
- **F4** (major, segment 13): “Data menunjukkan perbedaan pembulatan” can mean that the data show different rounding methods. The observed difference is in how often amounts are round in each unit.  
  Proposed fix: Data menunjukkan perbedaan frekuensi jumlah yang bulat dalam kedua satuan itu, bukan penyebabnya: data tidak dapat membedakan tabungan, pembayaran, atau perpindahan antarakun.
- **F5** (major, segment 25): In the standalone chart title, “yang kecil condong ke dolar” can suggest a preference for dollars rather than a comparison of how often recorded amounts are round.  
  Proposed fix: Pada output besar Bitcoin, jumlah lebih sering bulat dalam bitcoin daripada dalam dolar; pada output kecil, jumlah lebih sering bulat dalam dolar jika dibandingkan dengan kelipatan 10.000 sats
- **F6** (major, segment 27): “Uji itu lebih mudah dilewati” can mean that the test is easier to skip. The English says large amounts can more easily meet its criterion.  
  Proposed fix: Sebagian pola ini mungkin berasal dari cara kerja uji bitcoin: jumlah besar lebih mudah memenuhi kriterianya (lihat "Bisakah kedua ukuran dibandingkan?").
- **F7** (major, segment 36): “Langkah sat yang tetap” and “tidak dapat melewatinya” leave the reader to guess what the step is and what it means to pass. The number is the fixed increment used to classify amounts as round.  
  Proposed fix: <b>Kelipatan sats yang tetap.</b> Uji bitcoin menggunakan kelipatan tepat 10.000 sats. Seiring kenaikan harga bitcoin, 10.000 sats menjadi bagian yang lebih besar dari nilai pembayaran kecil. Pada tingkat harga 2025, output bernilai di bawah sekitar $10 sama sekali tidak dapat memenuhi kriteria itu. Karena cara uji ini dirancang, kriterianya menjadi lebih ketat bagi output kecil.
- **F8** (major, segment 39): “Pembulatan dolar” in the chart title can be read as an operation performed on dollar amounts. The chart shows when recorded Bitcoin amounts most often look round in dollars.  
  Proposed fix: Jumlah yang tercatat di jaringan Bitcoin paling sering tampak bulat dalam dolar saat harga bitcoin tidak banyak bergerak
- **F9** (critical, segment 76): “Petunjuk yang tidak mendukung dugaan” reduces evidence pointing against bitcoin becoming a unit of account to an absence of supporting evidence.  
  Proposed fix: yang menjadi petunjuk bahwa bitcoin tidak sedang berkembang menjadi satuan hitung
- **F10** (critical, segment 83): “Hampir tidak mendukungnya” means almost no support; “gives that little support” says the support is limited, not nearly absent.  
  Proposed fix: Jika Anda mendengar bahwa harga kini ditetapkan dalam bitcoin, ukuran pembulatan ini hanya memberi sedikit dukungan bagi klaim itu.
- **F11** (major, segment 95): “Jatuh di bawah kisi 10.000 sats” obscures the eligibility constraint, and “bukti penetapan harga ke arah mana pun” can sound like evidence of prices moving up or down rather than evidence of pricing in either currency.  
  Proposed fix: Jumlah pada output kecil bisa kurang dari 10.000 sats sehingga tidak mungkin memenuhi kriteria kelipatan tepat 10.000 sats; jumlah pada output besar tidak pernah berada di bawah batas itu. Blockchain tidak dapat membedakan tabungan dari pembayaran atau perpindahan antarakun. Jadi kami tidak menafsirkan temuan ini sebagai bukti bahwa harga ditetapkan dalam salah satu dari kedua mata uang tersebut.
- **F12** (major, segment 100): “Dikembangkan oleh” suggests authorship rather than a later study building on this work. The bracketed “dibulatkan ke mata uang apa” also suggests an active rounding or conversion operation.  
  Proposed fix: <b>Studi lanjutan yang berangkat dari studi ini:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to?</a> [Dalam mata uang apa jumlah bitcoin tampak bulat?].
- **F13** (critical, segment 115): “Prediksi terbukti, dalam bentuk yang lebih sempit” reads as proof of the predictions in a different form. The predictions held only within a narrower scope in the specified check, which was not an independent confirmation.  
  Proposed fix: <b>Prediksi terbukti sesuai dengan hasil pemeriksaan, tetapi hanya dalam cakupan yang lebih sempit: pemeriksaan yang ditetapkan sebelumnya pada data yang sudah dieksplorasi.</b>
- **F14** (critical, segment 119): The bare label “Terbukti” can present what held in a specific check as proved outright. The label needs to tie the result to the predictions and the check.  
  Proposed fix: <b>Prediksi terbukti sesuai dengan hasil pemeriksaan yang ditetapkan sebelumnya:</b>
- **F15** (critical, segment 121): “Uji bitcoin yang lebih halus tidak” leaves the test itself as the thing that did not hold. It was the prediction of a dollar lead at the finer criterion that did not hold, not the test that failed to run or function.  
  Proposed fix: <b>Mengapa "lebih sempit":</b> tabel hasil protokol memberikan label itu ketika peralihan keunggulan pada ukuran utama dan penurunan sesuai dengan prediksi, tetapi prediksi bahwa dolar unggul pada uji dengan kelipatan sats yang lebih kecil tidak terbukti.
- **F16** (critical, segment 136): “Tidak ada yang memisahkannya” can imply that no one separated change outputs, rather than that the data do not distinguish them from other outputs.  
  Proposed fix: Output kembalian ikut dihitung karena data ini tidak membedakannya dari output lain.
- **F17** (major, segment 151): “Relatif terhadap absolut” reads as “relative to the absolute,” not as a contrast between two criteria. “Di atas kisi” and “tidak dapat melewatinya” also obscure the difference between being large enough to qualify and actually being an exact multiple.  
  Proposed fix: <b>Kriteria relatif dan kriteria absolut.</b> Uji dolar bersifat relatif: selisihnya paling banyak 1% dari angka bulat, sehingga kriterianya sama ketat untuk jumlah berapa pun. Uji bitcoin bersifat absolut: jumlahnya harus merupakan kelipatan tepat 10.000 sats. Output di bawah 10.000 sats (sekitar $10 jika harga bitcoin $100.000) sama sekali tidak dapat memenuhi kriteria itu. Seiring kenaikan harga, semakin banyak output kecil yang nilainya kurang dari 10.000 sats. Untuk jumlah yang mencapai batas tersebut, apakah jumlah itu merupakan kelipatan tepat bergantung pada sebaran jumlah, bukan semata-mata pada besarnya.
- **F18** (major, segment 153): “Dompet dengan input fiat” can mean wallets that receive fiat funds. The mechanism is a wallet interface that lets users enter an amount in fiat, even though the resulting output is in bitcoin.  
  Proposed fix: Dompet yang memungkinkan pengguna memasukkan jumlah dalam mata uang fiat dan penarikan dengan opsi "beli $X" dapat menghasilkan output yang bulat dalam dolar tanpa mencerminkan harga apa pun.
- **F19** (critical, segment 154): “Porsi bitcoin mentah dikurangi 0,01% ... dan 0,1%” can be read as a proportional reduction in the raw share. The protocol subtracts those chance shares directly, not those percentages of the raw share.  
  Proposed fix: Koreksi protokol dengan asumsi sebaran seragam mengurangkan porsi yang diperkirakan muncul secara kebetulan dari porsi bitcoin mentah: 0,01% untuk kelipatan 10.000 sats dan 0,1% untuk kelipatan 1.000 sats. Koreksi ini tidak membalikkan hasil apa pun, tetapi mempersempit keunggulan porsi kelipatan 1.000 sats atas porsi dolar pada 2026 menjadi 0,03 poin persentase.
- **F20** (critical, segment 157): “Tidak mengubah uji” reads as saying that the test procedures did not change. The robustness claim is that using the exact ratio did not change any test outcome or ordering.  
  Proposed fix: Memakai rasio yang tepat menurunkan porsi dolar setiap tahun sekitar 0,1 poin persentase (2025: 3,94% menjadi 3,82%), tanpa mengubah hasil uji mana pun atau urutan hasilnya.
- **F21** (major, segment 196): “Interval bootstrap hari 95%” does not clearly attach 95% to the interval, and “10.000 penarikan” can be read as withdrawals rather than resampling draws.  
  Proposed fix: "Seri" berarti interval 95% untuk selisih itu mencakup nol. Interval tersebut dihitung dengan bootstrap yang mengambil sampel ulang hari sebanyak 10.000 kali dengan seed tetap. Ini tidak berarti kedua porsi sama.
- **F22** (major, segment 266): “Serangan banjir” can be read as a literal flood, and “penurunan jumlah bitcoin bulat” can refer to a decline in the quantity of bitcoin rather than to round amounts becoming rarer.  
  Proposed fix: Use “serangan pembanjiran jaringan dengan transaksi pada Juli 2015” and “Temuan kami bahwa jumlah yang bulat dalam bitcoin menjadi lebih jarang sejalan dengan hasil karya itu.”
- **F23** (major, segment 267): “Kisi satoshi yang diskalakan menjadi sekitar $1” can make $1 sound like the value of the whole grid. It is the value of the increment between grid points at that day’s price.  
  Proposed fix: salah satu aturan mereka mengidentifikasi pembayaran dalam suatu transaksi sebagai output yang jumlahnya merupakan kelipatan suatu langkah dalam satoshi yang setara dengan sekitar $1 pada harga hari itu.
- **F24** (major, segment 268): “Volume riil” can be read as inflation-adjusted volume, rather than economically meaningful volume. “Penarikan dari bursa senilai dolar tertentu” also loses the distinction between a withdrawal whose amount was set in dollars and one that merely has a dollar value.  
  Proposed fix: Use “sekitar 75% volume transaksi yang bermakna secara ekonomi terkait dengan bursa atau perantara serupa” and “jumlah kecil yang bulat dalam dolar mungkin berasal dari penarikan dari bursa dengan jumlah yang ditetapkan dalam dolar, bukan dari harga.”
- **F25** (major, segment 269): “Dibagi menurut bentuk transaksi dan ukuran, di setiap blok sejak 2010” can imply that the comparison or grouping was performed separately for each block. The blocks describe the scope of the data, not a grouping variable.  
  Proposed fix: Kami melakukannya dengan menggunakan data dari setiap blok sejak 2010. Untuk dolar, kami mengurangi porsi yang diperkirakan bulat secara kebetulan, dan kami mengelompokkan output menurut bentuk transaksi dan besar nilainya. Prediksi ditetapkan dan diberi cap waktu sebelum pengujian, dan kami menggunakan pemeriksaan hari tenang untuk menilai pengaruh gejolak harga.

## Could not verify

- The rendered charts and the translated text inside the chart images were not provided; the review covers only the supplied chart text.
- The linked materials were not provided, so their contents and the exact names of folders mentioned in prose could not be verified.
