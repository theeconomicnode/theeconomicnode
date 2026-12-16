# Translation review: /id/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `aafad3f917178847165177be77ff3cde5e2db0392c0686eba6b37728c9a32278`; 9206 tokens in, 5226 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish participant enrollment from recruitment, state the upper bound established by a timestamp, and preserve what the project had not yet demonstrated publicly.

## Findings

- **F1** (major, segment 2): “Di mana kami masih kurang” describes an ongoing, unspecified shortcoming rather than saying where the project has fallen short of its standard. “Memberinya” can also point to the confirmation run rather than the tests.  
  Proposed fix: Mengapa kami menuliskan uji untuk setiap studi sebelum putaran konfirmasi dan memberi cap waktu pada uji tersebut di Bitcoin, apa yang dibuktikan oleh cap waktu itu, dan dalam hal apa kami tidak memenuhi standar kami sendiri.
- **F2** (critical, segment 9): “Pasti” adds an explicit guarantee to “something will look surprising,” and “mudah sekali” strengthens “easy” to “very easy.”  
  Proposed fix: Jika buku besar itu dibagi menurut tahun, ukuran output, jam dalam sehari, atau jenis script, akan ada sesuatu yang tampak mengejutkan. Jika uji dipilih setelah hasilnya terlihat, orang dapat dengan mudah, bahkan tanpa sengaja, memilih rentang waktu, ambang, atau kelompok pembanding yang membuat suatu pola tampak paling kuat.
- **F3** (critical, segment 10): “Sebelum merekrut pasien” moves the registration deadline from patient enrollment to recruitment, which can begin earlier. The placement of “sejak 2005” also lets it modify recruitment rather than the journal requirement.  
  Proposed fix: dan sejak 2005 jurnal kedokteran terkemuka mewajibkan uji klinis didaftarkan sebelum pasien didaftarkan sebagai peserta [2].
- **F4** (major, segment 13): “Penjelasan-penjelasan pesaingnya” can mean explanations offered by competitors, rather than explanations that compete with one another.  
  Proposed fix: pertanyaan dan hipotesis, termasuk penjelasan yang saling bersaing;
- **F5** (critical, segment 27): “Sudah ada pada waktu tertentu” can be read as proof of existence at that particular time. The English makes the time an upper bound: the exact document existed no later than then.  
  Proposed fix: Cap waktu membuktikan bahwa dokumen ini, dalam bentuk yang persis sama, sudah ada paling lambat pada waktu tertentu.
- **F6** (major, segment 30): “Hasil nihil” drops “(null)” from the fixed result label and can be read as an absence of results rather than a null result.  
  Proposed fix: hasil nihil (null), hasil yang lebih sempit, dan hasil yang tidak konklusif
- **F7** (critical, segment 36): “Belum terbukti” frames the procedure as unproven. “Not yet demonstrated” introduces a narrower disclosure: the project had not yet made a published study available for outsiders to check.  
  Proposed fix: <b>Belum ditunjukkan:</b>
- **F8** (major, segment 36): “Memeriksa sebuah protokol terhadap buktinya” obscures that the check is whether the protocol matches its proof. “Uji yang seharusnya dilewatinya” can mean tests the result was supposed to go through, rather than tests it was meant to pass.  
  Proposed fix: belum ada studi yang diterbitkan, sehingga belum ada pihak di luar proyek yang dapat memeriksa kecocokan protokol dengan berkas buktinya atau membandingkan hasil yang diterbitkan dengan uji yang kriteria kelulusannya harus dipenuhi oleh hasil tersebut.
- **F9** (major, segment 38): “Memeriksanya terhadap Bitcoin” is an unclear calque of “check them against Bitcoin.” It does not clearly convey that Bitcoin provides the record used for verification.  
  Proposed fix: sehingga siapa pun dapat memeriksanya dengan merujuk pada catatan di blockchain Bitcoin.
- **F10** (critical, segment 39): “Sudah ada pada tanggal yang lebih belakangan tersebut” can be read as establishing existence on that date. The proof establishes only that the protocol existed no later than that later date.  
  Proposed fix: Bukti itu hanya menunjukkan bahwa protokol sudah ada paling lambat pada tanggal pemberian cap waktu setelah putaran tersebut.
- **F11** (critical, segment 42): “Mulai merekrut peserta” makes 1 Juli 2005 the cutoff for the start of recruitment. The English applies the cutoff to the start of enrollment.  
  Proposed fix: Ketentuan ini berlaku untuk uji klinis yang mulai mendaftarkan peserta pada atau setelah 1 Juli 2005.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their preservation could not be checked.
