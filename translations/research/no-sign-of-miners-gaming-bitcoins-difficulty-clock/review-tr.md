# Translation review: /tr/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `e933766a15cd335a6200c8d59aeb6713f33648ac4cd7e4b501f8bf4e58881e95`; 31906 tokens in, 11689 out; about $0.09.

## Verdict

Only after the fixes below. The title and description need to identify the conduct the study found no evidence of, and several passages need to clarify what was measured, which periods were tested, and what the results can rule out.

## Findings

- **F1** (critical, segment 1): “Madenci tepkisi görülmedi” says no miner reaction was observed at all. The English says there was no sign miners acted on this particular incentive. “Cezbediyor” also leaves out whom the reset tempts.  
  Proposed fix: Bitcoin&#x27;de madencilik zorluğunun yeniden ayarlanması madenciler için bir teşvik yaratıyor. Bu teşvike göre hareket ettiklerine dair işaret yok
- **F2** (major, segment 2): “Sonraki ayarı kolaylaştırmak” makes the adjustment itself sound easier to perform, and “saati kaydırdığına” does not tell a standalone reader that the study concerns times recorded in blocks.  
  Proposed fix: 2009-2026 arasında Bitcoin madencilerinin bir sonraki zorluk ayarında madenciliği kolaylaştırmak için yavaşladığına ya da bloklara yazdıkları zamanları değiştirdiğine dair kanıt yok. Küçük ya da münferit etkiler dışlanamaz.
- **F3** (major, segment 5): “Önceki iki haftada blokların ne kadar sürede geldiği” can read as block arrival times within a fixed two-week interval. The rule uses the elapsed length of the preceding period, which may be shorter or longer than two weeks.  
  Proposed fix: Yaklaşık iki haftada bir Bitcoin, bir önceki dönemin ne kadar sürdüğüne bakarak bu işi kolaylaştırır ya da zorlaştırır.
- **F4** (major, segment 21): “Kendi bloklardan” is malformed, and “daha kolay madencilik … her madenciye gider” obscures what each miner receives: the benefit of easier mining, not the mining work itself.  
  Proposed fix: Makinelerini kapatan madenci, makineler çalışsaydı bulabileceği bloklardan vazgeçer. Sonrasında madenciliğin kolaylaşmasından, çalışmaya devam edenler de dahil, tüm madenciler yararlanır.
- **F5** (major, segment 30): “Her tahmin … oranı olarak gösterilir” leaves the ratio poorly expressed. In standalone alt text, “Doğrulama” can be read as a verdict, and “Keşif yarısı” does not clearly identify the other group of periods.  
  Proposed fix: Bitcoin’in madencilik zorluğu ayarları: Nokta ve aralık grafiği, her tahminin kayda değer sayılan en küçük etkiye oranını gösterir. Test edilen dönemlerde: son gün blokların gelişindeki yavaşlama +%1,6 (−%0,7 ile +%3,9 arası); son zaman damgasındaki ileri kayma +74 sn (+18 ile +132 sn arası). Önce incelenen diğer yarıda: sırasıyla −%0,8 ve −48 sn. Kesikli çizgi %100’ü gösterir.
- **F6** (major, segment 36): “Her tahmin … oranı olarak gösterilir” leaves the ratio poorly expressed. “Doğrulama” can be read as a verdict rather than the tested sample, and “Keşif yarısı” does not clearly identify the comparison sample.  
  Proposed fix: Bitcoin’in madencilik zorluğu ayarları: Nokta ve aralık grafiği, her tahminin kayda değer sayılan en küçük etkiye oranını gösterir. Test edilen dönemlerde: son gün blokların gelişindeki yavaşlama +%1,6 (−%0,7 ile +%3,9 arası); son zaman damgasındaki ileri kayma +74 sn (+18 ile +132 sn arası). Önce incelenen diğer yarıda: sırasıyla −%0,8 ve −48 sn. Kesikli çizgi %100’ü gösterir.
- **F7** (major, segment 42): “Test ‘dışlanmış’ olur” sounds as though the test itself is discarded. The English uses “test” as shorthand here; the decision rule elsewhere makes clear that what is ruled out is the specified average effect.  
  Proposed fix: Bir testte aralığın tamamı kesikli çizginin solunda kalıyorsa, önceden belirlenen büyüklükteki ortalama etki için “dışlandı” sonucuna varılır.
