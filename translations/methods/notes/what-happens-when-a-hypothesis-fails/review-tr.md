# Translation review: /tr/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cee6dae498130a4b8e8d650c7603acb6e80dc684f8d5f2abb7cd6f92483f8750`; 8183 tokens in, 3781 out; about $0.03.

## Verdict

Only after the fixes below. The description should make clear what is published and why it matters, and the warning about weak tests should use the fixed label for a null result.

## Findings

- **F1** (major, segment 2): In “yayımlanan sıfır sonuçlar, daha dar iddialar ve önemi,” the comma makes “yayımlanan” read as applying only to null results, and “ve önemi” leaves unclear what matters and drops the explicit promise to explain why. The fixed label is “sıfır sonuç (null).”  
  Proposed fix: Bitcoin çalışmalarımız tutmayan ya da yalnızca daha dar bir kapsamda tutan tahminleri nasıl ele alır: sabit karar kuralları, sıfır sonuçların (null) ve daha dar iddiaların yayımlanması ve bunların neden önemli olduğu.
- **F2** (major, segment 26): “Zayıf bir testi sıfır sonuç saymak” drops “(null)” from the fixed result label used in segment 12. In a warning that distinguishes a null from an inconclusive result, “sıfır sonuç” alone can be read as getting no result rather than assigning a specific result type.  
  Proposed fix: <b>Zayıf bir testin sonucunu sıfır sonuç (null) olarak sınıflandırmak.</b>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish the failed prediction from the result that contradicted it, clarify what the two sat thresholds measure, and restore the English title in the citation.

- **F3** (major, segment 6): “Küçük banknotlar” and “büyük olanlar” can be read as referring to the physical size of the notes. The cash analogy is about their denominations, as the translation makes clear in segment 18.  
  Proposed fix: düşük kupürlü banknotlar sık el değiştirir, yüksek kupürlü olanlar ise çekmecelerde durur.
- **F4** (major, segment 6): “Başarısız olan tahmini bildirdi ve bu tahmin hâlâ sayfadadır” can be read as saying that the page still shows the prediction itself, without saying that the study reported it had failed.  
  Proposed fix: Çalışma, tahminin tutmadığını bildirdi; bu bilgi hâlâ çalışmanın sayfasında yer alıyor.
- **F5** (major, segment 18): “İlk dondurulmuş testi” can sound like a test that was put on hold. In this methods note, the point is that the test’s rules were fixed before it was run.  
  Proposed fix: Kuralları önceden dondurulan ilk test de bitcoin için aynı öngörüyü ortaya koyuyordu: düşük tutarlı coin'lerin yüksek tutarlı coin'lerden daha sık harcanması bekleniyordu.
- **F6** (major, segment 22): “Dolar cinsinden mi yoksa bitcoin cinsinden mi” asks which unit leads. The English states a directional research question: whether round amounts are now more common in dollars than in bitcoin.  
  Proposed fix: adlı çalışmamız, zincir üzerindeki küçük tutarların günümüzde bitcoin cinsindekine göre dolar cinsinden daha sık yuvarlak olup olmadığını sordu.
- **F7** (major, segment 22): “Tam katlarına karşı ölçüldüğünde” followed by “dolar yuvarlaklığı öndedir” can make the sat multiples sound like a benchmark for measuring dollar roundness. Both sat thresholds define what counts as round in bitcoin; the result compares how often small output amounts are round in each unit.  
  Proposed fix: Bitcoin cinsinden yuvarlaklık için 10.000 sats (sat, bitcoin'in yüz milyonda biridir) değerinin tam katları esas alındığında, 2025'te küçük çıktıların tutarları dolar cinsinden daha sık yuvarlaktır. Daha küçük adımlı ölçüt, yani 1.000 sats değerinin katları esas alındığında ise bu tutarlar hâlâ bitcoin cinsinden daha sık yuvarlaktır.
- **F8** (major, segment 34): “İlk tahmini tersine çıkan” makes it sound as though the prediction itself reversed. The study found the opposite of what it first predicted.  
  Proposed fix: Bu, ilk tahmininin tersine sonuç veren çalışmadır.
- **F9** (major, segment 49): The citation replaces the English title with “Bir tahmin yanlış çıktığında ne yaparız?” The glossary requires the exact English title followed by the Turkish title in square brackets.  
  Proposed fix: The Economic Node (2026). What do we do when a prediction turns out wrong? [Bir tahmin yanlış çıktığında ne yaparız?]. Yöntem notu. https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/
