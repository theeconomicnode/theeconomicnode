# Translation review: /id/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `469e6f98dfa1b9959f3c1ffece59327a8eddd0539b6a965e7dbd750be8d514fe`; 11909 tokens in, 5527 out; about $0.04.

## Verdict

Only after the fixes below. The translation blurs the distinction between a lock and its keys, misstates part of the sample and the hypothetical reversal, and omits a limitation from the description. The description also needs the complete English source before publication.

## Findings

- **F1** (major, segment 1): “Koin Bitcoin besar” refers to large coins rather than preserving the comparison in “bigger.” The standalone title also leaves “multisig” unexplained for Indonesian readers.  
  Proposed fix: Apakah koin Bitcoin yang lebih besar lebih sering memiliki aturan penguncian yang mencantumkan beberapa kunci?
- **F2** (critical, segment 2): “Dikunci pada beberapa kunci sekaligus” blurs the difference between an arrangement that names several keys and one that requires several keys to sign. The fourfold comparison is between the proportions of coins showing this kind of lock in the two size groups.  
  Proposed fix: Dari 2017 hingga 2025, proporsi koin bitcoin berukuran menengah dengan aturan penguncian yang mencantumkan beberapa kunci sekaligus lebih dari empat kali proporsi koin yang sangat kecil dengan aturan penguncian seperti itu.
- **F3** (critical, segment 2): The translation stops after the comparison with “koin sangat kecil” and omits “A newer kind of coin can hide this,” a limitation on what can be observed. It also omits the final English fragment “This counts,” whose continuation is not supplied.  
  Proposed fix: Tambahkan: “Jenis koin yang lebih baru dapat menyamarkan hal ini.” Lengkapi teks sumber setelah “This counts” sebelum menerjemahkan bagian terakhir.
- **F4** (major, segment 5): “Memakai multisig” leaves the heading’s central term unexplained for Indonesian readers and does not distinguish a lock naming several keys from a requirement for several signatures.  
  Proposed fix: Apakah koin Bitcoin yang lebih besar lebih sering memiliki aturan penguncian yang mencantumkan beberapa kunci?
- **F5** (critical, segment 8): “Koin yang dibelanjakan sendiri” can mean coins spent by the spender personally, rather than coins spent without any other coin in the same transaction. It obscures the sample restriction.  
  Proposed fix: Di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama,
- **F6** (critical, segment 8): “Menunjukkan kunci yang menyebut beberapa kunci” uses “kunci” for both the lock and the keys it names, obscuring what was counted in the comparison.  
  Proposed fix: proporsi koin berukuran 0,1 hingga 1 bitcoin yang terlihat memiliki aturan penguncian yang mencantumkan beberapa kunci lebih dari empat kali proporsi serupa pada koin di bawah 0,01 bitcoin, selama periode 2017 hingga 2025.
- **F7** (critical, segment 8): “Menyembunyikan satu dari setiap pembelanjaan satu kunci” reads as hiding a spend rather than hiding one multi-key lock within each one-key spend. “Berbalik sebagai estimasi titik” also obscures that it is the estimated direction of the gap that would reverse.  
  Proposed fix: Jika jenis koin yang lebih baru menyembunyikan satu aturan penguncian yang mencantumkan beberapa kunci setiap kali koin dibelanjakan dengan satu kunci, estimasi titik selisih untuk periode 2023 hingga 2025 akan berbalik arah.
- **F8** (major, segment 9): “Apa yang tidak ditetapkan” means what was not set or specified, rather than what the finding does not establish.  
  Proposed fix: Hal yang tidak dapat disimpulkan dari temuan ini
- **F9** (critical, segment 10): “Kuncinya” and “Sebuah kunci bisa menyebut beberapa kunci” mistake the lock for a key. “Hanya membutuhkan satu tanda tangan” also leaves out that only one of the listed keys may be needed to sign.  
  Proposed fix: Ukuran sebuah koin bukan kekayaan siapa pun, dan aturan pengunciannya bukan ukuran seberapa aman koin itu pada saat itu. Aturan penguncian dapat mencantumkan beberapa kunci, tetapi tetap hanya memerlukan tanda tangan dari salah satunya.