- **F8** (critical, segment 63): The detached “dönemin ortasında alınan aynı ölçümle karşılaştırıldığında” makes %1,6 read as the raw last-day deviation. It is the estimate after comparison with the equivalent mid-period measure.  
  Proposed fix: Son gün blokların gelişinin önceki günlerin eğiliminden ne kadar saptığını, dönemin ortasında alınan aynı ölçümle karşılaştırdığımızda, sonuç ortalama %1,6’lık bir yavaşlamaya karşılık geldi (aralık −%0,7 ile +%3,9).
- **F9** (major, segment 65): In a standalone chart title, “Ayardan önce” leaves readers guessing what is adjusted and what slowed down.  
  Proposed fix: Bitcoin’de zorluk yeniden ayarlanmadan önce bloklar kayda değer ölçüde yavaşlamadı
- **F10** (major, segment 79): “On dört günün tamamından geçen düz bir çizgi” can be read as a line passing through each observation rather than a trend fitted to all fourteen days. “Hesaplama gücünün artması hesaba katılmış olur” also reads as if growth actually occurred, rather than as a possibility the fit accommodates.  
  Proposed fix: <b>Nasıl okunur:</b> her nokta dönemin bir gününü gösterir: o günün 144 bloğu için geçen süre, on dört günün tümüne uydurulan doğrusal eğilimle karşılaştırılır. Böylece hesaplama gücünün dönem içinde artmış olabileceği hesaba katılır.
- **F11** (major, segment 84): “Saatte küçük bir itme” sounds like a physical push on a clock and does not identify the measured shift.  
  Proposed fix: Son zaman damgasında küçük bir ileri kayma
- **F12** (major, segment 87): “Çağa göre … eşikle karşılaştırmalı” gives the chart reader unexplained historical epochs and an unnamed threshold. The groups are groups of Bitcoin difficulty periods, compared with a threshold set in advance.  
  Proposed fix: Bitcoin’de son blok zaman damgasındaki ileri kayma: dönem gruplarına göre eşikle karşılaştırma
- **F13** (major, segment 88): “Çağa göre” gives no usable meaning to the grouping, and “en küçük itme” sounds like a physical action rather than the size of a timestamp shift.  
  Proposed fix: Bitcoin’de dönem gruplarına göre son blok zaman damgasının saniye cinsinden ortalama ileri kayması; kayda değer sayılacak en küçük kayma olarak önceden belirlediğimiz 600 saniyeyle karşılaştırılır.
- **F14** (major, segment 89): “Çağlara göre son zaman damgası” does not make clear that the chart averages the last timestamp shift of each difficulty period within a group. “2012’ye kadar” also leaves inclusion of 2012 less clear than the chart’s own label “2012 ve öncesi.”  
  Proposed fix: Bitcoin’de zorluk dönemlerinin son zaman damgasındaki ortalama ileri kaymayı dönem gruplarına göre gösteren sütun grafiği: 2012 ve öncesi 35 saniye (48 dönem); 2013–17 73 saniye (69 dönem); 2018–21 32 saniye (49 dönem); 2022–26 131 saniye (69 dönem). Kesikli çizgi 600 saniyeyi gösterir.
- **F15** (major, segment 100): “Çağlara göre son zaman damgası” does not make clear that the chart averages the last timestamp shift of each difficulty period within a group. “2012’ye kadar” leaves inclusion of 2012 less clear than “2012 ve öncesi.”  
  Proposed fix: Bitcoin’de zorluk dönemlerinin son zaman damgasındaki ortalama ileri kaymayı dönem gruplarına göre gösteren sütun grafiği: 2012 ve öncesi 35 saniye (48 dönem); 2013–17 73 saniye (69 dönem); 2018–21 32 saniye (49 dönem); 2022–26 131 saniye (69 dönem). Kesikli çizgi 600 saniyeyi gösterir.
- **F16** (critical, segment 111): “Önceden tanımlanmıştı” says the groups were defined in advance, a stronger methodological claim than saying they were described in advance.  
  Proposed fix: Dönem grupları önceden açıklanmıştı ancak ayrı ayrı test edilmedi; önce incelenen yarıda bu gruplar için farklı değerler elde edildi.
- **F17** (major, segment 154): “Madencilerin kontrol etmediği” includes causes miners could control but choose not to. The English limits the question to causes outside their control. The bracketed title also drops the comparison in “slower.”  
  Proposed fix: Bloklar, madencilerin kontrol edemediği nedenlerle dönem sonuna doğru daha yavaş geldiğinde, ücretler diğer yavaşlamalardan sonra olduğu gibi yükseliyor mu? <span class="muted">İlgili: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks came slower, fees were higher</a> [Bitcoin blokları daha yavaş geldiğinde ücretler daha yüksekti].</span>
