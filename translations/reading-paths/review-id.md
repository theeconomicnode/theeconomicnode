# Translation review: /id/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4a4a6e58d4d59334a35fc39acf8e9e2378b4c5be51b1af550f187a94df88c47f`; 10051 tokens in, 3649 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between exploiting and breaking rules, state the rounding comparison and study limitations more precisely, and avoid making the fee-rate finding more specific than the English.

## Findings

- **F1** (major, segment 2): “Temuan studi kami dan batasannya” replaces the specific promise to explain what the studies cannot show with a general reference to limitations. “Batasannya” can also refer to the findings rather than the studies.  
  Proposed fix: Baru mengenal ekonomi Bitcoin? Mulai dari pertanyaan sederhana, misalnya apakah bitcoin dibelanjakan atau disimpan, lalu lihat apa yang ditemukan studi kami dan apa yang tidak dapat ditunjukkan oleh studi tersebut.
- **F2** (major, segment 5): “Melanggarnya” means breaking the rules. “Bending them” asks whether miners would exploit how the rules work, not necessarily violate them.  
  Proposed fix: Apakah penambang mengikuti aturan ketika menyiasatinya akan menguntungkan?
- **F3** (major, segment 25): “Apakah pola itu semata-mata mencerminkan usia koin yang lebih tua” recasts the question as whether coin age fully explains the pattern. The English asks whether the coins simply got older over time.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini melihat seberapa sering bitcoin yang ada dibelanjakan secara keseluruhan dan menanyakan apakah koin-koin itu sekadar bertambah tua.
- **F4** (major, segment 36): “Pembulatan” can read as an operation performed on the recorded amounts. The English is referring to the observed pattern of which amounts are round.  
  Proposed fix: Pola angka bulat menunjukkan bagaimana jumlah ditulis di blockchain, bukan apa yang dipikirkan orang atau berapa harga sesuatu.
- **F5** (major, segment 38): “Satuan bulat utama bitcoin” makes the units themselves sound round or whole. The comparison is with amounts that are round when expressed in Bitcoin’s main units for assessing roundness, as made clearer in segments 9 and 32.  
  Proposed fix: Jumlah kecil yang tercatat di jaringan Bitcoin kini lebih sering berupa angka bulat jika dinyatakan dalam dolar daripada jika dinyatakan dalam satuan utama yang menjadi patokan untuk angka bulat dalam bitcoin, terutama karena jumlah yang bulat dalam bitcoin kini jauh lebih jarang.
- **F6** (major, segment 39): “Dan seberapa sering dalam bitcoin” leaves out the second mention of roundness and can be read as asking how often amounts are expressed in bitcoin at all.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini mengukur seberapa sering jumlah berupa angka bulat dalam dolar dan seberapa sering jumlah berupa angka bulat dalam bitcoin.
- **F7** (major, segment 43): “Membayar lebih dari bagiannya” leaves unclear what share is meant. The question is whether small users bear more of the fees than they fairly should.  
  Proposed fix: Apakah pengguna kecil pada akhirnya menanggung biaya melebihi porsi yang sewajarnya mereka tanggung?
- **F8** (critical, segment 45): “Kenaikan tarif biaya terbesar” says the cheapest transactions saw the largest increase. “Moved most” states that they saw the largest change without specifying the direction in this clause.  
  Proposed fix: Dari 2016 hingga 2024, ketika blok datang 10% lebih lambat, tarif biaya tipikal sekitar 36% lebih tinggi, dan tarif biaya untuk transaksi termurah mengalami perubahan paling besar.
- **F9** (critical, segment 60): “Kenaikan tarif biaya terbesar” says the cheapest transactions saw the largest increase. “Moved most” states that they saw the largest change without specifying the direction in this clause.  
  Proposed fix: Dari 2016 hingga 2024, ketika blok datang 10% lebih lambat, tarif biaya tipikal sekitar 36% lebih tinggi, dan tarif biaya untuk transaksi termurah mengalami perubahan paling besar.
- **F10** (major, segment 61): “Waktu blok” can be read as a block’s recorded timestamp. Here “block timing” refers to how quickly blocks arrive, as the following clause makes clear.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini melihat laju kemunculan blok dari sisi pengguna: tarif biaya lebih tinggi ketika blok datang lebih lambat.

## Could not verify

Nothing listed.
