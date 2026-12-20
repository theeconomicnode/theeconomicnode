# Translation review: /id/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `ba79a57870a4939ba52f36d9f24522f94fc240b392e6916a0a743998f1643efe`; 37542 tokens in, 9080 out; about $0.08.

## Verdict

Only after the fixes below. The title and search description need to state the two findings clearly, and several passages need to clarify what was counted, what was corrected, and what the validation could establish.

## Findings

- **F1** (major, segment 1): “total lebih sedikit” does not say what decreased. Read on its own, the title can suggest that there were fewer bitcoin coins in total rather than that less bitcoin moved overall.  
  Proposed fix: Koin bitcoin kecil lebih sering bergerak; secara keseluruhan, lebih sedikit bitcoin yang bergerak
- **F2** (critical, segment 2): “total bitcoin dibelanjakan turun” obscures the overall spending finding, and “peran usia belum pasti” shifts the uncertainty from how much of the decline older coins explain to whether age plays a role at all.  
  Proposed fix: Koin bitcoin kecil (di bawah 0,01 BTC) lebih sering dibelanjakan daripada koin seusia pada 2013–16. Secara keseluruhan, lebih sedikit bitcoin yang dibelanjakan; belum dapat dipastikan seberapa besar penurunan itu disebabkan semata-mata oleh bertambahnya usia koin.
- **F3** (major, segment 20): “Koin yang dibuat selama kuartal itu dikeluarkan” can read as saying that those coins were issued, rather than that they were excluded from the count.  
  Proposed fix: Koin yang dibuat selama kuartal itu tidak ikut dihitung. Jadi, ukuran ini hanya mencakup bitcoin yang sudah ada, bukan seluruh pergerakan bitcoin.
- **F4** (major, segment 26): The standalone alt text introduces an unnamed “periode acuan,” and “Koin di bawah 0,01 BTC berada di atas nol” makes the coins, rather than the difference in spending rates, sound like the quantity above zero.  
  Proposed fix: Grafik garis pembelanjaan koin bitcoin, 2014 hingga 2026: untuk setiap kelompok ukuran, grafik menunjukkan selisih jumlah pembelanjaan per koin per tahun dibandingkan dengan koin seusia pada 2013–16. Selisih untuk koin di bawah 0,01 BTC positif sejak 2018 dan sekitar +0,18 pembelanjaan per koin per tahun pada 2023–25; untuk koin yang lebih besar, selisihnya mendekati nol atau berada di bawahnya.
- **F5** (major, segment 31): The standalone alt text introduces an unnamed “periode acuan,” and “Koin di bawah 0,01 BTC berada di atas nol” makes the coins, rather than the difference in spending rates, sound like the quantity above zero.  
  Proposed fix: Grafik garis pembelanjaan koin bitcoin, 2014 hingga 2026: untuk setiap kelompok ukuran, grafik menunjukkan selisih jumlah pembelanjaan per koin per tahun dibandingkan dengan koin seusia pada 2013–16. Selisih untuk koin di bawah 0,01 BTC positif sejak 2018 dan sekitar +0,18 pembelanjaan per koin per tahun pada 2023–25; untuk koin yang lebih besar, selisihnya mendekati nol atau berada di bawahnya.
- **F6** (major, segment 38): “di atas residu yang lebih tinggi di antara dua ukuran lainnya” introduces an unexplained technical term in the article and obscures what the +0,22 compares: the small-coin spending difference versus the higher of the two other groups’ differences.  
  Proposed fix: (selisih untuk koin kecil melampaui selisih tertinggi di antara dua kelompok ukuran lainnya sebesar +0,22 pembelanjaan per koin per tahun, dengan rentang +0,14 hingga +0,33)
- **F7** (major, segment 43): “memegang 21% nilai” leaves the denominator unclear in standalone alt text headed “Pembelanjaan koin bitcoin.” The percentages are shares of bitcoin held in the existing coins counted, not shares of spending.  
  Proposed fix: Grafik area bertumpuk yang menunjukkan porsi bitcoin dalam koin yang sudah ada menurut kelompok usia, 2012 hingga 2026. Koin sebesar 1.000 sats atau lebih dihitung pada awal setiap kuartal. Koin berusia empat tahun atau lebih mencakup 21% dari total bitcoin dalam koin yang dihitung pada 2016 dan 39% pada 2025.
- **F8** (major, segment 51): “memegang 21% nilai” leaves the denominator unclear in standalone alt text headed “Pembelanjaan koin bitcoin.” The percentages are shares of bitcoin held in the existing coins counted, not shares of spending.  
  Proposed fix: Grafik area bertumpuk yang menunjukkan porsi bitcoin dalam koin yang sudah ada menurut kelompok usia, 2012 hingga 2026. Koin sebesar 1.000 sats atau lebih dihitung pada awal setiap kuartal. Koin berusia empat tahun atau lebih mencakup 21% dari total bitcoin dalam koin yang dihitung pada 2016 dan 39% pada 2025.
