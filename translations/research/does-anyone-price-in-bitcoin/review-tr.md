# Translation review: /tr/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9e9ee24146724f8853e4ebaf650132a3355b186d6ddd3fbb13ac8bfb91c1470e`; 39901 tokens in, 15208 out; about $0.12.

## Verdict

Only after the fixes below. Several passages change the definition of a measured share, the strength of a finding, or a limitation. The most consequential errors concern the exact-multiple tests, the checks under which the decline persists, the unresolved effect of the fixed step, and the meaning of a statistical tie.

## Findings

- **F1** (major, segment 3): “Son gözden geçirme” dates the last review, not the last revision.  
  Proposed fix: Son değişiklik: 17 Aralık 2026
- **F2** (major, segment 5): “İşlemlerinin ödediği her tutar” suggests payments, although the record also includes change and transfers between one's own wallets.  
  Proposed fix: Bitcoin'in herkese açık kaydı, işlemlerden çıkan her tutarı saklar: ödemeleri, para üstünü ve bir kişinin kendi cüzdanları arasındaki aktarımları.
- **F3** (critical, segment 11): “1.000 sats'a … yuvarlak” can be read as rounded to 1,000 sats, rather than already an exact multiple of 1,000 sats. “Yılda” also makes the dollar range sound like an annualized rate rather than a range of yearly shares.  
  Proposed fix: Basit işlemlerde kaydedilen küçük tutarlar (100 $ altı) arasında, 1.000 sats'ın (bir sat, bir bitcoin'in yüz milyonda biridir) tam katı olanların payı 2015–19'da ortalama %21,5, 2022–26'da ise ortalama %6,7 oldu. Yıllık dolar payı %1,7 ile %5,1 arasında değişti; ortalaması 2015–19'dakinden biraz daha yüksekti.
- **F4** (critical, segment 12): “10.000 sats'a yuvarlaktı” does not clearly identify exact multiples, and “1.000 sats'a kadar sayıldığında” can be read as counting amounts up to 1,000 sats rather than using a finer step.  
  Proposed fix: <b>Küçük tutarların durumu, 2025:</b> %3,9'u dolar cinsinden yuvarlaktı, %2,0'ı ise 10.000 sats'ın tam katıydı. 1.000 sats'ın tam katları da sayıldığında %5,6'sı bitcoin cinsinden yuvarlaktı.
- **F5** (critical, segment 18): “1.000 sats'a yuvarlak olanlar” and “10.000 sats'a yuvarlak olanlar” obscure the exact-multiple criteria in the chart's accessible description.  
  Proposed fix: 1.000 sats'ın tam katı olan çıktıların payı 2014'te %37'den 2026'da %2,5'e düşüyor. 10.000 sats'ın tam katı olanların payı %31'den %0,9'a düşüyor.
- **F6** (major, segment 19): “Düz turuncu çizgi” describes a straight line, not an unbroken one. In “Bitcoin'e yazılmış, görüntü gibi veri taşıyan küçük coin'ler,” what is written into Bitcoin appears to be the coins rather than the data.  
  Proposed fix: “Düz turuncu çizgi” yerine “Kesintisiz turuncu çizgi”; parantez içindeki tanım yerine “(Bitcoin'e yazılan görüntü gibi verileri taşıyan küçük coin'ler)”.
- **F7** (critical, segment 24): In “Toplu biçimli işlemlerdeki çıktılar (on ya da daha fazla çıktı),” the threshold appears to qualify the reported outputs, not the transaction shape.  
  Proposed fix: On ya da daha fazla çıktısı olan toplu biçimli işlemlerin çıktıları, "Yöntemler ve tüm sonuçlar" bölümünde ayrıca bildirilir.
- **F8** (major, segment 25): “Küçükler dolara yaslanıyor” can suggest reliance on the dollar rather than a measured tendency toward round dollar amounts.  
  Proposed fix: Büyük çıktılar bitcoin cinsinden daha sık yuvarlak; küçük çıktılarda ise dolar cinsinden yuvarlaklık öne çıkıyor
- **F9** (critical, segment 27): “Düz turuncu” does not identify the solid-fill bar, and “10.000 sats'a yuvarlak” obscures the exact-multiple criterion.  
  Proposed fix: Düz renkli turuncu çubuk 10.000 sats'ın tam katı olan çıktıları, daha açık renkli çubuk ise 1.000 sats'ın tam katlarını da gösterir.
