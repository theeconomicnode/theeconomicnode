# Translation review: /id/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ed5a75c5ef1ebefeb3c7cd2741262556fc4e5e1d97a54272f1a1f31b8a074353`; 16184 tokens in, 5906 out; about $0.09.

## Verdict

Only after the fixes below. The description misstates what the note explains about proof, and the translation needs to make clear when a change triggers relabelling and what a timestamp made after a test can establish. The citations also need to retain the English titles.

## Findings

- **F1** (major, segment 2): “Apa buktinya” asks what the evidence is, not what timestamping proves. The standalone description also leaves “putaran konfirmasi” unexplained.  
  Proposed fix: Mengapa kami mencatat pengujian tiap studi sebelum menjalankan pengujian untuk mengonfirmasi hasil dan mengapa kami memberi cap waktu pada catatan itu di Bitcoin; apa yang dibuktikan oleh cap waktu itu; dan dalam hal apa praktik kami belum memadai.
- **F2** (major, segment 6): “Tidak dikendalikan kedua belah pihak” can mean the two sides do not jointly control the person. The English rules out control by either side.  
  Proposed fix: dengan tanggal yang dicap oleh seseorang yang tidak berada di bawah kendali pihak mana pun dalam pertandingan itu
- **F3** (major, segment 34): “Perubahan setelah dibekukan” leaves the subject of “dibekukan” unstated, so the heading can read as though the changes themselves were frozen.  
  Proposed fix: Perubahan setelah protokol dibekukan
- **F4** (critical, segment 35): “Setelah hasil terlihat” can mean after the results became visible. The English makes seeing the results the trigger for logging the change and relabelling the analysis.  
  Proposed fix: Setiap perubahan yang dibuat setelah hasil dilihat akan dicatat, dan analisis yang terdampak akan diberi label ulang sebagai eksploratif.
- **F5** (major, segment 38): “Memeriksanya terhadap Bitcoin” is a literal rendering that obscures what readers can check the materials against: Bitcoin’s record.  
  Proposed fix: sehingga siapa pun dapat memeriksanya dengan merujuk pada catatan Bitcoin.
- **F6** (major, segment 38): “Adakah yang dihargai dalam bitcoin, atau semuanya dolar?” replaces the English study title instead of retaining it and adding the Indonesian translation in brackets. “Dihargai” can also mean ‘valued’ rather than ‘priced.’  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang ditetapkan harganya dalam bitcoin, atau semuanya dalam dolar?]
- **F7** (critical, segment 39): “Penjalanan” and “penjalanannya” do not clearly identify the confirming test run. That obscures the timeline of when the protocols were frozen, when the timestamps were made, and when a run may now begin.  
  Proposed fix: Replace “sepuluh detik sebelum penjalanan” with “sepuluh detik sebelum pengujian konfirmasi dimulai”; “setelah penjalanan” with “setelah pengujian itu selesai”; “setelah penjalanannya” with “setelah pengujian masing-masing selesai”; “apakah cap waktunya datang sebelum atau sesudah penjalanan” with “apakah cap waktunya dibuat sebelum atau sesudah pengujian”; and “penjalanan tidak dapat dimulai” with “pengujian konfirmasi tidak dapat dimulai”.
- **F8** (critical, segment 39): “Sudah ada pada tanggal yang lebih akhir tersebut” leaves the deadline implied. The proof establishes only that the protocol existed no later than that later date, not exactly when it came into existence.  
  Proposed fix: Bukti itu hanya menunjukkan bahwa protokol tersebut sudah ada paling lambat pada tanggal yang lebih akhir itu.
- **F9** (major, segment 39): The first use of “dibelanjakan” lacks the required gloss. Readers could take the title to be about purchases rather than bitcoin being moved.  
  Proposed fix: At first use, write “dibelanjakan (dipindahkan, tidak harus sebagai pembayaran)”.
- **F10** (major, segment 45): The linked study title “Adakah yang dihargai dalam bitcoin, atau semuanya dolar?” omits the English title required for citations to the project’s own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang ditetapkan harganya dalam bitcoin, atau semuanya dalam dolar?]
- **F11** (major, segment 60): The recommended citation replaces “Why do we fix our tests before we see the results?” with its Indonesian translation, leaving out the original title.  
  Proposed fix: The Economic Node (2026). Why do we fix our tests before we see the results? [Mengapa kami menetapkan uji sebelum melihat hasilnya?]. Catatan metode. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- Segment 39: The English title alone does not specify whether “more or less” means frequency, amount, or another measure. The Indonesian “lebih sering atau lebih jarang” selects frequency; the supplied material does not establish whether that is the intended reading.

## Minimal-diff review, 2026-12-28

Segments [19, 35, 39, 42] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 39 should make clear that the timestamp dates are relative to the full confirmation run and that the protocol ledger itself is public.

- **F12** (major, segment 39): “Pengujian konfirmasi” and “pengujian” can refer to an individual test rather than the full confirmation run. The timestamp disclosure and the new rule both refer to the full run, called “putaran konfirmasi” elsewhere on the page.  
  Proposed fix: Use “sepuluh detik sebelum putaran konfirmasi dimulai”, “setelah putaran itu selesai”, “setelah putaran masing-masing selesai”, “apakah cap waktunya dibuat sebelum atau sesudah putaran”, and “putaran konfirmasi tidak dapat dimulai” in the five respective places.
- **F13** (major, segment 39): “Buku besar protokol publik kami” can be read as a ledger of public protocols without saying that the ledger itself is publicly accessible.  
  Proposed fix: Replace “buku besar protokol publik kami” with “buku besar protokol kami yang terbuka untuk umum”.
