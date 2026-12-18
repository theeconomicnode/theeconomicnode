# Translation review: /id/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `322d50369ba58ba1040a53e37c2c66738dd24d780e2855123061694ed6d413f9`; 8946 tokens in, 6112 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to make the basis of the large-versus-small coin comparison explicit, identify what changed most for the cheapest transactions, and distinguish miners exploiting the rules from miners breaking or changing them. Several limitations also need clearer wording.

## Findings

- **F1** (critical, segment 2): “Dengan temuan dan batas-batasnya” gives a generic reference to findings and limitations but drops the promise to explain what each individual study found and what it does not show.  
  Proposed fix: Mulailah dari pertanyaan tentang Bitcoin sebagai uang. Setiap jalur bacaan berisi daftar singkat studi kami yang berkaitan dengan pertanyaan itu, beserta penjelasan tentang apa yang ditemukan dan apa yang tidak ditunjukkan oleh masing-masing studi.
- **F2** (major, segment 8): “Apa yang ditunjukkan rantai” leaves “rantai” without a clear referent in the filter label. “Chain” is shorthand for the blockchain here.  
  Proposed fix: <button type="button" aria-pressed="false" data-g="2">Apa yang ditunjukkan blockchain <b></b></button>
- **F3** (major, segment 10): “Pengguna kecil” describes the users themselves rather than the scale at which they use Bitcoin.  
  Proposed fix: <a href="#fees">Apakah biaya adil bagi pengguna berskala kecil?</a>
- **F4** (major, segment 12): “Memanipulasi aturan Bitcoin” can mean altering the rules themselves. “Game” asks whether miners can work the existing rules to their advantage.  
  Proposed fix: <a href="#miners">Dapatkah penambang menyiasati aturan Bitcoin?</a>
- **F5** (critical, segment 18): “Koin seusianya dahulu” does not clearly identify the past spending frequency of same-age coins as the comparison. “Karena koin menjadi lebih tua” also recasts the unresolved contribution of older coins as a question about coins becoming older.  
  Proposed fix: Frekuensi pembelanjaan koin bitcoin kecil kini lebih tinggi daripada frekuensi pembelanjaan koin berusia sama pada masa lalu, sedangkan bitcoin secara keseluruhan lebih jarang dibelanjakan. Belum jelas sejauh mana hal itu semata-mata mencerminkan usia koin yang lebih tinggi.
- **F6** (critical, segment 22): “Menurut jumlah yang dipegang” does not make clear that the spending comparison is relative to the amount of bitcoin held, not a comparison of raw spending counts.  
  Proposed fix: Dihitung relatif terhadap jumlah bitcoin yang tersimpan, bitcoin dalam koin besar dibelanjakan jauh lebih sering daripada bitcoin dalam koin kecil, tetapi selisihnya menyempit tajam sejak periode 2014–19.
- **F7** (major, segment 26): “Bulat dalam dolar” after “tercatat di jaringan Bitcoin” does not clearly distinguish the recorded amount from its expression in dollars, and “satuan bulat utama bitcoin” makes the units themselves sound rounded.  
  Proposed fix: Jumlah kecil yang tercatat di jaringan Bitcoin kini lebih sering berupa angka bulat jika dinyatakan dalam dolar daripada jika dinyatakan dalam satuan utama yang menjadi patokan untuk angka bulat dalam bitcoin. Ini terutama karena jumlah yang bulat dalam bitcoin kini jauh lebih jarang.
- **F8** (critical, segment 28): “Barang atau jasa dihargai” can refer to how goods or services are valued. The limitation concerns the currency in which their prices are actually set.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Tidak ada hasil di sini yang menunjukkan bahwa harga barang atau jasa ditetapkan dalam dolar atau dalam bitcoin.
- **F9** (major, segment 32): “Bulat dalam dolar” after “tercatat di jaringan Bitcoin” does not clearly distinguish the recorded amount from its expression in dollars, and “satuan bulat utama bitcoin” makes the units themselves sound rounded.  
  Proposed fix: Jumlah kecil yang tercatat di jaringan Bitcoin kini lebih sering berupa angka bulat jika dinyatakan dalam dolar daripada jika dinyatakan dalam satuan utama yang menjadi patokan untuk angka bulat dalam bitcoin. Ini terutama karena jumlah yang bulat dalam bitcoin kini jauh lebih jarang.
- **F10** (critical, segment 34): “Barang atau jasa dihargai” can refer to how goods or services are valued. The limitation concerns the currency in which their prices are actually set.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Tidak ada hasil di sini yang menunjukkan bahwa harga barang atau jasa ditetapkan dalam dolar atau dalam bitcoin.
- **F11** (major, segment 36): “Pengguna kecil” describes the users themselves rather than the scale at which they use Bitcoin.  
  Proposed fix: Apakah biaya adil bagi pengguna berskala kecil?
- **F12** (major, segment 37): “Pengirim kecil” describes the senders themselves rather than the scale of their sending activity.  
  Proposed fix: Apakah tawaran itu membuat pengirim berskala kecil membayar lebih mahal daripada seharusnya?
