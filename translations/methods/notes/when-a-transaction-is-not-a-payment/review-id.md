# Translation review: /id/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a276870f5f160617b31347e6dce58aca96fb417fe329fa59e89cb4d8a6e0d0ac`; 8486 tokens in, 2865 out; about $0.02.

## Verdict

Only after the fixes below. The description obscures what distorts the metrics and what the studies handle, and several passages leave room for misreading a limitation, the denominator of a reported proportion, or the code license.

## Findings

- **F1** (major, segment 2): The list ending in “distorsi metrik Bitcoin, dan penanganan di studi kami” leaves it unclear that the four patterns distort the metrics and that the studies address those patterns.  
  Proposed fix: Mengapa output on-chain bukan pembayaran: kembalian, batching, konsolidasi, dan transfer ke diri sendiri; bagaimana pola-pola ini mendistorsi metrik Bitcoin; serta bagaimana studi kami menanganinya.
- **F2** (major, segment 9): “Barang atau jasa yang berpindah tangan” works for goods, but when applied to services it can suggest a change of ownership rather than the provision of a service.  
  Proposed fix: atau apakah ada barang yang diserahkan atau jasa yang diberikan.
- **F3** (major, segment 37): “Output berbentuk itu” assigns the shape to the outputs themselves. The denominator for the second proportion is the outputs of transactions with that shape.  
  Proposed fix: dan proporsi output dari transaksi berbentuk itu yang jumlahnya merupakan kelipatan tepat dari 10.000 sats:
- **F4** (major, segment 49): “Kode dalam catatan MIT” can be read as code in a note from MIT rather than as code in this note that is licensed under MIT.  
  Proposed fix: Teks berlisensi <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; kode dalam catatan ini berlisensi MIT. <a href="/licence/">Rincian</a>

## Could not verify

- The body of the annual table and the Python script referred to in the note were not included in the supplied segments.
