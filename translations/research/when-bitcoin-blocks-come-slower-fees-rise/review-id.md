# Translation review: /id/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `18b7e8d850e427dd9839d0504989a4f90fce0062f579cd48c43dbefb5e348067`; 27625 tokens in, 9243 out; about $0.07.

## Verdict

Only after the fixes below. The translation should distinguish the historical finding from a general rule, identify pool concentration as the unresolved question, and state the statistical comparisons and reproducibility claim precisely.

## Findings

- **F1** (critical, segment 1): “Saat blok bitcoin datang lebih lambat, biaya lebih tinggi” reads as a general rule. The English headline describes what happened in the years studied.  
  Proposed fix: Pada tahun-tahun yang diteliti, biaya lebih tinggi saat blok bitcoin datang lebih lambat
- **F2** (critical, segment 2): “Keterisian dan pool” omits concentration: the unresolved issue is whether mining-pool concentration changes the response, not a question about pools in general. “Paling besar di ujung murah” also leaves unclear what changed most.  
  Proposed fix: Pada 2016–2024, tarif biaya Bitcoin naik saat blok datang lebih lambat dan turun saat blok datang lebih cepat. Perubahan terbesar terjadi pada segmen pasar dengan tarif terendah. Keterisian blok dan konsentrasi pool penambangan: belum ada kesimpulan.
- **F3** (critical, segment 4): “Saat blok bitcoin datang lebih lambat, biaya lebih tinggi” repeats the headline as a general rule instead of a finding about the period studied.  
  Proposed fix: Pada tahun-tahun yang diteliti, biaya lebih tinggi saat blok bitcoin datang lebih lambat
- **F4** (major, segment 13): “Beberapa pool penambangan besar” can mean merely that some large pools are present. The question concerns mining being concentrated among a small number of large pools.  
  Proposed fix: <b>Dua pertanyaan terbuka:</b> apakah efeknya lebih kuat ketika blok penuh, dan apakah efeknya lebih kuat ketika penambangan terkonsentrasi pada segelintir pool besar. Data tidak memberikan jawaban pasti untuk kedua pertanyaan itu.
- **F5** (major, segment 34): “Sebar 241 pasangan” reads as a command to spread the pairs rather than identifying the image as a scatter plot.  
  Proposed fix: Replace “sebar 241 pasangan periode kesulitan berurutan” with “diagram pencar untuk 241 pasangan periode kesulitan yang berurutan”.
- **F6** (major, segment 40): “Sebar 241 pasangan” repeats the malformed chart description and does not identify the scatter plot.  
  Proposed fix: Replace “sebar 241 pasangan periode kesulitan berurutan” with “diagram pencar untuk 241 pasangan periode kesulitan yang berurutan”.
- **F7** (major, segment 46): “Blok yang lebih lambat berjalan bersama biaya yang lebih tinggi” is a literal rendering that obscures the association between block arrival rate and fees.  
  Proposed fix: Replace “blok yang lebih lambat berjalan bersama biaya yang lebih tinggi” with “laju kedatangan blok yang lebih lambat berkaitan dengan biaya yang lebih tinggi”.
- **F8** (critical, segment 68): “Kalaupun ada perbedaan, responsnya lebih lemah” says that any actual difference would have to be a weaker response. The English describes the direction of the estimates, not what can be concluded about the actual difference.  
  Proposed fix: Dengan kedua ukuran itu, arah estimasi berlawanan dengan prediksi pembatasan: estimasinya justru mengarah pada respons yang lebih lemah ketika penambangan lebih terkonsentrasi.
- **F9** (major, segment 91): “Dengan menghitung hasil dalam dua skenario pengelompokan blok” adds a methodological explanation absent from this limitation. It also describes grouping blocks without specifying that the scenarios assign blocks to miners.  
  Proposed fix: Alih-alih menebak, kami menetapkan batas untuk ketidakpastian itu.
- **F10** (major, segment 101): “Dalam dua skenario pengelompokan blok” could refer to grouping blocks by period or another property. The scenarios differ in how blocks are attributed to miners.  
  Proposed fix: Replace “dalam dua skenario pengelompokan blok” with “dengan dua skenario atribusi blok kepada penambang”.
- **F11** (critical, segment 107): “Belakangan” can anchor the slowdown to the recent past rather than the years studied. “Paling besar untuk transaksi termurah” can also read as saying the cheapest transactions had the highest fee rates, rather than the largest relative difference.  
  Proposed fix: Pada tahun-tahun yang diteliti, tarif biaya lebih tinggi ketika blok datang lebih lambat, dan selisih relatifnya paling besar pada transaksi dengan tarif biaya terendah.
