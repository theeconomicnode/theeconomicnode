# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e9fa4b02c3aec7c507de270c93b86f68672a721c7ef2b2275a7b4188bf319b78`; 28013 tokens in, 11454 out; about $0.09.

## Verdict

Only after the fixes below. The translation preserves the main statistical results, but several passages obscure what was measured, what the tests ruled out, or how the results were reproduced.

## Findings

- **F1** (major, segment 1): “Reset kesulitan” drops Bitcoin from the standalone title. “Tak ada tanda dimanfaatkan” shifts the claim from no sign that miners acted on the temptation to no sign that the reset was taken advantage of.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin menggoda penambang. Tidak ada tanda mereka bertindak karena godaan itu
- **F2** (major, segment 2): “Penambang memperlambat” omits Bitcoin and leaves what slows down unspecified. “Efek kecil atau terisolasi tak dapat disingkirkan” can mean that the effects cannot be removed, rather than that the evidence cannot rule them out.  
  Proposed fix: Tidak ada bukti bahwa penambang Bitcoin memperlambat laju kemunculan blok atau menggeser waktu yang tercatat agar penambangan lebih mudah setelah penyesuaian tingkat kesulitan berikutnya, 2009–2026; kemungkinan adanya efek kecil atau terisolasi tidak dapat dikesampingkan.
- **F3** (major, segment 4): “Tak ada tanda mereka memanfaatkannya” can be read as no sign that miners gained an advantage, rather than no sign that they acted on the temptation.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin menggoda penambang. Tidak ada tanda mereka bertindak karena godaan itu
- **F4** (major, segment 5): “Berapa lama blok-blok periode sebelumnya dibuat” leaves unclear whether the reset uses the elapsed time for the whole preceding two-week period or the time to make individual blocks.  
  Proposed fix: Kira-kira setiap dua minggu, Bitcoin membuat pekerjaan itu lebih mudah atau lebih sulit, berdasarkan waktu yang dibutuhkan untuk menghasilkan seluruh blok pada periode dua mingguan sebelumnya.
- **F5** (major, segment 8): “Blok tidak melambat” attributes a speed to the blocks themselves, and “waktu yang tercatat nyaris tidak didorong” does not clearly describe a small forward shift in recorded times. The sentence needs to be intelligible on its own.  
  Proposed fix: <b>Dalam 235 periode dua minggu sejak 2009, kami tidak menemukan tanda bahwa para penambang bersama-sama membuat penambangan pada periode berikutnya lebih mudah: laju kemunculan blok tidak melambat secara berarti, dan waktu yang tercatat hanya sedikit bergeser ke waktu yang lebih akhir.</b>
- **F6** (major, segment 12): “Pergeseran maju jam” can sound like an adjustment to an actual clock, and “perkiraan kami tentang posisinya” obscures the reference point. The comparison is between the recorded timestamp and an estimated timestamp without the shift.  
  Proposed fix: <b>Tidak ada pergeseran cap waktu yang berarti ke waktu yang lebih akhir:</b> rata-rata, cap waktu terakhir periode itu 74 detik lebih akhir daripada perkiraan kami untuk cap waktu tersebut tanpa pergeseran, atau sekitar seperdelapan dari ambang 600 detik.
- **F7** (major, segment 19): “Bukan waktu jaringan benar-benar melihat blok itu tiba” can be misread as a reference to the network clock. The contrast is between timestamps entered by miners and actual arrival times as observed by the network.  
  Proposed fix: Aturan ini, <dfn>jam kesulitan</dfn>, membaca waktu yang dicantumkan penambang dalam blok mereka sendiri, bukan waktu kedatangan blok sebagaimana diamati oleh jaringan.
- **F8** (major, segment 22): “Tempat yang luar biasa jelas untuk diamati” makes Bitcoin sound like an unusually visible object. The source says that public block records make it unusually easy to investigate the coordination question there.  
  Proposed fix: Karena itu, Bitcoin merupakan tempat yang sangat jelas untuk mengamati apakah koordinasi semacam itu terjadi.
- **F9** (critical, segment 42): “Suatu uji ‘dikesampingkan’” reads as though the researchers discard the test. The quoted term is a result label assigned when the entire interval is below the threshold.  
  Proposed fix: Hasil uji diberi label "dikesampingkan" jika seluruh garis interval berada di sebelah kiri garis putus-putus.
- **F10** (critical, segment 63): “Tidak melambat sebelum reset sampai mendekati ambang” can be read as saying that blocks did not slow until the threshold was nearly reached. The finding is that the slowdown was nowhere near the threshold.  
  Proposed fix: Perlambatan laju kemunculan blok sebelum reset sama sekali tidak mendekati ambang.
- **F11** (major, segment 79): “Hari terakhir berlanjut ke blok pertama” does not clearly identify where the measured window ends. Its endpoint is the first block of the next period, so the interval leading into that block is included.  
  Proposed fix: Jendela hari terakhir berakhir pada blok pertama periode berikutnya, sehingga mencakup selang waktu menuju blok itu.
- **F12** (major, segment 84): “Dorongan kecil pada jam” sounds like a physical or deliberate adjustment to a clock. The section reports a small shift in the last recorded timestamp, without identifying its cause.  
  Proposed fix: Cap waktu terakhir tercatat sedikit lebih akhir
