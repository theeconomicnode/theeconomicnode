# Translation review: /tr/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bc1b3984f0beb0d067182ffb8f88049e80f7843153eecb393c68afef3accd9bf`; 23472 tokens in, 13870 out; about $0.09.

## Verdict

Only after the fixes below. Several entries misstate how a measure is calculated or how a result should be interpreted. The citation controls also need to distinguish citing a definition from quoting its text.

## Findings

- **F1** (major, segment 1): “İşlevsel tanımları” means functional definitions, not definitions that specify how measures are applied or calculated.  
  Proposed fix: TEN’in işlemsel tanımları
- **F2** (major, segment 2): “Nasıl saydığımız” omits the promise of an exact counting method, and “nasıl alıntılanacağı” tells readers how to quote rather than how to cite.  
  Proposed fix: Bitcoin ölçülerimizin ve temel terimlerimizin ne anlama geldiğini, bunları tam olarak nasıl saydığımızı, sınırlılıklarını ve her birine nasıl atıf yapılacağını sade bir dille açıklıyoruz.
- **F3** (major, segment 4): “İşlevsel tanımları” describes functions rather than operational definitions.  
  Proposed fix: TEN’in işlemsel tanımları
- **F4** (major, segment 5): “Nasıl saydığımız” omits “exactly,” and “bağlantısıyla alıntılayabilirsiniz” makes the entry link sound like a way to quote the entry rather than cite it.  
  Proposed fix: Ölçülerimizin ve temel terimlerimizin ne anlama geldiğini ve bunları tam olarak nasıl saydığımızı sade bir dille açıklıyoruz. Bir maddeye atıf yapmak için o maddenin bağlantısını kullanın.
- **F5** (major, segment 6): “Yerinde değiştirilmez” does not clearly say that the wording of an existing version is never overwritten.  
  Proposed fix: Bir ölçünün mevcut sürümündeki ifade hiçbir zaman değiştirilmez. Tanım değişirse <a href="/methods/measures/">ölçü kaydımızda</a> tarihli yeni bir sürüm olarak yer alır.
- **F6** (major, segment 18): “Tarihin dilimlerinden yeniden örnekleme” can mean resampling observations from within historical slices. The English says the stretches of history are themselves resampled.  
  Proposed fix: Çalışmalarımızda bu, geçmiş verileri ardışık zaman dilimleri hâlinde yeniden örnekleyerek elde ettiğimiz, verilerle tutarlı değerler aralığıdır.
- **F7** (major, segment 22): “Bitcoin blokları yavaşladığında” says the blocks slow down, without identifying the finding as one about their arrival pace.  
  Proposed fix: [Bitcoin bloklarının geliş hızı düştüğünde ücretler yükselir]
- **F8** (major, segment 23): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F9** (major, segment 24): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F10** (major, segment 29): “Eski coinlerin birikmesi” describes an accumulation process. The English refers to the presence of many older coins, regardless of how that age mix arose.  
  Proposed fix: Coinlerin yaşını sabit tutan bir harcama oranıdır. Böylece yaşı daha büyük coinlerin çok olması, harcamanın daha az olduğu izlenimini vermez.
- **F11** (major, segment 31): “2013–16 yaş dağılımıyla gerçek oranlardır” does not clearly distinguish the observed rates from the fixed-mix measure calculated by applying the base-period age mix to those rates.  
  Proposed fix: Sabit dağılım (fixed-mix), gözlenen oranların 2013–16 yaş dağılımına göre ağırlıklandırılmasıyla elde edilir.
- **F12** (major, segment 38): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F13** (major, segment 39): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F14** (critical, segment 50): In “madenciler belirler ve sıralamadan … sapabilir,” the second verb can take “madenciler” as its subject. The approximate two-hour limit applies to timestamps appearing out of block order, not to miners.  
  Proposed fix: Zaman damgalarını madenciler belirler. Bir bloğun zaman damgası, blok sırasına göre kendisinden önce gelen bir bloğun zaman damgasından yaklaşık iki saate kadar daha erken bir zamanı gösterebilir. Bu fark iki haftaya kıyasla küçüktür. Ölçü, blokların geliş hızını gösterir; ne kadar dolu olduklarını değil.
- **F15** (major, segment 52): “Bitcoin blokları yavaşladığında” does not identify the slowdown as a drop in block arrival pace.  
  Proposed fix: [Bitcoin bloklarının geliş hızı düştüğünde ücretler yükselir]
