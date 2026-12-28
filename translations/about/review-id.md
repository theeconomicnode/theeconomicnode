# Translation review: /id/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ce50551857dcca01aa43375d70fde2c423b878132e0c7a2b6c6c7119b3ea95cf`; 15309 tokens in, 6472 out; about $0.10.

## Verdict

Only after the fixes below. The translation should preserve the scope of the conflict-of-interest policy, what the timestamp establishes, why negative results are published, and when a study’s DOI is displayed.

## Findings

- **F1** (major, segment 20): “Konflik kepentingan yang material” can be read as conflicts involving money or property. The English refers to significant conflicts, whether financial or not.  
  Proposed fix: Konflik kepentingan yang signifikan diungkapkan bersama studi yang dapat terdampak oleh konflik tersebut.
- **F2** (critical, segment 24): “Bukti itu menunjukkan kapan rencana tersebut ada” supplies a specific claim that the English leaves unstated. It can be read as saying the timestamp establishes when the plan came into existence, rather than providing dated evidence of its existence.  
  Proposed fix: Jika kami juga mencatat bukti bertanggal atas rencana itu di buku besar publik Bitcoin (cap waktu), bukti itu menunjukkan waktunya;
- **F3** (major, segment 26): “Hasil yang tidak menemukan apa-apa” can sound as though the study produced no result at all. The point is that a result is published even when the test did not find what it was looking for.  
  Proposed fix: <b>Hasil tetap diterbitkan meskipun pengujian tidak menemukan tanda-tanda yang dicari.</b> <a href="/research/">Daftar riset</a> mencantumkan setiap hasil, termasuk hasil tanpa tanda-tanda yang dicari, hasil yang lebih sempit, dan hasil yang tidak konklusif.
- **F4** (major, segment 28): “Setelah pengarsipannya selesai” ties display of the DOI to completion of the archival process. The English ties it specifically to the study’s deposit in Zenodo.  
  Proposed fix: DOI sebuah studi muncul di halaman studi tersebut begitu studi itu disimpan di Zenodo.
- **F5** (major, segment 31): “Analitik konvensional atas data blockchain” can mean analytics about the blockchain. “On-chain analytics” specifically refers to analytics using data recorded on the chain, and the glossary specifies “di rantai.”  
  Proposed fix: <b>Bukan analitik konvensional atas data yang tercatat di rantai.</b>

## Could not verify

- Segment 18: The English can refer either to early-stage investing in Bitcoin companies and technology companies or to early investing in Bitcoin itself as well as in technology companies. The translation takes the first reading.
- Segment 24: The exact referent of “when” in “the proof shows when” is not explicit in the English.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Indonesian should distinguish when the proof was recorded from when the plan came into existence, name what readers can verify, and make clear that Bitcoin’s public record is the evidence used to test claims.

- **F6** (critical, segment 24): “Bukti itu menunjukkan kapan rencana tersebut ada” makes the timestamp sound as though it dates the plan itself. It shows when the proof was recorded, not when the plan was first written or locked.  
  Proposed fix: bukti itu menunjukkan kapan bukti tersebut dicatat di buku besar;
- **F7** (major, segment 24): “Cara memverifikasinya” leaves readers unsure whether the methods explain how to verify a timestamp, the test run, or the stated order of events. “Verify one” refers to an individual timestamp.  
  Proposed fix: <a href="/methods/">Metode kami</a> menjelaskan cara memverifikasi cap waktu.
- **F8** (major, segment 37): “Menguji apa yang dikatakan orang tentang ekonomi Bitcoin terhadap catatan publiknya” is an awkward literal rendering of “test … against” that obscures the role of the public record as the evidence used to assess what people say.  
  Proposed fix: Kami menguji pernyataan orang tentang ekonomi Bitcoin berdasarkan catatan publik Bitcoin, dan kami mencantumkan sumber data serta karya terdahulu yang kami gunakan.
