# Translation review: /id/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6f1afb09eb52b9f5f56e4e5c3740869aaa178b416019eefdf0bad1ad798d7d02`; 8412 tokens in, 4213 out; about $0.03.

## Verdict

Only after the fixes below. The translation obscures what the data cannot separate, leaves the denominators of two reported shares unclear, and can make a consistent measurement method sound like an unchanged result.

## Findings

- **F1** (major, segment 2): “Dampaknya pada ukuran Bitcoin” reduces distortion to an unspecified effect and can sound like an effect on Bitcoin’s size. “Cara kami menanganinya” also omits that the description is about how the studies handle these patterns.  
  Proposed fix: Mengapa output on-chain bukan pembayaran: kembalian, batching, konsolidasi, dan transfer ke diri sendiri; bagaimana pola-pola ini mendistorsi metrik Bitcoin; serta bagaimana studi kami menanganinya.
- **F2** (major, segment 5): The linked citation replaces “Does anyone price in bitcoin?” with its Indonesian translation. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Apakah ada yang memasang harga dalam bitcoin?]
- **F3** (major, segment 14): “Orang asing” can mean a foreign national. The comparison is with paying someone you do not know, regardless of nationality.  
  Proposed fix: tampak sama di rantai dengan membayar orang yang tidak dikenal.
- **F4** (major, segment 25): “Di semua ukuran dolar” does not clearly say that the percentages pool outputs across all categories of value in dollars.  
  Proposed fix: Dalam tabel yang sama untuk 2025, jika semua kategori nilai dalam dolar digabungkan, 4,5% output dalam transaksi sederhana adalah kelipatan tepat dari 10.000 sats, dibandingkan dengan 3,8% dalam batch dan 2,7% dalam konsolidasi.
- **F5** (major, segment 26): “Bukan label tentang untuk apa transaksi itu” reduces what the transaction actually was to its purpose. “Bentuk mempersempit campuran” does not clearly explain that grouping by shape gives a narrower mix of activities without identifying the purpose of any transaction.  
  Proposed fix: Bentuk transaksi adalah kelas struktural, bukan label yang menyatakan jenis aktivitas yang sebenarnya terjadi. Transaksi sederhana dapat memuat pembayaran, penarikan, atau transfer ke diri sendiri. Sebuah batch dapat berasal dari bursa, pemroses pembayaran, atau layanan kustodian mana pun. Pengelompokan berdasarkan bentuk mempersempit campuran aktivitas yang dianalisis. Bentuk transaksi tidak mengidentifikasi tujuannya.
- **F6** (major, segment 28): “Jumlah yang janggal” means an unusual or anomalous amount. Here “odd amount” means the non-round amount, in contrast to the round amount.  
  Proposed fix: Aturan lain yang banyak dijelaskan mengasumsikan bahwa jumlah bulat adalah pembayaran dan jumlah yang tidak bulat adalah kembalian (<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>).
- **F7** (critical, segment 29): “Porsi dolar maupun porsi bitcoin” can sound like shares of the currencies themselves. In “data tidak dapat memisahkannya,” the pronoun can refer to those shares rather than to change. The limitation is that the data cannot separate change outputs from other outputs.  
  Proposed fix: Karena itu, studi ini menghitung setiap output, termasuk kembalian, dan menyatakan dengan jelas bahwa kembalian dapat menggeser proporsi output yang jumlahnya bulat dalam dolar atau proporsi output yang jumlahnya bulat dalam bitcoin, dan bahwa data tidak dapat memisahkan output kembalian dari output lainnya.
- **F8** (critical, segment 30): “Ukuran itu sama pada 2013 dan 2025” can be read as saying the measured value was identical in the two years. The English says the same measure was used, not that it gave the same result.  
  Proposed fix: Sebagai gantinya, cara pengukurannya sama untuk data 2013 dan 2025, dan tidak ada asumsi siapa pun yang tersembunyi dalam pengukuran itu.
- **F9** (major, segment 37): “Kelas ukuran dolar” does not clearly identify the grouping variable: the category of an output’s value in dollars.  
  Proposed fix: yang menghitung jumlah output menurut hari UTC, bentuk transaksi, dan kategori nilai dalam dolar.
- **F10** (critical, segment 37): The repeated wording “porsi output tiap bentuk” leaves the two denominators unclear. The first proportion is taken across all outputs; the second is taken only among outputs of the given shape.  
  Proposed fix: Skrip ini hanya memakai pustaka standar Python dan mencetak, untuk setiap bentuk transaksi, proporsi seluruh output yang berasal dari transaksi dengan bentuk tersebut serta proporsi di antara output bentuk tersebut yang merupakan kelipatan tepat dari 10.000 sats.

## Could not verify

- The rows of the table and the body of the Python script are not included in the supplied segments, so their preservation in the translation could not be checked.
