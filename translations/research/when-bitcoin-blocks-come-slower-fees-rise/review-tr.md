# Translation review: /tr/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `69bed239a7a9e9b6ea1c5ec2ab1376f8cf5ecfce277efd52c7ff4c4274b64618`; 27478 tokens in, 16926 out; about $0.11.

## Verdict

Only after the fixes below. The Turkish obscures the main finding in several prominent places, including what slowed down, what the reported percentages measure, and what changed most. Several technical passages also need correction to preserve the test rules, the distinction between a hypothesis and a finding, and the study’s limitations.

## Findings

- **F1** (major, segment 1): “Bitcoin blokları yavaşladığında” suggests that the blocks themselves slow down. The title is about blocks arriving less often.  
  Proposed fix: Bitcoin blokları daha seyrek geldiğinde ücretler yükselir
- **F2** (major, segment 2): “yavaş geldiğinde … hızlı geldiğinde” loses the comparison in “more slowly … faster,” and “en çok ucuz uçta” leaves the location of the largest fee-rate change unclear.  
  Proposed fix: 2016 ile 2024 arasında Bitcoin'de bloklar daha seyrek geldiğinde ücret oranları yükseldi, daha sık geldiğinde düştü. En büyük değişim, piyasanın düşük ücretli kesimindeydi. Blok doluluğu ve madencilik havuzlarının yoğunlaşmasına ilişkin sorular açık kaldı.
- **F3** (major, segment 4): “Bitcoin blokları yavaşladığında” does not identify the change as a decline in the frequency of block arrivals.  
  Proposed fix: Bitcoin blokları daha seyrek geldiğinde ücretler yükselir
- **F4** (major, segment 5): “içeri girmenin fiyatı” leaves it unclear who or what is getting in. The question is about the price of getting a transaction included in a block.  
  Proposed fix: Kullanıma sunulan blok alanı azaldığında, bir işlemi bloğa dahil ettirmenin fiyatı ne olur?
- **F5** (critical, segment 8): “en çok en ucuz işlemler hareket etti” makes the transactions themselves sound as if they moved. The finding is that their fee rates changed the most.  
  Proposed fix: <b>2016 ile 2024 arasında bloklar %10 daha seyrek geldiğinde tipik ücret oranı yaklaşık %36 daha yüksekti; ücret oranı en çok en ucuz işlemlerde değişti.</b>
- **F6** (major, segment 11): The bold summary “Daha yavaş bloklar” can be read as a statement about individual blocks rather than the frequency of their arrival.  
  Proposed fix: <b>Bloklar daha seyrek, ücretler daha yüksek:</b>
- **F7** (critical, segment 12): “En ucuz işlemler en çok değişti” followed by “yaklaşık %79 daha yüksek” and “yaklaşık %16 daha yüksek” does not identify fee rates as the quantities that were higher.  
  Proposed fix: <b>Ücret oranı en çok en ucuz işlemlerde değişti:</b> piyasanın düşük ücretli kesiminde yaklaşık %79 daha yüksekti (<dfn>%95 aralık</dfn>: %46 ile %104 arası), yüksek ücretli kesiminde ise yaklaşık %16 daha yüksekti (<dfn>%95 aralık</dfn>: %8 ile %24 arası).
- **F8** (major, segment 14): “blok alanını geri tutmadığı anlamına da gelmez” obscures the alternative that the results do not rule out: individual pools withholding some capacity.  
  Proposed fix: Bu sonuç herhangi bir madencinin neyi amaçladığını söyleyemez. Tek tek havuzların blok alanının bir bölümünü kullanıma açmamış olabileceğini de dışlamaz.
- **F9** (critical, segment 19): “Her blok sınırlı miktarda yer alır” says the block takes up space rather than offering limited capacity. “bu ücrete ücret oranı denir” then equates a fee with a fee rate and makes selection sound based on the highest total fee. The unit must also retain the glossary’s “sats.”  
  Proposed fix: Her blokta sınırlı yer vardır. Madenciler çoğunlukla kullandıkları alanın birimi başına en yüksek ücreti ödeyen işlemleri seçer. Birim alan başına ödenen bu ücrete <b>ücret oranı</b> denir (blok alanı birimi başına sats cinsinden ölçülür; bir sat, bir bitcoinin yüz milyonda biridir).