- **F16** (major, segment 53): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F17** (major, segment 54): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F18** (major, segment 68): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F19** (major, segment 69): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F20** (major, segment 80): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F21** (major, segment 81): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F22** (major, segment 89): “100.000.000” and “10.000” localize numeric literals inside protected inline code. The formula must be kept verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F23** (major, segment 94): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F24** (major, segment 95): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F25** (major, segment 96): “Sayı devri” does not identify a turnover rate calculated using coin counts.  
  Proposed fix: Boyut bandına göre coin sayısı bazında devir oranı
- **F26** (major, segment 97): The link label “sayı devri” does not identify the measure as a turnover rate based on coin counts.  
  Proposed fix: Bağlantı: Boyut bandına göre coin sayısı bazında devir oranı
- **F27** (critical, segment 101): “Bölünür ve yıllar üzerinden ortalaması alınır” says to average the resulting ratios across years. The formula in segment 103 puts the across-year average in the denominator.  
  Proposed fix: Yılda tüketilen coin sayısı, banttaki harcanmamış coin sayısının her yıl için hesaplanan günlük ortalamalarının yıllar genelindeki ortalamasına bölünür.
- **F28** (major, segment 108): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F29** (major, segment 109): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F30** (major, segment 114): “Madenciliğin ne kadar zor olduğunu sıfırlar” can mean setting mining difficulty to zero. Bitcoin recalculates the difficulty using the times recorded by miners.  
  Proposed fix: Bitcoin her 2.016 blokta, yani yaklaşık iki haftada bir, madencilik zorluğunu yeniden ayarlar. Bu ayar, madencilerin bloklarına yazdığı zaman bilgilerine dayanır. Bu kurala zorluk saati diyoruz.
- **F31** (critical, segment 120): “Madencilik sıfırlaması” implies a reset to zero, and “bunu kullandıklarına” shifts the finding from no sign of acting on the incentive to no sign of using the adjustment itself.  
  Proposed fix: [Bitcoin’in madencilik zorluğunu yeniden ayarlaması madenciler için cazip bir fırsat yaratır. Bu fırsattan yararlanmak için harekete geçtiklerine dair bir işaret yok]
- **F32** (major, segment 121): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F33** (major, segment 122): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F34** (critical, segment 133): “Madencilik sıfırlaması” implies a reset to zero, and “bunu kullandıklarına” shifts the finding from acting on the incentive to using the adjustment itself.  
  Proposed fix: [Bitcoin’in madencilik zorluğunu yeniden ayarlaması madenciler için cazip bir fırsat yaratır. Bu fırsattan yararlanmak için harekete geçtiklerine dair bir işaret yok]
- **F35** (major, segment 134): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F36** (major, segment 135): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F37** (major, segment 137): “Sıfırlama” suggests a reset to zero rather than a difficulty readjustment.  
  Proposed fix: Zorluk ayarından önceki son günde yavaşlama
- **F38** (major, segment 138): “Sıfırlama” in the link label suggests a reset to zero rather than a difficulty readjustment.  
  Proposed fix: Bağlantı: Zorluk ayarından önceki son günde yavaşlama
- **F39** (major, segment 142): “Eksi … düz bir çizgi” names the line itself rather than the value it gives for the day being assessed, and “şansa karşı bir kontrol” does not make clear that the mid-period comparison checks whether the pattern could be due to chance.  
  Proposed fix: Son 144 bloğun oluşması için geçen sürenin doğal logaritmasından, önceki beş güne uydurulan doğrunun son gün için verdiği değeri çıkarırız. Sonucun rastlantıdan kaynaklanıp kaynaklanmadığını sınamak için, dönem ortasındaki bir gün için aynı şekilde hesaplanan farkı da çıkarırız.
- **F40** (major, segment 146): “Yaptıysa birbirini götürür” can be read as a conjecture about what miners actually did, and leaves unclear what cancels out. The English gives a hypothetical limitation: opposite effects would cancel out.  
  Proposed fix: Ölçü ağın tamamını kapsar. Farklı madenciler birbirine zıt yönde davransaydı, bu davranışların etkileri birbirini götürürdü.
- **F41** (critical, segment 148): “Madencilik sıfırlaması” implies a reset to zero, and “bunu kullandıklarına” shifts the finding from acting on the incentive to using the adjustment itself.  
  Proposed fix: [Bitcoin’in madencilik zorluğunu yeniden ayarlaması madenciler için cazip bir fırsat yaratır. Bu fırsattan yararlanmak için harekete geçtiklerine dair bir işaret yok]
