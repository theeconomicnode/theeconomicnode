# Translation review: /tr/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `50d7ebf4ec765787b045647beb5e3edf060bad5d0d702a3c434a74586f3dcd48`; 41248 tokens in, 15161 out; about $0.23.

## Verdict

Only after the fixes below. The translation drops a limitation from the search description, presents some hypothetical effects as facts, and blurs the distinction between blocks arriving late and blocks carrying later timestamps. The methods text also needs corrections to the data-separation disclosure, the analysis timeline, and several descriptions of what was measured.

## Findings

- **F1** (major, segment 1): “Madenciler” drops the restriction to Bitcoin miners, and “yavaşlatabilirdi” can suggest an opportunity that was not taken, prejudging the title question.  
  Proposed fix: Bitcoin madencileri ağı birlikte yavaşlatabilir. Peki yavaşlattılar mı?
- **F2** (critical, segment 2): “Küçük etkiler dışlanamaz” omits isolated effects. “Madencilerin sonraki ayarda” also leaves the standalone description without Bitcoin or an explicit reference to the difficulty adjustment.  
  Proposed fix: 2009–2026 arasında Bitcoin madencilerinin bir sonraki zorluk ayarında madenciliği kolaylaştırmak için yavaşladığına veya bloklara yazılan zamanları kaydırdığına dair kanıt bulunmadı; küçük ya da tekil etkiler dışlanamaz.
- **F3** (major, segment 4): “Madenciler” does not identify whose miners are meant, and “yavaşlatabilirdi” can imply that they did not in fact slow the network down.  
  Proposed fix: Bitcoin madencileri ağı birlikte yavaşlatabilir. Peki yavaşlattılar mı?
- **F4** (major, segment 5): “Kayıtlı zamanlar üzerinde bir itme” is a literal rendering that obscures the observed quantity: a shift in the times written on blocks.  
  Proposed fix: Ortalamada, önemli sayılacak büyüklükte ne bir yavaşlama ne de bloklara yazılan zamanlarda bir ileri kayma saptadık.
- **F5** (major, segment 12): “Blok süreleri” can mean the duration of individual blocks. The standalone finding needs to distinguish elapsed time between blocks from the times written on them.  
  Proposed fix: <b>Bitcoin'in 235 iki haftalık döneminde, ağ genelindeki ortalamada ne bloklar arasındaki sürelerde ne de bloklara yazılan zamanlarda önemli sayılacak büyüklükte bir örüntü görüldü.</b>
- **F6** (major, segment 15): “Her iki haftanın son gününde” can mean the last day of both weeks rather than the last day of each two-week period. That changes which days are compared.  
  Proposed fix: İki haftalık dönemlerin son gününde bloklar, ortadaki günlere kıyasla ortalama yalnızca %1,6 daha yavaş geldi. Bu, önemli sayılması için yeterli değildi; eşiği %5 olarak belirlemiştik.
- **F7** (major, segment 16): “Bloklara yazılan zamanlar ne kadar geçti?” reads like a question about how much time elapsed, not how far ahead the recorded times were. “Her iki haftanın” also obscures that there is one last block per two-week period.  
  Proposed fix: Bloklara yazılan zamanlar beklenenden ne kadar ilerideydi? İki haftalık dönemlerin son bloğuna yazılan zaman, ortalama 74 saniye ilerideydi; önemli sayılacak farkı 600 saniye olarak belirlemiştik.
- **F8** (major, segment 17): “Bir yıl grubu son günde daha yavaş görünüyordu” makes the group of years, rather than block production in those years, the thing that appeared slower.  
  Proposed fix: Yılların bir bölümünde bloklar son gün daha yavaş gelmiş gibi görünüyordu: test ettiğimiz veri yarısında %5,1, diğer yarıda %0,8. Bu yıl grubunu ayrı olarak test etmedik.
- **F9** (major, segment 23): “Bitcoin elinde bulunduruyor” leaves the opening condition grammatically unclear, and “zaman damgası itmesi” obscures what was measured.  
  Proposed fix: Bitcoin'i elinizde bulunduruyor ya da kullanıyorsanız, iki haftada bir yapılan ayar blokların yaklaşık her on dakikada bir gelmesini sağlayan kurallardan biridir. Ağ genelinde, ortalama olarak, önemli sayılacak büyüklükte ne bir yavaşlama ne de bloklara yazılan zaman damgalarında bir ileri kayma saptadık.
- **F10** (major, segment 24): “Herkes kendisininkini açık bıraktığında” makes the second part of the heating analogy sound like another collective choice. The English contrasts the collective saving with each person's individual incentive.  
  Proposed fix: Paylaşılan bir dairede herkes kendi ısıtıcısının ayarını kısarsa herkesin faturası düşer; ama her bir kişi kendi ısıtıcısını açık bırakırsa daha sıcak kalır.
- **F11** (major, segment 25): “İşlem grupları … daha yavaş ilerledi” makes the standalone title sound as though batches were processed more slowly. The chart measures the pace at which batches of transactions were added.  
  Proposed fix: Bitcoin'de işlem grupları arasındaki süre 14 günün sonuncusunda olağandan %1,4 daha uzundu
