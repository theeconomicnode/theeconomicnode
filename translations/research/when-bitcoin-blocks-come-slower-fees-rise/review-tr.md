# Translation review: /tr/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9cf8ad91c9ae16679a380fbfff9aaf7c294d6a97c1d0c0c9a42a4ac77092bb15`; 41467 tokens in, 17330 out; about $0.26.

## Verdict

Only after the fixes below. The translation sometimes obscures what was measured, particularly the difference between fewer blocks per day and slower processing, and between a fee rate and a total fee. Several passages also change the strength of an unresolved result or make a proposed mechanism sound like something the study observed.

## Findings

- **F1** (major, segment 2): The standalone description drops the explanation that blocks are batches of transactions. “Bloklar yavaşladıkça” can suggest slower processing rather than blocks arriving less often, and “ucuz alanda” loses the superlative.  
  Proposed fix: 2016–2024'te Bitcoin'de işlem grupları (bloklar) daha seyrek geldiğinde blok alanı birimi başına ücret arttı, daha sık geldiğinde düştü. En büyük değişim en ucuz blok alanında görüldü. Dolu blokların ya da büyük madencilerin bu ilişkide rol oynayıp oynamadığı netleşmedi.
- **F2** (major, segment 7): “İçeri girmenin geçerli bedeli” reads like an admission charge without making clear that the question is about getting a transaction into a block.  
  Proposed fix: Biz de basit bir soru sorduk: Bloklar daha seyrek geldiğinde, bir işlemin bloğa girmesi için geçerli ücret nasıl değişti?
- **F3** (major, segment 10): “Daha yavaş bloklar” describes the blocks themselves as slower, rather than saying that blocks came less often.  
  Proposed fix: <b>2016'dan 2024'e kadar bloklar daha seyrek geldiğinde ücretler daha yüksekti ve en düşük ücretler en çok arttı.</b>
- **F4** (major, segment 15): The reusable bullet drops “batches of transactions,” and “Söyleyemedik” can mean the authors did not manage to say something rather than that the evidence could not answer the questions.  
  Proposed fix: Bloklar (işlem grupları) daha doluyken ücretler daha fazla mı arttı? Ya da blokların çoğunu birkaç büyük madenci ürettiğinde mi? Verilerden bunu söyleyemeyiz.
- **F5** (major, segment 16): “Alanı tutmuş olabilir” can mean occupying or reserving space, not making less block space available.  
  Proposed fix: <b>Çalışmanın göstermediği:</b> ücretlerin neden arttığı. Bitcoin'in işlem gruplarını bloklar hâlinde ekleyen madenciler, ücretleri yükseltmek için kullanılabilir blok alanını kısıtlamış olabilir. Bu çalışma, bunu yapan bir madenci olup olmadığını söyleyemez.
- **F6** (major, segment 17): “Ucuz uç … hareket etmiş” is a literal rendering that obscures what may have changed most: the lowest fee rates.  
  Proposed fix: Aşağıda iki konu ele alınıyor: en düşük ücret oranlarının neden en çok değişmiş olabileceği ve verilerden nelerin anlaşılamayacağı.
- **F7** (major, segment 21): “En çok ucuz uç hareket etti” leaves the reader to guess that the largest change was in the lowest fee rates.  
  Proposed fix: İncelediğimiz 2016–2024 döneminde, blokların bir önceki döneme göre daha seyrek geldiği dönemlerde ücret oranları yükseldi; en çok da en düşük ücret oranları değişti.
- **F8** (major, segment 24): In the standalone chart text, “bloklar yavaş geldiğinde” can mean individual blocks were delayed. The comparison is between periods when blocks arrived more or less often.  
  Proposed fix: Bitcoin'de işlemler bir sonraki bloğu, yani yeni bir işlem grubunu bekler. Bloklar daha seyrek geldiğinde tipik ücret daha yüksekti.
- **F9** (major, segment 25): The standalone alt text uses the unexplained labels “ucuz uç” and “pahalı uç,” and “her biri %95 aralığıyla” does not clearly attach the intervals to the estimates.  
  Proposed fix: 2016–2024'te, Bitcoin'de günde %10 daha az blok üretilen iki haftalık dönemlerde blok alanı birimi başına ücretin ne kadar daha yüksek olduğunu gösteren sütun grafiği. Her tahminin %95'lik aralığı da gösteriliyor: en ucuz blok alanında +%79 (%46 ile %104 arası), ortada, yani tipik ücret oranında +%36 (%21 ile %46 arası), en pahalı blok alanında +%16 (%8 ile %24 arası).
- **F10** (major, segment 30): The repeated standalone alt text uses “ucuz uç” and “pahalı uç” without saying what is cheap or expensive, and leaves the reference of “her biri” unclear.  
  Proposed fix: 2016–2024'te, Bitcoin'de günde %10 daha az blok üretilen iki haftalık dönemlerde blok alanı birimi başına ücretin ne kadar daha yüksek olduğunu gösteren sütun grafiği. Her tahminin %95'lik aralığı da gösteriliyor: en ucuz blok alanında +%79 (%46 ile %104 arası), ortada, yani tipik ücret oranında +%36 (%21 ile %46 arası), en pahalı blok alanında +%16 (%8 ile %24 arası).
- **F11** (critical, segment 38): “Bloklar %10 yavaş geldiğinde” omits the comparative and does not clearly say that the 10% refers to fewer blocks per day.  
  Proposed fix: Günde %10 daha az blok üretildiğinde ücret oranı ne kadar daha yüksekti?
- **F12** (critical, segment 48): “Bloklar %10 yavaş geldiğinde” obscures what the 10% refers to. The wording after “kesim noktası” also leaves unclear what is summarized across blocks: it is the typical value of the per-block cutoff.  
  Proposed fix: Günde %10 daha az blok üretildiğinde, en ucuz blok alanındaki ücret oranı yaklaşık %79, en pahalı blok alanındaki ise yaklaşık %16 daha yüksekti. En ucuz blok alanı için ölçtüğümüz oran, bir bloğun alanının en ucuz onda birini belirleyen eşiktir; ortalama değildir. Bu eşiklerin bloklar arasındaki tipik değerini alıyoruz.
- **F13** (critical, segment 49): After “ilk dışarıda kalan,” the phrase “geride kalanların” can refer to the transactions left out. The proposed mechanism raises the measured fee rate of transactions that still get in.  
  Proposed fix: Bir olasılık şu: Blok alanı daraldığında en düşük teklifleri veren işlemler ilk elenenler olabilir. Bu da kimse teklifini değiştirmese bile bloğa alınan işlemlerin ücret oranını yükseltebilir.