- **F10** (major, segment 28): “full node'umuzdan” leaves a key data-source term untranslated instead of using the fixed Turkish term “tam düğüm.”  
  Proposed fix: kendi tam düğümümüzden elde edilen blok başına istatistikler
- **F11** (major, segment 29): “Bloklar yavaşladığında” does not say that blocks arrived less often.  
  Proposed fix: Bloklar daha seyrek geldiğinde ücretler yükselir
- **F12** (major, segment 32): “Daha hızlı bloklar” can describe individual blocks rather than more frequent block arrivals.  
  Proposed fix: Bloklar daha sık, ücretler daha düşük
- **F13** (major, segment 34): “art arda gelen 241 zorluk dönemi çiftinin” can make the 241 pairs sound consecutive, rather than the two periods within each pair. “bloklar hızlandığında” also fails to name the frequency of arrivals.  
  Proposed fix: 2016'dan 2024'e, birbirini izleyen zorluk dönemlerinden oluşturulan 241 çiftin saçılım grafiği: bloklar daha sık geldiğinde medyan ücret oranı düştü, daha seyrek geldiğinde yükseldi.
- **F14** (major, segment 36): “Daha yavaş bloklar” does not identify the axis direction as less frequent block arrivals.  
  Proposed fix: Bloklar daha seyrek geliyor
- **F15** (major, segment 37): “Daha hızlı bloklar” does not identify the axis direction as more frequent block arrivals.  
  Proposed fix: Bloklar daha sık geliyor
- **F16** (major, segment 39): “uydurulan ilişki” reads as a fabricated relationship, not one fitted to the data.  
  Proposed fix: Turuncu çizgi: ilişkiyi gösteren ve verilere uyumlandırılan model.
- **F17** (major, segment 40): “art arda gelen 241 zorluk dönemi çiftinin” can attach consecutiveness to the pairs instead of the periods within each pair; “bloklar hızlandığında” obscures what changed.  
  Proposed fix: 2016'dan 2024'e, birbirini izleyen zorluk dönemlerinden oluşturulan 241 çiftin saçılım grafiği: bloklar daha sık geldiğinde medyan ücret oranı düştü, daha seyrek geldiğinde yükseldi.
- **F18** (major, segment 42): “Daha yavaş bloklar” does not identify the axis direction as less frequent block arrivals.  
  Proposed fix: Bloklar daha seyrek geliyor
- **F19** (major, segment 43): “Daha hızlı bloklar” does not identify the axis direction as more frequent block arrivals.  
  Proposed fix: Bloklar daha sık geliyor
- **F20** (major, segment 45): “uydurulan ilişki” reads as a fabricated relationship rather than a fitted relationship.  
  Proposed fix: Turuncu çizgi: ilişkiyi gösteren ve verilere uyumlandırılan model.
- **F21** (major, segment 46): “art arda gelen bir dönem çifti” does not clearly say that the two periods within the pair are consecutive. “Noktalar … eğilir” depicts points tilting rather than a pattern in their positions, and “uydurulan ilişki” suggests fabrication rather than a statistical fit.  
  Proposed fix: <b>Nasıl okunur:</b> her nokta, birbirini izleyen iki dönemden oluşan bir çifti gösterir. Sağa doğru gidildikçe blokların önceki döneme göre daha sık geldiği, yukarı doğru gidildikçe medyan ücret oranının arttığı görülür. Noktalar sol üstten sağ alta doğru uzanan bir örüntü oluşturur: blokların daha seyrek gelmesi daha yüksek ücretlerle birlikte görülmüştür. Çizgi, bitcoin fiyatı hesaba katılarak verilere uyumlandırılan modelin gösterdiği ilişkidir.
- **F22** (major, segment 47): “full node'umuzdan” does not use the fixed Turkish term for the data source.  
  Proposed fix: kendi tam düğümümüzden elde edilen blok başına istatistikler
- **F23** (critical, segment 49): “En ucuz işlemler en çok değişti” says that the transactions themselves changed. The text below measures the change in fee rates.  
  Proposed fix: Ücret oranı en çok en ucuz işlemlerde değişti
- **F24** (major, segment 63): “full node'umuzdan” does not use the fixed Turkish term for the data source.  
  Proposed fix: kendi tam düğümümüzden elde edilen blok başına istatistikler
