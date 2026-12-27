# Translation review: /id/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5f35c57f151e5977166f4573a94128ec66d3fb2fe9458375bea422c63894feda`; 18076 tokens in, 8721 out; about $0.06.

## Verdict

Only after the fixes below. The translation drops the commitment to publish criticisms from the standalone description, obscures the distinction between coin movement and a change of owner, and misstates what slowed in the block-arrival study.

## Findings

- **F1** (critical, segment 2): “Data, kode, dan koreksi” omits criticisms, dropping a publication commitment. “AI mencoba mematahkannya” also leaves the role of the AI reviewers unclear in a description that must stand alone.  
  Proposed fix: Cara kami menguji temuan tentang Bitcoin: kami mencatat setiap pengujian dan memberinya cap waktu, peninjau AI mencoba menemukan kelemahannya, dan kami menerbitkan data, kode, kritik, serta koreksi.
- **F2** (critical, segment 5): “Hasil apa yang akan membuktikan” reads as a future statement rather than specifying what result would prove the authors wrong if it occurred.  
  Proposed fix: Sebelum menjalankan studi, kami menuliskan apa yang akan kami ukur dan hasil seperti apa yang, jika diperoleh, akan membuktikan bahwa kami keliru.
- **F3** (major, segment 6): “Peninjau terpisah ... mencoba mematahkan setiap studi” is a literal rendering that obscures what the reviewers do: they look for weaknesses in the study.  
  Proposed fix: <b>Pihak lain mencoba mencari kelemahannya.</b> Peninjau dari pihak lain adalah model AI, bukan manusia. Mereka mencoba menemukan kelemahan dalam setiap studi. Kami menerbitkan kritik mereka dan jawaban kami bersama studi tersebut.
- **F4** (major, segment 11): “Bantah dulu pertanyaan itu” makes the step sound like refuting a question. The authors first look for reasons why the question need not be studied.  
  Proposed fix: <b>Pilih pertanyaan yang layak diteliti,</b> lalu coba cari dulu alasan untuk tidak menelitinya.
- **F5** (major, segment 13): “Cocokkan hasilnya dengan pilihan-pilihan wajar lainnya” suggests matching a result to a set of choices, not checking the result under alternative choices.  
  Proposed fix: <b>Jalankan pengujian sesuai rencana tertulis,</b> lalu periksa bagaimana hasilnya jika menggunakan pilihan lain yang masuk akal.
- **F6** (major, segment 14): “Biarkan ditantang dan dibangun ulang” tells readers to let something happen, rather than to arrange for the challenge and rebuild. “Mencoba mematahkannya” also obscures what the AI reviewers do.  
  Proposed fix: <b>Pastikan studi mendapat pengujian kritis dan grafiknya dibuat ulang.</b> Peninjau AI mencoba menemukan kelemahan studi, kami menerbitkan kritik mereka dan jawaban kami, dan setiap grafik dibuat ulang dari data yang dirilis.
- **F7** (major, segment 17): “Apa dan bukan apa pengukuran kami” and “Apa yang diklaim ditambahkan sebuah studi” are literal calques that obscure what the two linked sections cover. The link labels should match the corrected headings in segments 42 and 50.  
  Proposed fix: <a href="#measurements">Pengukuran kami: apa yang diwakilinya dan apa yang tidak</a> · <a href="#adds">Apa yang diklaim sebagai kontribusi suatu studi</a>
- **F8** (major, segment 23): “Mencoba membantah pertanyaannya” suggests refuting the question. The three criteria that follow are reasons not to pursue it, including that it has already been answered.  
  Proposed fix: <b>Tantangan.</b> Sebelum mengerjakan apa pun, kami mencoba mencari alasan untuk tidak meneliti pertanyaan itu. Apakah pertanyaannya keliru, tidak menarik, atau sudah dijawab di tempat lain?
- **F9** (major, segment 28): “Menjalankan ulang setiap temuan” treats the finding itself as something that is run. The step checks each finding by rerunning the analysis under alternative choices. The final “yang berbeda” also leaves it unclear which choices are varied.  
  Proposed fix: Kami menguji ulang setiap temuan dengan pilihan lain yang masuk akal dan yang bisa saja kami gunakan: rentang waktu, sampel, pengukuran, cara menjumlahkan data, atau cara menangani data yang hilang.
- **F10** (major, segment 31): In “Setiap kritik dijawab: diperbaiki,” the thing being corrected is grammatically the criticism, not the problem it identifies.  
  Proposed fix: <b>Tanggapan.</b> Setiap kritik ditanggapi: masalah yang ditunjukkannya diperbaiki atau dicatat sebagai keterbatasan, atau kritiknya ditolak dengan alasan. Tinjauan dan tanggapan kami diterbitkan bersama studi tersebut.
