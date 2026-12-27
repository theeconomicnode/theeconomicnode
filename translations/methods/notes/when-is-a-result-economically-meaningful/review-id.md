# Translation review: /id/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5cbeef033e3ca8620a3dad312bffbb8fb80ed9637999c2319d823efa1f12a32d`; 15427 tokens in, 6689 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs to preserve what the numerical comparisons refer to, distinguish limits on what is known from limits on the quantities themselves, and explain that coins being spent does not necessarily mean anyone was paid.

## Findings

- **F1** (major, segment 2): After the colon, “studi kami menetapkan” says that the studies set these values, but drops the English description’s promise to explain how they do so.  
  Proposed fix: Mengapa hasil yang nyata secara statistik belum cukup: bagaimana kami menetapkan efek terkecil yang berarti dan apa yang dapat dideteksi oleh uji dalam studi kami, sebelum melihat data.
- **F2** (critical, segment 6): “Berubah setidaknya dua kali lipat” and “perubahan yang terukur sekitar delapan kali lipat” can be read as increases. The threshold concerns the factor of change in either direction, and the example later describes a narrowing.  
  Proposed fix: Satu studi menetapkan sebelumnya bahwa kesenjangan harus menjadi setidaknya dua kali sebesar semula atau paling banyak separuhnya agar dianggap berarti. Faktor perubahan yang terukur sekitar delapan, sehingga hasilnya memenuhi ambang.
- **F3** (major, segment 6): “Selisih tipis itu dilaporkan sebagai tidak terpenuhi” makes the shortfall itself sound like the thing that was not met. It was the threshold that was not met.  
  Proposed fix: Karena hasilnya sedikit di bawah ambang, studi itu melaporkan bahwa ambang tidak terpenuhi.
- **F4** (critical, segment 9): “Itu hanya berarti” adds an exclusive claim. The English states what passing the test tells us and then identifies one specific thing it does not tell us; it does not say this is all the test can tell us.  
  Proposed fix: Hal itu menunjukkan bahwa data sulit diselaraskan dengan anggapan bahwa tidak ada perbedaan sama sekali.
- **F5** (critical, segment 9): “Efek terkecil yang akan berarti” can read as a prediction that an effect will matter, rather than as a criterion for what would count as meaningful.  
  Proposed fix: efek terkecil yang cukup besar untuk dianggap berarti, dan efek terkecil yang dapat dideteksi oleh uji
- **F6** (major, segment 11): “Setiap koin di blockchain” omits the required first-use gloss for both “koin” and “rantai.” Without the coin gloss, a reader could take this as a count of whole bitcoins rather than of separate pieces of any size.  
  Proposed fix: Ketika sebuah studi menghitung setiap koin (bagian bitcoin yang tercatat secara terpisah, berapa pun jumlah bitcoinnya) di rantai blok (blockchain), tidak ada populasi yang lebih luas yang menjadi sumber data itu
- **F7** (major, segment 16): “Ukuran hasil yang diuji” can mean the magnitude of the observed result. The English says detection capability depends on which outcome the test examines, not on how large the observed result is.  
  Proposed fix: Apa yang dapat ditunjukkan oleh desain ini untuk setiap hasil yang menjadi sasaran uji. Kemampuan deteksi bergantung pada desain dan pada hasil mana yang diuji
- **F8** (major, segment 18): “Ukuran koin dan perputaran” leaves the heading open to a reading about ordinary coins. The glossary requires a heading that uses “koin” to identify it as bitcoin.  
  Proposed fix: Contoh penerapan: ukuran dan perputaran koin bitcoin
- **F9** (major, segment 19): “Bitcoin yang disimpan dalam koin … dibelanjakan” suggests that the bitcoin was deliberately stored and then spent as payment. The English describes bitcoin contained in coins and measures how quickly it moves. This is also the first use of “dibelanjakan,” and its required gloss is missing.  
  Proposed fix: seberapa cepat bitcoin dalam koin berbagai ukuran dibelanjakan (dipindahkan, tidak selalu sebagai pembayaran), dan apakah lajunya berubah di antara tiga periode: 2014–19, 2020–22 dan 2023–25.
- **F10** (major, segment 22): “Menyingkirkan koin terbesar” can sound like physically removing the coins or taking them out of circulation. The test excludes them from the calculation.  
  Proposed fix: Uji kedua menanyakan apakah perputaran koin 100+ BTC pada 2020–22 akan berkurang setidaknya separuh jika koin terbesar (yang berisi 10.000 BTC atau lebih saat dibuat) dikeluarkan dari perhitungan.
- **F11** (critical, segment 24): “Efek yang akan berarti” can read as a future prediction. The reporting rule applies when the test cannot detect an effect large enough to matter, whether or not such an effect exists.  
  Proposed fix: jika uji tidak dapat mendeteksi efek yang cukup besar untuk dianggap berarti
- **F12** (critical, segment 26): “Rasio ukuran sekitar 8 hingga lebih dari 100” makes the numbers refer to ratios of the coin sizes themselves. In context, they refer to turnover ratios between coin-size groups.  
  Proposed fix: rasio laju perputaran antarkelompok ukuran koin sekitar 8 hingga lebih dari 100
- **F13** (major, segment 26): “Seandainya uji itu gagal” can mean the test failed to run or malfunctioned. The point is that failing to find an effect that met the threshold would have been informative.  
  Proposed fix: sehingga jika uji itu tidak menemukan efek yang mencapai ambang, hasil tersebut tetap akan memberi informasi.
- **F14** (critical, segment 27): “Persediaan koin terbesar dibatasi, tidak persis” suggests that the stock itself was restricted or capped. The limitation is that its exact size was not known; only bounds were available. “Belum terjawab oleh batas” also obscures that those bounds can leave the result unresolved.  
  Proposed fix: Dalam studi yang sama, besarnya persediaan koin terbesar hanya diketahui dalam batas-batas tertentu, bukan secara pasti. Karena itu, hasil uji ditentukan berdasarkan batas-batas tersebut, dan protokol sejak awal mencantumkan “belum jelas berdasarkan batas yang ada” sebagai salah satu kemungkinan hasil. Jika hasilnya berada di antara batas-batas itu, hasil tersebut dilaporkan sebagai belum jelas, tanpa memaksakan putusan.
- **F15** (major, segment 43): “Kode dalam catatan MIT” can be read as code in a note from MIT. MIT is the license for the code in this note.  
  Proposed fix: kode dalam catatan ini berlisensi MIT.

## Could not verify

- Whether the bracketed Indonesian titles match the titles used on the linked study pages, which were not supplied.
