# Translation review: /tr/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8aae8b02fbbb45287d66f7c9243127b3beaee09b004466ec4d3e3258877a2225`; 8513 tokens in, 4491 out; about $0.03.

## Verdict

Only after the fixes below. The translation misstates how the table groups output counts, makes a reported sats threshold sound like a rounding operation, and obscures limitations on exploratory comparisons and payment coverage.

## Findings

- **F1** (major, segment 5): The citation of “Does anyone price in bitcoin?” lacks the required bracketed Turkish title.  
  Proposed fix: örnek olarak <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?] çalışmamızı kullanır.
- **F2** (major, segment 9): The citation of “Does anyone price in bitcoin?” again lacks the required bracketed Turkish title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?] çalışması için bu klasörde şunlar bulunur:
- **F3** (major, segment 15): “1. sürümü gösteren kod, yazıldığı sayıları” can be read as code that displays the version or uses numbers written into it. The English says that code using the version 1 address keeps returning the original numbers.  
  Proposed fix: böylece 1. sürümün adresini kullanan kod, yazılırken esas alınan sayıları döndürmeye devam eder.
- **F4** (critical, segment 17): “İşlem çıktılarını, işlem biçimini … ve dolar büyüklük sınıfını … sayar” makes transaction shape and size class sound like things counted alongside outputs. They are grouping dimensions. “Sayılar” also fails to specify that the row values are counts.  
  Proposed fix: Tablo, işlem çıktılarını UTC gününe, işlem biçimine (<code>simple</code>, <code>batch</code>, <code>consolidation</code>, <code>other</code>) ve dolar cinsinden tutar sınıfına (<code>small</code>: 100 $ altı, <code>mid</code>, <code>large</code>: 10.000 $ üzeri) göre sayar. Her satırda paylar değil, çıktı adetleri bulunur; bu nedenle paylar, adetler önce toplanıp sonra bölünerek hesaplanır.
- **F5** (major, segment 18): “10.000 sat'ın katı” and “1.000 sat'ın katı” change the fixed unit label “sats” to “sat.” “10.000 ve üzeri sütunlar” also leaves unclear that the threshold refers to the unit represented by each column.  
  Proposed fix: <code>btc_round_*</code> sütunları birbirini dışlar: her çıktı yalnızca bir kez, tutarının katı olduğu en büyük yuvarlak birime karşılık gelen sütunda sayılır. “10.000 sats’ın katı” için 10.000 ve üzerindeki birimlere karşılık gelen sütunlardaki adetler toplanır; “1.000 sats’ın katı” için bu toplama <code>btc_round_1000</code> sütunundaki adetler de eklenir.
- **F6** (major, segment 19): “Rastlantıya göre düzeltilir” does not clearly say that the correction accounts for amounts that happen to fall near round dollar figures.  
  Proposed fix: Dolar cinsinden yuvarlaklık ölçümü rastlantının etkisini hesaba katacak şekilde düzeltilir: net pay <code>(usd_near − usd_bg / 2) / n</code> ile hesaplanır, çünkü bazı tutarlar tesadüfen dolar cinsinden yuvarlak bir tutara yakın olur.
- **F7** (critical, segment 22): “10.000 sat'a yuvarlaktı” can imply that amounts were rounded to 10.000, whereas the finding counts amounts that were already exact multiples of 10.000 sats. Both F1 and N1 also change “sats” to “sat,” and “rastlantı düşüldükten sonra” does not clearly attach the adjustment to the dollar share.  
  Proposed fix: Çalışmanın F1 bulgusu şöyledir: “2025’te basit işlemlerdeki küçük çıktıların (100 $ altı) içinde, dolar cinsinden yuvarlak tutara sahip olanların payı rastlantı payı çıkarıldığında %3,9’du; tutarı 10.000 sats’ın katı olanların payı ise %2,0’dı.” N1 bulgusu, aynı grupta tutarı 1.000 sats’ın katı olan çıktıların payının %5,6 olduğunu ekler. Aşağıdaki örneklerin her biri üç sayıyı da yeniden üretir.
- **F8** (major, segment 34): The linked title “bir işlemin ödeme olmadığı durumlar” replaces the English title instead of following it in square brackets.  
  Proposed fix: (bunun neden önemli olduğunu <a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [bir işlemin ödeme olmadığı durumlar] açıklar).
- **F9** (critical, segment 36): In “yeni bir gözlemdir, doğrulanmış bir bulgu değildir ve öyle tanımlanmalıdır,” the referent of “öyle” is unclear. The English explicitly requires describing the comparison as a new observation.  
  Proposed fix: Verileri gördükten sonra seçtiğiniz bir karşılaştırma, doğrulanmış bir bulgu değil, yeni bir gözlemdir; onu yeni bir gözlem olarak tanımlamalısınız.
- **F10** (major, segment 36): “Doların ilk kez öne geçtiği yıl” can be read as a claim about the dollar itself rather than about the dollar-rounding measure discussed on the page.  
  Proposed fix: Çalışmanın kendi karar kuralları, örneğin dolar cinsinden yuvarlaklığın ilk kez öne geçtiği yılı belirleme kuralı, protokolünde yer alır.
- **F11** (critical, segment 37): “Emanetçi ödemeleri” can mean payments made by or to a custodian. The limitation concerns payments made through custodial services.  
  Proposed fix: Tablo, para üstü çıktıları da dahil olmak üzere çıktıları sayar ve bunları günlük kapanış fiyatına göre değerler; Lightning üzerinden veya saklama hizmetleri aracılığıyla yapılan ödemeleri ise göstermez.
- **F12** (major, segment 38): “Oluşturduklarınızı anma” reads as mentioning or commemorating what readers make, not as guidance on citation.  
  Proposed fix: Verilerle oluşturduğunuz çalışmalarda atıf
- **F13** (major, segment 50): “Her yayınla birlikte … listelenir” can imply that the note is listed again whenever something is published. The English says it is listed alongside all the other publications.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir.
- **F14** (major, segment 52): The citation lacks the bracketed Turkish title and leaves the publication type “Methods note” in English instead of using the glossary term “Yöntem notu.”  
  Proposed fix: The Economic Node (2026). Explore our data yourself, with free tools [Verilerimizi ücretsiz araçlarla kendiniz inceleyin]. Yöntem notu. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The standalone code examples are not included in the supplied segments, so their preservation could not be checked.