- **F11** (major, segment 36): “Apa dan bukan apa tinjauan AI kami” is a literal calque that obscures the heading’s distinction between what AI review does and what it does not count as.  
  Proposed fix: <b>Tinjauan AI kami: apa itu dan apa batasannya.</b>
- **F12** (major, segment 39): “Adakah yang dihargai dalam bitcoin” can suggest valuation rather than a price being set in bitcoin. That distinction matters because the paragraph says that a recorded amount is not proof of how a shop set its price.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Adakah yang harganya ditetapkan dalam bitcoin, atau semuanya dalam dolar?]
- **F13** (critical, segment 40): “Orang yang bergerak” and “orang yang berganti tangan” refer to people moving or being transferred. The limitation is that a recorded coin movement does not establish that the coin changed owners.  
  Proposed fix: Replace “Koin yang bergerak belum tentu orang yang bergerak.” with “Perpindahan koin bitcoin belum tentu berarti pergantian pemilik.” Replace the last sentence with “Koin juga bisa berpindah antardompet milik orang yang sama, jadi studi itu melaporkan perpindahan koin, bukan apakah koin berpindah dari satu pemilik ke pemilik lain.”
- **F14** (major, segment 40): The first use of “koin” does not say that it is a separate piece of bitcoin of any size. Without that gloss, readers can mistake the count for a count of whole bitcoins.  
  Proposed fix: Immediately after the bold lead, add: “Koin adalah satu bagian terpisah dari bitcoin, berapa pun jumlah bitcoin di dalamnya.”
- **F15** (critical, segment 41): “Saat blok bitcoin melambat” suggests that blocks themselves slow down. The measure is how slowly blocks arrive, not how slowly they move or are processed.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [Saat jeda antarblok Bitcoin lebih panjang, biaya naik]
- **F16** (major, segment 42): “Apa dan bukan apa pengukuran kami” is a literal calque that does not clearly tell readers that the section defines what the measurements represent and what they do not.  
  Proposed fix: Pengukuran kami: apa yang diwakilinya dan apa yang tidak
- **F17** (major, segment 43): In “apa yang dapat dan tidak dapat ditunjukkannya,” the pronoun can refer to the study as a whole. The English specifically requires naming what the thing counted can and cannot show.  
  Proposed fix: Setiap studi menyebutkan apa yang dihitungnya, apa yang dapat dan tidak dapat ditunjukkan oleh penghitungan itu, dan apakah suatu temuan bersifat deskriptif (apa yang terjadi), prediktif (apa yang cenderung terjadi berikutnya), atau kausal (apa yang membuatnya terjadi).
- **F18** (major, segment 49): “Memajukan pertanyaan” does not clearly express the condition for using outside data: it must clearly help answer a question about Bitcoin’s economy, not merely raise one.  
  Proposed fix: Kami memakai data eksternal hanya jika data itu jelas membantu menjawab pertanyaan tentang ekonomi Bitcoin, tidak pernah untuk menggantikan Bitcoin sebagai pokok bahasan, dan hanya jika lisensinya mengizinkan.
- **F19** (major, segment 50): “Apa yang diklaim ditambahkan sebuah studi” is a literal calque that obscures the distinction between a study’s claimed contribution and what it actually establishes.  
  Proposed fix: Apa yang diklaim sebagai kontribusi suatu studi
- **F20** (major, segment 51): “Tantangan terhadap hasil sebelumnya” can read as a difficulty concerning a previous result rather than a reasoned objection to it. The latter is the contribution the English lists.  
  Proposed fix: sanggahan terhadap hasil sebelumnya
- **F21** (major, segment 59): “Literatur baru memengaruhi tafsirannya” makes an actual influence on the interpretation the trigger for a new version. The English also covers new literature that is relevant to the interpretation without necessarily changing it.  
  Proposed fix: atau ketika ada literatur baru yang relevan dengan penafsiran tersebut
- **F22** (major, segment 60): “Dari deposit Zenodo-nya, arsip terbuka untuk riset” leaves it unclear what was deposited and whether Zenodo or the deposit is the archive. The identifiers come from archiving the study in Zenodo.  
  Proposed fix: Setiap studi yang terbit juga memiliki pengenal permanen (DOI) yang diperoleh melalui pengarsipan studi di <a href="https://zenodo.org/">Zenodo</a>, sebuah arsip terbuka untuk riset.

## Could not verify

- In segment 35, the English does not make clear whether “or its research outcome” identifies another source of labels or an outcome that serves as a label.
- The linked pages and study methods sections were not supplied. I could not check whether the links in segment 8 use official page titles or descriptive link text, whether the cited titles match their destination pages, or whether the quoted heading in segment 51 matches the existing Indonesian heading.
