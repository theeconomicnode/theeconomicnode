# Translation review: /tr/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `f7f34c57d4976f8478bb36fa8952845d120b67569fff7c96fc28c44d68b59131`; 31946 tokens in, 10310 out; about $0.08.

## Verdict

Only after the fixes below. The search description drops a stated limitation, and several passages need to distinguish the measured effects from the effects the tests rule out. The chart date labels and the description of the protocol record also need correction before publication.

## Findings

- **F1** (major, segment 1): The standalone title drops “Bitcoin” and leaves “harekete dair işaret yok” without a clear action or incentive.  
  Proposed fix: Bitcoin’de madencilik zorluğunun yeniden ayarlanması madencileri cezbediyor. Bu teşvikle harekete geçtiklerine dair işaret yok
- **F2** (critical, segment 2): “Küçük etkiler dışlanamaz” omits isolated effects from the limitation. The standalone description also drops “Bitcoin” and reduces “the next difficulty reset” to “sonraki ayar.”  
  Proposed fix: 2009–2026 arasında Bitcoin madencilerinin, bir sonraki zorluk ayarında madenciliği kolaylaştırmak için yavaşladıklarına veya bloklara yazdıkları zamanları kaydırdıklarına dair kanıt yok; küçük ya da münferit etkiler dışlanamaz.
- **F3** (major, segment 21): “Bulabileceği blok ödüllerinden” substitutes block rewards for the blocks the miner forgoes while its machines are idle.  
  Proposed fix: Makinelerini kapatan madenci, makineleri kapalı kaldığı sürece bulabileceği bloklardan vazgeçer.
- **F4** (major, segment 30): In standalone alt text, “anlamlı en küçük etki” can be read as a statistical-significance cutoff rather than the smallest effect considered important. “Son gün yavaşlaması” also leaves what slowed down unclear.  
  Proposed fix: Bitcoin’de madencilik zorluğunun yeniden ayarlanması: her tahmini önemli sayılacak en küçük etkiye oranla gösteren nokta ve aralık grafiği. Doğrulama için kullanılan dönemler: son gün blokların gelişinde +%1,6 yavaşlama (−%0,7 ile +%3,9 arası); son bloğun zaman damgasında +74 sn ileri kayma (+18 ile +132 sn arası). Önce incelenen diğer yarı: sırasıyla −%0,8 ve −48 sn. Kesikli çizgi %100’ü gösterir.
- **F5** (major, segment 36): The duplicate alt text has the same ambiguity: “anlamlı en küçük etki” can suggest statistical significance, and “son gün yavaşlaması” does not identify blocks.  
  Proposed fix: Bitcoin’de madencilik zorluğunun yeniden ayarlanması: her tahmini önemli sayılacak en küçük etkiye oranla gösteren nokta ve aralık grafiği. Doğrulama için kullanılan dönemler: son gün blokların gelişinde +%1,6 yavaşlama (−%0,7 ile +%3,9 arası); son bloğun zaman damgasında +74 sn ileri kayma (+18 ile +132 sn arası). Önce incelenen diğer yarı: sırasıyla −%0,8 ve −48 sn. Kesikli çizgi %100’ü gösterir.
- **F6** (critical, segment 42): The English shorthand “A test is ‘ruled out’” needs to be read with the decision rule. “O testte etki ‘dışlanmış’ sayılır” can instead tell readers that any effect is ruled out, including effects below the threshold.  
  Proposed fix: Aralığın tamamı kesikli çizginin solunda kalıyorsa, testte önceden belirlenen eşik büyüklüğünde veya daha büyük bir ortalama etki “dışlandı” olarak sınıflandırılır.
- **F7** (critical, segment 63): The placement of “dönemin ortasında alınan aynı ölçümle karşılaştırıldığında” makes %1,6 read as a raw comparison with the preceding days’ trend. It is the result after accounting for the same measure taken mid-period.  
  Proposed fix: Son gün blokların gelişinin önceki günlerin eğiliminden ne kadar saptığını hesapladık ve bu değerden dönem ortası için aynı biçimde hesaplanan sapmayı çıkardık. Sonuç, ortalama %1,6 yavaşlamaydı (aralık −%0,7 ile +%3,9).
- **F8** (major, segment 84): “Saatte küçük bir itme” reads like a physical adjustment to a clock rather than a small forward shift in the recorded time.  
  Proposed fix: Son zaman damgasında küçük bir ileri kayma
- **F9** (major, segment 87): In the chart title, “çağa göre” can suggest historical ages rather than the groups of difficulty periods shown, and “eşikle karşılaştırmalı” leaves the comparison awkwardly attached.  
  Proposed fix: Geniş zaman dilimlerine göre zaman damgası kayması ve eşikle karşılaştırması
- **F10** (major, segment 88): “Her dönemin son zaman damgasının çağa göre ortalama ileri kayması” can read as a separate average for each difficulty period. The chart averages the periods’ final timestamp shifts within each broader time group.  
  Proposed fix: Dönemlerin son zaman damgalarındaki ileri kaymanın geniş zaman dilimlerine göre ortalaması, saniye cinsinden; önemli sayılacak en küçük kayma olarak önceden belirlediğimiz 600 saniyeyle karşılaştırılıyor.
