# Translation review: /tr/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d286d9390a01048f3e430f95649509e3b927009291bb71d6073e18fcc6532efa`; 24536 tokens in, 14352 out; about $0.10.

## Verdict

Only after the fixes below. The Turkish changes several details that matter to the findings and disclosures: what was fictional, what triggers immediate publication, what was reproduced, and how some estimates and comparison tests were calculated or interpreted.

## Findings

- **F1** (critical, segment 2): “Kanıt kendi çalışmamız” omits that the study was published and can present the study as proof rather than as the report’s evidence.  
  Proposed fix: Rapor, daha önce yayımladığımız kendi çalışmamıza dayanır.
- **F2** (critical, segment 5): “Müşteri ve çalışma kurgusaldır” can make the published study sound fictional. The client and the commissioned engagement are fictional; the underlying study is real.  
  Proposed fix: Müşteri de bu müşteri için yürütülen proje de kurgusaldır; bu örnek için yeni bir zincir (blokzincir) analizi sipariş edilmedi veya yapılmadı.
- **F3** (major, segment 5): “Kapsamlara ve bir çalışmanın nasıl işlediğine bakın” points readers toward how a study works, rather than how a commissioned engagement works. “Kapsamlara” also leaves the service options unclear.  
  Proposed fix: <a href="/work-with-us/">Hizmet kapsamı seçeneklerine ve müşteriyle yürütülen bir projenin nasıl işlediğine bakın</a>.
- **F4** (major, segment 6): “Müşterinin sipariş ettiği soru” says the customer ordered a question, rather than commissioning research to answer it.  
  Proposed fix: Müşterinin araştırılmasını istediği soru
- **F5** (major, segment 10): “Veri çıktıları” means data outputs, not extracts from the source data. It misidentifies what the client receives.  
  Proposed fix: Müşteri raporu; kod, kaynak verilerden alınan dökümler ve kaynaklarla, ayrıca isteğe bağlı 30 dakikalık bir görüşmeyle birlikte teslim edilir.
- **F6** (critical, segment 10): In “sonucu daha erken alıntılar veya herkese açık biçimde kullanırsa”, the public-use condition applies only to use. The English makes public citation or public use the trigger for immediate publication.  
  Proposed fix: Müşteri bu süre dolmadan sonuca kamuya açık biçimde atıfta bulunur veya sonucu kamuya açık biçimde kullanırsa, sonucu hemen yayımlarız.
- **F7** (critical, segment 14): “Aynı zincir üzerinde daha önceki çalışmamızı tekrarlar” can mean the earlier study was rerun, rather than that its finding recurred on the same chain. “Yeni bir kanıt değil” can be read as denying new proof rather than denying new evidence.  
  Proposed fix: $10.000’ın altındaki tutarlara ilişkin sonuç, aynı zinciri inceleyen önceki çalışmamızın bulgusunu yineler. Bu nedenle bir tutarlılık kontrolüdür; bulguya yeni bir dayanak sağlamaz.
- **F8** (critical, segment 17): “Yayımlanmış 11 tablonun, grafiğin ve sonuç dosyasının” can assign 11 to the tables alone. There were 11 files in total. “Bayt bayt verdi” also fails to state plainly that the files matched exactly.  
  Proposed fix: Dondurulmuş kodu yayımlanmış günlük sayımlar üzerinde yeniden çalıştırdığımızda elde ettiğimiz 11 dosyanın tamamı — tablolar, grafikler ve sonuç dosyası — yayımlanan dosyalarla bayt bayt aynıydı. Zincirin kendisini yeniden okumadık.
- **F9** (major, segment 18): “Bir keşif örneği” reads as one example rather than a sample of transactions set aside for discovery.  
  Proposed fix: Yayımlanmış çalışma bunu, 2.526 günlük dönemdeki işlemlerin yaklaşık %99’una ait uygun çıktılar üzerinde ölçtü; keşif için ayrılan örneklem bu ölçüme dahil edilmedi.
