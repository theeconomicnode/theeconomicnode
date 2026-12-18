# Translation review: /tr/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `db3e766086756320f7be506cfbaee857e8df4e57390676ee3c6230740b5186cc`; 40214 tokens in, 13047 out; about $0.11.

## Verdict

Only after the fixes below. The Turkish blurs what several percentages measure, makes some pooled results sound like daily results, and changes qualifications that matter to the study’s interpretation.

## Findings

- **F1** (critical, segment 11): “Yıllık dolar payı” does not say what the 1.7%–5.1% range measures: the share of the same small recorded amounts that were round in dollars, not the share denominated in dollars.  
  Proposed fix: Dolar cinsinden yuvarlak olanların yıllık payı %1,7 ile %5,1 arasında seyretti; ortalaması 2015–19'dakinden biraz daha yüksekti.
- **F2** (critical, segment 12): “%3,9'u dolar cinsinden” drops “round,” making 3.9% sound like a share of dollar-denominated amounts.  
  Proposed fix: <b>Küçük tutarların durumu, 2025:</b> Tutarların %3,9'u dolar cinsinden yuvarlaktı; %2,0'ı 10.000 sats'ın tam katıydı. 1.000 sats'ın katları da sayıldığında %5,6'sı bitcoin cinsinden yuvarlaktı.
- **F3** (critical, segment 13): After the statement about bitcoin rounding, “%10,9'a karşılık %0,4” can attach the second figure to bitcoin. The English assigns 10.9% to bitcoin and 0.4% to dollars.  
  Proposed fix: <b>Basit işlemlerde kaydedilen büyük tutarlar (10.000 $ üstü), 2025:</b> Bitcoin cinsinden yuvarlak olanların payı %10,9, dolar cinsinden yuvarlak olanların payı ise %0,4'tü.
- **F4** (major, segment 31): “İnsanların hangi parayla saydığı” reads as counting with some money, rather than reckoning amounts in a particular currency.  
  Proposed fix: Zincir, insanların tutarları hangi para birimi üzerinden hesapladığına dair gerçek ama kırılgan kanıt sunar; öne çıkarılan tek bir sayı, yanıtın tanımlara ne kadar bağlı olduğunu gizleyebilir.
- **F5** (critical, segment 34): “En çok iki mekanizma önem taşır” can mean that at most two mechanisms matter. The English identifies the two most important mechanisms without ruling out others.  
  Proposed fix: Bu mekanizmaların en önemlileri şu ikisidir.
- **F6** (critical, segment 37): “İki kontrol bunları birbirinden ayırt eder” states the distinction categorically, while “karşılaştırma tekrarlanır” reads as a procedure already in use. The English is setting out how the mechanisms would be distinguished.  
  Proposed fix: Bu iki mekanizmayı birbirinden ayırt etmek için iki kontrol yapılabilir. Tespit etkisini sınamak için karşılaştırmayı, fiyatın daha az oynadığı ve dolar cinsinden yuvarlak tutarların daha azının gözden kaçtığı sakin günlerde tekrarlamak gerekir; bu günlerde de bazı tutarlar gözden kaçabilir.
- **F7** (critical, segment 58): “Yuvarlama … fiyatları … ya da bir parasal aşamayı belirlemez” can be read as saying that rounding does not determine prices or monetary stages. The English states a limitation on what can be inferred from observed roundness.  
  Proposed fix: Bu açıklama, çalışmanın sınayamayacağı bir fikirdir: tutarların yuvarlaklığına bakarak fiyatları, herhangi birinin hangi para birimi cinsinden düşündüğünü veya paranın hangi aşamada olduğunu saptayamayız.
- **F8** (major, segment 63): “Dolar girişli bir cüzdan” can mean a wallet that accepts dollar deposits. The English refers to the currency in which the user can enter an amount.  
  Proposed fix: Yuvarlak bir 50 $ tutarı, birinin 50 $'lık bitcoin satın almasından veya tutarın bir cüzdana dolar cinsinden girilmesinden kaynaklanıyor olabilir; 50 $'lık bir fiyatı yansıtması gerekmez.
- **F9** (major, segment 65): “2023–24 ise ayırt edilemeyecek kadar yakındı” makes the years, rather than the two shares in those years, the things that were too close to distinguish.  
  Proposed fix: Sakin günlerde dolar 2020–22'de de öndeydi; 2023–24'te ise paylar birbirine o kadar yakındı ki hangisinin önde olduğu belirlenemedi.
- **F10** (major, segment 70): “2023–24 ayırt edilemeyecek kadar yakındı” does not identify the comparison that was too close to call.  
  Proposed fix: Sakin günlerde dolar daha önce, 2020–22'de öndeydi. Ancak 2023–24'te iki pay birbirine o kadar yakındı ki hangisinin önde olduğu belirlenemedi. Bu nedenle önceden belirlediğimiz kurala göre kalıcı üstünlük 2025'te başladı.
