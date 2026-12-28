# Translation review: /id/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `22a0cad5309475626ff5e1ecfcb60acb7e2efbd3447c87e3ffee0fafbcc1d789`; 18908 tokens in, 11390 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the title, distinguish locks from keys, and make clear that the study counts coin movements rather than purchases. Several findings and limitations also need more precise wording.

## Findings

- **F1** (major, segment 1): “Koin bitcoin” omits “bigger,” and “kunci multi-kunci” does not distinguish a lock from the keys it names.  
  Proposed fix: Contoh Investigasi Standar: koin Bitcoin yang lebih besar dan pengunci dengan beberapa kunci
- **F2** (major, segment 2): “Studi kami sendiri atas blockchain publik” omits that the study was published. “Investigasi standar” also reads as a generic description rather than the name of the service tier.  
  Proposed fix: Contoh laporan Investigasi Standar: klien bertanya bagaimana koin Bitcoin dikunci menurut ukurannya. Buktinya berasal dari studi kami sendiri atas blockchain publik yang telah diterbitkan.
- **F3** (major, segment 4): “Investigasi standar” reads as an ordinary type of investigation rather than the named Standard tier.  
  Proposed fix: Investigasi Standar · Contoh laporan
- **F4** (major, segment 5): “Memakai kunci multi-kunci” makes it unclear whether the question is about a locking arrangement or a type of key.  
  Proposed fix: Apakah koin Bitcoin yang lebih besar lebih mungkin memiliki pengunci yang mencantumkan beberapa kunci?
- **F5** (major, segment 6): “Laporan klien” can mean a report by the client, and “kunci yang tampak” can mean a visible key rather than the locking arrangement that becomes observable.  
  Proposed fix: Contoh laporan untuk klien tentang hubungan antara ukuran koin (satu keping bitcoin yang terpisah) dan pengunci yang tampak saat koin itu dibelanjakan (dipindahkan), serta bagaimana hubungan itu berubah dari waktu ke waktu.
- **F6** (critical, segment 7): “Pemeringkatan” rules out a ranking, but the disclaimer rules out a rating even if nothing is ranked.  
  Proposed fix: Ini bukan audit, sertifikasi, atau pemberian nilai, dan tidak menjanjikan bahwa sesuatu aman atau benar.
- **F7** (critical, segment 8): “Mengamankan kepemilikan mereka” can mean protecting ownership rights. The limitation concerns how people or institutions secure the bitcoin they hold, not how they protect their title to it.  
  Proposed fix: Rantai blok (blockchain) mencatat setiap koin, bukan siapa pemiliknya atau berapa total bitcoin yang dimiliki tiap pemilik. Karena itu, laporan ini mengukur koin saat dibelanjakan, bukan cara orang atau lembaga mengamankan bitcoin yang mereka miliki.
- **F8** (major, segment 9): “Ukuran investigasi” does not clearly tell readers that the link leads to the available service scopes.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Baca studi aslinya</a> · <a href="/work-with-us/#sizes">Lihat pilihan skala investigasi</a>
- **F9** (major, segment 10): “Klien ilustratif” does not clearly identify the client as part of the fictional example.  
  Proposed fix: Disusun oleh The Economic Node untuk klien rekaan dalam contoh ini · Tanggal laporan 24 Desember 2026
- **F10** (major, segment 12): “Kunci multi-kunci” obscures what the study observed: a lock that names several keys.  
  Proposed fix: <strong>1. Koin Bitcoin berukuran menengah lebih sering menunjukkan pengunci yang mencantumkan beberapa kunci.</strong> Dalam masing-masing dari tiga periode yang diuji, koin berukuran 0,1 hingga 1 bitcoin lebih sering menunjukkan pengunci semacam itu daripada koin berukuran di bawah 0,01 bitcoin.
- **F11** (major, segment 13): “Kunci multi-kunci” makes the object of “penggunaannya” unclear. The qualification concerns the actual use of the locking arrangement.  
  Proposed fix: Format koin yang lebih baru dapat menyembunyikan sebagian pengunci multikunci, sehingga penyempitan selisih itu bukan hasil pengukuran penurunan penggunaan pengunci tersebut.