- **F10** (critical, segment 31): “1'den az arttı” leaves the unit unstated, and “dolar 2,3 puan arttı, bitcoin 0,7 puan düştü” names the currencies rather than the measured shares.  
  Proposed fix: 2015–19 ile 2022–26 arasında, 10.000 sats'ın tam katı olan çıktıların payı yaklaşık 13 yüzde puan düştü; dolar cinsinden yuvarlak çıktıların payı ise 1 yüzde puandan az arttı. 2024'ten 2025'e son adım iki taraftan da geldi: dolar payı 2,3 yüzde puan arttı, bitcoin payı 0,7 yüzde puan düştü.
- **F11** (critical, segment 33): “Seyrekleştiğini” says the amounts became less common, not that they became rare. “Ölçütünden daha fazla” compares amounts with a measure rather than with the amounts counted by it.  
  Proposed fix: Kanıtlar, küçük zincir üstü çıktılar arasında bitcoin cinsinden yuvarlak tutarların artık seyrek olduğunu ve dolar cinsinden yuvarlak tutarların artık ana bitcoin ölçütüne göre yuvarlak sayılan tutarlardan daha fazla olduğunu düşündürüyor.
- **F12** (critical, segment 37): “Ayırabilir” weakens the claim from what the two checks would distinguish if performed to what they might distinguish.  
  Proposed fix: İki kontrol birlikte uygulandığında bu iki mekanizma birbirinden ayırt edilir.
- **F13** (major, segment 38): “Yalnızca farklı tespit değil, farklı etkinlik de taşıyor” obscures the distinction between detection and the underlying activity.  
  Proposed fix: Yani sakin ve oynak günlerde yalnızca tutarları tespit etme koşulları değil, gerçekleşen etkinlik de farklıdır.
- **F14** (major, segment 53): “Her grup … en sakin günden en oynak güne kadar bir gün kümesidir” says each group spans the full range. The groups, not the days within each group, are ordered from calmest to most volatile.  
  Proposed fix: Her grup 2025'teki bir gün kümesini gösterir; gruplar en sakin günlerden en oynak günlere doğru sıralanır.
- **F15** (major, segment 53): “Yalnızca farklı tespit değil, farklı etkinlik de taşır” obscures the distinction between detection and the activity being measured.  
  Proposed fix: Turuncu çubuklar biraz büyür; yani sakin ve oynak günlerde yalnızca tutarları tespit etme koşulları değil, gerçekleşen etkinlik de farklıdır.
- **F16** (major, segment 58): “İçinde biriktirdiği … harcama yaptığı … fiyatlama yaptığı bir şey” obscures the three different roles: the currency people save in, spend, and use to state prices.  
  Proposed fix: Paranın aşamalarla olgunlaştığını savunur: insanlar önce o para biriminde birikim yapar, sonra o parayla harcama yapar ve ancak en sonunda fiyatları o para birimiyle ifade eder.
- **F17** (critical, segment 62): “Kapatan işlemler” suggests closure rather than settlement. “Bu da … azaltır” also makes the consequence sound unconditional rather than contingent on the proposed move off-chain.  
  Proposed fix: Lightning üzerinden ya da saklama hesapları içinde yapılan ödemeler zincirde tek tek görünmez; yalnızca bu ödemeler için fon sağlayan ya da ödemelerin mutabakatını sağlayan işlemler görünür. Tutarları sats cinsinden hesaplayan kişiler, ücretler yükseldikçe küçük ödemelerini oraya taşımış olabilir. Böyle bir geçiş, zincir üstünde bitcoin cinsinden yuvarlak tutarların payını düşürürdü.
- **F18** (major, segment 63): “Yuvarlak bir 50 $ … biri ya da … bir cüzdan olabilir” equates the amount with a person or wallet instead of giving possible origins for it.  
  Proposed fix: 50 $ gibi yuvarlak bir tutar, 50 $'lık bir fiyatı değil, birinin 50 $'lık bitcoin satın almasını ya da tutarın dolar cinsinden girildiği bir cüzdanın kullanılmasını yansıtıyor olabilir.
- **F19** (critical, segment 65): “Tüm günlerde dolar … önde” can be read as a lead on each individual day; the finding is based on pooling all days for each year.  
  Proposed fix: Tüm günler birlikte değerlendirildiğinde dolar, 2025'ten bu yana her yıl önde (2026 verileri yılın yalnızca bir bölümünü kapsıyor); 2021 ve 2022'de de öndeydi.