- **F12** (major, segment 26): “235 dönemin günlük ortalaması” can be read as one overall daily average. The subtitle says the average across periods is shown separately for each day.  
  Proposed fix: Yeni bloklar iki haftalık dönemin sonuna doğru daha yavaş mı geldi? 235 dönemin ortalaması, gün gün
- **F13** (major, segment 27): “Bitcoin hiçbir zaman her zamankinden %1,4'ten fazla yavaş olmadı” can read as a claim about all of Bitcoin's history, rather than the daily averages plotted in this chart.  
  Proposed fix: Çizgi grafik: 14 günün her biri için bir nokta. Her nokta 235 iki haftalık dönemin ortalamasını gösterir. Bu ortalamalara göre bloklar hiçbir gün olağandan %1,4'ten fazla yavaş gelmedi; en yavaş gün 14. gündü. %5'teki kesik çizgi yalnızca ölçek içindir.
- **F14** (major, segment 33): “Bitcoin hiçbir zaman her zamankinden %1,4'ten fazla yavaş olmadı” can read as a claim about all of Bitcoin's history, rather than the daily averages plotted in this chart.  
  Proposed fix: Çizgi grafik: 14 günün her biri için bir nokta. Her nokta 235 iki haftalık dönemin ortalamasını gösterir. Bu ortalamalara göre bloklar hiçbir gün olağandan %1,4'ten fazla yavaş gelmedi; en yavaş gün 14. gündü. %5'teki kesik çizgi yalnızca ölçek içindir.
- **F15** (major, segment 39): “On dört günün tamamından geçen” can suggest that the line passes exactly through every point. “Geç bir yavaşlama” does not clearly locate the hypothetical slowdown toward the end of the period.  
  Proposed fix: Bu nokta, on dört günün tamamına uydurulan düz çizgiye göre +%1,4 düzeyindedir. Dönemin sonuna doğru bir yavaşlama olsaydı bu nokta muhtemelen yükselirdi, ancak çizgi bu yükselişin bir kısmını yansıtırdı.
- **F16** (critical, segment 45): “Aynı karşılaştırma dönem ortasından çıkarıldıktan sonra” says the comparison was subtracted from the middle of the period. The quantity subtracted was the result of making the same comparison in the middle of the period.  
  Proposed fix: Dönem ortasında yapılan aynı karşılaştırmanın sonucu çıkarıldığında değer bir yarıda −%0,8, öbüründe +%1,6 oldu; iki değer de sıfırdan %2'den az sapıyordu.
- **F17** (critical, segment 46): “Eğiliminin yaklaşık %1,5 içinde” can be read as a share of the trend rather than a deviation from it. “Son günü yükseltme” also fails to identify the plotted value as the thing that would rise.  
  Proposed fix: Gün gün bakıldığında, iki haftalık profil neredeyse düzdür: her günün değeri eğilimden en fazla yaklaşık %1,5 sapar. Ayardan önce bir yavaşlama olsaydı son günün değeri muhtemelen yükselirdi, ancak düz çizgi böyle bir yükselişin bir kısmını yansıtırdı.
- **F18** (critical, segment 48): “Blokları 32 ile 131 saniye geride kaldı” reads as an actual block delay. Although “ran … behind” is ambiguous in isolation, the subtitle and alt text establish that the chart reports later recorded timestamps.  
  Proposed fix: Bitcoin'de iki haftalık dönemlerin son bloklarına yazılan zamanlar beklenenden 32 ila 131 saniye ilerideydi
- **F19** (critical, segment 49): “Blok, ortalama kaç saniye geç” describes how late the block was, not how far ahead the time written on it was.  
  Proposed fix: İki haftalık dönemin son bloğuna yazılan zaman ortalama kaç saniye ilerideydi? Yıl gruplarına göre
- **F20** (major, segment 72): “Her sütun … tek başına test edilmedi” leaves the column as the apparent subject of the limitation. “Yakındaki kayıtlı zamanlar” also fails to say what is nearby: the other blocks whose recorded times provide the reference.  
  Proposed fix: Her sütun, test edilen veri yarısındaki bir yıl grubunun ortalamasını gösterir. Yıl grupları ayrı ayrı test edilmedi; diğer veri yarısında farklı değerler elde edildi (2022–26 için −12 saniye). “Beklenenden geç” ifadesi gerçek zamana değil, yakın bloklara yazılan zamanlara göre ölçülen farkı belirtir.
- **F21** (critical, segment 81): “Bir grup … oynatmış olabilir” makes the last sentence a conjecture about what a group might actually have done. The English states what a group could do without these data being able to trace it.  
  Proposed fix: Bir grup ortalamayı bu verilerle izlenemeyecek biçimlerde değiştirebilir.
- **F22** (critical, segment 84): “Aynı karşılaştırmayı … dönem ortasından çıkardık” reverses the apparent subtraction: it is the comparison calculated in the middle of the period that is subtracted from the end comparison.  
  Proposed fix: Sonra, ayardan uzak olan dönem ortasında aynı karşılaştırmayı yaptık ve o sonucu son gün için elde ettiğimiz sonuçtan çıkardık (<a href="/glossary/#last-day-slowdown">tanım</a>).
