# Translation review: /id/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `61552e12b8d69eb80541621dd630b95a010e618960ccaabed45452cd08fce592`; 15728 tokens in, 6907 out; about $0.10.

## Verdict

Only after the fixes below. The search description drops part of the explanation, the first uses of several Bitcoin terms need glosses, and some wording obscures the distinction between transaction structure and payment activity. Both conditional claims about the consequences of using change-detection rules also need to be explicit.

## Findings

- **F1** (major, segment 2): “Mengirim balik ke pengirim” leaves out what is sent back: money. “Memindahkan koin sendiri” omits “just” and leaves “koin” unexplained in a description that must stand alone. “Jumlah di catatan publik” can also be read as a count rather than an amount of bitcoin.  
  Proposed fix: Mengapa jumlah bitcoin yang tercatat dalam catatan publik Bitcoin bukanlah pembayaran: satu transaksi bisa membayar banyak orang, mengembalikan dana kepada pengirimnya, atau sekadar memindahkan koin milik Anda sendiri (bagian bitcoin yang tercatat secara terpisah).
- **F2** (major, segment 6): “Memiliki bitcoin senilai $100 dalam satu bagian” does not clearly say that the entire $100 is in one separate piece of bitcoin. That is the starting point for the example in which the transaction creates two new amounts.  
  Proposed fix: <b>Contoh:</b> Anda memiliki satu bagian bitcoin yang tercatat tersendiri dan bernilai $100, lalu membayar $30 kepada sebuah toko.
- **F3** (major, segment 10): “Rantai” is introduced without the required first-use gloss. A reader new to Bitcoin may not know that the heading refers to its public record.  
  Proposed fix: Apa yang sebenarnya dicatat oleh rantai blok (blockchain) Bitcoin
- **F4** (major, segment 11): “Membelanjakan” is introduced without explaining that it means moving bitcoin, not necessarily paying anyone. The ordinary purchase sense would obscure the note’s main distinction. “Dikunci pada suatu syarat” also leaves unclear that the condition must be met to spend the output.  
  Proposed fix: Dalam transaksi Bitcoin, output sebelumnya (input transaksi itu) dibelanjakan (artinya, bitcoinnya dipindahkan, tidak selalu sebagai pembayaran), dan output baru dibuat. Setiap output memuat sejumlah bitcoin yang hanya dapat dibelanjakan jika syarat tertentu dipenuhi, biasanya dengan menggunakan kunci.
- **F5** (major, segment 13): “Sats” is unexplained at first use, so a newcomer cannot place the unit in the worked example.  
  Proposed fix: Untuk membayar 30.000 sats (satu satoshi adalah seperseratus juta bagian dari satu bitcoin) dari sebuah koin yang berisi 100.000 sats, dompet membuat dua output: 30.000 untuk penerima dan sisanya, dikurangi biaya, dikembalikan ke dompet itu sendiri.
- **F6** (major, segment 14): The unexplained English label “Batching” does not tell Indonesian readers what is being grouped. Here it is the practice of putting outputs for multiple payments in one transaction, not consolidation.  
  Proposed fix: <b>Pengelompokan pembayaran (batching).</b>
- **F7** (major, segment 16): “Penyimpanan dingin” is a literal calque that can suggest temperature rather than keeping access to the bitcoin offline.  
  Proposed fix: Replace “ke penyimpanan dingin” with “ke penyimpanan luring”.
- **F8** (major, segment 17): “Lightning” appears without the required first-use explanation. Without it, a newcomer cannot tell how it is an example of payments outside the blockchain.  
  Proposed fix: Sebagian pembayaran sama sekali tidak tercatat di rantai: pembayaran melalui Lightning (jaringan pembayaran Bitcoin di luar rantai) atau di dalam akun kustodian hanya terlihat melalui transaksi yang mendanai atau menyelesaikan pembayaran tersebut.
