# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `bd16d708aa5bb1dec7f8b6c5bc04faeb49728e22578ac25ef828bd3415fa3573`; 30754 tokens in, 10338 out; about $0.08.

## Verdict

Only after the fixes below. The translation preserves the overall conclusion, but some standalone texts obscure what was measured, and several passages need clearer distinctions between a recorded shift, an inferred effect, and evidence of manipulation.

## Findings

- **F1** (major, segment 1): “Reset kesulitan” does not identify Bitcoin or explain what is being adjusted. “Tak ada tanda dimanfaatkan” also drops the explicit reference to miners as the people whose response was studied.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin menggoda penambang. Tidak ada tanda mereka memanfaatkannya.
- **F2** (major, segment 2): “Penambang memperlambat atau menggeser jam” omits Bitcoin and leaves the object of “memperlambat” unstated. “Menggeser jam” can mean adjusting an actual clock rather than shifting the time recorded on a block.  
  Proposed fix: Tidak ada bukti bahwa pada 2009–2026 penambang Bitcoin memperlambat penambangan atau menggeser waktu yang tercatat pada blok agar penyesuaian tingkat kesulitan berikutnya mempermudah penambangan; efek kecil atau terisolasi tidak dapat dikesampingkan.
- **F3** (major, segment 4): “Reset kesulitan Bitcoin” leaves a reader seeing the headline on its own to guess what aspect of Bitcoin is being reset. The English identifies it as a mining reset.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin menggoda penambang. Tidak ada tanda mereka memanfaatkannya.
- **F4** (major, segment 8): “Blok tidak melambat” makes the blocks themselves sound slower, rather than describing how often they appeared. “Waktu yang tercatat nyaris tidak didorong” is an opaque calque that does not clearly describe the small forward shift in recorded block times.  
  Proposed fix: <b>Dalam 235 periode dua minggu sejak 2009, kami tidak menemukan tanda bahwa para penambang Bitcoin bersama-sama mempermudah penambangan pada periode berikutnya: laju kemunculan blok tidak melambat secara berarti, dan waktu yang tercatat pada blok hanya sedikit bergeser ke depan.</b>
- **F5** (major, segment 11): The standalone label “sebelum reset” does not tell readers what is being reset or what slowed down.  
  Proposed fix: <b>Tidak ada perlambatan berarti dalam kemunculan blok sebelum penyesuaian tingkat kesulitan penambangan Bitcoin:</b>
- **F6** (major, segment 12): “Pergeseran maju jam” suggests that a clock itself moved, while “perkiraan kami tentang posisinya” leaves the comparison unclear. The estimate concerns the time recorded on the last block, not an observed change to a clock.  
  Proposed fix: <b>Tidak ada pergeseran berarti ke waktu yang lebih akhir:</b> cap waktu blok terakhir setiap periode rata-rata 74 detik lebih akhir daripada waktu yang kami perkirakan jika tidak ada pergeseran, sekitar seperdelapan dari ambang 600 detik untuk pergeseran yang dianggap berarti. Pergeseran kecil itu dapat diukur, tetapi bukan bukti manipulasi yang terkoordinasi.
- **F7** (major, segment 14): In the standalone bullet, “Yang tidak dapat dilihatnya” leaves the reader guessing what “-nya” refers to, and the unexplained “pool” obscures which groups the study cannot assess individually.  
  Proposed fix: <b>Yang tidak dapat diketahui dari studi ini:</b> tindakan masing-masing penambang atau kelompok penambangan, manipulasi yang terisolasi, atau efek yang lebih kecil daripada ambang yang kami tetapkan.
- **F8** (major, segment 19): “Bukan waktu jaringan benar-benar melihat blok itu tiba” is grammatically unclear. It can be read as a contrast with the network clock rather than with the time at which the network observed a block arrive.  
  Proposed fix: Aturan ini, <dfn>jam kesulitan</dfn>, menggunakan waktu yang dicantumkan penambang pada blok mereka sendiri, bukan waktu ketika blok-blok itu benar-benar teramati tiba di jaringan.
- **F9** (major, segment 27): “Hari terakhir yang 5% lebih lambat daripada tren” can read as a change in the calendar day itself. The threshold concerns the time it took to produce the blocks in the last day.  
  Proposed fix: Untuk perlambatan, ambangnya adalah durasi pembuatan blok pada hari terakhir yang 5% lebih lama daripada tren.
