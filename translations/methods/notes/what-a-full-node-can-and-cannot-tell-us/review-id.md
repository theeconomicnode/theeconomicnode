# Translation review: /id/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c78c79c16579ca01a871e40796f355e3a8c8d0ea1cf122dc0231b6849496cc98`; 8106 tokens in, 4141 out; about $0.03.

## Verdict

Only after the fixes below. The translation obscures a timestamp rule, changes the scope of several evidence limitations, and leaves room for misreading what the published aggregates contain.

## Findings

- **F1** (major, segment 1): “Apa yang bisa dan tidak bisa dikatakan catatan Bitcoin” omits “own” and loses the framing of what we can learn from those records.  
  Proposed fix: Apa yang dapat dan tidak dapat kita ketahui dari catatan Bitcoin sendiri
- **F2** (critical, segment 2): “Apa yang tak pernah bisa diamati” leaves out the observer, making a limitation of the full node sound like a limitation of all observation.  
  Proposed fix: apa yang tidak pernah dapat diamati oleh full node tersebut
- **F3** (major, segment 4): “Apa yang bisa dan tidak bisa dikatakan catatan Bitcoin” omits “own” and loses the framing of what we can learn from those records.  
  Proposed fix: Apa yang dapat dan tidak dapat kita ketahui dari catatan Bitcoin sendiri
- **F4** (critical, segment 16): “Lebih lambat daripada median sebelas blok sebelumnya” can mean slower rather than later and does not identify the timestamps as the values whose median sets the lower bound.  
  Proposed fix: (lebih akhir daripada median cap waktu sebelas blok sebelumnya dan tidak lebih dari dua jam setelah waktu jaringan)
- **F5** (major, segment 20): The link replaces the cited page title “when a transaction is not a payment” with “ketika transaksi bukan pembayaran” instead of keeping the English title and adding the translation in brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [ketika transaksi bukan pembayaran])
- **F6** (major, segment 21): “Kemungkinan dikendalikan bersama” can suggest joint control by multiple parties, rather than the inference that the grouped coins are under the same control.  
  Proposed fix: koin-koin yang kemungkinan berada di bawah kendali yang sama
- **F7** (critical, segment 25): “Penutupan harian melewatkan beberapa jumlah yang bulat dalam dolar pada hari-hari ketika harga bergerak banyak” obscures that using the closing price misses some dollar-round amounts on days with large price changes, not necessarily frequent changes.  
  Proposed fix: penggunaan harga penutupan harian membuat sebagian jumlah yang bernilai bulat dalam dolar tidak terdeteksi pada hari-hari ketika perubahan harga besar
- **F8** (critical, segment 26): “Catatan ini tidak pernah menyajikan” narrows the disclosure to this methods note. In context, “The article” refers to the article reporting a study.  
  Proposed fix: Dalam setiap artikel studi, proksi atau hasil dari sumber eksternal tidak pernah disajikan sebagai sesuatu yang diamati secara langsung.
- **F9** (major, segment 28): “Akun kustodian, seperti bursa” makes an exchange itself an example of an account, rather than identifying accounts held at exchanges.  
  Proposed fix: di dalam akun kustodian, misalnya akun di bursa,
- **F10** (critical, segment 31): “Bukan memperkirakan di sekitarnya” does not convey the commitment to state the data limitations rather than use estimates to work around them.  
  Proposed fix: Ini adalah keterbatasan data, bukan akibat kurangnya upaya kami. Karena itu, kami menyatakannya alih-alih mencoba mengatasinya dengan perkiraan.
- **F11** (major, segment 33): “Hitungan dan jumlah” can read as two ways of saying counts, losing the distinction between counts and sums.  
  Proposed fix: hitungan dan total per hari, kelas ukuran, atau bentuk transaksi
- **F12** (critical, segment 33): “Satu baris per hari UTC, bentuk transaksi, dan kelas ukuran dolar” can be read as one row per day, with the other dimensions merely listed. The row is for each combination of all three dimensions.  
  Proposed fix: memiliki satu baris untuk setiap kombinasi hari UTC, bentuk transaksi, dan kelas ukuran berdasarkan nilai dalam dolar
- **F13** (major, segment 48): The bracketed title “Apa yang bisa dan tidak bisa dikatakan catatan Bitcoin” repeats the title's omission of “own” and loses the framing of what we can learn from the records.  
  Proposed fix: [Apa yang dapat dan tidak dapat kita ketahui dari catatan Bitcoin sendiri]

## Could not verify

- In segment 35, “the machine it runs on” could refer to the machine running the data extraction or to the machine running the full node. The translation chooses the former.