- **F12** (major, segment 15): “Pembelanjaan satu koin” sounds like a purchase made with one coin. The denominator is coin movements with no other coin in the same transaction. “Kunci multi-kunci” also blurs the lock/key distinction.  
  Proposed fix: Perbandingan utama: di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, berapa proporsi yang menunjukkan pengunci yang mencantumkan beberapa kunci? Koin sangat kecil berukuran di bawah 0,01 bitcoin; koin berukuran menengah berukuran 0,1 hingga 1 bitcoin.
- **F13** (major, segment 19): “Dalam poin” does not clearly identify the unit on the table label: the gap is in percentage points.  
  Proposed fix: Selisih, dalam poin persentase
- **F14** (major, segment 20): The chart title’s “kunci yang menyebut beberapa kunci” uses the same word for the lock and the keys it names.  
  Proposed fix: Di jaringan Bitcoin, koin berukuran menengah lebih sering menunjukkan pengunci yang mencantumkan beberapa kunci daripada koin sangat kecil, pada ketiga periode
- **F15** (major, segment 21): “Dari setiap 100 koin” does not identify Bitcoin when the subtitle is read by itself, and “kunci yang menyebut beberapa kunci” blurs the lock/key distinction.  
  Proposed fix: Dari setiap 100 koin Bitcoin, berapa yang penguncinya mencantumkan beberapa kunci? Perbandingan koin sangat kecil dan koin berukuran menengah
- **F16** (critical, segment 22): “Dibelanjakan satu per satu” suggests a sequence, not the restriction to coins spent without another coin in the same transaction. “Kunci multi-kunci” is unclear in standalone alt text, and “dapat menyembunyikan” states a capability where the source says some locks may have been hidden.  
  Proposed fix: Diagram batang yang menunjukkan proporsi koin dengan pengunci yang mencantumkan beberapa kunci, di antara koin Bitcoin yang dibelanjakan tanpa koin lain dalam transaksi yang sama. Koin sangat kecil, di bawah 0,01 bitcoin: 5,0% pada 2017 sampai 2019, 4,1% pada 2020 sampai 2022, dan 0,5% pada 2023 sampai 2025. Koin berukuran menengah, 0,1 hingga 1 bitcoin: berturut-turut 21,0%, 23,7%, dan 11,1%. Pada 2023 sampai 2025, format koin yang lebih baru mungkin menyembunyikan sebagian pengunci.
- **F17** (critical, segment 26): “Satu per satu” describes how movements occur in sequence, not which movements were counted. “Dapat menyembunyikan” replaces the uncertainty about whether locks were hidden in 2023–25 with a statement of capability, and “kunci yang menyebut beberapa kunci” blurs the lock/key distinction.  
  Proposed fix: Koin Bitcoin yang sangat kecil jarang menunjukkan pengunci yang mencantumkan beberapa kunci. Koin berukuran menengah lebih sering menunjukkan pengunci seperti itu dari 2017 sampai 2025. Format yang lebih baru mungkin menyembunyikan sebagian pengunci pada 2023–25. Yang dihitung adalah koin, bukan orang atau kekayaan. Data mencakup koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, hingga 17 Desember 2025.
- **F18** (major, segment 31): “Porsi pembelanjaan satu koin” can be read as a share of purchases rather than a share of movements of one coin on its own. “Kunci multi-kunci” does not clearly identify the locking arrangement being counted.  
  Proposed fix: Di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, bagaimana proporsi yang menunjukkan pengunci multikunci berbeda menurut ukuran koin, dan bagaimana proporsi itu berubah dari satu periode ke periode berikutnya?
- **F19** (major, segment 33): “Blockchain Bitcoin yang publik, dibaca oleh studi” obscures that the data source was the public Bitcoin blockchain and that the published study analyzed it.  
  Proposed fix: Blockchain Bitcoin yang tersedia untuk umum, sebagaimana dianalisis dalam studi kami sendiri yang telah terbit (22 Desember 2026)
- **F20** (critical, segment 37): “Satu per satu” denotes sequence, and “pembelanjaan satu koin” can mean a purchase. Neither clearly defines the unit as a movement with exactly one coin spent.  
  Proposed fix: Satu koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama (pemindahan satu koin)
- **F21** (major, segment 38): “Ukuran utama” can be read as the main coin size in this table. The label introduces the main metric.  
  Proposed fix: Metrik utama
- **F22** (major, segment 39): “Pembelanjaan tersebut” can mean purchases, and “kunci multi-kunci” blurs the distinction between a lock and its keys.  
  Proposed fix: Proporsi pemindahan satu koin yang menunjukkan pengunci multikunci (multisig)
