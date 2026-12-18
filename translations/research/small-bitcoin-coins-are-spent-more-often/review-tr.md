# Translation review: /tr/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0a49db6d441e5c0ff562b0058f17f320e3a44f2ed5dad4b21e10bcc7d6583c80`; 39543 tokens in, 12861 out; about $0.10.

## Verdict

Only after the fixes below. The Turkish translation needs to make clear what the proposed 2027 test uses, what the reported figures are compared with, and what the validation and uncertainty checks do not establish.

## Findings

- **F1** (major, segment 1): “Küçük coin'ler” drops “bitcoin” from the subject. In a standalone headline, Turkish readers could take this to mean smaller cryptocurrencies rather than small pieces of bitcoin.  
  Proposed fix: Küçük bitcoin coin'leri daha sık hareket ediyor; bitcoin genelinde ise hareket azalıyor
- **F2** (major, segment 2): “Küçük coin'ler” omits that these are pieces of bitcoin. “Bitcoin'de harcama azaldı; ne kadarı yalnızca yaşlanma” also leaves unclear that the unresolved question is how much of the overall decline is attributable to the coins getting older.  
  Proposed fix: Küçük bitcoin coin'leri (0,01 BTC'nin altında), 2013–16'da aynı yaştaki coin'lerin harcandığından daha sık harcanıyor. Bitcoin genelinde harcama azaldı; bu düşüşün ne kadarının yalnızca coin'lerin yaşlanmasından kaynaklandığı belirsiz.
- **F3** (major, segment 4): “Küçük coin'ler” drops “bitcoin” from the subject and can be read as referring to smaller cryptocurrencies.  
  Proposed fix: Küçük bitcoin coin'leri daha sık hareket ediyor; bitcoin genelinde ise hareket azalıyor
- **F4** (major, segment 26): “Sayım artığı” can be read as a remainder from counting. The chart shows a residual in spending frequency measured by coin count, not a count of leftover coins.  
  Proposed fix: Coin büyüklüğüne göre, coin sayısına dayalı harcama hızı artığının çizgi grafiği, 2014–2026: 0,01 BTC'nin altındaki coin'ler 2018'den itibaren sıfırın üzerinde, 2023–25'te yaklaşık +0,18; daha büyük coin'ler sıfıra yakın veya sıfırın altında.
- **F5** (major, segment 31): “Sayım artığı” can be read as a remainder from counting rather than a residual in spending frequency measured by coin count.  
  Proposed fix: Coin büyüklüğüne göre, coin sayısına dayalı harcama hızı artığının çizgi grafiği, 2014–2026: 0,01 BTC'nin altındaki coin'ler 2018'den itibaren sıfırın üzerinde, 2023–25'te yaklaşık +0,18; daha büyük coin'ler sıfıra yakın veya sıfırın altında.
- **F6** (critical, segment 38): “Körlemesine bir öngörü değildi” can mean that the prediction was not an uninformed guess. The disclosure is that the prediction was not blind to the preliminary estimates. “Ücretler” also fails to identify transaction fees with the fixed term “işlem ücretleri.”  
  Proposed fix: Bu eşiği kaba tahminleri gördükten sonra seçtik; dolayısıyla öngörüyü bu tahminlerden habersiz biçimde oluşturmadık. […] İşlem ücretleri, bu coin'leri hareket ettirmeyi farklı zamanlarda daha ucuz ya da daha pahalı hâle getiriyor olabilir.
- **F7** (critical, segment 40): “Bu coin'lerin tümünün toplamı kadar değerdeydi” states equality, while “about as much” states only approximate equality. The parenthetical 0.99 does not remove the need for the qualifier.  
  Proposed fix: Bitcoin tutarı esas alındığında, önceden var olan coin'lerden her yıl harcanan bitcoin, 2016–17'de bu coin'lerin toplam değerine yaklaşık eşitti (0,99 kat).
- **F8** (critical, segment 99): “Coin'lerin yaşlanmasına bağlanan payı daha belirgin gösterdi” says that the share looked more pronounced. The English says the first run made the causal explanation look more clearly supported, as well as making the slowdown look bigger.  
  Proposed fix: Bu, yavaşlamanın daha büyük olduğu ve coin'lerin yaşlanmasından kaynaklandığının daha açık olduğu izlenimini verdi: ilk çalıştırmaya göre yaşlanma, yavaşlamanın yaklaşık dörtte üçünü açıklıyordu.
