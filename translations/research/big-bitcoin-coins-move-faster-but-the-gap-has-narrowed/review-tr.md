# Translation review: /tr/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `0a45a76c673f00dd5754d721e4555ca95b1632300f67d514cc3000548d0f086b`; 40213 tokens in, 10618 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs clearer wording for the study’s main measure, several standalone chart texts, and the audit trail. It also needs to remove an added claim about which data were held out.

## Findings

- **F1** (major, segment 1): In a standalone title, “daha hızlı hareket ediyor” can sound like a claim about how quickly Bitcoin transfers go through. The study compares how frequently large and small pieces move.  
  Proposed fix: Büyük bitcoin parçaları küçüklerden daha sık hareket etti, ancak aradaki fark daraldı
- **F2** (major, segment 2): “Bitcoin koin boyutu” does not clearly name the size of an individual piece of bitcoin, and “54 katlık fark” leaves the quantities being compared implicit in a standalone description.  
  Proposed fix: Bir bitcoin parçasının büyüklüğü, ne sıklıkla hareket ettiğini öngörmeyi sağlar mı? 2014–2025 döneminde, elde tutulan miktara göre büyük parçalar küçüklerden çok daha sık harcandı. Büyüklerin küçük­lere oranı yaklaşık 54 kattan 2023–25'te 6,5 kata düştü.
- **F3** (major, segment 4): “Daha hızlı hareket ediyor” can be read as a claim about transfer speed rather than frequency of movement.  
  Proposed fix: Büyük bitcoin parçaları küçüklerden daha sık hareket etti, ancak aradaki fark daraldı
- **F4** (major, segment 13): “Şimdiye kadar geri dönüş yok” can mean that no reply has been received or that there is no way back. It does not name the earlier high spending rate. “Yılda 18 kez harcandı” can also sound like a count for a full year rather than a rate calculated from data through December 8.  
  Proposed fix: <b>Büyük bitcoin parçalarının harcanma sıklığı önceki yüksek düzeyine dönmedi:</b> 100 BTC veya üzerindeki parçalar için, 2026'nın 8 Aralık'a kadarki verilerinden hesaplanan yıllık hız 18'di. Bu, 2023–25'teki 17'ye yakın, 2020–22'deki 74'ün ise çok altında.
- **F5** (major, segment 20): “Nakit, büyük koinlerin sakin olanlar olacağını düşündürür” is a literal construction that obscures the cash analogy and the prediction that larger coins would move less often.  
  Proposed fix: Nakit para örneğine bakınca, büyük koinlerin daha seyrek hareket etmesi beklenebilir. Bu ölçüye göre durum böyle değildi. Verileri açmadan önce yazdığımız tahmin buydu ve tutmadı: koin ne kadar büyükse o kadar sık harcandı.
- **F6** (major, segment 21): “Güçlü bir boyut farkı” reads as a large difference in the sizes themselves, rather than a large difference in spending frequency by size.  
  Proposed fix: Her yıl büyük ve küçük koinlerin harcanma sıklığı arasında belirgin fark
- **F7** (major, segment 23): “Orta boyutlar yavaşladı” makes the sizes themselves the thing that slowed, rather than saying that medium-sized bitcoin pieces were spent less often.  
  Proposed fix: Yıl yıl: Orta büyüklükteki bitcoin parçaları daha seyrek harcandı, fark daraldı
- **F8** (major, segment 24): “Her koin boyutunun ... yılda kaç kez harcandığı” can be read as how many times a coin was spent. The chart displays a rate for each size group, based on bitcoin spent relative to bitcoin held.  
  Proposed fix: Her büyüklük grubunda bir yılda harcanan bitcoin miktarının elde tutulan miktara oranı: 2014–2025 ve 2026'nın 8 Aralık'a kadarki bölümü. Koyu hücreler daha yüksek oranları gösterir.
- **F9** (major, segment 54): In a standalone chart title, “Boyut farkı ... daraldı” says that the sizes got closer, not that the spending rates by size got closer.  
  Proposed fix: Bitcoin parçalarının harcanma sıklığı boyuta göre daha az farklılaştı: fark 2022'den sonra daraldı
