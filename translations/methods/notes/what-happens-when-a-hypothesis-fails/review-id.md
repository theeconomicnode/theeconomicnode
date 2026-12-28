# Translation review: /id/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `847c970eb715c54541995332061fc23e144a8b81459efe81df64aec5b8adb189`; 8024 tokens in, 2944 out; about $0.02.

## Verdict

Only after the fixes below. The description changes what it means for a prediction to hold in a narrower form and omits part of the note’s stated purpose. The turnover example also needs to distinguish the very largest coins from the broader group being measured.

## Findings

- **F1** (critical, segment 2): "Hanya sebagian terbukti" says the prediction was only partly proven. The English says it held in a narrower form, which is a restriction of scope, not a weaker degree of proof.  
  Proposed fix: Replace "atau hanya sebagian terbukti" with "atau hanya terbukti dalam cakupan yang lebih sempit".
- **F2** (major, segment 2): The description ends at "klaim yang lebih sempit" and omits "and why they matter," leaving out the note’s stated purpose of explaining why these practices matter.  
  Proposed fix: After "klaim yang lebih sempit", add ", dan mengapa semua itu penting".
- **F3** (major, segment 23): "Menyingkirkan koin terbesar" can be read as removing the entire largest size group. "Removing the very largest coins" refers to the extreme upper end, while the turnover being measured is that of the 100+ BTC group.  
  Proposed fix: Replace "menyingkirkan koin terbesar" with "mengeluarkan koin-koin di ujung paling atas rentang ukuran".

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

The Indonesian translation is faithful enough to publish as a labelled translation only after the fixes below. The main changes are to make the pre-test decision criteria explicit, state what the rounding comparisons measured, and distinguish the failed prediction from the result that contradicted it.

- **F4** (major, segment 5): “Apa yang dianggap benar, salah, atau belum jelas” blurs the distinction between a judgment already made and criteria written before the test for how its result will be judged.  
  Proposed fix: Sebelum setiap pengujian, kami menuliskan apa yang kami perkirakan serta kriteria untuk menilai apakah hasil pengujian menunjukkan bahwa prediksi kami benar, salah, atau belum dapat dinilai.
- **F5** (major, segment 6): “Satu studi mengharapkan bitcoin berperilaku” can read as saying the researchers hoped Bitcoin would behave that way, rather than that they expected it to.  
  Proposed fix: <b>Contoh:</b> dalam salah satu studi, kami menduga bitcoin akan mengikuti pola yang sama seperti uang tunai: uang kertas pecahan kecil sering berpindah tangan, sedangkan uang kertas pecahan besar tersimpan di laci.
- **F6** (major, segment 18): “Di Bitcoin, koin besar” and “koin berukuran lebih kecil” do not make clear that size means the amount of bitcoin in each separate piece. The supplied text also has no gloss at this first visible use of “koin”.  
  Proposed fix: Use <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Di jaringan Bitcoin, koin yang memuat lebih banyak bitcoin berpindah lebih cepat, tetapi selisihnya telah menyempit]. If this is the first prose use of “koin” on the page, use: “Dalam pengujian pertama yang dibekukan, studi itu memprediksi pola yang sama untuk bitcoin: koin—bagian bitcoin yang terpisah—yang memuat lebih sedikit bitcoin akan lebih sering dibelanjakan daripada koin yang memuat lebih banyak bitcoin.”
- **F7** (major, segment 22): “Apakah ada yang dihargai dalam bitcoin” can be read as asking what is valued or appreciated, rather than whether prices are set in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Apakah ada harga yang ditetapkan dalam bitcoin, atau semuanya dalam dolar?]
- **F8** (major, segment 22): “Pembulatan dolar unggul” sounds like a comparison of rounding actions, and “bitcoin tetap unggul” can read as a claim about the currency itself. The finding compares how often recorded amounts were round in each unit, with a smaller interval in the second comparison—not “ukuran bitcoin yang lebih halus”.  
  Proposed fix: Di antara output bernilai kecil pada 2025, jumlah yang bulat dalam dolar AS lebih sering dijumpai daripada jumlah yang tepat merupakan kelipatan 10.000 sats (satu sat adalah seperseratus juta dari satu bitcoin). Jika tolok ukur kebulatan dalam bitcoin memakai interval yang lebih kecil, yaitu kelipatan 1.000 sats, jumlah yang bulat dalam bitcoin tetap lebih sering dijumpai daripada jumlah yang bulat dalam dolar AS.
- **F9** (critical, segment 22): “Seperseratus juta bitcoin” can be parsed as one hundredth of a million bitcoin. The definition is a fraction of one bitcoin.  
  Proposed fix: satu sat adalah seperseratus juta dari satu bitcoin
- **F10** (major, segment 34): In the reusable reading suggestion, “Di Bitcoin, koin besar” does not identify what makes the coins large. The title should make clear that each contains a larger amount of bitcoin.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Di jaringan Bitcoin, koin yang memuat lebih banyak bitcoin berpindah lebih cepat, tetapi selisihnya telah menyempit]
- **F11** (major, segment 34): “Prediksi pertamanya ternyata berlawanan arah” makes the prediction itself sound as though it went in the opposite direction. It was the test result that went against the prediction.  
  Proposed fix: Dalam studi itu, hasil pengujian atas prediksi pertama justru berlawanan dengan prediksi tersebut.
