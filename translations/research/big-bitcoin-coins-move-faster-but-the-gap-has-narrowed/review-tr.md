# Translation review: /tr/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6bc910cae5e6dd32c3f4ae18dec4a06652a6eb4eed39e1bc39690960f13fb4a5`; 37157 tokens in, 20159 out; about $0.14.

## Verdict

Only after the fixes below. Several passages change how readers would understand the findings or their limits: they blur period-wide results with year-by-year results, fitted ratios with fabricated figures, and held-out data with a single withheld value. The Turkish also needs to distinguish changes in turnover from changes in coin size and preserve the precise scope of the 2026 check.

## Findings

- **F1** (major, segment 2): The standalone description drops “bitcoin” from “Koin boyutu,” and “çok daha hızlı devir yaptı” does not clearly express higher turnover.  
  Proposed fix: Bir bitcoin koininin boyutu, ne sıklıkla hareket edeceğini öngörür mü? 2014–2025 döneminde büyük koinlerin devir hızı çok daha yüksekti, ancak fark 2023–25'te yaklaşık 54 kattan 6,5 kata düştü.
- **F2** (critical, segment 3): “Son gözden geçirme” makes December 17 the date of a review, not the date the study was last revised.  
  Proposed fix: Son değişiklik: 17 Aralık 2026
- **F3** (major, segment 5): “Küçük bozuk paralar” can be read as physical cash rather than the small bitcoin pieces in the comparison.  
  Proposed fix: Çok büyük koinlerin yerinde durduğunu, küçük koinlerin ise dolaştığını düşünebilirsiniz. Blokzincirde bunun tam tersi görüldü ve aradaki fark büyüktü.
- **F4** (major, segment 18): “Oluşturulan ve harcanan her koini toplayarak” can mean adding spent coins to created coins to get the balance. The English describes tallying both sides of the stock calculation.  
  Proposed fix: Dolayısıyla ilk bloktan başlayarak oluşturulan ve harcanan koinleri ayrı ayrı toplayıp aradaki farkı alarak, her bantta her gün ne kadar bitcoin tutulduğunu biliriz.
- **F5** (critical, segment 19): “Çoğu hiç hareket etmez” says most coins never move. The English says many, not a majority.  
  Proposed fix: Birçok koin ise hiç hareket etmez.
- **F6** (major, segment 20): In “Bu, veriler açılmadan önce yazdığımız tahminimizdi,” the nearest antecedent of “Bu” is the preceding rejection of the prediction. The prediction was that large coins would move less often, not that they would move more often.  
  Proposed fix: Nakit paradan yola çıkarak büyük koinlerin daha az hareket edeceğini tahmin etmiştik. Bu tahmini veriler açılmadan önce yazmıştık. Bu ölçüye göre tahmin tutmadı: koin büyüdükçe harcanma sıklığı arttı.
- **F7** (critical, segment 20): “Tüm dönem boyunca sekiz bant boyut sırasına dizildi” implies the bands followed size order throughout the period. The English reports the ordering for the period taken as a whole, not for every year.  
  Proposed fix: Dönemin tamamı birlikte değerlendirildiğinde, sekiz bandın devir hızı koin boyutuyla birlikte arttı; en büyük banttaki bitcoin, en küçük banttakinin yaklaşık 39 katı sıklıkta harcandı.
- **F8** (critical, segment 23): “Fark kapandı” reads as complete elimination. The English heading uses “closed” loosely; the results immediately below show that the gap narrowed but remained.  
  Proposed fix: Yıldan yıla: orta boyutların devir hızı düştü, fark daraldı
- **F9** (critical, segment 24): “2026'dan 8 Aralık'a kadar” treats 2026 as a starting point and leaves the year of December 8 unclear. The chart covers the part of 2026 through December 8. “Koyu hücreler daha hızlıdır” also fails to name what is faster.  
  Proposed fix: Elde tutulan miktara göre her koin boyutu için yıllık harcanma sıklığı: 2014–2025 ve 2026'nın 8 Aralık'a kadarki bölümü. Daha koyu hücreler daha yüksek devir hızını gösterir.
- **F10** (critical, segment 25): “2026'dan 8 Aralık'a kadar” obscures the partial-year window, and “100+ BTC … 12,7 ile 19,1 arasında” leaves the reported values without a clear referent. They are annual turnover rates for the band, not BTC amounts.  
  Proposed fix: Sekiz koin boyutu için yıllık devir hızı ısı haritası: 2014–2025 ve 2026'nın 8 Aralık'a kadarki bölümü (2026 değerleri yıllıklandırılmıştır). Daha koyu hücreler daha yüksek devir hızını gösterir. 100 BTC ve üzeri bant, 12 tam yılın 8'inde en hareketli banttı ve hiçbir zaman üçüncü sıranın altına düşmedi. 2020'den itibaren orta boyutların (0,01 ile 1 BTC) hücreleri açılırken en küçük boyutların hücreleri hafifçe koyulaşıyor. 100+ BTC bandının yıllık devir hızı 2022'de 106,8 ile zirveye çıkıyor ve 2023'ten itibaren 12,7 ile 19,1 arasında seyrediyor.
- **F11** (critical, segment 36): “2026'dan 8 Aralık'a kadar” does not clearly identify the held-out window as the part of 2026 through December 8.  
  Proposed fix: *2026'nın 8 Aralık'a kadarki verileri teste kadar ayrı tutuldu; gösterilen değerler yıllıklandırılmıştır.