- **F9** (critical, segment 100): “O tarihe kadar” introduces an explicit cutoff that can be read as 2010 for all the totals. The technical account makes clear that each affected stock total exceeded issuance; the 352,633 bitcoin is the amount incorrectly included, not the amount being compared with all issuance.  
  Proposed fix: Dolayısıyla 2010'dan itibaren her toplam, artık var olmayan 352.633 bitcoin içerdiği için oluşturulmuş bitcoin'in tamamını aşıyordu.
- **F10** (major, segment 132): “Ücret koşulları” can mean fee or pricing conditions generally. The proposed comparison is about Bitcoin transaction fees.  
  Proposed fix: Bunları birbirinden ayırmak için küçük coin'leri hangi tür işlemlerin harcadığına ve işlem ücreti koşullarına bakmak, ayrıca burada kullanılmamış sonraki bir döneme başvurmak gerekir.
- **F11** (major, segment 134): “Yavaşlamanın bir kısmı, coin'ler yaşlandığında olanın kendisidir” obscures the statement that aging itself accounts for part of the slowdown.  
  Proposed fix: Zaten var olan coin'lerde yavaşlamanın bir kısmı yalnızca coin'lerin yaşlanmasından kaynaklanıyor.
- **F12** (major, segment 139): “Ücret koşulları” does not specify transaction fees, the variable in the research question.  
  Proposed fix: Küçük coin'leri eskisinden daha sık hangi tür işlemler harcıyor ve bu coin'ler hareket ettiğinde işlem ücreti koşulları değişiyor mu?
- **F13** (critical, segment 141): “2027'nin ilk yarısında sınandığında” says when the test would be run, not which data it would use. The English proposes testing on the as-yet-unseen first-half 2027 data.  
  Proposed fix: Henüz kimsenin görmediği 2027'nin ilk yarısına ait verilerle sınandığında, daha yaşlı coin'ler yavaşlamanın en az yarısını açıklıyor mu?
- **F14** (critical, segment 178): “Nüfus örneklemesini değil” suggests sampling people, not sampling from the statistical population of outputs. “Tehlike oranları” and “sayım artığı” also obscure which rates go into the reference comparison and what H3 measures.  
  Proposed fix: H, bu çeyreğin oranları ve referans oranları için sırasıyla “temel dönemin yaşa özgü harcanma oranları H”, “bu çeyreğin yaşa özgü harcanma oranları” ve “referans alınan yaşa özgü harcanma oranları” kullanın. H3'te “2023–25 için çıktı sayısına dayalı harcama hızı artığı +0,13 (+0,05 ile +0,21)” deyin. Son cümle: “Aralıklar, sonuçların karşılaştırmaya hangi çeyreklerin girdiğine ne ölçüde bağlı olduğunu gösterir; çıktı evreninden örnekleme yapılmasından kaynaklanan belirsizliği göstermez.”
- **F15** (critical, segment 180): “Körlemesine değil” can mean the authors did not proceed without thinking. The English explicitly classifies the frozen test as not blind.  
  Proposed fix: Dondurulmuş tek bir test (P016c) var; bu bir kör test değildi.
- **F16** (critical, segment 183): “2.776 anahtar farklıdır” can be read as a difference in the key identifiers. The count is of comparison keys for which the scan and snapshot disagree.  
  Proposed fix: Ayrıca 2.776 anahtar için tarama ile anlık görüntüdeki değerler uyuşmuyor (taramanın <code>validation_ok</code> alanı uyuşmazlıkları sayar; doğrulamanın başarıyla tamamlandığı anlamına gelmez).
- **F17** (critical, segment 184): “Körlemesine değil” can mean “not done unthinkingly,” rather than identifying the test as non-blind.  
  Proposed fix: <b>Kör test değil:</b>
- **F18** (critical, segment 190): In “dört veya daha fazla yaşındaki çıktılar değerinin … %21'ini … %39'unu,” the denominator is unclear. The percentages are shares of the value of the entire existing stock, not of the older outputs' own value.  
  Proposed fix: Dört yaş ve üzerindeki çıktılar, mevcut stokun toplam değerinin 2016'da %21'ini, 2025'te %39'unu tutuyordu.
