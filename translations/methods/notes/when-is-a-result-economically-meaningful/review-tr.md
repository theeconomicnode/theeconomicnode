# Translation review: /tr/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8c9bdd43998a72cee0157b14d23e7ffe944ac334c2b917cf545a2d0b26358109`; 8383 tokens in, 5692 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between statistical detectability and economic importance and make clear what the ratios in the worked example measure.

## Findings

- **F1** (major, segment 2): “Gerçek bir istatistiksel sonuç” describes a genuine statistical result. The English says the result is real in the statistical sense, which is not enough by itself.  
  Proposed fix: Bir sonucun istatistiksel olarak gerçek olması neden tek başına yeterli değildir: çalışmalarımız, verileri görmeden önce önemli sayılacak en küçük etkiyi ve testin neyi saptayabileceğini nasıl belirler?
- **F2** (critical, segment 9): “Çoğu zaman” suggests that this is true most of the time. “Often” does not make a majority claim.  
  Proposed fix: Sıklıkla, elimizdeki veriler bir örneklem değildir.
- **F3** (major, segment 13): The construction “Bunun altında, ... değiştirmeyeceği büyüklük” makes the defining relationship hard to parse: it is the result whose effect size falls below the threshold that would not change the description.  
  Proposed fix: Etki büyüklüğü bu eşiğin altında kalıyorsa, sonuç istatistiksel açıdan ne kadar güçlü olursa olsun okurun söz konusu davranışı nasıl betimlemesi gerektiğini değiştirmez.
- **F4** (major, segment 14): “Test test, uygun olan terimlerle” is a calque that obscures the instruction: detection capability is reported separately for each test, in the form appropriate to that test.  
  Proposed fix: Saptama kapasitesi tasarıma ve sonuca bağlıdır; bu nedenle çalışmalar arasında karşılaştırılabilir tek bir eşik olarak değil, her test için ayrı ayrı ve o teste uygun biçimde (bir aralık, bir sınır ya da daha önce gözlemlenmiş etkilerin büyüklüğü olarak) belirtilir.
- **F5** (major, segment 16): “Çalışılmış bir örnek” reads as an example that has been studied rather than an example showing how the rule is applied.  
  Proposed fix: Uygulamalı bir örnek: coin büyüklüğü ve devir hızı
- **F6** (critical, segment 17): “Hem büyüklük farkı hem de dönemler arasındaki değişim için 2 katı” can make the factor of 2 refer to the sizes of the coins themselves. The example applies it to the turnover gap between size groups and to the change in that gap across periods.  
  Proposed fix: Dönem testi, hem farklı büyüklükteki coin'lerin devir hızları arasındaki fark hem de bu farkın dönemler arasındaki değişimi için ekonomik olarak anlamlı en küçük etkiyi <b>2 kat</b> olarak belirledi.
- **F7** (major, segment 17): “Coin büyüklüğü davranışı” reads as the behavior of coin size itself, rather than how spending behavior varies with coin size.  
  Proposed fix: Protokol gerekçeyi tek satırda veriyor: daha küçük farklar, okurun coin büyüklüğü ile harcanma hızı arasındaki ilişkiyi nasıl betimlemesi gerektiğini değiştirmezdi.
- **F8** (critical, segment 19): “En büyük ve en küçük coin büyüklükleri arasında ... oran” reads as a ratio of coin sizes. The English is elliptical, but the preceding context identifies a ratio of turnover rates. Likewise, “en az 2 katı kadar farklı” does not clearly say that the highest period's ratio must be at least twice the lowest period's ratio.  
  Proposed fix: Modele göre en büyük coin'lerin devir hızının en küçük coin'lerin devir hızına oranı 2014–19'da yaklaşık 54, 2020–22'de 38 ve 2023–25'te 6,5 idi. Test, en yüksek dönem oranının en düşük dönem oranının en az 2 katı olup olmadığını aralığın alt ucuna göre değerlendirdi. En yüksek dönem oranı en düşük dönem oranının 8,3 katıydı; bu karşılaştırma için aralık 5,9 ile 11,3 arasındaydı.
- **F9** (critical, segment 19): “Anlamlı bir sonuç” can be read as statistically significant. The conclusion is that the narrowing is economically meaningful, not merely detectable.  
  Proposed fix: Aralığın alt ucu bile 2'nin çok üzerindedir; dolayısıyla "aradaki fark daraldı" yalnızca saptanabilir değil, ekonomik açıdan da anlamlı bir sonuçtur.
- **F10** (major, segment 22): “Sıfır sonuç” omits the glossary's “(null)” and can be read as a measured effect of zero—the very interpretation the rule rules out.  
  Proposed fix: Kuralımız şudur: test, önemli olacak bir etkiyi saptayamıyorsa, sıfır sonuç (null) hiçbir zaman "etki yok" diye değil, "belirlenemedi" diye bildirilir.
- **F11** (critical, segment 24): “Yaklaşık 8 ile 100'ün üzerinde değişen büyüklük oranları” obscures both the range and what the ratios measure. “2 katını” leaves the reference unstated: the observed ratios far exceeded the factor-of-2 threshold.  
  Proposed fix: Protokol, keşif aşamasında gözlenen etkilerin (yaklaşık 8'den 100'ün üzerine kadar uzanan, farklı coin büyüklükleri arasındaki devir hızı oranlarının) 2 katlık eşiği çok aştığını belirtir.
- **F12** (major, segment 24): “Bir başarısızlığın bilgi verici olacağı” can suggest a technical failure of the test. In context, the informative outcome is a test that runs but does not show the expected effect.  
  Proposed fix: Bu nedenle, testin beklenen etkiyi göstermemesi de bilgi verici olurdu.

## Could not verify

Nothing listed.
