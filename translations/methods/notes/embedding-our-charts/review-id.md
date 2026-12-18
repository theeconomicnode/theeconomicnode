# Translation review: /id/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b0903366c646ed187100cf1a8a8e00b78d0ec5357ee23c08cfaa61920315b81f`; 7807 tokens in, 5567 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the exact resolution change, clarify what is being compared and measured, and state the finding’s limitation and the code license unambiguously.

## Findings

- **F1** (critical, segment 25): “Melipatgandakan resolusi” can mean increasing the resolution severalfold. The English specifies exactly twice the resolution.  
  Proposed fix: <code>--zoom 2</code> menjadikan resolusi dua kali lipat agar hasil cetak tajam:
- **F2** (critical, segment 26): In “bila dicetak selebar enam inci, ukurannya kira-kira sama dengan teks isi biasa,” “ukurannya” can refer to the image. The six-inch width applies to the printed image, but the comparison with body text applies to the three credit lines.  
  Proposed fix: Jika gambar dicetak selebar enam inci, ukuran huruf pada ketiga baris kredit itu kira-kira sama dengan ukuran huruf pada teks isi biasa.
- **F3** (major, segment 28): In “apa yang tidak ditunjukkan ini,” the placement of “ini” obscures what does not show something. This is the line that states the finding’s limitation.  
  Proposed fix: baris "apa yang tidak ditunjukkan oleh temuan ini"
- **F4** (major, segment 28): “Saat Anda mengunggahnya” means “when you uploaded it.” The English means when the image was posted, including when it was embedded without a separate upload.  
  Proposed fix: sehingga cocok untuk penggunaan yang mengharuskan gambar tetap persis seperti saat Anda memublikasikannya.
- **F5** (critical, segment 32): “Jumlah bulat dalam bitcoin menurun” can be read as saying the BTC values themselves fell or that the chart is limited to whole BTC amounts. The English describes a downward trend for the category of amounts that are round when expressed in bitcoin.  
  Proposed fix: Grafik utamanya menunjukkan tren penurunan pada kategori jumlah yang bernominal bulat jika dinyatakan dalam bitcoin
- **F6** (critical, segment 32): “Dihargai dalam dolar, atau dalam bitcoin” can be read as being valued in those currencies, including by conversion. The caveat is about the currency in which prices are set.  
  Proposed fix: "tidak ada hasil di sini yang menunjukkan bahwa harga barang atau jasa ditetapkan dalam dolar atau dalam bitcoin."
- **F7** (major, segment 32): “Jelaskan ukurannya” can mean “describe its size.” The instruction is to say what the study measures: outputs, not payments.  
  Proposed fix: jelaskan apa yang diukur sebagaimana dijelaskan dalam studi: output, bukan pembayaran.
- **F8** (major, segment 34): “Mengolah datanya sendiri” can mean processing one’s own data, and “mengolah” narrows the scope to processing. The English refers more broadly to working with the study data itself.  
  Proposed fix: Ada catatan tersendiri tentang cara mengutip studi, set data studi, atau satu temuan dalam tulisan, serta tentang cara menggunakan data itu sendiri.
- **F9** (major, segment 43): “Kode dalam catatan MIT” can be read as code in an MIT note. The English says that the code in this note is licensed under MIT.  
  Proposed fix: Teks berlisensi <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>; kode dalam catatan ini berlisensi MIT. <a href="/licence/">Rincian</a>

## Could not verify

- The supplied text does not specify the exact statistic behind “bitcoin-round amounts falling,” such as whether the chart shows a count or a share.
- The SVG credit lines and the HTML, Python, Markdown, and image conversion examples referred to in the prose were not included in the supplied segments.