- **F10** (critical, segment 18): “Her 100 tutardan yaklaşık 2,72 tanesi daha fazla” does not clearly identify 2,72 as the excess over the expected count per 100 amounts. “Bir dolar rakamının %1’i içinde” can be read as a fraction of the round value rather than a distance from it.  
  Proposed fix: $10.000’ın altındaki tutarlarda, yuvarlak bir dolar değerine en fazla %1 uzaklıktaki tutarların sayısı, %3 ila %5 uzaklıktaki tutarlara bakılarak beklenen sayıyı her 100 tutar için yaklaşık 2,72 aştı (%95’lik aralık: 2,57 ila 2,88).
- **F11** (major, segment 18): “Okunabilen hücreler” suggests that some table cells are illegible. The comparison excludes results that cannot be interpreted, not cells that cannot be read.  
  Proposed fix: Karşılaştırma için oluşturulan döviz kurlarıyla yapılan testte, yorumlanabilen sonuçlar arasında yalnızca 2023’ten Kasım 2026’ya kadarki euro sonucu küçük bir farkla öne çıktı.
- **F12** (major, segment 20): In standalone alt text, “dolar fazlalığı” can mean a surplus of dollars rather than an excess of Bitcoin outputs near round dollar values. “Toplam” can also make the combined under-$10,000 rate sound like a sum of the displayed rates.  
  Proposed fix: 2020’den Kasım 2026’ya kadar, yuvarlak dolar değerlerine yakın Bitcoin çıktılarının beklenene göre fazlalığı, tutar aralığına göre ve uygun çıktıların yüzdesi olarak: $3.000’ın altı: 2,81. $3.000 ile $10.000 arası: 1,06. $10.000 ile $30.000 arası: 1,18; kararlaştırılan kapsamın dışında. $30.000 ve üzeri: 0,04. $10.000’ın altındaki tutarların tümü için oran 2,72; aralık 2,57 ila 2,88.
- **F13** (major, segment 27): The standalone caption’s “dolar fazlalığı” does not identify what is in excess. In “yalnızca tahmin olarak gösterilmiştir”, it is also unclear that the chart shows a point estimate for each band, without an interval.  
  Proposed fix: Grafik, yuvarlak dolar değerlerine yakın Bitcoin çıktılarının beklenene göre fazlalığını tutar aralığına göre, uygun çıktıların yüzdesi olarak gösterir; sıfır, örüntü olmadığı anlamına gelir. Gölgeli şerit, $10.000’ın altındaki tutarların tümü için hesaplanan oranın %95’lik aralığıdır. Rapor her bir tutar aralığı için belirsizlik aralığı vermediğinden, grafikte bu aralıklar için yalnızca tahmin değerleri gösterilir. Fazlalığın neredeyse tamamı $3.000’ın altındaki tutarlardadır.
- **F14** (major, segment 32): The citation omits the required Turkish title in square brackets. The label “Kanıt” can also imply proof where the heading introduces the report’s evidentiary basis.  
  Proposed fix: <strong>Dayanak.</strong> Herkese açık blokzincir verileri, 19 Aralık 2026’da yayımladığımız “Do Bitcoin amounts match round dollar figures, like $50?” [Bitcoin tutarları $50 gibi yuvarlak dolar değerlerine denk geliyor mu?] başlıklı çalışmamızda, çalışmanın dondurulmuş protokolü, kodu ve verileriyle incelendi. Gerçek bir müşteri projesinde kapsamı müşteriyle kararlaştırır ve kamuya açık verilerden nelerin ortaya konabileceğini belirleriz.
- **F15** (critical, segment 34): “Bir on üssünün” does not clearly mean a power of ten. The sequence “sayısı, eksi … sayı, bölü tüm uygun çıktılar” also leaves it unclear that the difference between the two counts is divided by the total count.  
  Proposed fix: <strong>Ölçüt.</strong> Fazlalık payı, yüzde puan cinsinden hesaplanır: Günün kapanış fiyatına göre yuvarlak bir tutara (on sayısının bir kuvvetinin 1, 2, 2,5 veya 5 katına) en fazla %1 uzaklıktaki çıktıların sayısından, %3 ila %5 uzaklıktaki bantlara göre beklenen çıktı sayısı çıkarılır. Aradaki fark, uygun çıktıların toplam sayısına bölünür. Sonuç, $10.000’ın altındaki tutarlar için ve ayrıca tutar büyüklüğüne göre bildirilir.
