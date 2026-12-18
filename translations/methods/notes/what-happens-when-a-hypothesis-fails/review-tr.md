# Translation review: /tr/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fd6c58c031192a61eb056c78c53e0bd85aa6b5a34bb2cd1bb39b1097be9329bb`; 7995 tokens in, 5175 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes a claim about how common unexpected patterns are, misstates a turnover frequency and the direction of two test results, and blurs what is frozen and what is reported in a follow-up.

## Findings

- **F1** (major, segment 2): The description ends at “daha dar iddialar” and omits “and why they matter.”  
  Proposed fix: Bitcoin çalışmalarımızın tutmayan veya yalnızca daha dar bir biçimde tutan tahminleri nasıl ele aldığı: sabit karar kuralları, yayımlanan sıfır sonuçlar (null), daha dar iddialar ve bunların neden önemli olduğu.
- **F2** (critical, segment 5): “Örüntülerin çoğu” means most of the patterns. The English says many, without claiming a majority.  
  Proposed fix: Bitcoin verilerinde bulmayı beklediğimiz örüntülerin birçoğu ya yoktur ya da beklediğimiz biçimde değildir.
- **F3** (critical, segment 11): “Sonuç geçerlidir” says the result is valid. The English says the prediction holds, but only within a narrower scope than the question asked.  
  Proposed fix: <b>Doğrulandı, daha dar:</b> tahmin tutar, ancak yalnızca sorunun kapsadığından daha dar bir kapsamda.
- **F4** (major, segment 14): “Çözülmedi” reads as an unsolved problem rather than the classification of a hypothesis whose support remains unresolved.  
  Proposed fix: Bir çalışma içinde her hipotez, kendi yazılı kuralına göre ayrıca “desteklendi”, “desteklenmedi” veya “belirsiz kaldı” olarak sınıflandırılır.
- **F5** (major, segment 16): “Big bitcoin coins move faster, but the gap has narrowed” is a cited title from the project’s own site and lacks the required bracketed Turkish translation.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Yüksek tutarlı bitcoin coin'leri daha hızlı el değiştiriyor, ancak aradaki fark daraldı] adlı çalışmamız
- **F6** (critical, segment 17): “Yılda yaklaşık 1,1 kat” and “yaklaşık 45 kat” express fold changes or ratios. The numbers are turnover frequencies per year.  
  Proposed fix: Devir hızı sekiz boyut bandının her birinde coin boyutuyla birlikte arttı: en küçük boyut bandında yılda yaklaşık 1,1 kez, en büyük boyut bandında ise yılda yaklaşık 45 kez. Coin'lerin harcandıkları andaki yaşı da boyut arttıkça azaldı.
- **F7** (critical, segment 17): “Ters yönde desteklenmedi” can mean that the hypotheses lacked support in the opposite direction. In the English, neither hypothesis was supported, and the observed results went in the opposite direction from the predictions.  
  Proposed fix: Her iki hipotez de “desteklenmedi” olarak bildirildi; sonuçlar öngörülenin ters yönündeydi.
- **F8** (critical, segment 18): “Boyut farkı” can mean a difference in the coins’ sizes themselves. The follow-up tests concern the observed gap between size groups, not whether their coin sizes converged.  
  Proposed fix: Coin boyutu grupları arasında gözlenen fark, işlem türlerinin dağılımı sabit tutulduğunda devam ediyor mu (evet, ancak azalıyor) ve zaman içinde değişti mi (2023'ten beri keskin biçimde daraldı)?
- **F9** (major, segment 20): “Does anyone price in bitcoin?” is a cited title from the project’s own site and lacks the required bracketed Turkish translation.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?] adlı çalışmamız
- **F10** (critical, segment 20): “Bitcoin cinsinden yuvarlak olmaktan çok dolar cinsinden yuvarlak” does not clearly compare frequencies, and “dolar yuvarlaması” can suggest an act of rounding. The study compares how often observed amounts meet each roundness criterion.  
  Proposed fix: … zincir üzerindeki küçük tutarların artık dolar cinsinden yuvarlak bir değere denk gelme sıklığının bitcoin cinsinden yuvarlak bir değere denk gelme sıklığını aşıp aşmadığını sordu. Yanıt, “bitcoin cinsinden yuvarlak”ın ne anlama geldiğine bağlıdır. 2025'te küçük çıktılar arasında dolar cinsinden yuvarlak tutarlar, 10.000 sats'ın tam katı olan tutarlardan daha sık görülür. Bitcoin için daha ince bir ölçüt olan 1.000 sats'ın katları esas alındığında ise bitcoin cinsinden yuvarlak tutarlar hâlâ daha sık görülür.
- **F11** (major, segment 21): “Birinci karşılaştırmayla öne çıkabilirdi” suggests that the study could have stood out. The English says the authors could have chosen to lead with just the first comparison.  
  Proposed fix: Çalışma yalnızca ilk karşılaştırmayı öne çıkarabilirdi; bu, daha sade bir başlık sağlardı.
- **F12** (critical, segment 25): “Bu protokol çalıştırılmadan önce dondurulur … izleyen bir test olarak bildirilir” makes the protocol the thing run and reported as a follow-up. The protocol is frozen before the test is run; it is the new test that is reported as a follow-up.  
  Proposed fix: Her yeni soru için ayrı bir protokol hazırlanır. Protokol, test yapılmadan önce dondurulur ve keşif aşamasında daha önce nelerin görüldüğünü belirtir. Yeni soruya ilişkin test, ilk test olarak değil, bir takip testi olarak bildirilir.
- **F13** (major, segment 28): “Gösterilen tek deneme olan bir bulgu” makes the finding itself an attempt. The English contrasts a finding that withstood many attempts with a finding for which only one attempt was shown.  
  Proposed fix: Okurlar, çok sayıda denemeden başarıyla geçen bir bulguyla, yalnızca tek bir denemenin gösterildiği bir bulguyu birbirinden ayıramaz.
- **F14** (major, segment 44): The citation omits the required bracketed Turkish title and leaves the publication type “Methods note” in English instead of using “Yöntem notu.”  
  Proposed fix: The Economic Node (2026). What we do when a prediction turns out wrong [Bir tahmin yanlış çıktığında ne yapıyoruz]. Yöntem notu. https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/

## Could not verify

Nothing listed.