- **F10** (major, segment 55): “Her koin boyutunun ... yılda kaç kez harcandığı” does not clearly distinguish a size group's turnover from the number of times a coin was spent.  
  Proposed fix: Üç dönemde, her büyüklük grubu için bir yılda harcanan bitcoin miktarının elde tutulan miktara oranı
- **F11** (major, segment 79): “Yeniden harcamaların ani artışı” can sound like the same coin was spent repeatedly. Here the burst was in very large coins being spent shortly after creation.  
  Proposed fix: En büyük bitcoin parçalarının oluşturulduktan kısa süre sonra harcanmasında ani artış
- **F12** (major, segment 96): “Devir hızları yakınsadı” uses a technical term for convergence where the English title plainly says the groups came closer together. It can suggest convergence to a common limit rather than a narrowing observed in the chart.  
  Proposed fix: Büyük ve küçük bitcoin parçalarının harcanma sıklıkları birbirine yaklaştı
- **F13** (major, segment 97): “Her koin boyutunun ... yılda kaç kez harcandığı” leaves it unclear whether the chart counts repeated spending of coins or shows a rate for each size group.  
  Proposed fix: Üç dönemde, her büyüklük grubu için bir yılda harcanan bitcoin miktarının elde tutulan miktara oranı
- **F14** (major, segment 107): “En büyük–en küçük oran” can be read as the ratio of the largest ratio to the smallest ratio, a separate statistic in the study. Here the comparison is between the fitted turnover rates for the largest and smallest size groups.  
  Proposed fix: Boyut gruplarına uydurulan doğruya göre, en büyük grubun devir hızının en küçük grubunkine oranı: 2014–19'da 54×, 2020–22'de 38×, 2023–25'te 6,5×.
- **F15** (major, segment 117): “En büyük–en küçük oran” does not say whether the endpoints are size groups or the largest and smallest ratios across periods.  
  Proposed fix: Boyut gruplarına uydurulan doğruya göre, en büyük grubun devir hızının en küçük grubunkine oranı: 54×, 38×, 6,5×.
- **F16** (critical, segment 125): “Yalnızca son dönem” adds an exclusivity claim. The English alt text says the 2026 data were held out until the test; it does not say here that only those data were held out.  
  Proposed fix: Teste kadar ayrı tutulan veriler, 2026'nın 8 Aralık'a kadarki bölümüne aitti.
- **F17** (critical, segment 128): “Yalnızca son dönem” adds an exclusivity claim that is absent from the English alt text.  
  Proposed fix: 2026'nın 8 Aralık'a kadarki verileri teste kadar ayrı tutuldu.
- **F18** (major, segment 146): “Çok büyük koinlerin ... harcandığı bir ani artış” makes the surge sound like an interval during which coins were spent, rather than a surge in spending those coins shortly after creation.  
  Proposed fix: En büyük koinlerin en hareketli olduğu dönemde, çok büyük koinlerin oluşturulduktan kısa süre sonra harcanmasında ani bir artış görüldü.
- **F19** (major, segment 153): “Bir paranın büyüklüğü” does not clearly refer to the amount in a single piece of money. “Banknot ne kadar büyükse” can be read as physical size, and “hareket eden bir koin, ... taşıması olabilir” equates the coin itself with the owner's action.  
  Proposed fix: Bitcoin kullanmıyorsanız, daha genel soru şudur: Tek bir para parçasının tutarı, onun biriktirildiğini mi yoksa harcandığını mı gösterir? <a href="https://www.ecb.europa.eu/pub/economic-bulletin/articles/2021/html/ecb.ebart202102_03~58cc4e1b97.en.html">Avrupa Merkez Bankası</a>, bir euro banknotunun nominal değeri ne kadar yüksekse değer saklama aracı olarak tutulma olasılığının da o kadar yüksek olduğunu buldu. Bitcoin'de bir koinin tutarı bu konuda pek az şey söyler ve bu ilişki zamanla değişmiştir. Koin banknot değildir: tutarı, gönderilen tutara ve para üstüne göre oluşur. Bir koinin hareket etmesi, sahibinin onu kendi cüzdanları arasında aktarmasından ibaret olabilir.