- **F42** (major, segment 149): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F43** (major, segment 150): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F44** (major, segment 151): “Sıfırlama” suggests a reset to zero rather than a difficulty readjustment.  
  Proposed fix: Zorluk ayarından önce son zaman damgasındaki kayma
- **F45** (major, segment 152): “Sıfırlama” in the link label suggests a reset to zero rather than a difficulty readjustment.  
  Proposed fix: Bağlantı: Zorluk ayarından önce son zaman damgasındaki kayma
- **F46** (critical, segment 162): “Madencilik sıfırlaması” implies a reset to zero, and “bunu kullandıklarına” shifts the finding from acting on the incentive to using the adjustment itself.  
  Proposed fix: [Bitcoin’in madencilik zorluğunu yeniden ayarlaması madenciler için cazip bir fırsat yaratır. Bu fırsattan yararlanmak için harekete geçtiklerine dair bir işaret yok]
- **F47** (major, segment 163): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F48** (major, segment 164): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F49** (major, segment 178): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F50** (major, segment 179): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F51** (major, segment 188): “1.000” replaces “1,000” inside protected inline code, where a period can be read as a decimal separator.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F52** (major, segment 190): “Şans eseri geçen coin” can read as a coin that moved by chance. The limitation concerns coins that meet the roundness criterion by chance.  
  Proposed fix: Bu ölçütü rastlantı sonucu karşılayan coinlerin sayısı, 10.000 sats adımındaki karşılık gelen sayıdan fazladır. Rastlantı payı için düzeltme yapılmaz.
- **F53** (major, segment 193): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F54** (major, segment 194): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F55** (major, segment 202): “10.000” replaces “10,000” inside protected inline code, where a period can be read as a decimal separator.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F56** (major, segment 207): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F57** (major, segment 208): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F58** (major, segment 209): “Şans düşüldükten sonra” does not specify what is subtracted. The measure subtracts the share attributable to chance, not chance in the abstract.  
  Proposed fix: Dolar cinsinden yuvarlak (rastlantı payı çıkarıldıktan sonra)
- **F59** (major, segment 210): “Şans düşüldükten sonra” does not identify the chance share as the quantity deducted.  
  Proposed fix: Bağlantı: Dolar cinsinden yuvarlak (rastlantı payı çıkarıldıktan sonra)
- **F60** (critical, segment 212): “Tutarı, şansın vereceğinin ötesinde, … yakın olan” attaches the comparison with chance to how close the amount is. The comparison is between the observed share of near-round coins and the share expected by chance.  
  Proposed fix: Tutarı dolar cinsinden yuvarlak bir değere yakın olan coinlerin payının, rastlantıyla beklenen payı aşan kısmı.
- **F61** (critical, segment 214): “Dolardan birinin yüzde 1’i içindeyse” can mean the value is within the first 1% of a target value, rather than no more than 1% above or below that target. The sentence about the 3–5% band also leaves its reference point implicit.  
  Proposed fix: Bir coin, günün kapanış fiyatıyla hesaplanan değeri 0,50 dolardan başlayan yuvarlak hedeflerden birinin en fazla yüzde 1 altında ya da üstündeyse yuvarlak sayılır. Hedefler, 1, 2, 2,5 veya 5 katsayılarının 10ⁿ ile çarpılmasıyla elde edilen dolar değerleridir. Rastlantı payını tahmin etmek için hedeflerden yüzde 3–5 uzakta kalan coinlerin payının yarısını çıkarırız. Değeri 0,50 doların altında kalan coinler toplamda yer alır, ancak hiçbir zaman yuvarlak sayılmaz.
- **F62** (major, segment 221): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F63** (major, segment 222): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F64** (major, segment 232): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F65** (major, segment 233): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F66** (major, segment 237): “Ana yuvarlak tutar sayılarımız bunları kullanır” obscures that simple transactions are the input to the main calculations on round amounts.  
  Proposed fix: Yuvarlak tutarlara ilişkin başlıca hesaplamalarımızda bu işlemleri kullanırız.
- **F67** (major, segment 244): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F68** (major, segment 245): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F69** (major, segment 256): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F70** (major, segment 257): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F71** (critical, segment 265): In “bunu sonradan belirtir ve bunu söyler,” the second “bunu” can refer to the threshold again. The disclosure is that the protocols explicitly say the threshold was reported after the fact.  
  Proposed fix: Bazı eski protokoller eşiği sonradan belirtir ve eşiğin testten sonra belirtildiğini açıkça bildirir.
