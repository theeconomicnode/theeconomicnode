# Translation review: /tr/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `627943bd82f303be238f4ede087cbca4b7b8d985f3099bc1f8fb95b2fe8f18c9`; 39046 tokens in, 16089 out; about $0.12.

## Verdict

Only after the fixes below. Several passages change what is being measured, how strongly a result is supported, or what the correction and review records establish. The Turkish also needs to preserve the fixed unit labels and distinguish additive rate differences from relative changes.

## Findings

- **F1** (major, segment 1): “Küçük coin'ler” drops “bitcoin” from the subject of the standalone title; “bitcoin bütünü” does not clearly express the aggregate comparison.  
  Proposed fix: Küçük bitcoin coin'leri daha çok hareket ediyor; bitcoin genelinde ise hareket daha az
- **F2** (critical, segment 2): “Ne kadarı yaşlanmadan, çözülmemiş” leaves the attribution unclear: “yaşlanmadan” can also mean “without aging.” The unresolved question is how much of the aggregate decline is due solely to aging.  
  Proposed fix: Küçük bitcoin coin'leri (0,01 BTC'nin altındakiler), 2013–16'da aynı yaştaki coin'lerin harcandığından daha sık harcanıyor. Bitcoin genelinde harcama azaldı; bu azalmanın ne kadarının yalnızca coin'lerin yaşlanmasından kaynaklandığı henüz belirlenemedi.
- **F3** (major, segment 3): “Son düzeltme” labels the date as the last correction rather than the last revision, although the log distinguishes corrections from other revisions.  
  Proposed fix: Son güncelleme: 17 Aralık 2026
- **F4** (major, segment 4): “Küçük coin'ler” drops the explicit Bitcoin qualifier, and “bitcoin bütünü” obscures the contrast with aggregate movement.  
  Proposed fix: Küçük bitcoin coin'leri daha çok hareket ediyor; bitcoin genelinde ise hareket daha az
- **F5** (major, segment 11): “1.000 sat ile 0,01 BTC'nin altı arasındaki” changes the fixed unit label “sats” and makes the two endpoints harder to parse.  
  Proposed fix: tutarı en az 1.000 sats olan ancak 0,01 BTC'nin altında kalan coin'ler
- **F6** (critical, segment 13): “Açıklar” makes the counterfactual “would explain” a direct assertion.  
  Proposed fix: Yalnızca coin'lerin yaşlanması hesaba katılsaydı, bu, yavaşlamanın yaklaşık yarısını açıklardı; ancak tahmin aralığı %39 ile %96 arasında.
- **F7** (critical, segment 20): “Bu coin'lerin onda birine” and “bunların %40'ına” can be read as fractions of the number of coins. Both refer to their total bitcoin value.  
  Proposed fix: Örneğin çeyrek boyunca bu coin'lerin toplam bitcoin değerinin onda biri harcanırsa yıllık oran 0,4 olur. Bu hızda, bir yılda bu toplam değerin %40'ına denk gelen miktarda bitcoin harcanmış olurdu.
