# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d1edb508d8babda182ba196d849c7a5e58b26637272611cdf91c78a9413c69be`; 27335 tokens in, 9473 out; about $0.07.

## Verdict

Only after the fixes below. The description changes the comparison at the next difficulty reset and obscures a limitation. Several chart labels also fail to identify what was measured, and three passages use the general term for costs where the English specifically refers to Bitcoin transaction fees.

## Findings

- **F1** (major, segment 1): “Reset kesulitan” omits Bitcoin from the standalone title. “Tak ada tanda dimanfaatkan” also shifts the focus from whether miners acted on the incentive to whether the reset was exploited.  
  Proposed fix: Reset kesulitan penambangan Bitcoin menggoda penambang. Tidak ada tanda mereka bertindak karena godaan itu
- **F2** (critical, segment 2): “Agar kesulitan berikutnya turun” implies an outright drop in difficulty. The English refers to making mining easier after the next reset than it otherwise would be, even if difficulty still rises. “Tak dapat disingkirkan” can also mean the effects cannot be removed, rather than that their existence cannot be ruled out. The description omits “Bitcoin” after “penambang.”  
  Proposed fix: Tidak ada bukti bahwa penambang Bitcoin memperlambat penambangan atau menggeser waktu yang dicatat agar tingkat kesulitan setelah reset berikutnya lebih rendah daripada yang semestinya, 2009–2026. Kemungkinan adanya efek kecil atau terisolasi tidak dapat dikesampingkan.
- **F3** (major, segment 22): “Tempat yang luar biasa jelas untuk diamati” makes Bitcoin the thing being observed clearly. The English says Bitcoin offers an unusually clear setting for investigating whether competitors coordinate.  
  Proposed fix: Karena itu, Bitcoin menjadi tempat yang sangat cocok untuk meneliti masalah ini.
- **F4** (major, segment 24): “Hari terakhir suatu periode akan berlangsung lebih lama” can sound as though the calendar day itself gets longer. The comparison is between the time needed to produce the blocks in the last day and the time needed on earlier days.  
  Proposed fix: Jika banyak penambang mengurangi kegiatan penambangan, blok-blok pada hari terakhir suatu periode akan membutuhkan waktu lebih lama untuk dihasilkan daripada blok-blok pada hari-hari sebelumnya.
- **F5** (critical, segment 27): “Hari terakhir yang 5% lebih lambat” does not identify what the 5% measures: the duration of block production on the last day relative to trend.  
  Proposed fix: Untuk perlambatan, ambangnya adalah durasi pembentukan blok pada hari terakhir yang 5% lebih lama daripada tren. Jika faktor lain tetap sama, perlambatan sebesar itu akan menurunkan tingkat kesulitan berikutnya sekitar 0,36% (5% dari satu hari di antara empat belas).
- **F6** (major, segment 30): In this chart description, “hari terakhir lebih lambat” does not say that the percentage measures how slowly blocks came, not how slowly the day passed.  
  Proposed fix: Konfirmasi: perlambatan kemunculan blok pada hari terakhir +1,6% (−0,7% hingga +3,9%);
- **F7** (major, segment 32): “Hari terakhir lebih lambat” does not name the measured slowdown in block production.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, konfirmasi:</tspan> +1,6% (−0,7% hingga +3,9%)
- **F8** (major, segment 34): “Hari terakhir lebih lambat” reads as an assertion about the day rather than the name of a signed measure. The exploration estimate is negative.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, paruh eksplorasi:</tspan> −0,8% (−3,0% hingga +1,5%)
- **F9** (major, segment 36): In this chart description, “hari terakhir lebih lambat” does not say that the percentage measures how slowly blocks came.  
  Proposed fix: Konfirmasi: perlambatan kemunculan blok pada hari terakhir +1,6% (−0,7% hingga +3,9%);
- **F10** (major, segment 38): “Hari terakhir lebih lambat” does not name the measured slowdown in block production.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, konfirmasi:</tspan> +1,6% (−0,7% hingga +3,9%)
- **F11** (major, segment 40): “Hari terakhir lebih lambat” reads as an assertion about the day rather than the name of a signed measure. The exploration estimate is negative.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, paruh eksplorasi:</tspan> −0,8% (−3,0% hingga +1,5%)
- **F12** (major, segment 42): “Suatu uji ‘dikesampingkan’” can mean the test itself is set aside or ignored. Here “ruled out” is a result classification assigned when the full interval lies below the threshold.  
  Proposed fix: Hasil uji masuk kategori "dikesampingkan" jika seluruh garis interval berada di sebelah kiri ambang itu.
- **F13** (major, segment 49): “Hari terakhir lebih lambat” does not name the quantity in the table row: the slowdown in block production.  
  Proposed fix: Perlambatan kemunculan blok pada hari terakhir
- **F14** (major, segment 55): “Hari terakhir lebih lambat” does not name the signed measure in the exploration row and can be read as asserting that a slowdown occurred.  
  Proposed fix: Perlambatan kemunculan blok pada hari terakhir