- **F10** (major, segment 30): The alt text's “hari terakhir lebih lambat” does not say what took longer, and “cap waktu terakhir didorong” can imply an observed act. “Paruh eksplorasi” does not identify the other half as the periods examined first.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin: grafik titik dan interval yang menunjukkan besarnya setiap estimasi dibandingkan dengan efek terkecil yang dianggap berarti. Pada periode yang diuji untuk konfirmasi: perlambatan kemunculan blok pada hari terakhir +1,6% (−0,7% hingga +3,9%); pergeseran maju cap waktu blok terakhir +74 s (+18 hingga +132 s). Pada separuh periode yang ditelaah lebih dulu: −0,8% dan −48 s. Garis putus-putus menandai 100%.
- **F11** (major, segment 32): “Hari terakhir lebih lambat” labels the day itself as slower without saying that the estimate concerns the pace of block production.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, konfirmasi:</tspan> +1,6% (−0,7% hingga +3,9%)
- **F12** (major, segment 34): “Hari terakhir lebih lambat” does not name the measured slowdown, leaving the reader to infer what the signed percentage measures.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, periode yang ditelaah lebih dulu:</tspan> −0,8% (−3,0% hingga +1,5%)
- **F13** (major, segment 36): The alt text's “hari terakhir lebih lambat” does not say what took longer, and “cap waktu terakhir didorong” can imply an observed act. “Paruh eksplorasi” does not identify the other half as the periods examined first.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin: grafik titik dan interval yang menunjukkan besarnya setiap estimasi dibandingkan dengan efek terkecil yang dianggap berarti. Pada periode yang diuji untuk konfirmasi: perlambatan kemunculan blok pada hari terakhir +1,6% (−0,7% hingga +3,9%); pergeseran maju cap waktu blok terakhir +74 s (+18 hingga +132 s). Pada separuh periode yang ditelaah lebih dulu: −0,8% dan −48 s. Garis putus-putus menandai 100%.
- **F14** (major, segment 38): “Hari terakhir lebih lambat” labels the day itself as slower without saying that the estimate concerns the pace of block production.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, konfirmasi:</tspan> +1,6% (−0,7% hingga +3,9%)
- **F15** (major, segment 40): “Hari terakhir lebih lambat” does not name the measured slowdown, leaving the reader to infer what the signed percentage measures.  
  Proposed fix: <tspan font-weight="650">Perlambatan kemunculan blok pada hari terakhir, periode yang ditelaah lebih dulu:</tspan> −0,8% (−3,0% hingga +1,5%)
- **F16** (major, segment 42): “Suatu uji ‘dikesampingkan’” can be read as saying the test was discarded. The label is the test outcome, not a decision to disregard the test.  
  Proposed fix: Hasil uji diberi label "dikesampingkan" jika seluruh garis interval berada di sebelah kiri garis putus-putus.
- **F17** (major, segment 49): “Hari terakhir lebih lambat” does not identify what the estimate measures.  
  Proposed fix: Perlambatan kemunculan blok pada hari terakhir
- **F18** (major, segment 55): “Hari terakhir lebih lambat” does not identify what the estimate measures.  
  Proposed fix: Perlambatan kemunculan blok pada hari terakhir
- **F19** (major, segment 65): As a chart title, “Tidak ada perlambatan yang berarti sebelum reset” can leave readers guessing both what slowed and what was reset.  
  Proposed fix: Blok Bitcoin tidak melambat secara berarti sebelum penyesuaian kesulitan
- **F20** (major, segment 66): “Seberapa lebih lambat atau lebih cepat blok datang” obscures that the chart compares the pace of block production on each day with the trend for that same two-week period.  
  Proposed fix: Selisih laju kemunculan blok Bitcoin pada setiap hari dalam periode dua minggu dibandingkan dengan tren periode itu sendiri, dirata-ratakan untuk 235 periode yang diuji (satu dari setiap dua periode, Desember 2009 hingga November 2026)
- **F21** (major, segment 67): In the alt text, “seberapa lebih lambat atau lebih cepat blok datang” makes the comparison hard to parse, while “reset kesulitan” and “periode kesulitan” leave the relationship between the reset and the 14 days unexplained.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin: grafik garis yang menunjukkan seberapa besar perlambatan atau percepatan kemunculan blok pada masing-masing dari 14 hari dibandingkan dengan tren dalam periode yang sama, dirata-ratakan untuk 235 periode: hari 1 +1,2%, hari 2 -0,3%, hari 3 -0,1%, hari 4 +1,0%, hari 5 -0,4%, hari 6 -0,7%, hari 7 -0,6%, hari 8 -0,4%, hari 9 -0,5%, hari 10 +0,0%, hari 11 -0,1%, hari 12 +0,1%, hari 13 -0,3%, hari 14 +1,4%. Garis putus-putus menandai perlambatan 5%.
- **F22** (major, segment 73): In the alt text, “seberapa lebih lambat atau lebih cepat blok datang” makes the comparison hard to parse, while “reset kesulitan” and “periode kesulitan” leave the relationship between the reset and the 14 days unexplained.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin: grafik garis yang menunjukkan seberapa besar perlambatan atau percepatan kemunculan blok pada masing-masing dari 14 hari dibandingkan dengan tren dalam periode yang sama, dirata-ratakan untuk 235 periode: hari 1 +1,2%, hari 2 -0,3%, hari 3 -0,1%, hari 4 +1,0%, hari 5 -0,4%, hari 6 -0,7%, hari 7 -0,6%, hari 8 -0,4%, hari 9 -0,5%, hari 10 +0,0%, hari 11 -0,1%, hari 12 +0,1%, hari 13 -0,3%, hari 14 +1,4%. Garis putus-putus menandai perlambatan 5%.
- **F23** (major, segment 84): “Dorongan kecil pada jam” reads as an action on a clock, rather than a small shift in the recorded time whose cause is unknown.  
  Proposed fix: Pergeseran kecil ke waktu yang lebih akhir pada cap waktu blok