- **F12** (critical, segment 37): “2026'dan 8 Aralık'a kadar” obscures the partial-year window, and “100+ BTC … 12,7 ile 19,1 arasında” leaves the reported values without a clear referent. They are annual turnover rates for the band, not BTC amounts.  
  Proposed fix: Sekiz koin boyutu için yıllık devir hızı ısı haritası: 2014–2025 ve 2026'nın 8 Aralık'a kadarki bölümü (2026 değerleri yıllıklandırılmıştır). Daha koyu hücreler daha yüksek devir hızını gösterir. 100 BTC ve üzeri bant, 12 tam yılın 8'inde en hareketli banttı ve hiçbir zaman üçüncü sıranın altına düşmedi. 2020'den itibaren orta boyutların (0,01 ile 1 BTC) hücreleri açılırken en küçük boyutların hücreleri hafifçe koyulaşıyor. 100+ BTC bandının yıllık devir hızı 2022'de 106,8 ile zirveye çıkıyor ve 2023'ten itibaren 12,7 ile 19,1 arasında seyrediyor.
- **F13** (critical, segment 48): “2026'dan 8 Aralık'a kadar” does not clearly identify the held-out window as the part of 2026 through December 8.  
  Proposed fix: *2026'nın 8 Aralık'a kadarki verileri teste kadar ayrı tutuldu; gösterilen değerler yıllıklandırılmıştır.
- **F14** (major, segment 49): “Her koyu adım kabaca aynı çarpanda daha hızlı” does not explain that each step to a darker shade represents approximately the same multiplicative increase.  
  Proposed fix: Renk bir kademe koyulaştığında, gösterilen devir hızı yaklaşık aynı katsayıyla çarpılır.
- **F15** (critical, segment 53): “2023–25 çok daha küçüktür” and “en yüksek ve en düşük dönem arasındaki fark” leave the compared quantity unclear. The first comparison is between size gaps, and the 6-to-11 range is the ratio of the largest period gap to the smallest.  
  Proposed fix: Yalnızca en küçük ve en büyük bantlar karşılaştırıldığında oranlar yaklaşık 66, 115 ve 9 kattır. İlk iki dönemin sırası değişir, ancak her iki karşılaştırmada da 2023–25'teki boyut farkı çok daha küçüktür. Belirli ayların bu rakamları ne kadar değiştirebileceği hesaba katıldığında bile, boyut farkının en büyük olduğu dönemdeki değer, en küçük olduğu dönemdekinin yaklaşık 6 ila 11 katı olarak kalır.
- **F16** (major, segment 74): “O boyutun çok değiştiği” can mean that the coin size changed, and “Ölçekteki her adım çarpar” does not explain the multiplicative scale. The dots compare turnover for fixed size bands.  
  Proposed fix: Noktalar birbirinden uzaksa o boyuttaki koinlerin harcanma sıklığı dönemler arasında çok değişmiştir. Ölçek çarpanlıdır: 1, 3, 10, 30, 100. 2023–25'te (koyu noktalar) farklı boyutların harcanma sıklıkları öncekine göre birbirine çok daha yakındır.
- **F17** (critical, segment 76): “2014–2025 boyunca” can turn the main finding for 2014–2025 as a whole into a claim that the pattern held throughout the period.  
  Proposed fix: 2014–2025 dönemi bir bütün olarak ele alındığında, daha büyük koinler daha sık harcandı.
- **F18** (major, segment 78): “Borsaların ve saklama kuruluşlarının cüzdanlarında anlattığı” attaches the wallet location to the act of describing rather than to the internal transfers.  
  Proposed fix: Çok büyük koinlerin hızla hareket etmesi, <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> ve başkalarının tarif ettiği, borsa ve saklama kuruluşlarının kendi cüzdanları arasındaki aktarımlara benzeyebilir.
- **F19** (critical, segment 93): “Yarı veya daha fazlasında bir kesinti” does not clearly say that the threshold was a reduction of at least half in the spending rate. “Harcamanın yarısından fazlasını taşıdı” also blurs the distinction between the share of bitcoin spent and the rate.  
  Proposed fix: Yoğun dönemin bu koinlere dayandığını söylemek için, harcama hızının en az yarı yarıya düşmesini eşik olarak belirlemiştik. Düşüş bu eşiğe ulaşmıyor. Kayıtlarımız düşüşe bir alt sınır da koyamıyor. Saatler içinde yeniden harcanan koinlerin ne kadar bitcoin tuttuğunu haftalık ve aylık kayıtlarla kesin olarak belirlemek zor. Dolayısıyla harcanan bitcoinin yarısından fazlası bu koinlerden geldi, ancak veriler bu koinlerin o dönemdeki harcama hızının en az yarısını açıkladığını ortaya koymaya yetmiyor.
- **F20** (critical, segment 95): “Koin boyutları birbirine yaklaştı” reads as convergence in coin amounts. The English uses “sizes” as shorthand for the turnover rates of the fixed size bands.  
  Proposed fix: 2022'den sonra koin boyutu bantlarının devir hızları birbirine yaklaştı; bu değişim en büyük bantlarla sınırlı değildi.
- **F21** (major, segment 96): “Büyük ve küçük koinler yakınsadı” does not say what converged; in isolation the chart heading can be read as convergence in coin amounts.  
  Proposed fix: Büyük ve küçük koinlerin devir hızları birbirine yaklaştı
- **F22** (critical, segment 98): “Uydurulan en büyük–en küçük fark” can mean an invented result, not a ratio estimated from a fitted line. The preceding figures also need to be attributed to the bands' turnover rates, not the coins themselves.  
  Proposed fix: Üç dönemde koin boyutuna göre devir hızını gösteren eğim grafiği, logaritmik ölçek. 100 BTC ve üzeri bandın devir hızı sırasıyla 43,7, 74,4 ve 16,8; en küçük bandınki 0,66, 0,65 ve 1,95'tir. Çizgiler 2023-25'te birbirine yaklaşır: verilere göre çizilen uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı sırasıyla 54 kat, 38 kat ve 6,5 kattır.