- **F15** (critical, segment 79): “Ikut ditarik naik oleh hari terakhir itu sendiri (+1,4%)” makes +1,4% look like the amount by which the last day pulls up the fitted line. The English parenthetical is also open to that reading, but the chart labels establish that +1.4% is the last day’s deviation from that line; +1.6% is the result of the separate test.  
  Proposed fix: Profil ini bersifat deskriptif dan mengukur hal yang berbeda dari uji: di sini durasi hari terakhir dibandingkan dengan garis tren yang dihitung dari keempat belas hari dan ikut tertarik naik oleh data hari terakhir. Hasil perbandingan itu adalah +1,4%. Dalam uji, durasi hari terakhir dibandingkan dengan tren lima hari sebelumnya, lalu hasil perbandingan itu dikurangi dengan ukuran yang sama dari pertengahan periode. Hasilnya +1,6%. Garis putus-putus pada 5% menunjukkan ambang uji dan ditampilkan hanya sebagai acuan skala.
- **F16** (major, segment 132): “Daya komputasi yang tepat” can mean the appropriate computing power, not its exact magnitude. “Dari waktu blok” also leaves unclear that the inference rests on the intervals between blocks, not individual clock readings.  
  Proposed fix: <b>Besaran pasti daya komputasi.</b> Blok datang secara acak, sehingga kami memperkirakan daya komputasi dari selang waktu antarblok, bukan dengan mengamatinya secara langsung.
- **F17** (major, segment 134): “Periode yang berdekatan bergerak bersama” does not make clear what moves together. The limitation concerns dependence between measurements from neighboring periods, which would widen the uncertainty.  
  Proposed fix: Jika hasil pengukuran pada periode yang berdekatan cenderung naik atau turun bersama, rentang ketidakpastian yang sebenarnya sedikit lebih lebar.
- **F18** (major, segment 136): “Biaya” can mean mining costs in this context. The prior study examined transaction fees. “Waktu kemunculan blok” can also suggest time of day, whereas the preceding sentence identifies the rate at which blocks come.  
  Proposed fix: Studi ini menggunakan kembali catatan waktu setiap blok yang kami kumpulkan untuk studi tentang bagaimana biaya transaksi berubah ketika blok datang lebih lambat daripada biasanya. Dalam studi itu, laju kemunculan bloklah yang menjadi penyebabnya.
- **F19** (major, segment 142): “Membengkokkannya demi keuntungan mereka dalam cara yang bermakna secara ekonomi” is a calque that can suggest miners changed the rule itself. The English concerns using the rule to their advantage with an economically meaningful effect.  
  Proposed fix: Secara rata-rata, studi ini tidak menemukan tanda bahwa penambang memanfaatkan aturan itu demi keuntungan mereka sendiri dengan dampak yang berarti secara ekonomi.
- **F20** (critical, segment 145): “Hari terakhir yang 5% lebih lambat” does not identify what the 5% refers to in the explanation of the 0,36% difficulty change.  
  Proposed fix: Jika blok-blok pada hari terakhir membutuhkan waktu 5% lebih lama untuk dihasilkan dan faktor lain tetap sama, tingkat kesulitan berikutnya akan turun sekitar 0,36%, sehingga setiap satuan kerja komputasi menghasilkan sedikit lebih banyak blok selama dua minggu.
- **F21** (major, segment 153): “Apakah biaya naik” and the translated title’s “biaya naik” can refer to mining costs. Both refer specifically to transaction fees.  
  Proposed fix: Ketika blok datang lebih lambat menjelang akhir suatu periode karena alasan di luar kendali penambang, apakah biaya transaksi naik seperti setelah perlambatan lainnya? <span class="muted">Dengan <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [Ketika blok bitcoin datang lebih lambat, biaya transaksi naik].</span>
- **F22** (major, segment 168): “Memberi tanggal 2024 pada Kim dan Seo” sounds as though the protocol assigns a date to the authors. The error concerns the publication year in the citation.  
  Proposed fix: Protokol yang dibekukan juga mencantumkan 2024 sebagai tahun terbit makalah <a href="https://arxiv.org/abs/2606.03153">Kim dan Seo</a>; makalah itu terbit pada 2026 (<i>Quantitative Finance</i> 26(2), 213–233).
- **F23** (major, segment 168): “Keduanya akan terbaca dikesampingkan” does not clearly communicate that this is how the exploratory estimates would be classified if the same rules were applied, not a second confirmation result.  
  Proposed fix: Eksplorasi: H1 −0,0080, H2 −48 s. Jika dinilai dengan aturan keputusan yang sama, keduanya akan masuk kategori "dikesampingkan".
- **F24** (major, segment 245): “Mining gap yang bergantung pada biaya” can mean gaps that depend on miners’ operating costs. The model concerns gaps that depend on transaction fees.  
  Proposed fix: jeda penambangan yang bergantung pada biaya transaksi

## Could not verify

- Whether the link text in segment 157 is the official English title of the linked methods note, which would determine whether the glossary requires retaining it with a bracketed translation.
- The rendered charts and tables beyond the labels, descriptions and cells supplied in the segments.