- **F10** (major, segment 12): “Jangan membaca ini sebagai pemegang besar” does not clearly convey the warning against inferring that people with large bitcoin holdings are more careful.  
  Proposed fix: Jangan menyimpulkan dari temuan ini bahwa pemegang bitcoin dalam jumlah besar lebih berhati-hati.
- **F11** (major, segment 12): “Gambaran bertanggal” suggests a description bearing a date, rather than a snapshot limited to the period studied.  
  Proposed fix: Temuan ini menggambarkan bagaimana koin dari berbagai ukuran dikunci saat dibelanjakan pada periode yang dikaji.
- **F12** (critical, segment 12): “Menurut ukuran bitcoin” does not clearly identify the grouping variable as the amount of bitcoin in each coin. “Dolar AS” specifies a currency that the supplied English calls only “dollar.”  
  Proposed fix: Polanya bergantung pada cara koin dikelompokkan: menurut jumlah bitcoin dalam tiap koin atau menurut nilainya dalam dolar.
- **F13** (major, segment 13): “Memiliki kunci dengan lebih banyak kunci” renders both “locks” and “keys” as “kunci,” making the bracketed study title read as if keys contain other keys.  
  Proposed fix: [Apakah koin Bitcoin yang lebih besar memiliki aturan penguncian yang mencantumkan lebih banyak kunci?]

## Could not verify

- Segment 2: The English description ends at “This counts,” so the intended scope and translation of its last clause cannot be verified.
- Segment 12: The supplied English does not identify which dollar currency was used.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation blurs the distinction between a lock and its keys, makes the frequency comparison less precise, and obscures both the sensitivity check and the limit on what the study establishes.

- **F14** (critical, segment 2): In this standalone description, “kunci yang menyebut beberapa kunci” calls both the lock and the keys “kunci,” obscuring what was counted. “Lebih dari empat kali lebih sering” leaves the ratio ambiguous, and “koin kecil” drops the distinction between “small” and “tiny.”  
  Proposed fix: Dari 2017 sampai 2025, proporsi koin bitcoin berukuran sedang yang tercatat memiliki aturan penguncian yang mencantumkan beberapa kunci lebih dari empat kali proporsi pada koin bitcoin berukuran sangat kecil.
- **F15** (critical, segment 8): “Dibelanjakan sendirian” does not clearly identify coins moved without any other coin in the same transaction. “Kunci yang menyebut beberapa kunci” conflates the lock with its keys, and “lebih dari empat kali lebih sering” does not express the frequency ratio unambiguously.  
  Proposed fix: Pada periode 2017 sampai 2025, di antara koin yang dibelanjakan tanpa koin lain dalam transaksi yang sama, proporsi koin berukuran 0,1 sampai 1 bitcoin yang tercatat memiliki aturan penguncian yang mencantumkan beberapa kunci lebih dari empat kali proporsi pada koin berukuran di bawah 0,01 bitcoin.
- **F16** (critical, segment 8): “Menyembunyikan satu dari setiap pembelanjaan satu kunci” reads as hiding one of the spends. The hypothetical is that a lock naming several keys was hidden in every spend of the newer type that appeared to have one key. “Pembelanjaan” can also suggest a purchase rather than a coin movement.  
  Proposed fix: Jika setiap kali koin dari jenis yang lebih baru dibelanjakan dengan hanya satu kunci yang terlihat ternyata ada aturan penguncian tersembunyi yang mencantumkan beberapa kunci,
- **F17** (critical, segment 8): “Selisih 2023 sampai 2025” can be read as a difference between the two years rather than the gap measured over that period. “Akan berbalik sebagai estimasi titik” obscures that it is the point estimate of the gap that would change sign.  
  Proposed fix: estimasi titik untuk selisih pada periode 2023 sampai 2025 akan berubah tanda.
- **F18** (critical, segment 9): “Apa yang tidak ditunjukkan” means what was not shown. The English heading is about what the evidence does not establish, even though it does show a pattern.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F19** (major, segment 13): “Pemotongan data yang berbeda” suggests truncating or deleting data rather than examining a different selection or grouping of it.  
  Proposed fix: Ingin hal ini diuji untuk periode lain atau dengan data yang dipilah dengan cara lain?
- **F20** (major, segment 15): “Lihat ukuran” does not say what is sized and can be mistaken for a reference to coin sizes. The link refers to the available scopes of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan cakupan analisis dan contoh pertanyaan</a>