- **F14** (major, segment 50): “Alanı tutan madenciler … ucuz ucu vurabilirdi” obscures the proposed mechanism and reads like a missed opportunity in the past rather than a possible explanation.  
  Proposed fix: Madencilerin kullanılabilir blok alanını kısıtlaması da önce en düşük ücret oranlarını etkileyebilir.
- **F15** (critical, segment 51): The title does not clearly restrict the denominator of 124 to periods with slower block production. “Bitcoin yavaş çalıştığında” can also be read as a claim about overall network performance.  
  Proposed fix: Bitcoin'in günde daha az blok ürettiği 124 iki haftalık dönemin 78'inde tipik ücret yükseldi
- **F16** (major, segment 53): “Sağa doğru uzaktaki noktalar daha yavaş dönemlerdir” does not clearly tell a reader how to read the horizontal position. It is block production relative to the preceding period that is slower, not the periods themselves.  
  Proposed fix: Bir nokta ne kadar sağdaysa, o dönemin günlük blok sayısı bir önceki döneme kıyasla o kadar düşüktü.
- **F17** (major, segment 68): The repeated alt text calls the periods themselves “daha yavaş” and obscures what moving farther right means.  
  Proposed fix: Bir nokta ne kadar sağdaysa, o dönemin günlük blok sayısı bir önceki döneme kıyasla o kadar düşüktü.
- **F18** (critical, segment 84): “Değişim, logaritma olarak” can be read as the logarithm of the change. The file reports changes in logged values.  
  Proposed fix: Grafikte 241 nokta var. Bunlar <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/outputs/pairs.csv">pairs.csv</a> dosyasındadır. Dosyada her dönem çifti için günlük blok sayısının ve en ucuz onda bir, medyan ve en pahalı onda bir için ölçülen ücret oranlarının logaritmalarındaki değişim yer alır.
- **F19** (major, segment 87): “Kimin girdiğinin seçilmesi” suggests selection of people, not selection of transactions for inclusion. “Alanın tutulması” can mean using or reserving space rather than withholding capacity.  
  Proposed fix: Ücret teklifleri, hangi işlemlerin bloğa alınacağının belirlenmesi ve kullanılabilir blok alanının kısıtlanması olası mekanizmalardır; çalışma bunların hiçbirini gözlemlemedi. Ama başka etkenler de aynı sonuçları doğurabilir. Madencilerin ya da havuzların blok alanını kısıtlaması da ücretleri yükseltebilir ve önce en ucuz işlemleri etkileyebilir.
- **F20** (critical, segment 88): “İncelenen yılların ortası” is the midpoint in time. The threshold is the median share of full blocks over the study window.  
  Proposed fix: Dolu blokların payı, incelenen yıllardaki medyan payın üzerindeyken etki daha mı güçlüydü?
- **F21** (critical, segment 88): “Tutulmuş alan” does not convey withheld capacity, and “neden kısıtladığıdır” presupposes that a miner restricted space, even though that is the open question.  
  Proposed fix: Olağan kıtlığı blok alanının kısıtlanmasından ayırt etmek için iki öngörüyü sınadık. […] Dolayısıyla açık soru, herhangi bir madencinin blok alanını kısıtlayıp kısıtlamadığı ve kısıtlayan olduysa bunu neden yaptığıdır.
- **F22** (critical, segment 91): “Her yılı sırayla dışarıda bırakmak … ücret oranlarını daha yüksek bıraktı” makes the omission sound like it changed the fees. This was a check of whether the pooled estimate kept its direction.  
  Proposed fix: 2016'dan 2024'e kadar her yılı sırayla analiz dışında bıraktığımızda da blokların daha seyrek geldiği dönemlerde ücret oranlarının daha yüksek olduğu sonucu değişmedi. Bu, birleştirilmiş tahmini sınar; her yıl için ayrı bir tahmin vermez.
- **F23** (major, segment 93): “Söyleyemediklerimiz” can mean things the authors did not manage to say. The heading is about conclusions the available evidence does not permit.  
  Proposed fix: Verilerden söyleyemeyeceklerimiz
