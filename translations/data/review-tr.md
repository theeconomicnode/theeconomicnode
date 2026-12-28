# Translation review: /tr/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5ea657405b475356082e1b09b31a9fa1277c74d707693568d275eccf376beaba`; 26630 tokens in, 13987 out; about $0.10.

## Verdict

Only after the fixes below. The Turkish version obscures the main fee-share comparison, drops the study period from a translated title, and makes some statistical definitions and research questions less precise. The truncated English column descriptions and the ambiguous question in segment 200 also need to be checked before publication.

## Findings

- **F1** (critical, segment 8): “Değerlerinden çok daha fazla ücret taşır” reads as a comparison of absolute fees with coin value, not of the coins’ share of fees with their share of value. This is also the first use of “coin” on the page and lacks the required gloss.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Bitcoin'de düşük değerli coin'lerin (ayrı bitcoin parçalarının) toplam ücretlerdeki payı, toplam bitcoin değerindeki payından çok daha yüksek]
- **F2** (major, segment 9): “Ücretlerden paylarından fazlasını taşır mı?” does not make clear which share serves as the benchmark, and “0,01 bitcoin'in altındaki coin'ler” does not explicitly attach the threshold to each coin’s value.  
  Proposed fix: <strong>Soru.</strong> Bitcoin'de değeri 0,01 bitcoin'in altındaki coin'lerin toplam ücretlerdeki payı, toplam bitcoin değerindeki payından daha mı yüksek?
- **F3** (major, segment 10): “İşleminin harcadığı coin'lere değerle orantılı olarak” leaves the transaction reference and the basis of allocation unclear. The first use of “harcanmış” also lacks the gloss distinguishing an on-chain move from a payment.  
  Proposed fix: <strong>Ölçülen.</strong> Değer aralıklarına göre coin'ler (harcanmış işlem çıktıları; “harcanmış” burada blokzincirde taşınmış demektir, mutlaka ödeme yapıldığı anlamına gelmez); her işlemin ücreti, o işlemde harcanan coin'lere değerleriyle orantılı olarak paylaştırılır; takvim yılı başına bir oran
- **F4** (major, segment 28): “Çalışmadan açık sorular” does not clearly identify unresolved questions arising from the study, and “öğrencilerin daha ileri götürmesi” does not clearly identify further investigation as the task.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F5** (critical, segment 30): “Yeni bitcoin küçülmeye devam ettikçe” can refer to bitcoin shrinking in size or value. What decreases is the quantity of new bitcoin issued to miners.  
  Proposed fix: Madencilere ihraç edilen yeni bitcoin miktarı azalmaya devam ettikçe, küçük coin'lere atfedilen ücretlerin payı artar mı, azalır mı?
- **F6** (major, segment 33): “Anahtarı adlandıran” says the lock gives the keys names. Here the lock specifies or lists the keys.  
  Proposed fix: <strong>Soru.</strong> Daha yüksek değerli Bitcoin coin'lerinde birden çok anahtarın belirtildiği kilitler daha sık mı görülür?
- **F7** (major, segment 62): “Çalışmadan açık sorular” and “daha ileri götürmesi” do not clearly say these are unresolved questions from the study for students to investigate further.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F8** (critical, segment 63): “Kalıcı olur mu?” asks whether the change is permanent, which is stronger than asking whether it lasts. “İyi duyurulmuş” also suggests a well-executed announcement rather than wide public attention.  
  Proposed fix: Geniş çapta haber olan bir Bitcoin hırsızlığı ya da cüzdan açığının ardından, belirli bir değerdeki coin'lerden daha fazlası multisig kilitlerine taşınır mı ve bu değişiklik sürer mi?
- **F9** (major, segment 64): “Bitcoin multisig kilitlerindeki büyüklük örüntüsü” can be read as a pattern in the size of the locks. Size refers to the value of the coins.  
  Proposed fix: Bitcoin'de coin'lerin değerine göre multisig kilitlerinde görülen örüntünün ne kadarı, birçok kişi adına coin'leri elinde tutan borsalardan ve diğer hizmetlerden kaynaklanır?
- **F10** (major, segment 67): “Daha geç zamanlar taşır mı?” obscures whether the question concerns when blocks arrived or the times recorded in the blocks. It concerns the recorded times.  
  Proposed fix: <strong>Soru.</strong> İki haftalık dönemin sonuna yakın blokların zaman damgaları olması gerekenden daha geç bir zamanı mı gösterir?
