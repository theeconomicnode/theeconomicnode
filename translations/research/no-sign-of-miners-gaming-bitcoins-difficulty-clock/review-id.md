# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f3b4148c70ec01c4d593bf46bd0034271ba963908e73fd9e493384cdbbf44317`; 27271 tokens in, 10996 out; about $0.08.

## Verdict

Only after the fixes below. The Indonesian translation needs corrections to the scope of the headline and description, the interpretation of the statistical results, and the wording of several methodological limits.

## Findings

- **F1** (major, segment 1): “Reset Bitcoin” sounds like a reset of Bitcoin itself, not a reset of mining difficulty. “Tak ada tanda dimanfaatkan” also leaves the miners’ role implicit.  
  Proposed fix: Reset kesulitan penambangan Bitcoin menggoda penambang. Tidak ada tanda mereka memanfaatkan peluang itu
- **F2** (critical, segment 2): “Penambang” omits Bitcoin, “memperlambat” leaves what is slowed unspecified, and “reset berikutnya lebih ringan” makes the reset itself sound easier rather than the mining difficulty it sets.  
  Proposed fix: Untuk 2009–2026, tidak ada bukti bahwa penambang Bitcoin mengurangi laju penambangan atau menggeser jam agar tingkat kesulitan setelah reset berikutnya lebih rendah; efek kecil atau terisolasi tidak dapat dikesampingkan.
- **F3** (major, segment 5): “Berapa lama dua minggu terakhir berlangsung” reads as the duration of two calendar weeks. The rule uses the actual time it took to mine the blocks in the preceding period.  
  Proposed fix: Kira-kira setiap dua minggu, Bitcoin membuat pekerjaan itu lebih mudah atau lebih sulit berdasarkan waktu yang diperlukan untuk menambang blok-blok pada periode sebelumnya.
- **F4** (critical, segment 14): “Apa yang dilakukan penambang atau pool secara individual” can limit the caveat to actions taken independently. The study cannot see what any given miner or pool did, whether independently or in concert.  
  Proposed fix: <b>Yang tidak dapat dideteksi oleh studi ini:</b> apa yang dilakukan masing-masing penambang atau pool, manipulasi yang terisolasi, atau efek yang lebih kecil daripada ambang yang kami tetapkan.
- **F5** (major, segment 20): “Setiap satuan kerja menemukan sedikit lebih banyak blok” can read as a claim about each organizational unit. The gain is in blocks found per unit of computational work.  
  Proposed fix: Periode itu akan berlangsung lebih lama, dan selama dua minggu berikutnya jumlah blok yang ditemukan per satuan kerja komputasi akan sedikit meningkat.
- **F6** (major, segment 42): “Suatu uji ‘dikesampingkan’” makes it sound as though the test is discarded. This is a label for the result when its entire interval is below the threshold.  
  Proposed fix: Hasil suatu uji diberi label “dikesampingkan” jika seluruh garis interval berada di sebelah kiri garis ambang.
- **F7** (critical, segment 63): “Perlambatan blok sebelum reset” presents a slowdown as having occurred. The English rules out a slowdown anywhere near the threshold without asserting that there was a slowdown.  
  Proposed fix: Sebelum reset, blok tidak melambat sampai mendekati ambang.
- **F8** (critical, segment 64): “Dalam kisaran sekitar 1,5% dari tren” can be read as a range around 1.5% of the trend value. About 1.5% is the maximum deviation from the trend in either direction.  
  Proposed fix: Jika dilihat hari demi hari, profil dua minggu itu hampir datar: pada setiap hari, penyimpangan dari tren periode tidak lebih dari sekitar 1,5%.
- **F9** (major, segment 79): “Yang memungkinkan daya komputasi tumbuh” says the line enables computing power to grow. The line instead accounts for possible growth when making the comparison.  
  Proposed fix: dibandingkan dengan garis tren lurus yang ditaksir dari data keempat belas hari (sehingga tren itu dapat memperhitungkan kenaikan daya komputasi selama periode)
- **F10** (critical, segment 120): “Dalam kisaran 2% dari trennya” does not clearly identify 2% as the maximum deviation from the trend in each half, rather than a share of the trend value.  
  Proposed fix: Namun, dalam 470 periode sejak Desember 2009, rata-rata durasi hari terakhir sebelum reset menyimpang tidak lebih dari 2% dari trennya pada masing-masing paruh data (−0,8% pada satu paruh, +1,6% pada paruh lainnya).
- **F11** (major, segment 128): “Bukti yang menentang koordinasi” sounds like opposition to coordination itself. The finding is evidence against the presence of meaningful, systematic coordination.  
  Proposed fix: Hasil ini memberikan bukti yang melemahkan dugaan adanya koordinasi yang bermakna dan sistematis seputar jam kesulitan.
- **F12** (major, segment 136): “Membentuk waktu blok itu” obscures what the miners might influence: the timing of block production or the times recorded in blocks.  
  Proposed fix: Di sini pertanyaannya adalah apakah penambang sendiri memengaruhi laju kemunculan blok atau waktu yang tercatat pada blok.