- **F11** (major, segment 83): “İnsanların fiyatlama yaptığı gündelik bir para” does not explicitly say that the prices are set in bitcoin. “Bitcoin cinsinden saymadığını” also leaves unclear that the second claim is about the unit people use to reckon amounts.  
  Proposed fix: Bitcoin'in gündelik bir para hâline geldiğini ve insanların fiyatları bitcoin cinsinden belirlediğini duyarsanız, Bitcoin'in kendi defteri bu iddiayı desteklemez. Küçük zincir üstü tutarlar bitcoin cinsinden nadiren yuvarlaktır ve on yıl öncesine göre daha da nadirdir. Hiç kimsenin tutarları bitcoin cinsinden hesaplamadığını duyarsanız, bu iddia da fazla ileri gider: daha ince 1.000 sats ölçütüne göre, bitcoin cinsinden yuvarlak tutarlar hâlâ dolar cinsinden yuvarlak tutarlardan fazladır.
- **F12** (major, segment 94): “İki yönde de fiyatlamanın kanıtı” is unclear about what the two alternatives are. The limitation concerns pricing in either currency, not the direction of a price movement.  
  Proposed fix: Bu nedenle bu sonucu, fiyatların bitcoin ya da dolar cinsinden belirlendiğine dair bir kanıt olarak yorumlamıyoruz.
- **F13** (major, segment 106): “Ayrıca varsa bir düzeltme bildirimi” leaves it unclear whether every correction generates a notice. The English promises a notice of any correction.  
  Proposed fix: Yalnızca yeni yayın olan haftalarda haftada bir e-posta göndeririz. Her düzeltme için ayrıca bir bildirim göndeririz.
- **F14** (critical, segment 117): “2015 spam ayları çıkarıldığında ve karşılaştırma 2016'da başladığında da” can describe a single check applying both conditions. The finding holds under each check separately.  
  Proposed fix: 1.000 sats payı 2015–19'dan 2022–26'ya düştü. Düşüş, 2015'teki spam ayları çıkarıldığında da, karşılaştırma 2016'da başlatıldığında da geçerliydi.
- **F15** (critical, segment 126): “Çıkarıldığında ve karşılaştırma 2016'da başladığında da” can make the two robustness checks sound like a single combined check.  
  Proposed fix: Düşüş, Temmuz–Eylül 2015'teki spam ayları çıkarıldığında da, karşılaştırma 2016'da başlatıldığında da geçerlidir.
- **F16** (critical, segment 128): “İlk kez 2025'te öne geçer” makes 2025 the first lead ever, contradicting the earlier leads in the same sentence. The English shorthand “first lead” refers to the start of the lasting lead, as defined elsewhere on the page.  
  Proposed fix: Doların her yıl önde kaldığı dönem, hem tüm günler birlikte alındığında hem de yalnızca sakin günler alındığında 2025'te başlar. Yalnızca sakin günler alındığında dolar 2020–22'de de öndeydi; 2023–24'te ise hangisinin önde olduğu belirlenemedi.
- **F17** (major, segment 140): “Günlük ABD doları kapanış fiyatı” can mean the closing price of the US dollar itself. The study uses Bitcoin’s closing price expressed in US dollars.  
  Proposed fix: <a href="https://bitview.space">Bitview</a>'in ABD doları cinsinden günlük Bitcoin kapanış fiyatı (bitview.space); her UTC günü için bir fiyat kullanıldı. İki taramada da aynı dosya (SHA-256 <code>95c8d6aa…ca75</code>) kullanıldı ve fiyatlar blok zamanına göre eşleştirildi. Sakin günler, ikinci bir kaynak olan <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD'nin günlük en yüksek ve en düşük fiyatlarına göre sınıflandırılır
- **F18** (critical, segment 149): “10.000 sats'ın bir katı” can mean exactly one times 10,000 sats. The bitcoin test accepts any exact multiple of 10,000 sats.  
  Proposed fix: Bitcoin testi mutlaktır: tutarın 10.000 sats'ın tam katı olması gerekir.
- **F19** (major, segment 151): “Fiat girişli cüzdanlar” suggests wallets funded with fiat, not wallets that let users enter an amount in fiat. “Hiçbir fiyat olmadan” also suggests there is no exchange price at all, rather than that the output need not represent a price.  
  Proposed fix: Tutarların itibari para cinsinden girilebildiği cüzdanlar ve "X $'lık bitcoin al" türü çekimler, bir fiyatı yansıtmayan, dolar cinsinden yuvarlak çıktılar oluşturur.
- **F20** (major, segment 153): “İnsanların nasıl saydığına dair yerleşik bir gerçek” is unclear about the claim being qualified: the measured lead does not settle which currency people reckon amounts in.  
  Proposed fix: Bu nedenle 1.000 sats sonucunu ana sonucun yanında veriyor ve doların önde olmasını, insanların tutarları hangi para birimi üzerinden hesapladığına dair kesin bir olgu değil, ölçümde görülen bir örüntü olarak tanımlıyoruz.
