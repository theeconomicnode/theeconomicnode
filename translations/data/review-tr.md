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

Segments [6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 93, 96, 126, 132, 150, 154, 155, 172, 174, 187, 188, 206, 208, 210, 214, 215, 226, 228, 230, 249, 251, 253, 263, 267] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to restore the hypothetical framing of the signature-cost questions, clarify what several measurements count or compare, and restore the missing study period in the translated title.

- **F49** (critical, segment 9): “Mal olur mu?” does not mark the hypothetical as explicitly as “Would … cost,” and “içerdiğinden” leaves the comparison amount implicit. The citation also replaces the English title rather than retaining it with a bracketed translation, and the translated title does not identify the coins as bitcoin coins.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Yeni Bitcoin imzaları kullanılsa, bunların maliyeti çok küçük bitcoin coin'lerinin içerdiği tutarı aşar mıydı?]
- **F50** (critical, segment 10): “Daha pahalı hale getirir mi?” reads as a general question about what the signatures do, rather than what would happen if they were used. The comparison is specifically between the cost of adding the coin to a transaction and the amount the coin contains.  
  Proposed fix: <strong>Soru.</strong> Yeni Bitcoin imzaları kullanılsa, küçük bir bitcoin coin'ini bir işleme eklemenin maliyeti o coin'in içerdiği tutarı aşar mıydı?
- **F51** (major, segment 11): “Her biri … sabit bir ücretle fiyatlanır” can be read as pricing the coins themselves. The fixed fee is the cost assigned to adding one more transaction input.  
  Proposed fix: <strong>Ölçülen.</strong> Çıktı türüne ve değer bandına göre coin'ler (harcanmamış işlem çıktıları); her coin için, işleme bir girdi daha eklemenin maliyeti olarak sabit bir ücret kullanılır. Ayrıca, biçime ve değer bandına göre kayıtlı çıktı tutarları ölçülür.
- **F52** (major, segment 69): “Coin'leri yeni imzalara taşımak” makes the signatures themselves sound like a destination. The question is about the one-time cost per coin of moving old coins to use the new signatures.  
  Proposed fix: Eski bitcoin coin'leri yeni imza düzenine geçirilse, coin başına tek seferlik maliyet ne olurdu?
- **F53** (major, segment 93): “Küçük coin'lere atfedilen ücret payı” can mean fees attributed to small coins as their source. The English asks about the share of fees allocated to small coins in the calculation.  
  Proposed fix: Yeni çıkarılıp madencilere verilen bitcoin miktarı azalmaya devam ettikçe, ücretlerin hesaplamada küçük bitcoin coin'lerine ayrılan payı artar mı, azalır mı?
- **F54** (major, segment 96): “Bir kilide daha sık mı sahiptir?” can suggest how often a coin acquires or has the lock over time. The comparison is whether this type of lock is more common among coins of greater value.  
  Proposed fix: <strong>Soru.</strong> Değeri daha yüksek bitcoin coin'lerinde birden çok anahtarı belirten kilitler daha mı yaygın?
- **F55** (major, segment 126): “Multisig kilitleri” leaves the type of lock unexplained in a Turkish reader question. “Çoklu imza” conveys what “multisig” denotes.  
  Proposed fix: Kamuoyunda geniş yer bulan bir Bitcoin hırsızlığının ya da cüzdandaki bir açığın ardından, belirli bir büyüklükteki bitcoin coin'lerinden daha fazlası çoklu imza kilitlerine taşınır mı ve bu değişiklik sürer mi?
- **F56** (major, segment 150): “Zaman damgalarının zamanlamasını … ayarlar” suggests choosing when to apply a timestamp. It does not clearly distinguish the time of block production from the time recorded in the block's timestamp.  
  Proposed fix: İki haftada bir yapılan sıfırlama dolaylarında madencilik havuzları arasında, blokların üretildiği zamanlar veya blokların zaman damgalarında belirtilen saatler bakımından ağ genelindeki ortalamanın gizlediği farklar var mı?
- **F57** (critical, segment 155): “10., 50. ve 90. yüzdelik ücret oranı” can be read as percentage fee rates. The numbers identify three percentiles of each block's fee rates, with a separate period median for each. “Sanal bayt başına sat” also changes the fixed unit name “sats.”  
  Proposed fix: her blok için hesaplanan 10., 50. ve 90. ücret oranı yüzdeliklerinin her biri için dönem medyanı (ücret oranı sanal bayt başına sats cinsindendir; yüzdelikler blok ağırlığına göre hesaplanır ve coinbase işlemi dışarıda bırakılır)
- **F58** (major, segment 155): “Ardışık dönemlerin log değişimleri” does not clearly say that the changes are logarithmic or that they are measured between consecutive periods.  
  Proposed fix: ardışık dönemler arasındaki logaritmik değişimler
- **F59** (major, segment 172): “Eşlenen madencilik havuzuna göre” can suggest that the index is based on one pool. “Her blok ayrı bir madenci” also reads as equating a block with a miner rather than assigning it to a miner for the bound.  
  Proposed fix: dönemin bloklarının eşleştirildikleri madencilik havuzlarına göre dağılımının Herfindahl endeksi: alt sınır (etiketsiz veya eşleştirilememiş blokların her biri ayrı bir madenciye ait sayılır) ve üst sınır (bu blokların tümü aynı madenciye ait sayılır)