- **F13** (major, segment 139): “Mining pool secara individual mengatur” can suggest that the question is whether pools act independently. The question is whether timing differences at the level of individual pools are hidden by the network-wide average.  
  Proposed fix: Apakah ada pool penambangan yang mengatur waktu blok atau cap waktunya secara berbeda di sekitar reset dua mingguan, dengan pola yang tidak tampak dalam rata-rata seluruh jaringan?
- **F14** (major, segment 145): “Setiap satuan kerja” can mean an organizational unit rather than a unit of computational work. “Keuntungannya jatuh ke orang lain” can also make the shared gain sound like the individual miner’s profit going to unspecified people, rather than a benefit that goes mostly to other miners.  
  Proposed fix: Hari terakhir yang 5% lebih lambat akan, jika faktor lain tetap sama, menurunkan tingkat kesulitan berikutnya sekitar 0,36%, sehingga jumlah blok yang ditemukan per satuan kerja komputasi sedikit meningkat selama dua minggu. Penambang yang mematikan mesin kehilangan kesempatan menambang blok selama mesin mati, sedangkan sebagian besar manfaat dari penurunan kesulitan itu dinikmati penambang lain.
- **F15** (major, segment 158): “Setiap temuan diuji, diulang, dan ditinjau” says the finding itself is repeated. The analysis is rerun; that is not a claim that the finding necessarily recurs.  
  Proposed fix: <b>Lihat bagaimana riset dilakukan.</b> <a href="/methods/">Metode kami: bagaimana setiap temuan diuji, bagaimana analisisnya dijalankan ulang, dan bagaimana temuan itu ditinjau.</a>
- **F16** (critical, segment 170): “Bukti yang bertentangan dengan efek rata-rata” frames the result as a contradiction of the effect itself. The protocol treats the result as evidence against the specified average effect, not as a categorical contradiction.  
  Proposed fix: Protokol menafsirkan hasil itu sebagai bukti yang melemahkan dugaan adanya efek rata-rata yang ditentukan, bukan sekadar “tidak ada efek yang terdeteksi”, karena setiap uji dapat mendeteksi efek yang jauh lebih kecil.
- **F17** (major, segment 178): “Observasi menghitung apa yang ditunjukkan rantai” does not clearly identify the blockchain as the source of the observations. Use the glossary term “blockchain” rather than the bare “rantai”.  
  Proposed fix: observasi menghitung apa yang tercatat pada blockchain
- **F18** (critical, segment 181): “Bukti yang bertentangan dengan efek” again makes the classification sound like a categorical contradiction rather than evidence against the specified average effects.  
  Proposed fix: Hasil riset: H1 dikesampingkan; H2 dikesampingkan (bukti yang melemahkan dugaan adanya efek rata-rata yang bermakna secara ekonomi sebagaimana ditentukan).
- **F19** (critical, segment 238): “Rentang tinggi pada 225.000, 500.000, dan 700.000” does not identify these block heights as the cutoffs between eras. “Era yang sama adalah 0,8%” also fails to identify 0.8% as the H1 figure for that era in the exploration half.  
  Proposed fix: Ganti keterangan dalam kurung dengan “(blok 500.000 hingga 699.999; batas antarera ditetapkan pada tinggi blok 225.000, 500.000, dan 700.000)” dan kalimat hasil eksplorasi dengan “Pada paruh yang dieksplorasi, angka untuk era yang sama adalah 0,8%.”
- **F20** (major, segment 245): “Mereka tidak melihat data rantai” leaves the data source unclear in the contrast between the model and empirical work. “Chain data” means data from the blockchain.  
  Proposed fix: mereka tidak menelaah data blockchain
- **F21** (major, segment 246): In “pada reset kesulitan Bitcoin dengan data rantai”, the data phrase can attach to the reset rather than to the test. The literature claim is specifically about tests using blockchain data.  
  Proposed fix: Di antara karya yang kami tinjau, kami tidak menemukan uji berbasis data blockchain yang menilai perlambatan penambangan atau penggeseran cap waktu pada reset kesulitan Bitcoin.
- **F22** (major, segment 251): “Paruh dibagi” says the halves were divided. The audit item says the periods were divided into those two halves before the data were examined.  
  Proposed fix: Periode dibagi menjadi dua paruh sebelum data diperiksa (periode ganjil untuk eksplorasi, periode genap untuk konfirmasi)
- **F23** (major, segment 269): “Data rantai publik” does not clearly identify the released height and header-time columns as public blockchain data, and departs from the glossary term.  
  Proposed fix: tabel blok (tinggi blok dan waktu header setiap blok, data blockchain publik)

## Could not verify

- Whether the link text in segment 157 is the official title of the linked methods note or descriptive text; the target page title was not supplied.
- Any chart labels or table cells not included in the supplied segment list.
