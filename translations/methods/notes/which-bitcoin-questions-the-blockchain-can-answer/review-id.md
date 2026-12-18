# Translation review: /id/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3685b20e37183f27d07a989052cedf3b6eb67712ee9eb3f7ce3907044f3300ce`; 9874 tokens in, 5938 out; about $0.04.

## Verdict

Only after the fixes below. The translation omits when the framework is used, blurs the distinction between what can be observed and what has been shown, and leaves several methodological qualifications unclear.

## Findings

- **F1** (major, segment 2): “cara kami memakainya” omits “before designing a study,” and “pada klaim on-chain” leaves out the explicit scope of “any on-chain claim.”  
  Proposed fix: Peta empat bagian tentang apa yang dapat dan tidak dapat dijawab oleh catatan publik Bitcoin, cara kami menggunakannya sebelum merancang studi, dan cara menerapkannya pada klaim on-chain apa pun.
- **F2** (major, segment 9): In “sejumlah bitcoin, masing-masing terkunci,” “masing-masing” can refer to the individual bitcoins. The spending condition applies to each output's amount, not to each bitcoin separately.  
  Proposed fix: Setiap transaksi menghasilkan <b>output</b>: tiap output berisi sejumlah bitcoin yang dikunci dengan suatu syarat pembelanjaan dan dapat dibelanjakan oleh transaksi berikutnya (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">output tidak sama dengan pembayaran</a>).
- **F3** (major, segment 18): “pemindaian chain yang baru” can mean scanning a new blockchain. It is the scan, not the blockchain, that is new.  
  Proposed fix: Ya, dengan memindai ulang blockchain.
- **F4** (critical, segment 22): “Pada prinsipnya teramati” can read as saying the answer is observed. The heading says only that it can be observed in principle.  
  Proposed fix: <b>4. Pada prinsipnya dapat diamati, tetapi saat ini tidak dapat diukur dengan andal</b>
- **F5** (major, segment 29): “menambah hal ini” leaves unclear what outside evidence can supplement. “Pengungkapan resmi” adds an official-status qualification where the English specifies that the disclosures come from the public company itself.  
  Proposed fix: Bukti dari luar kadang dapat melengkapi informasi dari blockchain. Misalnya, informasi yang diungkapkan sendiri oleh suatu perusahaan publik dapat memberi tahu kita apa yang dimilikinya.
- **F6** (major, segment 30): “memperkirakan dengan menyiasatinya” obscures the policy of never using estimates to get around the limitation, and “baru masuk akal di seberang tembok ini” leaves the condition for redesigning or setting aside a question unclear.  
  Proposed fix: Yang kami lakukan: menyatakan batasan itu di bagian "Yang tidak ditunjukkan" dalam studi dan tidak pernah menggunakan estimasi untuk menyiasati batasan tersebut. Pertanyaan yang hanya masuk akal jika membahas hal di luar batas itu dirancang ulang atau dikesampingkan sebelum data apa pun diperiksa.
- **F7** (major, segment 32): “selisih di antara keduanya terlalu berisik” translates statistical noise as literal noisiness. The point is that the difference between the two separately sampled quantities is too variable to be reliable.  
  Proposed fix: karena koin yang tercipta dan koin yang dibelanjakan diambil sampelnya secara terpisah, sehingga selisih yang diperoleh terlalu bervariasi untuk diandalkan.
- **F8** (major, segment 33): “uji jumlah bitcoin bulat yang skalanya mengikuti besar jumlah” does not clearly say that it is the test for roundness that scales with the size of the amount.  
  Proposed fix: untuk menguji apakah jumlah dalam bitcoin itu bulat dengan skala pengujian yang disesuaikan dengan besar jumlahnya, diperlukan data yang tidak tersedia dalam ekstrak studi tersebut
- **F9** (critical, segment 33): “sampai pemindaian berikutnya” points to the very next scan. “Until a later scan” does not specify which future scan.  
  Proposed fix: sehingga bagian pertanyaan itu tetap belum diuji sampai dilakukan pemindaian di kemudian hari.
- **F10** (major, segment 36): “apakah jumlah bulat dalam dolar” does not clearly express that roundness is assessed after expressing each amount in dollars, and “pemeriksaan hari tenangnya” obscures that the check concerns days with little price movement.  
  Proposed fix: Studi itu menanyakan apakah jumlahnya bulat jika dinyatakan dalam dolar. Karena itu, studi tersebut menilai setiap output dengan harga penutupan harian dari sumber luar. Pemeriksaan untuk hari-hari dengan pergerakan harga yang kecil menggunakan harga tertinggi dan terendah setiap hari dari sebuah bursa.
- **F11** (major, segment 37): “kumpulan memori transaksi” can be read as a collection of transaction memories. A mempool is where the node holds unconfirmed transactions in memory.  
  Proposed fix: Transaksi yang menunggu konfirmasi berada di <b>mempool</b> setiap node (tempat penyimpanan dalam memori node untuk transaksi yang belum terkonfirmasi).
- **F12** (major, segment 38): “benar-benar memajukan suatu pertanyaan” obscures the criterion for using outside data: the data must make a substantive contribution to answering the question, not merely help raise it.  
  Proposed fix: memakai data dari luar hanya jika data itu memberi kontribusi yang berarti untuk menjawab pertanyaan tentang Bitcoin
- **F13** (critical, segment 39): As in segment 22, “Pada prinsipnya teramati” blurs the distinction between being observable in principle and actually having been observed.  
  Proposed fix: 4. Pada prinsipnya dapat diamati, tetapi saat ini tidak dapat diukur dengan andal
- **F14** (critical, segment 40): “setelah dikurangi kebetulan” does not say what was subtracted from the measured share. “Net of chance” means that the share expected to be round by chance has been subtracted.  
  Proposed fix: Pada hari-hari paling tenang pada 2025, 5,5% output kecil bulat dalam dolar (setelah dikurangi proporsi yang diperkirakan bulat secara kebetulan); pada hari-hari paling bergejolak, 1,2%.
- **F15** (major, segment 41): “menyatakan pengukuran yang lebih baik akan menyelesaikan apa” reverses the question: it says to identify what the measurement would settle, rather than which better measurement would settle the open question.  
  Proposed fix: menyebutkan pengukuran yang lebih baik seperti apa yang dapat menjawab pertanyaan itu
- **F16** (critical, segment 42): “Terbukti” means proven and is stronger than “Shown,” which here means demonstrated with data.  
  Proposed fix: Ditunjukkan dengan data, atau baru diduga
- **F17** (critical, segment 43): “apakah terbukti atau baru dicurigai” again raises “shown” to “proven.” The internal record distinguishes limits demonstrated with data from limits that are only suspected.  
  Proposed fix: dan apakah batasan itu telah ditunjukkan dengan data atau baru diduga
- **F18** (major, segment 48): “kepanikan adalah maksud” can suggest that panicking was the users' objective. Here the question of whether they panicked is classified under intent, rather than as something observed on-chain.  
  Proposed fix: dan soal apakah pengguna panik termasuk kategori maksud pengguna (jenis pertama).
- **F19** (major, segment 49): “harga luar” can mean prices from foreign markets. The distinction is that the price data come from outside the blockchain.  
  Proposed fix: Output yang jumlahnya bulat jika dinyatakan dalam dolar dapat diukur dengan data harga dari sumber di luar blockchain (jenis ketiga)
- **F20** (major, segment 52): “sistem tempat kami menjalankan data” sounds as if data are executed. The scope limitation concerns the systems used to process the data.  
  Proposed fix: dan tidak menjelaskan sistem yang kami gunakan untuk mengolah data.

## Could not verify

Nothing listed.
