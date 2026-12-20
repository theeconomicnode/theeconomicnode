# Translation review: /tr/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `8f29652444d336c5432f9b2f1e682c05f69e0dda03334ab0ffec505bdd4b1326`; 39905 tokens in, 12704 out; about $0.10.

## Verdict

Only after the fixes below. The Turkish translation is close overall, but several passages obscure what was measured, what the percentages refer to, or how the tests were documented. The standalone chart text also needs to distinguish recorded amounts from the act of rounding and from the relative performance of currencies.

## Findings

- **F1** (major, segment 2): The standalone question “dolar mı, bitcoin mi cinsinden yuvarlak?” splits the phrase with “cinsinden” and can be read as asking which currency the amounts are denominated in, rather than which currency they look round in.  
  Proposed fix: Küçük bitcoin tutarları artık hangi para biriminde yuvarlak görünüyor: dolar mı, bitcoin mi? İncelemede 2010'dan bu yana her blok kullanıldı ve veriler açılmadan önce dondurulan tahminler sınandı.
- **F2** (major, segment 8): “bitcoin'in ana yuvarlak birimleri” sounds like a set of bitcoin denominations that are themselves round. The comparison is between shares of amounts that meet rounding criteria.  
  Proposed fix: <b>Bitcoin ağında kaydedilen küçük tutarlar arasında dolar cinsinden yuvarlak olanların payı artık bitcoin cinsinden yuvarlaklık için kullanılan başlıca ölçütlere uyanların payından daha yüksek; bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmesidir.</b>
- **F3** (critical, segment 11): “bir veya iki tutar ödeyenler” makes the transaction class sound as though it is defined by making payments. The English defines it by the number of amounts a transaction pays out, including amounts that are not payments.  
  Proposed fix: “basit işlemlerde (bir veya iki çıktı oluşturan işlemlerde) kaydedilen küçük tutarlar”
- **F4** (critical, segment 13): “yuvarlamadaki farkı” describes a difference in the act of rounding. The data show a difference in how often the recorded amounts are round, not whether or how anyone rounded them.  
  Proposed fix: Veriler, tutarların iki para biriminde ne sıklıkla yuvarlak olduğunu gösterir, bu sıklıkların neden farklı olduğunu göstermez: tasarrufları, ödemeleri ve hesaplar arası aktarımları birbirinden ayıramaz.
- **F5** (major, segment 16): In the standalone title, “küçük çıktılar” leaves the reader to infer both what produced the outputs and what makes them small. It can read as a reference to small results or printouts rather than low-value Bitcoin transaction outputs.  
  Proposed fix: Bitcoin işlemlerindeki küçük tutarlı çıktılar bitcoin cinsinden daha seyrek yuvarlak
- **F6** (critical, segment 18): “1.000 sats'ın tam katı olanlar ... düşüyor” and the corresponding 10,000-sat and dollar clauses name the outputs themselves, not their shares. The percentages describe shares, not changes in the number of outputs.  
  Proposed fix: Çizgi grafik, logaritmik ölçek. Küçük Bitcoin çıktıları arasında tutarı 1.000 sats'ın tam katı olanların payı 2014'te %37'den 2026'da %2,5'e düştü. 10.000 sats'ın tam katı olanların payı %31'den %0,9'a düştü. Dolar cinsinden yuvarlak olanların payı belirgin bir eğilim göstermeden %1,7 ile %5,1 arasında kaldı. Bu pay 2021–22'de 10.000 sats'ın tam katı olanların payını geçti, 2023–24'te geride kaldı ve 2025 ile 2026'da yeniden öne geçti.
- **F7** (major, segment 19): “şans eseri orada beklenenler” leaves the subtraction unclear, and “bitcoin tarafı ... şişmiş olabilir” does not clearly name the chart measurement that may be inflated.  
  Proposed fix: Replace the two affected sentences with: “Mavi çizgi, o günkü fiyatla yuvarlak bir dolar tutarının en fazla %1 uzağında kalan çıktıları sayar; bu aralığa rastlantıyla düşmesi beklenen çıktı sayısı toplamdan çıkarılır. Tutarı bitcoin cinsinden yuvarlak olan çıktıların 2023'teki payı, <dfn>inscription</dfn> çıktıları (görüntü gibi, Bitcoin'e yazılmış veriler taşıyan küçük coin'ler) nedeniyle yüksek çıkmış olabilir; bu çıktılarda yaygın varsayılan tutar tam 10.000 sats'tır.”
