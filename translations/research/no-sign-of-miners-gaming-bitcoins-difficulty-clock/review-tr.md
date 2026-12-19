# Translation review: /tr/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a7b3eeea4e92cad6d5c304fec86e5bc3e30a1b497535953c00855823a39a3f56`; 29202 tokens in, 11059 out; about $0.08.

## Verdict

Only after the fixes below. The Turkish version blurs the distinction between a practically meaningful effect and a statistically significant one, obscures the comparison behind the main slowdown estimate, and makes the confirmation sample and some date boundaries less clear. These issues affect the headline, summary, charts and methods disclosures.

## Findings

- **F1** (critical, segment 1): “Madenci tepkisi görülmedi” says no miner response was observed at all. The English says there is no sign miners acted on this particular incentive. “Cezbediyor” also leaves out who is tempted.  
  Proposed fix: Bitcoin&#x27;in madencilik zorluğunu yeniden ayarlaması madenciler için bir teşvik. Bu teşvike göre hareket ettiklerine dair işaret yok
- **F2** (major, segment 2): “Sonraki ayarı kolaylaştırmak” makes the adjustment itself sound easier to perform. The point is that mining would be easier after the next difficulty adjustment.  
  Proposed fix: 2009–2026 döneminde Bitcoin madencilerinin, bir sonraki zorluk ayarının ardından madenciliği kolaylaştırmak için yavaşladığına ya da saati kaydırdığına dair kanıt yok; küçük veya münferit etkiler dışlanamaz.
- **F3** (major, segment 3): “Son gözden geçirme” identifies the last review, not the last revision to the published study.  
  Proposed fix: Son değişiklik: 19 Aralık 2026
- **F4** (critical, segment 8): “Anlamlı ölçüde yavaşlamadı” can be read as a claim of no statistically significant slowdown. The English says the slowdown did not reach a practically meaningful size.  
  Proposed fix: blokların gelişinde önemli sayılacak büyüklükte bir yavaşlama olmadı
- **F5** (critical, segment 30): “Anlamlı en küçük etki” can make the chart denominator sound like the smallest statistically significant effect rather than the smallest effect that would matter.  
  Proposed fix: her tahmin, önemli sayılacak en küçük etkiye oranı olarak gösterilir
- **F6** (critical, segment 36): “Anlamlı en küçük etki” can make the chart denominator sound like the smallest statistically significant effect rather than the smallest effect that would matter.  
  Proposed fix: her tahmin, önemli sayılacak en küçük etkiye oranı olarak gösterilir
- **F7** (major, segment 42): “Test ‘dışlanmış’ olur” can mean that the test itself is excluded. The English uses shorthand for the decision label that applies to the tested effect.  
  Proposed fix: Çizginin tamamı bu eşiğin solunda kalıyorsa testin sonucu “dışlandı” olarak sınıflandırılır.
- **F8** (critical, segment 63): “Ortalama %1,6 daha yavaş geldi; dönemin ortasında alınan aynı ölçümle karşılaştırıldığında” states 1.6% first as the raw slowdown relative to the preceding days and leaves the mid-period comparison dangling. The estimate is for the slowdown after that comparison.  
  Proposed fix: Son gün blokların önceki günlerin eğilimine göre ne kadar yavaş geldiğini ölçtük ve bundan dönemin ortasında elde edilen aynı ölçümü çıkardık. Buna göre son gün bloklar ortalama %1,6 daha yavaş geldi (aralık: −%0,7 ile +%3,9).
- **F9** (critical, segment 79): “Hesaplama gücünün artması hesaba katılmış olur” presents growth in computing power as a given. The English says the fitted line allows for possible growth; it does not say that growth was observed.  
  Proposed fix: (böylece hesaplama gücünün dönem içinde artmış olabileceği hesaba katılır)
- **F10** (critical, segment 89): “2012’ye kadar” can be read as ending before 2012. The era includes 2012, as confirmed by the next era starting in 2013.  
  Proposed fix: 2012 ve öncesi: 35 saniye (48 dönem)