- **F20** (critical, segment 66): “Hem tüm günlerde hem sakin günlerde” can imply a day-by-day lead rather than a lead in both yearly comparisons.  
  Proposed fix: 2025'ten beri dolar, hem tüm günler birlikte değerlendirildiğinde hem de yalnızca sakin günler değerlendirildiğinde önde
- **F21** (critical, segment 70): “İkinci çubuk yalnızca sakin günleri sayar” makes days the counted units. The bar compares shares of outputs using only calm days.  
  Proposed fix: Her yılın ikinci çubuğu, yalnızca sakin günlerdeki çıktılara dayanan karşılaştırmayı gösterir.
- **F22** (critical, segment 73): “2022 düzeyinin üstündeki her çıktı” can refer to the value of individual outputs rather than the excess output count. “Üst sınır” also narrows the caveat: the check does not establish a bound, not merely an upper bound.  
  Proposed fix: Çıktı sayısında 2022 düzeyini aşan kısmın tamamının bitcoin cinsinden yuvarlak olmayan çıktılardan oluştuğu varsayılsa bile düşüş görülür: 2015–19'da %21,5'e karşılık 2022–26'da %8,7. Bu, tek bir varsayım altında yapılan bir kontroldür; gerçek token etkisine sınır koymaz ("Yöntemler ve tüm sonuçlar" bölümüne bakın).
- **F23** (major, segment 74): “Önceki taramanın sahip olmadığı bölmeler” does not clearly refer to ways of grouping the data.  
  Proposed fix: İlk taramada bulunmayan veri gruplamalarını kullanarak önceden belirlenmiş tahminleri sınar.
- **F24** (critical, segment 77): “Çıkarmaya … başlatmaya dayanıyor” says the decline depends on those choices, rather than surviving them. “Açıktır” says the contribution of the measure is clear, reversing the English statement that it remains open.  
  Proposed fix: 2015'teki spam ayları çıkarıldığında veya karşılaştırma 2016'da başlatıldığında da düşüş görülür. Büyük çıktılar dolar cinsinden olduğundan çok daha sık bitcoin cinsinden yuvarlaktır; ancak bunun ne kadarının ölçütün kendisinden kaynaklandığı henüz bilinmiyor.
- **F25** (critical, segment 83): “Dükkânın ne istediği” does not clearly refer to the price a shop charges. “Bir yatırım olarak değeri” narrows the disclaimer to investment value; the English says the study says nothing about bitcoin as an investment.  
  Proposed fix: Bu, herhangi bir dükkânın hangi fiyatı uyguladığını göstermez ve bir yatırım olarak bitcoin hakkında hiçbir şey söylemez.
- **F26** (critical, segment 86): “Küçük basit çıktılar” attaches the class to outputs, not transactions. “1.000 sats tutarları” can be read as amounts equal to 1,000 sats rather than all exact multiples of that step.  
  Proposed fix: 2025'te basit işlemlerdeki küçük çıktıların %2,0'ı 10.000 sats'ın tam katıydı; %3,9'u ise dolar cinsinden yuvarlaktı. 1.000 sats'ın tam katları da sayıldığında bitcoin cinsinden yuvarlak olanların payı %5,6'ya ulaşır; bu oran 2015–19'da yaklaşık %21 idi.
- **F27** (major, segment 94): “Büyük basit çıktılar” reads as a class of outputs, whereas the restriction is to large outputs in simple transactions.  
  Proposed fix: Basit işlemlerdeki büyük çıktıların yaklaşık %11'i, 0,25 ya da 1,5 BTC gibi, 10.000 sats'ın tam katlarıdır; dolar cinsinden yuvarlak olanların payı ise %0,4'tür.
- **F28** (critical, segment 96): “Önceden belirlenmiş tek bir kod çalıştırması” says the run was set in advance, not that the code itself was fixed in advance and run once.  
  Proposed fix: Yayımlanan sayılar, önceden sabitlenen kodun 9 Aralık 2026'ya kadar olan verilerle bir kez çalıştırılmasıyla elde edilmiştir.
- **F29** (critical, segment 111): “İkisi de önceden kaydedilmişti” describes prior recording but does not preserve the disclosure that both checks were pre-registered.  
  Proposed fix: (her iki kontrol de ön kayıt kapsamındaydı)