- **F8** (major, segment 24): “Ana sayılar ... işlemleri kullanır” and “ödemeler ya da onları kimin gönderdiği için bir etiket değildir” obscure the methodological distinction: the main figures are based on a structural class, which identifies neither payments nor senders.  
  Proposed fix: Öne çıkan sayılar <b>basit işlemlere</b> dayanır (birleştirme niteliğinde olmayan, bir ya da iki çıktılı işlemler). İşlem biçimi yapısal bir sınıflandırmadır; bir işlemin ödeme içerip içermediğini veya ödemeyi kimin gönderdiğini göstermez: basit bir işlem, genellikle bir para üstü çıktısıyla birlikte, bir ödeme, para çekme işlemi veya kişinin kendi hesapları arasında bir aktarım içerebilir.
- **F9** (major, segment 25): The standalone title starts with “Büyük çıktılar” without making clear that “büyük” refers to the amount of a Bitcoin transaction output. “Dolar cinsinden yuvarlaklık öne çıkıyor” is also less clear than naming which recorded amounts look round.  
  Proposed fix: Bitcoin işlemlerindeki büyük tutarlı çıktılar daha sık bitcoin cinsinden yuvarlaktı; küçük tutarlı çıktılarda eğilim dolar yönündeydi
- **F10** (major, segment 26): “günlük kapanıştaki büyüklüğe göre” leaves it unclear what is sized at the close. The groups are based on the value of each output at the daily closing price, not on a market measure at the close.  
  Proposed fix: 2025'te basit işlemlerdeki çıktıların her para biriminde yuvarlak olanlarının payı; çıktı grupları, günlük kapanış fiyatıyla hesaplanan dolar değerine göre
- **F11** (major, segment 33): “bitcoin'in ana yuvarlak ölçütü” makes the criterion itself sound round and obscures what the dollar-round amounts are being compared with.  
  Proposed fix: Kanıtlar, küçük zincir üstü çıktılar arasında bitcoin cinsinden yuvarlak tutarların seyrek hâle geldiğini ve dolar cinsinden yuvarlak tutarların artık bitcoin cinsinden yuvarlaklık için kullanılan ana ölçüte uyan tutarlardan daha fazla olduğunu düşündürüyor.
- **F12** (major, segment 34): “iki ölçüt ... kayıyor olabilir” suggests that the criteria themselves are changing. The counterargument is that the measured shares could be changing even without a change in behavior.  
  Proposed fix: Ancak bu iki ölçütle hesaplanan paylar davranış değişiklikleri nedeniyle değil, mekanik nedenlerle değişiyor olabilir. En önemli iki mekanizma şunlardır.
- **F13** (major, segment 39): The standalone title “Dolar yuvarlaması en çok sakin günlerde görünür” can be read as a claim about an act of rounding dollars. The chart shows that recorded Bitcoin amounts looked round in dollars more often on days with smaller price swings.  
  Proposed fix: Küçük Bitcoin tutarları en sık fiyatın az oynadığı günlerde dolar cinsinden yuvarlak göründü
- **F14** (major, segment 53): “turuncu, 10.000 sats'ın tam katıdır” says the orange series itself is an exact multiple, rather than saying what the bars represent.  
  Proposed fix: Mavi çubuklar, dolar cinsinden yuvarlak olan çıktıların rastlantı için düzeltilmiş payını; turuncu çubuklar ise tutarı 10.000 sats'ın tam katı olan çıktıların payını gösterir.
