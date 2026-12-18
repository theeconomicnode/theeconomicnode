# Translation review: /id/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5fdafb299452e36006515207ae22ce949110875b2401402a2f196c74f1ae49e9`; 8019 tokens in, 4234 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to make clear that both null results and narrower claims are published, that the rounding comparisons use the same outputs, and that MIT applies to the code in the note.

## Findings

- **F1** (major, segment 2): “Prediksi yang gagal atau menyempit” says that the prediction itself narrows. The English says that the prediction holds only in a more limited form.  
  Proposed fix: prediksi yang gagal atau hanya terbukti dalam cakupan yang lebih sempit
- **F2** (critical, segment 2): In “aturan tetap, hasil nihil, klaim lebih sempit yang dipublikasikan,” “yang dipublikasikan” applies only to the narrower claims. The English says that null results are published too. “Aturan tetap” also omits that these are rules for deciding outcomes.  
  Proposed fix: aturan pengambilan keputusan yang sudah ditetapkan, publikasi hasil nihil dan klaim yang lebih sempit, serta alasan mengapa semua itu penting.
- **F3** (major, segment 16): “Dalam pengujian pertamanya, yang aturannya telah dibekukan” identifies the test as the study’s first test overall and then says its rules were frozen. The English identifies it only as the first frozen test.  
  Proposed fix: Pengujian pertama dalam studi itu yang aturannya dibekukan memprediksi hal yang sama untuk bitcoin: koin berukuran lebih kecil akan lebih sering dibelanjakan daripada koin berukuran besar.
- **F4** (major, segment 20): “Jumlah kecil on-chain” can refer to a small count rather than small monetary amounts. In the 1.000 sats comparison, “nilai dalam bitcoin ... daripada nilai dalam dolar” can also be read as comparing two sets of amounts rather than checking the same outputs for roundness in both currencies.  
  Proposed fix: Studi kami <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Apakah ada yang menetapkan harga dalam bitcoin?] menanyakan apakah jumlah bernilai kecil yang tercatat on-chain kini lebih sering bulat dalam dolar daripada dalam bitcoin. Jawabannya bergantung pada apa arti "bulat dalam bitcoin". Jika kelipatan tepat 10.000 sats dijadikan tolok ukur kebulatan dalam bitcoin, di antara output bernilai kecil pada 2025 lebih banyak yang bernilai bulat dalam dolar daripada dalam bitcoin. Dengan tolok ukur bitcoin yang lebih halus, yaitu kelipatan 1.000 sats, output tersebut masih lebih sering bernilai bulat dalam bitcoin daripada dalam dolar.
- **F5** (major, segment 21): The quoted finding “nilai dalam bitcoin masih lebih sering bulat daripada nilai dalam dolar” repeats the ambiguity between two sets of values and two roundness checks on the same values.  
  Proposed fix: "dengan tolok ukur bitcoin yang lebih halus, kebulatan dalam bitcoin masih lebih sering dijumpai daripada kebulatan dalam dolar."
- **F6** (major, segment 23): “Paling banyak 47,2%, terhadap batas ... sebesar 50%” can make 50% sound like the reference used to calculate the reduction. The reduction was at most 47.2%; 50% was the separate decision threshold.  
  Proposed fix: Dalam studi ukuran koin, mengeluarkan koin yang paling besar dari analisis menurunkan perputaran koin 100+ BTC pada 2020–22 paling banyak 47,2%, sedangkan ambang yang telah dinyatakan sebelumnya adalah 50%.
- **F7** (major, segment 40): “Kode dalam catatan MIT” can be read as code in an MIT note rather than code in this note licensed under MIT.  
  Proposed fix: Teks berlisensi <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; kode dalam catatan ini berlisensi MIT. <a href="/licence/">Rincian</a>

## Could not verify

Nothing listed.