- **F13** (critical, segment 39): “Transaksi termurah bergerak paling besar” sounds like movement of the transactions. The result is that fee rates rose the most for the cheapest transactions, as segment 40 makes explicit.  
  Proposed fix: Dari 2016 hingga 2024, ketika blok muncul 10% lebih lambat, tarif biaya tipikal sekitar 36% lebih tinggi, dan kenaikan tarif biaya terbesar terjadi pada transaksi termurah.
- **F14** (critical, segment 41): “Menahan ruang” does not clearly say that pools may deliberately leave block space unused, and “satu pool … belum tentu terlihat” makes the pool, rather than the effect of its behavior, what may not be detectable in the totals.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Studi ini tidak dapat menunjukkan bahwa pool penambangan tidak pernah sengaja membiarkan sebagian ruang blok kosong. Jika hanya satu pool yang melakukannya, dampaknya belum tentu tampak dalam angka total ini.
- **F15** (critical, segment 43): “Koin seusianya dahulu” does not clearly identify the past spending frequency of same-age coins as the comparison. “Karena koin menjadi lebih tua” also recasts the unresolved contribution of older coins as a question about coins becoming older.  
  Proposed fix: Frekuensi pembelanjaan koin bitcoin kecil kini lebih tinggi daripada frekuensi pembelanjaan koin berusia sama pada masa lalu, sedangkan bitcoin secara keseluruhan lebih jarang dibelanjakan. Belum jelas sejauh mana hal itu semata-mata mencerminkan usia koin yang lebih tinggi.
- **F16** (major, segment 47): “Memanipulasi aturan Bitcoin” can mean altering the rules themselves. The question is whether miners can work the existing rules to their advantage.  
  Proposed fix: Dapatkah penambang menyiasati aturan Bitcoin?
- **F17** (critical, segment 48): “Pelanggaran” and “melanggarnya” turn bending the rules into outright rule-breaking. This changes the behavior the study asks about.  
  Proposed fix: Aturan Bitcoin meminta para penambang yang anonim dan saling bersaing untuk bertindak sebagaimana mestinya. Ketika aturan itu memberi keuntungan bagi penambang yang menyiasatinya, apakah mereka melakukannya?
- **F18** (major, segment 49): “Pengaturan ulang penambangan Bitcoin” suggests resetting mining itself. The reset is of mining difficulty, as segment 51 makes clear.  
  Proposed fix: [Penyesuaian ulang tingkat kesulitan penambangan Bitcoin menggoda para penambang. Tidak ada tanda mereka memanfaatkan peluang itu]
- **F19** (critical, segment 50): “Blok tidak melambat” attributes the slowdown to the blocks themselves without making clear that the measured quantity is the pace at which blocks appear. “Periode dua mingguan” also leaves the duration less explicit than “two-week periods.”  
  Proposed fix: Dalam 235 periode yang masing-masing berlangsung dua minggu sejak 2009, kami tidak menemukan tanda bahwa para penambang melakukannya bersama-sama: laju kemunculan blok tidak turun secara berarti menjelang penyesuaian ulang, dan waktu yang tercatat nyaris tidak digeser.
- **F20** (major, segment 51): “Membengkokkan pengaturan ulang kesulitan dua mingguan” is a literal rendering that obscures what was tested: whether miners worked together to game the difficulty adjustment that takes place every two weeks.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menguji apakah penambang bekerja sama untuk menyiasati penyesuaian ulang tingkat kesulitan yang dilakukan setiap dua minggu.
- **F21** (critical, segment 52): “Tidak dapat menyingkirkan manipulasi terpisah” can mean the study cannot eliminate the manipulation. The limitation is that the evidence cannot exclude the possibility that isolated manipulation occurred or that effects fell below the preset thresholds.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Studi ini tidak dapat mengesampingkan kemungkinan adanya manipulasi oleh satu penambang atau satu pool yang bertindak sendiri, maupun kemungkinan adanya efek di bawah ambang yang kami tetapkan sebelumnya.
- **F22** (critical, segment 54): “Transaksi termurah bergerak paling besar” sounds like movement of the transactions. The result is that fee rates rose the most for the cheapest transactions, as segment 40 makes explicit.  
  Proposed fix: Dari 2016 hingga 2024, ketika blok muncul 10% lebih lambat, tarif biaya tipikal sekitar 36% lebih tinggi, dan kenaikan tarif biaya terbesar terjadi pada transaksi termurah.
- **F23** (critical, segment 56): “Menahan ruang” does not clearly say that pools may deliberately leave block space unused, and “satu pool … belum tentu terlihat” makes the pool, rather than the effect of its behavior, what may not be detectable in the totals.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Studi ini tidak dapat menunjukkan bahwa pool penambangan tidak pernah sengaja membiarkan sebagian ruang blok kosong. Jika hanya satu pool yang melakukannya, dampaknya belum tentu tampak dalam angka total ini.
- **F24** (major, segment 59): “Jalur bertambah” can mean that there are more paths. The English says an existing path grows as new studies are published.  
  Proposed fix: Jalur bacaan menjadi lebih panjang ketika studi baru diterbitkan.

## Could not verify

- The supplied text does not identify the specific denominations meant by “bitcoin’s main round units” in segments 26 and 32.
