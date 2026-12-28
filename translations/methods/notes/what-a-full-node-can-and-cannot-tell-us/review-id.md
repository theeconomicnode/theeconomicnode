# Translation review: /id/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ed576af103ca63a0209f650bd2d5aedb9a36291c0c9bea661d43a851f5a1946d`; 8163 tokens in, 2087 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to restore the distinction between types of evidence and individual pieces of evidence, distinguish inferences about who holds or moves bitcoin from conclusions generally, and avoid narrowing the hardware disclosure beyond what the English says.

## Findings

- **F1** (major, segment 2): “cara kami melabeli tiap bukti” says that the authors label each piece of evidence. The English says that the studies label each kind of evidence.  
  Proposed fix: serta cara studi kami memberi label pada setiap jenis bukti.
- **F2** (major, segment 19): “setiap kesimpulan adalah asumsi” says that every conclusion is an assumption. The English applies this caveat specifically to inferences about who holds or moves bitcoin.  
  Proposed fix: dan setiap inferensi semacam itu merupakan asumsi yang bisa keliru:
- **F3** (major, segment 35): “mesin tempat ekstraksi itu berjalan” explicitly identifies the machine as the one running data extraction. The English does not resolve whether the machine runs the extraction or the full node.  
  Proposed fix: dan sama sekali tidak menjelaskan mesin yang digunakan.

## Could not verify

- In segment 35, the supplied English does not establish whether the final “it” refers to the full node or to the data extraction.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The title and its repetitions weaken a limit on what the data can show, and several passages need to distinguish recorded movements, ownership, and the way the data are grouped or valued.

- **F4** (critical, segment 1): “Apa yang tak ditunjukkannya?” asks what the data do not show, not what the data cannot show. The title loses the distinction between an omission and a limit of the evidence.  
  Proposed fix: Dari mana data kami berasal, dan apa yang tidak dapat ditunjukkan oleh data itu?
- **F5** (critical, segment 4): “Apa yang tak ditunjukkannya?” drops the inability expressed by “can't” in the repeated title.  
  Proposed fix: Dari mana data kami berasal, dan apa yang tidak dapat ditunjukkan oleh data itu?
- **F6** (major, segment 6): “Pembelian, hadiah, atau seseorang yang memindahkan” lists two kinds of event and then a person. The English lists three possible explanations for the same recorded movement; “gift” means a transfer as a gift, not specifically a prize.  
  Proposed fix: Catatan itu tidak menunjukkan apakah perpindahan itu merupakan pembelian, pemberian, atau pemindahan bitcoin oleh seseorang dari satu dompet miliknya ke dompet miliknya yang lain.
- **F7** (major, segment 16): In the stock definition, “output yang pernah dibelanjakan” can be read as outputs used for purchases. The calculation subtracts every spent output, including those moved without a payment.  
  Proposed fix: Yang paling jelas adalah persediaan koin: setiap output yang pernah dibuat, dikurangi setiap output yang pernah dibelanjakan (dipindahkan, tidak harus sebagai pembayaran), menghasilkan seluruh kumpulan koin yang belum dibelanjakan pada blok mana pun, lengkap dengan usia dan ukuran masing-masing.
- **F8** (major, segment 24): “Kepemilikan” means ownership and repeats the heading used for “Ownership” in segment 23. Here “Holding” concerns how long someone held bitcoin, not who owned it.  
  Proposed fix: <b>Lama bitcoin dipegang.</b>
- **F9** (major, segment 27): “Menilai setiap output pada harga penutupan harian” can read as evaluating the outputs at the closing price rather than calculating the dollar value of each output using that price.  
  Proposed fix: Rantai tidak memuat harga: untuk mengetahui apakah nilai suatu jumlah dalam dolar merupakan angka bulat, studi kami <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Apakah ada yang dihargai dalam bitcoin, atau semuanya dalam dolar?] menghitung nilai setiap output dalam dolar dengan menggunakan harga penutupan harian dari sumber luar.
- **F10** (critical, segment 27): “Melewatkan sebagian jumlah” can suggest that records are omitted altogether, and “harga banyak bergerak” can suggest frequent movements. The limitation is that the closing price fails to identify some amounts as dollar-round on days when the price changes substantially.  
  Proposed fix: Harga itu adalah <b>dataset eksternal</b>, dan studi itu menyatakannya serta menjelaskan keterbatasannya: pada hari-hari ketika harga berubah banyak, penggunaan harga penutupan harian membuat sebagian jumlah yang sebenarnya bernilai bulat dalam dolar tidak teridentifikasi sebagai angka bulat.
- **F11** (major, segment 35): “Hitungan dan jumlah” can read as two words for counts. The release contains both counts and sums.  
  Proposed fix: Rilis data kami hanya berisi agregat: hasil penghitungan dan hasil penjumlahan menurut hari, kelas ukuran, atau bentuk transaksi.
- **F12** (critical, segment 35): “Satu baris per hari UTC, bentuk transaksi, dan kelas ukuran dolar” can be read as separate row groupings and does not clearly say that size classes are based on dollar value. There is one row for each combination of the three dimensions.  
  Proposed fix: Tabel harian dari <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Apakah ada yang dihargai dalam bitcoin, atau semuanya dalam dolar?], misalnya, memiliki satu baris untuk setiap kombinasi hari UTC, bentuk transaksi, dan kelas berdasarkan besaran nilai dalam dolar. <a href="/data/does-anyone-price-in-bitcoin/v1/README.md">README</a> untuk tabel itu menjelaskan setiap kolom.
- **F13** (major, segment 53): The bracketed title repeats “apa yang tak ditunjukkannya?”, which omits the limit expressed by “can't” and should match the corrected page title.  
  Proposed fix: [Dari mana data kami berasal, dan apa yang tidak dapat ditunjukkan oleh data itu?]