- **F13** (major, segment 127): “Selama tujuh belas tahun penambang yang bersaing dan anonim” is malformed and obscures what the seventeen years refer to: the period over which anonymous miners competed.  
  Proposed fix: Selama tujuh belas tahun ketika para penambang anonim saling bersaing, godaan itu secara rata-rata tidak menghasilkan respons kolektif yang bermakna secara ekonomi.
- **F14** (major, segment 136): “Bagaimana biaya bereaksi” leaves it unclear whether the earlier study was about transaction fees or miners’ operating costs.  
  Proposed fix: Studi ini menggunakan kembali catatan waktu setiap blok yang kami kumpulkan untuk studi tentang perubahan biaya transaksi ketika blok datang lebih lambat daripada biasanya.
- **F15** (major, segment 142): “Membengkokkannya demi keuntungan mereka dalam cara yang bermakna” obscures the finding about economically meaningful manipulation. In “perbaikan untuk serangan time-warp yang diusulkan,” “yang diusulkan” can also attach to the attack rather than the fix.  
  Proposed fix: Studi ini tidak menemukan tanda bahwa, secara rata-rata, penambang telah memanipulasi aturan itu demi keuntungan mereka dengan dampak yang bermakna secara ekonomi. Studi ini tidak mengatakan bahwa serangan terhadap aturan itu mustahil. Usulan perbaikan itu dimaksudkan untuk mencegah serangan time-warp.
- **F16** (major, segment 153): “Apakah biaya naik” leaves the reader to guess which costs are at issue, both in the question and in the bracketed study title. The source refers to transaction fees.  
  Proposed fix: Ketika blok datang lebih lambat menjelang akhir periode karena sebab yang tidak dikendalikan penambang, apakah biaya transaksi naik seperti setelah perlambatan lain? <span class="muted">Terkait: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks came slower, fees were higher</a> [Ketika blok bitcoin datang lebih lambat, biaya transaksi lebih tinggi].</span>
- **F17** (major, segment 174): “Dua uji, diputuskan secara terpisah” can imply that the researchers chose the tests separately. The source says that the decision on each test result was made separately.  
  Proposed fix: <b>Dua uji,</b> dengan keputusan atas hasil masing-masing uji dibuat secara terpisah; tidak ada koreksi untuk pengujian berganda yang dinyatakan atau diterapkan.
- **F18** (critical, segment 181): “Bukti yang bertentangan dengan efek” presents the evidence as directly contradicting the effects. The English says the evidence weighs against the specified effects, not that it definitively disproves them.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">Temuan 3</a> · Klasifikasi · <b>Didukung</b></span><br>Hasil riset: H1 dikesampingkan; H2 dikesampingkan (bukti yang melemahkan dugaan adanya efek rata-rata bermakna secara ekonomi yang telah ditetapkan).
- **F19** (critical, segment 237): “Tidak terulang pada paruh eksplorasi” can be read as establishing that the shift did not occur there. The English reports a lack of replication, not a demonstrated absence of the effect.  
  Proposed fix: Interval H2 tidak mencakup nol pada paruh konfirmasi, tetapi mencakup nol pada paruh eksplorasi. Karena pengecualian nol bukan bagian dari aturan keputusan yang dibekukan, kami melaporkan temuan ini sebagai pergeseran kecil di bawah ambang yang tidak tereplikasi.
- **F20** (major, segment 245): “Mining gap yang bergantung pada biaya” can suggest that Kılıç and Akar modelled gaps driven by miners’ operating costs. The cited model concerns gaps that depend on transaction fees.  
  Proposed fix: memodelkan kapan jeda penambangan yang bergantung pada biaya transaksi akan muncul
- **F21** (major, segment 276): “Perlambatan hari terakhir sebelum reset kesulitan” replaces the English name of the cited, versioned measure. The glossary requires keeping the English title when citing the project’s own material.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-last-day-excess">Last-day slowdown before a difficulty reset</a> [Perlambatan pada hari terakhir sebelum penyesuaian tingkat kesulitan] <span class="muted">(versi 1)</span>
- **F22** (major, segment 277): “Pergeseran maju cap waktu terakhir sebelum reset kesulitan” likewise omits the English name of the cited, versioned measure.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">Forward shift of the last timestamp before a difficulty reset</a> [Pergeseran cap waktu terakhir ke waktu yang lebih akhir sebelum penyesuaian tingkat kesulitan] <span class="muted">(versi 1)</span>
- **F23** (major, segment 295): “Hal yang diuji pada penambang” suggests that a test was performed on miners. The study tested for the specified behaviour using network data.  
  Proposed fix: Temuan satu kalimat kini menyebutkan pertanyaan yang diuji: apakah penambang membuat penambangan pada periode berikutnya lebih mudah. Dengan demikian, kalimat itu dapat dipahami dengan benar di beranda dan hasil pencarian.
- **F24** (critical, segment 300): “Setiap keluaran dibangun ulang byte demi byte” describes how the rebuilding is done, not whether the rebuilt output is identical. The English makes a byte-for-byte reproducibility claim.  
  Proposed fix: Tidak. Hanya judul, subjudul, catatan, dan teks alternatif bagan; tidak ada angka, penanda, atau temuan yang berubah, dan setiap keluaran dapat dibangun ulang dengan hasil yang identik hingga ke setiap byte.

## Could not verify

- The supplied material does not establish whether the link text in segment 157 is the linked page’s official title or descriptive navigation text. The glossary’s title-retention rule depends on that distinction.