- **F23** (critical, segment 107): “Uydurulan … fark” suggests fabrication and does not distinguish the fitted ratio from a direct comparison of the observed end bands.  
  Proposed fix: Uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı: 2014–19'da 54×, 2020–22'de 38×, 2023–25'te 6,5×.
- **F24** (critical, segment 108): “Uydurulan en büyük–en küçük fark” can mean an invented result, not a ratio estimated from a fitted line. The preceding figures also need to be attributed to the bands' turnover rates, not the coins themselves.  
  Proposed fix: Üç dönemde koin boyutuna göre devir hızını gösteren eğim grafiği, logaritmik ölçek. 100 BTC ve üzeri bandın devir hızı sırasıyla 43,7, 74,4 ve 16,8; en küçük bandınki 0,66, 0,65 ve 1,95'tir. Çizgiler 2023-25'te birbirine yaklaşır: verilere göre çizilen uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı sırasıyla 54 kat, 38 kat ve 6,5 kattır.
- **F25** (critical, segment 117): “Uydurulan … fark” suggests fabrication and does not distinguish the fitted ratio from a direct comparison of the observed end bands.  
  Proposed fix: Uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı: 54×, 38×, 6,5×.
- **F26** (major, segment 118): “Boyutların birbirine daha çok benzer davrandığı” obscures what becomes more alike, and “Ölçekteki her adım çarpar” does not clearly describe the scale.  
  Proposed fix: Çizgilerin birbirine yaklaşması, farklı boyutlardaki koinlerin devir hızlarının birbirine yaklaştığını gösterir. Ölçek toplamsal değil, çarpanlıdır.
- **F27** (critical, segment 120): “2016 ile 2025 arasındaki değişim” can suggest that intervening years were used in the decomposition, and “2,7 ile 4,6 kat arasında arttı” can be read as a gain of that size rather than a final level of that size.  
  Proposed fix: Her boyut için yalnızca 2016 ve 2025 yıllarını karşılaştırdık ve değişimi iki bileşene ayırdık: harcanan bitcoin ve elde tutulan bitcoin. […] 0,001 ile 1 BTC arasındaki koinlerde elde tutulan miktar, önceki düzeyinin yaklaşık 2,7 ila 4,6 katına çıktı.
- **F28** (critical, segment 125): “Bu son değer teste kadar ayrı tutuldu” says only the resulting number was withheld. The held-out material was the 2026 data through December 8.  
  Proposed fix: 100 BTC ve üzeri koinlerin yıllık devir hızını gösteren lolipop grafik: 2014-19'da 43,7, 2020-22'de 74,4, 2023-25'te 16,8 ve 2026'nın 8 Aralık'a kadarki bölümünde 18,0. 2026 verileri teste kadar ayrı tutuldu.
- **F29** (critical, segment 127): “2026'dan 8 Aralık'a kadar” leaves the cutoff year unclear and does not distinguish the annualised figure from the data window.  
  Proposed fix: 2026'nın 8 Aralık'a kadarki verileri: gösterilen değer yıllıklandırılmıştır; verilere testten önce bakılmadı.
- **F30** (critical, segment 128): “Bu son değer teste kadar ayrı tutuldu” says only the resulting number was withheld. The held-out material was the 2026 data through December 8.  
  Proposed fix: 100 BTC ve üzeri koinlerin yıllık devir hızını gösteren lolipop grafik: 2014-19'da 43,7, 2020-22'de 74,4, 2023-25'te 16,8 ve 2026'nın 8 Aralık'a kadarki bölümünde 18,0. 2026 verileri teste kadar ayrı tutuldu.
- **F31** (critical, segment 130): “2026'dan 8 Aralık'a kadar” leaves the cutoff year unclear and does not distinguish the annualised figure from the data window.  
  Proposed fix: 2026'nın 8 Aralık'a kadarki verileri: gösterilen değer yıllıklandırılmıştır; verilere testten önce bakılmadı.
- **F32** (critical, segment 131): “Yıllıklandırılmış dönem” annualises the period rather than its rate, and “test belirlendiğinde bakmadığımız” does not clearly say the data had not yet been examined when the test was fixed.  
  Proposed fix: İçi boş nokta, 2026'nın 8 Aralık'a kadarki verilerinden hesaplanan yıllıklandırılmış değeri gösterir. Testi belirlediğimiz sırada bu verilere henüz bakmamıştık.
- **F33** (critical, segment 133): “Örüntünün kalıcı olduğunu kanıtlayamaz” limits only a claim of permanence. The English says the incomplete year cannot establish even that the pattern persisted.  
  Proposed fix: Bu sonuç, 2023–25 örüntüsünün 8 Aralık 2026'ya kadar sürmüş olmasıyla uyumludur; ancak tamamlanmamış tek bir yıl, örüntünün sürdüğünü ortaya koymaya yetmez.
- **F34** (major, segment 135): “Bir boyut bandını kimin elinde tuttuğunu ya da neden hareket ettiğini” makes the band itself the thing held and moved. “Hareketli görünen” also adds a qualification to a band being busy on the measure.  
  Proposed fix: Bir boyut bandındaki koinleri kimin elinde tuttuğunu ya da bu koinlerin neden hareket ettiğini söyleyemeyiz ve kimsenin kimliğini tespit etmeye çalışmıyoruz. […] Devir hızı yüksek bir bantta bile hiç hareket etmeyen çok sayıda koin bulunabilir.
- **F35** (critical, segment 138): “Hızla yeniden harcanan koinlerin oranını yükseltir” can mean it raises the proportion of coins that are re-spent quickly. The English says it raises their measured turnover rate.  
  Proposed fix: Bu, hızla yeniden harcanan koinler için ölçülen devir hızını yükseltir. Kaybolmuş ya da uzun süredir hareket etmemiş koinler elde tutulan miktara dahil kalır ve devir hızını düşürür.