- **F11** (critical, segment 100): “2012’ye kadar” can be read as ending before 2012. The era includes 2012, as confirmed by the next era starting in 2013.  
  Proposed fix: 2012 ve öncesi: 35 saniye (48 dönem)
- **F12** (critical, segment 120): “Her iki yarısında da … her iki yönde” can imply that each half showed deviations in both directions. The 2% bound applies to one average per half: negative in one half, positive in the other.  
  Proposed fix: Yine de Aralık 2009'dan bu yana incelenen 470 dönemde, ayardan önceki son günün kendi eğiliminden ortalama sapması verilerin iki yarısında da mutlak değer olarak %2'yi aşmadı (birinde −%0,8, diğerinde +%1,6).
- **F13** (major, segment 123): “Bunlardan birini üretebilir” leaves it unclear that either gap pattern could result from the software or pool conventions. “İlla birinin saati değiştirmesi olmak zorunda değildir” also obscures the distinction between the measured shift and an actual clock change.  
  Proposed fix: Zaman damgasındaki bu küçük kayma, birinin saati değiştirdiği anlamına da gelmez. Önceki blok ile son blok arasındaki sürenin uzaması ya da son blok ile sonraki blok arasındaki sürenin kısalması ölçülen değeri yükseltir. Dönem sınırında kullanılan madencilik yazılımı veya havuz uygulamaları bu iki durumdan herhangi birine yol açabilir.
- **F14** (major, segment 137): In “ortalama onu gizlediğinde,” the pronoun “onu” has no clear referent in Turkish. It is the miners’ conduct that the average can hide.  
  Proposed fix: Geriye daha ilginç bir soru kalıyor: Davranışları ortalamada görünmüyorsa kimler harekete geçiyor olabilir?
- **F15** (critical, segment 149): “12 Aralık 2026’ya kadar” leaves the cutoff date’s inclusion unclear. “Through” explicitly includes December 12.  
  Proposed fix: 12 Aralık 2026 dâhil olmak üzere o tarihe kadarki verileri kapsayan sonuçlar sabittir.
- **F16** (major, segment 153): “Yavaş geldiğinde” in both the question and the translated citation drops the comparative in “come slower” and “came slower.” The comparison is with the usual pace, not with an unspecified definition of slow.  
  Proposed fix: Bloklar, madencilerin kontrol etmediği nedenlerle dönem sonuna doğru daha yavaş geldiğinde, ücretler diğer yavaşlamalardan sonra olduğu gibi yükseliyor mu? <span class="muted">İlgili: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks came slower, fees were higher</a> [Bitcoin blokları daha yavaş geldiğinde ücretler daha yüksekti].</span>
- **F17** (major, segment 157): “Nasıl çalıştığımıza yeni misiniz?” is a literal rendering that does not idiomatically ask whether the reader is unfamiliar with the project’s research methods.  
  Proposed fix: <b>Çalışma yöntemlerimizi ilk kez mi inceliyorsunuz?</b> <a href="/methods/notes/why-we-timestamp-protocols/">Testlerimizi sonuçlara bakmadan önce neden sabitlediğimiz.</a>
- **F18** (major, segment 163): “Artı herhangi bir düzeltme bildirimi” does not clearly promise a notice for every correction in addition to the weekly publication email.  
  Proposed fix: Yalnızca yeni bir yayın olan haftalarda bir e-posta göndeririz. Ayrıca yapılan her düzeltmeyi bildiririz.
- **F19** (critical, segment 168): “Çift dönem verileri fiziksel olarak ayrı tutulmadı” can refer to paired periods rather than even-numbered periods. This obscures which data were not physically withheld.  
  Proposed fix: ancak çift numaralı dönemlere ait veriler fiziksel olarak ayrı tutulmadı.