- **F8** (major, segment 20): The inclusion threshold uses “1.000 sat,” not the fixed “1.000 sats.” The singular “sat” in the explanatory parenthesis should remain singular.  
  Proposed fix: Bitcoin'in başlangıcından beri tutarı en az 1.000 sats olan her coin'i kapsıyoruz (bir sat, bir bitcoin'in yüz milyonda biridir).
- **F9** (critical, segment 23): “0,01 ile 1 BTC'nin altı arasındaki” does not clearly state the inclusive lower bound and exclusive upper bound of the middle size class.  
  Proposed fix: tutarı en az 0,01 BTC olan ancak 1 BTC'nin altında kalan coin'ler
- **F10** (critical, segment 25): “2013–16 coin'leri” can mean coins created in 2013–16. The comparison is with coins observed at the same age during that period.  
  Proposed fix: 2013–16 döneminde aynı yaşta olan coin'lere kıyasla coin başına yıllık ek harcama sayısı; coin büyüklüğüne göre, 2014–2026
- **F11** (critical, segment 38): “Diğer ikisinden büyük olan” identifies the physically larger size class. The benchmark is the higher of the two comparison classes' residuals, as specified in segment 204.  
  Proposed fix: küçük coin'lerin yıllık artığı, diğer iki büyüklük sınıfının artıklarından yüksek olanı +0,22 aşıyor; aralık +0,14 ile +0,33
- **F12** (major, segment 38): “Dört çeyreklik çalıştırmalar” can mean that the whole test was run over four quarters. The sensitivity check changes the length of the blocks used to calculate the interval.  
  Proposed fix: Aralığı iki çeyreklik bloklar yerine dört çeyreklik bloklarla hesaplasaydık alt sınır 0,042 olurdu ve sonuç belirsiz kalırdı.
- **F13** (major, segment 42): “Bitcoin'in yaş gruplarına göre” leaves the age groups attached to Bitcoin rather than to the coins holding it.  
  Proposed fix: Coin'lerin yaş gruplarına göre tutulan bitcoin payı, 2012–2026
- **F14** (major, segment 43): “1.000 sat” changes the fixed unit label in the chart's inclusion threshold.  
  Proposed fix: tutarı en az 1.000 sats olan ve her çeyreğin başında sayıma alınan
- **F15** (major, segment 51): “1.000 sat” changes the fixed unit label in the chart's inclusion threshold.  
  Proposed fix: tutarı en az 1.000 sats olan ve her çeyreğin başında sayıma alınan
- **F16** (critical, segment 63): “Bu coin'lerin payı olarak” does not identify the denominator as the total bitcoin held in those same coins.  
  Proposed fix: Mevcut coin'lerden her yıl harcanan bitcoin'in bu coin'lerdeki toplam bitcoin'e oranı, 2012–2026
- **F17** (major, segment 64): “Gerçek değer hızı” can be read as how quickly the coins' value changes. This line measures observed spending velocity by value.  
  Proposed fix: mevcut coin'lerin değer bazında gözlenen harcama hızı yaklaşık 0,99'dan (2016–17) 0,63'e (2023–25) düşüyor
- **F18** (major, segment 69): “Gerçek değer hızı” does not identify the observed measure as a spending rate.  
  Proposed fix: mevcut coin'lerin değer bazında gözlenen harcama hızı yaklaşık 0,99'dan (2016–17) 0,63'e (2023–25) düşüyor
- **F19** (critical, segment 82): “Yavaşlama, ... oranıdır” identifies the slowdown as the spending ratio itself, not the decline in that ratio. The reported ranges are shares of the decline.  
  Proposed fix: Buradaki yavaşlama, mevcut coin'lerden her yıl harcanan bitcoin'in bu coin'lerdeki toplam bitcoin'e oranındaki düşüştür.
- **F20** (critical, segment 88): “Yavaşlama, ... oranıdır” again makes the rate itself, rather than its decline, the quantity being explained.  
  Proposed fix: Buradaki yavaşlama, mevcut coin'lerden her yıl harcanan bitcoin'in bu coin'lerdeki toplam bitcoin'e oranındaki düşüştür.
- **F21** (major, segment 94): “Bunlar birbirinden pek farklı değil” suggests that the starting periods or size thresholds themselves barely differ. Segment 185 clarifies that changing the minimum size barely affects the results. The phrase “gruplandırmanın ana yolumuz için” also obscures which grouping the shaded band applies to.  
  Proposed fix: Her nokta bir çalıştırmayı gösterir (üç farklı başlangıç dönemi ve üç asgari coin büyüklüğü kullanılır; asgari büyüklük seçimi sonucu çok az değiştirir). Gölgeli bant, esas aldığımız yaş gruplamasında karşılaştırmaya hangi çeyreklerin dahil edildiğine göre tahminin aldığı değerlerin aralığını gösterir.
- **F22** (critical, segment 99): “Yaklaşık bir hafta içinde belirliyordu” can describe how long the procedure took. The week is the approximate precision of the creation dates.  
  Proposed fix: İlk çalıştırmada her coin'in oluşturulma zamanı ancak yaklaşık bir haftalık hassasiyetle belirleniyordu.
- **F23** (critical, segment 99): After “yavaşlamayı daha büyük,” the bare “yaklaşık dörtte üç” can be read as the size of the slowdown. It is the share attributed to older coins.  
  Proposed fix: Bu, yavaşlamayı olduğundan daha büyük, coin'lerin yaşlanmasına bağlanan payı da daha belirgin gösterdi: yavaşlamanın yaklaşık dörtte üçü.
- **F24** (critical, segment 100): “Bu, şimdiye kadar oluşturulmuş tüm bitcoin'den fazladır” attaches the issuance comparison to the 352.633 BTC error. The technical account in segments 178 and 228 identifies the inflated stock totals as what exceeded issuance.  
  Proposed fix: Dolayısıyla 2010'dan itibaren her toplam, artık var olmayan 352.633 bitcoin'i de içeriyor ve o tarihe kadar oluşturulmuş toplam bitcoin miktarını aşıyordu.
- **F25** (major, segment 127): “1.000 sat” changes the fixed unit label in a scope limitation.  
  Proposed fix: 1.000 sats tutarının altındaki coin'ler dışarıda bırakılmıştır
- **F26** (major, segment 131): “Kayıp coin'ler kimse seçmeden yaşlanır” does not say what no one chose. The point is that lost outputs age without a decision to keep holding them.  
  Proposed fix: Yavaşlamaya gelince, kayıp coin'ler kimse onları elinde tutmayı seçmese de yaşlanır.
- **F27** (critical, segment 134): “Örüntü tersine döndü” implies a reversal over time. The English contrasts the direction for small coins with the aggregate pattern.  
  Proposed fix: Sistemin bir bölümünde ise eğilim genel eğilimin tersineydi.
- **F28** (major, segment 136): “Coin'lerinin üzerinde oturduğunu” is a literal rendering of an idiom for continuing to hold. “Çözülmemiş bir yarıya” also obscures that about half is the estimate, while the result remains unresolved.  
  Proposed fix: Bitcoin'in daha az hareket etmesinin, sahiplerinin coin'lerini elinde tutmaya devam ettiğini gösterip göstermediğini sorarak başladık. İlk çalıştırma, yavaşlamanın büyük bölümünü coin'lerin yaşlanmasına bağladı. Her çeyreğin başında hangi coin'lerin var olduğunu tam olarak sayınca tahmini pay yaklaşık yarıya indi, ancak bu payın ne kadar olduğu belirsiz kaldı.
- **F29** (critical, segment 139): “Ücret koşulları bunların ne zaman hareket ettiğini değiştiriyor mu?” chooses a causal reading of the ambiguous English. On the temporal reading, the question is whether fee conditions change when small coins move, not whether fees cause their timing to change.  
  Proposed fix: Küçük coin'leri eskisinden daha sık hangi tür işlemler harcıyor ve bu coin'ler hareket ettiğinde ücret koşulları değişiyor mu?
- **F30** (critical, segment 143): “Çoğunluğu olarak kesinleşmiş değil” leaves unclear what remains unsettled: whether aging accounts for most of the slowdown.  
  Proposed fix: Mevcut bitcoin açısından coin'lerin yaşlanması yavaşlamanın bir kısmını açıklıyor, ancak çoğunu açıklayıp açıklamadığı belirsiz.
- **F31** (major, segment 149): “Artık ... tutmadığı” implies people previously held bitcoin longer and have ceased doing so. The question does not assume that history.  
  Proposed fix: Bu, insanların bitcoin'i daha uzun süre elinde tutmadığı anlamına mı geliyor?
- **F32** (critical, segment 152): “Yaklaşık bir hafta içinde belirliyordu” again makes the week sound like elapsed processing time rather than dating precision.  
  Proposed fix: İlk çalıştırmada coin'lerin oluşturulma zamanı ancak yaklaşık bir haftalık hassasiyetle belirleniyordu.
- **F33** (major, segment 159): “Ciro hızı” suggests commercial turnover rather than movement relative to stock. “Aynı yaşta küçük coin'lerin daha sık harcandığını” also leaves readers without the historical comparator and can suggest a comparison only with larger coins.  
  Proposed fix: O çalışma, devir hızını her coin büyüklüğü grubunun kendi stokuna göre ölçer; bu çalışma ise mevcut stokun yaş bileşimini her yaştaki harcamadan ayırır ve küçük coin'lerin geçmişte aynı yaşta olan coin'lere göre daha sık harcandığını ortaya koyar.
- **F34** (major, segment 167): The linked title of the project's own page is given only in Turkish, so the cited English title is missing.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results. [Testlerimizi sonuçlara bakmadan önce neden sabitliyoruz?]</a>
- **F35** (critical, segment 178): In “harcanan değerin 4 katı ÷ o değer,” “o değer” most readily refers to the amount spent. The denominator is the starting value of all eligible outputs in the age band.  
  Proposed fix: mevcut stokun harcama hızı her yaş grubu için çeyreklik verilerden hesaplanır: çeyrek başında var olan çıktılardan çeyrek içinde harcanan değerin 4 katı ÷ bu çıktıların çeyrek başındaki toplam değeri.
- **F36** (major, segment 178): “Kutu başlangıcı vekili” does not identify what was approximated, and “tam dosyalar” could mean complete rather than corrected quarter-start files. This obscures what changed in the rerun.  
  Proposed fix: İlk çalıştırmada oluşturulma zamanı olarak ilgili blok grubunun başlangıcı esas alındı. Harici inceleme (bulgu 11), bu yaklaşımın çeyrek başladıktan sonra oluşturulan çıktıları başlangıç stokuna dahil ettiğini gösterdi. Bu yaklaşık verilerin yerine, çeyrek başındaki stoku doğrudan belirleyen dosyalar kullanıldı.
- **F37** (major, segment 178): “F geç ÷ erken” does not clearly specify that the ratio divides the late-period F value by the early-period F value.  
  Proposed fix: H2: geç dönemin F değerinin erken dönemin F değerine oranı 0,82
- **F38** (critical, segment 178): “Diğer büyüklüklerden büyük olanla fark” makes the comparison depend on coin size rather than on the higher residual of the two other classes.  
  Proposed fix: 0,01 BTC'nin altındaki çıktıların artığı +0,18; diğer iki büyüklük sınıfının artıklarından yüksek olanıyla fark +0,22 (+0,14 ile +0,33)
- **F39** (major, segment 178): “1.000 sat” changes the fixed unit label in the protocol's eligibility rule.  
  Proposed fix: tutarı en az 1.000 sats olan çıktılar için
- **F40** (major, segment 180): “Değer hızındaki düşüş” and “sabit dağılımlı hız” leave the outcome open to being read as a change in value rather than a spending rate measured by value.  
  Proposed fix: yaşlanma, değer bazında harcama hızındaki düşüşün yaklaşık yarısını açıklıyor; aralık yarının epey altından epey üstüne uzanıyor; yaş dağılımı sabit tutulduğunda değer bazında harcama hızı yaklaşık %18 daha düşük, aralık %25 eşiğini kapsıyor
- **F41** (critical, segment 180): “Geçersiz kılındı” says the first run was invalidated. The English says the correction record superseded it and both were published.  
  Proposed fix: Blok grubu başlangıcına dayalı yaklaşık tarihlemenin kullanıldığı ilk çalıştırmanın yerini, çeyrek başındaki stoku doğrudan belirleyen verilere dayalı düzeltme kaydı aldı; ikisi de yayımlandı.
- **F42** (critical, segment 180): “Eşikler ... çıtalarına karşı belirlendi” makes the listed bars sound like separate comparators rather than the thresholds that were set.  
  Proposed fix: Protokolde de açıklandığı gibi, yaklaşık 0,7, 0,85 ve +0,18'lik keşif tahminleri görüldükten sonra eşikler sırasıyla 0,5, 0,75 ve +0,05 olarak belirlendi.
- **F43** (major, segment 181): The data-source label uses “full node” instead of the fixed Turkish “tam düğüm,” and the scope label changes “sats” to “sat.”  
  Proposed fix: Alan: Parasal yapı · Çalışma · Tutarı en az 1.000 sats olan her çıktı, 0 ile 979.718 arasındaki bloklar (9 Aralık 2026); 2012–2026 için üç aylık veriler; test dönemleri 2013–16 (temel dönem), 2016–17, 2023–25 · Veriler kendi tam düğümümüzden
- **F44** (major, segment 182): “Veriler her çıktıdır” obscures why the interval is not a sampling interval for outputs: the underlying data cover every output.  
  Proposed fix: Bu aralıklar, sonucun hangi çeyreklerin dahil edildiğine bağlı olarak nasıl değiştiğini gösterir; veri kümesi her çıktıyı kapsar.
- **F45** (critical, segment 183): “Her zaman yükseklik sırasında olmayan blok başlığı zamanları” is not clear enough to convey the validation limitation: header timestamps do not always increase with block height.  
  Proposed fix: Çeyrek sınırları blok başlıklarındaki zaman damgalarından belirlendi; bu zaman damgaları blok yüksekliği arttıkça her zaman ileri gitmez. Önceki çıktılar eksikse bunlar sayıma alınmaz.
- **F46** (major, segment 184): “Alternatif spesifikasyonlar ve aralıklar çalıştırmaya yeniydi, yeni tarihsel veri değildi” obscures the distinction between analyses new to the run and historical data that were not new.  
  Proposed fix: Bu çalıştırmada yeni olan, alternatif spesifikasyonlar ve aralıklardı; kullanılan tarihsel veriler yeni değildi.
- **F47** (major, segment 188): “Sınıflandırma ... sıralar” describes ranking or ordering, not assigning results to categories; “nitelediğinde” does not clearly convey later evidence qualifying a finding.  
  Proposed fix: Sınıflandırma, sonuçları önceden belirlenmiş kurallara göre kategorilere ayırır. Bir bulgunun durumu ancak sonraki kanıtlar bulguyu yeniden ortaya koyduğunda, geçerliliğini sınırlayan bir koşul gösterdiğinde veya bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F48** (critical, segment 189): “Yılda +0,18 kat daha sık” makes an additive annual difference sound like a relative multiplier. “Büyüklük sınıfından büyük olan” again selects by coin size instead of by the higher residual.  
  Proposed fix: 2023–25'te 0,01 BTC'nin altındaki çıktılar için yıllık harcama sıklığı, 2013–16'da aynı yaşta olan çıktılara kıyasla çıktı başına +0,18 daha yüksekti (+0,10 ile +0,28); diğer iki büyüklük sınıfının artıklarından yüksek olanıyla fark +0,22 idi (+0,14 ile +0,33).
- **F49** (critical, segment 191): “Değer hızı” omits spending, and “çıta ... çürütülmüyor” makes the threshold itself sound like the proposition being tested. The support criterion is not met, but the hypothesis is not contradicted.  
  Proposed fix: Yalnızca yaşlanmanın, değer bazında harcama hızının 2016–17'den 2023–25'e düşüşünde açıkladığı tahmini pay 0,54'tür (0,39–0,96). Destek eşiği (alt sınırın en az 0,5 olması) karşılanmıyor, ancak hipotez de çürütülmüyor. Tahmin, 27 spesifikasyonun 12'sinde yarı veya üzerindedir.
- **F50** (critical, segment 192): “Değer hızı” does not identify the spending measure, and “kanıtlanmıştır” turns failure to establish either result under the test into a statement about proof.  
  Proposed fix: 2013–16 yaş dağılımı sabit tutulduğunda, 2023–25'te değer bazında harcama hızı 2016–17 düzeyinin 0,82'sidir (0,68–0,99). Ne “önemli bir düşüş yok” (en az 0,75) ne de “önemli bir düşüş var” sonucuna varılabiliyor.
- **F51** (critical, segment 193): “Çıktıları tam çeyrek başlarında ... tarihlemek” suggests assigning outputs a creation date at quarter start. The correction instead determined which outputs already existed then. The sentence also attaches the drop from 0,74 to 0,54 to use of the proxy; the surrounding record pairs 0,74 with the proxy and 0,54 with the correction.  
  Proposed fix: Oluşturulma zamanı olarak ilgili 1.000 blokluk grubun başlangıcı alındığında yaşlanmaya bağlanan pay 0,74'tü (desteklendi); çeyrek başında hangi çıktıların var olduğu tam olarak belirlendiğinde pay 0,54'e indi (belirsiz kaldı). Dolayısıyla değere dayalı sonucun ekonomik yorumu bu ölçüm tercihine bağlıdır.
- **F52** (major, segment 197): “Kutu başlangıcı vekili” does not tell the reader which approximation the comparison column uses.  
  Proposed fix: İlk çalıştırma (blok grubu başlangıcına dayalı yaklaşık tarihleme)
- **F53** (critical, segment 198): “%95 alt sınır” does not clearly identify 95% as the interval level, and “değer hızı” does not name the spending measure.  
  Proposed fix: H1: değer bazında harcama hızının 2016–17 → 2023–25 düşüşünde yalnızca yaşlanmanın açıkladığı tahmini pay. %95'lik aralığın alt sınırı ≥ 0,5 ise desteklenir; üst sınırı &lt; 0,5 ise desteklenmez; aksi halde sonuç belirsizdir.
- **F54** (major, segment 201): “Sabit dağılımlı değer hızı” does not identify either the spending measure or which distribution is fixed.  
  Proposed fix: H2: yaş dağılımı sabit tutulduğunda değer bazında harcama hızlarının oranı, 2023–25 ÷ 2016–17.
- **F55** (major, segment 207): “Değer hızı” leaves the table's rate undefined; the parenthesis describes which outputs are included at quarter start, not dates assigned to outputs.  
  Proposed fix: Döneme göre değer bazında harcama hızı (çeyrek başındaki stok tam olarak belirlenerek)
- **F56** (major, segment 215): “İlk çalıştırmanın vekili altında” does not identify the method behind the older numbers, and “hızlı dönen çıktılar” can imply repeated spending of the same output.  
  Proposed fix: İlk çalıştırmada blok grubu başlangıcına dayalı yaklaşık tarihleme kullanıldığında aynı dönemler için değerler 1,85 ve 1,06 idi. Bu yöntem, her çeyreğin başlangıcından hemen sonra oluşturulup kısa sürede harcanan çıktıları dahil ederek düzeyi yaklaşık ikiye katladı.
- **F57** (major, segment 217): “1.000 sat; 10.000 sat” changes the fixed unit label for both nonzero size thresholds in the sensitivity grid.  
  Proposed fix: asgari büyüklük {1.000 sats; 10.000 sats; tüm çıktılar}
- **F58** (major, segment 219): “1.000 sat” changes the fixed unit label in the formal definition of an eligible output.  
  Proposed fix: <b>Çıktı ("coin"):</b> tutarı en az 1.000 sats olan bir işlem çıktısı; oluşturulmasından onu harcayan işleme kadar.
- **F59** (major, segment 220): “Oluşturma alt kutusunun ... başından” does not clearly identify the age origin as the start of the relevant subdivision of the creation-block group.  
  Proposed fix: <b>Yaş:</b> her çeyreğin başında, çıktının oluşturulduğu bloğun yer aldığı alt grubun başlangıcından itibaren ölçülür. Alt gruplar, 1.000 blokluk grupların çeyrek başlangıçlarında bölünmesiyle oluşturulur. Ölçümde bir yıl 365,25 gün kabul edilir.
- **F60** (major, segment 221): “Temel tehlike oranları ve dağılım ... stoku ve harcamaları bir araya toplar” makes the parameters sound like the quantities doing the pooling. They are calculated from pooled stocks and spending, and the rates are spending hazards.  
  Proposed fix: Temel dönemin yaşa göre harcanma oranları ve yaş dağılımı, o dönemin çeyreklerindeki stok ve harcamalar birleştirilerek hesaplanır. Temel dönem stokunun %0,5'inden azını içeren bir yaş grubu için, bir sonraki daha genç grubun harcanma oranı kullanılır (ana tanımda bu kural 8+ yıl grubuna uygulanır). Bir çeyrekte stoku olmayan yaş grubunun o çeyrekteki harcanma oranı sıfır alınır.
- **F61** (critical, segment 223): “0,01 ile 1 BTC'nin altı” does not unambiguously define both endpoints of the middle H3 class.  
  Proposed fix: <b>Büyüklük sınıfları (H3):</b> 0,01 BTC'nin altı; 0,01 BTC dahil, 1 BTC hariç aralık; 1 BTC ve üzeri. Sınıflar çıktının kendi değerine göre belirlenir.
- **F62** (major, segment 225): “Kutu başlangıcı vekili” does not identify the approximation used for version 1. “Alternatiflerden ne sağ çıkıyor” is a literal title that obscures the table's purpose: showing which findings hold up under alternatives.  
  Proposed fix: Tablo adı: “Alternatifler karşısında hangi bulgular geçerliliğini koruyor?” İlk sürümle ilgili cümle: “1. sürüm, blok grubu başlangıcına dayalı yaklaşık tarihlemenin kullanıldığı ilk çalıştırma üzerine kurulu önizlemeydi; hiç yayımlanmadı ve metni ile çıktısı materyallerde saklanıyor.”
- **F63** (major, segment 226): “Kutu başlangıcı vekili üzerinde” does not describe the input to the initial run in the correction record.  
  Proposed fix: 12 Aralık 2026: P016c donduruldu ve blok grubu başlangıcına dayalı yaklaşık tarihleme verileriyle bir kez çalıştırıldı: H1, H2, H3 desteklendi.
- **F64** (major, segment 227): “Çeyrek başı üyeliği” and “kesişen kutu” leave unclear what was misclassified and what the preliminary check excluded.  
  Proposed fix: 13 Aralık 2026: harici inceleme study-16-v1-r1 (17 bulgu; bulgu 11: hangi çıktıların çeyrek başında stokta olduğu). Çeyrek sınırının iki yanına yayılan blok grubunu dışarıda bırakan ön kontrol H1'i 0,52'ye indirdi.
- **F65** (major, segment 228): “Maruziyetinin harcamalarından üç gün önce bittiği” does not clearly identify two different cutoffs: the end of the time denominator and the end of the spending count.  
  Proposed fix: son çeyrekte oran hesabında kullanılan sürenin, harcamaların sayıldığı son tarihten üç gün önce sona erdiğini
- **F66** (critical, segment 230): “Stokun büyük kısmı” can assert that most of the stock is with intermediaries. “Much of the stock” only asserts a substantial share.  
  Proposed fix: çünkü stokun önemli bir bölümü aracılarda bulunur; bu aracıların kendi iç hareketleri, tasarrufla ilgisi olmayan nedenlerle coin yaşını sıfırlayabilir ya da değiştirmeden bırakabilir.
- **F67** (major, segment 230): “Uygun çeyrek başı çıktılarının hızı” can be read as referring to outputs created at quarter start. The measure concerns spending from eligible outputs that already existed then.  
  Proposed fix: Okuduğumuz çalışmaların hiçbiri, çeyrek başında zaten var olan ve kapsama giren çıktıların harcama hızındaki uzun vadeli düşüşe referansa dayalı yaş standardizasyonu uygulamıyor.
- **F68** (major, segment 240): “Önceki araştırma kontrolleri” can refer to checks performed previously. The entry describes checking the prior literature.  
  Proposed fix: Önceki çalışmaların incelenmesi: başlangıçta A aşaması, sonuç elde edildiğinde B aşaması ve son olarak bu çalışmanın katkısının kontrolü
- **F69** (major, segment 242): “Kutu başlangıcı vekili üzerinde” leaves the audit trail unclear about which inputs were used in the one run recorded here.  
  Proposed fix: blok grubu başlangıcına dayalı yaklaşık tarihleme verileriyle bir kez çalıştırıldı, çıktı değiştirilmeden saklandı
- **F70** (major, segment 255): After the semicolon in “bir yeniden kurma betiği</a>; testi yeniden çalıştırır,” it is unclear which script reruns the test and checks reproducibility. The English assigns both tasks specifically to the rebuild script.  
  Proposed fix: <b>Kod (MIT):</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/materials/#code">dondurulmuş test betiği, yayımlanan toplamları yükleyen kod, grafik betiği ve testi yeniden çalıştırıp yayımlanan çıktıyı yeniden ürettiğini denetleyen yeniden oluşturma betiği</a>.
- **F71** (major, segment 256): “Manifestosuyla” denotes a declaration of principles, not the protocol's technical manifest file.  
  Proposed fix: <b>Protokol:</b> P016c, manifest dosyasıyla birlikte <a href="/research/small-bitcoin-coins-are-spent-more-often/materials/#protocol">protokol klasöründe</a>.
- **F72** (major, segment 258): “Nasıl anılır” reads as how the study is mentioned or referred to, not how to cite it.  
  Proposed fix: <b>Bu çalışmaya nasıl atıf yapılır?</b>
- **F73** (major, segment 261): “Değer harcama hızı” does not clearly label value as the basis of measurement, making it harder to distinguish this measure from the count-based rate.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">Mevcut stokun değer bazında harcama hızı</a> <span class="muted">(sürüm 1)</span>
- **F74** (major, segment 262): “Sayım harcama hızı” does not clearly label output count as the basis of measurement.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">Mevcut stokun çıktı sayısına dayalı harcama hızı</a> <span class="muted">(sürüm 1)</span>
- **F75** (major, segment 273): “Kutu başlangıcı tarihlemesi” makes it unclear why newly created coins were counted in the starting stock.  
  Proposed fix: Sayfa ilk kez 2. sürüm olarak yayımlandı. Harici inceleme, ilk çalıştırmada oluşturulma zamanı olarak ilgili blok grubunun başlangıcının alınması nedeniyle bazı yeni coin'lerin çeyrek başı stokuna dahil edildiğini gösterdi. Bu nedenle 2. sürüm, çeyrek başındaki stoku doğrudan belirleyen verilere dayandırıldı.
- **F76** (critical, segment 281): “Herkese açık olmadığı için işaretleniyor” states why the paths are marked but drops what their label explicitly discloses: that the paths are not public.  
  Proposed fix: dahili dosya yolları kamuya açık değil olarak işaretleniyor
- **F77** (major, segment 285): “Son düzeltme” says the site displays the last correction, although “Last revised” includes editorial revisions as well.  
  Proposed fix: sayfada artık bu günlükten alınan “Son güncelleme” tarihi gösteriliyor.
- **F78** (major, segment 289): “Düzeltilmiş çıkarım verileri” reads as data from a statistical inference. “Corrected extraction data” means the corrected data extracted by the scan.  
  Proposed fix: Neden: Tarama yoluyla çıkarılan ve düzeltilen verilerin iki incelemesi (13 Aralık 2026);
- **F79** (major, segment 290): “2026 betimleyici değer hızı” does not identify which measure changed from 0,66 to 0,65.  
  Proposed fix: 2026 için yalnızca betimleyici olan değer bazındaki harcama hızı 0,66 -&gt; 0,65
- **F80** (major, segment 301): Both historical headline titles are left entirely in English. The glossary requires the English title plus its Turkish translation when citing the project's own page.  
  Proposed fix: Başlık, &quot;Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed&quot; [Küçük bitcoin coin'leri daha sık harcanıyor, mevcut bitcoin'in harcanması ise yavaşladı] yerine &quot;Small coins move more, while bitcoin as a whole moves less&quot; [Küçük coin'ler daha çok hareket ediyor, bitcoin genelinde ise hareket daha az] kullanılarak kısaltıldı.
- **F81** (major, segment 305): “Alternatiflerden ne sağ çıkıyor” is a literal rendering of the table title, and “makul alternatiflere ... karşı koyuyor” suggests opposing the alternatives rather than comparing findings with them.  
  Proposed fix: &quot;Yöntemler ve tüm sonuçlar&quot; bölümündeki &quot;Alternatifler karşısında hangi bulgular geçerliliğini koruyor?&quot; tablosu, her bulguyu bu çalışma için daha önce denenip kayda geçirilmiş makul alternatiflerle karşılaştırıyor (bootstrap blok uzunluğu, yükleyici hatası giderilmiş stoklar, 27 spesifikasyonlu ızgara, diğer dönemler ve ilk çalıştırmanın tarihlemesi). Tablo, sonucu zayıflatan alternatifleri ve hiç denenmemiş olanları da belirtiyor.
- **F82** (critical, segment 305): “Okunan her kaynak da artık ... söylüyor” attributes the comparison to the cited sources themselves. The revision adds comparisons in this study's discussion of those sources.  
  Proposed fix: Sayfa artık okunan her kaynak için bu çalışmanın sonucunun o kaynakla nasıl ilişkili olduğunu da açıklıyor (araştırma dizininde gösterilen 29 numaralı yayın kontrolü).

## Could not verify

- The intended reading of “do fee conditions change when they move?” in segment 139 cannot be determined from the English alone.
- The intended current version in the header and the date attached to the terminal block cannot be resolved from the supplied copy: segments 3 and 225 give different versions, and segments 181 and 215 attach different dates to block 979,718. The Turkish reproduces those source values.
- The contents and availability of the linked reviews, files, archives and cited pages were not verifiable from the supplied segments.