- **F24** (major, segment 95): “Ya da nedeni değildir” can mean that the fee rate is not the cause of a payment, rather than that the measurement does not reveal why a person paid.  
  Proposed fix: Ücret oranı, bir işlemin blok alanı birimi başına teklif ettiği tutardır ve her bloğun içinde ölçülür. Herhangi bir kişinin toplamda ne kadar ödediğini veya neden ödeme yaptığını göstermez (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">bir işlemin neden ödeme olmadığı</a>).
- **F25** (major, segment 97): “Kimsenin görmediği 2027” attaches the disclosure to the year itself. The point is that nobody has seen the data for the planned check and its rules will be fixed before anyone examines those data.  
  Proposed fix: Henüz kimsenin görmediği 2027 verileri üzerinde planlanan kontrol yapılmadı. Kontrolün kuralları, bu verilere bakmadan önce belirlenecek.
- **F26** (major, segment 102): “Üstündeki işlemler” does not make clear that the transactions are above the fee-rate floor by what they offer.  
  Proposed fix: Ücret oranı tabandayken (gözlenen en düşük orandayken) blok alanının ne kadarı kullanılmadan kalıyor ve bu tabanın üzerindeki işlemler alan birimi başına ne kadar ücret teklif ediyor?
- **F27** (major, segment 109): “Alanı tuttuğunu” can mean that miners occupy or reserve space. The question is whether they make less space available.  
  Proposed fix: Bu, madencilerin kullanılabilir blok alanını kısıtladığını gösteriyor mu?
- **F28** (critical, segment 110): “Tutmadıklarını” repeats the wrong mechanism. “Hâle getireceği” does not clearly retain the hypothetical, and “testimiz netleşmedi” can mean the test procedure itself was not settled rather than that its result was unresolved.  
  Proposed fix: Hayır. Alanı kısıtlamadıklarını da göstermez. Blok alanı kısıtlansaydı, madenciliğin daha yoğun olduğu dönemlerde ücretler blok arzına daha duyarlı olurdu. Bu öngörüyü sınadık, ancak sonuç netleşmedi. Burada hiçbir ölçüm kimsenin niyetini göstermez.
- **F29** (critical, segment 112): “İkisi için de kanıt saymıyoruz” can refer to the two years rather than to evidence for or against the relationship. “Arza tepki verecek az yerleri” also obscures the possible restriction on how much the fee rate could change.  
  Proposed fix: Piyasanın ortasındaki ücret oranı çoğunlukla tabandaydı (verilerde görülen en düşük orandaydı); bu düzeyde arz değişimlerine verebildiği tepki sınırlı kalmış olabilir. Bu yılları ayrı gösteriyoruz ve bunları ilişkinin lehinde ya da aleyhinde kanıt saymıyoruz.
- **F30** (major, segment 113): “Kimseyi tanımlıyor musunuz?” asks whether the authors describe or define anyone, not whether they identify anyone.  
  Proposed fix: Herhangi bir kişinin kimliğini belirtiyor musunuz?
- **F31** (major, segment 114): “Hiçbir adres, işlem ya da kişi tanımlanmaz” reads as a statement about definitions rather than disclosure of individual records or identities.  
  Proposed fix: Hayır. Her iki haftalık dönem için özetler yayımlıyoruz. Tek tek adresleri, işlemleri ya da kişileri belirtmiyoruz; madencilik havuzlarının adlarını da vermiyoruz.
- **F32** (critical, segment 130): “Eşik üst sınırı” makes −0.5 a comparison with an upper bound of the threshold itself. The rule compares the estimate's interval upper bound with the threshold.  
  Proposed fix: H1 medyan eğim -2,89 (%95 aralık -3,62 ile -1,82; aralığın üst sınırı &lt; −0,5 eşiği): <b>desteklendi</b>.
- **F33** (major, segment 130): At the first use of “coinbase,” the term is unglossed. The later “coinbase etiketi, yani bloktaki ilk işlemin etiketi” explains the tag, but not what is being excluded from the block-weight calculation.  
  Proposed fix: getblockstats ücret oranı yüzdelik dilimleri; Bitcoin Core bunları coinbase işlemi (bloğun ilk işlemi) hariç blok ağırlığı üzerinden hesaplar; blok ağırlığı; coinbase etiketi
- **F34** (critical, segment 135): “Var olduğunu göstermez” says the timestamp does not show prior existence at all. The source makes the narrower claim that the timestamp does not prove it.  
  Proposed fix: Bitcoin zaman damgası, <b>çalıştırmadan sonra</b>, yaklaşık üç buçuk saat geçince gönderildi. Bu nedenle zaman damgası, protokolün sonuçtan önce var olduğunu kanıtlamaz; commit bizim kendi kaydımızdır.
- **F35** (critical, segment 139): “Onaylanmış bloklardan düşmesi” can imply that transactions already included in confirmed blocks were later removed. The mechanism is that lower-fee transactions fail to get into blocks in the first place.  
  Proposed fix: Daha düşük ücretli işlemlerin bloklara alınmaması, kimse teklifini değiştirmese bile bloğun p10 değerini yükseltebilir; dolayısıyla hem tekliflerin değişmesi hem de bloğa giren işlemlerin değişmesi olası mekanizmalardır.
- **F36** (major, segment 141): “Onaylanan ücret oranları” says the rates themselves are confirmed. The mix is measured among confirmed transactions.  
  Proposed fix: Varsayılan cüzdan ücretleri ve ücretlerin yeniden belirlenmesi, borsaların işlemleri toplu göndermesi ve hizmet talebi, ücret artırma ve işlem paketi seçimi ile SegWit gibi protokol değişiklikleri, onaylanan işlemlerin ücret oranlarının dağılımını veya bir bloğa ne kadar işlem sığdığını değiştirebilir. Bu etkenlerin bazıları daha çok en düşük ücretleri etkileyebilir.
- **F37** (major, segment 142): “Sıra eksikliği olan çekiliş” suggests a missing sequence or ordering. The audit checked for rank deficiency in the bootstrap draws.  
  Proposed fix: 2.000 yeniden örneklemeyi (ve blok uzunluğu ile doluluk varyantlarını) yeniden çalıştıran denetimde tanımsız ya da eksik ranklı bir örnek bulunmadı. Bu nedenle protokolün %2,5'lik tanımsız örnek kuralı devreye girmedi ve hiçbir sonuç sınıfı değişmedi.
- **F38** (critical, segment 145): “Çürüttüğünde” sets a higher threshold for a status change than “contradicts.” “Nitelendirdiğinde” also fails to say that later evidence can qualify the original result.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bir bulguyu yinelediğinde, hangi koşullarda geçerli olduğunu daha iyi ortaya koyduğunda veya bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F39** (major, segment 145): The first use of “zincir” lacks the required gloss, and “anılabilir” means the result can be mentioned, not that it can be cited by its permanent identifier.  
  Proposed fix: Her ana sonucun kalıcı bir kimliği vardır; böylece sonuca atıf yapılabilir ve sonuç izlenebilir. […] Gözlem, Bitcoin'in blokzincirinin (kısaca zincirin) gösterdiğini sayar.
- **F40** (critical, segment 148): “Daha dolu eksi daha gevşek dönemlerin eğimi” does not identify the quantity as the difference between two separately estimated slopes.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">Bulgu 3</a> · Sınıflandırma · <b>Netleşmedi</b></span><br>Daha dolu dönemlerin eğiminden daha az dolu dönemlerin eğimi çıkarıldığında, farkın medyan eğime oranı: -%49 (-%144 ile +%14).
- **F41** (major, segment 151): The repeated limitation “ya da nedeni değildir” can be read as denying that the fee rate causes a payment, instead of saying why anyone paid is not measured.  
  Proposed fix: Ücret oranı, bir işlemin blok alanı birimi başına teklif ettiği tutardır ve her bloğun içinde ölçülür. Herhangi bir kişinin toplamda ne kadar ödediğini veya neden ödeme yaptığını göstermez (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">bir işlemin neden ödeme olmadığı</a>).
- **F42** (major, segment 154): “Kimsenin görmediği 2027” obscures that it is the 2027 data that have not been seen and will not be examined until the rules are set.  
  Proposed fix: Henüz kimsenin görmediği 2027 verileri üzerinde planlanan kontrol yapılmadı. Kontrolün kuralları, bu verilere bakmadan önce belirlenecek.
- **F43** (critical, segment 157): “Dönem değeri, bloklarının medyanıdır” reads as a median of the blocks themselves. The period value is the median of the relevant per-block fee-rate percentiles.  
  Proposed fix: İkiden az işlem içeren bloklar çıkarılır. Dönem değeri, kalan blokların her biri için hesaplanan ilgili ücret oranı yüzdelik değerlerinin medyanıdır. Dönemin tüm işlemlerini tek bir grupta toplayarak hesaplanan bir yüzdelik değer değildir ve herhangi bir kullanıcının ne ödediğini göstermez.
- **F44** (critical, segment 158): “Ücret yüzdelik dilimi sıfır olan” can mean the percentile rank is zero. The exclusion applies when the fee-rate value at the percentile is zero.  
  Proposed fix: Fiyat getirisi eksik olan ya da ilgili yüzdelik dilimdeki ücret oranı sıfır olan çiftler çıkarılır.
- **F45** (major, segment 164): “Sats” is left unexplained on first use, although the glossary requires a gloss at that point.  
  Proposed fix: bloğun ücret oranı yüzdelik dilimlerini (blok ağırlığı üzerinden, coinbase hariç, sanal bayt başına sats cinsinden; bir sat, bir bitcoin'in yüz milyonda biridir)
- **F46** (critical, segment 165): “Ücret yüzdelik dilimi sıfır” again points to the percentile rank being zero, not to a zero fee-rate value at that percentile.  
  Proposed fix: fiyat getirisi eksik olan ya da ilgili yüzdelik dilimdeki ücret oranı sıfır olan çiftler.
- **F47** (major, segment 168): “Blok başına dosya” sounds like one file for each block. The unpublished item is a single file containing per-block data.  
  Proposed fix: <b>Yayımlanmayan dosya ve nedeni:</b> her bloğa ait verileri içeren dosya. Bu dosya havuz etiketlerini içeriyor ve biz havuz adlarını yayımlamıyoruz. Tam düğümü olan herkes dosyayı yeniden oluşturabilir: yukarıdaki çağrı her blok için aynı alanları verir.
- **F48** (critical, segment 183): “Pencere medyanı dolu blok payında (≥ 3.998.000 WU)” makes the weight threshold look like a condition on the share or median. The weight threshold defines a full block; the median share defines the split between periods.  
  Proposed fix: H2: Daha dolu dönemlerin eğiminden daha az dolu dönemlerin eğimi çıkarılır ve fark |medyan eğim|'e oranlanır. Dolu blok, ağırlığı ≥ 3.998.000 WU olan bloktur; dönemler, test aralığındaki medyan dolu blok payına göre ayrılır. Üst sınır ≤ −%25 ise desteklendi; diğer sınıflar protokoldedir.
- **F49** (critical, segment 186): “Her ikisi de … karşıt yöndeyse ya da önemli etkileşim yoksa” can make absence of a material interaction sufficient without applying the rule to both scenarios. “Önemli kısıtlama yönü” also attaches materiality to the restriction rather than to the interaction.  
  Proposed fix: Her sınır için birbirini dışlayan beş sınıf vardır. Genel sonuç ancak her iki sınırda da etkileşim kayda değer büyüklükte ve kısıtlama öngörüsüyle aynı yöndeyse “uyumlu” sayılır. “Desteklenmedi” kararı için karşıt yön veya kayda değer etkileşim olmaması koşulu her iki sınırın sonucunda da karşılanmalıdır. Aksi hâlde sonuç netleşmedi.
- **F50** (critical, segment 191): “Mutlak” can be read as an absolute value, which cannot be negative. The interval is for the unscaled difference between slopes, not a percentage share.  
  Proposed fix: doluluk farkı -2,82 ile 0,01 (yüzdeye çevrilmemiş eğim farkı)
- **F51** (major, segment 193): “Ortalanmış yıl” can be read as an averaged year, rather than a year variable centered by subtracting its mean.  
  Proposed fix: yoğunlaşma zamanla arttığı için arz × merkezlenmiş yıl terimi eklenir
- **F52** (critical, segment 194): “Doluluk payı” can be mistaken for the share of full blocks, especially given the study's defined measure “dolu blok payı.” The negative values are the fullness-related difference expressed relative to the slope.  
  Proposed fix: doluluğa göre eğim farkının medyan eğimin mutlak değerine oranı -%29 ile -%68
- **F53** (critical, segment 197): “Belirledi” makes Buterin's estimate sound established. “Tanımlanmış bir talep esnekliği” also misses the statistical distinction between an arithmetic reciprocal and a demand elasticity identified by the study design.  
  Proposed fix: Bitcoin'in işlem talebi esnekliğini bu iki kısa döneme dayanarak yaklaşık 0,4–0,7 olarak tahmin etti. […] Eğimimizin çarpımsal tersi olan yaklaşık 0,35, aritmetik bir hesaplamanın sonucudur; araştırma tasarımının ortaya koyduğu bir talep esnekliği değildir.
- **F54** (critical, segment 197): “Madencilerin … geciktirdiğini modeller” and “tepkinin … güçlendiğini sınarız” can be read as presupposing conduct and an effect that are only modeled and tested as a prediction.  
  Proposed fix: Madencilerin düşük ücretli işlemleri geciktirebildiği bir mekanizmayı modellerler; ücretlerin blok arzına nasıl tepki verdiğini tahmin etmezler. Bu mekanizmanın bir öngörüsünü, yani yoğunlaşma daha yüksek olsaydı arz ile ücret arasındaki tepkinin daha güçlü olacağı öngörüsünü sınadık; sonuç netleşmedi.
- **F55** (major, segment 198): “Alanı tutabileceğini” obscures the claim that miners can make less block space available. “Uygun iki haftalık çiftler” can also make each pair sound two weeks long rather than a pair of two-week periods.  
  Proposed fix: madencilerin ücretleri yükseltmek için kullanılabilir blok alanını kısıtlayabileceğini savunur. Bu çalışma, 2016'dan 2024'e kadar uygun iki haftalık dönem çiftleri üzerinden, ücret piyasasının üç noktasında arz–ücret ilişkisini ölçer
- **F56** (critical, segment 217): “Kullandıkları alan için en yüksek ücreti” can mean the highest total fee. The parenthetical “blok alanı biriminin sats cinsinden ölçüsü” then says space itself is measured in sats, rather than that the fee rate is sats per unit of space.  
  Proposed fix: Her bloğun alanı sınırlıdır. Madenciler çoğunlukla, kullandıkları blok alanının her birimi için en yüksek ücreti teklif eden işlemleri alır. Alan birimi başına bu ücrete <b>ücret oranı</b> denir (blok alanı birimi başına sats cinsinden ölçülür; bir sat, bir bitcoin'in yüz milyonda biridir).
- **F57** (major, segment 220): The standalone subtitle ends with “bloklar, her iki haftalık dönemde günde,” without a readable statement of what the chart counts per day.  
  Proposed fix: 2016–2024'te her iki haftalık dönemde Bitcoin'in günlük blok sayısı. Bloklar, Bitcoin'in yaklaşık her on dakikada bir eklediği işlem gruplarıdır.
- **F58** (critical, segment 230): “Her yılı sırayla dışarıda bırakmak … ücret oranlarını daha yüksek bıraktı” again sounds as if omitting a year affected the fees themselves. It left the direction of the combined estimate unchanged.  
  Proposed fix: 2016'dan 2024'e kadar her yılı sırayla analiz dışında bıraktığımızda da blokların daha seyrek geldiği dönemlerde ücret oranlarının daha yüksek olduğu sonucu değişmedi. Bu, birleştirilmiş tahmini sınar; her yıl için ayrı bir tahmin vermez.
- **F59** (major, segment 232): “İşlemler en çok hareket etti” says the transactions themselves moved. The heading is about the change in fees at the cheapest end, not transaction movement.  
  Proposed fix: En ucuz işlemlerin ücret oranları en çok değişti
- **F60** (critical, segment 234): “Bloklar %10 yavaş gelirken” does not clearly express a 10% lower block arrival rate, the comparison to which the three fee-rate estimates refer.  
  Proposed fix: Günde %10 daha az blok üretildiğinde ücretler en ucuz blok alanında yaklaşık %79 daha yüksekti (aralık %46 ile %104); ortada yaklaşık %36, en pahalı blok alanında ise yaklaşık %16 daha yüksekti (aralık %8 ile %24).
- **F61** (critical, segment 235): “Geride kalanların” can refer to the excluded transactions, reversing which transactions account for the higher measured rate. “Alanı tuttuğu … işlemleri vururdu” obscures the separate hypothetical about withholding space.  
  Proposed fix: Bir olasılık şu: Alan kıt olduğunda en düşük ücret teklifini veren işlemler ilk elenenler olabilir. Bu da kimse teklifini değiştirmese bile bloğa alınan işlemlerin ücret oranını yükseltebilir. […] Bir piyasada madenciler kullanılabilir blok alanını kısıtlasaydı, bundan yine önce en ucuz işlemler etkilenirdi.
- **F62** (critical, segment 239): “Alanı tutmuş olsaydı” obscures the hypothesized capacity restriction. “Tepki, olsa olsa daha zayıftı” can read as ruling out a stronger response, whereas the point estimates lean weaker and the next sentence explicitly says one interval allows a stronger response.  
  Proposed fix: Madenciler ücretleri yükseltmek için kullanılabilir blok alanını kısıtlasaydı, blokların çoğunu birkaç büyük madencilik havuzu bulduğunda bunu yapmak daha kolay olurdu. […] Her iki tahmin de kısıtlama öngörüsünün tersine işaret etti: bir fark varsa, madenciliğin daha yoğun olduğu dönemlerde tepki daha zayıftı.
- **F63** (critical, segment 240): “Açıkça daha çok yükseltmedi” can be read as clear evidence of no additional increase. The title says the evidence for an additional increase was not clear.  
  Proposed fix: Bitcoin'de bloklar daha doluyken ücretlerin daha fazla arttığı netleşmedi
- **F64** (critical, segment 241): “Açıkça daha yüksek ücret anlamına gelmedi” puts the emphasis on a negative result rather than on the lack of a clear result.  
  Proposed fix: Bloklar, Bitcoin'in işlem gruplarıdır. Daha dolu blokların daha yüksek ücretlerle birlikte görülüp görülmediği netleşmedi.
- **F65** (critical, segment 242): “Ücretler açıkça daha çok yükselmedi” can be read as a clear finding that fees did not rise more, instead of a finding that neither interval settles the question.  
  Proposed fix: 2016–2024 için noktalar tahminleri, çizgiler %95'lik aralıkları gösteriyor. Hiçbir aralık, bloklar (işlem grupları) daha doluyken ya da blokların çoğunu birkaç büyük madenci üretirken Bitcoin ücretlerinin daha fazla artıp artmadığını netleştirmiyor.
- **F66** (critical, segment 248): The repeated alt text “ücretler açıkça daha çok yükselmedi” again risks presenting an unresolved question as evidence of no additional increase.  
  Proposed fix: 2016–2024 için noktalar tahminleri, çizgiler %95'lik aralıkları gösteriyor. Hiçbir aralık, bloklar (işlem grupları) daha doluyken ya da blokların çoğunu birkaç büyük madenci üretirken Bitcoin ücretlerinin daha fazla artıp artmadığını netleştirmiyor.
- **F67** (critical, segment 254): “Aralık sıfırı keser, bu yüzden açıktır” makes the interval sound open, rather than the question remaining unresolved. “Yüksek ölçü” and “düşük ölçü” can also refer to the sizes of the estimates rather than to the upper- and lower-bound scenarios.  
  Proposed fix: Doluluk tahmininin aralığı sıfırı kesiyor; bu nedenle doluluk sorusu netleşmedi. Yoğunlaşma için kuralımız, iki ölçümün birbiriyle uyumlu olmasını ve etkinin yeterince büyük, ayrıca öngörülen yönde olmasını gerektiriyordu. Üst sınır senaryosundaki tahmin aralığının tamamı sıfırın sağında (kısıtlama öngörüsünün tersine, daha zayıf bir tepki); alt sınır senaryosundaki aralık ise sıfırı kesiyor. Bu nedenle yoğunlaşma sorusu da netleşmedi.
- **F68** (critical, segment 267): “Mutlaka görünmezdi” means the activity definitely would not show up. “Would not necessarily show up” allows it to be visible or invisible in the totals.  
  Proposed fix: Bu çalışma, havuzların kullanılabilir blok alanını hiçbir zaman kısıtlamadığını gösteremez. Tek bir havuz bunu yapsaydı, bu durum toplu sonuçlarda görünmeyebilirdi.
- **F69** (critical, segment 269): “Hiçbir sayım” generalizes the limitation beyond the two counts in the paragraph. “İkisi için de kanıt saymıyoruz” can refer to the two years, not to evidence for or against the relationship.  
  Proposed fix: Bu iki sayım da tabanın ücret oranını sınırladığını göstermez. Bu sonuç, ücretlerin tepki veremediğini ya da sıfıra yakın tepkiye tabanın yol açtığını da göstermez. Bu yılları ayrı olarak betimliyoruz ve bunları ilişkinin lehinde ya da aleyhinde kanıt saymıyoruz.
- **F70** (major, segment 271): “Uyumlu ilişki” translates “fitted relationship” as a compatible relationship, rather than a relationship estimated by fitting a model.  
  Proposed fix: Çizgi, bitcoin fiyatı hesaba katılarak verilere uydurulan modelin tahmin ettiği ilişkiyi gösterir.
- **F71** (major, segment 274): “Kimin girdiğinin seçilmesi” again suggests selection of people, and “alanın tutulması” obscures the restriction of available space.  
  Proposed fix: Ücret teklifleri, hangi işlemlerin bloğa alınacağının belirlenmesi ve kullanılabilir blok alanının kısıtlanması olası mekanizmalardır; çalışma bunların hiçbirini gözlemlemedi.
- **F72** (major, segment 275): “Alanı tutan … en ucuz işlemleri vurabilir” obscures the proposed mechanism: offering less usable block space could raise fees and affect the lowest-fee transactions first.  
  Proposed fix: Madencilerin ya da havuzların kullanılabilir blok alanını kısıtlaması da ücretleri yükseltebilir ve önce en düşük ücretli işlemleri etkileyebilir.
- **F73** (critical, segment 276): “Blokların kısmen boş bırakılıp bırakılmadığı ve ücretlerin o sırada yükselip yükselmediği” separates what the English presents as a joint test: whether fees rise while blocks have room and transactions are waiting. “Kısıtlamanın tersi” omits that the comparison is to the prediction, and “neden kısıtladığı” presupposes actual restriction.  
  Proposed fix: Bu açıklamaları ayırt etmek için, işlemler beklerken bloklar kısmen boş bırakıldığı hâlde ücretlerin yükselip yükselmediğine (bu çalışmada sınanmadı) ve havuz yoğunlaşması arttıkça etkinin güçlenip güçlenmediğine bakılabilir. Yoğunlaşma testimizin sonucu netleşmedi. Arz çarpı yıl terimini ekleyen kontrol ise (bu terim zaman etkilerini ortadan kaldırmaz) kısıtlama öngörüsünün tersine işaret etti. Açık soru, herhangi bir madencinin blok alanını kısıtlayıp kısıtlamadığı ve kısıtlayan olduysa bunu neden yaptığıdır.
- **F74** (major, segment 300): After listing three scripts, the semicolon leaves it unclear which script reruns and verifies the test. The English assigns that function to the rebuild script only.  
  Proposed fix: <b>Kod (MIT):</b> <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#code">dondurulmuş test betiği, grafik betiği ve yeniden oluşturma betiği</a>. Son betik, testi dönem tablosundan yeniden çalıştırır ve sonucun yayımlanan çıktıyla aynı olup olmadığını kontrol eder.
- **F75** (critical, segment 303): “Zaman damgası sırayı göstermez” is broader than “does not prove the order.” The limitation is on what the timestamp can establish as proof.  
  Proposed fix: Tek çalıştırmasından önce dahili bir commit ile donduruldu. Bitcoin zaman damgası çalıştırmadan sonra oluşturulduğu için olayların sırasını kanıtlamaz.
- **F76** (major, segment 307): “Önceki araştırma kontrolleri” can mean previous checks performed by the project, rather than checks of prior research.  
  Proposed fix: Önceki çalışmaların incelenmesi: başlangıçta A aşaması; protokol dondurulmadan önce kapasite kısıtlaması üzerine B aşaması
- **F77** (major, segment 313): “Manifestosu” means a manifesto or declaration. This is the protocol's technical manifest, called “manifest” in segment 303.  
  Proposed fix: P020 manifest dosyasının Bitcoin zaman damgası, çalıştırmadan sonra gönderildi

## Could not verify

- The English in segments 96 and 152 does not explicitly identify the two quantities meant by “both.” The Turkish preserves that ambiguity.
- Segment 186 does not unambiguously say whether a mixed pair of classifications—one opposite and one showing no material interaction—is sufficient for “not supported.” The protocol would be needed to verify that case.
- Linked Turkish pages and the rendered charts were not supplied, so exact linked-page heading matches and the placement of chart text could not be checked.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation obscures which fee levels and block counts were compared, and in several places it risks turning an unresolved result into a finding of no effect.

- **F78** (critical, segment 2): “Dolu bloklar, büyük gruplar: belirsiz” drops both what was unresolved—whether either factor mattered—and the fact that the groups are mining groups. “Bloklar yavaşken” also obscures that blocks arrived less frequently.  
  Proposed fix: 2016–2024'te Bitcoin blokları daha seyrek geldiğinde ücretler daha yüksek olma eğilimindeydi; yüzde olarak en çok düşük ücretler arttı. Blokların dolu olmasının veya büyük madenci gruplarının rol oynayıp oynamadığı netleşmedi.
- **F79** (critical, segment 13): “Her gün bir önceki döneme göre daha az blok” can mean that every individual day had to meet the condition. The comparison is between daily block counts for successive two-week periods.  
  Proposed fix: 2016'dan 2024'e kadar, günlük blok (işlem grubu) sayısının bir önceki döneme göre daha düşük olduğu iki haftalık dönemlerde Bitcoin ücretleri daha yüksek olma eğilimindeydi.
- **F80** (major, segment 14): “Ucuz ücretler”, “ucuz uç” and “pahalı uç” are literal renderings that obscure which fee levels the figures describe.  
  Proposed fix: <b>Yüzde olarak en çok düşük ücretler arttı.</b> Günlük blok sayısı onda bir daha düşük olduğunda ücretler, ücret aralığının alt ucunda yaklaşık %79, üst ucunda ise %16 daha yüksekti.
- **F81** (major, segment 15): “Blokların daha fazlası” can mean a larger absolute count rather than a larger share of the blocks. “Söyleyemedik” can sound as if the authors were unable to voice an answer rather than unable to determine it.  
  Proposed fix: Bloklar (işlem grupları) daha doluyken ücretler daha fazla mı arttı? Ya da blokların daha büyük bir payını birkaç büyük madenci grubu ürettiğinde mi? Bunu belirleyemedik.
- **F82** (major, segment 17): “Ucuz uç ... hareket etmiş olabilir” does not clearly tell the reader that it is the low end of the fee range that may have changed the most in percentage terms.  
  Proposed fix: Aşağıda, düşük ücretlerin yüzde olarak neden en çok değişmiş olabileceğini ve verilerden neleri belirleyemediğimizi ele alıyoruz.
- **F83** (major, segment 21): “Yüzde olarak en çok ucuz uç hareket etti” leaves the subject of the largest percentage change unclear.  
  Proposed fix: İncelediğimiz 2016–2024 döneminde, blokların bir önceki döneme göre daha seyrek geldiği dönemlerde ücret oranları daha yüksek olma eğilimindeydi; yüzde olarak en büyük değişim düşük ücretlerde görüldü.
- **F84** (major, segment 23): “Bitcoin'in ortadaki ücreti” does not identify the typical fee clearly in a standalone chart title.  
  Proposed fix: Günde %10 daha az işlem grubu olduğunda Bitcoin'de tipik ücret yaklaşık %36 daha yüksekti
- **F85** (major, segment 26): “Ucuz uç (%10 noktası)” does not identify the plotted point as the low-fee cutoff.  
  Proposed fix: Düşük ücret eşiği (%10)
- **F86** (major, segment 28): “Pahalı uç (%90 noktası)” does not identify the plotted point as the high-fee cutoff.  
  Proposed fix: Yüksek ücret eşiği (%90)
- **F87** (major, segment 31): “Ucuz uç (%10 noktası)” does not identify the plotted point as the low-fee cutoff.  
  Proposed fix: Düşük ücret eşiği (%10)
- **F88** (major, segment 33): “Pahalı uç (%90 noktası)” does not identify the plotted point as the high-fee cutoff.  
  Proposed fix: Yüksek ücret eşiği (%90)
- **F89** (major, segment 35): “Ucuz ve pahalı uçlar kesim noktalarıdır” and “bir bloktaki yerin ... onda birini işaretleyen” obscure the fact that the cutoffs are fee rates separating the cheapest and dearest tenths of block space.  
  Proposed fix: <b>Nasıl okunur:</b> Günlük blok sayısının bir önceki döneme göre %10 daha düşük olduğu iki haftalık dönemlerde tipik ücret oranı yaklaşık %36 daha yüksekti. Düşük ücret eşiğinde yaklaşık %79, yüksek ücret eşiğinde yaklaşık %16 daha yüksekti. Bu iki eşik, blok alanının en düşük ücretli onda birini ve en yüksek ücretli onda birini ayıran ücret oranlarıdır. Rakamlar, fiyat hareketleri hesaba katılarak hesaplanan model tahminleridir. İnce çizgiler, verilerle uyumlu değer aralığını (%95) gösterir.
- **F90** (major, segment 40): “Ucuz uç (%10 noktası)” does not identify the plotted point as the low-fee cutoff.  
  Proposed fix: Düşük ücret eşiği (%10)
- **F91** (major, segment 44): “Pahalı uç (%90 noktası)” does not identify the plotted point as the high-fee cutoff.  
  Proposed fix: Yüksek ücret eşiği (%90)
- **F92** (major, segment 48): “Alan başına” does not clearly specify a unit of block space. “Ucuz uç ... hareket etti” and “bloklar arasındaki tipik değer olarak alınmıştır” obscure which fee rate changed and how the low-fee cutoff was summarized across blocks.  
  Proposed fix: Ücret piyasasında tek bir fiyat yoktur. Bazı işlemler için birim blok alanı başına düşük, bazıları için yüksek ücret teklif edilir. Yüzde olarak düşük ücret eşiğindeki değişim çok daha büyüktü: günlük blok sayısı %10 daha düşük olduğunda bu eşikteki ücret oranı yaklaşık %79, yüksek ücret eşiğindeki oran ise yaklaşık %16 daha yüksekti. Düşük bir ücretin büyük bir yüzdesi yine de küçük bir tutar olabilir; dolayısıyla bu, parasal tutar olarak en büyük artışın düşük ücretlerde olduğunu göstermez. Düşük ücret eşiği, blok alanının en düşük ücretli onda birini ayıran ücret oranıdır; bu bir ortalama değil, bir eşiktir. Burada bu eşiğin bloklar genelindeki tipik değeri kullanılır.
- **F93** (major, segment 53): “Sağa daha uzak noktalar” can mean points farther from the right, reversing the direction in the chart.  
  Proposed fix: Daha sağdaki noktalar, blokların daha seyrek geldiği dönemleri gösterir.
- **F94** (major, segment 68): “Sağa daha uzak noktalar” can mean points farther from the right, reversing the direction in the chart.  
  Proposed fix: Daha sağdaki noktalar, blokların daha seyrek geldiği dönemleri gösterir.
- **F95** (major, segment 87): “Bir okuma, olağan kıtlıktır” obscures that scarcity is a possible explanation. “Kimin girdiği” can refer to people rather than transactions. “Alanın tutulması” does not convey withholding block space, and “alanı tutan madenciler” can read as though such miners were observed.  
  Proposed fix: Olası bir açıklama olağan kıtlıktır: blok sayısı az olduğunda ücret oranları yükselir; yüzde olarak en büyük artış düşük ücretlerde görülür. Ücret teklifi verme, hangi işlemlerin bloklara alınacağını seçme ve blok alanının bir kısmını bilerek boş bırakma burada olası mekanizmalardır; hiçbiri gözlemlenmedi. Ancak başka etkenler de aynı sonuçları doğurabilir. Madencilerin veya madencilik havuzlarının blok alanının bir kısmını bilerek boş bırakması da ücretleri yükseltebilir ve önce en düşük ücretli işlemleri etkileyebilir. Fiyat dalgalanması sırasında faaliyetin aniden artması gibi, madenciliği ve talebi birlikte etkileyen bir gelişme de bu ikisi arasında bağlantı kurabilir.
- **F96** (major, segment 120): “Değerlerine kıyasla çok daha fazla ücret taşıyor” reads as a comparison between the amount of fees and the coins' value, rather than between their share of fees and their share of value.  
  Proposed fix: [Bitcoin'de düşük tutarlı coin'lerin toplam ücretlerdeki payı, toplam değerdeki paylarından çok daha yüksek]
- **F97** (critical, segment 124): The Turkish title in brackets starts with “büyük coin'ler” and omits the cited finding's 2014–25 period. The English title retains it, but the Turkish rendering does not.  
  Proposed fix: [2014–25'te yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak son dönemde fark azaldı]
- **F98** (critical, segment 125): “0,01 BTC'den küçük coin'ler” replaces transaction outputs with coins, changing the unit of observation and departing from the fixed glossary.  
  Proposed fix: Yaşları hesaba katıldığında, 0,01 BTC'nin altındaki çıktılar, ücret oranlarının en düşük olduğu iki haftalık dönemlerde daha sık mı harcandı?
- **F99** (critical, segment 143): “979.892'ye kadar bloklar” leaves it unclear whether 979.892 is a block count or the final block height covered.  
  Proposed fix: Alan: Ekonomik kısıtlar · Çalışma · Her tam zorluk dönemi; 979.892 blok yüksekliğine kadar olan bloklar (Aralık 2026); test dönemi 2016–2024; 2025–26 betimleyici · Veriler kendi tam düğümümüzden
- **F100** (critical, segment 166): “Kalan blokların medyanı” makes blocks themselves the quantity being summarized. The period value is the median across blocks of the corresponding per-block fee-rate statistic.  
  Proposed fix: <b>Ücret oranı:</b> getblockstats verilerindeki ücret oranı yüzdelikleri (Bitcoin Core: blok ağırlığına göre 10., 50. ve 90. yüzdeliklerdeki ücret oranları; coinbase işlemi hariç; sat/vB). İkiden az işlem içeren bloklar bu medyanlara katılmaz. Her yüzdelik için dönem değeri, kalan bloklardaki ilgili ücret oranlarının medyanıdır. Bu değer, dönemdeki tüm işlemler bir araya getirilerek hesaplanan bir yüzdelik değildir ve herhangi bir kullanıcının ne ödediğini göstermez. Tahminler regresyon sonuçlarıdır (istatistiksel tahminler); sayım değildir.
- **F101** (critical, segment 174): “Ücret yüzdelik dilimi sıfır olan” can be read as a percentile rank of zero. The exclusion is for a fee-rate value of zero at the relevant percentile.  
  Proposed fix: fiyat getirisi eksik olan ya da ilgili yüzdelikteki ücret oranı sıfır olan çiftler.
- **F102** (major, segment 230): “İki haftalık dönemlerin bunun ... üstünde ve ... altında seyrettiğini” compares the periods themselves with 144 blocks a day. The line compares the observed daily block counts with that target.  
  Proposed fix: Bitcoin&#x27;in kuralları günlük blok (işlem grubu) sayısını 144 düzeyinde tutmayı hedefler. Çizgi, 2016'dan 2024'e kadar gözlenen günlük blok sayısının kimi iki haftalık dönemlerde bu hedefin epey üstünde, kimilerinde ise epey altında kaldığını gösterir.
- **F103** (major, segment 232): “İki haftalık dönemlerin bunun ... üstünde ve ... altında seyrettiğini” compares the periods themselves with 144 blocks a day. The line compares the observed daily block counts with that target.  
  Proposed fix: Bitcoin&#x27;in kuralları günlük blok (işlem grubu) sayısını 144 düzeyinde tutmayı hedefler. Çizgi, 2016'dan 2024'e kadar gözlenen günlük blok sayısının kimi iki haftalık dönemlerde bu hedefin epey üstünde, kimilerinde ise epey altında kaldığını gösterir.
- **F104** (major, segment 239): “Her yılı sırayla dışarıda bırakmak ... ücret oranlarını daha yüksek bıraktı” makes removing years sound like something that affected the fees, rather than a check that left the estimated relationship intact.  
  Proposed fix: 2016'dan 2024'e kadar her yılı sırayla analiz dışında bıraktığımızda da blokların daha seyrek geldiği dönemlerde ücret oranlarının daha yüksek olduğu sonucu değişmedi. Bu, tüm yıllar birlikte kullanılarak elde edilen tahmini sınar; her yıl için ayrı bir tahmin değildir.
- **F105** (major, segment 241): “Ucuz uç hareket etti” does not tell a reader seeing the heading alone what changed.  
  Proposed fix: Yüzde olarak en çok düşük ücretler değişti
- **F106** (major, segment 243): “Ucuz uç ... hareket etti” obscures the subject, and “ucuz ve pahalı uç arasındaki fark” can be read as the difference between fee levels rather than the difference between their percentage increases.  
  Proposed fix: Yüzde olarak düşük ücretlerdeki değişim çok daha büyüktü. Günlük blok sayısı %10 daha düşük olduğunda ücret oranları düşük ücret eşiğinde yaklaşık %79 (aralık %46 ile %104), ortada yaklaşık %36, yüksek ücret eşiğinde ise yaklaşık %16 (aralık %8 ile %24) daha yüksekti. Düşük ve yüksek ücret eşiklerindeki yüzdesel artışlar arasındaki fark, Duyarlılık analizleri bölümünde listelenen her ek kontrolde korundu.
- **F107** (critical, segment 249): “Açıkça daha çok yükselmedi” can mean that the fees clearly did not rise more. The English says that a larger rise was not clear.  
  Proposed fix: Bitcoin ücretlerinin daha dolu bloklarla veya daha büyük madenci gruplarıyla daha fazla artıp artmadığı netleşmedi
- **F108** (critical, segment 251): “Ücretler açıkça daha çok yükselmedi” can turn an unresolved result into a clear negative finding. The caption also leaves “bunların daha fazlası” vague where the comparison concerns the share of blocks made by a few large groups.  
  Proposed fix: Noktalar ve verilerle uyumlu değer aralıkları, 2016–2024: Bitcoin blokları (işlem grupları) daha seyrek geldiğinde, blokların daha dolu olması ya da birkaç büyük madenci grubunun blokların daha büyük bir payını üretmesi durumunda ücretlerin daha fazla artıp artmadığı netleşmedi.
- **F109** (critical, segment 257): “Ücretler açıkça daha çok yükselmedi” can turn an unresolved result into a clear negative finding. The caption also leaves “bunların daha fazlası” vague where the comparison concerns the share of blocks made by a few large groups.  
  Proposed fix: Noktalar ve verilerle uyumlu değer aralıkları, 2016–2024: Bitcoin blokları (işlem grupları) daha seyrek geldiğinde, blokların daha dolu olması ya da birkaç büyük madenci grubunun blokların daha büyük bir payını üretmesi durumunda ücretlerin daha fazla artıp artmadığı netleşmedi.
- **F110** (major, segment 278): “Bir tabanın bağlayıcı olduğu” and “tabanın düz sonuca yol açtığı” obscure the limitation: the counts do not establish that a lower bound constrained fees or caused the near-zero response.  
  Proposed fix: Bu sayımların hiçbiri bir alt sınırın ücretleri fiilen kısıtladığını göstermez. Ücretlerin tepki vermesinin mümkün olmadığını ya da sıfıra yakın tepkinin bu alt sınırdan kaynaklandığını da göstermez.
- **F111** (major, segment 283): “Bir okuma, olağan kıtlıktır” obscures that scarcity is a possible explanation. “Kimin girdiğinin seçilmesi” suggests selection of people, and “alanın tutulması” does not clearly convey withholding block space.  
  Proposed fix: Olası bir açıklama olağan kıtlıktır: blok sayısı az olduğunda ücret oranları yükselir; yüzde olarak en büyük artış düşük ücretlerde görülür. Ücret teklifi verme, hangi işlemlerin bloklara alınacağını seçme ve blok alanının bir kısmını bilerek boş bırakma burada olası mekanizmalardır; hiçbiri gözlemlenmedi.
- **F112** (major, segment 284): “Alanı tutan madenciler” can read as though the authors had identified miners withholding space, rather than presenting withholding as a hypothetical mechanism. “Madenciliği ve talebi birlikte oynatan” can also suggest deliberate manipulation where the English only describes a factor affecting both.  
  Proposed fix: Ancak başka etkenler de aynı sonuçları doğurabilir. Madencilerin veya madencilik havuzlarının blok alanının bir kısmını bilerek boş bırakması da ücretleri yükseltebilir ve önce en düşük ücretli işlemleri etkileyebilir. Fiyat dalgalanması sırasında faaliyetin aniden artması gibi, madenciliği ve talebi birlikte etkileyen bir gelişme de bu ikisi arasında bağlantı kurabilir.

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 125 narrows an open research question to the past and omits the study period from the Turkish rendering of the linked title.

- **F113** (major, segment 125): “Daha sık mı hareket etti?” asks what happened in the past, whereas “Do the smallest coins move more often” asks about a possible pattern without limiting the question to past periods.  
  Proposed fix: Ücret oranlarının daha düşük olduğu dönemlerde en düşük tutarlı coin'ler daha sık mı hareket eder?
- **F114** (critical, segment 125): “Büyük Bitcoin coin'leri daha sık harcandı, ancak son dönemde fark azaldı” omits “In 2014–25.” The dates appear in the retained English title but not in the Turkish title, so Turkish readers lose the period covered by the finding.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin'leri daha sık harcandı, ancak son dönemde aradaki fark azaldı]
