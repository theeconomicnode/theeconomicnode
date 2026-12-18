# Translation review: /tr/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b1f9747f64f0d9ec242fe966f268951bbe4912fdfa8db8cf8d2e7e618428f2ee`; 28051 tokens in, 20168 out; about $0.13.

## Verdict

Only after the fixes below. The Turkish description confuses slowing mining with slowing the clock, several results blur the distinction between a practical threshold and statistical significance, and parts of the methods and audit trail obscure how the confirmation data and timestamp attestation were handled.

## Findings

- **F1** (critical, segment 1): “Zorluk ayarı” drops Bitcoin, and “buna dair işaret yok” can deny the temptation itself rather than say there is no sign miners acted on it.  
  Proposed fix: Bitcoin&#x27;in zorluk ayarı madencileri cezbediyor. Madencilerin bu teşvike karşılık harekete geçtiğine dair işaret yok
- **F2** (critical, segment 2): “Saati yavaşlattığına ya da kaydırdığına” makes both actions about the clock. The first is miners slowing down. “Zorluk ayarını kolaylaştırmak” also drops “next” and makes the adjustment process, rather than mining after it, easier.  
  Proposed fix: 2009–2026 arasında Bitcoin madencilerinin, bir sonraki zorluk ayarından sonra madenciliğin kolaylaşması için yavaşladığına ya da saati kaydırdığına dair kanıt yok; küçük veya münferit etkiler dışlanamaz.
- **F3** (major, segment 4): “Madencilik ayarı” does not identify the difficulty reset, and “buna göre davrandıklarına” can mean following the rule rather than acting on the incentive.  
  Proposed fix: Bitcoin'in zorluk ayarı madencileri cezbediyor. Madencilerin bu teşvike karşılık harekete geçtiğine dair işaret yok
- **F4** (major, segment 5): “Son iki haftanın ne kadar sürdüğüne” reads as timing two calendar weeks, not timing the production of the previous period's blocks. “Daha kolay madenciliği … paylaşır” can also suggest that miners share the work, rather than that all benefit from the lower difficulty.  
  Proposed fix: Yaklaşık iki haftada bir Bitcoin, önceki dönemin bloklarının üretilmesinin ne kadar sürdüğüne bakarak bu işi kolaylaştırır ya da zorlaştırır. … Bunu yapan madenci ödül kazanma şansından vazgeçer; sonrasında madenciliğin kolaylaşmasından ise tüm madenciler yararlanır.
- **F5** (critical, segment 8): “Anlamlı biçimde yavaşlamadı” can be read as a statement about statistical significance, rather than the size of the slowdown. “Kayıtlı zamanlar … itilmedi” does not clearly convey the small forward shift in recorded times.  
  Proposed fix: <b>2009'dan bu yana iki haftalık 235 dönemi inceledik ve madencilerin bunu birlikte yaptığına dair bir işaret bulmadık: ayarlardan önce blokların gelişinde önemli sayılacak bir yavaşlama olmadı, kayda geçen zamanlarda ise çok küçük bir ileri kayma görüldü.</b>
- **F6** (critical, segment 11): “Anlamlı bir yavaşlama yok” can be read as a significance claim; the English refers to the pre-set practical threshold. “Kasım 2026 sonuna kadar” can imply through the end of November, not late November, and “her ikinci dönem” does not clearly describe alternating periods.  
  Proposed fix: <b>Ayarpan önce önemli sayılacak bir yavaşlama yok:</b> Aralık 2009'dan Kasım 2026'nın sonlarına kadar birer dönem atlanarak seçilen iki haftalık 235 dönemde, son gün bloklar eğilime göre yaklaşık %1,6 daha yavaş geldi. Önemli sayılacak en küçük yavaşlamayı önceden %5 olarak belirlemiştik.
- **F7** (critical, segment 12): “Anlamlı biçimde ileri itme yok” can imply that the measured shift was not statistically significant. “Aksi halde nerede olacağına dair tahminimizden … daha geçti” also obscures the comparison with the estimated timestamp absent the shift.  
  Proposed fix: <b>Saatte önemli sayılacak bir ileri kayma yok:</b> dönemin son zaman damgası, bu kayma olmasaydı beklediğimiz zamandan ortalama 74 saniye ilerideydi; bu, önemli sayılacak 600 saniyenin yaklaşık sekizde biridir. Bu küçük kayma ölçülebilir, ancak eşgüdümlü manipülasyonun kanıtı değildir.
- **F8** (major, segment 13): “Dönemlerin diğer yarısını keşfettik” sounds as though the researchers discovered the periods, not that they explored their data.  
  Proposed fix: <b>Kurallar önce sabitlendi:</b> dönemlerin diğer yarısına ait verileri inceledik; ardından kuralları sabitleyip Bitcoin'e kaydettik ve bundan sonra testi bir kez çalıştırdık.
- **F9** (major, segment 14): “Göremedikleri” has no clear subject. These are limits on what the study can detect, not things the miners or pools cannot see.  
  Proposed fix: <b>Çalışmanın saptayamayacakları:</b> tek tek madencilerin veya havuzların ne yaptığı, münferit manipülasyon ve belirlediğimiz eşiklerden daha küçük etkiler.
