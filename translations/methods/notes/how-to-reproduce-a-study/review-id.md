# Translation review: /id/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2d830e38ab0c48798daf14f6811e573791df34011e612c9ee5f19eab5f7a1cd6`; 7861 tokens in, 2830 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish the fingerprints from the files they identify, state clearly what triggers the one-week detection assurance, and correct the licensing and citation wording.

## Findings

- **F1** (critical, segment 21): The list “sidik jari kode pengujian, berkas harga eksternal yang dipakai, dan rentang blok yang dipindai” reads as saying that the study records the external price files themselves. It records their fingerprints, alongside the test-code fingerprints and the block range.  
  Proposed fix: Studi mencatat nilai yang sama di <a href="/research/does-anyone-price-in-bitcoin/study.json">study.json</a>, pada <code>provenance.data_sha256</code>, beserta sidik jari kode pengujian dan sidik jari berkas harga eksternal yang digunakan, serta rentang blok yang dipindai (0 sampai 979.414).
- **F2** (major, segment 23): The cross-reference gives only “mengapa kami memberi cap waktu pada pengujian kami”. For a citation to the project's own note, retain the English wording and add the translation in square brackets.  
  Proposed fix: (<a href="/methods/notes/why-we-timestamp-protocols/">why we timestamp our tests</a> [mengapa kami memberi cap waktu pada pengujian kami]).
- **F3** (critical, segment 26): “Grafik yang dipublikasikan dan berhenti dapat dibangun ulang” does not clearly say that the chart can no longer be rebuilt. That failure is what the English says would be detected within a week.  
  Proposed fix: Jika pemeriksaan gagal, situs tidak diperbarui. Jika pemeriksaan mingguan gagal, audit harian kami menandai kegagalan itu. Dengan demikian, jika grafik yang telah dipublikasikan tidak lagi dapat dibangun ulang, masalah itu akan terdeteksi dalam waktu satu minggu.
- **F4** (major, segment 39): “Kode dalam catatan MIT” can be read as code in an MIT note. MIT is the license for the code in this note.  
  Proposed fix: Teks berlisensi <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; kode dalam catatan ini berlisensi MIT. <a href="/licence/">Rincian</a>
- **F5** (major, segment 43): The citation correctly retains “Check our results yourself, on your own computer” but omits its required bracketed translation. “Methods note” is the publication type, not part of the title, and should use the glossary term “Catatan metode”.  
  Proposed fix: The Economic Node (2026). Check our results yourself, on your own computer [Periksa sendiri hasil kami, di komputer Anda]. Catatan metode. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The script and its printed output are not included in the supplied segments, so I could not check whether those blocks were preserved.