- **F16** (major, segment 37): “Manifesto” denotes a declaration, not a technical record of files and hashes. “Sağlama toplamı listesi geçti” does not clearly say what passed the check.  
  Proposed fix: <strong>Ölçüm çalıştırılmadan önce belirlenen yazılı yöntemi okuduk</strong> (aşağıda). Protokol dosyasının hash’i, dosyaları ve hash’lerini gösteren kayıt listesiyle (manifest) eşleşiyor. Paketin kendi sağlama toplamı listesindeki 42 satırın 42’si de kontrolden geçti (24 Aralık 2026’da yeniden kontrol edildi). Kayıt listesinde yer alan iki betik de yayımlanmıştır ve her birinin hash’i listedeki değerle eşleşir: analiz betiği pakette, veri toplama betiği ise veri çıkarma sayfamızdadır.
- **F17** (major, segment 39): “Yeniden çalıştırdık; yayımlanmış günlük sayımlarda, ve” leaves the daily counts syntactically detached from the rerun. They were its inputs.  
  Proposed fix: <strong>Dondurulmuş kodu yeniden çalıştırdık:</strong> Yayımlanmış günlük sayımları girdi olarak kullandık ve üretilen her dosyayı yayımlanmış karşılığıyla karşılaştırdık.
- **F18** (major, segment 44): “Manifestoda” and “manifestonun” refer to a declaration rather than the file-and-hash record whose timestamp was recorded.  
  Proposed fix: Protokolün hash’i, veri toplama betiğinin ve analiz betiğinin hash’leriyle birlikte bir kayıt listesinde yer alır. Çalışma, bu listenin zaman damgasının 11 Aralık 2026’da 01:27 UTC’de gönderildiğini ve dokunulmamış veriler okunmadan önce, 01:44 UTC’de Bitcoin’in 979.624 numaralı bloğuna kaydedildiğini bildirir.
- **F19** (critical, segment 45): “Birlikte %5’te düzeltilen” can suggest an adjustment to the estimates at 5%, rather than a Holm correction applied jointly to the three one-sided tests at the 5% level.  
  Proposed fix: her biri tek yönlü olan ve üçüne birlikte %5 düzeyinde Holm düzeltmesi uygulanan üç test:
- **F20** (major, segment 56): “1.000 sat” replaces the fixed unit spelling “sats” in the eligibility rule. The singular “sat” is appropriate in the definition that follows, not as a replacement for the source unit.  
  Proposed fix: Sayıma alınanlar: en az 1.000 sats değerinde olan (bir sat, bitcoin’in yüz milyonda biridir) ve OP_RETURN (veri) çıktısı olmayan çıktılar.
- **F21** (major, segment 58): “1/100’lük keşif örneği” describes an example rather than a sample of transactions and does not clearly attach the sampling fraction to the transactions.  
  Proposed fix: Keşif için işlemlerin 1/100’ünü oluşturan örneklem (10.059.755 işlem) kenara ayrıldı. 995.869.608 işlem okundu.
- **F22** (critical, segment 64): “Yuvarlak bir tutarın %1’i içindeki” can mean within a fraction of the value, and “her iki yanda %3 ile %5” does not clearly identify what those distances are measured from.  
  Proposed fix: Yakın bant, yuvarlak tutara en fazla %1 uzaklıktadır. Arka plan bantları, aynı tutarın her iki yanında %3 ila %5 uzaklıktadır. Her iki bant türü de logaritmik ölçekte simetriktir. Kullanılabilir genişlik hesaplanırken 1.000 sat eşiğinin altındaki tutarlar dışarıda bırakılır.
- **F23** (critical, segment 66): “Yuvarlak bir dolar tutarının %5’i içindeki” obscures the distance rule for excluding outputs. “Dolar, uygun her çıktıyı kullanır” makes the currency, rather than the dollar calculation, the actor.  
  Proposed fix: Yuvarlak bir dolar tutarına en fazla %5 uzaklıktaki çıktılar ile tutarı 0,001 BTC’nin katı olan çıktılar sayım dışında bırakılır; arka plan bantlarında da buna karşılık gelen kısımlar maskelenir. Dolar hesabına uygun çıktıların tümü dahil edilir.
