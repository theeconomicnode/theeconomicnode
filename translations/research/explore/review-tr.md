# Translation review: /tr/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `57ef1828dd339d17550b0f7594734ae997552512004e44c3c98fe76f1616be44`; 15926 tokens in, 10204 out; about $0.07.

## Verdict

Only after the fixes below. Several passages change or obscure what was measured, which transactions a method applies to, or whether a result was observed or modelled.

## Findings

- **F1** (major, segment 5): “Düz çizgiler” can mean straight lines. The map distinguishes solid lines from dotted lines, not straight lines from curved ones.  
  Proposed fix: Kesintisiz çizgiler, çalışmalardan birinin diğeriyle bağlantısını açıkladığı durumlarda bu iki çalışmayı birleştirir.
- **F2** (major, segment 8): “Çizgiler birbirine bağlanan çalışmaları birleştirir” makes the standalone map description circular: it says the lines join studies that are joined, rather than studies that are related.  
  Proposed fix: Bitcoin araştırma haritası: her nokta çalışmalarımızdan birini gösterir; çizgiler ise birbiriyle bağlantılı çalışmaları birleştirir.
- **F3** (major, segment 37): “Bir adım büyüklüğünde” and “daha ince bir adımda” do not tell a Turkish reader that the comparison changes when the interval between round figures gets smaller.  
  Proposed fix: 2025'te, yuvarlak sayılar arasında belirli bir aralık esas alındığında yuvarlak dolar tutarları yuvarlak bitcoin tutarlarından daha yaygındı; daha küçük bir aralık esas alındığında ise daha az yaygındı.
- **F4** (major, segment 39): “Harcanıyor” is the first use of “spent” and lacks the required gloss. On its own it can make the question sound as though it measures purchases rather than movement on the blockchain.  
  Proposed fix: Bitcoin eskisine göre daha çok mu, daha az mı harcanıyor? Burada “harcanmak”, blokzincir üzerinde aktarılmak demektir; bu, mutlaka ödeme yapıldığı anlamına gelmez.
- **F5** (major, segment 40): The first use of “coin'ler” lacks the required gloss. Readers need to know that the first comparison counts separate pieces of bitcoin, while the second concerns an amount of bitcoin.  
  Proposed fix: 2023–25'te küçük coin'ler (ayrı bitcoin parçaları), 2013–16'daki aynı yaştaki coin'lere göre daha sık harcandı. Buna karşılık, zaten var olan bitcoin miktarının daha küçük bir bölümü harcandı; bunun nedeni netleşmedi.
- **F6** (critical, segment 42): “On iki yıl boyunca” can imply that the difference held throughout the twelve years. The English reports the comparison over the period as a whole, not for every part of it.  
  Proposed fix: Son dönemde fark küçüldü, ancak on iki yıllık dönem bir bütün olarak ele alınıp eşit bitcoin miktarları karşılaştırıldığında, Bitcoin'in büyük coin'leri küçük coin'lerinden daha sık harcandı.
- **F7** (major, segment 44): “Bitcoin bazen yavaşladı” describes episodes of slowing down. The English asks about times when Bitcoin was running slowly, regardless of whether it had just slowed down.  
  Proposed fix: Bitcoin bazen yavaş işledi. O zaman ücretler yükseldi mi?
- **F8** (major, segment 51): “Yerleşik kurallar” can make the theme sound like it concerns formal or protocol rules. The English refers to conventions, not requirements.  
  Proposed fix: Alışkanlıklar ve yerleşik uygulamalar
- **F9** (critical, segment 57): “Orantısız bir pay mı üstlendi” does not say that the share was disproportionately large, and “üstlendi” makes the bitcoin sound as though it took on the cost itself.  
  Proposed fix: Bitcoin ücretlerinin orantısız derecede büyük bir payı küçük bitcoin parçalarına mı düştü?
- **F10** (critical, segment 59): “Daha pahalıya mal olur mu?” reads as a general question about cost. It does not preserve the explicit hypothetical force of “Would.”  
  Proposed fix: Yeni Bitcoin imzaları kullanılsaydı, çok küçük coin'leri harcamanın ücreti, bu coin'lerin içerdiği bitcoin miktarını aşar mıydı?
- **F11** (major, segment 62): “Aradaki fiyat değişimlerine rağmen” can be read as referring to changes between 2011–15 and 2024–26. The English is about whether repeated amounts retained their value through price swings within the periods being compared.  
  Proposed fix: Fiyat dalgalanmalarına rağmen aynı Bitcoin adresine tekrar gelen tutarlar, 2024–26'da 2011–15'e göre dolar cinsinden daha sık, bitcoin cinsinden ise daha seyrek aynı kaldı.
- **F12** (critical, segment 65): “İşlemlerin tamamı için” can mean that all transactions were included. “For whole transactions” specifies the unit of analysis: the bands apply to the total value of each transaction, not to individual amounts within it.  
  Proposed fix: Ücret çalışması, dolar cinsinden aynı tutar aralıklarını işlemlerin toplam değerlerine uyguluyor.