- **F30** (critical, segment 119): “Daha ince bitcoin testi geçerli değilse” says the test is invalid. It was the prediction at the finer level that did not hold.  
  Proposed fix: Protokolün sonuç tablosu, ana kesişme ve düşüşe ilişkin tahminler tuttuğunda, ancak daha ince bitcoin ölçütüne ilişkin tahmin tutmadığında bu etiketi verir.
- **F31** (critical, segment 120): “2023–24 ise eşitti” asserts equality, but the study defines a tie as an interval that includes zero, not equal shares.  
  Proposed fix: Sakin günlerde, basit işlemlerde dolar 2020–22'de de öndeydi; 2023–24'te ise hangisinin önde olduğu belirlenemedi.
- **F32** (critical, segment 122): “Nitelendirdiğinde” does not convey qualifying the scope of a finding, and “çürüttüğünde” requires disproof rather than conflicting evidence. This changes the conditions for updating a finding's status.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bir bulguyu yeniden ortaya koyduğunda, kapsamını sınırladığında ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F33** (critical, segment 123): “%2,0'ı 10.000 sats'a yuvarlaktı” can be read as rounding to the amount 10,000 sats, rather than counting exact multiples.  
  Proposed fix: %2,0'ı 10.000 sats'ın tam katıydı.
- **F34** (critical, segment 125): “1.000 sats'a yuvarlak küçük basit çıktılar” obscures both the exact-multiple criterion and the restriction to simple transactions.  
  Proposed fix: Basit işlemlerdeki küçük çıktılar arasında 1.000 sats'ın tam katı olanların payı 2015–19'da ortalama %21,5, 2022–26'da ortalama %6,7 oldu.
- **F35** (critical, segment 127): “%10,9'u 10.000 sats'a yuvarlaktı” does not clearly say the share consists of exact multiples.  
  Proposed fix: %10,9'u 10.000 sats'ın tam katıydı.
- **F36** (critical, segment 128): “İlk kez 2025'te” reads as the first lead ever, conflicting with the earlier lead stated in the same sentence. The English is ambiguous in isolation; the dating rule elsewhere points to the first year of a lasting lead. “Eşitti” also incorrectly asserts equal shares.  
  Proposed fix: Doların kesintisiz üstünlüğü, hem tüm günler birlikte değerlendirildiğinde hem de yalnızca sakin günler değerlendirildiğinde 2025'te başlar. Sakin günlerde dolar 2020–22'de de öndeydi; 2023–24'te ise hangisinin önde olduğu belirlenemedi.
- **F37** (critical, segment 129): “Tahminler tuttu, daha dar” leaves “daha dar” unattached, so the initial claim can be read as saying the predictions held without qualification.  
  Proposed fix: Araştırma sonucu: tahminler daha dar bir biçimde tuttu
- **F38** (major, segment 142): “Doların (logaritmik simetrik) ±%1'i içinde” does not clearly attach log symmetry to the measurement band.  
  Proposed fix: 0,50 $'dan başlayarak, 1, 2, 2,5 ya da 5 × 10ⁿ dolar tutarlarından birinin çevresindeki, logaritmik ölçekte simetrik ±%1'lik bant içinde.
- **F39** (major, segment 151): “X $ al” reads as buying or receiving dollars, not buying X dollars' worth of bitcoin. “Zincirden uzaklaştırmış” can also suggest that users stopped using Bitcoin rather than moved activity off-chain.  
  Proposed fix: Ücret baskısı ve Lightning, tutarları sats cinsinden hesaplayan kullanıcıları zincir dışına yöneltmiş olabilir. Tutarın itibari para cinsinden girildiği cüzdanlar ve "X $'lık bitcoin al" türü çekimler, bir fiyatı yansıtmayan ancak dolar cinsinden yuvarlak olan çıktılar oluşturur.
- **F40** (critical, segment 152): “1.000 sats tutarlarının … üstünlüğü” makes the lead sound like a result for outputs of exactly 1,000 sats. The adjustment is subtracted from the measured shares at the two levels, not from output amounts.  
  Proposed fix: Protokolün sats için tekdüze rastlantı düzeltmesi (10.000 sats düzeyindeki paydan %0,01, 1.000 sats düzeyindeki paydan %0,1 çıkarılması) hiçbir sonucu tersine çevirmez, ancak 2026'da 1.000 sats ölçütüne göre hesaplanan bitcoin payının dolar payı üzerindeki farkını 0,03 yüzde puana indirir.