- **F24** (critical, segment 72): “Bildirilir ama okunmaz” suggests the euro data were not read. The study reports the result but deliberately does not interpret it because of a known effect introduced by the method.  
  Proposed fix: 2020’den 2022’ye kadar olan dönem için euroya ilişkin sonuç bildirilir, ancak yöntem bu dönemde bilinen bir yapay etkiye yol açtığı için sonuç yorumlanmaz.
- **F25** (major, segment 86): “Dolar eksi diğer dört” does not name the quantities being subtracted. This is a difference between excess estimates, not between currencies or their values.  
  Proposed fix: H2: $10.000’ın altında, dolar için ölçülen fazlalık eksi diğer dört para biriminin işaretli fazlalık toplamı
- **F26** (major, segment 89): “$3.000’ın altındaki dolar eksi $30.000 ve üzeri” can read as subtracting a dollar amount, rather than comparing excess estimates for two size bands.  
  Proposed fix: H3: $3.000’ın altındaki tutarlarda dolar için ölçülen fazlalık eksi $30.000 ve üzerindeki tutarlarda dolar için ölçülen fazlalık
- **F27** (critical, segment 92): “83 takvim ayının yerine koyarak yeniden örneklenmesinden” can be read as substituting something for the 83 months. The specified procedure resamples those months with replacement.  
  Proposed fix: Aralıklar, 83 takvim ayından yerine koymalı yeniden örnekleme yoluyla yapılan 10.000 çekilişten elde edilir. Hiçbir testte, çekilişlerden elde edilen tahminlerin hiçbiri sıfıra ulaşmadı.
- **F28** (critical, segment 93): “Doların yakın eksi beklenen sayımı” does not identify what was counted or that 55,4 million and about 1,7 million are differences between observed and expected counts.  
  Proposed fix: Dolar için, yuvarlak değerlere yakın gözlenen tutarların sayısıyla beklenen sayı arasındaki fark, en küçük tutar aralığında 55,4 milyon, diğer üç aralıkta toplam yaklaşık 1,7 milyondur.
- **F29** (major, segment 94): “Tek bir yıl değildir” says that the subject is not a year, rather than that the observed pattern was not confined to one year.  
  Proposed fix: <strong>Örüntü tek bir yılla sınırlı değildi.</strong>
- **F30** (major, segment 95): “Destekleyici kanıt” can read as supporting proof. This section presents supporting findings, including descriptive comparisons that do not establish the result on their own.  
  Proposed fix: Destekleyici bulgular
- **F31** (critical, segment 97): In “tahmini 16 plasebonun hepsinin üzerindeyse ve en az 0,1 puansa”, it is unclear whether the 0,1 threshold applies to the estimate or to the margin by which it beats the placebos. It applies to the estimate itself.  
  Proposed fix: İkincil bir sonuç ancak aralığının tamamı sıfırın üzerindeyse ve tahmini hem 16 plasebo sonucunun her birinden yüksek hem de en az 0,1 yüzde puan ise imza sayılır.
- **F32** (critical, segment 102): “Aynı büyüklükte” restricts the count to exact ties. The column counts placebo estimates that are at least as large as the currency estimate.  
  Proposed fix: Para biriminin tahminine eşit veya ondan büyük plasebo tahminlerinin sayısı
- **F33** (critical, segment 107): “Okunmadı” says the result was not read. The result is shown but was not interpreted.  
  Proposed fix: yorumlanmadı
- **F34** (critical, segment 119): “Üst sınır alt sınırın üzerinde” sounds like a comparison between the two bounds of the same interval. The upper bound is being compared with the minimum threshold for a signature.  
  Proposed fix: saptanmadı (aralığın üst sınırı imza eşiğinin üzerinde)
- **F35** (critical, segment 131): “Üst sınır alt sınırın üzerinde” again recasts the signature threshold as if it were the lower bound of the interval.  
  Proposed fix: saptanmadı (aralığın üst sınırı imza eşiğinin üzerinde)
- **F36** (major, segment 136): “Aralarında düzeltme yapılmaz” can be read as saying that the table entries are not edited. The qualification is that no statistical correction was made across those comparisons.  
  Proposed fix: Çalışma bu sonuçları betimleyici olarak verir; bu karşılaştırmalar için çoklu test düzeltmesi uygulanmamıştır.