- **F13** (critical, segment 68): “Zorluk ayarı sırasında” does not identify the reset as the point where slowing and timestamp shifts were tested; it can read as referring to an adjustment process or period.  
  Proposed fix: İlk olarak ücret ve blok arzı çalışması için toplanan blok tablosunu yeniden kullanıyor: aynı bloklar ve aynı iki haftalık zorluk dönemleri, burada zorluk ayarının yenilendiği noktada yavaşlama ve zaman damgası kaymaları açısından test ediliyor.
- **F14** (critical, segment 69): “Ek harcamalar” reads as extra expenditure, not a higher-than-expected count of coins spent. “Yani altı blok” also presents six blocks as equivalent to one hour, although the question explicitly asks what happens when the two timings differ.  
  Proposed fix: Bitcoin'de bir zamanlar, coin'lerin kayda geçmesinden yaklaşık bir saat ya da altı blok sonra beklenenden daha fazla coin harcanıyordu. Altı bloğun eklenmesi bir saatten uzun sürdüğünde bu fazlalık yine görülüyor mu? Görülüyorsa altı blok tamamlandığında mı, bir saat dolduğunda mı, yoksa bu iki zamanda da değil mi?
- **F15** (major, segment 72): “En hafif yeni imza … harcanmasını içerdiklerinden daha pahalı hâle getirirdi” obscures what is being compared: the fee to spend each affected coin and the amount of bitcoin in that coin. “En hafif” also leaves the reader to infer that the signature takes up the least space.  
  Proposed fix: Tek bir sabit ücret fiyatı varsayan modelde, en az yer kaplayan yeni imza kullanılsaydı, Bitcoin'deki coin'lerin neredeyse yarısı için harcama ücreti, her coin'in içerdiği bitcoin miktarını aşardı. Bu coin'lerin hepsi çok küçük tutarlıydı.
- **F16** (critical, segment 73): “Yeni imzalarla … daha pahalıya gelecek olan” presents the cost as a future outcome. The English defines the group by what would happen under a hypothetical use of new signatures.  
  Proposed fix: Yeni imzalar kullanılsaydı, bazı coin'leri bir işleme eklemenin maliyeti, içerdikleri bitcoin miktarını aşardı. Bu coin'ler, geçmişteki aynı yaştaki coin'lere göre daha sık harcanan küçük coin'ler arasında mı?
- **F17** (major, segment 75): “Yanlarındaki tutarlar” can mean amounts placed next to the round figures in a list or chart. The comparison is with amounts immediately below and above those figures in value.  
  Proposed fix: O çalışma, 10.000 $ altındaki tek tek tutarların, yuvarlak dolar rakamlarının hemen altındaki ve üstündeki değerlere kıyasla, bu yuvarlak rakamlara daha sık denk geldiğini buluyor.
- **F18** (major, segment 76): “Düzenli ödemeler” suggests payments made on a regular schedule. “Recurring payments” requires repetition, not regular intervals.  
  Proposed fix: İlk çalışma, fiyat değiştiğinde tekrarlanan ödemelerin dolar cinsinden mi, bitcoin cinsinden mi sabit kaldığı sorusunu açık bıraktı.
- **F19** (critical, segment 77): “İşlemlerin tamamına uygulanıyor” can mean that the classes were applied to every transaction. The English says they were applied to the full value of each transaction.  
  Proposed fix: Yuvarlak tutarları inceleyen çalışmayla aynı tutar sınıflarını kullanıyor; dolar cinsinden bu sınıflar günlük kapanış fiyatına göre belirleniyor. Burada sınıflar, her işlemin değerinin ne kadarının ücretlere gittiğini ölçmek için işlemlerin toplam değerlerine uygulanıyor.
- **F20** (major, segment 78): “Blok başına ücret oranı istatistikleri” can make “per block” sound like the unit of the fee rate. It is the statistics that are calculated separately for each block.  
  Proposed fix: 2026 ücret tabanına ilişkin bağlam grafiği, blok arzı ve ücretler çalışmasında her blok için hesaplanan ücret oranı istatistiklerinin aynısını kullanıyor.
- **F21** (major, segment 79): In “değerinin daha büyük bir payını ücretlere veren işlemler,” it is unclear whether “değerinin” refers to the round-dollar amount or the transaction. The denominator is the total value of the transaction.  
  Proposed fix: Yuvarlak dolar tutarlarının yer aldığı işlemlerde, toplam değerin ücretlere giden payı, aynı toplam değere sahip diğer işlemlerdekinden daha mı büyük?
- **F22** (major, segment 80): In “dolar cinsinden küçük tutarlı zincir üzerindeki etkinlik,” the modifiers run together and can make “küçük tutarlı” sound as though it describes the chain. The question concerns on-chain activity involving amounts with a small dollar value.  
  Proposed fix: Bloklar yavaş geldiğinde ve ücretler daha yüksek olduğunda, blokzincirde dolar karşılığı düşük tutarlarla ilgili etkinlik bir yıl sonra o sıradakinden daha mı düşük?

## Could not verify

- The rendered map was not provided, so I could not verify which map labels are displayed on their own or how they appear alongside the line styles.
