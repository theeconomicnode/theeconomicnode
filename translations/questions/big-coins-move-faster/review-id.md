# Translation review: /id/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1db149f551bbee60a5516b1484cc172faa841588c4cec96db7a785aa9b6c1ad9`; 11785 tokens in, 3745 out; about $0.03.

## Verdict

Only after the fixes below. The standalone description leaves the 100-bitcoin cutoff ambiguous and omits the recent-period qualification. The translation also needs to distinguish holding bitcoin from owning it and make clear that the cited study reports a narrower gap, not a reversal.

## Findings

- **F1** (critical, segment 2): “koin 100 atau lebih” leaves the unit and what is being counted unclear. The cutoff is 100 bitcoin in each coin, not 100 coins.  
  Proposed fix: bitcoin dalam koin yang masing-masing berisi 100 bitcoin atau lebih
- **F2** (major, segment 2): In the standalone description, “dibelanjakan” without a gloss can be read as referring to purchases rather than movements.  
  Proposed fix: dibelanjakan (dipindahkan)
- **F3** (critical, segment 2): “Selisihnya menyempit” omits “lately,” and the translation drops the final fragment “Big coins still.” Segment 8 supplies the likely completion—that large coins still moved faster—but the full description source should be checked before publication.  
  Proposed fix: Belakangan ini selisihnya menyempit. Koin bitcoin besar tetap berpindah lebih cepat.
- **F4** (major, segment 9): “Apa yang tidak ditetapkan” reads as what was not set or decided, rather than what the study does not establish.  
  Proposed fix: Hal yang tidak dapat disimpulkan dari studi ini
- **F5** (critical, segment 10): “siapa memiliki apa” turns the limitation about identifying who holds which coins into a limitation about identifying who owns them. Holding and ownership are not necessarily the same.  
  Proposed fix: dan blockchain tidak menunjukkan siapa yang memegang koin mana.
- **F6** (major, segment 12): “pemegang besar yang membelanjakan” leaves it unclear what makes the holders ‘large’ and what they spend. The contrast is between large individual coins moving and holders of large amounts of bitcoin spending bitcoin.  
  Proposed fix: Perpindahan koin besar tidak sama dengan pembelanjaan bitcoin oleh pemegang bitcoin dalam jumlah besar.
- **F7** (critical, segment 13): “kini kurang” can suggest that large coins are now spent less often, rather than that their lead narrowed late in the study period. The citation also replaces the required exact English title instead of retaining it and adding the translation in square brackets.  
  Proposed fix: Ditulis berdasarkan studi <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan, tetapi selisihnya menyempit belakangan ini]</a>, 14 Desember 2026.

## Could not verify

- The exact continuation of the English description in segment 2: the supplied text ends at “Big coins still”. The proposed completion is based on segment 8.

## Minimal-diff review, 2026-12-28

Segments [2, 9, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to preserve what was compared and make clear that spending means moving bitcoin, not necessarily making a payment. The limitations heading, offer wording, and study citation also need correction.

- **F8** (critical, segment 2): “Daripada koin terkecil” compares bitcoin in large coins with the smallest coins themselves. The English compares how often bitcoin was moved in each size group, not how often the coins themselves were moved.  
  Proposed fix: Replace “sekitar 39 kali lebih sering daripada koin terkecil” with “sekitar 39 kali lebih sering daripada bitcoin dalam koin terkecil”.
- **F9** (major, segment 2): In the standalone description, “dibelanjakan” can be read as spending on purchases. The body glosses it as movement, but that gloss does not travel with the description.  
  Proposed fix: Replace “dibelanjakan” with “dibelanjakan (dipindahkan)”.
- **F10** (critical, segment 9): “Apa yang tidak ditunjukkan” can mean what the study does not show at all. “What it does not establish” limits what can be concluded without ruling out suggestive evidence.  
  Proposed fix: Apa yang tidak dapat dipastikan dari studi ini
- **F11** (major, segment 13): “Pemotongan data” sounds like cutting or truncating the data, rather than testing the same question on a different subset.  
  Proposed fix: Ingin pertanyaan ini diuji untuk periode lain atau pada bagian lain dari data yang sama?
- **F12** (major, segment 15): “Lihat ukuran” leaves readers to guess what is being sized. The link refers to the available scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan cakupan analisis dan contoh pertanyaan</a>
- **F13** (major, segment 16): The link gives only the Indonesian title, “Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan, tetapi belakangan selisihnya lebih kecil”. A citation to the project's own study must retain the exact English title and give the translation in square brackets.  
  Proposed fix: Ditulis berdasarkan studi <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [Pada 2014–25, koin bitcoin besar lebih sering dibelanjakan, tetapi belakangan selisihnya lebih kecil]</a>, 14 Desember 2026.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 9, 13, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description leaves the comparison unit unclear and can be read as referring to purchases. The limitations heading and the offer wording also need to match the English more closely.

- **F14** (critical, segment 2): “Untuk jumlah yang sama” does not say what was held equal. A reader could take it to mean equal numbers of coins rather than equal total amounts of bitcoin, which is what the 39-fold comparison uses.  
  Proposed fix: Replace “untuk jumlah yang sama” with “untuk jumlah total bitcoin yang sama”.
- **F15** (major, segment 2): In the standalone description, “dibelanjakan” can be read as spending on purchases. The study counts coins being moved, whether or not a payment was made. The gloss used in segment 8 is missing here.  
  Proposed fix: Replace “dibelanjakan” with “dibelanjakan (dipindahkan)”.
- **F16** (critical, segment 9): “Tidak dapat dipastikan” says what cannot be determined with certainty from the study. The English says what this study does not establish, without making a claim about what could be determined.  
  Proposed fix: Apa yang tidak ditunjukkan secara meyakinkan oleh studi ini
- **F17** (major, segment 13): “Pengelompokan data yang berbeda” limits the offer to regrouping the data. A “different cut of the data” can also mean testing a different subset.  
  Proposed fix: Ingin hal ini diuji untuk periode yang berbeda atau dengan pemilahan data yang berbeda?
- **F18** (major, segment 15): “Lihat pilihan cakupan” points readers to choices about what the work covers. “See the sizes” points to the available scales of commissioned analysis, distinct from the final scope agreed in writing.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan skala analisis dan contoh pertanyaan</a>
