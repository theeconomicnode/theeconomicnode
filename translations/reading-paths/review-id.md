# Translation review: /id/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `064c4b0bcae276f61b4e69ae79cd53dc4129eda8b7cc4225ca23e96daddb928d`; 16133 tokens in, 6419 out; about $0.05.

## Verdict

Only after the fixes below. The translation weakens a limitation in the page description and obscures the distinction between on-chain movement and purchases. Two study links also misstate the finding about bitcoin as a whole.

## Findings

- **F1** (critical, segment 2): “yang tak ditunjukkan studi” means what the studies do not show, not what they cannot show. It drops the limit on what the evidence can establish.  
  Proposed fix: lalu lihat temuan studi kami dan apa yang tidak dapat ditunjukkan oleh studi tersebut.
- **F2** (major, segment 2): “dibelanjakan” is unglossed in the standalone description. An Indonesian reader can take it to mean used for purchases rather than moved.  
  Proposed fix: misalnya apakah bitcoin dibelanjakan (dipindahkan, tidak selalu sebagai pembayaran) atau disimpan
- **F3** (major, segment 8): At the first visible use in the page body, “dibelanjakan” still reads as spending on purchases unless the reader has seen the separate page description.  
  Proposed fix: <a href="#spent">Apakah bitcoin dibelanjakan atau disimpan?</a> (Di sini, dibelanjakan berarti dipindahkan, tidak selalu sebagai pembayaran.)
- **F4** (major, segment 12): “Biaya dan tarif” says costs and rates, not costs and fees. The topic covers what users are charged, not just the rates at which charges are calculated.  
  Proposed fix: Ongkos penggunaan dan biaya transaksi
- **F5** (major, segment 19): At first use, “koin” is not defined. With “berapa ukurannya,” a newcomer can read it as a whole bitcoin or take size to mean physical size rather than the amount in each separate piece.  
  Proposed fix: Kami tidak dapat melihat orang, hanya koin, yaitu bagian bitcoin yang tercatat secara terpisah: seberapa sering koin itu berpindah dan berapa banyak bitcoin yang termuat di tiap koin.
- **F6** (critical, segment 28): “seluruh stok berpindah lebih jarang” can read as saying that the entire stock moves as a unit. The title describes movement across bitcoin as a whole, not a movement of all bitcoin.  
  Proposed fix: [Bitcoin: koin kecil lebih sering berpindah, bitcoin secara keseluruhan lebih jarang berpindah]
- **F7** (major, segment 30): “mencerminkan usia koin yang lebih tua” describes the age of an already older group. The question in English is whether the coins as a group simply got older.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini melihat seberapa sering bitcoin yang sudah ada dibelanjakan secara keseluruhan dan menanyakan apakah yang terjadi hanyalah kenaikan usia koin secara keseluruhan.
- **F8** (major, segment 38): “Untuk setiap 100 jumlah Bitcoin” and “banyaknya jumlah” obscure what is being counted in this standalone finding. The denominator is 100 recorded amounts, not 100 BTC, and about 2,7 is the excess count above chance.  
  Proposed fix: Untuk setiap 100 catatan jumlah bitcoin yang masing-masing bernilai di bawah $10.000, ada sekitar 2,7 catatan berangka bulat dalam dolar AS lebih banyak daripada yang diperkirakan muncul secara kebetulan. Kelebihan ini terutama ditemukan pada nilai di bawah $3.000; euro, yuan, yen, dan pound meninggalkan sedikit jejak atau tidak sama sekali.
- **F9** (critical, segment 48): “seluruh stok berpindah lebih jarang” again suggests movement of the entire stock rather than less movement across bitcoin as a whole.  
  Proposed fix: [Bitcoin: koin kecil lebih sering berpindah, bitcoin secara keseluruhan lebih jarang berpindah]
- **F10** (major, segment 49): “Setiap pembelanjaan membayar biaya” reads as a claim about purchases. “Each spend” refers to a movement of a coin on the network, whether or not it is a payment.  
  Proposed fix: Setiap pemindahan koin di jaringan Bitcoin dikenai biaya, tetapi studi ini tidak mengukur biaya.

## Could not verify

- Whether the Indonesian attribute strings in segments 13–15 replace the English title attributes in segment 12 on the rendered page.
- Whether recurring headings such as “Yang tidak ditunjukkannya” match the exact Indonesian wording on the linked study pages, which were not supplied.