- **F25** (major, segment 64): “madencilerin alanı geri tuttuğu” does not clearly convey the hypothesized withholding of block capacity. This is the alternative explanation for the same pattern.  
  Proposed fix: Madencilerin blok alanının bir bölümünü kullanıma açmadığı bir piyasada da bundan ilk etkilenenler en ucuz işlemler olurdu.
- **F26** (critical, segment 66): “Son çalışma bu kuralları aynı geçmişe karşı denetledi” makes the final run sound like a separate study and obscures the limitation that the rules were applied to the same data already explored.  
  Proposed fix: Nihai çalıştırmada bu kurallar aynı geçmiş verilere uygulandı; bu, daha önce incelenmemiş veriler üzerinde yapılan bağımsız bir test değildi.
- **F27** (critical, segment 68): “bir şey varsa” does not convey the hedge in “if anything,” and “madencilik daha yoğunlaştığında” implies a change over time rather than a comparison at higher concentration. “alanı geri tutuyorsa” is also unclear about withholding capacity.  
  Proposed fix: Madenciler ücretleri yükseltmek için blok alanının bir bölümünü kullanıma açmasaydı, bunu birkaç büyük madencilik havuzu blokların çoğunu bulduğunda yapmak daha kolay olurdu; dolayısıyla madenciliğin daha yoğun olduğu durumlarda etkinin daha güçlü olması beklenirdi. […] Her iki ölçümde de tahminler kısıtlama öngörüsünün ters yönündeydi: madenciliğin daha yoğun olduğu durumlarda tahminler, varsa, daha zayıf bir tepkiye işaret ediyordu.
- **F28** (major, segment 74): “Yoğunlaşma (düşük)” reads as a group of periods with low concentration. The label identifies the lower-bound assignment scenario.  
  Proposed fix: Yoğunlaşma (alt sınır)
- **F29** (major, segment 75): “Yoğunlaşma (yüksek)” reads as a group of periods with high concentration. The label identifies the upper-bound assignment scenario.  
  Proposed fix: Yoğunlaşma (üst sınır)
- **F30** (major, segment 80): “Yoğunlaşma (düşük)” labels a concentration level rather than the lower-bound assignment scenario.  
  Proposed fix: Yoğunlaşma (alt sınır)
- **F31** (major, segment 81): “Yoğunlaşma (yüksek)” labels a concentration level rather than the upper-bound assignment scenario.  
  Proposed fix: Yoğunlaşma (üst sınır)
- **F32** (critical, segment 83): “aynı yönde olmasını” reduces agreement under the rule to agreement in direction. “yüksek ölçüm” and “düşük ölçüm” also make the two assignment scenarios sound like high and low observed concentration.  
  Proposed fix: Yoğunlaşma için kuralımız, iki ölçümün aynı sonuca varmasını gerektiriyordu: üst sınır senaryosuna ait aralık tümüyle sıfırın sağında kalır (daha zayıf tepki; kısıtlama öngörüsünün tersi), ancak alt sınır senaryosuna ait aralık sıfırı keser. Bu nedenle yoğunlaşma sorusu da açık kalır.
- **F33** (major, segment 84): “full node'umuzdan” does not use the fixed Turkish term for the data source.  
  Proposed fix: kendi tam düğümümüzden elde edilen blok başına istatistikler
- **F34** (critical, segment 85): “mutlaka görünmezdi” can mean the behavior definitely would not show up. The English says it would not necessarily show up. “alanı geri tutmak” also obscures the specific action.  
  Proposed fix: Bu sonuçlar, havuzların blok alanının bir bölümünü kullanıma açmamazlık etmediğini gösteremez. Tek bir havuz bunu yapsa bile bunun bu toplamlara yansıması şart değildir.
- **F35** (major, segment 87): “düz sonucun tabandan kaynaklandığını” does not clearly identify the result for which causation is not established: the near-zero estimated response.  
  Proposed fix: Bu, ücretlerin tepki veremeyeceğini ya da tepki tahmininin sıfıra yakın çıkmasına ücret tabanının yol açtığını göstermez.
- **F36** (major, segment 91): “Bu belirsizliği … sınırlandırıyoruz” reads as reducing uncertainty. The method instead uses scenarios to assess the bounds without guessing which pool found an unlabelled block.  
  Proposed fix: Hangi havuzun bulduğunu tahmin etmek yerine bu belirsizliği sınır senaryolarıyla değerlendiriyoruz.