- **F36** (major, segment 144): “Banknot cinsleri,” “büyük banknotlar,” and “bu şekilde sıralanmıyor” obscure the comparison between face values and the payment-versus-saving pattern. The issue is not physical banknote size or how bitcoin coin sizes are sorted.  
  Proposed fix: Nakit parada bu ayrım, banknotların nominal değerlerinden kısmen anlaşılabilir. <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Avrupa Merkez Bankası</a>, 2019'da euro banknotlarının toplam değerinin yaklaşık %80'inin euro bölgesi içindeki ödemelerde kullanılmadığını ve yüksek değerli banknotların yaygın olarak birikim amacıyla tutulduğunu tahmin etti. Bitcoin'de koin boyutları bu örüntüye uymuyor.
- **F37** (major, segment 144): “Çalışma bakiyeleri” does not clearly refer to balances held for payments. It obscures the distinction the study says size alone cannot establish.  
  Proposed fix: Dolayısıyla, yalnızca koin boyutuna bakarak ödemeler için tutulan bakiyelerle birikimleri birbirinden ayırmak mümkün değildir; ilişkinin sabit olduğunu varsayan bir analiz yanıltıcı olur.
- **F38** (major, segment 144): “Tahmini aktörler” makes the actors sound conjectural rather than identified by estimation, and “koin boyutu görünümü” obscures what this study measures instead.  
  Proposed fix: Diğer dört blokzincir üzerine yapılan ilgili bir çalışmada, <a href="https://arxiv.org/abs/2201.13416">Campajola, D'Errico ve Tessone</a> tahmin yoluyla belirlenen aktörlerden daha fazla koin tutanların bu koinleri daha hızlı hareket ettirdiğini buldu. Bu sonuç koin boyutlarıyla değil, koin sahipleriyle ilgilidir; bizim çalışmamız ise Bitcoin'in tarihi boyunca hareketi koin boyutuna göre inceliyor.
- **F39** (critical, segment 147): “En büyük koinler” can denote the entire largest band here. “The very largest coins” refers to the extreme-size subset whose contribution was bounded.  
  Proposed fix: Ayrıca en büyük bant içindeki en iri koinlerin 2020–22 zirvesine katkısına bir sınır koyuyor.
- **F40** (major, segment 149): “Bu kadar çok bitcoin” drops the comparison in “so much more bitcoin.” The question concerns an increase, not just a large amount.  
  Proposed fix: 2020'den sonra 0,001 ile 1 BTC arasındaki koinlerde tutulan bitcoin miktarı neden bu kadar arttı?
- **F41** (major, segment 152): “Büyük sahipler” does not clearly mean holders with large balances, and “bitcoin'e yatırım olarak bakışımız da değildir” recasts the investment disclaimer as a statement about the authors' own view.  
  Proposed fix: Büyük koinlerin hareket etmesi, elinde çok miktarda bitcoin bulunan kişilerin harcama yapmasıyla aynı şey değildir ve bir dönemdeki örüntü bir sonrakinde geçerli olmayabilir. Bu, herhangi bir koin sahibinin ne yaptığı hakkında hiçbir şey söylemez ve bitcoinin yatırım olarak değerlendirilmesi de değildir.
- **F42** (major, segment 158): “Büyük sahipler” obscures that “big” refers to the size of the holders' bitcoin holdings.  
  Proposed fix: Bu, elinde çok miktarda bitcoin bulunan kişilerin harcama yaptığı anlamına mı geliyor?
- **F43** (critical, segment 160): “10.000 BTC'lik koinler” suggests coins of exactly 10,000 BTC. The English uses “the 10,000 BTC coins” as shorthand for the previously defined cohort at or above that amount.  
  Proposed fix: Öyleyse 10.000 BTC ve üzerindeki koinler önemsiz miydi?
- **F44** (major, segment 162): “Kimseyi tanımlıyor musunuz?” asks whether the researchers describe or define anyone, rather than whether they identify anyone.  
  Proposed fix: Herhangi bir kişinin kimliğini tespit ediyor musunuz?
- **F45** (critical, segment 163): “Hiçbir adres, işlem ya da sahip tanımlanmaz” does not clearly preserve the disclosure that no individual address, transaction or holder is identified.  
  Proposed fix: Hayır. Yalnızca boyut bandına göre günlük toplamlar yayımlanır. Hiçbir adres, işlem veya koin sahibinin kimliği tek tek belirtilmez.
- **F46** (major, segment 165): “Önceden sabitlenmiş kod çalıştırmaları” attaches the advance freeze to the runs. In context, the English refers to runs of code that was fixed in advance.  
  Proposed fix: Yayımlanan rakamlar, önceden sabitlenen kodun çalıştırılmasıyla elde edildi.
- **F47** (major, segment 168): “Bitcoinin tamamı daha az hareket eder” can imply that every part of the bitcoin stock moves less. The title refers to aggregate movement.  
  Proposed fix: [Küçük bitcoin koinleri daha sık hareket eder; bitcoin genelinde hareket azalır]
- **F48** (major, segment 172): The cited page label is replaced by “Testlerimizi sonuçlara bakmadan önce neden sabitlediğimiz,” instead of retaining the English title and adding a bracketed translation as required for citations to the project's own pages.  
  Proposed fix: <b>Çalışma biçimimize yeni misiniz?</b> <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results.</a> [Testlerimizi sonuçlara bakmadan önce neden sabitliyoruz?]
