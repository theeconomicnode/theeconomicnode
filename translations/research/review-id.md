# Translation review: /id/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4ea99098a9fb4f282cee17eddb3589d63809345bd5c60acb43f842e034ab2fb7`; 12523 tokens in, 2263 out; about $0.05.

## Verdict

Only after the fixes below. The standalone title adds a scope restriction that is not in the English, and two passages obscure how the publication handles evidence.

## Findings

- **F1** (major, segment 1): “Riset Bitcoin” makes the title sound like a category limited to research about Bitcoin itself. “Research” is the label for the entire section, including studies that use Bitcoin’s public record to answer questions about money.  
  Proposed fix: Riset
- **F2** (major, segment 22): “Apa yang tidak dapat dikatakan oleh bukti kepada kita” is a literal rendering that obscures the point of the heading: what readers cannot determine from the evidence.  
  Proposed fix: <b>Apa yang tidak dapat kita ketahui dari bukti:</b> definisi, keterbatasan, dan apa yang tidak ditunjukkan oleh suatu hasil.
- **F3** (major, segment 26): “Diperiksa terhadap sumber publik” does not clearly convey that the content of the methods notes is checked against public sources; it can be read as saying the sources themselves are examined.  
  Proposed fix: Replace “diperiksa terhadap sumber publik dan disetujui sebelum dirilis” with “isinya diperiksa dengan membandingkannya dengan sumber publik, lalu catatan tersebut disetujui sebelum dirilis”.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 10, 12, 29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should make clear how the public record is used to test claims, which results are listed, and what timing the public protocol ledger records.

- **F4** (major, segment 4): In “menguji apa yang dikatakan orang tentang ekonomi Bitcoin terhadap catatan publiknya,” the placement of “terhadap catatan publiknya” obscures that Bitcoin’s public record is the evidence used to test the claims.  
  Proposed fix: Kami menggunakan catatan publik Bitcoin untuk menguji pernyataan orang tentang ekonomi Bitcoin
- **F5** (major, segment 4): “Menemukan lebih sedikit daripada yang kami duga” suggests a smaller count of findings. The English says more generally that the studies found less than expected.  
  Proposed fix: Studi terbaru dicantumkan terlebih dahulu. Hasil studi yang tidak menemukan apa pun atau yang temuannya lebih terbatas daripada yang kami perkirakan juga dicantumkan.
- **F6** (major, segment 29): “Buku besar protokol publik kami” can read as a ledger of public protocols. The English says that the ledger itself is public.  
  Proposed fix: Dalam buku besar kami yang terbuka untuk umum, kami mencantumkan sidik jari protokol setiap studi yang diterbitkan
- **F7** (critical, segment 29): “Cap waktu Bitcoin-nya terbit sebelum atau sesudah penjalanan” suggests that the ledger records when the timestamp was published rather than when it was created. “Penjalanan” also leaves the event unclear; segments 8 and 21 use “pengujian dijalankan” for the run.  
  Proposed fix: dan keterangan apakah cap waktu Bitcoin untuk protokol tersebut dibuat sebelum atau sesudah pengujian dijalankan.
