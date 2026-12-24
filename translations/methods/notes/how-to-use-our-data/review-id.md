# Translation review: /id/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1e0d0c1448d6d564c411292c312a9c4e4564595122dc2dfa574ec3de8fca2794`; 16363 tokens in, 4473 out; about $0.08.

## Verdict

Only after the fixes below. The description omits that readers will reproduce an already published finding, and the translation needs to make clear what the reported percentages count and what the example study means by pricing in bitcoin or dollars.

## Findings

- **F1** (major, segment 2): “Hasilkan kembali temuan” omits “published.” The standalone description should make clear that the exercise reproduces a finding already published, rather than producing a new one.  
  Proposed fix: Lihat sendiri angka di balik studi Bitcoin: unduh datanya, reproduksi temuan yang telah diterbitkan dengan beberapa baris kode, dan coba jawab pertanyaan Anda sendiri.
- **F2** (major, segment 6): “Dihargai dalam bitcoin, atau semuanya dolar” can be read as a comparison of valuations rather than of the currencies in which prices are set. “Baris tahun 2025 untuk jumlah kecil” can also be read as selecting rows with low counts rather than rows in the small-value category.  
  Proposed fix: <b>Contoh:</b> berkas di balik <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang harganya ditetapkan dalam bitcoin, atau semuanya dalam dolar?] memiliki satu baris untuk setiap hari. Di spreadsheet, pilih baris tahun 2025 untuk kategori jumlah bernilai kecil, jumlahkan tiga kolom, lalu lakukan satu perhitungan sederhana. Hasilnya 3,9%, sama dengan angka yang dilaporkan studi itu.
- **F3** (major, segment 9): “Temuan yang diterbitkan dalam beberapa baris” can make “dalam beberapa baris” describe how the finding was published rather than how to reproduce it. The translated study title also blurs the distinction between valuing something and setting its price in a currency.  
  Proposed fix: Catatan ini menunjukkan cara memuat data, cara menggunakan beberapa baris kode untuk mereproduksi temuan yang sudah diterbitkan, dan cara melanjutkan analisis, dengan studi kami <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang harganya ditetapkan dalam bitcoin, atau semuanya dalam dolar?] sebagai contoh.
- **F4** (critical, segment 13): “Pangsa koin ini” can be read as a share of one coin or of a quantity of bitcoin. The 3.9% refers to a share of the coins counted. The first use of “koin” also lacks the required definition.  
  Proposed fix: Hitung (<code>usd_near</code> dikurangi setengah dari <code>usd_bg</code>) dibagi <code>n</code>. Hasilnya seharusnya 3,9%: persentase koin dalam kelompok ini yang nilainya dalam dolar bulat, setelah dikoreksi untuk memperhitungkan hasil yang terjadi secara kebetulan. Satu koin adalah satu bagian terpisah dari bitcoin, berapa pun ukurannya. Angka itu sama dengan yang dilaporkan dalam studi.
- **F5** (major, segment 16): “Dihargai dalam bitcoin, atau semuanya dolar” does not clearly ask which currency prices are set in.  
  Proposed fix: [Adakah yang harganya ditetapkan dalam bitcoin, atau semuanya dalam dolar?]
- **F6** (major, segment 25): The first use of “sats” leaves the unit unexplained, so a reader unfamiliar with Bitcoin cannot tell what the thresholds measure.  
  Proposed fix: Before “Untuk "kelipatan 10.000 sats"”, insert: “Satu sat adalah seperseratus juta dari satu bitcoin.”
- **F7** (critical, segment 29): “5,6% adalah kelipatan 1.000 sats” reads as though the percentage itself were a multiple of 1,000 sats. The finding is that 5.6% of the same outputs had values that were multiples of 1,000 sats.  
  Proposed fix: Temuan lain menambahkan bahwa 5,6% dari output tersebut bernilai kelipatan 1.000 sats.
- **F8** (major, segment 44): “Di luar rantai” introduces “rantai” without identifying it as Bitcoin’s blockchain. “Akun kustodian” can also mean accounts belonging to custodians, rather than accounts managed by a custodian.  
  Proposed fix: Tabel ini menghitung output, termasuk kembalian, menilainya dengan harga penutupan harian, dan tidak dapat melihat pembayaran yang dilakukan lewat Lightning, jaringan pembayaran di luar rantai blok (blockchain) Bitcoin, atau di dalam akun yang dikelola oleh kustodian.
- **F9** (major, segment 47): “Dihargai dalam bitcoin, atau semuanya dolar” does not clearly ask which currency prices are set in.  
  Proposed fix: [Adakah yang harganya ditetapkan dalam bitcoin, atau semuanya dalam dolar?]

## Could not verify

- Segment 44: The Indonesian study heading corresponding to “What it doesn't show” was not supplied, so I could not verify that the quoted heading matches the section it refers to.