- **F11** (major, segment 68): “Blok başlığı zamanları” does not clearly identify the recorded timestamp field in each block header.  
  Proposed fix: <strong>Ölçülen.</strong> Zorluk dönemleri (2.016 blok); blok başlıklarındaki zaman damgaları
- **F12** (critical, segment 69): “Zorluk dönemleri 16 ile 485” can identify just two periods. The numbers are the endpoints of a range of difficulty periods.  
  Proposed fix: <strong>Dönem.</strong> 30 Aralık 2009 ile 12 Aralık 2026 arası (16. zorluk döneminden 485. zorluk dönemine kadar)
- **F13** (major, segment 86): “Çalışmadan açık sorular” and “daha ileri götürmesi” do not clearly say these are unresolved questions from the study for students to investigate further.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F14** (major, segment 87): “İki haftalık sıfırlama” can mean a reset lasting two weeks, rather than one that occurs every two weeks. “Zaman damgalarının zamanlamasını” also obscures that the pools can set the timestamps themselves.  
  Proposed fix: Madencilik havuzları, iki haftada bir yapılan zorluk ayarlaması öncesinde veya sonrasında, bloklarının zamanlamasını ya da zaman damgalarını ağ genelindeki ortalamanın gizlediği farklı biçimlerde mi ayarlar?
- **F15** (critical, segment 92): “10., 50. ve 90. yüzdelik ücret oranının dönem medyanı” can be read as one median for the three percentiles, rather than a period median for each block-level percentile separately. “Ardışık dönemlerin log değişimleri” does not say clearly that changes are taken between periods.  
  Proposed fix: <strong>Ölçülen.</strong> 2.016 blokluk tam zorluk dönemleri; günlük blok sayısı; her blokta tüm işlemler üzerinden hesaplanan ücret oranlarının 10., 50. ve 90. yüzdelik dilim değerleri için ayrı ayrı dönem medyanı (sanal bayt başına sats); ardışık dönemler arasındaki logaritmik değişimler
- **F16** (major, segment 92): The first “sat” is not defined, and the fixed unit “sats” is replaced by “sat” throughout the page. The unit should be identifiable before readers encounter rates and cutoffs expressed in it.  
  Proposed fix: At first use, write “sanal bayt başına sats; bir sat, bir bitcoin'in yüz milyonda biridir”. Use “sats” for the unit in segments 92, 115, 117, 119, 126, 135, 137, 139, 152, 167, 169, 171, 173, 175, 190, 192, 194, 196, 198, 205, 218, 220, 222, 224, 226, 228 and 230. Leave code and column names unchanged.
- **F17** (critical, segment 109): “Hepsi tek bir madenci” can refer to all blocks in the period. For the upper bound, only the untagged or unmatched blocks are assigned to one miner.  
  Proposed fix: Dönemdeki blokların eşleştirildikleri madencilik havuzlarına göre Herfindahl endeksi: alt sınır (etiketsiz veya eşleştirilemeyen her blok ayrı bir madenciye ait sayılır) ve üst sınır (etiketsiz veya eşleştirilemeyen blokların tümü tek bir madenciye ait sayılır)
- **F18** (critical, segment 111): “Hepsi tek bir madenci” can refer to all blocks in the period. For the upper bound, only the untagged or unmatched blocks are assigned to one miner.  
  Proposed fix: Dönemdeki blokların eşleştirildikleri madencilik havuzlarına göre Herfindahl endeksi: alt sınır (etiketsiz veya eşleştirilemeyen her blok ayrı bir madenciye ait sayılır) ve üst sınır (etiketsiz veya eşleştirilemeyen blokların tümü tek bir madenciye ait sayılır)
- **F19** (critical, segment 115): “10., 50. ve 90. yüzdelik ücret oranının medyanı” can imply one median calculated from all three percentiles. The median is taken across eligible blocks separately for each percentile.  
  Proposed fix: Dönemde en az iki işlem içeren bloklar için hesaplanan 10., 50. ve 90. yüzdelik dilim ücret oranlarının, her yüzdelik dilim için ayrı ayrı bloklar arasındaki medyanı; sanal bayt başına sats