- **F19** (major, segment 196): “Tam çeyrek başları” can suggest full quarters. The column identifies the run using exact quarter-start stocks instead of approximate creation dates.  
  Proposed fix: Çeyrek başındaki stok tam olarak belirlenerek (bu sürüm)
- **F20** (major, segment 198): “Değer hızı” can be read as how quickly the value changes. H1 concerns the fall in value-based spending velocity. “%95 alt sınır” also leaves the interval reference implicit.  
  Proposed fix: H1: değer bazında harcama hızındaki 2016–17 → 2023–25 düşüşünün yalnızca yaşlanmayla öngörülen payı. %95 aralığının alt sınırı ≥ 0,5 ise desteklenir; üst sınırı &lt; 0,5 ise desteklenmez; aksi hâlde sonuç çözülmemiştir. Nokta tahmini 27 spesifikasyonun en az 18'inde ≥ 0,5 ise sonuç dayanıklıdır.
- **F21** (major, segment 204): “Sayım artığı” obscures the count-based spending-velocity measure. “Artıklarının büyüğünü ≥ 0,05 aşıyor” also makes the comparison hard to parse: 0.05 is the minimum gap above the higher of the two residuals, not a threshold for the other size classes.  
  Proposed fix: H3: (a) 2023–25 için çıktı sayısına dayalı harcama hızı artığı ≥ 0,05; (b) değeri &lt; 0,01 BTC olan çıktıların artığı, 0,01–1 BTC ve 1+ BTC sınıflarının artıklarından yüksek olanı en az 0,05 farkla aşar.
- **F22** (major, segment 215): “Maruziyeti” leaves unclear what ends on December 11 or December 6. Here exposure is the elapsed time used to calculate the last quarter's rate, distinct from the cutoff for counting spends.  
  Proposed fix: 2026 satırı 2.1 sürümünde düzeltildi: son çeyreğin harcamaları 979.718 numaralı bloğa (11 Aralık) kadar sayılıyor. Oran hesabında kullanılan süre artık, doğrulayabildiğimiz en son önceki bloğun zamanında, 11 Aralık saat 01:44 UTC'de sona eriyor. 979.718 numaralı blok o gün daha sonra geldiğinden son çeyreğin oranı yaklaşık %1'e kadar yüksek hesaplanmış olabilir. Oran hesabındaki süreyi 6 Aralık'ta bitiren dondurulmuş çıktı 0,66, 0,63, 0,92 ve +0,04 verdi; test dönemleri 2025'te sona erdiğinden etkilenmiyor.
- **F23** (major, segment 217): “İlk çeyrek ayrı” can be read as separating the first calendar quarter. The primary grouping puts coins in their first three months of age in a separate band.  
  Proposed fix: İlk üç aylık yaş grubu ayrı (birincil: 3 aydan az, 3–12 ay, 1–2, 2–4, 4–8, 8+ yıl)
- **F24** (critical, segment 221): “Bir sonraki daha genç bandın tehlike oranını … (birincil temelde 8+ yıl)” can attach 8+ years to the younger band supplying the rate. The 8+ band is the one that borrows the age-specific spending rate in the primary base.  
  Proposed fix: Temel stokun %0,5'inden azını tutan bir yaş bandı için, hemen altındaki daha genç bandın harcanma oranı kullanılır. Birincil temel dönemde bu kural 8+ yıl bandına uygulanır. Bir çeyrekte stoku olmayan bandın o çeyrekteki harcanma oranı sıfır kabul edilir.
- **F25** (critical, segment 227): “Tam bir yeniden tarama” says the rescan was full or complete, whereas “exact” refers to determining quarter-start stock membership precisely. This was not a change from partial to full-chain coverage.  
  Proposed fix: Kurucu, çeyrek başındaki stoku tam olarak belirlemek için yeniden taramayı seçti; her blok grubu çeyrek başlangıçlarında bölündü (doğrulama özgün taramayla aynı).
- **F26** (major, segment 228): “Çeyrek üyeliğini kanıtlamadığını” leaves unclear what the snapshot check could not establish: which outputs were in the stock at the start of a quarter.  
  Proposed fix: Anlık görüntüyle yapılan kontrolün, hangi çıktıların çeyrek başında stokta yer aldığını doğrulamadığını