- **F60** (major, segment 174): “Eşlenen madencilik havuzuna göre” can suggest that the index is based on one pool. “Her blok ayrı bir madenci” also reads as equating a block with a miner rather than assigning it to a miner for the bound.  
  Proposed fix: dönemin bloklarının eşleştirildikleri madencilik havuzlarına göre dağılımının Herfindahl endeksi: alt sınır (etiketsiz veya eşleştirilememiş blokların her biri ayrı bir madenciye ait sayılır) ve üst sınır (bu blokların tümü aynı madenciye ait sayılır)
- **F61** (critical, segment 187): The bracketed Turkish title omits “In 2014–25,” so a reader relying on the translation does not get the period to which the finding applies.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25'te büyük bitcoin coin'leri daha sık harcandı, ancak son dönemde fark daraldı]
- **F62** (major, segment 206): “Bir harcama, tükettiği çıktının bandına atanır” can sound like a purchase classification. The unit assigned to the value band is the use of an individual output as a transaction input.  
  Proposed fix: o gün harcanan ve oluşturuldukları andaki değerleri ilgili banda giren çıktılar ve bunların değerleri (bir çıktının işlem girdisi olarak kullanılması, o çıktının değer bandına atanır)
- **F63** (major, segment 208): “Bir harcama, tükettiği çıktının bandına atanır” can sound like a purchase classification. The unit assigned to the value band is the use of an individual output as a transaction input.  
  Proposed fix: o gün harcanan ve oluşturuldukları andaki değerleri ilgili banda giren çıktılar ve bunların değerleri (bir çıktının işlem girdisi olarak kullanılması, o çıktının değer bandına atanır)
- **F64** (major, segment 210): “Coin'lerde tutulan miktar” can suggest an amount people chose to hold. The question refers to the aggregate amount of bitcoin contained in coins in the stated range.  
  Proposed fix: 0,001 ile 1 BTC aralığındaki coin'lerde bulunan bitcoin miktarı 2016 ile 2025 arasında neden bu kadar arttı?
- **F65** (critical, segment 214): “Var olan bitcoin eskisinden daha az harcanıyor” can mean it is spent less often. The English first describes how much existing bitcoin is spent, then contrasts that with how often small coins are spent once their age is taken into account.  
  Proposed fix: <strong>Soru.</strong> Mevcut bitcoin'in eskisine göre daha azı harcanıyor. Öyleyse küçük bitcoin coin'leri, yaşları hesaba katıldığında neden daha sık harcanıyor?
- **F66** (critical, segment 215): “0,01 ile 1 BTC'nin altı” does not clearly state that the middle class includes 0.01 BTC and excludes 1 BTC. “1.000 sat” and “(sat)” also replace the fixed unit name “sats.”  
  Proposed fix: <strong>Ölçülen.</strong> her takvim çeyreğinin başında mevcut olan ve değeri en az 1.000 sats olan işlem çıktıları; değer (sats) ve çıktı sayısına göre ayrı ayrı ağırlıklandırılan yıllık harcama hızı; çıktıların oluşturulmasından bu yana geçen süreye göre yaş bantları; büyüklük sınıfları: 0,01 BTC'nin altı, 0,01 BTC ve üzeri ancak 1 BTC'nin altı, 1 BTC ve üzeri
- **F67** (critical, segment 230): “0,01 ile 1 BTC'nin altı” leaves the lower boundary of classes 6–7 unclear. The source includes 0.01 BTC and excludes 1 BTC. The unit “sats” is also rendered as “sat.”  
  Proposed fix: çıktının kendi değeri: sıfır değerli; 1.000 sats altı (0-2: sats cinsinden 0 ile 2 arasındaki on tabanlı büyüklük sınıfları); 1.000–9.999 sats (3); 10.000–99.999 (4); 100.000–999.999 (5, 0,01 BTC'nin altı); 0,01 BTC ve üzeri ancak 1 BTC'nin altı (6-7); 1 BTC ve üzeri (8+)
- **F68** (critical, segment 253): “0,01 ile 1 BTC'nin altı” leaves the lower boundary of classes 6–7 unclear. The source includes 0.01 BTC and excludes 1 BTC. The unit “sats” is also rendered as “sat.”  
  Proposed fix: çıktının kendi değeri: sıfır değerli; 1.000 sats altı (0-2: sats cinsinden 0 ile 2 arasındaki on tabanlı büyüklük sınıfları); 1.000–9.999 sats (3); 10.000–99.999 (4); 100.000–999.999 (5, 0,01 BTC'nin altı); 0,01 BTC ve üzeri ancak 1 BTC'nin altı (6-7); 1 BTC ve üzeri (8+)
- **F69** (major, segment 267): “$20,00 gibi dolarla mı” can sound like a question about payment in dollars. The example illustrates a dollar-denominated amount, and the question is whether the amounts appeared to have been set in dollars or in bitcoin.  
  Proposed fix: <strong>Soru.</strong> 2025'te küçük tutarlar dolar cinsinden mi belirlenmiş görünüyordu (örneğin 20,00 ABD doları), yoksa bitcoin cinsinden mi?

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as a labelled translation. This verdict applies only to the segment reviewed.

None.