- **F20** (critical, segment 117): “10., 50. ve 90. yüzdelik ücret oranının medyanı” can imply one median calculated from all three percentiles. The median is taken across eligible blocks separately for each percentile.  
  Proposed fix: Dönemde en az iki işlem içeren bloklar için hesaplanan 10., 50. ve 90. yüzdelik dilim ücret oranlarının, her yüzdelik dilim için ayrı ayrı bloklar arasındaki medyanı; sanal bayt başına sats
- **F21** (critical, segment 119): “10., 50. ve 90. yüzdelik ücret oranının medyanı” can imply one median calculated from all three percentiles. The median is taken across eligible blocks separately for each percentile.  
  Proposed fix: Dönemde en az iki işlem içeren bloklar için hesaplanan 10., 50. ve 90. yüzdelik dilim ücret oranlarının, her yüzdelik dilim için ayrı ayrı bloklar arasındaki medyanı; sanal bayt başına sats
- **F22** (major, segment 120): “Çalışmadan açık sorular” and “daha ileri götürmesi” do not clearly say these are unresolved questions from the study for students to investigate further.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F23** (major, segment 121): “Bloklar yavaşlayınca” suggests that individual blocks slow down. The comparison is about how frequently blocks arrive.  
  Proposed fix: Henüz kimsenin görmediği 2027 dönemlerine ait verilerle sınandığında, bloklar daha seyrek geldiğinde ücretler yine yükselir mi?
- **F24** (major, segment 122): “Ücretler tabandayken” blurs the distinction between fees and fee rates, while “onun üstündeki işlemler” does not say what puts the transactions above the floor.  
  Proposed fix: Ücret oranı gözlenen en düşük düzeydeyken blok alanının ne kadarı kullanılmadan kalır ve bu düzeyin üzerinde kalan işlemler hangi ücret oranlarını teklif eder?
- **F25** (critical, segment 124): The bracketed Turkish title omits “In 2014–25” and “lately”. “Daha çok harcandı” can also suggest a larger amount spent rather than more frequent spending.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25'te büyük bitcoin coin'leri daha sık harcandı, ancak son dönemde bu fark daraldı]
- **F26** (major, segment 125): “Hâlâ harcanıyor mu?” asks whether large coins are still spent at all. The English asks whether they are still spent more often than small coins.  
  Proposed fix: <strong>Soru.</strong> Büyük bitcoin coin'leri on iki yıl boyunca küçük coin'lerden daha sık mı harcandı? Bu fark hâlâ var mı?
- **F27** (major, segment 126): “Değer ve sayı devir hızı” does not distinguish the two turnover measures clearly, and “harcamadaki ortalama yaş” does not clearly identify the age of the outputs at the time they were spent.  
  Proposed fix: <strong>Ölçülen.</strong> En az 1.000 sats değerindeki işlem çıktıları, sats cinsinden değer aralıklarına göre (b1 1.000–9.999 … b8 100 BTC veya daha fazlası); değere ve çıktı sayısına göre ayrı ayrı devir hızı, çıktıların harcandıkları andaki ortalama yaşı
- **F28** (major, segment 143): “Banttaki olarak oluşturulmuş” obscures that the outputs must have been created in the specified value band before being spent that day.  
  Proposed fix: o gün harcanan ve daha önce ilgili değer aralığında oluşturulmuş çıktılar (her harcama, harcanan çıktının değer aralığına atanır) ve bu çıktıların değeri
- **F29** (major, segment 145): “Banttaki olarak oluşturulmuş” obscures that the outputs must have been created in the specified value band before being spent that day.  
  Proposed fix: o gün harcanan ve daha önce ilgili değer aralığında oluşturulmuş çıktılar (her harcama, harcanan çıktının değer aralığına atanır) ve bu çıktıların değeri
- **F30** (major, segment 146): “Çalışmadan açık sorular” and “daha ileri götürmesi” do not clearly say these are unresolved questions from the study for students to investigate further.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F31** (major, segment 147): “Bu kadar daha fazla bitcoin yerleşti” obscures that the observed change concerns a much larger quantity of bitcoin in coins in the specified value range.  
  Proposed fix: 2020'den sonra neden çok daha büyük bir bitcoin miktarı 0,001 ile 1 BTC arasındaki coin'lerde toplandı?