- **F37** (major, segment 95): “Alanı geri tutan” obscures the hypothesized action of withholding block capacity.  
  Proposed fix: Madenciler ya da havuzlar blok alanının bir bölümünü kullanıma açmayarak ücretleri yükseltebilir ve önce en ucuz işlemleri etkileyebilir.
- **F38** (critical, segment 96): “testimiz çözülmedi” can suggest that the test was unfinished rather than that the result was unresolved. “kısıtlamanın tersi yönünü gösterdi” also loses the reference to the prediction and is stronger than “pointed the other way.”  
  Proposed fix: Yoğunlaşma testimiz soruyu açık bıraktı; zamanın geçişini hesaba katan ek bir kontrol ise kısıtlama öngörüsünün ters yönüne işaret etti. Dolayısıyla açık soru, herhangi bir madencinin blok alanını kısıtlayıp kısıtlamadığı ve kısıtladıysa bunu neden yaptığıdır.
- **F39** (major, segment 98): “Blokların ılımlı yavaşlaması” describes the blocks themselves as slowing down rather than a modest decline in their arrival frequency.  
  Proposed fix: Blokların geliş sıklığındaki küçük bir düşüş, ücret oranlarında büyük bir artışla birlikte görüldü; oransal artış en çok piyasanın düşük ücretli kesiminde oldu.
- **F40** (major, segment 101): “ücretleri yükseltmek için alanı geri tutabileceğini” leaves it unclear what Lehar and Parlour argue miners can withhold.  
  Proposed fix: madencilerin ücretleri yükseltmek için blok alanının bir bölümünü kullanıma açmayabileceğini savunur.
- **F41** (major, segment 103): “2027 dönemlerinde sınandığında” can mean the test takes place during those periods, rather than using their data. “bloklar yavaşladığında” again leaves the change in arrival frequency implicit.  
  Proposed fix: Henüz kimsenin görmediği 2027 dönemlerine ait verilerle sınadığımızda, bloklar daha seyrek geldiğinde ücretler yine yükseliyor mu?
- **F42** (major, segment 107): “Bloklar yavaş geldiği sırada” replaces a recent pattern of slow arrivals with simultaneity. “bitcoin'e bir yatırım olarak bakışı da ifade etmez” does not clearly preserve the disclaimer that this is not an investment view.  
  Proposed fix: Blokların bir süredir seyrek geldiği bir zamanda bitcoin gönderirseniz, özellikle genellikle asgari ücreti ödüyorsanız, daha fazla ödemeyi bekleyin. Bu, herhangi bir madencinin niyeti hakkında hiçbir şey söylemez ve bitcoin'in bir yatırım olarak değerlendirilmesine ilişkin bir görüş değildir.
- **F43** (major, segment 110): “sanal bayt başına sat” changes the fixed unit label from “sats.”  
  Proposed fix: sanal bayt başına sats cinsinden
- **F44** (major, segment 111): “neden hiç değişiyor?” is an unidiomatic rendering of “why … at all” and can be mistaken for a question about why it never changes.  
  Proposed fix: Blokların geliş sıklığı neden değişiyor?
- **F45** (major, segment 113): “alanı geri tuttuğunu” does not clearly identify the action being asked about: withholding some block space.  
  Proposed fix: Bu, madencilerin blok alanının bir bölümünü kullanıma açmadığını gösteriyor mu?
- **F46** (critical, segment 114): “testimiz çözülmedi” can imply that the test was not completed. The test was run, but it did not settle the prediction. “Geri tutmadıklarını” also leaves the action unclear.  
  Proposed fix: Hayır. Blok alanının bir bölümünü kullanıma açmaktan kaçınmadıklarını da göstermez. Madenciliğin daha yoğun olduğu durumlarda alan kısıtlamasının ücretleri daha duyarlı hâle getireceği öngörüsünü sınadık, ancak sonuç bu soruyu açık bıraktı. Buradaki hiçbir ölçüm kimsenin niyetini ortaya koymaz.
- **F47** (major, segment 117): “Kimseyi tanımlıyor musunuz?” asks whether anyone is described or defined, rather than whether anyone is identified.  
  Proposed fix: Herhangi bir kişinin kimliğini tespit ediyor musunuz?