- **F20** (critical, segment 185): “1.000 sats veya daha büyük bantlarda” can make 1.000 sats a minimum band width. It is the minimum size of the outputs included in the tests.  
  Proposed fix: testler 2014–2025 döneminde, tutarı en az 1.000 sats olan çıktıların boyut bantları üzerinde yapıldı; 2026'nın 8 Aralık'a kadarki verileri ayrı tutuldu
- **F21** (major, segment 186): “Popülasyon örneklemesi belirsizliği” and “bağımsız örnekler” obscure the distinction between sensitivity to particular months and uncertainty from sampling a population.  
  Proposed fix: <b>Aralıklar nasıl okunur:</b> Aylık verilerin bloklar hâlinde yeniden örneklendiği bootstrap aralıkları (her dönem içinde 3 aylık bloklar, 1.000 yeniden örnekleme), rakamın belirli aylara ne kadar duyarlı olduğunu gösterir; bir popülasyondan örneklem almaktan doğan belirsizliği göstermez. Dönemler bağımsız örneklemler değil, tarihsel kesitlerdir; aralarındaki farklar gözlendiği biçimde bildirilir.
- **F22** (major, segment 239): “10.000 BTC veya daha büyük oluşturulmuş koinlerin harcanan miktar” is grammatically broken. It obscures both the criterion at creation and the distinction between the amount of bitcoin spent and the number of coins spent.  
  Proposed fix: Oluşturulduklarında tutarı en az 10.000 BTC olan koinlerden harcanan bitcoin miktarı her ay için kesin olarak bilinir; bu koinlerin stoku ise yalnızca belirli sınırlar içinde bilinir, çünkü blokzincirin tamamını kapsayan kayıtlar oluşturulma zamanını 1.000 blokluk aralıklar, harcanma zamanını ise aylar düzeyinde gösterir.
- **F23** (major, segment 247): “Bölümü, 2014–2025 boyunca, günde 144 bloğa bölünür” leaves the period dangling and makes the age formula hard to follow. The years define which spend observations enter the average; 144 blocks per day is the conversion to days.  
  Proposed fix: <b>Harcandığı andaki ortalama yaş A:</b> 2014–2025'te harcanan koinlerin blok cinsinden toplam yaşı, harcanan koin sayısına bölünür. Sonuç, günde 144 blok üzerinden gün cinsine çevrilir.
- **F24** (major, segment 297): “Koin boyutuna göre her koin boyutu için o boyutun stokuna göre ... devir hızı ölçen bir çalışma” is difficult to parse and shifts the claim from finding no such measurement in the reviewed work to finding no study that measures it.  
  Proposed fix: İncelediğimiz çalışmalarda, Bitcoin'in tarihi boyunca her koin boyutu grubunun devir hızını kendi stokuna göre hesaplayan bir ölçüm bulamadık.
- **F25** (critical, segment 298): “Ücretli erişimli panolar aranmadı” can mean the authors did not look for those dashboards. The stated limitation is that the contents of paywalled dashboards were not searched.  
  Proposed fix: Bir arama kaydı, karşılaştırılabilir hiçbir çalışmanın bulunmadığını kanıtlamaz; ücretli erişim gerektiren panoların içerikleri taranmadı.
- **F26** (major, segment 303): “P09 protokolü ... zaman damgası vuruldu” lacks the dative object needed to identify what received the timestamp. This leaves the protocol and the scan batch as possible readings.  
  Proposed fix: P09 protokolü scan-2 veri grubuyla birlikte donduruldu ve veriler açılmadan önce protokole Bitcoin üzerinde zaman damgası vuruldu.
- **F27** (critical, segment 306): “H1 ve H2 desteklenmedi, ters yönde” does not say what went in the opposite direction. The observed results went in the opposite direction from the predictions, not merely against one another.  
  Proposed fix: Tamamlandı (10 Aralık 2026): T0 geçildi; H1 ve H2 desteklenmedi, sonuçlar tahminlerin tersi yöndeydi.

## Could not verify

- The rendered charts and page were not supplied, so label placement and the presentation of captions and alt text in the published layout could not be checked.