- **F23** (major, segment 42): “Kami membaca … sebagai kunci yang menyebut beberapa kunci” obscures the operational definition. The second sentence also needs to clearly distinguish that definition from a safety assessment.  
  Proposed fix: Dalam laporan ini, “susunan kunci yang kompleks” berarti pengunci yang mencantumkan beberapa kunci. Istilah “diamankan” tidak kami artikan sebagai penilaian atas tingkat keamanan pengunci.
- **F24** (major, segment 46): “Mengklasifikasikan pembelanjaan satu koin” can imply that the study identified and classified purchases.  
  Proposed fix: <strong>Memindai blockchain publik dan mengklasifikasikan pemindahan satu koin</strong> menurut ukuran koin, periode, dan pengunci yang tampak pada setiap pemindahan.
- **F25** (major, segment 47): “Menyembunyikan kunci multi-kunci” can be read as hiding a key. The measurement issue is that Taproot can hide the multi-key locking arrangement.  
  Proposed fix: <strong>Menguji hasilnya</strong> pada setiap periode dan dengan pilihan pengukuran lain yang wajar: ukuran koin dalam dolar, bukan bitcoin, dan format yang lebih baru (Taproot) yang dapat menyembunyikan pengunci multikunci.
- **F26** (major, segment 50): “Porsi kunci multi-kunci” sounds like a proportion of locks or keys. The heading refers to how often coins showed that kind of lock.  
  Proposed fix: Koin Bitcoin berukuran menengah lebih sering menunjukkan pengunci multikunci
- **F27** (critical, segment 51): “Pengujian pertama studi ini sesuai dengan dugaan” says the test itself was as expected. The finding is that the results met the first test in all three periods. “Kunci multi-kunci” also blurs the lock/key distinction.  
  Proposed fix: Pada 2017–19, 21,0% koin berukuran 0,1 hingga 1 bitcoin menunjukkan pengunci multikunci, dibandingkan dengan 5,0% koin berukuran di bawah 0,01 bitcoin. Pada 2020–22, proporsinya 23,7% dan 4,1%. Pada 2023–25, proporsinya 11,1% dan 0,5%. Hasil pada ketiga periode sesuai dengan dugaan yang diuji dalam pengujian pertama studi ini.
- **F28** (major, segment 52): “Porsi pembelanjaan satu koin” can be read as a share of purchases; the label describes a share of coin movements that show a particular lock.  
  Proposed fix: Proporsi pemindahan satu koin yang menunjukkan pengunci multikunci, menurut ukuran koin Bitcoin dan periode
- **F29** (major, segment 58): “Porsi yang dekat dengan koin berukuran menengah” compares a proportion with coins rather than with another proportion. “Sedikit pembelanjaan” can also be read as few purchases, which is not the reason the estimates carry little weight.  
  Proposed fix: Pola itu tidak berlanjut dengan jelas di atas 1 bitcoin. Proporsi pada kelompok koin berukuran 1 hingga 10 bitcoin mendekati proporsi pada kelompok koin menengah, sedangkan proporsi pada kelompok koin yang lebih besar umumnya lebih rendah. Hasilnya tidak cukup untuk menyimpulkan bahwa proporsi terus meningkat secara konsisten seiring bertambahnya ukuran koin. Hanya sedikit pemindahan koin yang tercatat pada kelompok 100 bitcoin atau lebih, sehingga angkanya tidak bisa dijadikan pegangan kuat.
- **F30** (major, segment 60): “Pembelanjaan multi-kunci” and “pembelanjaan satu kunci” can sound like different ways of making purchases. The limitation is that a movement can appear to show a different locking arrangement than the one it actually used.  
  Proposed fix: Taproot, format koin yang lebih baru, dapat membuat pemindahan koin dengan pengunci multikunci tampak seperti pemindahan dengan pengunci yang hanya mencantumkan satu kunci. Karena itu, proporsi pada 2023–25 merupakan batas bawah.
- **F31** (major, segment 62): “Pada hari itu” has no clear antecedent in Indonesian. The grouping uses the dollar value on the day the coin was spent.  
  Proposed fix: Ketika koin dikelompokkan menurut nilainya dalam dolar pada hari koin itu dibelanjakan, proporsinya juga naik seiring nilai koin.