- **F23** (major, segment 85): “Son bloğa giren aralığı ondan çıkan aralıkla” does not clearly identify the two pairs of blocks. “Fazla geç yazılmış bir zaman” can refer to when the entry was made, rather than to the value entered.  
  Proposed fix: Saat testinde, bir önceki blok ile son blok arasındaki süreyi, son blok ile bir sonraki blok arasındaki süreyle karşılaştırdık. Son bloğa yazılan zaman olması gerekenden ilerideyse ilk aralık uzar, ikincisi kısalır (<a href="/glossary/#timestamp-shift">tanım</a>).
- **F24** (critical, segment 88): “En çok üç sınır” reads as an upper limit of three, not as the three most important limitations. “Sınır” can also be mistaken for a numerical threshold in this study.  
  Proposed fix: En önemli üç sınırlılık şunlardır:
- **F25** (critical, segment 99): “Kesin değil” changes “not obviously” into a statement about certainty. “Düşürür … bulur” turns an illustrative conditional into a categorical claim. “Herkese” includes the miners who shut down, whereas the English assigns most of the gain to everyone else.  
  Proposed fix: Yavaşlamanın kazanç sağlayacağı açık değil. Örneğin, diğer her şey aynı kalsaydı, son günün %5 daha yavaş geçmesi bir sonraki dönemin zorluğunu yaklaşık %0,36 düşürürdü; böylece iki hafta boyunca birim iş başına biraz daha fazla blok bulunurdu. Bu, ölçülen etkinin büyüklüğü değildir. Makinelerini kapatan madenciler, makineler kapalı kaldığı sürece bulabilecekleri bloklardan vazgeçer ve kazancın büyük kısmı diğer madencilere gider.
- **F26** (major, segment 101): “Anlamlı bir ortalama itme” is opaque and can suggest a test of statistical significance rather than the absence of an average timestamp shift large enough to matter.  
  Proposed fix: Test edilen dönemlerde ağ genelindeki ortalama zamanlamayı ölçtük ve zaman damgalarında önemli sayılacak büyüklükte bir ortalama ileri kayma saptamadık.
- **F27** (critical, segment 103): “Yapılacak … ayrıca bildirilir” implies that a rerun will happen. The English says what would be done if there were a later rerun.  
  Proposed fix: Analiz daha yeni bloklarla yeniden çalıştırılsaydı, sonuçlar tarihli bir güncelleme olarak ayrıca yayımlanırdı. Sonuç değişseydi yeni bir sürüm yayımlanır, bu sürüm de korunurdu.
- **F28** (critical, segment 121): “Çift numaralı dönem verileri fiziksel olarak da saklanmadı” can mean that the data were not stored. The disclosure is that the data were not physically withheld from access.  
  Proposed fix: Protokol dondurulmadan önce çift numaralı dönemlere ilişkin hiçbir sonuç hesaplanmadı; ancak bu dönemlerin verileri fiziksel olarak ayrı tutulmadı.
- **F29** (major, segment 121): “S saniye cinsinden bir vekildir” uses a word ordinarily read as a person acting on someone's behalf. It does not clearly identify S as a proxy rather than a direct measurement.  
  Proposed fix: S, saniye cinsinden dolaylı bir göstergedir; saatteki bir değişikliğin doğrudan ölçümü değildir:
- **F30** (critical, segment 125): “Zorluk dönemleri 16 ile 485” can be read as naming only periods 16 and 485, rather than the full range.  
  Proposed fix: Alan: Ortaya çıkış ve eşgüdüm · Çalışma · 16'dan 485'e kadar olan zorluk dönemleri (30 Aralık 2009 – 12 Aralık 2026) · Doğrulama yarısı: çift numaralı dönemler
- **F31** (major, segment 127): “Aynı değeri … bildirir” says the numerical value is the same, contradicting the numbers that follow. What remains the same is the benchmark used to calculate them.  
  Proposed fix: Dondurulmuş analiz, aynı ölçüte göre doğrulama yarısının kendi yayılımından hesaplanan değerleri de verir: %3,4 (logaritmik ölçekte 0,033) ve 80 sn.
