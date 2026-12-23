# Translation review: /id/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7a400f21cb20143da78ff7a93f1025ce2dd7cebe7a8813df44eab1d6d4c43ba2`; 16527 tokens in, 7259 out; about $0.11.

## Verdict

Only after the fixes below. The Indonesian version omits part of the page description, replaces an exact study period with an unspecified duration, and changes or obscures several distinctions about what the studies measured.

## Findings

- **F1** (major, segment 2): “Pertanyaan tentang uang” drops “plain,” and “dan apa yang tidak dapat ditunjukkan studi” keeps only what the studies cannot show. It omits the invitation to see what our studies found and leaves the standalone description grammatically incomplete.  
  Proposed fix: Baru di sini? Mulailah dengan pertanyaan sederhana tentang uang, misalnya apakah bitcoin dibelanjakan (dipindahkan) atau disimpan, lalu lihat temuan studi kami dan apa yang tidak dapat ditunjukkan oleh studi tersebut.
- **F2** (major, segment 10): “Jumlah yang tercatat di jaringan Bitcoin” replaces “bitcoin amounts” with amounts recorded on the Bitcoin network. The question is about the currency in which amounts of bitcoin were set, not about any figures recorded on the network.  
  Proposed fix: <a href="#dollars">Dalam mata uang apa jumlah bitcoin ditetapkan?</a>
- **F3** (major, segment 20): “Dihargai dalam bitcoin” can mean valued in bitcoin. The title asks whether prices were set in bitcoin, not whether something can be valued in bitcoin.  
  Proposed fix: [Apakah ada yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F4** (critical, segment 21): “Berjumlah dolar bulat” can mean amounts at round dollar figures, such as $50. “Whole-dollar amounts” means any integer number of dollars, without cents. The distinction matters because the sentence contrasts that measure with roundness in bitcoin.  
  Proposed fix: Pada 2025, nilai koin bitcoin kecil (di bawah $100) sering berupa bilangan bulat dalam dolar (tanpa sen), tetapi sama seringnya berupa angka bulat dalam bitcoin.
- **F5** (critical, segment 24): “Dalam dua belas tahun” gives a duration but loses the exact period “2014–25.” The translated title also says “koin besar” without identifying them as bitcoin coins.  
  Proposed fix: [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan, tetapi belakangan selisihnya menyempit]
- **F6** (major, segment 28): “Lebih sering atau lebih jarang” makes the title ask specifically about frequency. The English asks about bitcoin spent overall; the summary distinguishes that from how often small coins were spent.  
  Proposed fix: [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]
- **F7** (major, segment 32): “Jumlah yang tercatat di jaringan Bitcoin” describes figures by where they were recorded, rather than identifying them as amounts of bitcoin. This changes the subject of the heading.  
  Proposed fix: Dalam mata uang apa jumlah bitcoin ditetapkan?
- **F8** (major, segment 34): “Dihargai dalam bitcoin” can mean valued in bitcoin rather than having a price set in bitcoin.  
  Proposed fix: [Apakah ada yang harganya ditetapkan dalam bitcoin, atau semua harga ditetapkan dalam dolar?]
- **F9** (major, segment 35): “Dan seberapa sering dalam bitcoin” can be read as asking how often the amounts are in bitcoin. The study measures how often the amounts are round in bitcoin, just as it measures how often they are round in dollars.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini mengukur seberapa sering jumlah berupa angka bulat dalam dolar dan seberapa sering jumlah berupa angka bulat dalam bitcoin.
- **F10** (major, segment 37): “Jumlah bitcoin cocok dengan angka dolar bulat” can read as a comparison of the BTC and dollar numerals themselves, rather than a question about equivalent dollar values. “Lima puluh dolar” also spells out the dollar figure the title uses as its example.  
  Proposed fix: [Apakah jumlah bitcoin setara dengan angka bulat dalam dolar, seperti $50?]
- **F11** (major, segment 38): “Jumlah bitcoin … jatuh pada angka dolar bulat … pada jumlah di sekitarnya” is a literal construction that obscures the comparison: round dollar values versus nearby dollar values, for bitcoin amounts worth less than $10,000.  
  Proposed fix: Sejak 2020, jumlah bitcoin yang nilainya di bawah $10.000 lebih sering setara dengan angka bulat dalam dolar daripada dengan angka dolar di dekatnya; nilai bulat dalam euro, yen, pound, dan yuan jauh lebih jarang.
- **F12** (major, segment 45): “Blok yang lebih lambat” can describe blocks that are slower to process, rather than blocks arriving farther apart. In this standalone summary, the reader needs to know which timing was associated with higher fees.  
  Proposed fix: Dari 2016 hingga 2024, biaya transaksi Bitcoin lebih tinggi ketika jeda antarblok lebih panjang, dan biaya terendah mengalami kenaikan terbesar.
- **F13** (major, segment 47): “Menahan ruang blok” can suggest that miners reserve space, rather than deliberately leaving some block space unused. That obscures the behavior the study cannot rule out.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Studi ini tidak dapat menunjukkan bahwa kelompok penambang tidak pernah sengaja menyisakan ruang kosong dalam blok; jika satu kelompok melakukannya, tindakan itu mungkin tidak terlihat dalam angka gabungan ini.
- **F14** (major, segment 48): “Lebih sering atau lebih jarang” restricts the linked question to spending frequency. The English asks whether more or less bitcoin was spent overall.  
  Proposed fix: [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]
- **F15** (critical, segment 49): “Setiap koin yang dibelanjakan dikenai biaya” says that each individual coin is charged a fee. “Each spend pays a fee” refers to the spending event, not to a separate charge per coin.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini menunjukkan seberapa sering koin kecil dibelanjakan. Setiap kali bitcoin dibelanjakan, ada biaya yang dibayar, tetapi studi ini tidak mengukur biaya.
- **F16** (critical, segment 55): “Waktu blok” can mean the time recorded on a block, making the two measures sound like the same thing. The result distinguishes the actual intervals between blocks from the times written on the blocks.  
  Proposed fix: Dalam 235 periode dua mingguan Bitcoin, rata-rata di seluruh jaringan tidak menunjukkan pola yang cukup besar untuk dianggap berarti, baik pada jeda antarblok maupun pada waktu yang tercatat di blok.
- **F17** (major, segment 57): “Ukuran yang kami tetapkan sebelumnya sebagai berarti” is a literal construction that obscures the limitation: the researchers set a threshold in advance for how large an effect had to be to matter, and effects below that threshold cannot be ruled out.  
  Proposed fix: <b>Yang tidak ditunjukkannya:</b> Studi ini tidak dapat mengesampingkan kemungkinan bahwa satu penambang atau satu kelompok penambang bertindak sendiri, maupun kemungkinan adanya efek yang lebih kecil daripada ambang yang telah kami tetapkan sebelumnya untuk menilai apakah suatu efek cukup besar untuk dianggap berarti.
- **F18** (major, segment 59): “Waktu blok” can mean a block’s recorded time, while “blok datang lebih lambat” can suggest delayed delivery. The comparison is between fee rates when blocks arrived farther apart and when they arrived closer together.  
  Proposed fix: <b>Mengapa ada di jalur ini:</b> Studi ini melihat jeda antarblok dari sudut pandang pengguna: tarif biaya lebih tinggi ketika jeda antarblok lebih panjang.

## Could not verify

- Whether the rendered buttons use the Indonesian title attributes in segments 13–15; the supplied HTML in segment 12 preserves the English attributes.
- Whether the bracketed Indonesian study titles match the titles on the linked Indonesian study pages, which were not supplied.