- **F12** (major, segment 112): “Blok ditemukan secara kebetulan” can imply that miners find blocks incidentally. “By chance” describes the randomness of block discovery during mining.  
  Proposed fix: Blok ditemukan melalui proses acak, dengan laju penemuan yang ditentukan oleh besarnya daya komputasi yang digunakan untuk menambang.
- **F13** (major, segment 135): “Diambil Bitcoin Core atas bobot blok” does not clearly identify block weight as the basis for computing the fee-rate percentiles. “Intervalnya adalah bootstrap” also equates the intervals with the method used to construct them.  
  Proposed fix: Replace “persentil tarif biaya getblockstats, yang diambil Bitcoin Core atas bobot blok dengan coinbase dikecualikan” with “persentil tarif biaya dari getblockstats, yang dihitung Bitcoin Core berdasarkan bobot dalam blok, tanpa menyertakan transaksi coinbase”. Replace “intervalnya adalah bootstrap blok bergerak melingkar” with “intervalnya dihitung dengan bootstrap blok bergerak melingkar”.
- **F14** (major, segment 137): “H2 dan H1b memberi kualifikasi” does not clearly state how those tests limit the conclusion. “Hasil ujung murah (H1b), hipotesis yang ditetapkan sebelumnya” then labels the result itself a hypothesis, blurring the distinction between the pre-specified test and its result.  
  Proposed fix: Menurut aturan penafsiran yang ditetapkan sebelumnya (jika H3 belum terselesaikan, persempit kesimpulan pada hubungan tersebut dan keterisian, lalu sesuaikan cakupannya berdasarkan H2 dan H1b), pernyataan tentang keterisian dihapus karena H2 tidak didukung. Kesimpulannya adalah hubungan tersebut, dengan satu rincian yang didukung oleh hasil uji H1b yang telah ditetapkan sebelumnya: responsnya lebih kuat pada segmen pasar dengan tarif terendah.
- **F15** (major, segment 140): “Sampel minimum yang memenuhi syarat” can refer to a particular sample. The English refers to the minimum number of eligible observations required for the planned check.  
  Proposed fix: Replace “sampel minimum yang memenuhi syarat” with “jumlah minimum observasi yang memenuhi syarat”.
- **F16** (critical, segment 152): “Kemiringan periode yang lebih penuh dikurangi periode yang lebih longgar” says to subtract the slacker periods themselves, rather than their slope. The reported percentage refers to a difference between two slopes.  
  Proposed fix: Kemiringan untuk periode yang lebih penuh dikurangi kemiringan untuk periode yang lebih longgar, sebagai proporsi dari kemiringan tarif biaya median: -49% (-144% sampai +14%).
- **F17** (major, segment 164): “Periode dikelompokkan pada median” does not clearly say that the median full-block share is the cutoff used to split the periods into two groups.  
  Proposed fix: Replace “dengan periode dikelompokkan pada median pangsa blok penuh dalam jendela pengujian (sebuah blok dihitung penuh jika bobotnya ≥ 3.998.000 WU)” with “dengan periode dibagi menjadi dua kelompok menggunakan median pangsa blok penuh dalam jendela pengujian sebagai ambang (sebuah blok dihitung penuh jika bobotnya ≥ 3.998.000 WU)”.
- **F18** (critical, segment 182): In “setiap blok tanpa tag atau tidak cocok sebagai penambang terpisah”, it is unclear what fails to match and what gets assigned to a separate miner. “Semuanya satu penambang terpisah” can also be read as assigning all blocks, rather than just untagged or unmatched blocks, to one miner.  
  Proposed fix: Batas bawah: setiap blok tanpa tag atau dengan tag yang tidak cocok dengan daftar pool diatribusikan kepada penambang yang berbeda. Batas atas: semua blok tanpa tag atau dengan tag yang tidak cocok dengan daftar pool diatribusikan kepada satu penambang tersendiri.
- **F19** (major, segment 186): “Dalam dua skenario pengelompokan blok” repeats the ambiguity in segment 101. The scenarios are about attributing blocks to miners, not about grouping blocks for the time-series analysis.  
  Proposed fix: Replace “dalam dua skenario pengelompokan blok” with “dengan dua skenario atribusi blok kepada penambang”.
- **F20** (critical, segment 244): “Setiap output dibangun ulang byte demi byte” can describe rebuilding one byte at a time. The English says that a rebuild reproduces every output exactly, down to the bytes.  
  Proposed fix: Replace “dan setiap output dibangun ulang byte demi byte” with “dan setiap keluaran dapat dibuat ulang dengan hasil yang identik hingga ke setiap byte”.

## Could not verify

- The rendered charts and the contents of linked materials were not supplied; only the provided captions, alt text, and link text could be reviewed.