- **F49** (critical, segment 178): “Ayrıca varsa bir düzeltme bildirimi” can mean one unspecified correction notice. The English commits to a notice of any correction.  
  Proposed fix: Yalnızca yeni bir yayının olduğu haftalarda haftada bir e-posta gönderilir. Ayrıca her düzeltme için bir bildirim gönderilir.
- **F50** (critical, segment 183): “2014–2025 boyunca devir hızı boyutla birlikte artar” can read as a year-by-year or time-trend claim. P09 reports the relationship across sizes for the pooled period.  
  Proposed fix: P09 (Aralık 2026): 2014–2025 dönemi bir bütün olarak ele alındığında, devir hızı koin boyutuyla birlikte yılda 1,14'ten 44,7'ye yükselir (Spearman ρ +1,00) ve harcama anındaki ortalama yaş 96 günden 7–8 güne düşer; bu sonuç banknot örüntüsünden hareketle yapılan tahminin tersidir.
- **F51** (critical, segment 183): “2026'dan 8 Aralık'a kadar ayrı tutuldu” does not clearly identify the data through December 8, 2026, as what was held out.  
  Proposed fix: P009c (dönemler 2014–19, 2020–22, 2023–25; 2026'nın 8 Aralık'a kadarki verileri ayrı tutuldu)
- **F52** (critical, segment 183): “Uydurulan … oran” suggests invention, and “7 katının üssü” leaves the exponential operation unspecified. The fitted statistic is exp of seven times the slope, distinct from the observed end-band ratios.  
  Proposed fix: H2: uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı (exp(7 × b1–b8 boyunca devir hızının doğal logaritmasının eğimi)) 53,9, 38,5 ve 6,5 idi; en yüksek oranın en düşüğe bölümü 8,3'tü (5,9–11,3). H2 desteklendi (gözlenen uç bant oranları b8/b1: 65,8, 114,5, 8,6).
- **F53** (critical, segment 185): “Boyut eğilimi” can mean a trend in the sizes themselves, and “yapı, eğilim varlığını sürdürüyor” does not identify the result that the age gradient remains after accounting for transaction construction.  
  Proposed fix: Etikette: “Devir hızının boyutla birlikte artması desteklendi; boyut farkının döneme bağlı olması desteklendi”. Test listesinde: “P009b (işlem yapısı hesaba katıldığında da harcama yaşının boyuta bağlı değişimi sürüyor)”.
- **F54** (critical, segment 185): “Keşfedilmiş veriler” means data that were discovered, not data that the researchers had already explored. This distinction is part of the disclosure about what counts as confirmation.  
  Proposed fix: Bu nedenle H1 ve H2, ayrılmış verilerle doğrulama değil, daha önce incelenmiş veriler üzerinde yapılan önceden belirlenmiş kontrollerdir.
- **F55** (critical, segment 186): “2026'dan 8 Aralık'a kadar ayrı tutuldu” does not clearly state what was withheld or that the cutoff was within 2026.  
  Proposed fix: testler 2014–2025 döneminde 1.000 sats ve üzerindeki boyut bantlarında yapıldı; 2026'nın 8 Aralık'a kadarki verileri ayrı tutuldu
- **F56** (major, segment 186): “Full node'umuzdan” leaves the declared data source in English despite the fixed Turkish term “tam düğüm.”  
  Proposed fix: Veriler kendi tam düğümümüzden
- **F57** (critical, segment 189): “2026'ya ait her rakam görülmemişti” can mean that not all the figures had been seen, allowing that some had. The English excludes prior viewing of any 2026 figure.  
  Proposed fix: P009c'den önce, 10.000 BTC ve üzerindeki koinler hariç tutularak hesaplanan devir hızına da 2026'ya ait hiçbir rakama da bakılmamıştı.
- **F58** (critical, segment 191): “Çürüttüğünde” requires refutation, which is stronger than later evidence contradicting a finding. This changes the stated rule for updating a finding's status.  
  Proposed fix: Bir bulgunun durumu ancak daha sonraki kanıtlar bulguyu yeniden ortaya koyduğunda, kapsamını sınırladığında veya bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F59** (critical, segment 195): “Kesin biçimde artandı” can be read as certainty about an increase. “Strictly increasing” means each successive size band's rate exceeded the preceding band's rate, with no ties or reversals.  
  Proposed fix: Devir hızı bir boyut bandından bir sonrakine her adımda yalnızca 2016, 2017 ve 2019'da arttı (keşif amaçlı).
- **F60** (major, segment 198): “Hizmet transferleri” can mean transferring services rather than transfers made by service operators. “Sahipler tanımlanamaz” also fails to make clear that the owners' identities cannot be established.  
  Proposed fix: Hizmet sağlayıcılarının yaptığı transferler, para üstü, koin seçimi ve ücretler olası mekanizmalardır. İşlem yapısı sınandı (P009b): yaş farkının bir kısmını açıklıyor, ancak çoğunu açıklamıyor; koin sahiplerinin kimliği tespit edilemez.
- **F61** (critical, segment 200): “Uydurulan … oran” can mean a fabricated ratio. The finding is about an estimate from the fitted line, not the observed end-band ratio.  
  Proposed fix: Uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı 53,9 (2014–19), 38,5 (2020–22) ve 6,5 (2023–25) idi; en yüksek oranın en düşüğe bölümü 8,3'tü (5,9–11,3).
- **F62** (critical, segment 201): “100+ BTC harcanan değerin” obscures the denominator of 54%: all bitcoin spent from the 100+ BTC band. “Koin ağırlıklı” also leaves it unclear that each spent output, not each BTC, receives equal weight in the mean age.  
  Proposed fix: Oluşturulduğunda tutarı 10.000 BTC veya daha fazla olan koinler, 2020–22'de 100+ BTC bandından harcanan toplam bitcoinin %54'ünü oluşturdu (her harcanan koine eşit ağırlık verildiğinde ortalama yaş 0,7 gündü).