- **F9** (major, segment 19): “Coinbase, yaitu transaksi yang membuat bitcoin baru bagi penambang” defines the excluded transaction by new issuance alone. The filter excludes outputs in coinbase transactions as a class, including amounts attributable to transaction fees.  
  Proposed fix: Replace “dan bukan dalam transaksi coinbase, yaitu transaksi yang membuat bitcoin baru bagi penambang” with “dan tidak berasal dari transaksi coinbase, yaitu transaksi pertama dalam satu blok yang digunakan untuk memberikan imbalan kepada penambang”.
- **F10** (major, segment 26): “Kenaikan ‘output berjumlah dolar bulat’” can be read as an increase in the dollar amounts themselves, rather than those outputs becoming more common. “Penarikan batch” also leaves unclear that the withdrawals are processed together.  
  Proposed fix: Jika output dengan jumlah bulat dalam dolar makin sering muncul, itu bisa berarti lebih banyak orang memilih jumlah dalam dolar, atau sekadar lebih banyak penarikan dalam jumlah dolar yang diproses secara berkelompok.
- **F11** (major, segment 28): “Pengelompokan berdasarkan bentuk mempersempit campuran aktivitas dalam tiap kelompok” can imply that classifying transactions changes the activities in each group. The English says that shape narrows the possibilities without identifying the purpose.  
  Proposed fix: Bentuk transaksi mempersempit kemungkinan jenis aktivitas yang tercakup, tetapi tidak menunjukkan tujuan transaksi tersebut.
- **F12** (major, segment 29): “Membuang kembalian” suggests throwing away the funds returned as change. The heading is about excluding change outputs from the analysis.  
  Proposed fix: Mengapa kami tidak sekadar mengecualikan output kembalian dari penghitungan
- **F13** (critical, segment 31): “Yang akan menimbulkan tren tersendiri” and “aturan itulah yang akan menentukan hasilnya” can read as predictions. In English, both consequences are conditional on using the rules, which the researchers did not use.  
  Proposed fix: End the first reason with “dan tingkat kesalahannya berubah seiring waktu ketika perangkat lunak dompet berubah. Jika aturan seperti itu dipakai, perubahan tingkat kesalahan tersebut akan menimbulkan tren tersendiri.” Replace “; aturan itulah yang akan menentukan hasilnya” with “. Jika aturan itu dipakai, aturan itu sendiri yang akan menentukan hasilnya.”
- **F14** (major, segment 36): “Pembayaran off-chain” leaves a technical term in English instead of using the fixed term “di luar rantai”, obscuring one of the stated limits.  
  Proposed fix: Replace “termasuk kembalian dan pembayaran off-chain bila relevan” with “termasuk kembalian dan pembayaran di luar rantai bila relevan”.
- **F15** (major, segment 39): “Menghitung output per hari UTC, bentuk transaksi, dan kategori nilai dalam dolar” does not clearly say that the file counts outputs for each combination of the three fields. It can be read as describing separate breakdowns.  
  Proposed fix: Tabel di atas berasal dari berkas data yang diterbitkan bersama studi, <a href="/data/does-anyone-price-in-bitcoin/v1/econ_shape.csv">econ_shape.csv</a> (CC0), yang mencatat jumlah output untuk setiap kombinasi hari (UTC), bentuk transaksi, dan kategori nilai dalam dolar.
- **F16** (major, segment 42): “Ukuran on-chain” uses unexplained English jargon in the statement of scope, even though the glossary supplies the Indonesian term. The limitation concerns what a measure based on the blockchain record can mean.  
  Proposed fix: Catatan ini menjelaskan bagaimana struktur transaksi membatasi makna ukuran yang didasarkan pada data di rantai.
- **F17** (major, segment 43): “Studi itu menghitung jumlah” can be read as saying that the study calculates a total. The English identifies what it counts: separately recorded amounts, not payments.  
  Proposed fix: Angka-angka dari studi itu digunakan dalam tabel di halaman ini. Studi itu menghitung berapa banyak jumlah bitcoin yang tercatat secara terpisah, bukan berapa banyak pembayaran.

## Could not verify

- Whether “Apa yang tidak ditunjukkan” in segment 36 exactly matches the heading used on the Indonesian study pages.
- The official Indonesian title of the linked study. Segments 9 and 43 give different bracketed translations (“dolar AS” and “dolar”); both should use the published Indonesian title.