- **F41** (critical, segment 156): “Sayımları kesin kılar” suggests certainty or exactness rather than precision. “Aralıkları günleri yeniden örnekler” also obscures how the intervals are calculated.  
  Proposed fix: Milyonlarca çıktı, sayımların hassas olmasını sağlar; ancak çıktılar, kişilere ya da ödemelere ilişkin bağımsız gözlemler değildir. Tekrarlanan otomatik etkinlik, çıktı ağırlıklı bir seriye egemen olabilir ve birbirini izleyen günler ilişkilidir. Sakin günlere ilişkin aralıklar, günler yeniden örneklenerek hesaplanır. Bu aralıklar fiyat kaynağından, zamanlamadan ya da belirtimden kaynaklanan hataları kapsamaz. Sonuçlar uygun zincir üstü çıktılar için ve yalnızca dolar ile bitcoin karşılaştırması için geçerlidir. Diğer para birimleri sınanmadı.
- **F42** (critical, segment 163): “Bakmadan önce neyi sınadık” places the testing itself before looking. The section distinguishes setting the tests before opening the second scan's results from running the tests afterwards.  
  Proposed fix: Sonuçlara bakmadan önce belirlediğimiz testler
- **F43** (critical, segment 164): “9 Aralık'ta karar günlüğümüze ve çalıştırma günlüğüne kaydedildi” dates both log entries to December 9. The English attaches that date only to the entry in the decision log.  
  Proposed fix: Bu bilgi, 9 Aralık'ta karar günlüğümüze kaydedildi; çalıştırma günlüğünde de yer alır.
- **F44** (critical, segment 172): “Küçük basit çıktılar” misplaces the transaction class, and “10.000 sats bitcoin'in önünde” obscures what the dollar share is compared with in T2.  
  Proposed fix: Basit işlemlerdeki küçük çıktılar: 2025 ve 2026'da dolar cinsinden yuvarlak olanların payı, 10.000 sats'ın tam katı olanların payından yüksek
- **F45** (major, segment 178): “Toplu biçimli ile basit karşılaştırması” does not clearly say that the two groups consist of small outputs in two different transaction shapes.  
  Proposed fix: Küçük çıktılar: toplu biçimli işlemlerdekiler ile basit işlemlerdekilerin karşılaştırması (sonuç bildirilir, geçti/kaldı değerlendirmesi yapılmaz)
- **F46** (critical, segment 184): “2016'dan itibaren de geçerli” can mean that the result held continuously from 2016, not that T5 was repeated with the comparison starting in 2016.  
  Proposed fix: T5, 2015'teki kumar ve spam ayları çıkarıldığında da, karşılaştırma 2016'da başlatıldığında da geçerliliğini korur.
- **F47** (major, segment 187): “Büyük basit çıktılar” presents simplicity as a property of the output rather than the transaction.  
  Proposed fix: Basit işlemlerdeki büyük çıktılar: bitcoin cinsinden yuvarlak olanların payı, dolar cinsinden yuvarlak olanların payından yüksek