- **F63** (critical, segment 204): “Koin ağırlıklı” can be mistaken for weighting by BTC amount. The mean in this table gives each spent coin equal weight, unlike the value-weighted measure in P009b.  
  Proposed fix: Yıllık değer devir hızı; her harcanan koine eşit ağırlık verilerek hesaplanan ortalama harcama yaşı (gün).
- **F64** (critical, segment 228): “Devir hızı b8 ÷ b1'in alt %95 sınırı” does not clearly attach the lower bound to the interval for the ratio of the two bands' turnover rates. “Boyut eğilimi” also leaves the tested relationship unnamed.  
  Proposed fix: H1 — 2014–2025 döneminde devir hızının boyuta göre artışı: b8'in devir hızının b1'inkine oranına ait %95 aralığının alt sınırı ≥ 2 ve Spearman ρ ≥ 0,7.
- **F65** (critical, segment 231): “≥ 2 farklıdır” can mean an absolute difference of at least 2, but the threshold is a factor of 2 on the lower bound for max ÷ min. “Uydurulan” and “7 katının üssü” also obscure how the fitted ratio is computed.  
  Proposed fix: H2 — döneme bağımlılık: uyum doğrusundan hesaplanan en büyük bandın en küçük banda devir hızı oranı (exp(7 × b1–b8 boyunca devir hızının doğal logaritmasının eğimi)) dönemler arasında en az 2 kat değişir; ölçüt, en yüksek oranın en düşüğe bölümüne ait %95 aralığının alt sınırıdır.
- **F66** (major, segment 232): “Komşu bant ters dönmeleri” can be read as bands changing positions between periods. These are counts of adjacent band pairs whose rates are in reverse size order within each period.  
  Proposed fix: devir hızı sıralaması boyut sırasına ters düşen komşu bant çifti sayısı: 1, 0, 1
- **F67** (critical, segment 237): “2026'dan 8 Aralık'a kadar” gives an unclear time window, and “keşfin dışında” does not plainly say that the data were not examined during exploration.  
  Proposed fix: H4 — 2026'nın 8 Aralık'a kadarki bölümü (betimleyici; veriler keşif aşamasında incelenmedi): b8 devir hızı ≤ 2020–22 düzeyinin yarısı.
- **F68** (critical, segment 238): “18,0'a karşı 74,4 (0,24)” makes 74.4 the focal value and does not identify which way the ratio runs. The test compares the 2026 value of 18.0 with the earlier level of 74.4.  
  Proposed fix: 74,4'e karşılık 18,0 (oran: 0,24); 2023–25: 16,8
- **F69** (critical, segment 240): “1.000 bloklu bir kutuya … tarihler” obscures the time resolution of the source records, which sets the limits on what can be known about stock.  
  Proposed fix: Oluşturulduğunda tutarı 10.000 BTC veya daha fazla olan koinlerin harcama tutarı ay bazında kesin olarak bilinir. Stokları ise yalnızca sınırlar içinde bilinir; çünkü tam zincir kayıtlarında oluşturulma zamanı 1.000 blokluk bir aralık, harcanma zamanı ise ay düzeyinde kaydedilir.
- **F70** (critical, segment 240): “Koin ağırlıklı ortalama harcandığı andaki yaş” can suggest weighting by bitcoin amount rather than giving each spent coin equal weight.  
  Proposed fix: Her harcanan koine eşit ağırlık verildiğinde, harcama anındaki ortalama yaş sırasıyla 31, 0,7 ve 19 gündür.
- **F71** (critical, segment 241): “İkincil kontrol çözülmemiş” can sound like an outstanding code fix. The written rule leaves the secondary check undecided. The ending “negatif değil, sonlu bir üst devir hızı olmadığı” also obscures the correction's distinction between a negative estimate and no finite upper bound.  
  Proposed fix: Yazılı karar kuralı belirleyicidir: H3 desteklenmedi; ikincil kontrolde sonuca varılamadı. Dondurulmuş çalıştırmanın çıktısı değiştirilmeden saklanır. data/p009c_correction.json, düzeltilmiş makine tarafından okunabilir değerleri kaydeder ve kalan stok pozitif değilse devir hızının negatif olduğu sonucunun çıkmadığını, devir hızına sonlu bir üst sınır konamadığını belirtir.
- **F72** (critical, segment 243): “On iki yıllık ortalama varlığı … ortalar” can refer to a single twelve-year average rather than twelve separate yearly means given equal weight.  
  Proposed fix: <b>Devir hızı formülleri:</b> P09, on iki yılın her biri için hesaplanan ortalama stoka eşit ağırlık verir; P009c ise stoku takvim günlerine göre ağırlıklandırır.
- **F73** (major, segment 244): “1.000 bloklu kutu” obscures the time bin and its start, and “en büyük koinlerin sınırları” does not specify that the records are used to bound those coins' stock.  
  Proposed fix: Bu kayıtlarda her koinin oluşturulma zamanı, içinde oluşturulduğu 1.000 blokluk aralığın başlangıcı olarak kaydedilir. Bu nedenle aynı aralık içinde oluşturulup yeniden harcanan koinler, stokta yaklaşık bir haftaya kadar kalmış gibi görünür. […] Çalışma, devir hızını hesaplamak için günlük tabloyu; en büyük koinlerin stokuna sınır koymak içinse kohort kayıtlarını kullanır.
