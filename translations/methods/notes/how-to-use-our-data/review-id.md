# Translation review: /id/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1a1772425290a207d52f363e1de6f9342347393c17ecbd1aad78fed146cc3584`; 9096 tokens in, 2183 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish exact multiples from rounding, make the chance correction clear, and remove ambiguity from the spreadsheet instructions.

## Findings

- **F1** (major, segment 10): “Jumlahkan kolom <code>n</code>, <code>usd_near</code>, dan <code>usd_bg</code>” can be read as adding the three columns together. The next step requires a separate total for each column.  
  Proposed fix: Untuk setiap kolom berikut, jumlahkan nilainya secara terpisah: <code>n</code>, <code>usd_near</code>, dan <code>usd_bg</code>.
- **F2** (major, segment 11): “Setelah dikoreksi untuk kebetulan” obscures what the correction accounts for: some output values fall near round dollar amounts by chance.  
  Proposed fix: Hasilnya seharusnya 3,9%: proporsi output tersebut yang nilainya bulat dalam dolar setelah dikoreksi untuk memperhitungkan kebulatan yang terjadi secara kebetulan. Itulah angka yang dilaporkan dalam studi.
- **F3** (critical, segment 27): “2,0% bulat ke 10.000 sats” suggests that values were rounded to 10.000 sats, rather than that the original values were exact multiples of 10.000 sats. “Setelah dikurangi kebetulan” also fails to say what is removed from the dollar share: the portion attributable to chance.  
  Proposed fix: Temuan pertama studi ini berbunyi: "Di antara output kecil (di bawah $100) dalam transaksi sederhana pada 2025, 3,9% bernilai bulat dalam dolar (setelah dikoreksi untuk memperhitungkan kebulatan yang terjadi secara kebetulan) dan 2,0% bernilai kelipatan 10.000 sats." Temuan lain menambahkan bahwa 5,6% dari output tersebut bernilai kelipatan 1.000 sats. Setiap contoh di bawah mereproduksi ketiga angka itu.
- **F4** (major, segment 41): “Harus dideskripsikan demikian” turns the English “should be described as one” into a mandatory instruction. It also leaves implicit that the comparison should be described as a new observation.  
  Proposed fix: Perbandingan yang Anda pilih setelah melihat data adalah observasi baru, bukan temuan terkonfirmasi, dan semestinya disebut sebagai observasi baru.

## Could not verify

- The code blocks referred to by the guide were not included in the supplied segments, so their contents could not be compared.