- **F48** (critical, segment 190): “Günlük aralık yaklaşık %3 içinde” leaves the price criterion unclear. The percentage describes the difference between the day's high and low.  
  Proposed fix: Kesişme yılı sakin günlerde değişmez (günün en yüksek ve en düşük fiyatı arasındaki fark yaklaşık %3'ü aşmadığında)
- **F49** (critical, segment 192): “10.000 sats ve üzerinde sayıldığında” sounds like a minimum output amount, not the level used to define bitcoin rounding.  
  Proposed fix: Dolar üstünlüğü yalnızca bitcoin cinsinden yuvarlaklığı belirlemek için 10.000 sats veya daha yüksek bir yuvarlaklık düzeyi kullanıldığında geçerlidir.
- **F50** (critical, segment 194): The label “Eşit” states the very conclusion that its definition rules out. The composition criterion also says years, rather than the ratios calculated for those years, fall outside 0.8–1.25.  
  Proposed fix: "Üstünlük belirlenemedi", farkın günlere göre yapılan bootstrap ile hesaplanan %95 aralığının sıfırı içermesi demektir (10.000 çekim, sabit rastgelelik tohumu); payların eşit olduğu anlamına gelmez. Son sütun, sakin günlerdeki bitcoin payının tüm günler birlikte değerlendirildiğinde elde edilen bitcoin payına oranını gösterir. Yılların üçte birinden fazlasında bu oran 0,8–1,25 aralığının dışında kalsaydı, değişiklikte belirtilen bileşim uyarısı devreye girerdi. Oran hiçbir yılda bu aralığın dışında kalmadı.
- **F51** (critical, segment 198): “10.000 sats'a yuvarlak” does not clearly identify the table entries as shares of exact multiples.  
  Proposed fix: 10.000 sats'ın tam katı
- **F52** (critical, segment 231): “Eşit” reports equal shares, although this label means the interval includes zero and no lead is established.  
  Proposed fix: Üstünlük belirlenemedi
- **F53** (critical, segment 234): “Eşit” reports equal shares rather than an undetermined lead.  
  Proposed fix: Üstünlük belirlenemedi
- **F54** (critical, segment 242): “Doların sonraki her yılda önde olduğu yıl” does not explicitly include 2025 in the lead. “Eşit çıkan” incorrectly asserts equality, and “çarpıtma” can suggest deliberate manipulation rather than possible distortion of the measurement.  
  Proposed fix: Dondurulmuş kurala göre doların kesintisiz üstünlüğü sakin günlerde de, tüm günler birlikte değerlendirildiğinde de 2025'te başlar (değişiklikteki C1 sınıfı). … Hangisinin önde olduğunun belirlenemediği iki yıl, 2023–24, ölçümün bozulmuş olabileceğinden kuşkulandığımız yıllardır.
- **F55** (major, segment 243): “Kaydedildi ve günlüğe işlendi” gives two versions of logging and loses the separate commitment before the run. “En eski günleri … seyrektir” makes the days themselves sound sparse rather than the trading activity.  
  Proposed fix: Bu seçim çalıştırmadan önce sabitlendi ve günlüğe işlendi, ancak dondurulmuş metinde yer almaz. … <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> verilerinin başladığı Ekim 2013'te işlem sayıları düşüktür ve tek işlem gerçekleşen günler sakin sayılır. Bu durum, 2014'ten itibaren kesişme yılı olabilecek hiçbir yılı etkilemez.
- **F56** (critical, segment 245): “1.000 sats'a yuvarlak” can be read as rounding outputs to 1,000 sats, rather than counting outputs already equal to exact multiples.  
  Proposed fix: Her satır, 1.000 sats'ın tam katı olan küçük çıktıların erken dönemdeki payını 2022–26'daki aynı payla karşılaştırır.
- **F57** (major, segment 252): “Sel saldırısı” reads as an attack involving physical flooding rather than a flood of transactions.  
  Proposed fix: Temmuz–Eylül 2015 erken dönemden çıkarıldı (2015'teki işlem trafiğiyle ağı doldurma saldırısı).
- **F58** (critical, segment 256): “Küçük basit çıktılar” mislocates the transaction restriction, and “her çıktının bitcoin yuvarlaması taşımadığı” does not clearly describe how the excess outputs are treated in the count.  
  Proposed fix: 2022–26'da basit işlemlerdeki küçük çıktıların sayısı 2022 düzeyiyle sınırlandırılır (yılda 60,0 milyon; 2026 için kapsanan 343 güne orantılı olarak ayarlanır). Sayıca bu sınırı aşan çıktıların hiçbirinin bitcoin cinsinden yuvarlak olmadığı varsayılır.
- **F59** (major, segment 261): “Teknik-artefakt incelemesi” obscures the object of the review, and “protokole, koda ve çıktılara karşı inceledi” makes these sound like targets rather than the materials used to check the draft.  
  Proposed fix: Teknik araştırma dosyalarının incelenmesi sırasında çıktılar satır satır gözden geçirildi. Ardından ayrı bir yapay zekâ kırmızı takımı (red team), taslak sayfayı protokol, kod ve çıktılarla karşılaştırarak inceledi.
- **F60** (major, segment 264): “Temmuz 2015 sel saldırısı” refers to a physical flood rather than the transaction flood cited by the study.  
  Proposed fix: Temmuz 2015'teki işlem trafiğiyle ağı doldurma saldırısı
- **F61** (major, segment 265): “Bir çalışma olan Schnoering ve ortak yazarları” identifies the authors themselves as a study.  
  Proposed fix: Adres kümeleme yöntemlerini ele alan çalışmalarında <a href="https://arxiv.org/abs/2403.00523">Schnoering ve ortak yazarları</a> (2024, arXiv 2403.00523), "kullanıcıların sıklıkla dolar cinsinden düşündüğü" varsayımından yola çıkar.
- **F62** (major, segment 267): “BitMEX'in bitcoin tarafından zaten gördüğü” obscures who observed the decline and what their analysis covered.  
  Proposed fix: Uzun vadeli değişimin büyük bölümü, bitcoin cinsinden yuvarlak tutarların seyrekleşmesinden kaynaklanır. <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> bu düşüşü daha önce bitcoin tarafını inceleyerek gözlemlemişti.
- **F63** (major, segment 269): “Nasıl alıntılanacağı” suggests how to quote the study rather than how to cite it.  
  Proposed fix: bu çalışmaya nasıl atıf yapılacağı
- **F64** (major, segment 273): “Bir AI kırmızı takımı … yanıtlandı” says a team was answered rather than its review. The team label also drops the glossary's “(red team)” identifier.  
  Proposed fix: Yapay zekâ kırmızı takımının (red team) incelemesine ve iki tur harici yapay zekâ incelemesine yanıt verildi. Bunlar yapay zekâ incelemeleridir, hakem değerlendirmesi değildir. Her bulgu ve yanıtımız incelemeler klasöründe yer alır.
- **F65** (major, segment 284): “Teknik-artefakt incelemesi” does not clearly name the review of the study's technical materials.  
  Proposed fix: Teknik araştırma dosyalarının incelenmesi
- **F66** (major, segment 286): “AI kırmızı takımı” omits the identifying “(red team)” from the fixed Turkish label.  
  Proposed fix: Yapay zekâ kırmızı takımı (red team)
- **F67** (critical, segment 297): “Yeniden lisanslanması bize ait değildir” sounds like a disclaimer of responsibility. The English states that the authors do not have the right to relicense the two series.  
  Proposed fix: Bu iki fiyat serisini yeniden lisanslama hakkımız yoktur:
- **F68** (major, segment 298): “Değişiklik kontrolü” could mean a check on changes generally rather than a check specified in the protocol amendment. “Etiketli bir keşfe dayalı hesap” does not clearly say that the calculation is labelled exploratory.  
  Proposed fix: Bu sayfadaki her sayı, dondurulmuş bir teste, protokol değişikliğinde belirtilen bir kontrole ya da keşif amaçlı olduğu açıkça belirtilen bir hesaplamaya dayanır.
- **F69** (major, segment 300): “Artefakt incelemesi” obscures which review is linked, and “AI kırmızı takımı” names the team rather than its review in a list of review documents.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">teknik araştırma dosyalarına ilişkin inceleme, yapay zekâ kırmızı takımının (red team) incelemesi (25 bulgu) ve her iki harici yapay zekâ incelemesi</a>
- **F70** (major, segment 301): “Nasıl alıntılanır” is a heading about quoting, not citing, the study.  
  Proposed fix: <b>Çalışmaya nasıl atıf yapılır?</b>
- **F71** (critical, segment 334): “Hakem denetimi” suggests an actual referee audit. The English refers back to the audit conducted by the authors' own AI agents in the style of a referee review.  
  Proposed fix: güvenilirlik denetiminin H3, M2 ve M4 maddeleri ile hakem incelemesi biçimindeki yapay zekâ denetiminin R1 ve R7 maddeleri
- **F72** (major, segment 338): “Onunla yapılan karşılaştırma bırakıldı” can be read as leaving the comparison in place. The English says the comparison was removed. In the stated literature rule, “alıntıla” also substitutes quoting for citing.  
  Proposed fix: Bu makale kaynaklardan çıkarıldı ve onunla yapılan karşılaştırma metinden kaldırıldı. … yalnızca tamamı okunmuş ve değerlendirilmiş çalışmalara atıf yap
- **F73** (major, segment 354): “Okunan her kaynak da artık … söylüyor” attributes the comparison to the cited works themselves rather than to this study's discussion of them.  
  Proposed fix: Okunan her kaynağa ilişkin açıklama artık bu çalışmanın sonucunun o kaynakla nasıl ilişkili olduğunu da belirtiyor (araştırma dizininde gösterilen yayın kontrolü 29).

## Could not verify

- The linked pages, charts, downloadable materials, and archives were not supplied, so rendered labels, link destinations, official titles of linked pages, and literal folder names could not be verified.
- The wording of segment 128 does not establish on its own whether “first lead” means the first lead ever or the start of the lasting lead. The proposed fix follows the dating rule stated elsewhere in the supplied text.