- **F32** (major, segment 148): “Coin'ler ... hızlandı” and “hareket etmelerine izin verdiği” can be read as a change in how fast coins travel. The question is about how quickly they were spent.  
  Proposed fix: 2022'den sonra en küçük coin'lerin harcanma hızı, ücret koşulları bu coin'lerin taşınmasına elverdiği için mi, yoksa coin'lerin oluşturulma biçimi nedeniyle mi arttı?
- **F33** (critical, segment 152): “0,01 ile 1 BTC'nin altı” does not clearly give an inclusive lower bound of 0.01 BTC and an exclusive upper bound of 1 BTC. “Oluşturulmadan itibaren” can also be misread as referring to outputs before creation rather than measuring age from creation.  
  Proposed fix: <strong>Ölçülen.</strong> Her takvim çeyreğinin başında mevcut olan, en az 1.000 sats değerindeki işlem çıktıları; değere (sats) ve çıktı sayısına göre ayrı ayrı ağırlıklandırılmış yıllık harcanma hızı; çıktıların oluşturulduğu andan itibaren ölçülen yaş aralıkları; üç değer sınıfı: 0,01 BTC'nin altı, 0,01 BTC'den 1 BTC'ye kadar (1 BTC hariç) ve 1 BTC veya üzeri
- **F34** (major, segment 163): “Oluşturulma alt kutusu” does not identify the time interval from whose start age is measured.  
  Proposed fix: Replace “çıktının oluşturulma alt kutusunun başlangıcından” with “çıktının oluşturulduğu alt zaman aralığının başından itibaren”.
- **F35** (major, segment 165): “Oluşturulma alt kutusu” does not identify the time interval from whose start age is measured.  
  Proposed fix: Replace “çıktının oluşturulma alt kutusunun başlangıcından” with “çıktının oluşturulduğu alt zaman aralığının başından itibaren”.
- **F36** (critical, segment 167): “Sat onluk basamakları” suggests digit positions rather than ranges defined by powers of ten. “0,01 ile 1 BTC'nin altı” also obscures the lower and upper bounds of the 6–7 group.  
  Proposed fix: çıktının kendi değeri: sıfır; 1.000 sats altı (0-2: sats cinsinden 0 ile 2 arasındaki onluk büyüklük sınıfları); 1.000–9.999 sats (3); 10.000–99.999 (4); 100.000–999.999 (5, 0,01 BTC'nin altı); 0,01 BTC'den 1 BTC'ye kadar (1 BTC hariç; 6-7); 1 BTC veya üzeri (8+)
- **F37** (critical, segment 177): “2009'da yapılan harcamaların düşüldüğü” can mean deducting expenditure amounts rather than removing spends from the aggregate. “Düğüm düzeyinde mutabakatı ... hâlâ beklemektedir” obscures the remaining validation: the node-level reconciliation has not been completed.  
  Proposed fix: <b>Bu dosyanın farkı:</b> Aynı toplulaştırılmış veriler, aynı aralık düzeyindeki dosyalardan 2009'da harcanan çıktılar düşülerek oluşturulmuştur. Sütunlar aynıdır; 3.499 satır vardır (2010'un 1. çeyreğine ait bir satır yalnızca hata nedeniyle vardı). Dosyadaki stoklar artık ihraç takvimine göre çıkarılmış olması gereken bitcoin miktarını aşmıyor. &quot;Loader-corrected&quot; yalnızca bu düzeltmeyi ifade eder: Çeyrek sınırlarının, önceki çıktıların ve tam anlık görüntünün düğüm düzeyinde karşılaştırılarak tutarlılıklarının denetlenmesi (bkz. Doğrulama) henüz tamamlanmadı.
- **F38** (major, segment 186): “Oluşturulma alt kutusu” does not identify the time interval from whose start age is measured.  
  Proposed fix: Replace “çıktının oluşturulma alt kutusunun başlangıcından” with “çıktının oluşturulduğu alt zaman aralığının başından itibaren”.
- **F39** (major, segment 188): “Oluşturulma alt kutusu” does not identify the time interval from whose start age is measured.  
  Proposed fix: Replace “çıktının oluşturulma alt kutusunun başlangıcından” with “çıktının oluşturulduğu alt zaman aralığının başından itibaren”.