- **F20** (major, segment 176): “Kendi eşiğinin oranı” does not specify that the estimate is divided by its own threshold. That denominator explains why equal chart shares do not imply equal economic effects.  
  Proposed fix: Eşik grafiği, her tahminin kendi eşiğine oranını gösterir (H1 için logaritmik ölçekte); bu yüzden eşit oranlar eşit ekonomik etkiler anlamına gelmez.
- **F21** (critical, segment 179): “235 çift dönem” can mean 235 pairs of periods, changing what the count refers to. The sample is 235 even-numbered periods.  
  Proposed fix: 235 çift numaralı dönem üzerinden
- **F22** (major, segment 182): “Havuzların dengeleyici davranışı” can imply that pools acted to balance one another. The English refers to behavior whose effects may cancel, without attributing that intention to pools.  
  Proposed fix: tek tek havuzların etkileri birbirini götüren davranışlarının daha küçük ya da münferit etkileri gizleyip gizlemediği belirsizliğini koruyor.
- **F23** (major, segment 184): “2.016’ya bölünebilen bir yükseklikte” leaves the kind of height implicit in a formal definition. The divisibility condition applies to block height, for which the glossary specifies “blok yüksekliği.”  
  Proposed fix: <b>Zorluk dönemi:</b> 2.016'ya tam bölünen bir blok yüksekliğinde başlayan art arda 2.016 blok
- **F24** (major, segment 186): “Soru … hızlandırıldı” says the question itself was accelerated, obscuring that it was given expedited handling.  
  Proposed fix: Soru 14 Aralık 2026'da kayda alındı ve hızlandırılmış incelemeye alındı. İşlem sırası aşağıdadır (tüm saatler UTC):
- **F25** (major, segment 191): “Çift yarıda” does not clearly identify the even-numbered confirmation periods. “Zaman damgası belgesini kontrol eden bir geçit” also obscures that checking the attestation was a prerequisite for the run.  
  Proposed fix: <b>15 Aralık, 00:24:28:</b> çift numaralı dönemlerden oluşan yarıda ilk çalıştırma denemesi. Çalıştırma öncesinde zaman damgasının Bitcoin bloğunda belgelendiği kontrol edildi. Deneme, çıktı klasörü bulunmadığı için çıktı yazmadan durdu.
- **F26** (major, segment 245): “Bitcoinleri” specifies Bitcoin as the asset exposed to attacks. The English attributes to the cited authors a claim about “coins” without naming a specific currency in that claim.  
  Proposed fix: stratejinin kripto paraları saldırılara açık hâle getirdiğini savundu
- **F27** (major, segment 245): “Hesaplama gücünün çoğunluğunun time-warp saldırısı” makes computing power itself the attacker. The phrase refers to miners who control most of that power.  
  Proposed fix: hesaplama gücünün çoğuna sahip madencilerin gerçekleştirebileceği time-warp saldırısını önler
- **F28** (major, segment 279): “Nedeniyle ve sonucu etkileyip etkilemediğiyle” reads as a broken causal phrase and obscures what information the log provides for each change.  
  Proposed fix: Bu günlük, yayımdan sonra çalışmada yapılan her değişikliği, değişikliğin nedenini ve sonucu etkileyip etkilemediğini kaydeder.
- **F29** (major, segment 295): “Madencilerin neye karşı test edildiğini” suggests that miners were tested against something. The change was to name the behavior the study tested for, not to suggest that individual miners were tested.  
  Proposed fix: Tek cümlelik bulgu artık madencilerin hangi davranışının test edildiğini (bir sonraki dönemde madenciliği kolaylaştırma) açıkça belirtiyor; böylece ana sayfada ve arama sonuçlarında doğru anlaşılıyor.
- **F30** (major, segment 299): “Hangi dönem ve örneklem için geçerli olduğunu” turns the chart’s time and sample coverage into a claim about where its result is valid.  
  Proposed fix: hangi dönemi ve örneklemi kapsadığını

## Could not verify

- The rendered charts and the contents of the linked pages and files were not supplied. The review covers the supplied labels, alternative text and link markup, not their rendering or destinations.