- **F37** (critical, segment 137): “Doların … %2,57’si” makes the number sound like a share of dollars rather than the estimated excess. “3’ü onun kadar büyüktür” reads as three exact ties rather than three placebo estimates at least as high as the yuan estimate.  
  Proposed fix: 2023 ile 2026 arasında dolar için ölçülen %2,57’lik fazlalık, euro için ölçülen %0,19’luk fazlalığın 13 katından fazladır. Euro, kendine ait bir örüntü gösteren tek diğer para birimidir; bu örüntü küçüktür. Yuanın aralığı sıfırın üzerindedir, ancak 16 plasebo tahmininden 3’ü yuan tahminine eşit veya ondan yüksektir. Bu nedenle yuan için örüntü saptanmadığı sonucuna varılır.
- **F38** (critical, segment 138): “6 ardışık aylık blokları” can mean six consecutive month-long blocks. The check resamples blocks that each contain six consecutive months.  
  Proposed fix: Her biri 6 ardışık aydan oluşan bloklar yeniden örneklendiğinde H1 aralığı 2,47 ila 3,01 yüzde puana genişler ve hiçbir çekiliş sıfıra ulaşmaz.
- **F39** (critical, segment 138): “Tüm günleri çıkarmanın” can mean excluding every day in the dataset. The limitation concerns excluding each of the flagged days in its entirety.  
  Proposed fix: Çalışma, bu sonucu büyük tutarlardaki küçük fazlalığın bitcoin cinsinden yuvarlak tutarlardan kaynaklanmasıyla uyumlu bulur. Ancak işaretlenen günleri bütünüyle dışarıda bırakmanın bu açıklamanın doğru olup olmadığını belirlemeye yetmediğini belirtir.
- **F40** (critical, segment 141): “İki günlük sayım dosyası” can mean a count file covering two days. The command reads two published files containing daily counts.  
  Proposed fix: Bu komut, günlük sayımları içeren yayımlanmış iki dosyayı okur ve dondurulmuş analiz betiğini çalıştırır.
- **F41** (major, segment 142): “Yazdığı her dosya” makes the log sound like the file producer. “Çıktılar klasörü” also translates the folder name instead of preserving “outputs”.  
  Proposed fix: Yeniden çalıştırma günlüğü, analiz sırasında üretilen her dosyanın paketin outputs klasöründeki yayımlanmış karşılığıyla karşılaştırıldığını kaydeder.
- **F42** (major, segment 143): “Sağlama toplamı listesi geçti” obscures that the check passed for each listed line. “Protokol manifestosu” again names a declaration instead of the technical record whose timestamp was not checked.  
  Proposed fix: <strong>Paket bütünlüğü.</strong> Paketin sağlama toplamı listesindeki 42 satırın 42’si de kontrolden geçti (24 Aralık 2026’da yeniden kontrol edildi; pakete bir tanımlar notu eklenmeden önce tutulan 22 Aralık tarihli yeniden çalıştırma günlüğünde bu sayı 41’di). Sağlama toplamı listesinin imzasını veya protokole ait kayıt listesinin zaman damgası kaydını kontrol etmedik; yukarıdaki zaman damgası tarihi, çalışmada bildirilen tarihtir.
- **F43** (critical, segment 144): “Zincirden bağımsız bir yeniden kurulum değildir” reverses the relationship: it denies a rebuild independent of the chain, whereas the English denies an independent rebuild starting from chain data.  
  Proposed fix: <strong>Bunun ne olmadığı.</strong> Bu, doğrudan zincir verilerini temel alan bağımsız bir yeniden üretim değildir. Paket, analizin günlük sayımlardan yeniden üretilmesini sağlar; yaklaşık 996 milyon işlemin zincirden okunması aşamasını yeniden üretmeyi sağlamaz.
- **F44** (major, segment 144): “Veri çıktılarını” again promises data outputs rather than the data extracts delivered with the report.  
  Proposed fix: Bir müşteri projesinde kodu ve kaynak verilerden alınan dökümleri raporla birlikte teslim eder, blokzincirin hangi soruları yanıtlayamadığını açıkça belirtiriz.