- **F40** (critical, segment 190): “Sat onluk basamakları” suggests digit positions rather than ranges defined by powers of ten. “0,01 ile 1 BTC'nin altı” also obscures the lower and upper bounds of the 6–7 group.  
  Proposed fix: çıktının kendi değeri: sıfır; 1.000 sats altı (0-2: sats cinsinden 0 ile 2 arasındaki onluk büyüklük sınıfları); 1.000–9.999 sats (3); 10.000–99.999 (4); 100.000–999.999 (5, 0,01 BTC'nin altı); 0,01 BTC'den 1 BTC'ye kadar (1 BTC hariç; 6-7); 1 BTC veya üzeri (8+)
- **F41** (major, segment 199): “Çalışmadan açık sorular” and “daha ileri götürmesi” do not clearly say these are unresolved questions from the study for students to investigate further.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F42** (critical, segment 200): “Ücret koşulları ne zaman hareket ettiklerini değiştiriyor mu?” chooses a causal reading: fee conditions affect the timing of coin movements. The English can also ask whether fee conditions change at the time of those movements. The two readings pose different research questions.  
  Proposed fix: Confirm the intended reading. If the question is about coincident changes: “Hangi tür işlemler küçük coin'leri eskisinden daha sık harcıyor ve bu coin'ler taşındığında ücret koşulları değişiyor mu?” If it is about an effect on timing: “Hangi tür işlemler küçük coin'leri eskisinden daha sık harcıyor ve ücret koşulları bu coin'lerin ne zaman taşındığını etkiliyor mu?”
- **F43** (critical, segment 205): “Şansa göre net” does not tell the reader that the share expected by chance is deducted. “Coinbase değil” also obscures that the exclusion applies to outputs of coinbase transactions and omits the required first-use gloss.  
  Proposed fix: <strong>Ölçülen.</strong> En az 1.000 sats değerindeki işlem çıktıları (OP_RETURN çıktıları ve coinbase işlemlerinin, yani blok ödülünü dağıtan özel işlemlerin, çıktıları hariç); dolar cinsinden yuvarlak bir değere sahip çıktıların payı (rastlantıyla beklenen pay düşüldükten sonra) ve değeri 10.000 ya da 1.000 sats'ın katı olan çıktıların payı
- **F44** (major, segment 216): “Günün USD kapanışında” can describe when the output value is measured. The daily USD closing price is the basis for converting the output value into dollars.  
  Proposed fix: günün USD cinsinden kapanış fiyatına göre hesaplanan çıktı değeri: küçük, $100'ün altı; orta, $100 ile $10.000 arası; büyük, $10.000'in üstü
- **F45** (major, segment 232): “Şans düzeltmesi” does not clearly explain that the comparison bands are used to account for outputs near the target levels by chance.  
  Proposed fix: bu düzeylerden %3–5 uzakta, yaklaşık iki kat genişlikteki karşılaştırma aralıklarında yer alan çıktılar; rastlantı payını hesaba katmak için kullanılır: net dolar payı = (usd_near − usd_bg / 2) / n
- **F46** (critical, segment 234): In “1, 2, 2,5 veya 5 × 10ⁿ doların ±%1 ... içindeki çıktılar”, the multiplier can be read as applying only to 5, and the wording does not clearly apply the tolerance to each output’s dollar value at the daily close.  
  Proposed fix: Günün kapanış fiyatı üzerinden dolar cinsinden değeri, $0,50'den başlayan (1, 2, 2,5 veya 5) × 10ⁿ dolar düzeylerinden birinin ±%1'lik aralığında kalan çıktılar (aralık logaritmik ölçekte simetriktir)
- **F47** (major, segment 235): “Çalışmadan açık sorular” and “daha ileri götürmesi” do not clearly say these are unresolved questions from the study for students to investigate further.  
  Proposed fix: <strong>Çalışmadan doğan ve henüz yanıtlanmamış sorular</strong> (öğrencilerin daha ayrıntılı incelemesi için):
- **F48** (major, segment 236): “Bitcoin yuvarlama testi” can describe a test that rounds values, rather than a test of whether observed bitcoin amounts are round. “Aynı hikâyeyi mi anlatır?” does not clearly express whether the test points to the same conclusion.  
  Proposed fix: Bir tutarın bitcoin cinsinden yuvarlak olup olmadığını sınayan ve tutarın büyüklüğüne göre ölçeklenen bir test aynı sonuca mı işaret eder?

## Could not verify

- The final clause in segments 218, 220, 222, 224, 226 and 228 is truncated in both languages after “bt”. The complete English source is needed to verify the missing column reference and finish the Turkish sentences.
- Segment 200 does not establish whether the second question is about coincident changes in fee conditions or about their effect on when coins move.
- The referenced heading for “Validation” in segment 177 is not supplied, so the exact match of “Doğrulama” to the published Turkish heading could not be checked.

## Minimal-diff review, 2026-12-28

Segments [6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 154, 155, 188, 210, 214, 267] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish the amount of bitcoin moved from how often coins moved, preserve the hypothetical questions, and clarify several measurement descriptions.

- **F49** (major, segment 9): The link gives only the Turkish wording, omitting the exact English title required when citing a TEN study. In the Turkish title, “mal olur mu?” does not explicitly mark the hypothetical, and “coin'lerin içerdiğinden” leaves the amount being compared implicit.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [Yeni Bitcoin imzaları kullanılsa, maliyetleri çok küçük bitcoin coin'lerinde bulunan tutarı aşar mıydı?]</a>
- **F50** (major, segment 10): “Daha pahalı hale getirir mi?” leaves the hypothetical unstated, and “o coin'in içerdiğinden” makes the reader supply what is being compared with the cost of adding the coin.  
  Proposed fix: <strong>Soru.</strong> Yeni Bitcoin imzaları kullanılsa, küçük bir bitcoin coin'ini bir işleme eklemenin maliyeti, o coin'de bulunan tutarı aşar mıydı?
