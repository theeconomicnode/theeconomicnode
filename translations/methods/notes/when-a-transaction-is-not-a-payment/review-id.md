# Translation review: /id/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `950b61a43c5d50461731507c199bb452f431fc81e0daed452ec1389638981fc6`; 8490 tokens in, 2329 out; about $0.02.

## Verdict

Only after the fixes below. The description omits who handles the measurement issue, and two passages need clearer wording about what classification does and how the published counts are grouped.

## Findings

- **F1** (major, segment 2): "cara itu mendistorsi metrik Bitcoin dan penanganannya" makes the four patterns sound like a single method and omits that the description covers how the authors’ studies handle those patterns.  
  Proposed fix: Mengapa output on-chain bukan pembayaran: kembalian, batching, konsolidasi, dan transfer ke diri sendiri; bagaimana pola-pola ini mendistorsi metrik Bitcoin dan bagaimana studi kami menanganinya.
- **F2** (major, segment 26): "mempersempit campuran aktivitas dalam tiap kelompok" adds a claim about every group. The English says that knowing the shape narrows the mix of possible activities, not that every class necessarily has a narrower mix.  
  Proposed fix: Bentuk transaksi mempersempit ragam aktivitas yang mungkin tercakup, tetapi tidak menunjukkan tujuan transaksi.
- **F3** (major, segment 37): "menghitung output per hari UTC, bentuk transaksi, dan kategori nilai dalam dolar" leaves it unclear whether the file gives counts for each combination of the three dimensions or separate counts by each dimension.  
  Proposed fix: yang mencatat jumlah output untuk setiap kombinasi hari UTC, bentuk transaksi, dan kategori nilai dalam dolar

## Could not verify

- The annual table rows and Python script are not included in the supplied segments, so their translation and preservation could not be checked.