- **F45** (critical, segment 145): “Yüzde dörtte biri” does not clearly express a quarter of one percent. “Kayacağını” also turns the hypothetical change into a future shift, although the bands were not recomputed.  
  Proposed fix: Doğrudan yüzdelere dayanan bantlar yeniden hesaplanmadı. Çalışmaya göre, bantlar bu şekilde hesaplansaydı dış sınırlar yuvarlak tutarın en fazla yüzde birinin dörtte biri kadar kayardı.
- **F46** (major, segment 146): “Bu kanıtın söyleyemediği” can imply proof where the heading describes the limits of the evidence.  
  Proposed fix: 6. Bu çalışmanın dayanağına bakarak neleri söyleyemeyiz?
- **F47** (major, segment 147): “Dolar faturalarını çeviren” can mean translating the invoice documents. The service converts the amounts invoiced in dollars.  
  Proposed fix: Bir kişi, bir cüzdanın varsayılan ayarı veya dolar cinsinden fatura tutarlarını dönüştüren bir ödeme hizmeti, kullanılan birimi belirleyebilir.
- **F48** (critical, segment 148): “Mal ve hizmetlerin” adds services to a limitation that names goods only.  
  Proposed fix: İnsanların nerede yaşadığını, hangi para birimini esas alarak düşündüğünü veya malların hangi para birimiyle fiyatlandırıldığını.
- **F49** (critical, segment 152): “Sınayacak olan” makes a proposed way to test the finding sound like a future test. The English is conditional.  
  Proposed fix: 7. Bunu daha ayrıntılı sınamak için ne gerekirdi?
- **F50** (critical, segment 153): “Karşılaştırılmasını gerektirir” replaces the conditional “would take” with a categorical statement.  
  Proposed fix: Bu iki etkiyi birbirinden ayırmak için varsayılan para birimleri farklı olan cüzdanlardan gelen tutarları karşılaştırmak gerekirdi. Böyle bir karşılaştırmada bile cüzdanların varsayılan ayarlarıyla birlikte kullanıcıları ve hizmetleri de farklı olurdu.
- **F51** (critical, segment 154): “Yardımcı olur” states a benefit that the English makes conditional. “Ödeme hizmetlerinden ne kadarının geldiği” also leaves it unclear that the question concerns how much of the pattern comes from those services.  
  Proposed fix: Burada ele alınan soru için daha küçük bir adım da yardımcı olurdu. Çalışmanın daha sonra sınamak üzere sıraladığı sorular şunlardır: Yuvarlak dolar tutarları dolar kurundaki dalgalanmaları izliyor mu? Örüntünün ne kadarı, dolar cinsinden fatura tutarlarını dönüştüren ödeme hizmetlerinden kaynaklanıyor?
- **F52** (critical, segment 158): “Şans düzeyi” does not clearly identify the level expected by chance. In this statistical context, “düzgün dağıldığını” can imply a uniform distribution, which is stronger than the assumption that the distribution varies smoothly near round values.  
  Proposed fix: Rastlantı sonucu beklenen düzey, her yuvarlak değerin hemen yakınındaki tutarlardan tahmin edilir. Bu tahmin, tutarların dağılımının o ölçekte ani değişimler göstermediğini varsayar. Bu varsayım geçerli olmasaydı fazlalık tahmini sapardı.
- **F53** (major, segment 159): “Harici incelemeleri AI incelemeleriydi” does not use the fixed disclosure term “harici yapay zekâ incelemesi”. “Buradaki kanıt” can also read as proof rather than as the basis for this sample report.  
  Proposed fix: Çalışma harici yapay zekâ incelemelerinden geçti; bunlar hakem değerlendirmesi değildi. Protokolü ve analizi, bunları bildiren aynı ekip yazdı. Bu rapor kendi çalışmamıza dayanır; gerçek bir müşteri için dayanak, müşterinin kendi kaynağı veya kamuya açık veriler olurdu.

## Could not verify

- The cited study’s published Turkish wording, if any, was not supplied, so the established rendering of its title, quoted finding sentence and outcome label could not be checked against that page.
- In segment 74, “per-output histograms” does not specify whether these are histograms based on individual outputs or separate histograms for each output. The material provided does not resolve the distinction.