- **F24** (major, segment 89): In the standalone alt text, “reset kesulitan Bitcoin” does not explain what is adjusted, and “cap waktu terakhir menurut era” can be read as one last timestamp per era rather than one per difficulty period.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin: grafik kolom yang menunjukkan rata-rata pergeseran maju cap waktu blok terakhir setiap periode, menurut rentang tahun: hingga 2012, 35 detik (48 periode); 2013–17, 73 detik (69 periode); 2018–21, 32 detik (49 periode); 2022–26, 131 detik (69 periode). Garis putus-putus menandai 600 detik.
- **F25** (major, segment 100): In the standalone alt text, “reset kesulitan Bitcoin” does not explain what is adjusted, and “cap waktu terakhir menurut era” can be read as one last timestamp per era rather than one per difficulty period.  
  Proposed fix: Penyesuaian tingkat kesulitan penambangan Bitcoin: grafik kolom yang menunjukkan rata-rata pergeseran maju cap waktu blok terakhir setiap periode, menurut rentang tahun: hingga 2012, 35 detik (48 periode); 2013–17, 73 detik (69 periode); 2018–21, 32 detik (49 periode); 2022–26, 131 detik (69 periode). Garis putus-putus menandai 600 detik.
- **F26** (major, segment 127): “Selama tujuh belas tahun penambang yang bersaing dan anonim” lacks a clear grammatical connection between the study period and the miners. The placement of “secara rata-rata” also makes its scope unclear.  
  Proposed fix: Selama tujuh belas tahun, di antara penambang anonim yang saling bersaing, godaan itu rata-rata tidak menghasilkan respons kolektif yang berarti secara ekonomi.
- **F27** (major, segment 132): “Daya komputasi yang tepat” can mean the appropriate amount of computing power. The limitation is that its exact amount is not observed.  
  Proposed fix: <b>Besaran pasti daya komputasi.</b>
- **F28** (major, segment 133): “Waktu yang tepat” commonly means the right or opportune time. The limitation is that the timestamps cannot establish exact block times.  
  Proposed fix: <b>Waktu blok yang sebenarnya.</b>
- **F29** (major, segment 139): “Mining pool” leaves an unexplained English term in a question that should stand on its own, whereas the English names the group that mines together.  
  Proposed fix: Apakah tiap kelompok penambangan mengatur waktu kemunculan blok atau cap waktu bloknya secara berbeda menjelang atau sesudah penyesuaian tingkat kesulitan yang berlangsung sekitar dua minggu sekali, dengan pola yang tidak terlihat pada rata-rata seluruh jaringan?
- **F30** (major, segment 142): “Membengkokkannya demi keuntungan mereka dalam cara yang bermakna secara ekonomi” is a literal calque that obscures the finding: no sign, on average, of miners using the rule to their advantage to an economically meaningful degree.  
  Proposed fix: Secara rata-rata, studi ini tidak menemukan tanda bahwa penambang memanfaatkan aturan itu untuk keuntungan mereka hingga menimbulkan dampak yang berarti secara ekonomi.
- **F31** (major, segment 143): “Beruntung” and “lebih beruntung” suggest luck. The English describes the benefits the group and its members stand to gain under different choices.  
  Proposed fix: Kelompok memperoleh manfaat jika semua anggotanya menahan diri, tetapi setiap anggota memperoleh manfaat yang lebih besar jika tidak menahan diri.
- **F32** (major, segment 146): “Hari terakhir yang 5% lebih lambat” leaves the reference of 5% unclear. It is the duration of block production in the final day that is longer.  
  Proposed fix: Jika pembuatan blok pada hari terakhir memakan waktu 5% lebih lama, dengan faktor lain tetap sama, tingkat kesulitan berikutnya akan turun sekitar 0,36%, sehingga setiap satuan kerja komputasi menghasilkan sedikit lebih banyak blok selama dua minggu.
- **F33** (critical, segment 167): “Mencapai batas ¼–4” says that a ratio reached an endpoint. The English reports whether the clamping rule was triggered, not whether an unclamped ratio equalled an endpoint.  
  Proposed fix: Rasio itu tidak diverifikasi terhadap target kesulitan dalam header blok; tidak ada periode konfirmasi yang rasionya harus disesuaikan agar berada dalam rentang ¼–4 (rasio satu periode eksplorasi harus disesuaikan).
- **F34** (critical, segment 180): “Bukti yang bertentangan dengan efek” presents the evidence as contradicting the effects. “Evidence against” is more carefully qualified: the results weigh against the specified average effects.  
  Proposed fix: (bukti yang melemahkan dugaan adanya efek rata-rata yang telah ditetapkan sebagai berarti secara ekonomi).

## Could not verify

- The segment list does not show which charts are marked page_only or how the translated labels render in the charts.
