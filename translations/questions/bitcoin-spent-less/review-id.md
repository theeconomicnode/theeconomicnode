# Translation review: /id/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e9cfdfd72502d2a33b4bde0a9d4053dea0eb3fbc52883b576b518ff5e11def71`; 11852 tokens in, 4400 out; about $0.03.

## Verdict

Only after the fixes below. The standalone title and description need to distinguish bitcoin moving from bitcoin being used for purchases. The description also needs its denominator restored and must be checked against the complete English source.

## Findings

- **F1** (major, segment 1): In the standalone title, «dibelanjakan» without a gloss reads as spending on purchases. The English uses «spent» for bitcoin that moved, whether or not it paid anyone.  
  Proposed fix: Apakah Bitcoin kini lebih sedikit dibelanjakan (dipindahkan) daripada dulu?
- **F2** (critical, segment 2): «Kini dibelanjakan» presents the comparison as a current pattern rather than a finding about a recent past period. The English says «were spent … lately».  
  Proposed fix: Replace «kini» with «belakangan ini» and frame the comparison as an observation from that period.
- **F3** (major, segment 2): On its own, «Koin kecil … dibelanjakan» can mean small or low-denomination currency coins used for purchases. The description neither names bitcoin nor explains the technical sense of «dibelanjakan».  
  Proposed fix: Belakangan ini, koin bitcoin yang masing-masing berisi sedikit bitcoin dibelanjakan (dipindahkan) sedikit lebih sering daripada koin sejenis yang berusia sama pada 2013–2016.
- **F4** (critical, segment 2): «Bagian bitcoin yang dibelanjakan tiap tahun lebih kecil» omits the explicit denominator in «a smaller share of all existing bitcoin». The English also cuts off after «was», so the ending supplied by the translation cannot be verified.  
  Proposed fix: Restore the denominator with «proporsi dari seluruh bitcoin yang ada». If the full English confirms that the missing predicate is «spent», use «Namun, setiap tahun, proporsi dari seluruh bitcoin yang ada yang dibelanjakan lebih kecil», and retain any comparison or qualification in the missing text.
- **F5** (major, segment 5): The repeated heading also uses «dibelanjakan» before the reader encounters the definition, so it can be read as a question about purchases rather than bitcoin moving.  
  Proposed fix: Apakah Bitcoin kini lebih sedikit dibelanjakan (dipindahkan) daripada dulu?
- **F6** (critical, segment 8): «Sebuah hasil yang tipis» suggests a slim margin or a result that only just passed a test. The English calls the result «narrow» without saying that it barely passed a test.  
  Proposed fix: Replace «sebuah hasil yang tipis» with «ini temuan yang terbatas».
- **F7** (major, segment 8): The stacked clauses in «bagian bitcoin yang ada pada awal tiap kuartal yang dibelanjakan lebih kecil» obscure what is being compared. The finding concerns a proportion, not an absolute amount: its denominator is the bitcoin that existed at the start of each quarter.  
  Proposed fix: Setiap tahun, jika dihitung dari bitcoin yang sudah ada pada awal tiap kuartal, proporsi yang dibelanjakan lebih kecil daripada pada 2016 sampai 2017.
- **F8** (major, segment 9): «Apa yang tidak ditetapkan» reads as what was not set or decided, rather than what the study's evidence does not establish.  
  Proposed fix: Hal yang tidak dapat dipastikan dari studi ini
- **F9** (major, segment 13): The citation drops the required exact English title. Its replacement, «lebih sering atau jarang», also restricts «more or less» to frequency and makes «less» sound like «rarely» rather than a comparison with the past.  
  Proposed fix: Ditulis berdasarkan studi <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [Apakah bitcoin kini lebih banyak atau lebih sedikit dibelanjakan daripada dulu?]</a>, 13 Desember 2026.

## Could not verify

- Segment 2: the English description ends after «was». The predicate and any comparison or qualification that follows cannot be checked from the supplied text.

## Minimal-diff review, 2026-12-28

Segments [2, 9, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to distinguish the recent study period from the present and make clear what was counted. The limitation heading and two commissioning phrases also need correction.

- **F10** (critical, segment 2): “Kini dibelanjakan” frames the finding as current behavior, whereas “were spent … lately” reports what happened in a recent period.  
  Proposed fix: Delete “kini” and open the sentence with “Pada periode terbaru yang diteliti,”.
- **F11** (major, segment 2): Read on its own, “koin kecil” does not identify Bitcoin or make clear that size refers to the amount in each coin. “Dibelanjakan” without a gloss can also be read as purchases rather than movements.  
  Proposed fix: Pada periode terbaru yang diteliti, koin bitcoin bernominal kecil dibelanjakan (dipindahkan) sedikit lebih sering daripada koin bitcoin bernominal kecil yang seusia pada 2013 sampai 2016.
- **F12** (critical, segment 9): “Apa yang tidak ditunjukkan” means “What it does not show.” The English heading is about what the evidence does not establish, not what it fails to show at all.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F13** (major, segment 13): “Pemotongan data” suggests truncating the data rather than examining a different subset of it.  
  Proposed fix: Ingin hal ini diuji untuk periode lain atau pada bagian data yang berbeda?
- **F14** (major, segment 15): “Lihat ukuran” does not tell the reader that “sizes” refers to the available scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan cakupan analisis dan contoh pertanyaan</a>