- **F48** (critical, segment 118): “Hiçbir adres, işlem ya da kişi tanımlanmaz” does not clearly give the privacy assurance that no individual address, transaction or person is identified.  
  Proposed fix: Hayır. Her iki haftalık dönem için toplamları yayımlıyoruz. Hiçbir adresi, işlemi ya da kişiyi tekil olarak belirtmiyoruz; madencilik havuzlarının adlarını da vermiyoruz.
- **F49** (critical, segment 130): “varsa bir düzeltme bildirimi” does not clearly promise notification of any correction. In “yalnızca güncellemeleri göndermek için, bizim adımıza,” the exclusivity attaches only to the purpose, not to processing solely on the project’s behalf.  
  Proposed fix: Yalnızca yeni bir yayın olan haftalarda haftada bir e-posta göndeririz. Yapılan her düzeltmeyi ayrıca bildiririz. Reklam yok; tek tıkla abonelikten çıkabilirsiniz. Adresleri asla satmıyoruz. Buttondown bu adresleri yalnızca bizim adımıza ve güncellemeleri göndermek için işler.
- **F50** (critical, segment 135): “8 çiftlik bloklar” does not clearly specify 8 period pairs per bootstrap block. “eşik üst sınır” makes the upper bound sound like a property of the threshold. “HHI çeyrekler arası aralığı üzerinde” also obscures the concentration change to which the interaction estimate refers.  
  Proposed fix: In the bootstrap description: “(her biri 8 dönem çiftinden oluşan bloklar, 2.000 yeniden örnekleme, yüzdelik yöntemi)”. In H1: “(%95: -3,62 ile -1,82; karar eşiği: aralığın üst sınırı &lt; −0,5)”. Start H3 with: “H3 yoğunlaşma etkileşimi, HHI'daki çeyrekler arası aralık büyüklüğünde bir artış için, |eğim|in payı olarak:”.
- **F51** (major, segment 137): “H2 ve H1b bunu nitelendirir” and “ucuz uç sonucuyla … nitelendirilmiş ilişki” obscure what the pre-set rule does and which supported result qualifies the main conclusion.  
  Proposed fix: Önceden belirlenen yorumlama kuralına göre H3 belirsiz kaldığında sonuç, ilişki ve dolulukla sınırlanır; H2 ve H1b ise bu sonucun kapsamını belirler. H2 desteklenmediği için doluluğa ilişkin cümle çıkarılır. Sonuçta blok arzı ile ücret oranları arasındaki ilişki ve bu ilişkinin piyasanın düşük ücretli kesiminde daha güçlü olduğunu gösteren, önceden belirlenmiş ve desteklenmiş H1b sonucu kalır. Doluluk bir bulgu olarak bildirilmez.
- **F52** (major, segment 138): “979.892'ye kadar bloklar” does not say that 979.892 is a block height rather than a count of observations, and “full node'umuzdan” does not use the glossary term.  
  Proposed fix: Alan: Ücret piyasası · Çalışma · 979.892 yüksekliğindeki bloğa kadar (Aralık 2026) tüm tam zorluk dönemleri · Test aralığı: 2016–2024; 2025–26 betimsel · Veriler kendi tam düğümümüzden
- **F53** (critical, segment 140): “asgari uygun örneklemi … sürümlenecek, test edilecek ve zaman damgası vurulacaktır” reads as if the actual confirming sample will be versioned before it is seen. The passage refers to the minimum eligible sample requirement.  
  Proposed fix: Tek yıllık çalıştırma betiği, uygun örneklem için gereken asgari büyüklük ve sonuçları yorumlama kuralları, herhangi bir 2027 dönemi incelenmeden önce sürümlenecek, test edilecek ve bunlara zaman damgası vurulacaktır.
- **F54** (critical, segment 143): “onaylanan bloklardan çıkması” can mean transactions are removed from already confirmed blocks. The proposed selection mechanism is that lower-fee transactions stop getting included, even if bids do not change. “daha düşük bir tabanda” can also be mistaken for the fee floor rather than a lower starting value.  
  Proposed fix: Daha düşük bir başlangıç değerindeki daha büyük bir yüzdesel değişim, sat/vB cinsinden ya da toplam ücretlerde daha büyük bir değişim anlamına gelmeyebilir. Daha düşük ücretli işlemlerin onaylanan bloklara artık dahil edilmemesi, kimse teklifini değiştirmese bile bloğun p10'unu yükseltebilir; dolayısıyla hem teklif verme hem de seçilim olası mekanizmalardır.
