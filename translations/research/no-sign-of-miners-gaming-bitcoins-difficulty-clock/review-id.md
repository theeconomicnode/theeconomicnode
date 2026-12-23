# Translation review: /id/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `26ae7b4308de75945d46b6cde89b759aeb0d2f70752a2d6e3a3bf893ab762f9a`; 30972 tokens in, 9837 out; about $0.08.

## Verdict

Only after the fixes below. The title and description need to identify the difficulty adjustment clearly and preserve the study’s limitation about isolated effects. Several chart labels and methods passages also need corrections so readers can distinguish what was measured, what was ruled out, and what was not replicated.

## Findings

- **F1** (major, segment 1): “Kesulitan Bitcoin” names difficulty itself, not the adjustment that creates the incentive. The passive “dipakai” also leaves unclear who would act and what they would use.  
  Proposed fix: Penyesuaian kesulitan penambangan Bitcoin menggoda penambang. Tak ada tanda mereka memanfaatkannya
- **F2** (critical, segment 2): “Memperlambat” leaves out what would slow, and “menggeser waktu blok” does not distinguish recorded timestamps from when blocks arrive. The final clause preserves the caveat about small effects but drops isolated effects.  
  Proposed fix: Untuk 2009–2026, tidak ada bukti bahwa penambang Bitcoin memperlambat kemunculan blok atau menggeser cap waktu blok agar penambangan lebih mudah setelah penyesuaian kesulitan berikutnya; efek kecil atau efek yang terbatas pada kasus tertentu tidak dapat dikesampingkan.
- **F3** (major, segment 12): “Pergeseran maju jam” suggests a change to a clock itself, and “perkiraan kami tentang posisinya” does not clearly identify the reference as an estimated timestamp.  
  Proposed fix: <b>Tidak ada pergeseran berarti pada cap waktu blok:</b> rata-rata, cap waktu blok terakhir suatu periode tercatat 74 detik lebih akhir daripada perkiraan kami jika tidak ada pergeseran, sekitar seperdelapan dari ambang 600 detik yang kami anggap berarti. Pergeseran kecil itu dapat diukur, tetapi bukan bukti manipulasi yang terkoordinasi.
- **F4** (major, segment 24): “Hari terakhir suatu periode akan berlangsung lebih lama” reads as though the calendar day itself would lengthen, rather than the blocks assigned to the last day taking longer to produce.  
  Proposed fix: Jika banyak penambang memperlambat penambangan, pembuatan blok pada hari terakhir suatu periode akan memakan waktu lebih lama daripada pada hari-hari sebelumnya.
- **F5** (major, segment 30): In standalone alt text, the label “paruh konfirmasi” does not say what was divided in half or how that half was used. “Cap waktu terakhir” also leaves the object of the measurement implicit.  
  Proposed fix: Pada separuh periode yang digunakan untuk pengujian: perlambatan kemunculan blok pada hari terakhir +1,6% (−0,7% hingga +3,9%); pergeseran maju cap waktu blok terakhir +74 s (+18 hingga +132 s). Pada separuh periode yang ditelaah lebih dulu, estimasi untuk kedua ukuran itu masing-masing −0,8% dan −48 s.
- **F6** (major, segment 36): In standalone alt text, the label “paruh konfirmasi” does not say what was divided in half or how that half was used. “Cap waktu terakhir” also leaves the object of the measurement implicit.  
  Proposed fix: Pada separuh periode yang digunakan untuk pengujian: perlambatan kemunculan blok pada hari terakhir +1,6% (−0,7% hingga +3,9%); pergeseran maju cap waktu blok terakhir +74 s (+18 hingga +132 s). Pada separuh periode yang ditelaah lebih dulu, estimasi untuk kedua ukuran itu masing-masing −0,8% dan −48 s.