- **F32** (major, segment 63): “Pembelanjaan satu koin” can suggest purchases, and “pada hari itu” leaves the valuation date unclear when the label is read on its own.  
  Proposed fix: Proporsi pemindahan satu koin yang menunjukkan pengunci multikunci, menurut nilai koin Bitcoin dalam dolar pada hari koin itu dibelanjakan
- **F33** (critical, segment 72): “4,2 kali lebih sering” can be read as an increase of 4,2 times rather than a ratio of 4,2. “Porsi koin sangat kecil” can also mean the fraction of coins in the tiny size group rather than the share showing the lock within that group.  
  Proposed fix: <strong>Rasio.</strong> Frekuensi kemunculan pengunci multikunci pada koin berukuran menengah dibandingkan dengan koin sangat kecil adalah 4,2 kali pada 2017–19 (interval 95%: 3,4 sampai 5,0), 5,8 kali pada 2020–22 (5,2 sampai 6,3), dan 23,7 kali pada 2023–25 (20,0 sampai 28,4). Studi menetapkan rasio minimal 2 sebagai ambang terkecil yang dianggap berarti. Rasio pada 2023–25 besar hanya karena proporsi yang menunjukkan pengunci multikunci pada kelompok koin sangat kecil turun menjadi 0,5%. Rasio yang lebih besar pada periode itu tidak berarti polanya lebih kuat.
- **F34** (critical, segment 75): “Angka terakhir itu, 0,30” points to the last number in the preceding list, which is 0,79. The interval belongs to the 0,30 ratio for the group of 100 bitcoin or more in 2020–22.  
  Proposed fix: Untuk kelompok 100 bitcoin atau lebih pada 2020–22, rasio 0,30 memiliki interval 0,21 sampai 0,42.
- **F35** (critical, segment 76): “Koin sangat kecil akan mencapai 18,4%” attaches the percentage to the coins rather than the share showing a multi-key lock under the scenario. “Pembelanjaan satu kunci Taproot” also obscures which movements are reassigned in the test.  
  Proposed fix: <strong>Skenario “bagaimana jika” Taproot.</strong> Skenario ini merupakan uji sensitivitas batas atas, bukan perkiraan jumlah pengunci yang tersembunyi, dan tidak cukup untuk menyimpulkan bahwa polanya berbalik. Jika pada 2023–25 setiap pemindahan koin Taproot yang tampak menggunakan pengunci dengan satu kunci ternyata menyembunyikan pengunci multikunci, proporsi pengunci multikunci akan mencapai 18,4% pada koin sangat kecil dan 15,9% pada koin berukuran menengah. Selisihnya, −2,6 poin persentase, memiliki interval dari −8,1 sampai 2,4 yang mencakup nol (tidak ada selisih). Jadi, hasil 2023–25 bisa mencerminkan keterbatasan pengukuran, bukan perubahan nyata. Untuk 2017 sampai 2022, polanya tetap ada dalam skenario ini.
- **F36** (major, segment 78): “Satu koin bukanlah satu kepemilikan” reads as a statement about ownership rights. The distinction is between an individual coin and the bitcoin its owner holds in total.  
  Proposed fix: <strong>Kepemilikan dan total bitcoin yang dimiliki.</strong> Satu koin tidak menunjukkan berapa total bitcoin yang dimiliki pemiliknya. Seorang pemilik dapat memiliki banyak koin, dan bursa atau layanan dompet dapat membelanjakan koin atas nama banyak orang.
- **F37** (major, segment 79): “Kunci multi-kunci” and “kunci yang lebih ketat” can both be read as describing keys. The alternative explanation concerns the choice of more restrictive locks.  
  Proposed fix: <strong>Alasan menggunakan pengunci multikunci.</strong> Layanan dan perangkat lunak dompet bisa menghasilkan pola ini tanpa ada yang memilih pengunci yang lebih ketat untuk jumlah bitcoin yang lebih besar.
- **F38** (major, segment 80): “Pola tertulis kunci” can be read as the pattern of a key. The limitation distinguishes what was written in the lock from the keys actually used to sign.  
  Proposed fix: Kami membaca pola yang tertulis pada pengunci saat koin dibelanjakan, bukan menghitung jumlah kunci yang digunakan untuk menandatangani atau menilai seberapa aman pengunci itu.
- **F39** (critical, segment 81): “Seluruh bitcoin yang ada” means all bitcoin in existence, not all bitcoin held. This changes the stated limit on the denominator.  
  Proposed fix: <strong>Koin yang belum pernah dibelanjakan.</strong> Hanya koin yang sudah dibelanjakan yang dihitung, sehingga proporsi itu tidak mencakup semua bitcoin yang dimiliki.