- **F15** (major, segment 66): As a standalone chart title, “dolar ... önde” can be read as a claim about the dollar's market performance. The Turkish title does not identify the measured comparison.  
  Proposed fix: 2025'ten beri küçük Bitcoin çıktılarında dolar cinsinden yuvarlak olanların payı, hem tüm günler birlikte hem de yalnızca sakin günler alındığında 10.000 sats'ın tam katı olanların payından yüksek
- **F16** (major, segment 77): “net yuvarlak-dolar payı”, “başlıca yuvarlak-bitcoin payı” and “bitcoin yuvarlamasının sönmesi” obscure the two shares and can make the decline sound like a decline in an act of rounding rather than in the prevalence of round amounts.  
  Proposed fix: <b>Şimdi:</b> küçük zincir üstü çıktılar arasında, dolar cinsinden yuvarlak olanların rastlantı için düzeltilmiş payının, bitcoin cinsinden yuvarlaklık için kullanılan ana ölçüte uyanların payından yüksek olduğunu söyleyebiliriz. On yılda bu iki pay arasındaki farkı değiştiren başlıca etken, bitcoin cinsinden yuvarlak tutarların seyrekleşmesiydi; 2024–25'teki son değişime ise her iki pay da katkıda bulundu.
- **F17** (critical, segment 87): “bitcoin yuvarlaması %5,6'ya ulaşır” does not clearly say what the 5.6% measures. It is the share of outputs with round amounts under the finer criterion, not a degree of rounding.  
  Proposed fix: 1.000 sats'ın tam katları da sayıldığında, bitcoin cinsinden yuvarlak olan çıktıların payı 2025'te %5,6'ydı; bu pay 2015–19'da yaklaşık %21'di.
- **F18** (critical, segment 89): In “1, 2, 2,5 ya da 5 × 10ⁿ dolar”, the multiplication can be read as applying only to 5. Also, “orada şansla beklenen sayı” does not clearly identify what is subtracted from the count.  
  Proposed fix: Günün kapanış fiyatıyla değeri, (1; 2; 2,5 veya 5) × 10ⁿ dolar biçimindeki yuvarlak tutarlardan birine en fazla %1 uzaklıkta olan çıktılar dolar cinsinden yuvarlak sayılır. Bu sayıdan, aynı aralıklara rastlantıyla düşmesi beklenen çıktı sayısı çıkarılır.
- **F19** (major, segment 100): “Üzerine kuran çalışma” leaves the direction of the research relationship unclear. In the bracketed title, “hangi para birimlerine yuvarlanır” suggests an operation that rounds amounts into another currency.  
  Proposed fix: <b>Bu çalışmayı temel alan araştırma:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to?</a> [Bitcoin tutarları hangi para birimlerinde yuvarlak görünüyor?].
- **F20** (critical, segment 113): “1, 2, 2,5 veya 5 × 10ⁿ USD” can attach the power-of-ten multiplier to 5 alone, changing the numerical definition of a round dollar amount.  
  Proposed fix: Dolar cinsinden yuvarlaklık, günlük kapanış fiyatıyla değeri (1; 2; 2,5 veya 5) × 10ⁿ USD biçimindeki bir tutarın çevresindeki ±%1'lik aralıkta olmak demektir; sayımdan, %3–5 uzaklıktaki bantlara dayanarak rastlantıyla beklenen sayı çıkarılır.
- **F21** (major, segment 115): “Tahminler ... sabitlendi ve Bitcoin üzerinde zaman damgası vuruldu” leaves the timestamp without a grammatical recipient. The disclosure is that the predictions themselves were timestamped before the second scan's outputs were opened.  
  Proposed fix: Tahminler, ikinci taramanın çıktıları açılmadan önce sabitlendi ve bu tahminlere Bitcoin üzerinde zaman damgası vuruldu;
- **F22** (critical, segment 126): “1.000 sats'a kadar inildiğinde” can be read as lowering an inclusion cutoff to 1,000 sats, rather than counting amounts that are exact multiples of 1,000 sats.  
  Proposed fix: 1.000 sats'ın tam katları da sayıldığında, aynı çıktıların %5,6'sı bitcoin cinsinden yuvarlaktı; bu daha küçük adım kullanıldığında bitcoin cinsinden yuvarlak olanların payı hâlâ daha yüksekti.