- **F27** (major, segment 230): “Bitcoin zincirini borsalara ve diğer aracılara bağladı” can suggest that the authors technically connected the blockchain to exchanges. They linked blockchain data to exchanges and other intermediaries in their analysis.  
  Proposed fix: <a href="https://www.nber.org/papers/w29396">Makarov ve Schoar</a> (2021), Bitcoin blokzincirindeki verileri borsalarla ve diğer aracılarla ilişkilendirdi:
- **F28** (major, segment 232): “Bu çalışmanın nasıl anılacağı” means how the study should be mentioned. The section gives instructions for citing it.  
  Proposed fix: Bu çalışmaya nasıl atıf yapılacağı
- **F29** (major, segment 238): “Sayım ve değer” lists two topics but omits “count vs value,” the comparison explored in the sessions.  
  Proposed fix: Kurucuyla keşif oturumları (%1'lik örneklem, ardından tam blokzincir; sayım ve değer bazlı ölçülerin karşılaştırılması; elde tutma)
- **F30** (major, segment 245): “Yalnızca daha dar biçimde” can suggest shortening or reformatting the article. The review verdict calls for narrowing its scope.  
  Proposed fix: Tamamlandı (13 Aralık 2026): “yalnızca kapsamı daraltılarak”, 17 bulgu; yanıtlar yayımlandı
- **F31** (major, segment 254): “Tam çeyrek başı taraması” obscures that the released totals come from determining the exact stock at each quarter start. “Kutu düzeyindeki tablolar” does not identify the finer-grained tables withheld because some cells would describe a single output.  
  Proposed fix: (çeyrek başındaki stokun tam olarak belirlendiği taramadan; her sonucu tam olarak yeniden üretirler; çıktıların oluşturulduğu blok grupları düzeyindeki tablolar yayımlanmıyor, çünkü bazı hücreler tek bir çıktıyı betimliyor)
- **F32** (major, segment 277): “Yaşlı coin'lerin ne kadarını açıkladığı” can make the older coins the thing being explained. The summary point is about how much of the slowdown older coins explain.  
  Proposed fix: (bulgu, yavaşlama, yavaşlamanın ne kadarını coin'lerin yaşlanmasının açıkladığı, coin'ler ve insanlar arasındaki ayrım)
- **F33** (major, segment 281): “Hasım bir güvenilirlik incelemesi” suggests a hostile reviewer rather than an audit designed to challenge the claims. “Hakem denetimi” in the rationale can also be read as an actual referee review rather than an internal AI review in that style.  
  Proposed fix: Parantez içinde “iddiaları sorgulayan bir güvenilirlik incelemesi ve hakem tarzında yürütülen bir inceleme” kullanın. Gerekçedeki “hakem denetimi R1, R2” ifadesini “hakem tarzında yürütülen denetim R1, R2” olarak değiştirin.
- **F34** (major, segment 289): “Tam çeyrek başı üyeliği iddiası” obscures which claim was withdrawn. “Maruziyeti … saymış” also treats the duration used in the denominator as if it were another event count.  
  Proposed fix: Sayfa artık H3'ün dar bir farkla geçtiğini ve dört çeyreklik bootstrap bloklarıyla sonucun çözülmemiş kalacağını belirtiyor. Hangi çıktıların çeyrek başında stokta olduğunun kesin olarak belirlendiği iddiasının yerine doğrulama sınırlarını açıklıyor. Ayrıca 2026'ya ait betimleyici rakamları ve grafikleri düzeltiyor: son çeyrekte harcamalar 11 Aralık'a kadar sayılmış, ancak oran hesabında kullanılan süre 6 Aralık'ta sona ermişti.

## Could not verify

- Segment 100: The English placement of “more than all the bitcoin ever created” is ambiguous in isolation. The proposed wording attaches the comparison to the stock totals, consistent with segments 178, 228 and 289.
- Segment 305: It is unclear what “the ones never tested” refers to: the alternatives are introduced as already run, but the phrase could also refer to findings or to untested finding–alternative comparisons. The Turkish leaves this unresolved.
- The rendered charts, linked materials and underlying data were not supplied. Their contents and the behavior of the links could not be checked from the segment pairs.