- **F40** (major, segment 82): “Melewatkan satu jenis skrip Taproot” can suggest a deliberate exclusion rather than a detection failure, and the glossary keeps the protocol term “script” unchanged. “Sedikit pembelanjaan” can also be misread as few purchases.  
  Proposed fix: Pengklasifikasi menggolongkan pola satu-dari-banyak sebagai multikunci dan tidak mendeteksi satu jenis script Taproot. Hanya sedikit pemindahan koin yang tercatat pada kelompok di atas 100 bitcoin, sehingga masing-masing angkanya tidak bisa dijadikan pegangan kuat.
- **F41** (critical, segment 87): “Interval di atas tidak adanya selisih” does not clearly identify the no-difference benchmark. “Tidak ada ukuran koin … yang boleh menunjukkan kenaikan 50%” does not clearly say that the 50% cutoff applies to the proportion relative to the mid-sized group, not to a change in coin size.  
  Proposed fix: <strong>Pengujian yang ditetapkan sebelum analisis dijalankan.</strong> Proporsi pada kelompok koin berukuran menengah harus sekurang-kurangnya dua kali proporsi pada kelompok koin sangat kecil, dengan interval yang seluruhnya berada di atas nilai yang menandakan tidak ada perbedaan. Pada setiap kelompok ukuran di atas 1 bitcoin, proporsinya tidak boleh melampaui proporsi kelompok berukuran menengah sebesar 50% atau lebih. Catatan cap waktu protokol tertulis bertanggal 19 Desember 2026, sebelum analisis dijalankan. Studi ini terbit pada 22 Desember 2026.
- **F42** (major, segment 88): “Pembelanjaan dihitung” makes it sound as if the blockchain scan counted purchases.  
  Proposed fix: <strong>Pemindaian yang dibekukan.</strong> Pemindahan koin dihitung dari blockchain publik melalui pemindaian yang dibekukan, untuk periode 1 Januari 2013 sampai 17 Desember 2025, lalu dikelompokkan menurut enam kelompok ukuran koin dan empat periode.
- **F43** (critical, segment 89): “Kedua hasilnya dilaporkan sama” can say the outcomes were reported as identical. The source says both were reported in the same way. The two uses of “disisihkan” also obscure which sample was held out from exploration.  
  Proposed fix: Sampel 1 dari 100 disisihkan untuk eksplorasi. Pengujian dijalankan pada 99 dari 100 sisanya yang tidak digunakan untuk eksplorasi, dan kedua hasil dilaporkan dengan cara yang sama.
- **F44** (major, segment 90): “Porsi dan jumlah” leaves it unclear whether the file contains counts or amounts of bitcoin. The source specifies counts.  
  Proposed fix: Datanya memuat proporsi dan hitungan pemindahan koin menurut ukuran koin dan periode, tanpa catatan transaksi.
- **F45** (critical, segment 94): “Jumlah per hari” does not clearly mean daily counts, and “intervalnya tidak dapat dijalankan ulang” obscures the reproducibility limit: the intervals cannot be recalculated from the package alone.  
  Proposed fix: Hasil penghitungan harian dari pemindaian tidak diterbitkan, sehingga intervalnya tidak dapat dihitung ulang hanya dari paket tersebut. Dengan kode dan full node, seluruh pemindaian dapat diulang dari rantai blok.
- **F46** (major, segment 96): “Laporan klien” can mean a report supplied by the client. This sentence describes what is delivered to the client.  
  Proposed fix: Angkanya berasal dari studi yang telah terbit. Laporan untuk klien diserahkan bersama kode, ekstrak data, dan sumber, serta disertai opsi panggilan selama 30 menit. Laporan itu juga menjelaskan pertanyaan mana yang tidak dapat dijawab dari blockchain.
- **F47** (major, segment 98): “Lihat ukuran” has no clear referent in the link text. It refers to the available investigation scopes.  
  Proposed fix: Bukan saran investasi, hukum, akuntansi, atau keamanan. <a href="/work-with-us/">Lihat pilihan skala investigasi dan cara kerja penugasannya</a>.

## Could not verify

- The English says “dollars” without naming the national currency. The supplied material does not independently verify the explicit “dolar AS” in segments 14 and 47.
