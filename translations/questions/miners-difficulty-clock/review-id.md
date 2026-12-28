# Translation review: /id/questions/miners-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d2c3db841203fcf091f4e082e309ce7f3f8e5f0bc93bf847d8f9ddb891e2c4d9`; 11805 tokens in, 4098 out; about $0.03.

## Verdict

Only after the fixes below. The English description must be completed before its omitted limitation can be translated and checked.

## Findings

- **F1** (major, segment 1): In “mempermainkan penyesuaian kesulitan,” the object of “kesulitan” is unclear in a standalone title, and “mempermainkan” can sound like toying with the adjustment rather than deliberately manipulating it.  
  Proposed fix: Apakah penambang Bitcoin memanipulasi penyesuaian tingkat kesulitan untuk menemukan blok?
- **F2** (critical, segment 2): The translation stops at “rata-rata” and omits the limitation that begins “This cannot rule out is”. The English breaks off before it identifies what cannot be ruled out.  
  Proposed fix: Use “Bitcoin menyesuaikan tingkat kesulitan menemukan blok setiap dua minggu. Dalam 235 periode, kami tidak menemukan perlambatan rata-rata yang cukup besar untuk dianggap berarti.” Then append the limitation beginning “Temuan ini tidak dapat mengesampingkan kemungkinan …” once the complete English clause is available.
- **F3** (major, segment 5): “Mempermainkan penyesuaian tingkat kesulitan” leaves the reader to infer what becomes more or less difficult and does not clearly convey deliberate manipulation.  
  Proposed fix: Apakah penambang Bitcoin memanipulasi penyesuaian tingkat kesulitan untuk menemukan blok?
- **F4** (critical, segment 8): “Dicap sekitar 74 detik lebih lambat” can be read as a delay in applying the timestamp. The 74 seconds refer to the difference between the time recorded on the last block and the expected time, not the speed or timing of the stamping process.  
  Proposed fix: Pada paruh data yang diuji, cap waktu pada blok terakhir setiap periode menunjukkan waktu sekitar 74 detik lebih akhir daripada yang diperkirakan. Selisih itu jauh di bawah ambang 600 detik yang kami tetapkan untuk menentukan apakah selisihnya berarti. Selisih ini bukan ukuran kesalahan jam.
- **F5** (major, segment 9): “Apa yang tidak ditetapkan” suggests something was not set or decided, rather than marking the limits of what the evidence establishes.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F6** (critical, segment 10): “Tidak dapat menyingkirkan satu penambang atau satu kelompok” says the study cannot remove or exclude the miner or group itself. It is the possibility that a miner or group acted alone that the study cannot rule out.  
  Proposed fix: Studi ini tidak dapat mengesampingkan kemungkinan bahwa satu penambang atau satu kelompok bertindak sendiri, atau bahwa ada efek yang lebih kecil daripada ambang yang kami tetapkan sebelumnya.
- **F7** (major, segment 10): “Satu rentang … berada di atas batas pada satu separuh data” makes it sound as though the date range itself exceeded the threshold, rather than the result for that range in one half of the data.  
  Proposed fix: Pada salah satu dari dua paruh data, hasil untuk rentang 2018 sampai 2021 melampaui ambang tersebut. Rentang itu tidak diuji secara terpisah.
- **F8** (major, segment 12): “Ini melihat semua penambang secara bersama” can suggest the miners acted together. The sentence describes how the analysis treats the miners collectively, not how they acted.  
  Proposed fix: Analisis ini melihat hasil gabungan untuk semua penambang.
- **F9** (critical, segment 13): “Penambang Bitcoin bisa melambat bersama” says the miners themselves could slow down; the source says they could slow something down by acting together. The citation also replaces the English title instead of retaining it and adding the translation in square brackets.  
  Proposed fix: Ditulis berdasarkan studi <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [Penambang Bitcoin bisa memperlambatnya jika bertindak bersama. Apakah mereka melakukannya?]</a>, 17 Desember 2026.

## Could not verify

- Segment 2: the scope of the final limitation, because the supplied English ends at “This cannot rule out is”.

## Minimal-diff review, 2026-12-28