- **F55** (critical, segment 145): “borsa toplu işlemleri” can mean bulk trades instead of exchanges batching transactions. “onaylanan ücret oranları” suggests the rates themselves are approved, and “bir bloğun ne kadar tuttuğu” can mean what a block costs rather than how much it can hold. “talebi izler” and “kontrol etmez” also obscure the demand relationship and the limits of the price control.  
  Proposed fix: <b>Sınanmamış alternatifler:</b> cüzdanların varsayılan ücret ayarları ve ücretlerin yeniden belirlenmesi, borsaların işlemleri toplu hâlde göndermesi ve hizmetlere olan talep, ücret artırma ve paket seçimi ile SegWit gibi protokol değişiklikleri, onaylanan işlemlerin ücret oranı bileşimini ya da bir bloğa sığan işlem miktarını değiştirebilir. Bu etkenlerden bazıları daha çok piyasanın düşük ücretli kesimini etkiler. Blok doluluğu da taleple birlikte değişir. İkinci dönemin bitcoin fiyat getirisini modele dahil etmek, işlem talebinin, oynaklığın ya da rejim değişikliklerinin etkilerini hesaba katmaz. Bunların hiçbiri burada sınanmamıştır.
- **F56** (critical, segment 146): “sıra eksikliği olan çekim” suggests a problem with order rather than a bootstrap draw with a rank-deficient design matrix. This changes what the audit found absent.  
  Proposed fix: 2.000 yeniden örneklemeyi ve blok uzunluğu ile doluluk varyantlarını yeniden çalıştıran denetimde, tahmini tanımsız olan ya da tasarım matrisi tam ranklı olmayan hiçbir yeniden örnek bulunmadı. Bu nedenle protokolün %2,5'lik tanımsız yeniden örnekleme kuralı devreye girmedi ve hiçbir sonuç sınıfı değişmedi.
- **F57** (major, segment 147): “daha gevşek -1,98” does not identify the comparison group as the less-full periods. “yalnızca keşif amaçlı yön” also obscures that the direction is exploratory, not a finding.  
  Proposed fix: <b>Doluluk: yön yalnızca keşif niteliğinde:</b> nokta tahminleri (daha dolu dönemler -3,39; daha az dolu dönemler -1,98) keşif aşamasında olduğu gibi sıradan rekabetin öngördüğü yöne işaret ediyor. Ancak H2 belirsiz kalıyor ve 3.990.000 WU eşiğine dayanan tanım işareti tersine çeviriyor (+%31, -%16 ile +%114). Bu yön bir bulgu değildir.
- **F58** (major, segment 149): “anılabilir” refers to mention rather than citation. “bir bulguyu yinelediğinde, nitelendirdiğinde ya da çeliştiğinde” does not clearly distinguish replication, qualification and contradiction as the three ways later evidence can change a status.  
  Proposed fix: Her ana sonucun kalıcı bir kimliği vardır; böylece sonuca atıf yapılabilir ve sonuç izlenebilir. […] Durum yalnızca sonraki kanıtlar bulguyu yeniden ortaya koyduğunda, bulgunun kapsamına bir sınırlama getirdiğinde ya da bulguyla çeliştiğinde değişir. Bu rapor asla yeniden yazılmaz.
- **F59** (critical, segment 150): “günlük blok sayısındaki her log puanı için” is unclear about the denominator: it is a log-point change in daily block count between consecutive periods, not a level of daily block count.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">F1</a> · Gözlem · <b>Desteklendi</b></span><br>2016–2024'te, fiyat getirisi kontrol edildiğinde, art arda gelen zorluk dönemleri arasında günlük blok sayısındaki her bir log puanlık değişime karşılık medyan blok ücret oranı -2,89 log puan değişti (-3,62 ile -1,82).
- **F60** (critical, segment 152): “Daha dolu eksi daha gevşek dönemlerin eğimi” does not make clear that one group's slope is subtracted from the other group's slope, and “gevşek” does not name the less-full group.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">N1</a> · Sınıflandırma · <b>Çözülmedi</b></span><br>Daha dolu dönemlerin eğimi ile daha az dolu dönemlerin eğimi arasındaki fark (daha dolu eksi daha az dolu), medyan eğimin payı olarak: -%49 (-%144 ile +%14).
- **F61** (major, segment 153): “Yoğunlaşma çeyrekler arası aralığı üzerinde eğimdeki değişim” obscures that the estimate is for an increase in concentration equal to the interquartile range.  
  Proposed fix: Yoğunlaşma endeksinde çeyrekler arası aralık büyüklüğünde bir artışa karşılık gelen eğim değişimi, eğimin payı olarak:
- **F62** (major, segment 158): “Δlog blok/gün üzerinde” obscures that the predictor is the change in the log of the daily block count.  
  Proposed fix: H1: Δlog(günlük blok sayısı) değişkenine göre medyan ücret oranının eğimi. Üst sınır &lt; −0,5 ise desteklenir; alt sınır &gt; −0,5 ise desteklenmez
- **F63** (critical, segment 164): “pencere medyanındaki dolu blok payında (≥ 3.998.000 WU) bölünmüş” makes the WU threshold look like a threshold for a share. It defines which individual blocks count as full; the median share then splits the periods.  
  Proposed fix: H2: eğim(daha dolu dönemler) − eğim(daha az dolu dönemler), |medyan eğim|in payı olarak. Ağırlığı ≥ 3.998.000 WU olan bloklar dolu sayılır; dönemler, dolu blok payının test aralığındaki medyanına göre ikiye ayrılır. Üst sınır ≤ −%25 ise desteklenir; diğer sınıflar protokolde belirtilmiştir.
- **F64** (critical, segment 167): In “her ikisi de ters yönde ya da önemli bir etkileşim yoksa,” the no-material-interaction clause can be read as sufficient on its own. The rule applies to both bounds. “HHI çeyrekler arası aralığı üzerinde” also obscures the size of the concentration increase used to express the effect.  
  Proposed fix: H3: Her yoğunlaşma sınırı için, HHI'da çeyrekler arası aralık büyüklüğünde bir artışa karşılık gelen eğim değişiminin |eğim|e oranı (negatif değer = kısıtlama öngörüsünün yönü). Her sınır için birbirini dışlayan beş sınıf vardır. Genel sonuç yalnızca her iki sınır da kısıtlama öngörüsü yönünde kayda değer bir etki gösterirse “tutarlı” sayılır. “Desteklenmez” kararı için her iki sınırın da ters yöne ya da kayda değer bir etkileşim olmadığına işaret etmesi gerekir. Diğer durumlarda soru açık kalır.
- **F65** (critical, segment 171): “her karar değişmedi” can mean not every decision changed. The English says none changed.  
  Proposed fix: <b>Bootstrap blok uzunluğu 4 ve 16 çift:</b> hiçbir karar değişmedi.
- **F66** (major, segment 173): “3.990.000 WU'da doluluk” can read as a result for blocks at exactly that weight. It is a sensitivity check using that weight as the threshold for calling a block full.  
  Proposed fix: <b>Doluluk eşiği 3.990.000 WU alındığında:</b>
- **F67** (major, segment 174): “ortalanmış yıl” does not clearly distinguish a centered year variable from an averaged year value.  
  Proposed fix: (yoğunlaşma zamanla arttığı için modele arz × merkezlenmiş yıl etkileşimi eklenir)
- **F68** (critical, segment 175): “doluluk payı -%29 ile -%68” identifies the figures as shares of full blocks, rather than the fullness-related difference in slopes expressed relative to the median slope magnitude.  
  Proposed fix: doluluk grupları arasındaki eğim farkının |medyan eğim|e oranı -%29 ile -%68
- **F69** (critical, segment 178): “yaklaşık iki saate kadar sıra dışı olabilir” says timestamps can be unusual, not that they can be out of chronological order relative to the block sequence.  
  Proposed fix: Blok zaman damgalarını madenciler belirler. Zaman damgalarının kronolojik sırası blok sırasıyla örtüşmeyebilir; ters sıralamadaki fark yaklaşık iki saate kadar çıkabilir. Bu, iki haftalık süreye göre küçüktür.
- **F70** (critical, segment 179): “dönem değeri, bloklarının medyanıdır” makes the blocks themselves sound like the quantity whose median is taken. The inputs are the individual blocks’ corresponding fee-rate percentiles.  
  Proposed fix: Her yüzdelik için dönem değeri, o dönemdeki blokların ilgili ücret oranı yüzdeliklerinin medyanıdır. Bu değer, dönemin tüm işlemlerini bir araya getirerek hesaplanan bir yüzdelik değildir ve herhangi bir kullanıcının ödediği ücreti de göstermez.