- **F74** (critical, segment 245): “Ancak sonlu bir üst sınırı yoktur” follows the 2014–19 range and can be read as referring to that range. It is the 2020–22 turnover without the largest coins that has no finite upper bound, leaving the check unresolved.  
  Proposed fix: <b>İkincil kontrol: Sonuca varılamadı.</b> Soru, en büyük koinler çıkarıldığında 2020–22'nin hâlâ istisnai olup olmadığıydı (2014–19'a oran ≤ 1,25). Bu koinler çıkarıldığında 2014–19 devir hızı 49,4–57,0 aralığındadır. 2020–22 devir hızı ise en az 39,3'tür ve bu değere sonlu bir üst sınır konamaz.
- **F75** (major, segment 248): “Betik türü nulldata” translates the fixed Bitcoin protocol term “script,” which the glossary requires unchanged.  
  Proposed fix: OP_RETURN veri çıktıları (script türü nulldata, taşıdıkları tutar ne olursa olsun) ve sıfır değerli çıktılar sayılmaz.
- **F76** (critical, segment 248): “On iki yıllık ortalama günlük stokunun ortalaması” can be read as averaging a single twelve-year daily mean. The denominator averages twelve separate yearly mean daily stocks.  
  Proposed fix: <b>Değer devir hızı V:</b> Banttan 2014–2025'te harcanan toplam sats önce 12'ye bölünür. Elde edilen değer, bandın on iki yılın her biri için hesaplanan günlük ortalama stoklarının aritmetik ortalamasına bölünür. Bu, ortalamaların oranıdır; aşağıdaki tablodaki yıllık oranların basit ortalaması değildir: b8 için 44,70'e karşı 44,57; b1 için 1,14'e karşı 1,03.
- **F77** (critical, segment 250): Bare “ihracın” can mean exports rather than bitcoin issuance, and “negatif bant-günü” does not clearly say that the reconstructed stock must never be negative for any band on any day.  
  Proposed fix: T0: 979.414 numaralı blokta yeniden oluşturulan stok, o bloğa kadar ihraç edilen toplam bitcoin miktarının %99,9'u ile %100'ü arasında olmalı ve hiçbir bantta hiçbir gün stok negatif olmamalıdır; aksi hâlde test durdurulur. Kontrol geçildi (%99,9996).
- **F78** (major, segment 282): “Yapı kontrolü” does not identify what is being checked. P009b concerns how transactions are constructed, not the structure of the study or its code.  
  Proposed fix: İşlem yapısı kontrolü (P009b)
- **F79** (critical, segment 283): “Onay verileri” suggests approval rather than the glossary term for confirming data. The placement of “dahili bir kayıt” also obscures that this describes the commit, which fixed the check before the confirming data were collected.  
  Proposed fix: Kontrol, doğrulama verileri toplanmadan önce bir commit (dahili kayıt) ile donduruldu. 12 Aralık 2026'da, çalıştırma sırasında veri toplama henüz sürerken ve çıktı açılmadan önce Bitcoin üzerinde zaman damgası vuruldu.
- **F80** (critical, segment 287): “Standartlaştırılmış R alt %95 sınırı” does not clearly identify the lower endpoint of the 95% interval for standardised R.  
  Proposed fix: H1: standartlaştırılmış R için %95 aralığının alt sınırı ≥ 2 ve b1–b8 bantları boyunca Spearman ρ ≤ −0,7
- **F81** (critical, segment 290): “Alt %95 sınırı” does not clearly identify the lower endpoint of the 95% interval for R in this subset.  
  Proposed fix: H2: basit tek girdili gönderimlerde R için %95 aralığının alt sınırı ≥ 2
- **F82** (critical, segment 293): “Üst %95 sınırı” does not clearly identify the upper endpoint of the 95% interval for the ratio of the two R values.  
  Proposed fix: H3: R(2023–25) ÷ R(2014–22) için %95 aralığının üst sınırı &lt; 0,5
- **F83** (critical, segment 296): “Eğilim yapıya rağmen sürüyor” does not identify the age gradient or the adjustment for transaction construction. “Bu yalnızca harcanan taraftır” obscures the limitation that this analysis covers spent coins only and does not recompute turnover.  
  Proposed fix: Önceden sabitlenen sonuç sınıfı: <b>işlem yapısı hesaba katıldığında da harcama yaşının boyuta bağlı değişimi sürüyor</b>. […] Bu analiz yalnızca harcanan koinleri kapsar; çalışmanın ana ölçüsü olan devir hızı (akış ÷ stok) burada yeniden hesaplanmaz.
- **F84** (critical, segment 298): “Devir hızının, her boyutun stokuna oranla ölçüldüğü” can mean dividing an already computed turnover rate by stock again. “En büyük koinler” also fails to distinguish the extreme subset from the largest band as a whole.  
  Proposed fix: İncelediğimiz çalışmalar arasında, Bitcoin'in tarihi boyunca her koin boyutu için o boyutun stoku esas alınarak hesaplanan bir devir hızı ölçümü bulamadık. Bu çalışma 2014–2025 için böyle bir ölçüm sunuyor. Boyut farkının 2023–25'te keskin biçimde daraldığını gösteriyor. Ayrıca en büyük bant içindeki en iri koinlerin 2020–22 zirvesine katkısına bir sınır koyuyor.
- **F85** (critical, segment 299): “Yalnızca para üstü çıktılarının … abartabileceğini” can mean only change outputs can cause overstatement. The estimate is that change outputs by themselves can cause that much overstatement. “Kendi kendine döngü” also obscures the classification as movement within the same owner.  
  Proposed fix: <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a>, para üstü çıktılarının tek başına transfer değerini olduğundan beş ila on kat yüksek gösterebileceğini tahmin ediyor ve yaklaşık bir saat içinde yeniden gönderilen koinleri aynı sahibin kendi adresleri arasındaki hareket olarak sınıflandırıyor.