- **F18** (critical, segment 167): “Çift dönem verileri” can mean data from pairs of periods. The disclosure is specifically that data for the even-numbered confirmation periods were not physically withheld.  
  Proposed fix: Protokol dondurulmadan önce çift numaralı hiçbir dönemin sonucu hesaplanmadı, ancak çift numaralı dönemlere ait veriler fiziksel olarak ayrı tutulmadı.
- **F19** (major, segment 175): “Kendi eşiğinin oranı” makes the threshold sound like the quantity whose ratio is shown. The estimate is the numerator and its own threshold is the denominator.  
  Proposed fix: Eşik grafiği her tahmini kendi eşiğine oranlayarak gösterir (H1 için logaritmik ölçekte); dolayısıyla eşit oranlar eşit ekonomik etkiler anlamına gelmez.
- **F20** (critical, segment 178): “235 çift dönem” can mean 235 pairs of periods. The finding covers 235 individual periods with even numbers.  
  Proposed fix: 235 çift numaralı dönem üzerinden
- **F21** (major, segment 181): “Havuzların dengeleyici davranışı” can suggest that pools took action to balance something. The unresolved possibility is that the effects of separate pools’ behavior canceled each other out, whether or not anyone intended that.  
  Proposed fix: Tek tek havuzların davranışlarının etkileri birbirini götürerek daha küçük ya da münferit etkileri gizlemiş olabilir mi, henüz bilinmiyor.
- **F22** (major, segment 190): “Çift yarıda” does not clearly identify the even-numbered confirmation sample, and “bir geçitten geçerek” obscures that the attestation check was a prerequisite to the run.  
  Proposed fix: <b>15 Aralık, 00:24:28:</b> çift numaralı dönemlerde ilk çalıştırma denemesi yapıldı. Çalıştırma öncesindeki kontrol önce zaman damgasının blokta belgelendiğini doğruladı; çıktı klasörü bulunmadığından deneme hiçbir çıktı yazılmadan durdu.
- **F23** (major, segment 237): “Birleşik tahmin” and “birleşik test” can suggest a joint H1/H2 test or a combination of the exploration and confirmation halves. Here pooling means combining the periods across groups within the tested half, rather than testing the highlighted group separately.  
  Proposed fix: Bu, aralığı verilmeyen ve test edilmemiş betimleyici bir alt grup ortalamasıdır; doğrulayıcı bir sonuç değildir. Protokol yalnızca test edilen yarıdaki tüm dönemler birlikte ele alındığında elde edilen tahmini sınar. Keşif için incelenen yarıda aynı grubun değeri %0,8 idi. Tek tek grupların tahminleri değişkendir; doğrulayıcı sonuç, test edilen yarıdaki tüm dönemleri kapsayan testten gelir.
- **F24** (critical, segment 240): “Bir test ya da manipülasyon sayısı değil” can be parsed as “not a count of tests or manipulations.” It needs to preserve two separate limitations: this count is not a test, and it does not count manipulations.  
  Proposed fix: <b>Kaymanın yönü</b> (sonradan eklenen betimleyici bir sayım; test değildir ve manipülasyonları saymaz): D2, 235 dönemin 129’unda pozitif, geri kalanında negatifti.
- **F25** (critical, segment 241): “22:13 UTC’deki zaman damgası belgelendikten sonra” attaches 22:13 to the timestamp rather than to the attestation. The timestamp was submitted earlier; 22:13 was when it was attested.  
  Proposed fix: 15 Aralık 2026, 00:24:28 UTC; zaman damgasının 14 Aralık saat 22:13 UTC’de belgelenmesinden sonra
- **F26** (major, segment 242): “Blok arzı çalışmamızdan daha geniş bir blok tablosu” reads as a comparison with the block-supply study rather than identifying that study as the source of the wider table.  
  Proposed fix: <b>Yayımlanan blok tablosu:</b> dondurulmuş analiz, blok arzı çalışmamıza ait daha kapsamlı bir blok tablosunu kullandı. Bu tablonun analizin okuduğu tek iki sütununu, blok yüksekliğini ve zamanı, yayımlıyoruz. Analiz bu sütunlarla yeniden çalıştırıldığında her iki yarı için de aynı sonuçları veriyor.
- **F27** (major, segment 244): “Stratejinin bitcoinleri saldırılara açık hale getirdiğini” narrows the earlier paper’s claim from coins to bitcoin specifically. The English does not make that restriction.  
  Proposed fix: Stratejinin kripto paraları saldırılara açık hâle getirdiğini savundu

## Could not verify

- The segments do not show which charts are marked page-only or how the translated labels and captions appear in the rendered charts.