- **F23** (critical, segment 130): “kalıcı üstünlüğü ... kazanır” can be read as asserting that the lead is permanent. In context, 2025 is the first year from which the lead persists through the years studied, not a claim about future years.  
  Proposed fix: Hem tüm günler birlikte hem de yalnızca sakin günler alındığında, doların incelenen sonraki her yılda önde kaldığı ilk yıl 2025'tir. Sakin günlerde dolar 2020–22'de de öndeydi; 2023–24'te ise hangisinin önde olduğu belirlenemedi.
- **F24** (major, segment 136): “hiçbir şey onları ayırmaz” is an unrestricted claim that nothing distinguishes change outputs. Here the point is that the data used for the count do not distinguish them.  
  Proposed fix: Para üstü çıktıları da sayıma dahildir; kullanılan veriler bunları diğer çıktılardan ayırmaya elvermez.
- **F25** (critical, segment 144): “1, 2, 2,5 ya da 5 × 10ⁿ dolar düzeylerinin her birinin” suggests that 1, 2 and 2.5 are fixed dollar levels and that only 5 is multiplied by a power of ten.  
  Proposed fix: 0,50 $'dan başlayarak, (1; 2; 2,5 veya 5) × 10ⁿ dolar biçimindeki tutarlardan birinin çevresindeki, logaritmik ölçekte simetrik ±%1'lik bant içinde.
- **F26** (critical, segment 157): “yaklaşık 0,1 puan” omits the unit of an absolute change in a percentage share. The change is about 0.1 percentage points, not 0.1 percent of the share.  
  Proposed fix: Tam oranı kullanmak her yılın dolar payını yaklaşık 0,1 yüzde puan düşürür (2025: %3,94'ten %3,82'ye) ve hiçbir testi ya da sıralamayı değiştirmez.
- **F27** (major, segment 166): “Doğrulama protokolü ve değişikliği ... zaman damgası vuruldu” does not grammatically identify the two documents as the recipients of the timestamps.  
  Proposed fix: Doğrulama protokolüne ve protokol değişikliğine, ikinci taramanın çıktıları açılmadan önce, sırasıyla 979.441 (9 Aralık 2026, 15:59 UTC) ve 979.463 (19:38 UTC) numaralı Bitcoin bloklarında zaman damgası vuruldu.
- **F28** (critical, segment 192): “fark yaklaşık %3 içinde” can be read as selecting days with a range near 3%, rather than including smaller ranges up to about 3%.  
  Proposed fix: Öne geçiş yılı sakin günlerde değişmiyor (günün en yüksek ve en düşük fiyatları arasındaki fark yaklaşık %3'ü aşmıyor)
- **F29** (major, segment 193): “tüm günlerde, sakin günlerde ve çok sakin günlerde” can be read as a day-by-day result. C1 assigns the same year to three analyses that pool different sets of days.  
  Proposed fix: Sınıf C1: tüm günler birlikte, yalnızca sakin günler ve yalnızca çok sakin günler ayrı ayrı değerlendirildiğinde sonuç 2025
- **F30** (critical, segment 194): “10.000 sats düşüşü” can mean a drop of 10,000 sats. The percentages refer to a decline in the share of outputs whose amounts were exact multiples of 10,000 sats.  
  Proposed fix: Tutarı 10.000 sats'ın tam katı olan çıktıların payındaki düşüş (2015–19'da %16,24'e karşı 2022–26'da %2,99) dondurulmuş bir testin konusu değildi ve yalnızca betimleyicidir.
- **F31** (critical, segment 196): “yaklaşık 28 puan” does not identify the unit of the lead. The comparison is between percentage shares, so the lead is in percentage points.  
  Proposed fix: 2014'te bitcoin cinsinden yuvarlak olanların payı yaklaşık 28 yüzde puan önde olduğundan bu eksik tarihler öne geçiş yılını etkileyemez