- **F32** (major, segment 132): “Zincirin gösterdiğini” leaves the first use of the shortened term unexplained. “Kapsamını veya geçerlilik koşullarını ayrıntılandırdığında” also allows simple elaboration to trigger a status change, whereas “qualifies” means the later evidence puts a qualification on the finding.  
  Proposed fix: Use “gözlem, zincirin (Bitcoin'in herkese açık blok kaydının) gösterdiği şeyleri sayar” and “Durum yalnızca sonraki kanıtlar bir bulguyu yeniden ürettiğinde, bulgunun kapsamına veya geçerliliğine bir sınırlama getirdiğinde ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.”
- **F33** (major, segment 136): “Zaman damgası itmesi” makes the result sound like a claim about an action rather than a measured shift in the recorded times.  
  Proposed fix: Ağ genelindeki iki ortalama zamanlama ölçümü, test edilen yarıda ekonomik olarak anlamlı bir yavaşlama ya da zaman damgalarında ekonomik olarak anlamlı bir ileri kayma göstermedi;
- **F34** (major, segment 145): “Veri kaynağı ve çıkarım” labels the section as statistical inference. It describes the data source and how the data were obtained.  
  Proposed fix: Veri kaynağı ve verilerin alınması
- **F35** (major, segment 147): “Çıkarım” mislabels data extraction as inference, and “bu soru açılmadan önce” obscures that the table already existed before the question was formally recorded.  
  Proposed fix: <b>Verilerin alınması:</b> Blok tablosu, bu soru kayda alınmadan önce, <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">ücretler ve blok arzı üzerine çalışmamız</a> için oluşturulmuştu. Analiz bu tablonun iki sütununu okur: blok yüksekliği ve zaman.
- **F36** (major, segment 150): “Son bloğa giren ve ondan çıkan aralıklar” obscures which timestamps are differenced. “Bloklarının ortalaması” can also be read as an average of the blocks or their times, rather than an average of the measure calculated over those blocks.  
  Proposed fix: Bu zamanlar, önceki blok ile son blok arasındaki ve son blok ile sonraki blok arasındaki süreleri verir, ancak zaman damgası ölçüsünün tamamını hesaplamaya yetmez. Ölçü ayrıca dönemin ilk bloğuna yazılan zamanı (zorluk oranı için) ve dönemin 1'den 2.013'e kadar numaralanan blokları üzerinden hesaplanan ortalamayı kullanır (ilk blok 0 sayılır).
- **F37** (critical, segment 152): “Doğrulama verilerine bakmadan önce” adds a specific claim of no prior access to the confirmation data. The heading's “before looking” does not specify its object, and the text expressly says the recorded order does not establish that nobody looked at the data.  
  Proposed fix: Doğrulama sonuçlarına bakmadan önce belirlediğimiz testler
- **F38** (major, segment 153): “Soru … açıldı” does not clearly say that the question was put on record, which is the first step in the documented chronology.  
  Proposed fix: Soru 14 Aralık 2026'da kayda alındı. Adımlar sırasıyla şunlardı:
- **F39** (critical, segment 156): The entire sentence saying that the split, exploration and freeze took place within about a quarter of an hour is missing. “Bildirim” also makes the file listing the materials sound like a notification.  
  Proposed fix: <b>Keşiften sonra:</b> Protokol, analiz betiği ve testleri onaylandı ve blok tablosu ile ayrım dosyasını da listeleyen manifest dosyasında donduruldu. Verilerin ikiye ayrılması, keşif ve dondurma işlemlerinin tümü yaklaşık çeyrek saat içinde gerçekleşti.
- **F40** (critical, segment 207): “Sıfırı dışarıda bırakmak ayrı bir dondurulmuş karar değildi” can imply a choice to remove zero rather than a decision criterion based on the interval. “Saatlerde yerleşik bir değişiklik” means a persistent or entrenched change, not an empirically established one.  
  Proposed fix: H2 aralığı doğrulama yarısında sıfırı dışarıda bırakır, keşif yarısında ise sıfırı içerir. Aralığın sıfırı dışarıda bırakması dondurulmuş protokolde ayrı bir karar ölçütü değildi. Bu nedenle bunu, keşif yarısında görülmeyen küçük ve eşik altı bir kayma olarak bildiriyoruz; saatlerde bir değişiklik olduğunu ya da kaymanın nedenini ortaya koyan bir sonuç olarak değil.
- **F41** (critical, segment 208): “Çağlar 225.000, 500.000 ve 700.000'deki yükseklik aralıklarıdır” obscures that those three heights are cutoffs between groups. “Ortalama son gün fazlası %5,1 daha yavaştı” makes the excess itself the thing that slowed.  
  Proposed fix: 2018–2021 grubunda (500.000'den 699.999'a kadar olan bloklar; gruplar 225.000, 500.000 ve 700.000 blok yüksekliklerinde ayrılır), test edilen yarıda son gün bloklar eğilime göre ortalama %5,1 daha yavaş geldi (49 dönem).
- **F42** (critical, segment 209): “Aynı karşılaştırmayı dönem ortasında çıkarmak” makes the middle of the period sound like when the subtraction is performed. It identifies which comparison is subtracted.  
  Proposed fix: <b>Son iki saat:</b> Bir dönemin son 12 bloğu son günün geri kalanıyla karşılaştırıldı. Bu sonuçtan dönem ortasında yapılan aynı karşılaştırmanın sonucu çıkarılınca −%0,6 elde edildi (bootstrap aralığı −%5,7 ile +%4,8 arası).
- **F43** (major, segment 210): “Sınır değişimleri” can mean changes to the boundary itself. The English describes changes in computing power or actual block spacing at the transition between periods. “Giren” and “çıkan” also obscure which intervals are meant.  
  Proposed fix: <b>H2'yi başka ne etkiler:</b> Önceki blok ile son blok arasındaki sürenin uzaması veya son blok ile sonraki blok arasındaki sürenin kısalması, saat değişmeden de ölçüm değerini yükseltir. Dönem geçişinde hesaplama gücünün değişmesi, havuzların veya blok şablonlarının zamanlama uygulamaları ya da iki komşu bloktan birinin zaman damgasındaki hata da aynı sonucu doğurabilir. Dönem geçişindeki gerçek blok aralıklarının değişmesi ve hesaplama gücündeki ilgisiz değişimler de herhangi bir stratejik davranış olmadan ölçüm değerlerini değiştirebilir.
- **F44** (major, segment 212): “Kod belirleyicidir” means the code is decisive or determines something. The claim is that the same input always yields the same output.  
  Proposed fix: Kod deterministiktir: yayımlanan blok tablosuyla yeniden çalıştırıldığında aynı çıktıyı birebir üretir.
- **F45** (critical, segment 215): “Boşluklar yalnızca birkaç yarılanma daha sonra ortaya çıkıyor” reads as a prediction about what will happen. The English attributes the result to the cited model.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç ve Akar</a>, ücretlere bağlı madencilik boşluklarının hangi koşullarda ortaya çıkacağını modelliyor. Modelde, 2026 koşullarında böyle bir boşluk görülmüyor; boşluklar ancak birkaç yarılanma daha geçtikten sonraki koşullarda görülüyor.
- **F46** (critical, segment 220): “Dönem uzun sürer … blok bulur” renders the consequences of the hypothetical shutdown as plain statements and drops the comparison in “run long.”  
  Proposed fix: Dönem normalden uzun sürerdi ve sonraki iki hafta boyunca birim iş başına biraz daha fazla blok bulunurdu.
- **F47** (major, segment 228): “Kayıtlı zaman gecikmesi” can mean a delay in recording a time. The chart title refers to the value written on the block being later than expected.  
  Proposed fix: Bitcoin'de blokların yavaşlaması da bloklara yazılan zamanların ileri kayması da önem eşiğinin çok altında kaldı
- **F48** (major, segment 229): “Her sonucun ulaştığı, önem taşıyacak büyüklüğün yüzdesi” can suggest that every result reached the meaningful size. The chart shows how far each result got toward its own threshold.  
  Proposed fix: Test edilen 235 dönemde her sonuç, önemli sayılacak etkinin yüzde kaçına ulaştı?
- **F49** (major, segment 230): “Kendi bitiş çizgisinin bir oranı” and “bloklardaki geç zamanlar” do not make clear what the percentages refer to: each measured effect as a share of its own threshold.  
  Proposed fix: Her çubuk, ölçülen etkinin kendi eşiğinin yüzde kaçına ulaştığını gösterir. %100'deki kesik çizgi, önceden önemli sayılacak en küçük etki olarak belirlenen eşiği gösterir. Blokların yavaşlaması kendi eşiğinin %32'sine, bloklara yazılan zamanların ileri kayması kendi eşiğinin %12'sine ulaştı. Birimler farklı olduğu için bu iki oranı birbiriyle karşılaştırmayın.
- **F50** (major, segment 236): “Kendi bitiş çizgisinin bir oranı” and “bloklardaki geç zamanlar” do not make clear what the percentages refer to: each measured effect as a share of its own threshold.  
  Proposed fix: Her çubuk, ölçülen etkinin kendi eşiğinin yüzde kaçına ulaştığını gösterir. %100'deki kesik çizgi, önceden önemli sayılacak en küçük etki olarak belirlenen eşiği gösterir. Blokların yavaşlaması kendi eşiğinin %32'sine, bloklara yazılan zamanların ileri kayması kendi eşiğinin %12'sine ulaştı. Birimler farklı olduğu için bu iki oranı birbiriyle karşılaştırmayın.
- **F51** (major, segment 246): “Kendi çubuğuyla karşılaştırın” directs the reader to compare a dot with a plotted bar. Here “bar” is the threshold for that test, not a graphical object associated with the dot.  
  Proposed fix: İki test farklı birimlerle ölçülür (yavaşlama logaritmik ölçekte, zaman damgası kayması saniye cinsinden); bu yüzden her noktayı yalnızca ilgili testin eşiğiyle karşılaştırın.
- **F52** (critical, segment 268): “Eğiliminin yaklaşık %1,5 içinde” can mean a share of the trend, rather than a deviation from it, and “son günü yükseltme” obscures that the plotted value would rise.  
  Proposed fix: Gün gün bakıldığında, iki haftalık profil neredeyse düzdür: her günün değeri eğilimden en fazla yaklaşık %1,5 sapar. Ayardan önce bir yavaşlama olsaydı son günün değeri muhtemelen yükselirdi. Ancak düz çizgi son günü de hesaba kattığından yalnızca sonda görülen bir yükselişin bir kısmını, daha önceki günlere yayılan bir yükselişi ise bütünüyle yansıtabilir.
- **F53** (major, segment 269): “Saatte küçük bir itme” suggests that someone physically changed a clock. This section reports a small shift in recorded timestamps without attributing a cause.  
  Proposed fix: Bloklara yazılan zamanlarda küçük bir ileri kayma
- **F54** (critical, segment 270): “Sıfırı dışarıda bırakmak ayrı bir dondurulmuş karar değildi” sounds like a decision to exclude zero from the analysis. The limitation is that an interval excluding zero was not a separate decision criterion in the frozen protocol.  
  Proposed fix: Aralık sıfırı içermiyor. Ancak aralığın sıfırı dışarıda bırakması dondurulmuş protokolde ayrı bir karar ölçütü değildi ve keşif yarısında aynı örüntü görülmedi (−48 saniye; aralık sıfırı içeriyordu). Kaymanın nedenini saptamış değiliz.
- **F55** (critical, segment 273): “Kendisinin de yukarı çektiği (+%1,4) … çizgi” attaches +%1,4 to how far the last day pulls up the line. It is the last day's value relative to the fitted line. “Son gün … ilk bloğuna girer” also obscures where the last measurement window ends.  
  Proposed fix: Son günün ölçümü bir sonraki dönemin ilk bloğuna kadar uzanır. Bu profil betimleyicidir ve testten farklı bir şeyi ölçer: grafikte son günün değeri, on dört günün tamamına uydurulan düz çizgiye göre +%1,4'tür. Son günün değeri de çizgiyi yukarı çeker. Testte ise son gün, önceki beş günün eğilimiyle karşılaştırılır ve dönem ortasında yapılan aynı ölçüm çıkarılır (+%1,6).
- **F56** (major, segment 274): “Önceki yarı” sounds like the earlier chronological half, but the halves are interleaved. “Yakındaki kayıtlı zamanlar” leaves unclear that the comparison uses times written on nearby blocks.  
  Proposed fix: Yıl grupları betimleyicidir ve ayrı ayrı test edilmedi; önce incelenen keşif yarısında yıl gruplarına göre farklı değerler elde edildi. “Daha geç” ifadesi gerçek zamana değil, yakın bloklara yazılan zamanlara göre ölçülen farkı belirtir.
- **F57** (major, segment 277): “Sınırdaki madencilik yazılımı” suggests software located at a boundary, and “bunlardan birini” does not clearly convey that either gap pattern could have that explanation.  
  Proposed fix: Önceki blok ile son blok arasındaki sürenin uzaması ya da son blok ile sonraki blok arasındaki sürenin kısalması ölçüm değerini yükseltir. Dönem geçişinde madencilik yazılımı veya madencilik havuzlarının uygulamaları bu iki durumdan herhangi birine yol açabilir.
- **F58** (critical, segment 279): “Bunları ayırt etmenin yolu … karşılaştırmaktır” presents the proposed comparison as an established way to distinguish the explanations. The English presents it hypothetically and says what it could reveal.  
  Proposed fix: Bu olasılıkları birbirinden ayırmaya yardımcı olabilecek bir karşılaştırma, her ayarın hemen öncesi ve sonrasında havuz bazında blok sayılarını ve zaman damgalarını, diğer düğümlerin bağımsız olarak kaydettiği blok varış zamanlarıyla karşılaştırmak olurdu. Bu, ortalamanın gizlediği davranışı ortaya çıkarabilir, ancak niyeti kanıtlayamaz.
- **F59** (major, segment 281): “Ortak bir ödül” can be mistaken for a separate block reward, and “özel bir maliyet” sounds like a special charge. The English contrasts a benefit shared by miners with a cost borne by whoever slows down.  
  Proposed fix: Bitcoin'in zorluk kuralı, madenciler birlikte yavaşlarsa hepsine ortak bir yarar sağlar; yavaşlamanın bedelini ise yavaşlayanlar üstlenir.
- **F60** (major, segment 283): “Bitcoin elinde bulunduruyor” obscures the reader-facing condition. “Zaman damgası itmesi” obscures the measured shift, and “buna yöneliktir” gives the proposed fix an unclear antecedent.  
  Proposed fix: Bitcoin'i elinizde bulunduruyor ya da kullanıyorsanız, zorluk ayarı blokların yaklaşık her on dakikada bir gelmesini sağlayan kurallardan biridir. Bu çalışma, ağ genelinde ortalama olarak önemli sayılacak büyüklükte ne bir yavaşlama ne de zaman damgalarında bir ileri kayma saptadı. Bu, kurala yönelik bir saldırının imkânsız olduğu anlamına gelmez. <a href="https://bips.dev/54">BIP 54</a>, time-warp saldırısını önlemek için önerilmiştir; bu çalışma öneriyi test etmez.

## Could not verify

- The exact Turkish headings on linked pages not supplied, or whether those links resolve to the intended headings.
- The rendered chart layouts and whether the corrected labels and alt text are paired with the intended chart in each reuse.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The chart text needs to make clear that the periods each last two weeks and that the reported slowdown concerns block arrivals. The related-research text needs to identify the difficulty adjustment and clarify why the block table was originally collected.

- **F61** (critical, segment 27): “her iki haftalık dönemin” can be read as “both weekly periods.” The English refers to each period lasting two weeks, not to two periods.  
  Proposed fix: iki haftalık dönemlerin her birinin sonunda
- **F62** (major, segment 27): “14. gün … daha yavaş ilerledi ve 14 günün en yavaşı oldu” makes the day itself sound slower. The standalone text should identify block arrivals as what was measured and compared.  
  Proposed fix: bloklar 14. günde ortalama olarak olağandan %1,4 daha yavaş geldi; bu, 14 gün arasında blokların en yavaş geldiği gündü.
- **F63** (critical, segment 33): “her iki haftalık dönemin” can be read as “both weekly periods.” The English refers to each period lasting two weeks, not to two periods.  
  Proposed fix: iki haftalık dönemlerin her birinin sonunda
- **F64** (major, segment 33): “14. gün … daha yavaş ilerledi ve 14 günün en yavaşı oldu” makes the day itself sound slower. The standalone text should identify block arrivals as what was measured and compared.  
  Proposed fix: bloklar 14. günde ortalama olarak olağandan %1,4 daha yavaş geldi; bu, 14 gün arasında blokların en yavaş geldiği gündü.
- **F65** (major, segment 106): “Ücret ve blok arzı çalışması için ilk toplanan blok tablosu” reads as the first block table collected for that study. The English says that the table now being reused was originally collected for that study.  
  Proposed fix: İlk olarak ücretler ve blok arzı üzerine yapılan çalışma için toplanan blok tablosunu yeniden kullanır
- **F66** (major, segment 106): “sıfırlanma anında” suggests that something is reset to zero and does not name the event. Here “the reset” is the difficulty adjustment, called “zorluk ayarı” elsewhere on the page.  
  Proposed fix: zorluk ayarı sırasında

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation should distinguish when blocks arrived from the times written on them, and make clear what the percentages and subgroup averages measure.

- **F67** (major, segment 2): “Geç blok tarihi” can read as a late calendar date or a late-arriving block. The description is referring to the times written on blocks, a separate measure from the slowdown.  
  Proposed fix: 2009-2026 arasında Bitcoin'in iki haftalık 235 dönemini inceledik. Ortalama olarak ne blokların gelişinde önem taşıyacak büyüklükte bir yavaşlama ne de bloklara yazılan zamanlarda önem taşıyacak büyüklükte bir gecikme bulduk. Küçük ya da tekil etkiler dışlanamaz.
- **F68** (major, segment 15): “Her iki haftanın son günü” can mean the last day of both weeks, rather than the last day of each two-week period. “Aynı karşılaştırma” also adds a methodological detail: the English says only that the result was adjusted for a mid-period check.  
  Proposed fix: Test ettiğimiz iki haftalık dönemlerin son gününde bloklar, önceki günlere bakıldığında beklenenden ortalama yalnızca %1,6 daha yavaş geldi. Bu oran, dönem ortasında yapılan bir kontrole göre düzeltildi. Yavaşlama %5 olsaydı önem taşırdı.
- **F69** (major, segment 16): “Ne kadar geçti?” reads as a question about elapsed time, not how much later the recorded times were than expected. “Her iki haftanın son bloğu” can also suggest a last block for each of two weeks rather than one closing block per two-week period.  
  Proposed fix: Bloklara yazılan zamanlar beklenenden ne kadar sonraydı? İki haftalık dönemleri kapatan bloklara yazılan zamanlar, ortalama olarak beklenenden 74 saniye sonraydı.
- **F70** (major, segment 16): “600 saniyenin önem taşıyacağını belirlemiştik” can sound as though the study had established that the effect mattered. The English reports what the authors had said beforehand.  
  Proposed fix: 600 saniyelik bir gecikmenin önem taşıyacağını daha önce belirtmiştik.
- **F71** (major, segment 27): “Bitcoin'in blokları … daha yavaştı” makes the blocks themselves sound slow, which a standalone reader could mistake for slower processing within blocks. The result concerns how slowly blocks arrived. “Büyüklük” should likewise refer to the differences, not the blocks.  
  Proposed fix: İncelediğimiz iki haftalık dönemlerde Bitcoin blokları (işlem grupları) 14. günde olağana göre ortalama %1,4 daha yavaş geldi. Bu, 14 günün en yavaşıydı. Kesik çizgi yalnızca farkların büyüklüğü hakkında fikir verir.
- **F72** (major, segment 33): “Bitcoin'in blokları … daha yavaştı” makes the blocks themselves sound slow, which a standalone reader could mistake for slower processing within blocks. The result concerns how slowly blocks arrived. “Büyüklük” should likewise refer to the differences, not the blocks.  
  Proposed fix: İncelediğimiz iki haftalık dönemlerde Bitcoin blokları (işlem grupları) 14. günde olağana göre ortalama %1,4 daha yavaş geldi. Bu, 14 günün en yavaşıydı. Kesik çizgi yalnızca farkların büyüklüğü hakkında fikir verir.
- **F73** (critical, segment 46): “Dönemin eğiliminin yaklaşık %1,5 içinde kalır” does not clearly identify %1,5 as the approximate maximum deviation from the trend. It can be read as a share of the trend value instead.  
  Proposed fix: Gün gün bakıldığında, iki haftalık profil neredeyse düzdür: her günün değeri dönemin eğiliminden en fazla yaklaşık %1,5 sapar.
- **F74** (major, segment 46): “Son günü yükseltme eğiliminde olurdu” does not say what would rise. The quantity that would tend to increase is the time between blocks on the last day.  
  Proposed fix: Ayarlamadan önce bir yavaşlama olsaydı, son gün bloklar arasındaki süre uzama eğiliminde olurdu; ancak böyle bir artışın bir bölümü düz eğilim çizgisine de yansır.
- **F75** (major, segment 48): Read on its own, “Bitcoin'in son bloğu … biraz geç tarihlendi” can sound like Bitcoin's latest block was dated late. The title concerns the times written on the closing blocks of the tested periods, on average.  
  Proposed fix: İncelenen iki haftalık dönemleri kapatan Bitcoin bloklarına yazılan zamanlar ortalama olarak beklenenden biraz sonraydı
- **F76** (major, segment 49): “Her iki haftayı bitiren blok için beklenenden kaç saniye geç olduğu” leaves the measured quantity unnamed and can sound like elapsed time or a delay in the block's arrival. It also obscures that there is one closing block per two-week period.  
  Proposed fix: İncelenen iki haftalık dönemleri kapatan bloklara yazılan zamanların beklenenden ne kadar sonra olduğu (yıl gruplarına göre, saniye cinsinden ortalama)
- **F77** (major, segment 50): “Her iki haftayı kapatan blok … geç tarihlendi” can be read as a block closing both weeks being dated late. The bars show how much later than expected the recorded time on each two-week period's closing block was. “Neyin önemli olacağını” also leaves the 600-second line's reference unclear.  
  Proposed fix: Çubuk grafik. İki haftalık dönemleri kapatan bloklara yazılan zamanlar ortalama olarak beklenenden daha sonraydı: 2012'ye kadar 35 saniye, 2013–2017'de 73 saniye, 2018–2021'de 32 saniye ve 2022–2026'da 131 saniye (yıl aralıkları yaklaşık olarak verilmiştir). 600 saniyeyi gösteren kesik çizgi, önem taşıyacak gecikme düzeyini belirtir.
- **F78** (major, segment 61): “Her iki haftayı kapatan blok … geç tarihlendi” can be read as a block closing both weeks being dated late. The bars show how much later than expected the recorded time on each two-week period's closing block was. “Neyin önemli olacağını” also leaves the 600-second line's reference unclear.  
  Proposed fix: Çubuk grafik. İki haftalık dönemleri kapatan bloklara yazılan zamanlar ortalama olarak beklenenden daha sonraydı: 2012'ye kadar 35 saniye, 2013–2017'de 73 saniye, 2018–2021'de 32 saniye ve 2022–2026'da 131 saniye (yıl aralıkları yaklaşık olarak verilmiştir). 600 saniyeyi gösteren kesik çizgi, önem taşıyacak gecikme düzeyini belirtir.
- **F79** (major, segment 72): “Bir yıl aralığının ortalamasıdır; tek başına test edilmedi” leaves it unclear what each column averages and what was not tested separately. The column shows the average recorded-time delay for the year group; the year group was not tested on its own.  
  Proposed fix: Her sütun, verinin test edilen yarısında bir yıl aralığı için hesaplanan ortalama gecikmeyi gösterir. Yıl aralıklarının hiçbiri tek başına test edilmedi; verinin öteki yarısı farklı rakamlar verdi (2022–26 için −12 saniye).
- **F80** (major, segment 211): “Çağ” obscures that these are year groups defined by block heights, and “225.000, 500.000 ve 700.000 yüksekliklerinde” leaves the unit implicit. Use the year-group wording used elsewhere and the glossary term “blok yüksekliği.”  
  Proposed fix: <b>H1 ölçütüne göre %5'i aşan tek yıl grubu:</b> 2018–2021'de (yıl gruplarının sınırları 225.000, 500.000 ve 700.000 blok yükseklikleridir; her dönem ilk bloğuna göre gruplandırılır, dolayısıyla bu grup 501.984. bloktan 701.567. bloğa kadar uzanır)
- **F81** (critical, segment 211): “Ortalama son gün fazlası %5,1 daha yavaştı” makes the excess itself the thing that was slower, and “aynı çağ %0,8'di” makes the period itself a percentage. Both percentages describe the last-day slowdown on the H1 measure. “Keşfedilen yarı” also means the half that was discovered, not the half used for exploration.  
  Proposed fix: Replace the clause after the parenthesis with “verinin test edilen yarısında bloklar son gün H1 ölçütüne göre ortalama %5,1 daha yavaş geldi (49 dönem).” Replace the sentence beginning “Keşfedilen yarıda” with “Verinin keşif için kullanılan yarısında, aynı yıl grubunda son günkü yavaşlama %0,8'di.”
- **F82** (major, segment 211): “Tek tek çağlar gürültülüdür” attributes noise to the periods themselves. The English means that estimates for individual year groups are subject to substantial random variation.  
  Proposed fix: Tek tek yıl gruplarının tahminlerinde rastlantısal dalgalanma yüksektir; doğrulayıcı sonuç, dönemleri bir arada değerlendiren testten gelir. Buradaki yıl grubu, verinin keşif için kullanılan yarısı ve son 12 blok karşılaştırmaları betimleyicidir; sağlamlık testleri değildir.