- **F72** (critical, segment 267): “Madencilik sıfırlaması” implies a reset to zero, and “bunu kullandıklarına” shifts the finding from acting on the incentive to using the adjustment itself.  
  Proposed fix: [Bitcoin’in madencilik zorluğunu yeniden ayarlaması madenciler için cazip bir fırsat yaratır. Bu fırsattan yararlanmak için harekete geçtiklerine dair bir işaret yok]
- **F73** (major, segment 268): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F74** (major, segment 269): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F75** (critical, segment 275): “Çeyrek boyunca harcanan coinler” leaves the numerator as a group of coins without stating that its size is a count, not the total amount spent. That distinction separates this measure from the value-based rate.  
  Proposed fix: Üç aylık her çeyrek için: 4 × (çeyreğin başında mevcut olup çeyrek içinde harcanan coin sayısı) ÷ (çeyreğin başında mevcut olan toplam coin sayısı).
- **F76** (major, segment 282): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F77** (major, segment 283): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F78** (major, segment 296): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F79** (major, segment 297): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F80** (critical, segment 303): “Eşiği aştı” can mean that the range lay above the threshold. “Crossed the bar” means that the range straddled the threshold, leaving the result unresolved.  
  Proposed fix: Çözülemedi: Aralık çok genişti ya da eşiğin hem altına hem üstüne uzanıyordu. Bu nedenle verilerle bir sonuca varılamadı.
- **F81** (critical, segment 305): “Söyleyemedik” can mean the authors could not communicate a conclusion. “We could not tell” means they could not determine the answer from the evidence.  
  Proposed fix: “Çözülemedi”, etki olmadığı anlamına gelmez. Eldeki verilerle bir sonuca varamadığımız anlamına gelir.
- **F82** (major, segment 307): “Bitcoin blokları yavaşladığında” does not identify the slowdown as a drop in block arrival pace.  
  Proposed fix: [Bitcoin bloklarının geliş hızı düştüğünde ücretler yükselir]
- **F83** (major, segment 308): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F84** (major, segment 309): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F85** (critical, segment 316): “O yüzdelik dilimdeki ücret oranı” can be read as a rate taken from within a band of transactions. The statistic is each eligible block’s fee rate at the specified percentile, followed by the median across those blocks.  
  Proposed fix: Bir zorluk dönemi ve seçilen yüzdelik (10., 50. veya 90.) için, dönemde en az iki işlem içeren her bloğun o yüzdeliğe karşılık gelen ücret oranını alırız. Ardından bu oranların ortancasını hesaplarız. Ücret oranları, blok alanının bir birimi olan sanal bayt başına sats cinsindendir.
- **F86** (major, segment 322): “Bitcoin blokları yavaşladığında” does not identify the slowdown as a drop in block arrival pace.  
  Proposed fix: [Bitcoin bloklarının geliş hızı düştüğünde ücretler yükselir]
- **F87** (major, segment 323): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F88** (major, segment 324): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F89** (major, segment 326): “Değer devri” sounds like a transfer of value, not a turnover rate calculated by value rather than coin count.  
  Proposed fix: Boyut bandına göre değer bazında devir oranı
- **F90** (major, segment 327): The link label “değer devri” sounds like a value transfer rather than the name of a value-based turnover rate.  
  Proposed fix: Bağlantı: Boyut bandına göre değer bazında devir oranı
- **F91** (major, segment 335): “Çalışma bakiyesi” is an opaque calque that does not convey a balance an owner uses for ongoing transactions.  
  Proposed fix: Tek bir coin sahibinin işlemlerinde kullandığı bakiyeyi defalarca aktarması bu oranı yükseltir.
- **F92** (major, segment 338): “Bu tanımı alıntıla” asks readers to quote the definition rather than cite it.  
  Proposed fix: Bu tanıma atıf yap
- **F93** (major, segment 339): “Alıntıyı kopyala” suggests the button copies quoted text; it copies the citation.  
  Proposed fix: Atıf bilgisini kopyala
- **F94** (major, segment 341): “Karmalar (hash)” introduces a different term for the registry’s hash values instead of using the fixed Turkish glossary term “hash.”  
  Proposed fix: Hash değerlerini ve sürüm geçmişini içeren ölçü kayıtlarının tamamı <a href="/methods/measures/">ölçüler sayfamızda</a> yer alır.

## Could not verify

- Segments 214 and 216 do not explicitly bracket the coefficients in the English expression “1, 2, 2.5 or 5 × 10ⁿ.” The proposed wording for segment 214 assumes that the multiplier applies to all four coefficients.