- **F32** (critical, segment 201): “dolar eksi bitcoin (puan)” does not identify the quantities being subtracted or their unit. The interval is for the difference between the two shares, in percentage points.  
  Proposed fix: Dolar ve bitcoin cinsinden yuvarlak çıktı paylarının farkı (dolar eksi bitcoin): %95 aralık, yüzde puan
- **F33** (critical, segment 244): “karar vermek için çok az gün vardır” says there are few days but does not clearly say that there are too few to judge the 2021 result. “tam sakin ve çok sakin tabloları” also makes “tam” look like another category of days rather than describing the tables as complete.  
  Proposed fix: Use “Çok sakin günlerde (günlük fiyat aralığı en fazla %2) öne geçiş yılı yine 2025'tir; bu grupta 2021 için karar vermeye yetecek kadar gün yoktur ve 2023'te dolar öndedir.” For the last sentence, use “Sakin ve çok sakin günlere ilişkin tabloların tamamı, dört fiyat aralığının tümünü kapsayacak biçimde çalışmayla birlikte yayımlanır.”
- **F34** (major, segment 245): “kesişmenin düşebileceği” is a literal rendering of “in which the crossover could fall” and obscures the scope of the limitation. The sentence concerns which calendar years could qualify as the crossover year.  
  Proposed fix: Bu durum, öne geçiş yılı olabilecek 2014 ve sonrasındaki yılların hiçbirini etkilemez.
- **F35** (critical, segment 266): “tüm yıllar boyunca %60,1” can mean that the share was 60.1% throughout the period. The cited study gives 60.1% across all years combined, alongside different shares for individual periods.  
  Proposed fix: Satoshi basamağına kadar yazılan tutarların payı 2012'de yaklaşık %40'tan son yıllarda %70'in üzerine çıktı (tüm yıllar birlikte alındığında %60,1).
- **F36** (critical, segment 269): “2025 ve şimdiye kadar 2026'da” obscures that the finding covers 2025 and only the portion of 2026 observed so far. The phrase “net yuvarlak-dolar payı” also makes the measured share harder to identify.  
  Proposed fix: Basit işlemlerdeki küçük çıktılar arasında, dolar cinsinden yuvarlak olanların rastlantı için düzeltilmiş payı, 2025'te ve 2026'nın incelenen bölümünde, hem tüm günler birlikte hem de yalnızca sakin günler alındığında, tutarı 10.000 sats'ın tam katı olanların payından yüksekti; ancak 1.000 sats'ın tam katı olanların payından yüksek değildi.
- **F37** (major, segment 270): “yalnızca dolara karşı bitcoin'i sınıyoruz” sounds like a test of Bitcoin against the dollar, rather than a limitation on the two currencies whose rounding patterns were compared.  
  Proposed fix: Tutarları kimin belirlediğini saptamıyoruz, satıcı fiyatlarına veya faturalara ilişkin verimiz yok ve yuvarlak tutarları yalnızca dolar ile bitcoin arasında karşılaştırıyoruz.
- **F38** (major, segment 271): “bu çalışmanın nasıl atıf yapılacağı” does not grammatically identify the study as the work to be cited.  
  Proposed fix: “bu çalışmaya nasıl atıf yapılacağı”
- **F39** (major, segment 275): “incelemeler klasöründe” translates the folder name “reviews”, making the audit record harder to locate by its published name.  
  Proposed fix: Her inceleme bulgusu ve ona verdiğimiz yanıt «reviews» klasöründedir.
- **F40** (major, segment 278): “Doğrulama protokolü ve değişikliği ... zaman damgası vuruldu” does not grammatically say what received the timestamps. This is a standalone audit-trail entry.  
  Proposed fix: Doğrulama protokolüne ve protokol değişikliğine Bitcoin üzerinde zaman damgası vuruldu

## Could not verify

- Segment 130's English says “first lead in 2025” but also says dollars led on calm days in 2020–22. The proposed wording follows the definition in segments 65 and 244: the first lead that continued through every later year studied.
- The rendered charts and linked research materials were not supplied. The review covers the provided text and markup, not chart rendering, linked files, or the underlying results.