- **F21** (major, segment 164): “Bloklarda Bitcoin üzerinde zaman damgasıyla kaydedildi” can mean that the protocol documents themselves were recorded in the blocks. The English says the documents were timestamped there.  
  Proposed fix: İkinci taramanın çıktıları açılmadan önce doğrulama protokolüne ve değişikliğine Bitcoin üzerinde sırasıyla 979.441 (9 Aralık 2026, 15:59 UTC) ve 979.463 (19:38 UTC) numaralı bloklarda zaman damgası vuruldu.
- **F22** (critical, segment 194): “Birbirinin yaklaşık %3'ü içinde” can be read as one price being around 3% of the other. The criterion is that the daily high and low differ by no more than about 3%.  
  Proposed fix: Burada sakin gün, bitcoin'in günlük en yüksek ve en düşük fiyatı arasındaki farkın (<a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> XBTUSD) yaklaşık %3'ü aşmadığı gündür.
- **F23** (major, segment 194): “Küçük basit çıktı karşılaştırması” treats “simple” as a class of output. It is the transaction that is classified as simple.  
  Proposed fix: Tablo, basit işlemlerdeki küçük çıktıların karşılaştırmasını yalnızca sakin günleri kullanarak yineler
- **F24** (critical, segment 242): “Tüm günlerde bitcoin önde” reads as bitcoin leading on each day. The comparison is between annual shares calculated with all days pooled and annual shares calculated with only calm days.  
  Proposed fix: Dondurulmuş kurala göre doların her yıl önde kaldığı dönem, yalnızca sakin günler alındığında da tüm günler birlikte alındığında da 2025'te başlar (değişiklikteki C1 sınıfı). … 2020'de yalnızca sakin günler alındığında dolar, tüm günler birlikte alındığında ise bitcoin öndedir.
- **F25** (major, segment 243): “Bu seçim … sabitlendi ve günlüğe işlendi” omits the code commit that documents the choice made before the run. That distinction matters because the choice is not in the frozen protocol text.  
  Proposed fix: Bu tercih, çalıştırmadan önce kodun sürüm kaydına işlendi ve günlüğe kaydedildi, ancak dondurulmuş metinde yer almıyor.
- **F26** (critical, segment 243): “Sonraki her yılda 2025'ten itibaren ilk kez öne geçer” makes the timing of the lasting lead unclear. “Tüm günlerde” can also turn the pooled comparison into a claim about each day.  
  Proposed fix: Birleştirmeler dışındaki tüm işlem biçimleri birlikte ele alındığında, doların her yıl önde kaldığı dönem 2025'te başlar. Bu sonuç hem tüm günler birlikte alındığında (dolar %3,66; bitcoin %2,34) hem de yalnızca sakin günler alındığında (dolar %4,74; bitcoin %2,30) geçerlidir. Bileşim uyarısı hiçbir yılda tetiklenmez.
- **F27** (major, segment 264): “Tam satoshi'ye kadar yazılanlar” can sound like amounts written as whole satoshis. The cited finding concerns the share written out to the satoshi digit.  
  Proposed fix: Satoshi basamağına kadar yazılan çıktıların payı 2012'de yaklaşık %40'tan son yıllarda %70'in üzerine çıktı (tüm yıllar birlikte alındığında %60,1). Tam bitcoin tutarlarının çıktılar içindeki payı ise 2012'de yaklaşık %10'dan 2019'dan itibaren yaklaşık %0,6'ya düştü.
- **F28** (major, segment 266): “Belirli bir dolar tutarının borsa çekimi” can mean a withdrawal of actual dollars. The alternative explanation is a bitcoin withdrawal whose amount was set in dollars.  
  Proposed fix: Bu, sayfada zaten yer alan bir uyarıyı destekler: bir çıktı bir ödeme değildir ve dolar cinsinden yuvarlak küçük bir tutar, bir fiyatı değil, dolar cinsinden belirli bir tutar girilerek borsadan yapılan bir bitcoin çekimini yansıtıyor olabilir.
- **F29** (critical, segment 267): “Hem tüm günlerde hem sakin günlerde” can imply that the dollar share was higher on every individual day. The result is for two pooled sets of days.  
  Proposed fix: Basit işlemlerdeki küçük çıktılar arasında, 2025'te ve 2026'nın incelenen bölümünde, hem tüm günler birlikte alındığında hem de yalnızca sakin günler alındığında, dolar cinsinden yuvarlak tutarların net payı 10.000 sats ölçütüne göre hesaplanan paydan yüksektir, ancak 1.000 sats ölçütüne göre hesaplanan payı aşmaz.
- **F30** (major, segment 276): “Bitcoin üzerinde zaman damgasıyla kaydedildi” can imply the documents were stored on Bitcoin rather than timestamped there.  
  Proposed fix: Doğrulama protokolüne ve değişikliğine Bitcoin üzerinde zaman damgası vuruldu

## Could not verify

- The rendered charts and the contents of linked protocols, logs, review files, and archives were not supplied. Only the provided text, tags, and link targets could be compared.
