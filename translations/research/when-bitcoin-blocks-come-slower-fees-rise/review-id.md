# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `bafbe4071d2df7d56af5504477cffb68359b38969401756f66fbfdcb8009ab29`; 30245 tokens in, 10377 out; about $0.08.

## Verdict

Only after the fixes below. The Indonesian text is not yet faithful enough to publish as a labelled translation: several passages change what the estimates refer to, how a decision rule works, or how strongly the study supports a conclusion. Some standalone texts also need clearer wording.

## Findings

- **F1** (major, segment 1): «Saat blok bitcoin datang lebih lambat, biaya lebih tinggi» can read as a general rule. The English title describes what happened in the period studied.  
  Proposed fix: Dalam periode yang diteliti, biaya Bitcoin lebih tinggi ketika blok muncul lebih jarang
- **F2** (major, segment 2): «Blok melambat» can suggest that individual blocks slowed down, «paling besar di ujung murah» does not clearly say what changed most, and «Keterisian dan konsentrasi pool» leaves a standalone reader to infer both the terms and the unresolved question.  
  Proposed fix: Pada 2016–2024, tarif biaya Bitcoin naik saat blok muncul lebih jarang dan turun saat blok muncul lebih sering. Perubahan terbesar terjadi pada kelompok tarif rendah. Belum jelas apakah respons ini lebih kuat ketika blok lebih penuh atau ketika penambangan terkonsentrasi pada beberapa kelompok penambang.
- **F3** (major, segment 4): «Saat blok bitcoin datang lebih lambat, biaya lebih tinggi» can read as a general rule rather than a finding about the period studied.  
  Proposed fix: Dalam periode yang diteliti, biaya Bitcoin lebih tinggi ketika blok muncul lebih jarang
- **F4** (critical, segment 12): «Pada tingkat tarif terendah» and «pada tingkat tarif tertinggi» make the 79% and 16% estimates refer to the minimum and maximum rates. The English refers to the low and high ends of the market, not the individual extremes.  
  Proposed fix: <b>Tarif biaya transaksi termurah berubah paling besar:</b> pada bagian pasar dengan tarif rendah, tarif biaya sekitar 79% lebih tinggi (<dfn>interval 95%</dfn>: 46% hingga 104%); pada bagian pasar dengan tarif tinggi, sekitar 16% lebih tinggi (<dfn>interval 95%</dfn>: 8% hingga 24%).
- **F5** (major, segment 22): «Periode kesulitan dua minggu» can read as a two-week spell of trouble rather than the interval between adjustments to mining difficulty.  
  Proposed fix: Jumlah blok per hari untuk setiap periode dua minggu di antara penyesuaian tingkat kesulitan penambangan, 2016–2024
- **F6** (major, segment 23): In standalone alt text, «periode kesulitan dua minggu» does not tell an Indonesian reader that the periods are defined by adjustments to mining difficulty.  
  Proposed fix: Replace «pada setiap periode kesulitan dua minggu» with «pada setiap periode dua minggu di antara penyesuaian tingkat kesulitan penambangan».
- **F7** (major, segment 25): In standalone alt text, «periode kesulitan dua minggu» does not tell an Indonesian reader that the periods are defined by adjustments to mining difficulty.  
  Proposed fix: Replace «pada setiap periode kesulitan dua minggu» with «pada setiap periode dua minggu di antara penyesuaian tingkat kesulitan penambangan».
- **F8** (major, segment 34): «241 pasangan periode kesulitan berturut-turut» leaves an unexplained calque in standalone alt text and does not make clear that the two periods in each pair are consecutive.  
  Proposed fix: Replace «diagram sebar 241 pasangan periode kesulitan berturut-turut, 2016 hingga 2024» with «diagram sebar 241 pasangan dari 2016 hingga 2024, masing-masing terdiri atas dua periode berturut-turut yang batasnya ditentukan oleh penyesuaian tingkat kesulitan penambangan».
- **F9** (major, segment 40): «241 pasangan periode kesulitan berturut-turut» leaves an unexplained calque in standalone alt text and does not make clear that the two periods in each pair are consecutive.  
  Proposed fix: Replace «diagram sebar 241 pasangan periode kesulitan berturut-turut, 2016 hingga 2024» with «diagram sebar 241 pasangan dari 2016 hingga 2024, masing-masing terdiri atas dua periode berturut-turut yang batasnya ditentukan oleh penyesuaian tingkat kesulitan penambangan».
- **F10** (major, segment 52): «Ujung murah pasar biaya» is an opaque literal rendering in a standalone chart title. The English identifies the low-rate part of the fee market as the group with the largest rise.  
  Proposed fix: Kenaikan tarif biaya terbesar terjadi pada kelompok tarif rendah
- **F11** (critical, segment 68): «Responsnya cenderung lebih lemah» states a tendency in the response itself. «If anything» is more guarded: if the estimates point in a direction, it is toward a weaker response.  
  Proposed fix: Dalam kedua cara pengukuran, arah estimasi berlawanan dengan prediksi pembatasan: kalaupun ada perbedaan, estimasinya mengarah pada respons yang lebih lemah ketika penambangan lebih terkonsentrasi.
