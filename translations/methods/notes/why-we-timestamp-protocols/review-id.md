# Translation review: /id/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fa7155dac3c64228648a5822f21a777a72e3cc403ce345abde1059b205a49dc5`; 9262 tokens in, 3811 out; about $0.03.

## Verdict

Only after the fixes below. The translation preserves the main methodological claims and limitations, but it needs to state more clearly where the project fell short, what the verification command establishes, and what “small” means in the second study’s title.

## Findings

- **F1** (major, segment 2): “Menulis uji” can mean writing or designing the tests rather than documenting them in advance. “Di mana kami kurang” does not clearly convey that the project fell short in applying the procedure.  
  Proposed fix: Mengapa kami mencatat uji untuk setiap studi sebelum putaran konfirmasi dan memberi cap waktu pada uji tersebut di Bitcoin, apa yang dibuktikan oleh cap waktu itu, serta apa saja kekurangan dalam penerapannya sejauh ini.
- **F2** (major, segment 25): “Blok Bitcoin mana yang menjadi saksinya” uses an unclear witness metaphor instead of saying that the second command identifies the block that attests to the fingerprint.  
  Proposed fix: Perintah pertama menampilkan sidik jarinya; perintah kedua mengonfirmasi blok Bitcoin mana yang menjadi bukti bahwa sidik jari itu sudah ada.
- **F3** (major, segment 39): “Koin bitcoin kecil” can be read as referring to physically small coins rather than coins with small amounts denominated in bitcoin.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins are spent more often</a> [Koin dengan nominal bitcoin yang kecil lebih sering dibelanjakan]

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not included in the supplied material, so their literal text and preservation could not be checked.