- **F11** (critical, segment 89): “2012’ye kadar” can exclude 2012, although the first chart group includes it. In standalone alt text, “çağlara göre son zaman damgası” also leaves unclear that each difficulty period supplies its own final timestamp.  
  Proposed fix: Bitcoin’de zorluk ayarları: zorluk dönemlerinin son zaman damgalarındaki ileri kaymanın geniş zaman dilimlerine göre ortalamasını gösteren sütun grafiği: 2012 ve öncesi 35 saniye (48 dönem); 2013–17 73 saniye (69 dönem); 2018–21 32 saniye (49 dönem); 2022–26 131 saniye (69 dönem). Kesikli çizgi 600 saniyeyi gösterir.
- **F12** (critical, segment 100): The duplicate alt text also uses “2012’ye kadar,” which can exclude 2012, and does not clearly identify the final timestamp as belonging to each difficulty period.  
  Proposed fix: Bitcoin’de zorluk ayarları: zorluk dönemlerinin son zaman damgalarındaki ileri kaymanın geniş zaman dilimlerine göre ortalamasını gösteren sütun grafiği: 2012 ve öncesi 35 saniye (48 dönem); 2013–17 73 saniye (69 dönem); 2018–21 32 saniye (49 dönem); 2022–26 131 saniye (69 dönem). Kesikli çizgi 600 saniyeyi gösterir.
- **F13** (major, segment 127): “Birlikte yavaşlamak için ortak bir ödül sunar” can suggest a separate reward offered to induce a slowdown. The English describes a benefit shared by all miners if they slow down together, with the cost borne only by those who slow down.  
  Proposed fix: Bitcoin’in zorluk kuralı uyarınca, madenciler birlikte yavaşladığında bundan tüm madenciler yararlanır; ancak yavaşlamanın maliyetini yalnızca yavaşlayanlar üstlenir.
- **F14** (critical, segment 150): “12 Aralık 2026’ya kadar” leaves it unclear whether December 12 is included. “Through December 12, 2026” explicitly includes that date.  
  Proposed fix: 12 Aralık 2026 dâhil olmak üzere bu tarihe kadarki sonuçlar sabittir.
- **F15** (critical, segment 167): “Aynı değer” can mean reusing the same numerical value. The placebo applies the same calculation to a different set of windows.  
  Proposed fix: plasebo = aynı hesabın pencere 7 için, 2 ile 6 arasındaki pencereler kullanılarak yapılması
- **F16** (major, segment 177): “Kapsamını veya geçerlilik koşullarını ayrıntılandırdığında” makes elaboration alone sound sufficient to change a finding’s status. “Qualifies” means that later evidence adds a qualification to the finding.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bir bulguyu yeniden ürettiğinde, bulguya bir çekince getirdiğinde ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F17** (major, segment 185): “Soru ... hızlandırıldı” says the question itself was accelerated rather than that it went through a fast-track process.  
  Proposed fix: Soru 14 Aralık 2026’da kayda alındı ve hızlandırılmış sürece alındı. İşlemler şu sırayla gerçekleşti (tüm saatler UTC):
- **F18** (major, segment 236): “Her iki yarı da iki testte ‘dışlandı’ okunur” makes the data halves sound as if they were themselves formally tested and ruled out. The comparison is that both halves’ estimates meet the same decision rule, but the exploration half is not another test.  
  Proposed fix: <b>Keşif ve doğrulama karşılaştırması:</b> Karar kuralına göre her iki yarıdaki sonuçlar da iki ölçüm için “dışlandı” sınıfına girer; ancak keşif yarısı ikinci bir test değildir.
- **F19** (critical, segment 245): “Uygun her ayar için ... bir test ekliyor” reads as a separate test for each reset. The English is ambiguous in isolation, but the methods specify tests on pooled estimates, not on individual resets.  
  Proposed fix: İncelediğimiz çalışmalar arasında, Bitcoin’in zorluk ayarlarında yavaşlamayı veya zaman damgalarının ileri alınmasını zincir verileriyle test eden bir çalışmaya rastlamadık. Bu çalışma, önemli sayılacak en küçük etkileri önceden belirleyerek 30 Aralık 2009’dan 12 Aralık 2026’ya kadar uygun tüm zorluk ayarlarını kapsayan bir test sunuyor.
- **F20** (critical, segment 270): “OpenTimestamps kanıtı ... ile birlikte donduruldu” says the timestamp proof was frozen alongside the protocol. The stated sequence is that the manifest was frozen first and its timestamp was then attested.  
  Proposed fix: <b>Protokol:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a> (SHA-256 <code>6e1fee56…1956</code>), sentetik testler ile bölme dosyasını da listeleyen <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a> manifest dosyasında (SHA-256 <code>4826cc57…d59d</code>) donduruldu. Manifestin <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps kanıtı</a> da sunuluyor.

## Could not verify

- The segment list does not identify which charts are marked page-only and therefore exempt from the standalone requirement.