- **F9** (major, segment 61): “seberapa besar bagian ini” introduces an unspecified portion. The two comparisons concern how much of the observed slowdown can be explained by older coins alone.  
  Proposed fix: Untuk mengetahui seberapa besar perlambatan ini dapat dijelaskan hanya oleh bertambahnya usia koin, kami membuat dua perbandingan.
- **F10** (critical, segment 141): “Diuji pada paruh pertama 2027” can mean that the test will be conducted during that half-year. The English specifies the period the previously unseen test data would come from.  
  Proposed fix: Jika diuji menggunakan data dari paruh pertama 2027 yang belum dilihat siapa pun, apakah koin yang lebih tua menjelaskan setidaknya separuh perlambatan?
- **F11** (major, segment 153): “menempatkan pembuatan koin” obscures what was only accurate to about a week: the estimated time of each coin’s creation.  
  Proposed fix: Pada analisis pertama, waktu pembuatan koin hanya diperkirakan dengan ketelitian sekitar satu minggu.
- **F12** (major, segment 177): “pendamping yang dihasilkan dengan loader yang sudah diperbaiki dengan mengurangkannya menghasilkan” leaves it unclear what was deducted and which version produced the listed estimates.  
  Proposed fix: Versi pendamping, yang menggunakan loader yang telah diperbaiki untuk mengurangi stok sebesar jumlah BTC yang sudah dibelanjakan pada 2009, menghasilkan H1 0,542 (0,389–0,955), H2 0,815 (0,673–0,986), dan H3(a) +0,128 (0,052–0,213), tanpa mengubah putusan apa pun; keluaran yang dibekukan tetap disimpan sebagaimana diterbitkan.
- **F13** (major, segment 179): “ambang yang dipilih dengan estimasi itu terlihat” obscures the disclosure that the threshold was chosen with knowledge of the exploratory estimates, not independently of them.  
  Proposed fix: Jadi, lolosnya H3 menunjukkan bahwa estimasi tetap berada di atas ambang yang dipilih dengan mengetahui estimasi eksploratif tersebut; ambang itu tidak ditetapkan secara independen dari estimasi tersebut.
- **F14** (major, segment 182): “menurut tinggi” leaves the ordering variable unnamed, and “kesalahan loader 2009” can date the loader or its error to 2009 rather than identify 2009 as the year of the omitted spends.  
  Proposed fix: Batas kuartal ditentukan dari waktu pada header blok, yang urutannya tidak selalu mengikuti urutan tinggi blok, dan output sebelumnya yang hilang dilewati, bukan dihitung. Total stok tidak diperiksa terhadap penerbitan pada setiap awal kuartal; pemeriksaan itu, yang dilakukan setelah terbit, menemukan bahwa loader tidak mengurangkan pembelanjaan yang terjadi pada 2009.
- **F15** (major, segment 214): “output berputar cepat” can imply that the same output circulated repeatedly. The bias came from counting newly created outputs that were spent soon after creation.  
  Proposed fix: Dengan proksi pada analisis pertama, angka untuk periode yang sama adalah 1,85 dan 1,06: proksi itu membuat angkanya kira-kira dua kali lipat karena ikut menghitung output yang dibuat tepat setelah awal setiap kuartal dan segera dibelanjakan.
- **F16** (critical, segment 227): “pemeriksaan snapshot tidak menetapkan keanggotaan output dalam kuartal” says the check does not assign outputs to quarters. The disclosed limitation is that the check cannot verify the quarter assignments.  
  Proposed fix: bahwa pemeriksaan snapshot tidak dapat memastikan apakah setiap output telah dimasukkan ke kuartal yang tepat
- **F17** (major, segment 248): “kesalahan loader 2009” can be read as an error dating from 2009. The year refers to the spending that the loader failed to deduct.  
  Proposed fix: Selesai (13 Desember 2026): keduanya menemukan bahwa loader tidak mengurangkan pembelanjaan yang terjadi pada 2009; masing-masing melaporkan 9 dan 6 temuan; tanggapan diterbitkan; kesalahan dikoreksi pada versi 2.1.

## Could not verify

- Segment 139: The English “do fee conditions change when they move?” can ask whether fee conditions affect the timing of coin movement or whether fee conditions themselves change when coins move. The Indonesian chooses the first reading.
- Segment 192: The English wording appears to reverse the direction of the change between the two methods. The Indonesian assigns 0,74 to the bin-start proxy and 0,54 to exact quarter-start counting, consistent with segments 195–199.