- **F12** (major, segment 91): «Dengan menghitung hasil dalam dua skenario penetapan blok tanpa label kepada penambang» adds a description of the method and makes it sound as though only blocks without labels were covered. The English here says only that the uncertainty was bounded rather than guessed at.  
  Proposed fix: Kami menetapkan batas untuk ketidakpastian itu, alih-alih menebak.
- **F13** (major, segment 101): «Dua skenario penetapan blok tanpa label kepada penambang» narrows the English «two assignment scenarios» to unlabelled blocks. The study's definition also includes blocks whose labels could not be matched.  
  Proposed fix: Replace «dalam dua skenario penetapan blok tanpa label kepada penambang» with «dalam dua skenario pengelompokan blok menurut penambang».
- **F14** (major, segment 107): «Dengan selisih terbesar» can be read as the largest absolute difference. The English does not claim an absolute difference, and the study's comparison of market groups is proportional.  
  Proposed fix: Pada tahun-tahun yang diteliti, tarif biaya lebih tinggi ketika blok muncul lebih jarang, terutama pada transaksi termurah.
- **F15** (major, segment 112): «Berubah sama sekali» can be read as «change completely». The question asks why the pace changes at all, not why it changes completely.  
  Proposed fix: Mengapa laju blok bisa berubah?
- **F16** (critical, segment 136): «Hasil ujung murah (H1b) yang didukung dan telah ditetapkan sebelumnya» makes it sound as though the result itself was fixed in advance rather than the hypothesis or test.  
  Proposed fix: dan kesimpulannya adalah hubungan itu, dengan kualifikasi dari hasil H1b: pengujian mendukung hipotesis yang ditetapkan sebelumnya bahwa respons lebih kuat pada kelompok tarif rendah.
- **F17** (critical, segment 139): «Sebagai bagian dari kemiringan median» adds a denominator that is not specified in this sentence and implies division by the signed median slope. The technical rule specifies its absolute value.  
  Proposed fix: Replace «interval selisih kemiringan menurut keterisian (sebagai bagian dari kemiringan median)» with «interval selisih relatif kemiringan antara kelompok blok lebih penuh dan kelompok blok lebih longgar».
- **F18** (major, segment 144): «Penaikan biaya» can mean a general rise in fees. «Fee-bumping» is the specific act of raising the fee on a transaction awaiting confirmation.  
  Proposed fix: Replace «penaikan biaya» with «kenaikan biaya pada transaksi yang masih menunggu konfirmasi agar lebih cepat dikonfirmasi».
- **F19** (critical, segment 163): «Periode dikelompokkan pada median» does not clearly state that the median is the threshold used to split periods into two groups. That split is part of the H2 decision rule.  
  Proposed fix: Replace «dengan periode dikelompokkan pada median pangsa blok penuh dalam jendela pengujian» with «dengan periode dibagi menjadi kelompok lebih penuh dan lebih longgar menggunakan median pangsa blok penuh dalam jendela pengujian sebagai ambang».
- **F20** (critical, segment 179): «Imbal hasil harga yang hilang» can mean a lost return rather than a missing data value. The rule excludes pairs for which the price-return value is unavailable.  
  Proposed fix: Pasangan yang tidak memiliki data imbal hasil harga atau memiliki persentil tarif biaya bernilai nol dibuang.
- **F21** (critical, segment 180): «Bagian blok dalam satu periode» can mean a portion of a block rather than the proportion of all blocks in the period. The weight threshold applies to each block counted in that proportion.  
  Proposed fix: <b>Pangsa blok penuh:</b> proporsi blok dalam satu periode yang masing-masing berbobot ≥ 3.998.000 WU; ambang pemisah antara kelompok lebih penuh dan lebih longgar ditetapkan pada median pangsa tersebut dalam jendela pengujian (0,095).
- **F22** (major, segment 182): «Bobot blok terpakai» can be read as the weight of blocks that were used, rather than the amount of block capacity actually occupied. This distinction explains why the measure is driven by demand and was excluded from interpretation.  
  Proposed fix: <b>Dikecualikan dari interpretasi:</b> total bobot ruang yang terpakai di dalam blok per hari sebagai ukuran pasokan (ditentukan oleh permintaan sehingga tidak informatif), dicatat pada tahap eksplorasi.
- **F23** (major, segment 185): «Dua skenario penetapan blok tanpa label kepada penambang» narrows the English «two assignment scenarios» to unlabelled blocks, omitting blocks with labels that could not be matched.  
  Proposed fix: Replace «dalam dua skenario penetapan blok tanpa label kepada penambang» with «dalam dua skenario pengelompokan blok menurut penambang».

## Could not verify

- Which charts are formally marked page-only, and which generic text segments are reused outside the page, because the chart and reuse metadata were not supplied.