- **F10** (major, segment 19): “Bu blokların ne kadar sürdüğü” does not clearly say what is timed; “ağın blokları … ne zaman gördüğü” leaves the contrast with actual block arrival implicit.  
  Proposed fix: Bu yüzden her 2.016 blokta, yaklaşık iki haftada bir, bu blokların üretilmesinin ne kadar sürdüğüne bakar ve işin zorluğunu yeniden ayarlar. … <dfn>Zorluk saati</dfn> denen bu kural, blokların ağa gerçekte ne zaman ulaştığına değil, madencilerin kendi bloklarına yazdığı zamanlara bakar.
- **F11** (major, segment 20): “Her iş birimi” can mean an organizational unit. The English means that a given amount of computational work yields more blocks.  
  Proposed fix: Dönem uzar ve sonraki iki hafta boyunca yapılan her birim hesaplama başına biraz daha fazla blok bulunur.
- **F12** (major, segment 21): “Kendi bloklarından vazgeçer” can imply surrendering blocks already mined, and “daha kolay madencilik … her madenciye gider” obscures who receives the benefit.  
  Proposed fix: Makinelerini kapatan madenci, makineler çalışmadığı sürece bulabileceği bloklardan vazgeçer. Sonrasında madenciliğin kolaylaşmasından ise çalışmaya devam edenler de dâhil tüm madenciler yararlanır.
- **F13** (major, segment 22): “Burayı bakmak için alışılmadık ölçüde net bir yer yapar” leaves unclear what the public records make easier to examine.  
  Proposed fix: Bu koşullar, Bitcoin'i madenciler arasındaki eşgüdümü incelemek için alışılmadık ölçüde elverişli bir örnek hâline getirir. Yine de eşgüdüm içinde hareket ediyorlar mı?
- **F14** (major, segment 24): “Son günü … daha uzun sürerdi” reads as a longer calendar day. The comparison is between the time taken to produce the blocks corresponding to each day.  
  Proposed fix: Birçok madenci temposunu düşürseydi, dönemin son gününe karşılık gelen blokların üretilmesi önceki günlerdekinden daha uzun sürerdi.
- **F15** (critical, segment 26): “Tek bir bloğun … itilmesi” leaves out that the two hours refer to the block's timestamp. “Hesaplama gücünün çoğunluğunun yapacağı” assigns the act to computing power itself and can read as a future attack rather than a possibility the study did not test.  
  Proposed fix: Tek bir bloğun zaman damgasının olağan biçimde iki saat ileri alınmasına yine izin verilir. Bu çalışma ağın gerçekte nasıl davrandığını ölçer. Hesaplama gücünün çoğunu elinde tutan madencilerin bir time-warp saldırısı gerçekleştirip gerçekleştiremeyeceğini test etmez.