Segments [2, 9, 10, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to make clear that the finding concerns the average across 235 periods, the limitations must state what the study did not establish, and the study citation must retain the English title.

- **F10** (critical, segment 2): “Dari 235 periode, kami tidak menemukan …, rata-rata” leaves “rata-rata” dangling. A standalone reader could take this to mean that none of the 235 periods had a meaningful slowdown, rather than that the average across them showed none.  
  Proposed fix: Bitcoin menyesuaikan tingkat kesulitan untuk menemukan blok setiap dua minggu. Berdasarkan rata-rata dari 235 periode tersebut, kami tidak menemukan perlambatan yang cukup besar untuk dianggap berarti.
- **F11** (critical, segment 9): “Apa yang tidak ditunjukkan” means what the study did not show, rather than what the evidence does not establish. The distinction matters because the study did see a result above the threshold in one half of the data without establishing it separately.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F12** (critical, segment 10): In “kemungkinan satu penambang atau satu kelompok yang bertindak sendiri,” the relative clause can attach only to the group. The study cannot rule out either a miner or a group acting alone. “Pengaruh yang lebih kecil daripada ukuran” also leaves unclear that the preset size is a threshold for the magnitude of the effect.  
  Proposed fix: Studi ini tidak dapat mengesampingkan kemungkinan bahwa satu penambang atau satu kelompok bertindak sendiri, atau bahwa ada efek yang lebih kecil daripada ambang yang kami tetapkan sebelumnya.
- **F13** (major, segment 10): “Satu rentang, 2018 sampai 2021, berada di atas batas pada satu separuh data” makes the date range itself sound as though it exceeded the threshold. It was the result for that period in one half of the data that exceeded it.  
  Proposed fix: Untuk rentang 2018 sampai 2021, hasilnya melampaui ambang tersebut pada salah satu paruh data, dan rentang itu tidak diuji secara terpisah.
- **F14** (major, segment 13): “Pemotongan data” suggests truncating or removing data. “A different cut of the data” means selecting or grouping the data differently for the test.  
  Proposed fix: Ingin hal ini diuji untuk periode lain atau dengan data yang dipilih atau dikelompokkan secara berbeda?
- **F15** (major, segment 14): “Melakukan analisis satu pertanyaan pada blockchain” can sound as if the analysis itself is performed on the blockchain. The service uses the public blockchain as its data source.  
  Proposed fix: Kami menggunakan data dari blockchain publik Bitcoin untuk melakukan analisis yang masing-masing berfokus pada satu pertanyaan.
- **F16** (major, segment 15): “Lihat ukuran” reads as a reference to physical dimensions or measurements, not to the available scopes of commissioned work.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan cakupan dan contoh pertanyaan</a>
- **F17** (major, segment 16): The link gives only “Penambang Bitcoin bisa bersama-sama memperlambat Bitcoin. Apakah mereka melakukannya?” A citation to the project's own study must retain the exact English title and append the Indonesian title in square brackets.  
  Proposed fix: Ditulis berdasarkan studi <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [Penambang Bitcoin bisa bersama-sama memperlambat Bitcoin. Apakah mereka melakukannya?]</a>, 17 Desember 2026.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 10, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to make clear what happens every two weeks and what was averaged. The body also needs to distinguish the recorded block time from the act of stamping the block and identify which half of the data was tested.

- **F18** (major, segment 2): In “kesulitan menemukan blok tiap dua minggu,” the two-week interval can be read as how often blocks are found rather than how often Bitcoin adjusts the difficulty.  
  Proposed fix: Setiap dua minggu, Bitcoin menyesuaikan tingkat kesulitan untuk menemukan blok.
- **F19** (major, segment 2): “Rata-rata dari 235 periode” leaves a standalone reader to guess what was averaged and drops the English attribution “we found.” The finding is about the size of the average slowdown, not an average of the periods themselves.  
  Proposed fix: Dalam analisis atas 235 periode penyesuaian itu, kami tidak menemukan perlambatan rata-rata yang cukup besar untuk dianggap berarti.
- **F20** (major, segment 8): In “seberapa sulit blok ditemukan setiap dua minggu,” the two-week interval can describe when blocks are found rather than when difficulty is adjusted.  
  Proposed fix: Setiap dua minggu, Bitcoin menyesuaikan tingkat kesulitan untuk menemukan blok.
- **F21** (critical, segment 8): “Pada separuh data yang diuji” can mean half of the data that underwent testing. The English refers to the half of the full dataset that was used for the test.  
  Proposed fix: pada paruh data yang digunakan untuk pengujian
- **F22** (critical, segment 8): “Blok terakhir suatu periode dicap sekitar 74 detik lebih lambat” can mean the act of stamping the block happened later. The 74 seconds refer to how much later the recorded timestamp was than expected.  
  Proposed fix: cap waktu pada blok terakhir suatu periode menunjukkan waktu sekitar 74 detik lebih akhir daripada yang diperkirakan
- **F23** (major, segment 13): “Pengelompokan data yang berbeda” specifically suggests regrouping the data. “A different cut of the data” also allows testing a differently selected subset.  
  Proposed fix: Apakah Anda ingin pengujian ini dilakukan untuk periode lain atau pada bagian data yang dipilih dengan kriteria lain?