- **F7** (major, segment 49): “Hari terakhir lebih lambat” does not tell the reader that it is the pace of block production, not the day itself, that the table measures.  
  Proposed fix: Perlambatan kemunculan blok pada hari terakhir
- **F8** (major, segment 55): “Hari terakhir lebih lambat” does not tell the reader that it is the pace of block production, not the day itself, that the table measures.  
  Proposed fix: Perlambatan kemunculan blok pada hari terakhir
- **F9** (major, segment 63): “Tidak melambat sebelum reset sampai mendekati ambang” can be read as a timing statement about when blocks started slowing. The claim is about how far the measured slowdown fell short of the threshold.  
  Proposed fix: Perlambatan kemunculan blok sebelum penyesuaian kesulitan masih jauh di bawah ambang.
- **F10** (major, segment 68): “Ditampilkan sebagai skala” describes 5% as the chart’s scale. It is the test threshold shown as a visual reference for the descriptive profile.  
  Proposed fix: 5% = ambang uji, ditampilkan sebagai acuan pembanding
- **F11** (major, segment 74): “Ditampilkan sebagai skala” describes 5% as the chart’s scale. It is the test threshold shown as a visual reference for the descriptive profile.  
  Proposed fix: 5% = ambang uji, ditampilkan sebagai acuan pembanding
- **F12** (major, segment 79): “Ditampilkan hanya sebagai skala” calls the dashed line a scale. The English says the test threshold is shown only as a reference, not as a decision rule for this descriptive profile.  
  Proposed fix: Garis putus-putus pada 5% adalah ambang uji dan ditampilkan hanya sebagai acuan pembanding.
- **F13** (critical, segment 89): “Menurut rentang tahun” makes the counts and averages appear to be grouped by exact calendar years. They refer to eras defined by block height; the year ranges are approximate labels.  
  Proposed fix: Replace “menurut rentang tahun” with “menurut kelompok periode berdasarkan tinggi blok (rentang tahun pada label hanya perkiraan)”.
- **F14** (critical, segment 100): “Menurut rentang tahun” makes the counts and averages appear to be grouped by exact calendar years. They refer to eras defined by block height; the year ranges are approximate labels.  
  Proposed fix: Replace “menurut rentang tahun” with “menurut kelompok periode berdasarkan tinggi blok (rentang tahun pada label hanya perkiraan)”.
- **F15** (critical, segment 167): “Pembatasan ke rentang ¼–4 tidak berlaku pada periode konfirmasi mana pun” implies that the rule did not apply to the confirmation periods. The rule applied, but no confirmation-period ratio hit the clamp.  
  Proposed fix: Rasio itu tidak diverifikasi terhadap target kesulitan dalam header blok; tidak ada rasio pada periode konfirmasi yang terkena pembatasan ke rentang ¼–4 (rasio pada satu periode eksplorasi terkena pembatasan itu).
- **F16** (major, segment 173): “Dua uji, diputuskan secara terpisah” can mean that the tests were chosen separately. The English refers to deciding the outcome of each test separately.  
  Proposed fix: <b>Dua uji,</b> dengan hasil masing-masing ditentukan secara terpisah; tidak ada koreksi untuk uji berganda yang dinyatakan atau diterapkan.
- **F17** (critical, segment 236): “Tidak terulang pada paruh eksplorasi” can be read as establishing that the underlying shift did not occur in that half. “Not replicated” describes the status of the finding, not the absence of the underlying effect.  
  Proposed fix: Sehingga kami melaporkannya sebagai pergeseran kecil di bawah ambang yang tidak tereplikasi.
- **F18** (major, segment 244): In “mining gap yang bergantung pada biaya,” the unspecified “biaya” can mean miners’ operating costs. Here “fee-dependent” refers to transaction fees.  
  Proposed fix: memodelkan kapan jeda penambangan yang bergantung pada biaya transaksi akan muncul

## Could not verify

- The supplied text does not show which charts are configured as shared or page-only, or how the translated labels appear in the rendered charts.