- **F16** (critical, segment 27): “Eğilimden %5 daha yavaş bir son gün” attaches the threshold to the day rather than to how slowly its blocks arrive.  
  Proposed fix: Yavaşlama için eşik, son gün blokların eğilime göre %5 daha yavaş gelmesiydi; diğer her şey eşitken bu, bir sonraki dönemin zorluğunu yaklaşık %0,36 düşürürdü (on dört günden birinin %5'i).
- **F17** (major, segment 29): “Belirlediğimiz değerin oranı olarak her tahmin” obscures the denominator: each estimate is divided by its pre-set minimum reportable effect.  
  Proposed fix: Her tahminin, önceden raporlamaya değer bulduğumuz en küçük etkiye oranı; %100, önemli sayılacak bir etkiyi gösterir
- **F18** (major, segment 30): In the chart alternative text, “en küçük anlamlı etki” can imply a significance threshold, “daha yavaş son gün” makes the day itself the measure, and “son zaman damgası ileri itme” describes an action rather than the measured shift.  
  Proposed fix: Her tahminin önemli sayılacak en küçük etkiye oranını gösteren nokta ve aralık grafiği. Doğrulama: son gün blokların gelişindeki yavaşlama +%1,6 (−%0,7 ile +%3,9 arası); son zaman damgasındaki ileri kayma +74 sn (+18 ile +132 sn arası). Keşif için kullanılan yarı: −%0,8 ve −48 sn. Kesikli çizgi %100'ü gösterir.
- **F19** (major, segment 31): “En küçük anlamlı etki” can make the chart reference line sound like a statistical significance cutoff.  
  Proposed fix: %100 = önemli sayılacak en küçük etki
- **F20** (major, segment 32): “Daha yavaş son gün” labels the day, not the slowdown in block arrivals.  
  Proposed fix: <tspan font-weight="650">Son gün blokların gelişindeki yavaşlama, doğrulama:</tspan> +%1,6 (−%0,7 ile +%3,9 arası)
- **F21** (major, segment 33): “Son zaman damgası ileri itme” labels the value as an act of moving a timestamp, rather than the estimated forward shift.  
  Proposed fix: <tspan font-weight="650">Son zaman damgasındaki ileri kayma, doğrulama:</tspan> +74 sn (+18 ile +132 sn arası)
- **F22** (major, segment 34): “Daha yavaş son gün” does not identify block arrivals as the measure represented by the estimate and interval.  
  Proposed fix: <tspan font-weight="650">Son gün blokların gelişindeki yavaşlama, keşif için kullanılan yarı:</tspan> −%0,8 (−%3,0 ile +%1,5 arası)
- **F23** (major, segment 35): “Son zaman damgası ileri itme” suggests an observed act, although this is a signed estimate of a shift.  
  Proposed fix: <tspan font-weight="650">Son zaman damgasındaki ileri kayma, keşif için kullanılan yarı:</tspan> −48 sn (−103 ile +5 sn arası)
- **F24** (major, segment 36): The repeated chart alternative text again obscures the practical threshold and the two measures with “en küçük anlamlı etki,” “daha yavaş son gün” and “son zaman damgası ileri itme.”  
  Proposed fix: Her tahminin önemli sayılacak en küçük etkiye oranını gösteren nokta ve aralık grafiği. Doğrulama: son gün blokların gelişindeki yavaşlama +%1,6 (−%0,7 ile +%3,9 arası); son zaman damgasındaki ileri kayma +74 sn (+18 ile +132 sn arası). Keşif için kullanılan yarı: −%0,8 ve −48 sn. Kesikli çizgi %100'ü gösterir.
- **F25** (major, segment 37): “En küçük anlamlı etki” can make the repeated chart reference line sound like a statistical significance cutoff.  
  Proposed fix: %100 = önemli sayılacak en küçük etki
- **F26** (major, segment 38): “Daha yavaş son gün” labels the day, not the slowdown in block arrivals.  
  Proposed fix: <tspan font-weight="650">Son gün blokların gelişindeki yavaşlama, doğrulama:</tspan> +%1,6 (−%0,7 ile +%3,9 arası)
- **F27** (major, segment 39): “Son zaman damgası ileri itme” labels the result as an action rather than an estimated shift.  
  Proposed fix: <tspan font-weight="650">Son zaman damgasındaki ileri kayma, doğrulama:</tspan> +74 sn (+18 ile +132 sn arası)
- **F28** (major, segment 40): “Daha yavaş son gün” does not identify block arrivals as the measure represented by the estimate and interval.  
  Proposed fix: <tspan font-weight="650">Son gün blokların gelişindeki yavaşlama, keşif için kullanılan yarı:</tspan> −%0,8 (−%3,0 ile +%1,5 arası)
- **F29** (major, segment 41): “Son zaman damgası ileri itme” suggests an observed act, although this is a signed estimate of a shift.  
  Proposed fix: <tspan font-weight="650">Son zaman damgasındaki ileri kayma, keşif için kullanılan yarı:</tspan> −48 sn (−103 ile +5 sn arası)
- **F30** (major, segment 42): “Diğer dönem yarısı” can mean the other half of a single period. The blue rows represent the other half of the set of periods.  
  Proposed fix: Turuncu satırlar test sonuçlarını; mavi satırlar ise dönemlerin keşif için önce incelediğimiz diğer yarısına ait sonuçları gösterir.
- **F31** (major, segment 48): “En küçük anlamlı etki” can make the table denominator sound like a statistical significance cutoff.  
  Proposed fix: Önemli sayılacak en küçük etkiye oranı
- **F32** (major, segment 49): “Daha yavaş son gün” does not identify what slowed.  
  Proposed fix: Son gün blokların gelişindeki yavaşlama
- **F33** (major, segment 52): “İleri itme” names an action rather than the shift measured in seconds.  
  Proposed fix: Son zaman damgasındaki ileri kayma (saniye)
- **F34** (major, segment 55): “Daha yavaş son gün” does not identify what slowed.  
  Proposed fix: Son gün blokların gelişindeki yavaşlama
- **F35** (major, segment 58): “İleri itme” names an action rather than the shift measured in seconds.  
  Proposed fix: Son zaman damgasındaki ileri kayma (saniye)
- **F36** (critical, segment 62): “Anlamlı bir yavaşlama yok” can be read as a statistical significance verdict. The heading states that the slowdown was below the pre-set practical threshold.  
  Proposed fix: Ayarpan önce önemli sayılacak bir yavaşlama yok
- **F37** (critical, segment 63): “Bu, dönemin ortasında alınan aynı ölçümle karşılaştırılmıştır” presents the mid-period comparison as something done to the reported %1,6 afterward. The reported estimate already incorporates that comparison.  
  Proposed fix: Dönemin ortasında aynı yöntemle ölçülen sapma çıkarıldığında, son gün blokların gelişindeki yavaşlama önceki günlerin eğilimine göre ortalama %1,6 idi (aralık: −%0,7 ile +%3,9).
- **F38** (critical, segment 64): “Eğiliminin yaklaşık %1,5'i içindedir” does not clearly express a deviation of up to about %1,5 on either side of the trend.  
  Proposed fix: Gün gün bakıldığında iki haftalık profil neredeyse düzdür: her günün değeri, dönemin eğiliminden en fazla yaklaşık %1,5 sapar.
- **F39** (critical, segment 65): “Anlamlı bir yavaşlama yok” can again be read as a significance verdict rather than a statement about the magnitude of the slowdown.  
  Proposed fix: Ayarpan önce önemli sayılacak bir yavaşlama yok
- **F40** (major, segment 66): “Her ikinci dönem” is unclear about the alternating-period sampling rule.  
  Proposed fix: (Aralık 2009 ile Kasım 2026 arasında birer dönem atlanarak seçilen dönemler)
- **F41** (major, segment 67): “14 gününün her birinin … yavaş ya da hızlı geldiğini” makes the days themselves the measured objects in the chart alternative text.  
  Proposed fix: Bir zorluk döneminin 14 gününün her birinde blokların, dönem eğilimine göre ne kadar yavaş ya da hızlı geldiğini gösteren çizgi grafiği (235 dönemin ortalaması): [mevcut gün değerleri]. Kesikli çizgi %5'lik yavaşlamayı gösterir.
- **F42** (major, segment 73): The repeated alternative text again says the days, rather than the blocks, arrived faster or slower.  
  Proposed fix: Bir zorluk döneminin 14 gününün her birinde blokların, dönem eğilimine göre ne kadar yavaş ya da hızlı geldiğini gösteren çizgi grafiği (235 dönemin ortalaması): [mevcut gün değerleri]. Kesikli çizgi %5'lik yavaşlamayı gösterir.
- **F43** (critical, segment 79): “Hesaplama gücünün artışını hesaba katar” treats growth as given; the English says the fitted line allows for growth. “144 bloğunun sürdüğü süre” also leaves unclear that the measured quantity is the time taken to produce the blocks.  
  Proposed fix: <b>Nasıl okunur:</b> her nokta dönemin bir gününü temsil eder: o günün 144 bloğunun üretilmesi için geçen süre, on dört günün tamamına uydurulan bir doğruyla karşılaştırılır (böylece dönem içinde hesaplama gücünün artmış olması hesaba katılabilir).
- **F44** (critical, segment 89): “2012'ye kadar” can exclude 2012, but the first group includes it, as the next group starts in 2013.  
  Proposed fix: “2012 ve öncesi: 35 saniye (48 dönem)”
- **F45** (major, segment 90): “En küçük anlamlı itme” can imply a significance cutoff for an act of manipulation. The line marks the smallest forward shift that would matter.  
  Proposed fix: 600 saniye = önemli sayılacak en küçük ileri kayma
- **F46** (critical, segment 92): “2012'ye kadar” does not make clear that the era label includes 2012.  
  Proposed fix: 2012 ve öncesi
- **F47** (critical, segment 100): The repeated chart alternative text uses “2012'ye kadar,” which can exclude 2012.  
  Proposed fix: “2012 ve öncesi: 35 saniye (48 dönem)”
- **F48** (major, segment 101): “En küçük anlamlı itme” obscures that the reference line represents a practical threshold for the shift.  
  Proposed fix: 600 saniye = önemli sayılacak en küçük ileri kayma
- **F49** (critical, segment 103): “2012'ye kadar” does not make clear that the era label includes 2012.  
  Proposed fix: 2012 ve öncesi
- **F50** (critical, segment 111): “Önceki yarı” can imply the earlier half in calendar time. These are interleaved halves, and the reference is to the one explored first.  
  Proposed fix: Zaman dilimleri önceden açıklanmıştı ancak ayrı ayrı test edilmedi; önce incelenen keşif yarısında bu dilimlere ait değerler farklıydı.
- **F51** (critical, segment 117): “2012'ye kadar” can exclude 2012 from the table row.  
  Proposed fix: 2012 ve öncesi
- **F52** (critical, segment 120): “Eğiliminin %2'si içinde kaldı” can be read as a share of the trend rather than as a deviation from it in either direction.  
  Proposed fix: Yine de Aralık 2009'dan bu yana incelenen 470 dönemde, ayardan önceki son güne ait değer, verilerin her iki yarısında da ortalamada eğilimden en fazla %2 saptı (birinde −%0,8, diğerinde +%1,6).
- **F53** (major, segment 122): “Zaman damgalarını ittiğini” does not convey the direction of the hypothetical action.  
  Proposed fix: Ya da birkaç havuzun zaman damgalarını ileri aldığını, çoğunun ise bunu yapmadığını varsayalım.
- **F54** (major, segment 123): “Son bloğa giren … ondan çıkan” does not clearly identify the two time gaps. The distinction matters because either gap can raise the measure without anyone changing a clock.  
  Proposed fix: Önceki bloktan son bloğa kadar geçen sürenin uzaması veya son bloktan sonraki bloğa kadar geçen sürenin kısalması ölçümü yükseltir. Dönem sınırında kullanılan madencilik yazılımı ya da havuzların uygulamaları bu iki durumdan herhangi birine yol açabilir.
- **F55** (major, segment 125): “Bunları neyin ayırt edeceği … karşılaştırılarak” leaves unclear which data would be collected and compared.  
  Proposed fix: Bu olasılıkları ayırt etmenin yolu, her ayarın öncesinde ve sonrasında havuz bazında blok sayılarını ve zaman damgalarını incelemek ve bunları diğer düğümlerin bağımsız olarak kaydettiği blok varış zamanlarıyla karşılaştırmaktır. Bu, ortalamanın gizlediği davranışları ortaya çıkarabilir, ancak niyeti kanıtlayamaz.
- **F56** (major, segment 127): “Rekabet eden, anonim madencilik” transfers the attributes of the miners to the activity. “Özel bir maliyet” does not clearly say that the cost is borne by whoever slows down.  
  Proposed fix: Bitcoin'in zorluk kuralı, madencilerin birlikte yavaşlaması hâlinde hepsine ortak bir yarar sağlar; yavaşlamanın maliyetini ise bunu yapan madenci kendisi üstlenir. Anonim madencilerin rekabet ettiği on yedi yıl boyunca bu teşvik, ortalamada ekonomik açıdan anlamlı bir toplu tepki doğurmadı.
- **F57** (critical, segment 128): “Anlamlı, sistematik bir eşgüdüme karşı kanıt” can be read as a claim about statistical significance rather than evidence against systematic coordination large enough to matter.  
  Proposed fix: Sonuçlar, zorluk saati çevresinde önemli sayılacak ölçekte sistematik bir eşgüdümün aleyhine kanıt sunar. Münferit manipülasyonu ya da önceden belirlediğimiz eşiklerin altındaki etkileri dışlamaz.
- **F58** (major, segment 131): “Birbirini götüren birkaç havuz” says the pools cancel each other out rather than that their effects cancel out in the aggregate measure.  
  Proposed fix: Tek başına hareket eden bir havuzun davranışı ya da birkaç havuzun davranışları birbirinin etkisini dengeliyorsa bu davranışlar ağ genelindeki ölçümde görünmezdi.
- **F59** (major, segment 132): “Tam hesaplama gücü” can mean total or full computing power. The limitation is that its exact value is not observed.  
  Proposed fix: <b>Hesaplama gücünün kesin değeri.</b>
- **F60** (major, segment 133): “Tam zamanlar” does not clearly identify precision as the limitation.  
  Proposed fix: <b>Blokların kesin zamanları.</b>
- **F61** (major, segment 139): “İki haftalık ayar” can mean an adjustment that lasts two weeks. The adjustment recurs about every two weeks.  
  Proposed fix: Tek tek madencilik havuzları, yaklaşık iki haftada bir yapılan zorluk ayarının öncesinde ve sonrasında bloklarını ya da zaman damgalarını, ağ genelindeki ortalamanın gizlediği farklı biçimlerde mi zamanlıyor?
- **F62** (major, segment 142): “Onu … kendi lehlerine büktüğüne” is a literal calque that obscures the claimed manipulation of the rule. “Tam da bunun içindir” then has an unclear referent: the proposal addresses the attack, not the study's finding.  
  Proposed fix: Bu çalışma, madencilerin kuralı kendi lehlerine işleyecek biçimde değiştirdiğine dair, ortalamada ekonomik açıdan anlamlı bir işaret bulmadı. Bu, kurala yönelik bir saldırının imkânsız olduğu anlamına gelmez. Önerilen time-warp düzeltmesi bu saldırıyı önlemeye yöneliktir.
- **F63** (major, segment 145): “Her iş birimi” can mean an organizational unit, and “başkalarına” does not identify the other miners as the beneficiaries.  
  Proposed fix: Son gün bloklar %5 daha yavaş gelirse, diğer her şey eşitken bir sonraki dönemin zorluğu yaklaşık %0,36 düşer; böylece iki hafta boyunca yapılan her birim hesaplama başına biraz daha fazla blok bulunur. Makinelerini kapatan madenciler, makineleri çalışmadığı sürece bulabilecekleri bloklardan vazgeçer ve kazancın çoğu diğer madencilere gider.
- **F64** (major, segment 147): “Anlamlı bir ortalama itme” can describe a statistically significant act of pushing. The result concerns the average size of the measured forward shift.  
  Proposed fix: Bitcoin'in geçmişi boyunca olağan davranışları inceledik ve ortalamada önemli sayılacak bir ileri kayma saptamadık.
- **F65** (major, segment 153): “Yavaş geldiğinde” drops the comparison in “come slower,” and the cited study title lacks the required Turkish translation in square brackets.  
  Proposed fix: Bloklar, madencilerin denetleyemediği nedenlerle bir dönemin sonuna doğru olağandan daha yavaş geldiğinde, ücretler diğer yavaşlamalardan sonra olduğu gibi yükselir mi? <span class="muted"><a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise [Bitcoin blokları daha yavaş geldiğinde ücretler yükselir]</a> ile.</span>
- **F66** (critical, segment 168): “Çift dönem verileri fiziksel olarak saklanmadı” can mean that the data were not stored. The disclosure is that the confirmation data were not physically kept apart from the data available during exploration.  
  Proposed fix: Dolayısıyla iki yarı sınırdaki zaman damgalarını paylaşır: protokol dondurulmadan önce çift numaralı dönemler için hiçbir sonuç hesaplanmadı, ancak bu dönemlerin verileri fiziksel olarak ayrı tutulmadı.
- **F67** (major, segment 168): “Tek dönemler” and “çift dönemler” can be read as single periods and pairs of periods rather than as a split by period-number parity.  
  Proposed fix: Veriler incelenmeden önce yapılan ayrım: keşif için tek numaralı 17–485. dönemler (235 dönem), doğrulama için çift numaralı 16–484. dönemler (235 dönem; 977.759 numaralı bloğa kadar, 27 Kasım 2026; bu yarının son dönemi 977.760 numaralı blokla kapanır).
- **F68** (major, segment 168): “Saniye cinsinden bir vekil” does not clearly identify S as an indirect measure, as opposed to a measured clock change.  
  Proposed fix: S, ölçülmüş bir saat değişikliği değil, saniye cinsinden ifade edilen dolaylı bir göstergedir
- **F69** (critical, segment 168): “İkisi de dışlandı olarak okunur” drops the conditional in “both would read ruled out” and can give the exploration classifications the status of formal test results.  
  Proposed fix: Keşif: H1 −0,0080, H2 −48 sn; aynı karar kuralı uygulansaydı her ikisi de “dışlandı” olarak sınıflandırılırdı.
- **F70** (major, segment 171): “Çift dönemler” can mean periods taken in pairs, rather than even-numbered periods.  
  Proposed fix: Doğrulama yarısı: çift numaralı dönemler
- **F71** (critical, segment 173): “Aynı rakamı” says the confirmation half gives the same numerical value, although the next clause gives different values. The English means the same detection benchmark, computed from each half's dispersion.  
  Proposed fix: Dondurulmuş analiz, aynı ölçütü doğrulama yarısının kendi saçılımından hesaplayarak da raporlar: %3,4 (logaritmik ölçekte 0,033) ve 80 sn. Her iki değer çifti de eşiklerin oldukça altındadır; fark yöntem değişikliğinden değil, iki yarının saçılımlarının farklı olmasından kaynaklanır.
- **F72** (critical, segment 176): “Yüzde süreye” can be read as a percentage share of time. The conversion expresses a percentage change in duration.  
  Proposed fix: <b>Birimler:</b> H1 bir oranın logaritmasıdır (sayfa bunu süredeki yüzde değişim olarak verir: 0,0386 olan üst sınır %3,94'e karşılık gelir); H2 saniye cinsindendir. Eşik grafiği her birini kendi eşiğine oranla gösterir (H1 için logaritmik ölçekte); bu yüzden eşit oranlar eşit ekonomik etkiler anlamına gelmez.
- **F73** (major, segment 178): “Anılabilir” means it can be mentioned, not cited. “Yinelediğinde, nitelendirdiğinde ya da çeliştiğinde” obscures the conditions for changing a finding's status: replication, qualification, or contradiction.  
  Proposed fix: Her ana sonucun kalıcı bir kimliği vardır; böylece sonuca atıf yapılabilir ve sonuç izlenebilir. … Bir bulgunun durumu ancak sonraki kanıtlar bulgunun yeniden elde edildiğini gösterirse, kapsamını sınırlandırırsa veya bulguyla çelişirse değişir; bu rapor asla yeniden yazılmaz.
- **F74** (major, segment 179): “235 çift dönem” can be read as 235 pairs of periods. The count refers to 235 even-numbered periods.  
  Proposed fix: “235 çift numaralı dönem üzerinden”
- **F75** (critical, segment 184): “Gerçek zamandan sonra yazılmış” refers to when someone wrote the timestamp. The English refers to a timestamp whose recorded value is later than the true time.  
  Proposed fix: <b>Zaman damgası kayması:</b> önceki bloktan son bloğa kadar geçen süre ile son bloktan sonraki bloğa kadar geçen süre arasındaki farkın yarısıdır (ikinci süre eski zorluğa göre ölçeklenir). Zaman damgasında belirtilen zaman gerçek zamandan ilerideyse bu ölçüm yükselir.
- **F76** (major, segment 185): “Bakmadan önce ne test ettik” reads as if the tests were run before looking, rather than introducing what was specified before the confirmation results were examined.  
  Proposed fix: Doğrulama sonuçlarına bakmadan önce hangi testleri belirledik?
- **F77** (major, segment 187): “Tek … ve çift … yarılara” does not explicitly tie odd and even to period numbers.  
  Proposed fix: <b>14 Aralık, 21:21:</b> herhangi bir analiz yapılmadan önce dönemler tarihli bir dosyada ikiye ayrıldı: tek numaralı dönemler keşif, çift numaralı dönemler doğrulama için ayrıldı.
- **F78** (critical, segment 188): “Yalnızca tek yarıda” says only one half was explored but does not identify it as the odd-numbered half.  
  Proposed fix: <b>14 Aralık, 21:29'a kadar:</b> taslak analiz betiğiyle yalnızca tek numaralı dönemler üzerinde keşif yapıldı (aşağıda raporlanmıştır).
- **F79** (major, segment 189): “Manifesto” in Turkish normally means a declaration. Here the manifest is the technical file listing the frozen materials.  
  Proposed fix: <b>14 Aralık, 21:37:</b> keşiften sonra protokol, analiz betiği ve betiğin testleri onaylandı ve blok tablosuyla veri ayrım dosyasını da listeleyen bir manifest dosyasında donduruldu.
- **F80** (critical, segment 190): “Manifestonun … doğrulandı” obscures what was attested in the block and can be confused with confirmation of the study results.  
  Proposed fix: <b>14 Aralık, 21:38:</b> manifest dosyasının zaman damgası gönderildi; <b>22:13:</b> zaman damgası Bitcoin'in 980.194 numaralı bloğunda belgelendi.
- **F81** (critical, segment 191): “Doğrulamayı kontrol eden” does not say that the gate checked the block attestation before running. “Çift yarıda” also fails to identify the even-numbered periods clearly.  
  Proposed fix: <b>15 Aralık, 00:24:28:</b> önce zaman damgasının blokta belgelendiğini denetleyen bir kontrol adımından sonra çift numaralı dönemlerde ilk çalıştırma denendi; çıktı klasörü bulunmadığı için çıktı yazılmadan durdu.
- **F82** (major, segment 202): “Doğrulama (çift)” does not clearly identify the half as the even-numbered periods.  
  Proposed fix: Doğrulama (çift numaralı dönemler)
- **F83** (major, segment 207): “Doğrulama (çift)” does not clearly identify the half as the even-numbered periods.  
  Proposed fix: Doğrulama (çift numaralı dönemler)
- **F84** (major, segment 211): “Keşif (tek)” can be read as a single exploration rather than the exploration half made up of odd-numbered periods.  
  Proposed fix: Keşif (tek numaralı dönemler)
- **F85** (major, segment 216): “Keşif (tek)” can be read as a single exploration rather than the exploration half made up of odd-numbered periods.  
  Proposed fix: Keşif (tek numaralı dönemler)
- **F86** (critical, segment 237): “Yinelenmemiş biçimde raporluyoruz” can mean that the analysis was not rerun or that the reporting was not repeated. The small H2 shift was not replicated in the other half.  
  Proposed fix: H2 aralığı doğrulama yarısında sıfırı dışarıda bırakır, keşif yarısında ise bırakmaz. Sıfırın aralık dışında kalması dondurulmuş karar kurallarından biri değildi; bu nedenle bunu, bulgusu diğer yarıda tekrarlanmayan küçük ve eşik altı bir kayma olarak raporluyoruz.
- **F87** (critical, segment 238): “225.000, 500.000 ve 700.000'deki yükseklik aralıkları” does not say these heights are the cutoffs between groups. “Son gün fazlalığı %5,1 daha yavaştı” also makes the statistic itself slower rather than expressing it as a slowdown.  
  Proposed fix: 2018–2021'de (500.000 ile 699.999 numaralı bloklar; zaman dilimlerini ayıran blok yükseklikleri 225.000, 500.000 ve 700.000'dir), test edilen yarıda ortalama son gün fazlalığı %5,1'lik bir yavaşlamaya karşılık geldi (49 dönem).
- **F88** (critical, segment 239): “%0,6 daha hızlı geldi; bu, dönem ortasındaki aynı ölçüme karşıdır” leaves unclear that %0,6 is the last-day comparison after accounting for the analogous mid-period measure.  
  Proposed fix: <b>Son iki saat:</b> dönem ortasında alınan aynı ölçümle karşılaştırıldığında, bir dönemin son 12 bloğu son günün geri kalanına göre %0,6 daha hızlı geldi (aralık: −%5,7 ile +%4,8; betimleyici). Son pencere gibi, bu ölçüm de bir sonraki dönemin ilk bloğuna kadar olan blok aralığını içerir.
- **F89** (major, segment 240): “Son bloğa giren … ondan çıkan” obscures which neighboring intervals can change H2 without any clock change.  
  Proposed fix: <b>H2'yi başka neler etkiler:</b> önceki bloktan son bloğa kadar geçen sürenin uzaması ya da son bloktan sonraki bloğa kadar geçen sürenin kısalması, saat değişmese bile ölçümü yükseltir. Dönem sınırında hesaplama gücündeki değişiklikler, havuzların veya şablonların zamanlama uygulamaları ya da iki komşu zaman damgasından birindeki hata da aynı etkiyi yaratabilir.
- **F90** (critical, segment 242): “22:13 UTC'deki doğrulamadan sonra” can make it sound as if the confirmation analysis happened at 22:13. That was the timestamp attestation, before either run attempt.  
  Proposed fix: “(15 Aralık 2026, 00:24:28 UTC; zaman damgası 14 Aralık'ta 22:13 UTC'de blokta belgelendikten sonra)”
- **F91** (critical, segment 243): “Her iki yarı için aynı sonuçları verir” can mean the halves produce the same results as each other. The rerun reproduces each half's own original results.  
  Proposed fix: Analizin okuduğu tek sütunlar olan blok yüksekliği ve zaman sütunlarını yayımlıyoruz; analiz bunlarla yeniden çalıştırıldığında her yarının özgün sonuçları birebir elde ediliyor.
- **F92** (major, segment 245): “Madeni paraları” means physical metal coins, not bitcoin. “Madencinin … kapanarak” also obscures that the miner switches off its machines.  
  Proposed fix: <a href="https://arxiv.org/abs/1902.03899">Goren and Spiegelman</a>, bir modelde yeterince büyük bir madencinin her dönemin bir bölümünde makinelerini kapatıp bir sonraki dönemin zorluğunu düşürerek kâr edebileceğini gösterdi ve bu stratejinin bitcoinleri saldırılara açık hâle getirdiğini savundu; zincir verilerini incelemediler.
- **F93** (major, segment 245): “Aramamız kapsamlı değildi” says the search was not extensive or comprehensive. The disclosure only says it was not exhaustive.  
  Proposed fix: Taramamız tüm çalışmaları kapsamıyordu; bu yüzden ilk olduğumuzu iddia etmiyoruz.
- **F94** (major, segment 246): “Zincir verileri üzerinde yavaşlamanın ya da zaman damgası itmenin bir testi” obscures that chain data were to be the basis of the test and omits the forward direction of the timestamp change.  
  Proposed fix: İncelediğimiz çalışmalar arasında, Bitcoin'in zorluk ayarları sırasında yavaşlamayı ya da zaman damgalarının ileri alınmasını zincir verilerine dayanarak sınayan bir teste rastlamadık. Bu çalışma, önemli sayılacak en küçük etkileri önceden belirleyerek 30 Aralık 2009'dan 12 Aralık 2026'ya kadar koşulları karşılayan her zorluk ayarı için böyle bir test sunuyor.
- **F95** (major, segment 247): “Çalışmanın nasıl anılacağı” says how to mention the study, not how to cite it.  
  Proposed fix: <span class="lt">Araştırma materyalleri, kod ve veriler</span><span class="ld">Çalıştırma çıktısı, kod, zaman damgalı protokol, yanıtlarımızla birlikte tüm incelemeler ve bu çalışmaya nasıl atıf yapılacağı.</span>
- **F96** (critical, segment 251): “Yarılar … bölündü” says the halves were themselves split, and “tek dönemler keşfeder, çift dönemler doğrular” assigns the actions to the periods instead of describing their designated uses.  
  Proposed fix: Dönemler, veriler incelenmeden önce ikiye ayrıldı (tek numaralı dönemler keşif, çift numaralı dönemler doğrulama için ayrıldı)
- **F97** (major, segment 253): “Tek yarıda” can mean in only one half, without identifying the odd-numbered periods.  
  Proposed fix: Tek numaralı dönemlerden oluşan yarıda keşif
- **F98** (major, segment 255): “Manifesto” misidentifies the technical manifest file used in the audit trail.  
  Proposed fix: Protokol, analiz betiği ve testler, doğrulama yarısı açılmadan önce Bitcoin'de zaman damgası vurulan bir manifest dosyasında donduruldu
- **F99** (critical, segment 256): “980.194 numaralı blokta doğrulandı” can imply that the protocol or study results were validated in the block. The block attests the timestamp.  
  Proposed fix: Tamamlandı (14 Aralık 2026; zaman damgası 980.194 numaralı blokta belgelendi)
- **F100** (major, segment 257): “Çift yarıda” does not clearly identify the even-numbered periods as the inputs to the confirmation run.  
  Proposed fix: Doğrulama analizi çift numaralı dönemlerden oluşan yarıda, hiçbir değişiklik yapılmadan bir kez çalıştırıldı
- **F101** (major, segment 265): “Yöntemler ve editoryal” is incomplete and does not clearly say that the outside AI review covered both methodology and editorial matters.  
  Proposed fix: Harici yapay zekâ incelemesi: yöntem ve yayın metni
- **F102** (major, segment 266): “Yöntemler ve editoryal, yanıtlarımızla” is incomplete and obscures what was reviewed and what the responses accompany.  
  Proposed fix: Tamamlandı (15 Aralık 2026): yöntem ve yayın metni incelemeleri, yanıtlarımızla birlikte
- **F103** (major, segment 271): “Manifesto” misidentifies the linked technical artifact, and the word order leaves unclear that the OpenTimestamps proof belongs to the manifest.  
  Proposed fix: <b>Protokol:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a> (SHA-256 <code>6e1fee56…1956</code>), sentetik testler ve veri ayrım dosyasıyla birlikte <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a> manifest dosyasında (SHA-256 <code>4826cc57…d59d</code>) donduruldu. Manifest dosyasının <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps kanıtı</a> da burada yer alır.
- **F104** (major, segment 273): “Nasıl anılır” does not identify the section as instructions for citing the study.  
  Proposed fix: <b>Çalışmaya nasıl atıf yapılır?</b>
- **F105** (major, segment 291): “Ev üslubu” reads literally as a household style, obscuring the reason given for the editorial revision. “Sınırlar” also does not clearly refer to the study's limitations.  
  Proposed fix: Makale yayının üslubuna uygun olarak yeniden yazıldı: teşviki açıklayan yeni bir giriş, daha sade bir başlık, ana noktayı baştan veren bölümler ve her birinin okur için ne anlama geldiği açıklanan sınırlılıklar. <span class="muted">Neden: Yayının üslubu ve yazım kılavuzu (17 Aralık 2026): önce soru, sonra yanıt, ardından bunu nasıl bildiğimiz.</span>
- **F106** (major, segment 296): “Veri indirmesi” names a download action rather than the downloadable data file whose archive copy is linked.  
  Proposed fix: <a href="https://web.archive.org/web/https://theeconomicnode.com/data/no-sign-of-miners-gaming-bitcoins-difficulty-clock/v1/no-sign-of-miners-gaming-bitcoins-difficulty-clock-v1.0.zip">İndirilebilir veri dosyasının Internet Archive kopyası</a>

## Could not verify

- The linked pages and files were not supplied, so I could not verify their contents or determine whether the descriptive link text in segments 157 and 158 reproduces the destination pages' exact titles.
