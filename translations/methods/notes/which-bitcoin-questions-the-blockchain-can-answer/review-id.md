# Translation review: /id/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `7291c5bb5a3cb3b0d6d6225c29006a9e7999a94cd7149b6a137e0cd9a9f07fb5`; 9941 tokens in, 6241 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the description, make clear which records and measurements the methods use, and preserve the limits on what the evidence can establish.

## Findings

- **F1** (major, segment 2): “catatan Bitcoin” omits that the record is public, and “ke klaim on-chain” does not make explicit that the map applies to any on-chain claim.  
  Proposed fix: Peta empat bagian: apa yang dapat dan tidak dapat dijawab berdasarkan catatan publik Bitcoin, cara kami menggunakannya sebelum merancang studi, dan cara menerapkannya pada klaim on-chain apa pun.
- **F2** (major, segment 9): “transaksi berikutnya” can mean the immediately following transaction. The English says outputs can be spent by later transactions, not necessarily the next one.  
  Proposed fix: Replace “dapat dibelanjakan oleh transaksi berikutnya” with “dapat dibelanjakan oleh transaksi yang terjadi kemudian”.
- **F3** (major, segment 13): The first standalone use of “chain” is in a category heading. It is not defined as shorthand for the “blockchain” introduced in segment 9, so readers can mistake it for a different record. The same terminology issue recurs in segments 15, 16, 18, 19, 20, 25, 26, 28, 29, 31, 33, 35, 36, 43, 46, 47 and 48.  
  Proposed fix: <b>1. Sama sekali tidak ada di blockchain</b>. In the other listed segments, replace standalone “chain” or “Chain” with “blockchain” or “Blockchain”, respectively. Leave “on-chain” unchanged.
- **F4** (critical, segment 29): “perusahaan swasta” means private-sector companies, which can include publicly traded companies. The English limitation concerns privately held companies, in contrast to the public company in the preceding sentence.  
  Proposed fix: Replace “atau perusahaan swasta” with “atau perusahaan tertutup”.
- **F5** (critical, segment 32): “dipilah menurut usia dan jumlah” can mean sorting by age and the number of coins, rather than by age and the amount of bitcoin in each coin. “terlalu bervariasi” also leaves unclear that the problem is noise in the difference estimated from the two separate samples.  
  Proposed fix: Namun sampel tidak cukup untuk menyusun ulang seluruh persediaan koin pada suatu tanggal di masa lalu dan memilahnya menurut usia serta besarnya jumlah bitcoin pada setiap koin, karena koin yang tercipta dan koin yang dibelanjakan diambil sampelnya secara terpisah, sehingga selisih yang diperkirakan dari kedua sampel itu terlalu dipengaruhi variasi pengambilan sampel untuk diandalkan.
- **F6** (major, segment 33): In “uji kebulatan jumlah bitcoin yang disesuaikan dengan besar jumlahnya”, the relative clause can attach to the bitcoin amounts, suggesting that the amounts are adjusted. The English says the test itself scales with the size of the amount.  
  Proposed fix: Replace the phrase with “pengujian apakah jumlah bitcoin tergolong bulat, dengan skala pengujian yang mengikuti besarnya jumlah tersebut”.
- **F7** (critical, segment 40): The unqualified “harga per jam, atau per blok, bisa” reads as saying that finer-grained prices can separate the two effects. The English “could” presents full separation as a possibility, not an established capability.  
  Proposed fix: Dengan harga harian, keduanya tidak dapat dipisahkan sepenuhnya; data harga per jam atau per blok mungkin cukup untuk memisahkan keduanya sepenuhnya.
- **F8** (critical, segment 41): “pengukuran yang lebih baik seperti apa yang dapat menjawab pertanyaan itu” says what measurement could answer the question, but loses the force of “would settle it”: the measurement would resolve the uncertainty.  
  Proposed fix: Replace the phrase with “perbaikan pengukuran apa yang akan memberikan jawaban yang meyakinkan atas pertanyaan itu”.
- **F9** (major, segment 43): “menjalankan ukuran tersebut pada data sintetis” reads as running a quantity or metric value on the data. The example is about applying the measurement procedure to data for which the true answer is already known.  
  Proposed fix: Replace “dengan menjalankan ukuran tersebut pada data sintetis yang jawaban sebenarnya diketahui” with “dengan menerapkan metode pengukuran itu pada data sintetis yang jawaban sebenarnya sudah diketahui”.
- **F10** (critical, segment 46): “(teramati)” labels the spending as observed. The English “(observable)” classifies it as something that can be observed, in contrast to selling and ownership duration.  
  Proposed fix: Replace “(teramati)” with “(dapat diamati)”.

## Could not verify

Nothing listed.
