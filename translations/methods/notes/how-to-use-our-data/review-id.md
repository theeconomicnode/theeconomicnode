# Translation review: /id/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `136618f75f1d01821f5f1cb8a8affbbcc1abca89f7500237f2981bfd6c042e3d`; 16362 tokens in, 4034 out; about $0.07.

## Verdict

Only after the fixes below. The Indonesian description drops the fact that readers will reproduce an already published finding, and several passages need clarification so readers can identify what the table counts, what unit it uses, and which values to change when exploring the data.

## Findings

- **F1** (major, segment 2): “Hasilkan kembali temuan” omits “published.” The standalone description no longer tells readers that the exercise reproduces a finding that has already been published.  
  Proposed fix: reproduksi temuan yang telah dipublikasikan dengan beberapa baris kode
- **F2** (major, segment 6): The translated study title uses “dihargai” and “semuanya dolar,” which do not clearly express that the question is about the currency in which prices are set.  
  Proposed fix: [Apakah ada yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F3** (major, segment 9): In “membangun ulang sebuah temuan yang diterbitkan dalam beberapa baris,” “dalam beberapa baris” can describe how the finding was published rather than how to reproduce it.  
  Proposed fix: cara menggunakan beberapa baris kode untuk mereproduksi temuan yang telah dipublikasikan
- **F4** (major, segment 9): The translated study title uses “dihargai” and “semuanya dolar,” obscuring the question of which currency prices are set in.  
  Proposed fix: [Apakah ada yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F5** (major, segment 16): The translated study title uses “dihargai” and “semuanya dolar,” obscuring the question of which currency prices are set in.  
  Proposed fix: [Apakah ada yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F6** (major, segment 24): “Menghitung output transaksi per hari UTC, bentuk transaksi ..., dan kelas nilai output dalam dolar” can read as a list of three things the table counts. It counts outputs; day, transaction shape, and dollar size class are how those counts are grouped.  
  Proposed fix: Tabel ini menampilkan jumlah output transaksi menurut hari UTC, bentuk transaksi (<code>simple</code>, <code>batch</code>, <code>consolidation</code>, <code>other</code>), dan kelas nilai output dalam dolar (<code>small</code>: di bawah $100, <code>mid</code>, <code>large</code>: di atas $10.000).
- **F7** (major, segment 25): The first use of “sats” leaves the unit unexplained, so readers new to Bitcoin cannot place either threshold.  
  Proposed fix: Untuk "kelipatan 10.000 sats" (satu sat adalah seperseratus juta bagian dari satu bitcoin), jumlahkan hitungan pada kolom dari 10.000 ke atas;
- **F8** (major, segment 41): “Ubah <code>size</code> menjadi <code>large</code>” and “Ubah <code>shape</code> menjadi <code>batch</code>” can be read as instructions to replace the column names, rather than to change the values selected in those columns.  
  Proposed fix: Ubah nilai yang dipilih untuk <code>size</code> menjadi <code>large</code> untuk melihat pola kebalikannya pada output besar (lihat temuan tentang output besar). Ubah nilai yang dipilih untuk <code>shape</code> menjadi <code>batch</code> untuk melihat apa bedanya transaksi batch (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [ketika sebuah transaksi bukan pembayaran] menjelaskan mengapa itu penting).
- **F9** (major, segment 43): “Dolar pertama kali memimpin” leaves it unclear what is ahead of what and can sound like a claim about the dollar itself rather than a comparison of the measured shares.  
  Proposed fix: aturan untuk menentukan tahun pertama ketika proporsi output bernilai bulat dalam dolar melampaui proporsi pembanding dalam sats
- **F10** (major, segment 44): The gloss “jaringan pembayaran di luar rantai” leaves “rantai” unexplained at its first use, obscuring which ledger does not record these payments.  
  Proposed fix: Lightning (jaringan pembayaran di luar rantai blok (blockchain) Bitcoin)
- **F11** (major, segment 47): The translated study title uses “dihargai” and “semuanya dolar,” obscuring the question of which currency prices are set in.  
  Proposed fix: [Apakah ada yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]

## Could not verify

- The exact Indonesian heading corresponding to “What it doesn't show” in segment 44 was not supplied, so the section reference could not be checked against the heading it points to.