- **F51** (major, segment 11): “Her biri … sabit bir ücretle fiyatlanır” can read as assigning a price to each coin. The fixed fee is the cost assigned in the calculation for adding one more transaction input, not the coin's own price.  
  Proposed fix: hesaplamada her coin için maliyet, işleme bir girdi daha eklemenin sabit ücreti olarak alınır
- **F52** (major, segment 69): “Coin başına tek seferlik bir maliyet” can suggest a single per-coin figure. “Coin by coin” asks for the one-time cost separately for each coin.  
  Proposed fix: Eski coin'ler yeni imzalara taşınsaydı, tek seferlik maliyet her bir coin için ayrı ayrı ne olurdu?
- **F53** (major, segment 155): “10., 50. ve 90. yüzdelik ücret oranı” can read as describing percentage-based fees. These are three percentiles of the fee rate within each block, with a separate median across the period for each percentile.  
  Proposed fix: blok başına hesaplanan 10., 50. ve 90. ücret oranı yüzdeliklerinin her biri için dönem medyanı
- **F54** (major, segment 155): “Sanal bayt başına sat” changes the fixed unit label “sats.” In Turkish, bare “sat” can also be read as the imperative “sell.”  
  Proposed fix: sanal bayt başına sats
- **F55** (major, segment 210): “Coin'lerde tutulan miktar” can suggest that people deliberately kept bitcoin in those coins. The question is about the amount contained in coins in the specified size range.  
  Proposed fix: 0,001 ile 1 BTC arasındaki coin'lerde bulunan toplam bitcoin miktarı 2016 ile 2025 arasında neden bu kadar arttı?
- **F56** (critical, segment 214): “Var olan bitcoin eskisinden daha az harcanıyor” can mean that bitcoin is spent less frequently. The English contrasts how much of the existing bitcoin was spent with how often small coins were spent for their age.  
  Proposed fix: <strong>Soru.</strong> Mevcut bitcoin'in eskisine göre daha azı harcanıyor. Peki yaşları hesaba katıldığında küçük coin'ler neden daha sık harcanıyor?
- **F57** (major, segment 267): “$20,00 gibi dolarla mı” does not clearly make $20.00 an example of a price expressed in dollars. It can instead read as a description of the small amounts being studied.  
  Proposed fix: <strong>Soru.</strong> 2025'te küçük tutarlar dolar cinsinden mi (örneğin $20,00), yoksa bitcoin cinsinden mi fiyatlanmış gibi görünüyordu?

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The Turkish should make clear that the Kaggle notebook contains runnable code that reproduces the study’s charts.

- **F58** (major, segment 70): “Bir not defteriyle” can be read as referring to ordinary written notes rather than an executable Kaggle notebook. This obscures how readers can reproduce the charts.  
  Proposed fix: (çalışmanın grafiklerini yeniden üreten çalıştırılabilir bir kod defteriyle)