- **F71** (critical, segment 180): “ücret yüzdeliği sıfır” can be read as a percentile of total fees, rather than of fee rates. “daha gevşek grup” leaves it unclear which fullness group receives periods exactly at the median.  
  Proposed fix: Fiyat getirisi eksik olan ya da ücret oranı yüzdelik değeri sıfır olan çiftler çıkarılır. Fiyat getirisi ve kovaryatlar ikinci döneme aittir. Dolu blok payı tam olarak medyana eşit olan dönem, daha az dolu dönemler grubuna girer.
- **F72** (major, segment 181): “daha dolu/daha gevşek ayrımı” does not clearly identify the second group as periods with a lower full-block share.  
  Proposed fix: <b>Dolu blok payı:</b> bir dönemde ağırlığı ≥ 3.998.000 WU olan blokların payı. Daha dolu ve daha az dolu dönemler arasındaki ayrım, test aralığındaki medyan paya (0,095) göre sabitlenmiştir.
- **F73** (critical, segment 182): “yanlış etiketlenmiş etiketleri” obscures a measurement limitation: neither scenario handles blocks whose tags identify the wrong pool.  
  Proposed fix: Bu senaryoların hiçbiri yanlış havuzu gösteren etiketleri ya da ortak denetim altındaki havuzları hesaba katmaz.
- **F74** (critical, segment 185): “belirledi” is stronger than the cited approximate estimate. “dokuz yıllık her zorluk dönemi” can make each difficulty period sound nine years long. “güçlendiğini sınıyoruz” and “bu test çözülmedi” obscure the distinction between a prediction and a test that left it unresolved.  
  Proposed fix: For Buterin, use “Bitcoin'in işlem talebi esnekliğini yaklaşık 0,4–0,7 olarak tahmin etti”. For this study’s coverage, use “İki ayrı dönem yerine dokuz yıl içindeki tüm zorluk dönemlerini kapsar; piyasanın düşük ve yüksek ücretli kesimleri ayrı ayrı ölçülmüştür.” For the concentration test, use “Bu mekanizmanın bir öngörüsünü sınadık: yoğunlaşma arttığında ücretlerin arzdaki değişime daha güçlü tepki vereceği. Test bu soruyu açık bıraktı.”
- **F75** (major, segment 186): “ücretleri yükseltmek için alanı geri tutabileceğini” leaves unclear what miners are hypothesized to withhold.  
  Proposed fix: madencilerin ücretleri yükseltmek için blok alanının bir bölümünü kullanıma açmayabileceğini savunur.
- **F76** (major, segment 199): “P020 manifestosunun” suggests a declaration of principles rather than the technical manifest that was timestamped.  
  Proposed fix: P020 manifest dosyasının Bitcoin zaman damgası, çalıştırmadan sonra gönderildi (17:01:47 UTC)
- **F77** (major, segment 205): “ücret yüzdelikleri” can identify the published fields as percentiles of fees rather than the fee-rate percentiles defined and used in the study.  
  Proposed fix: ücret oranı yüzdelikleri
- **F78** (major, segment 206): After the semicolon, “testi … yeniden çalıştırır” has no clear subject. The English assigns the reproduction check specifically to the rebuild script, not the chart script or the scripts collectively.  
  Proposed fix: Replace the text after the link with: “. Yeniden oluşturma betiği, testi dönem tablosundaki verilerle yeniden çalıştırır ve sonucun yayımlanan çıktıyla aynı olup olmadığını denetler.”
- **F79** (major, segment 207): “manifestosu” misidentifies the technical manifest as a manifesto.  
  Proposed fix: <b>Protokol:</b> P020, manifest dosyası ve Bitcoin zaman damgasıyla birlikte <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#protocol">protokol klasöründe</a>.
- **F80** (major, segment 234): “bağımsız genel arşivler” describes general archives, not archives that are both independent and publicly accessible.  
  Proposed fix: Yayımlandığında sayfa, verileri ve kodu bağımsız ve kamuya açık arşivlere kaydedilir; böylece bu site artık erişilebilir olmasa bile bunlara erişilebilir.

## Could not verify

- The rendered scatterplot was not supplied. Segment 38 describes axis values as changes, whereas segment 44 names the levels. The Turkish follows each English label, but the plotted units cannot be checked from the supplied segments.
