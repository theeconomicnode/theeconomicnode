# Translation review: /id/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `89576ba6126c58b64c0861a40e6c596260507b8b51c71ca1e8291c76bb98373c`; 8260 tokens in, 4393 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish summing the counts in columns from counting the columns themselves, state the chance correction and the 10,000-sats finding clearly, and restore the required format for citations to the project's pages.

## Findings

- **F1** (major, segment 5): The citation to “Does anyone price in bitcoin?” keeps the English title but omits the required bracketed Indonesian title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Adakah yang menetapkan harga dalam bitcoin?]
- **F2** (major, segment 9): The citation to “Does anyone price in bitcoin?” again omits the bracketed Indonesian title.  
  Proposed fix: Untuk <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Adakah yang menetapkan harga dalam bitcoin?], folder itu berisi:
- **F3** (major, segment 17): “Kelas ukuran dolar” does not clearly identify a class based on the output's value in dollars. The list should also make clear that days, shapes, and size classes are dimensions of the output counts, not additional things being counted.  
  Proposed fix: Tabel ini menyajikan hitungan output transaksi menurut hari UTC, bentuk transaksi (<code>simple</code>, <code>batch</code>, <code>consolidation</code>, <code>other</code>), dan kelas nilai output dalam dolar (<code>small</code>: di bawah $100, <code>mid</code>, <code>large</code>: di atas $10.000).
- **F4** (critical, segment 18): “Jumlah kolom dari 10.000 ke atas” reads as the number of columns, rather than the sum of their counts. “Menambahkan <code>btc_round_1000</code>” likewise does not say to add that column's count to the same sum.  
  Proposed fix: Kolom <code>btc_round_*</code> bersifat saling lepas: setiap output dihitung satu kali, pada kolom untuk satuan terbesar yang membagi habis nilainya. Untuk “kelipatan 10.000 sats”, jumlahkan hitungan pada kolom dari 10.000 ke atas. Untuk “kelipatan 1.000 sats”, tambahkan hitungan pada kolom <code>btc_round_1000</code> ke hasil penjumlahan tersebut.
- **F5** (major, segment 19): “Kebulatan dolar dikoreksi terhadap kebetulan” obscures what is being corrected, and “sebagian jumlah” can mean part of an aggregate sum rather than some individual output amounts.  
  Proposed fix: Pengukuran kebulatan nilai dalam dolar dikoreksi untuk memperhitungkan faktor kebetulan: proporsi bersihnya adalah <code>(usd_near − usd_bg / 2) / n</code>, karena ada output yang jumlahnya dalam dolar kebetulan mendekati angka bulat.
- **F6** (critical, segment 22): “Setelah dikurangi kebetulan” does not say what is subtracted from the measured share. “Bulat pada 10.000 sats” can be read as having or being rounded to the value 10,000 sats, rather than being a multiple of that unit.  
  Proposed fix: Temuan F1 studi ini berbunyi: "Di antara output kecil (di bawah $100) pada transaksi sederhana tahun 2025, 3,9% tergolong bulat dalam dolar (setelah dikurangi bagian yang diperkirakan terjadi secara kebetulan) dan 2,0% merupakan kelipatan 10.000 sats."
- **F7** (major, segment 34): The link text “ketika sebuah transaksi bukan pembayaran” replaces the cited page's English title instead of retaining it and adding the Indonesian title in brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [ketika sebuah transaksi bukan pembayaran] menjelaskan mengapa hal itu penting).
- **F8** (major, segment 36): “Potongan baru” reads like a new excerpt or fragment, not a new way of slicing the data for analysis. That obscures what the exploratory label applies to.  
  Proposed fix: <b>Pemilahan data yang baru bersifat eksploratif.</b>
- **F9** (critical, segment 37): “Pembayaran Lightning atau kustodian” does not clearly identify the second category as payments made through a custodian. This is a limitation on what the dataset can observe.  
  Proposed fix: Tabel ini menghitung output, termasuk output kembalian, menilainya dengan harga penutupan harian, dan tidak dapat mengamati pembayaran melalui Lightning atau melalui kustodian.
- **F10** (major, segment 39): “Tidak ada kewajiban mengutip” and “berkas kutipan” can refer to quoting text and files of quotations. The English says that a bibliographic citation is not required and that the citation files contain a separate dataset entry.  
  Proposed fix: CC0 berarti Anda tidak wajib mencantumkan sitasi. Jika Anda menerbitkan karya yang menggunakan data ini, mencantumkan sitasi dataset beserta versinya memungkinkan pembaca menemukan persis data yang Anda gunakan; berkas sitasi di setiap halaman studi memuat entri tersendiri untuk dataset.
- **F11** (major, segment 52): The recommended citation omits the bracketed Indonesian title and leaves the publication-type label “Methods note” in English rather than using the glossary term “Catatan metode”.  
  Proposed fix: The Economic Node (2026). Explore our data yourself, with free tools [Jelajahi sendiri data kami dengan alat gratis]. Catatan metode. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The code examples referred to in the prose were not included, so their contents and output could not be checked.
