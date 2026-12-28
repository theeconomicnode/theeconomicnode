# Translation review: /id/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a09fbeb743648fc3a292d47a7df788d38e3b001eab9b04ceb49ed238c31b17fb`; 11808 tokens in, 4239 out; about $0.03.

## Verdict

Only after the fixes below and verification of the missing end of the English description. The translation obscures what the reported 2.7 per 100 measures and makes the interpretation sound more certain than the English does.

## Findings

- **F1** (critical, segment 2): “sekitar 2,7 dari 100 jumlah lebih banyak berupa dolar AS bulat” can be read as 2.7 round amounts in total per 100. The English reports about 2.7 more per 100 than nearby amounts would give, but the translation omits that comparison. The description also leaves the reader to infer that the amounts are Bitcoin amounts.  
  Proposed fix: Replace the first sentence with: “Dari 2020 hingga November 2026, di antara jumlah Bitcoin di bawah $10.000, angka bulat dalam dolar AS muncul lebih sering daripada yang diperkirakan berdasarkan jumlah yang nilainya berdekatan, dengan selisih sekitar 2,7 kemunculan per 100 jumlah yang diamati.”
- **F2** (critical, segment 8): “sekitar 2,7 lebih banyak dari setiap 100” makes 100 sound like the comparison rather than the denominator. “yang akan diberikan jumlah tepat di atas dan di bawahnya” does not clearly say that the amounts just above and below each round figure are used to estimate how often round figures would occur.  
  Proposed fix: Dari 2020 hingga November 2026, di antara jumlah Bitcoin di bawah $10.000, angka bulat dalam dolar AS, seperti $50, muncul lebih sering daripada yang diperkirakan berdasarkan jumlah yang nilainya tepat di atas dan di bawah angka bulat tersebut. Selisihnya sekitar 2,7 kemunculan per 100 jumlah yang diamati. Untuk euro, yen, pound, dan yuan, selisihnya jauh lebih kecil.
- **F3** (major, segment 9): “Apa yang tidak ditetapkan” reads as what was not set or specified, rather than what the study does not establish.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F4** (critical, segment 12): “menunjukkan bahwa sebagian jumlah ditetapkan” presents the interpretation more firmly than “suggests.” “Kelebihan jumlah dolar AS yang bulat” can also sound like a surplus of dollars rather than more Bitcoin amounts matching round dollar figures than expected.  
  Proposed fix: Angka bulat dalam dolar AS yang muncul lebih sering daripada yang diperkirakan mengisyaratkan bahwa sebagian jumlah Bitcoin ditetapkan dalam dolar AS, baik oleh seseorang maupun oleh perangkat lunak.
- **F5** (major, segment 12): After “oleh seseorang atau oleh perangkat lunak,” the phrase “tidak dapat mengatakan yang mana” can be read as uncertainty about whether a person or software chose the amounts. “Which ones” refers to which amounts were set in dollars.  
  Proposed fix: Studi ini tidak dapat menentukan jumlah mana yang ditetapkan dalam dolar AS, sehingga tidak menyatakan bahwa sebagian besar orang memakai dolar AS.
- **F6** (major, segment 13): The citation replaces the project's exact English title instead of retaining it and adding the Indonesian title in brackets. The translation “berupa angka dolar AS bulat” also blurs the distinction between amounts matching round dollar figures and amounts being stated in dollars.  
  Proposed fix: Disusun berdasarkan studi <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50? [Apakah jumlah Bitcoin sesuai dengan angka bulat dalam dolar AS, seperti $50?]</a>, 19 Desember 2026.

## Could not verify

- Segment 2: The English description ends mid-phrase at “Far less for eu”. The exact ending and full list of currencies cannot be verified against “Jauh lebih sedikit untuk euro, yen, pound.”

## Minimal-diff review, 2026-12-28

Segments [2, 9, 12, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description misstates what the 2.7-per-100 difference is measured against, and several passages obscure the study’s limits or the scope of the offered analysis.

- **F7** (critical, segment 2): “Di bawah 10.000 dolar AS” does not say what is below the threshold, and “2,7 lebih banyak per 100 jumlah berupa dolar bulat daripada jumlah di sekitarnya” compares the count directly with nearby amounts. The English compares the count of round-dollar figures with the count expected from nearby amounts.  
  Proposed fix: Dari 2020 hingga November 2026, untuk setiap 100 jumlah Bitcoin dengan nilai di bawah 10.000 dolar AS, ada sekitar 2,7 lebih banyak yang berupa angka dolar AS bulat daripada yang diperkirakan berdasarkan nilai-nilai di sekitarnya.
- **F8** (critical, segment 9): “Apa yang tidak ditunjukkan” means what the study does not show. The English asks what the study does not establish: it can show a pattern without establishing a conclusion about it.  
  Proposed fix: Apa yang tidak dapat disimpulkan dari studi ini
- **F9** (major, segment 12): “Kelebihan jumlah dolar AS yang bulat” can be read as a surplus of dollars. The observation is that more recorded amounts matched round-dollar figures than expected, not that there were extra dollars.  
  Proposed fix: Jumlah yang berupa angka dolar AS bulat lebih banyak daripada yang diperkirakan. Selisih ini mengisyaratkan bahwa sebagian di antaranya ditetapkan dalam dolar AS, entah oleh seseorang atau oleh perangkat lunak.
- **F10** (major, segment 13): “Pemotongan data yang berbeda” suggests cutting or truncating the data rather than running the test on a different subset.  
  Proposed fix: Apakah Anda ingin hal ini diuji untuk periode lain atau pada bagian data yang berbeda?
- **F11** (major, segment 14): “Melakukan analisis satu pertanyaan pada blockchain Bitcoin” can read as analyzing a question on the blockchain itself. The offer is to address one question per analysis using data from the public Bitcoin blockchain.  
  Proposed fix: Kami mengkaji satu pertanyaan dalam setiap analisis dengan menggunakan data dari blockchain publik Bitcoin.
- **F12** (major, segment 15): “Lihat ukuran” suggests physical sizes and does not tell readers that the link leads to options for the scope of an analysis.  
  Proposed fix: <a href="/work-with-us/">Lihat pilihan cakupan analisis dan contoh pertanyaan</a>