- **F86** (major, segment 299): “Açık full node serileri” can make the node, rather than the published series, sound open, and leaves the fixed term “tam düğüm” untranslated. “Daha yüksek hız” can be mistaken for faster transaction execution rather than higher circulation velocity.  
  Proposed fix: <a href="https://arxiv.org/pdf/2607.03124">Llanos</a>, tam düğüm verilerinden elde edilen hareketsizlik ve koin yaşı serilerini boyut bantlarına ayırmadan açık erişimle yayımladı. <a href="https://arxiv.org/abs/2201.13416">Campajola, D'Errico ve Tessone</a>, diğer dört blokzincirde kümelere ayrılarak belirlenen aktörlerden daha varlıklı olanların dolaşım hızının daha yüksek olduğunu buldu.
- **F87** (critical, segment 308): “Yapı kontrolü” leaves transaction construction unnamed, and “onay verileri” suggests approval rather than confirming data. The position of “dahili bir kayıt” obscures that it describes the commit.  
  Proposed fix: İşlem yapısı kontrolü P009b, doğrulama verileri toplanmadan önce bir commit (dahili kayıt) ile donduruldu. Çalıştırma sırasında veri toplama henüz sürerken ve çıktı açılmadan önce Bitcoin üzerinde zaman damgası vuruldu. Kontrol bir kez çalıştırıldı.
- **F88** (major, segment 309): “Eğilim yapıya rağmen sürüyor” does not say that the age gradient persists after accounting for transaction construction.  
  Proposed fix: Tamamlandı (12 Aralık 2026, 19:08 UTC): İşlem yapısı hesaba katıldığında da harcama yaşının boyuta bağlı değişimi sürüyor.
- **F89** (major, segment 312): “Önceki araştırma kontrolleri” can mean earlier checks performed by the project, rather than checks of prior research. “Son katkı kontrolü” does not clearly refer to checking this study's contribution against that literature.  
  Proposed fix: Önceki çalışmaların incelenmesi: araştırmanın başında A aşaması, dönem testinden önce B aşaması ve çalışmanın literatüre katkısının son kez kontrol edilmesi
- **F90** (critical, segment 316): “Doğrulayıcı bir sonucun yerini almaz” says the record does not displace a confirmatory result, rather than explicitly excluding its status as a replacement confirmatory result.  
  Proposed fix: P009c'nin makine tarafından okunabilir çıktısına ilişkin düzeltme kaydı (data/p009c_correction.json) ayrı bir dosyadır; ne bir yeniden çalıştırmadır ne de önceki sonucun yerine geçen yeni bir doğrulama sonucudur.
- **F91** (critical, segment 317): “İkincil kontrol çözülmemiş” can read as an outstanding technical fix rather than a check for which no conclusion could be reached.  
  Proposed fix: Tamamlandı (12 Aralık 2026, çalıştırmadan sonra): H3 desteklenmedi; ikincil kontrolde sonuca varılamadı.
- **F92** (major, segment 318): “Teknik yapıt” suggests a work rather than the study's technical materials, and “yapay zekâ red team'i” omits the required Turkish label for the red-team review.  
  Proposed fix: Teknik araştırma materyallerinin incelenmesi, yapay zekâ ile yürütülen kırmızı takım (red team) çalışması ve 1.0 sürümünün yöntemlerine ilişkin harici yapay zekâ incelemesi
- **F93** (major, segment 319): “Her bulgu yanıtlandı” can refer to the study's findings. The English says every point raised in the outside AI review received a response.  
  Proposed fix: Tamamlandı (10–11 Aralık 2026); bu sürümün harici yapay zekâ incelemesi (12 Aralık 2026): incelemede belirtilen her hususa yanıt verildi.
- **F94** (major, segment 324): “Manifestoları” suggests declarations of principles rather than the technical manifest files accompanying the protocols.  
  Proposed fix: <b>Protokoller:</b> P09, P009b ve P009c; bunlara ait manifest dosyaları ve zaman damgası kanıtlarıyla birlikte <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#protocol">protokol klasöründe</a>.
- **F95** (major, segment 341): “Önceki araştırma kontrolleri” can be read as previous internal checks, rather than checks of prior research before release.  
  Proposed fix: İlk yayım. <span class="muted">Neden: Dondurulmuş P09, P009b ve P009c testleri, keşif oturumları, önceki çalışmaların incelenmesi ve değerlendirmeler tamamlandıktan sonra kurucunun onayıyla yayımlandı.</span>
- **F96** (major, segment 357): “Kısaltıldı” says the sentences were shortened but drops the specific editorial action: splitting long sentences into shorter ones.  
  Proposed fix: Makaledeki uzun cümleler, ABD'de yaklaşık 8. sınıf okuma düzeyi hedeflenerek daha kısa cümlelere bölündü.
- **F97** (major, segment 361): “Ev üslubu” is a literal rendering of “house voice,” and “düz bir metin” can suggest unformatted text rather than a counterargument written in plain prose.  
  Proposed fix: Makale yayının kendi üslubuna göre yeniden yazıldı: yeni bir giriş eklendi, sınırlılıklar kısa bir listeye alındı ve karşı argüman yalın bir dille anlatıldı. <span class="muted">Neden: Yayının üslubu ve yazım kılavuzu (17 Aralık 2026): önce soru, sonra yanıt, ardından yanıtı nasıl bildiğimiz.</span>

## Could not verify

- The supplied English chart descriptions in segments 81 and 86 give a 2026 share and mean age for the largest-coin cohort, while segment 242 says the page shows neither. The supplied text does not establish which values are actually displayed, so the Turkish should not resolve that discrepancy on its own.
- The rendered charts, linked pages, research files and archive copies were not supplied. Their contents, including whether the link label in segment 172 is the destination page's official title, could not be verified.
