# Translation review: /tr/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `996fb26c0c4777e8ba785a959f8de3cd4bf97a7b7a867b1d1c782f53c2b7c94e`; 47321 tokens in, 18397 out; about $0.28.

## Verdict

Only after the fixes below. The translation reverses a question about fees, presents several findings about the amount of bitcoin as findings about spending frequency, and makes some statistical comparisons and validation limits harder to interpret. Several chart texts and the search description also need to identify their subject clearly when read on their own.

## Findings

- **F1** (major, segment 2): The standalone description opens with the unexplained “küçük coin'ler” and leaves the reader to supply what “yaşın ne kadarını açıkladığı” refers to.  
  Proposed fix: Son dönemde, az miktarda bitcoin içeren coin'ler (ayrı bitcoin parçaları), 2013–16'da aynı yaşta olan coin'lere göre daha sık harcandı. Toplamda daha az bitcoin harcandı; coin yaşının bu düşüşün ne kadarını açıkladığı netleşmedi.
- **F2** (major, segment 5): At the first explanatory use, “bir harcama her zaman bir ödeme değildir” says what a spend need not be but does not say what it records: a coin being moved. In Turkish, “harcama” ordinarily suggests expenditure.  
  Proposed fix: … çünkü bir coin'in (ayrı bir bitcoin parçasının) her harcanışı herkese açık bir kayıtta yer alır. Burada harcanmak, coin'in taşınması demektir; bu hareket her zaman bir ödeme değildir.
- **F3** (major, segment 9): The standalone finding leaves “küçük Bitcoin coin'leri” unexplained. A reader can take “küçük” to describe a type of coin rather than the amount of bitcoin in each piece.  
  Proposed fix: <b>Son dönemde, az miktarda bitcoin içeren coin'ler (ayrı bitcoin parçaları), toplamda daha az bitcoin harcanmasına rağmen 2013–16'da aynı yaşta olan coin'lerden daha sık harcanıyor; bunun nedeni netleşmedi.</b>
- **F4** (major, segment 12): “Küçük Bitcoin coin'leri” has the same standalone ambiguity as the finding sentence. “Harcandı” also moves the English recent-period present into a completed past.  
  Proposed fix: Son dönemde, az miktarda bitcoin içeren coin'ler (ayrı bitcoin parçaları), toplamda daha az bitcoin harcanmasına rağmen 2013–16'da aynı yaşta olan coin'lerden daha sık harcanıyor; bunun nedeni netleşmedi.
- **F5** (critical, segment 13): “Eskiden var olan bitcoin'in … bunun yaklaşık üçte ikisine” can make both ratios refer to the bitcoin that existed in 2016–17. The comparison is with the stock in existence in each period.  
  Proposed fix: 2016–17'de bir yılda harcanan bitcoin miktarı, o dönemde var olan bitcoin miktarının neredeyse tamamına denkti; son dönemde ise bir yılda harcanan miktar, o dönemde var olan bitcoin miktarının yaklaşık üçte ikisine denk geliyor.
- **F6** (major, segment 15): “Zayıf bir temele dayanıyor” can suggest a weak basis for the study, whereas the English immediately defines the small-coin result as thin because it barely cleared the check against chance. “Şansı dışarıda bırakmak için koyduğumuz denetim” obscures what was checked.  
  Proposed fix: Küçük coin'lere ilişkin bulgunun desteği zayıf: rastlantıyı dışlamak için belirlediğimiz kontrolden kıl payı geçti.
- **F7** (major, segment 21): “Herhangi bir sahibin” substitutes ownership for holding. The limitation is about people who hold bitcoin, not about establishing who legally owns it.  
  Proposed fix: Bu, elinde bitcoin tutan herhangi birinin ne yaptığı hakkında hiçbir şey söylemez.
- **F8** (major, segment 23): The standalone chart title “küçük coin'ler” does not name bitcoin or say in what sense the coins are small.  
  Proposed fix: Az miktarda bitcoin içeren iki yaşındaki coin'ler şimdi 2013–16'ya göre daha sık harcanıyor
- **F9** (major, segment 24): “Coin boyutuna göre” leaves the standalone chart subtitle open to a reading about physical size or type and does not identify bitcoin.  
  Proposed fix: İçerdikleri bitcoin miktarına göre coin'lerin 2013–16'ya kıyasla ne kadar daha sık harcandığı
- **F10** (critical, segment 25): “Aynı yaştaki 2013–16 coin'leri” can mean coins created in 2013–16, rather than coins that were the same age when observed in 2013–16. “Kaç kez daha fazla” can also be read as a multiple rather than a difference in annual counts.  
  Proposed fix: 2014'ten 2026'ya uzanan çizgi grafik, coin'leri içerdikleri bitcoin miktarına göre gruplandırıyor ve 2013–16'da aynı yaşta olan coin'lere kıyasla coin başına yılda kaç ek harcanma kaydedildiğini gösteriyor. 0,01 bitcoin'in altındaki grup 2018'den itibaren sıfırın üzerinde; 2023–25'te fark coin başına yılda yaklaşık +0,18. Daha fazla bitcoin içeren gruplar sıfıra yakın veya sıfırın altında kalıyor.
- **F11** (critical, segment 30): The duplicate alt text again uses “2013–16 coin'leri,” which can mean a creation cohort, and “kaç kez daha fazla,” which can suggest a multiple rather than an additional annual count.  
  Proposed fix: 2014'ten 2026'ya uzanan çizgi grafik, coin'leri içerdikleri bitcoin miktarına göre gruplandırıyor ve 2013–16'da aynı yaşta olan coin'lere kıyasla coin başına yılda kaç ek harcanma kaydedildiğini gösteriyor. 0,01 bitcoin'in altındaki grup 2018'den itibaren sıfırın üzerinde; 2023–25'te fark coin başına yılda yaklaşık +0,18. Daha fazla bitcoin içeren gruplar sıfıra yakın veya sıfırın altında kalıyor.
- **F12** (critical, segment 35): “Yarım yıl” changes an incomplete year into half a year, contradicting the December 11 cutoff. “Aynı yaştaki 2013–16 coin'leri” can also be read as coins created in those years.  
  Proposed fix: <b>Nasıl okunur:</b> Her çizgi, içerdiği bitcoin miktarına göre belirlenen bir coin grubunu gösterir. Sıfırın üzerinde, o gruptaki coin'ler 2013–16'da aynı yaşta olan coin'lerden daha sık harcanmıştır. Küçük coin'lere ait çizgi 2018'den itibaren her yıl sıfırın üzerindedir (2025'te coin başına yılda +0,21). İçi boş noktalar: 2026 verileri yalnızca 11 Aralık'a kadar olan dönemi kapsar.
- **F13** (critical, segment 42): “2013–16 coin'lerinin yaptığı” neither names the rate being subtracted nor makes clear that the comparator is coins observed at the same age during 2013–16.  
  Proposed fix: Her yıl için coin başına harcanma sayısı: gözlenen sayıdan, 2013–16'da aynı yaşta olan coin'lerin coin başına yıllık harcanma sayısı çıkarılmıştır.
- **F14** (major, segment 45): “Coin coin sayıldığında” and “düz bir yavaşlama” are conspicuous calques. They obscure the contrast between counting individual coins and what initially looks like an across-the-board slowdown.  
  Proposed fix: Coin'ler tek tek sayıldığında, mevcut coin'ler eskisinden daha seyrek harcandı: 2016–17'de her 100 coin için yılda yaklaşık 60 harcanma, 2023–25'te ise yaklaşık 47 harcanma kaydedildi. İlk bakışta bu, genel bir yavaşlama gibi görünüyor.
- **F15** (critical, segment 46): “Aynı yaştaki 2013–16 coin'leriyle” can turn the same-age historical comparison into a comparison with a cohort created in 2013–16.  
  Proposed fix: Buna karşın, 2023–25'te küçük coin'ler, 2013–16'da aynı yaşta olan coin'lere kıyasla daha seyrek değil, daha sık harcandı.
- **F16** (critical, segment 47): “Daha seyrek harcandı” makes the standalone title sound like the number of times coins were spent fell. The chart measures the amount of bitcoin spent per bitcoin already in existence, not the count of spends.  
  Proposed fix: Önceki yıllardan kalan her bitcoin başına bir yılda harcanan miktar, son dönemde 2016–17'dekinden daha düşüktü
- **F17** (major, segment 49): “Her 100 bitcoin içinden” makes the figures sound as if they track a fixed set of 100 BTC over a year. The chart expresses an annual rate per 100 BTC in existence. “Yalnızca coin'ler” does not tell a reader of the standalone alt text what the measure excludes.  
  Proposed fix: 2012'den 2026'ya düşüş gösteren çizgi grafik. Var olan her 100 bitcoin başına bir yılda harcanan miktar 2016–17'de 100'e yakındı, 2023–25'te ise yaklaşık 67 idi. Yaşı daha büyük coin'ler düşüşün bir kısmını açıklıyor. Ölçüm insanlara değil, coin'lere dayanıyor.
- **F18** (major, segment 54): The duplicate alt text likewise makes the annual rate sound like a fixed set of 100 BTC tracked through the year (“her 100 bitcoin içinden”) and leaves “Yalnızca coin'ler” unexplained.  
  Proposed fix: 2012'den 2026'ya düşüş gösteren çizgi grafik. Var olan her 100 bitcoin başına bir yılda harcanan miktar 2016–17'de 100'e yakındı, 2023–25'te ise yaklaşık 67 idi. Yaşı daha büyük coin'ler düşüşün bir kısmını açıklıyor. Ölçüm insanlara değil, coin'lere dayanıyor.
- **F19** (critical, segment 59): “Yalnızca yaşlanan coin'ler” sounds like a subset of coins undergoing aging. The counterfactual changes the stock's age distribution while keeping the 2013–16 spending rates for each age.  
  Proposed fix: Kesikli gri çizgi, her yaştaki coin'ler 2013–16'daki kadar sık harcansaydı, yalnızca yaş dağılımındaki değişimin ortaya çıkaracağı değeri gösterir. Bu varsayım altında, yaş dağılımındaki değişim tek başına düşüşün yaklaşık yarısını açıklardı; bu pay beşte ikiden düşüşün neredeyse tamamına kadar uzanabilir.
- **F20** (major, segment 69): “Geri döndürme biçimindeki (para üstü denir)” attaches the name “para üstü” to the method of returning the remainder rather than to the remainder itself.  
  Proposed fix: Cüzdanların bir işlemden kalan tutarı, yani para üstünü, geri verme biçimindeki değişiklikler buna bir örnektir.
- **F21** (critical, segment 70): “Bakmayı gerektirir” flattens the English conditional “would take” into an unqualified statement.  
  Proposed fix: Bu olasılıkları birbirinden ayırmak isteseydik, küçük coin'leri hangi tür işlemlerin harcadığına ve burada kullanılmamış daha sonraki bir döneme bakmamız gerekirdi.
- **F22** (critical, segment 72): “Bitcoin miktarına göre de yaparız” can mean the same count is broken down by size. The English repeats the measurement by amount of bitcoin instead of by number of coins.  
  Proposed fix: Aynı ölçümü coin sayısı yerine, harcanan coin'lerin içerdiği bitcoin miktarını esas alarak da yapıyoruz.
- **F23** (major, segment 75): “Söyleyemediklerimiz” can mean what the authors did not manage to say. The heading is about what the evidence does not allow them to say.  
  Proposed fix: Neleri söyleyemeyiz?
- **F24** (major, segment 78): At first use, “zincir” is not identified as Bitcoin's public record. The glossary requires a first-use gloss; here it matters because the sentence states what that record cannot reveal.  
  Proposed fix: <b>Bir coin'in yaşı, elde tutma süresi değildir.</b> Bir kişinin kendi cüzdanları arasında taşıdığı coin'in yaşı sıfırlanır. Bitcoin'in herkese açık işlem kaydı olan zincir, bir kişinin bitcoin'i ne kadar süre elinde tuttuğunu göstermez.
- **F25** (critical, segment 83): “Ücret koşulları coin'lerin ne zaman hareket ettiğini değiştiriyor mu?” asks whether fees cause a change in the timing of moves. The English asks whether fee conditions change when the coins move.  
  Proposed fix: Küçük coin'leri hangi tür işlemler eskisinden daha sık harcıyor ve bu coin'ler taşındığında ücret koşulları değişiyor mu?
- **F26** (major, segment 84): “Kayıyor mu?” asks about an ongoing shift. “Did spending shift” asks whether a shift occurred.  
  Proposed fix: Bir coin'in ilk yılı içinde, harcanma zamanı ilk haftalardan sonraki aylara kaydı mı?
- **F27** (critical, segment 85): “2027'nin ilk yarısında sınandığında” can specify when the test is run rather than which data it uses. The English identifies the unseen first-half data as the test set.  
  Proposed fix: 2027'nin ilk yarısına ait, henüz kimsenin görmediği verilerle sınandığında, yaşı daha büyük coin'ler yavaşlamanın en az yarısını açıklıyor mu?
- **F28** (major, segment 91): Added “artık” suggests people used to hold for longer but have stopped doing so. The English simply asks whether the result means people are not holding longer.  
  Proposed fix: Bu, insanların bitcoin'i daha uzun süre elinde tutmadığı anlamına mı geliyor?
- **F29** (critical, segment 92): “Yaşlanan coin'ler” blurs the distinction between a stock containing older coins and the passage of time for individual coins. “Daha az harcanması” can also suggest a smaller amount rather than lower spending at each age.  
  Proposed fix: Zaten var olan coin'ler açısından çalışma, yavaşlamanın ne kadarının daha yüksek yaşlardaki coin'lerin payından, ne kadarının da her yaştaki coin'lerin daha seyrek harcanmasından kaynaklandığını netleştiremedi.
- **F30** (major, segment 96): “Sahip” replaces the glossary term for “holder,” which is not necessarily the legal owner. This is part of the identification disclosure.  
  Proposed fix: Hiçbir adres, işlem veya elinde bitcoin tutan kişi tespit edilmez.
- **F31** (critical, segment 98): “Sonraki her revizyon … yayımlanır” presents the publication procedure without preserving the English hypothetical “any later revision would be published.”  
  Proposed fix: İleride bir revizyon yapılırsa, bu sürüm korunur ve revizyon tarihli yeni bir sürüm olarak yayımlanır.
- **F32** (major, segment 101): The bracketed title omits “In 2014–25” and resolves “spent more” to frequency alone. “Her coin boyutunun ne kadar hareket ettiğini” then makes a size category itself the object that moves.  
  Proposed fix: <b>Bağlam sağlar:</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25'te büyük bitcoin coin'leri daha çok harcandı, ancak son dönemde fark azaldı]. O çalışma, her boyut grubundaki coin'lerin ne ölçüde hareket ettiğini ölçer. Bu çalışma ise mevcut coin'lerin yaş dağılımını her yaştaki harcanma oranlarından ayrı ele alır ve küçük coin'lerin aynı yaştaki coin'lere göre daha sık harcandığını bulur.
- **F33** (major, segment 105): “En küçük coin boyutlarının hareket etme miktarı” makes size categories rather than coins move. The bracketed title again omits “In 2014–25” and narrows “spent more” to frequency.  
  Proposed fix: 2022'den sonra en az bitcoin içeren boyut gruplarındaki coin'lerin hareketindeki artış, küçük coin'lerin yaşlarına göre beklenenden daha sık harcanmasıyla aynı değişim mi? <span class="muted"><a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25'te büyük bitcoin coin'leri daha çok harcandı, ancak son dönemde fark azaldı] ile birlikte.</span>
- **F34** (critical, segment 118): “Harcanan değer × 4 ÷ o değer” can make the denominator the amount spent rather than the starting stock. “Diğer iki boyuttan büyük olanla fark” identifies the physically larger size class rather than the larger residual used by H3. “Planlanan ihracı” can be read as planned exports, and the first use of “sats” is unglossed.  
  Proposed fix: Use “4 × çeyrek başında var olan çıktılardan çeyrek boyunca harcanan değer ÷ çeyrek başında var olan bu çıktıların toplam değeri”; “diğer iki boyut grubunun artık değerlerinden yüksek olanla fark +0,22”; “ihraç takvimine göre o tarihe kadar üretilmiş olması gereken bitcoin miktarını aşar”; and “1.000 sats değerinde veya daha yüksek değerli çıktılar (bir sat, bir bitcoin'in yüz milyonda biridir).”
- **F35** (critical, segment 120): “Eşikler … eşiklere karşı belirlendi” obscures which numbers were exploratory estimates and which were thresholds. “Geçersiz kılındı” overstates “is superseded,” and “değer hızı” does not identify the spending measure.  
  Proposed fix: Use “değer bazında harcama hızı” for “value velocity.” Replace the first-run and threshold wording with “Grup başlangıcı yaklaşımıyla yapılan ilk çalıştırma, yerini çeyrek başında gerçekten var olan çıktıları esas alan verilerle hazırlanmış düzeltme kaydına bıraktı; ikisi de yayımlandı.” and “Protokolün de açıkladığı üzere, yaklaşık 0,7, 0,85 ve +0,18 olan keşif tahminleri görüldükten sonra bunlara karşılık gelen eşikler sırasıyla 0,5, 0,75 ve +0,05 olarak belirlendi.”
- **F36** (major, segment 124): “Bu son değer netleşmedi olarak okunurdu” makes it sound as if the numerical lower bound is unresolved. It is the H3 outcome that would be classified that way under four-quarter blocks.  
  Proposed fix: (a) koşulunun alt sınırı bir çeyreklik bloklarla 0,063, dondurulmuş iki çeyreklik bloklarla 0,052 ve dört çeyreklik bloklarla 0,042'dir; son durumda H3 sonucu “netleşmedi” olarak sınıflandırılırdı.
- **F37** (major, segment 125): “Yükseklik sırasında” fails to identify block-height order clearly; “2009 yükleyici hatası” can date the error rather than the spends it omitted; and “maddi bir şey” can limit the promised revision to financial changes. “Coinbase” is also unglossed at first use.  
  Proposed fix: Use “coinbase işaretine (çıktının blok ödülü işleminden gelip gelmediğine) göre”; “Çeyrek sınırları, blok yüksekliği sırasını her zaman izlemeyen blok başlığı zamanlarından belirlendi”; “2009 harcamalarının düşülmemesine yol açan yükleyici hatasını ortaya çıkardı”; and “bu karşılaştırma önemli bir değişikliğe yol açarsa yeni bir sürüm yayımlanır.” Keep <code>validation_ok</code> unchanged.
- **F38** (critical, segment 130): “Sıralar” turns classification into ranking, and “çürüttüğünde” raises the threshold for a status change from contradictory evidence to refutation.  
  Proposed fix: Use “sınıflandırma, sonuçları önceden belirlenmiş kurallara göre sınıflara ayırır” and “Durum ancak sonraki kanıtlar bir bulguyu yeniden elde ettiğinde, bulguya bir sınırlama getirdiğinde ya da bulguyla çeliştiğinde değişir; bu rapor hiçbir zaman yeniden yazılmaz.”
- **F39** (critical, segment 131): “Diğer iki boyut sınıfının büyük olanıyla” identifies the class containing larger outputs. The +0.22 comparison under the stated H3 rule is to the higher residual of the two other classes.  
  Proposed fix: Diğer iki boyut sınıfının artık değerlerinden yüksek olanla fark +0,22 idi (+0,14 ila +0,33).
- **F40** (critical, segment 133): “Eşik … karşılanmadı ve çürütülmedi” treats the threshold itself as something that could be refuted. The interval does not meet the lower-bound criterion, but it does not rule out a share of at least half. “Değer hızı” also leaves the measured rate unidentified.  
  Proposed fix: Yalnızca yaşlanma, değer bazında harcama hızının 2016–17'den 2023–25'e düşüşünün 0,54'ünü (0,39–0,96) öngörür. Alt sınırın en az 0,5 olması koşulu karşılanmadı, ancak payın en az 0,5 olması da dışlanmadı. 27 belirtimin 12'sinde tahmin yarıya eşit veya yarının üzerindeydi.
- **F41** (major, segment 134): “Değer hızı” can read as the rate at which value changes, rather than spending velocity measured by value.  
  Proposed fix: 2013–16 yaş dağılımında, 2023–25'te değer bazında harcama hızı 2016–17 düzeyinin 0,82'sidir (0,68–0,99); ne &quot;önemli bir düşüş olmadığı&quot; (en az 0,75) ne de &quot;önemli bir düşüş olduğu&quot; ortaya konmuştur.
- **F42** (major, segment 148): “Çıkarım” names inference, a different claim type defined on this page. This section is about extracting data.  
  Proposed fix: Veri kaynağı ve verilerin çıkarılması
- **F43** (major, segment 150): “Çıkarım” mislabels extraction as inference. “1.000 bloklu kutu” also leaves the unit of grouping unclear in the description of the quarter-boundary correction.  
  Proposed fix: <b>Verilerin çıkarılması:</b> Her işlem bir kez taranır. Her çıktı; oluşturulduğu 1.000 blokluk grup, içerdiği bitcoin miktarı ve harcandığı çeyreğe göre kaydedilir. Blok grupları her takvim çeyreğinin başladığı noktada bölünür. Her çeyreğin başlangıç stoku ve çeyrek içindeki harcamalar bu kayıtlardan hesaplanır.
- **F44** (major, segment 154): “Test pakette yeniden kurulabilir” is less clear than rebuilding it from the package, and “çıkarım” once again substitutes inference for the extraction step that can be rerun.  
  Proposed fix: Dolayısıyla test paket kullanılarak yeniden oluşturulabilir ve verileri çıkarma işlemi bir tam düğümde yeniden çalıştırılabilir. Ancak bu işlemin ürettiği blok grubu düzeyindeki tablolar pakette yoktur.
- **F45** (major, segment 155): “Çıkarımdaki bilinen eksikler” mislocates the disclosed gaps in inference rather than data extraction.  
  Proposed fix: <b>Veri çıkarma işlemindeki bilinen eksikler</b> yukarıdaki “Doğrulama sınırları” bölümünde listelenmiştir; düğüm düzeyindeki mutabakat henüz yapılmamıştır.
- **F46** (major, segment 159): “Tam çeyrek başlangıçları” can suggest full rather than partial quarters. The column is about using exact quarter boundaries to identify the starting stock.  
  Proposed fix: Çeyrek başında gerçekten var olan çıktılar (bu sürüm)
- **F47** (major, segment 160): “Kutu başlangıcı vekili” does not communicate how the first run approximated an output's creation date.  
  Proposed fix: İlk çalıştırma (çıktının oluşturulma zamanı için blok grubu başlangıcı esas alındı)
- **F48** (critical, segment 161): “Değer hızı” obscures the measured rate, “alt %95 sınırı” does not clearly name the lower endpoint of the 95% interval, and “nokta” does not identify a point estimate.  
  Proposed fix: H1: Değer bazında harcama hızının 2016–17 → 2023–25 düşüşünde yalnızca yaşlanmanın öngördüğü pay. %95 aralığının alt sınırı ≥ 0,5 ise desteklenir; üst sınırı &lt; 0,5 ise desteklenmez; diğer durumlarda sonuç netleşmez. 27 belirtimin en az 18'inde nokta tahmini ≥ 0,5 ise sonuç sağlamdır.
- **F49** (major, segment 164): “Sabit dağılımlı değer hızı” does not identify spending as the measure or age as the distribution held fixed.  
  Proposed fix: H2: Sabit yaş dağılımında değer bazında harcama hızı, 2023–25 ÷ 2016–17.
- **F50** (major, segment 165): “Yalnızca noktalar” is not an intelligible distinction between point estimates and interval-based results.  
  Proposed fix: 0,82 (0,68–0,99); 27/27 (yalnızca nokta tahminleri); <b>netleşmedi</b>
- **F51** (major, segment 172): “Değer hızı” leaves the table's measure unclear, and “tam çeyrek başlangıçları” can be read as excluding partial quarters rather than identifying exact boundaries.  
  Proposed fix: Dönemlere göre değer bazında harcama hızı (kesin çeyrek sınırlarıyla)
- **F52** (major, segment 182): “2.2'de eklenen kaynakçayla” says a bibliography was added; the source refers to the addition of earlier research, presented here as a discussion rather than a bibliography.  
  Proposed fix: 2.2'de eklenen önceki araştırmalar bölümüyle
- **F53** (critical, segment 184): “Çeyrek başlangıcına denk gelen kutu” can mean a bin aligned with the boundary, rather than a bin that contains blocks on both sides of it. “Etiketli bir değişken” means a labeled variable, not an analysis variant.  
  Proposed fix: Çeyrek sınırının hem öncesine hem sonrasına uzanan blok grubunu dışarıda bırakan bir ön kontrol H1'i 0,52'ye taşıdı. […] 2009 harcamalarını da düşen ve ayrıca etiketlenen uygulamada önemli bir fark görülmedi (H1 0,54, H2 0,81).
- **F54** (critical, segment 185): “Maruziyetinin harcamalarından üç gün önce bittiğini” can mean the exposure ended before the spending took place. The caveat is that the time used to scale the rate ended three days before the spending tally ended. “Planlanan ihraç” and “red-team” also leave the issuance and review terms unclear.  
  Proposed fix: Use “son çeyreğin oranını hesaplamak için kullanılan sürenin, harcamaların sayıldığı dönemin bitiminden üç gün önce sona erdiğini”; “ihraç takvimine göre o tarihe kadar üretilmiş olması gereken bitcoin miktarını aştığını”; and “ayrı bir kırmızı takım (red team) kontrolü.”
- **F55** (major, segment 187): “Hızlı harcamalarıyla birlikte” sounds like spending the coins themselves did. “Yaşlı coin'lerden kaynaklandığı daha net gösterdi” is also grammatically unclear about what the erroneous run made apparent.  
  Proposed fix: Üç aylık bir dönemin başlamasından hemen sonra oluşturulan bazı coin'ler, dönemin başında zaten varmış gibi sayıldı; bu coin'lerin kısa süre içinde harcanması da hesaba katıldı. Bu, yavaşlamanın daha büyük olduğu ve daha belirgin biçimde yaşı büyük coin'lerden kaynaklandığı izlenimini verdi: yaklaşık dörtte üçü.
- **F56** (critical, segment 192): “Uygun çeyrek başlangıcı çıktıları” can mean outputs created at the quarter boundary, not eligible outputs already in existence then. “Hız” on its own also leaves the claimed literature contribution underspecified.  
  Proposed fix: Okuduğumuz çalışmaların hiçbiri, çeyrek başında var olan ve ölçüme dahil edilme koşullarını karşılayan çıktıların harcama hızındaki uzun vadeli düşüşe referansa dayalı yaş standardizasyonu uygulamıyor; yöntem <a href="https://doi.org/10.1080/01621459.1955.10501299">Kitagawa'nındır (1955)</a>.
- **F57** (critical, segment 197): “Bu coin'lerin onda biri değerinde” and “onların %40'ı değerinde” allow a reading based on the number of coins rather than the bitcoin they contain, precisely the distinction the example is explaining.  
  Proposed fix: Örneğin, bu coin'lerin içerdiği bitcoin miktarının onda biri çeyrek içinde harcanırsa, yıllık oran 0,4 olur. Bu hız yıl boyunca sürseydi, coin'lerin içerdiği bitcoin miktarının %40'ı bir yılda harcanırdı.
- **F58** (major, segment 198): The heading “Küçük coin'ler” neither names bitcoin nor explains what makes the coins small.  
  Proposed fix: Az miktarda bitcoin içeren coin'ler eskisinden daha sık harcanıyor
- **F59** (critical, segment 199): “Aynı yaştaki 2013–16 coin'leriyle” can be read as a comparison with coins created in 2013–16 rather than coins observed at the same age during those years.  
  Proposed fix: 2013–16'da aynı yaşta olan coin'lerle karşılaştırıldığında, küçük coin'ler şimdi daha seyrek değil, daha sık harcanıyor.
- **F60** (critical, segment 200): “2013–16 coin'lerinden” can turn the historical comparison into a creation cohort. “0,01 ila 1 BTC'nin altındaki” does not state clearly that 0.01 BTC is an inclusive lower bound and 1 BTC an exclusive upper bound.  
  Proposed fix: Use “2023–25'te, 0,01 BTC'nin altındaki coin'ler 2013–16'da aynı yaşta olan coin'lerden daha sık harcandı” and “Değeri en az 0,01 BTC olan ancak 1 BTC'nin altında kalan coin'ler.”
- **F61** (critical, segment 201): “Diğer ikisinin büyük olanı” can mean the size class with the largest outputs rather than the class with the higher residual. “Dört çeyreklik çalıştırmalar” makes the sensitivity check sound like separate four-quarter runs, rather than resampling blocks of four consecutive quarters.  
  Proposed fix: Use “küçük coin'lerin artık değeri, diğer iki grubun artık değerlerinden yüksek olanın yılda +0,22 üzerindeydi; aralık +0,14 ila +0,33” and “Aralığı art arda iki çeyrekten oluşan bloklar yerine dört çeyrekten oluşan bloklarla hesaplasaydık, alt sınır 0,042 olurdu ve sonuç netleşmezdi.”
- **F62** (major, segment 202): The heading uses “coin'ler” without making explicit that it means pieces of bitcoin; “coin'ler yaşlandı” can also suggest that the same set of coins was followed rather than that the stock got older.  
  Proposed fix: Daha az bitcoin hareket ediyor ve bitcoin coin'lerinin yaş dağılımı daha yüksek yaşlara kaydı
- **F63** (critical, segment 203): “Bu coin'lerin toplamı kadar değerdeydi” leaves count versus bitcoin amount unclear and drops “about as much,” making the prose an exact equality despite the stated 0.99 ratio.  
  Proposed fix: Bitcoin miktarıyla ölçüldüğünde, 2016–17'de önceden var olan coin'lerden her yıl harcanan bitcoin miktarı, bu coin'lerin içerdiği toplam bitcoin miktarına yaklaşık eşitti (0,99 kat). 2023–25'te bu oran yaklaşık üçte ikiydi (0,63 kat).
- **F64** (critical, segment 206): “Coin'lerdeki toplam bitcoin payı” can put “toplam” on the bitcoin in the old-coin group. The 21% and 39% are shares of all bitcoin.  
  Proposed fix: 2012'den 2026'ya katmanlı bant grafiği. Toplam bitcoin miktarının dört yıl veya daha uzun süredir harcanmamış coin'lerde bulunan payı 2016'da %21'den 2025'te %39'a yükseldi. Grafik insanları değil, coin'leri gösteriyor.
- **F65** (critical, segment 214): The duplicate alt text has the same ambiguous denominator in “coin'lerdeki toplam bitcoin payı.”  
  Proposed fix: 2012'den 2026'ya katmanlı bant grafiği. Toplam bitcoin miktarının dört yıl veya daha uzun süredir harcanmamış coin'lerde bulunan payı 2016'da %21'den 2025'te %39'a yükseldi. Grafik insanları değil, coin'leri gösteriyor.
- **F66** (major, segment 222): “En üstteki katmanlar, yani en yaşlı coin'ler, zamanla büyür” says or implies that the coins themselves get bigger. The layers represent rising shares.  
  Proposed fix: En üstteki katmanların, yani yaşı en büyük coin'lerde bulunan bitcoin'in toplam miktar içindeki payı zamanla artıyor.
- **F67** (major, segment 234): “Bunun ne kadarının yalnızca yaşlı coin'ler olduğunu” equates a portion of the fall with a set of coins rather than asking how much the age distribution explains. “Daha az harcanıp” can also lose the frequency comparison established in the preceding sentence.  
  Proposed fix: Use “Düşüşün ne kadarının yalnızca coin'lerin yaş dağılımındaki değişimle açıklanabileceğini görmek için iki karşılaştırma yaptık” and “Bu, aynı yaştaki coin'lerin eskisine göre daha seyrek harcanıp harcanmadığını gösterir.”
- **F68** (major, segment 235): “Bunun ne kadarı yalnızca yaşlı coin'ler?” leaves the standalone heading's subject unstated and reads as an identity rather than a question about explanation.  
  Proposed fix: Bitcoin harcamasındaki yavaşlamanın ne kadarı coin'lerin daha uzun süredir harcanmamış olmasıyla açıklanabilir? Netleşmedi
- **F69** (major, segment 239): The standalone chart title “coin'lerin yaşlanması” and “harcamadaki düşüş” do not tell the Turkish reader that the chart is about the amount of bitcoin moved, not outlays or purchases.  
  Proposed fix: Daha uzun süredir harcanmamış coin'lerin payındaki artış, harcanan bitcoin miktarındaki düşüşün %37 ile %60'ını açıklayabilir
- **F70** (major, segment 240): “Coin yaşlanmasının açıklayabileceği düşüş payı, 27 gruplamada” does not identify what fell and sounds as if “coin yaşlanması” were an unexplained technical label.  
  Proposed fix: 27 gruplamada, coin'lerin yaş dağılımındaki değişimin harcanan bitcoin miktarındaki düşüşün ne kadarını açıklayabileceği
- **F71** (major, segment 241): “Yaşa göre sıralama” suggests ranking rather than grouping into age bands. “Coin'lerin daha uzun süre bekleyerek açıklayabileceği” makes waiting something the coins do.  
  Proposed fix: Nokta grafiğinde, bitcoin coin'lerini yaşa göre gruplandırmanın 27 yolunun her biri için bir nokta var. Her nokta %37 ile %60 arasına düşüyor: bu, daha uzun süredir harcanmamış coin'lerin payındaki artışın, harcanan bitcoin miktarındaki düşüşün ne kadarını açıklayabileceğine ilişkin tahmindir.
- **F72** (major, segment 247): The duplicate alt text likewise substitutes ranking for age grouping and casts coins as agents that wait and thereby explain the result.  
  Proposed fix: Nokta grafiğinde, bitcoin coin'lerini yaşa göre gruplandırmanın 27 yolunun her biri için bir nokta var. Her nokta %37 ile %60 arasına düşüyor: bu, daha uzun süredir harcanmamış coin'lerin payındaki artışın, harcanan bitcoin miktarındaki düşüşün ne kadarını açıklayabileceğine ilişkin tahmindir.
- **F73** (critical, segment 253): “Neredeyse hiç farklılaşmayan üç asgari coin boyutu” says the three cutoffs hardly differ. In context, it is their effect on the estimates that is small.  
  Proposed fix: Her nokta bir çalıştırmayı gösterir: üç farklı referans dönemi ve sonuçları çok az değiştiren üç farklı asgari coin boyutu kullanılmıştır.
- **F74** (major, segment 258): “Çalıştırılan değişkenler” means variables run, not variants of the analysis run.  
  Proposed fix: Çalıştırılan analiz varyantları
- **F75** (critical, segment 266): “Daha sık harcanıyor” says old coins are spent more frequently by count. The finding introduced here concerns the share of the bitcoin in those coins that was spent.  
  Proposed fix: Yaşı daha büyük coin'lerdeki bitcoin'in eskisine göre daha büyük bir payı harcanıyor
- **F76** (critical, segment 267): “Yaşlı coin'ler eskisinden daha sık harcanıyor” describes a frequency finding; the immediately following 2% and 22% refer to shares of bitcoin value, not counts of spends.  
  Proposed fix: Testlerin parçası olmayan, yalnızca betimleyici bir örüntü daha var: Yaşı daha büyük coin'lerin içerdiği bitcoin'in eskisine göre daha büyük bir payı harcanıyor.
- **F77** (critical, segment 268): “Daha sık … daha seyrek” makes both comparisons about event frequency. The chart compares shares of bitcoin value spent per year.  
  Proposed fix: Yıllardır harcanmamış bitcoin'in yılda harcanan payı eskisinden daha yüksek, ancak yeni bitcoin'inkinden daha düşük
- **F78** (major, segment 269): “Beklemiş coin'ler” leaves the standalone subtitle unclear about whether four to eight years measures an owner's holding time or time without an on-chain spend.  
  Proposed fix: Dört ila sekiz yıldır harcanmamış coin'lerdeki bitcoin miktarının bir yılda harcanan payı
- **F79** (critical, segment 286): “Hiçbir coin” turns “almost no coin” into an absolute zero. “Daha seyrek harcanmış” also misidentifies the vertical axis as spend frequency rather than the spent share of value.  
  Proposed fix: Soldan sağa coin'lerin yaşı artar; çizginin daha aşağıda olması, bir yılda harcanan bitcoin payının daha düşük olduğunu gösterir. […] 2013–16'da henüz sekiz yaşına ulaşmış coin neredeyse yoktu.
- **F80** (critical, segment 299): “Aynı yaştaki 2013–16 coin'leri” can imply coins created in 2013–16. The bold chart title also repeats the standalone “küçük coin'ler” without identifying bitcoin.  
  Proposed fix: <b>Az miktarda bitcoin içeren iki yaşındaki coin'ler şimdi 2013–16'ya göre daha sık harcanıyor.</b> Her çizgi, içerdiği bitcoin miktarına göre belirlenen bir coin grubunu gösterir. Sıfırın üzerinde, o gruptaki coin'ler 2013–16'da aynı yaşta olan coin'lerden daha sık; sıfırın altında ise daha seyrek harcanmıştır.
- **F81** (critical, segment 300): The repeated chart title “daha seyrek harcandı” again describes frequency rather than the chart's annual rate by amount of bitcoin.  
  Proposed fix: <b>Önceki yıllardan kalan her bitcoin başına bir yılda harcanan miktar, son dönemde 2016–17'dekinden daha düşüktü.</b>
- **F82** (critical, segment 304): “Bakmayı gerektirir” turns “would take” into an unqualified statement.  
  Proposed fix: Bu olasılıkları birbirinden ayırmak isteseydik, küçük coin'leri hangi tür işlemlerin harcadığına ve ücret koşullarına, ayrıca burada kullanılmamış daha sonraki bir döneme bakmamız gerekirdi.
- **F83** (major, segment 306): “Çoğunlukla” can assert that a majority of interpretations take this form; the English says only “often.”  
  Proposed fix: Daha az bitcoin hareket ettiğinde, bu durum sık sık insanların daha fazla bitcoin biriktirdiği veya elinde tuttuğu şeklinde yorumlanır.
- **F84** (major, segment 307): “Belirli bir sahibi” substitutes ownership for holding. The investment disclosure “bitcoin'e bir yatırım olarak bakışı da ifade etmez” also leaves whose view is excluded unclear.  
  Proposed fix: Bu sonuç, elinde bitcoin tutan herhangi bir kişinin ne yaptığı hakkında hiçbir şey söylemez ve bitcoin'in yatırım olarak nasıl değerlendirilmesi gerektiğine ilişkin bir görüş içermez.
- **F85** (major, segment 310): “Coin'lerinin üzerinde oturduğunu” is a literal, misleading rendering of holding without moving. “Netleşmemiş bir yarı” obscures the distinction between an estimate near half and an unresolved outcome.  
  Proposed fix: Daha az bitcoin hareket etmesinin, elinde bitcoin tutan kişilerin kendi coin'lerini hareket ettirmediğini gösterip göstermediğini sorarak başladık. İlk çalıştırma, yavaşlamanın büyük bölümünü yaşı daha büyük coin'lerle açıkladı. Her dönemin başında hangi coin'lerin gerçekten var olduğunu tam olarak sayınca tahmini pay yaklaşık yarıya indi ve sonuç netleşmedi. Küçük coin'lere ilişkin sonuç düzeltmeden sonra da değişmedi.
- **F86** (critical, segment 335): “Zaman damgası sırayı göstermez” says the timestamp does not show the order at all, rather than that it does not prove the order. “Bildirimi” can also be mistaken for a notice instead of the manifest file.  
  Proposed fix: <b>Protokol:</b> P016c ve manifest dosyası <a href="/research/small-bitcoin-coins-are-spent-more-often/materials/#protocol">protokol klasöründe</a>. Protokol çalıştırmadan önce iç kayıtlarımızdaki bir commit ile donduruldu; dışarıdan biri bu tarihi doğrulayamaz. Bitcoin zaman damgası çalıştırmadan sonra, 13 Aralık 2026'da oluşturuldu; dolayısıyla bu damga protokolün çalıştırmadan önce dondurulduğunu kanıtlamaz. Eşikler, keşif tahminleri görüldükten sonra belirlendi.
- **F87** (major, segment 339): “Adet ve değer” lists the two quantities but drops “against,” which describes a comparison performed during exploration.  
  Proposed fix: Keşif (%1'lik örneklem, ardından blokzincirin tamamı; adet bazındaki ölçümün değer bazındaki ölçümle karşılaştırılması; elde kalma)
- **F88** (major, segment 341): “Önceki araştırma kontrolleri” can mean earlier checks performed on this study. The source refers to checks of prior research.  
  Proposed fix: Önceki çalışmaların incelenmesi: başlangıçta A aşaması, sonuç elde edildiğinde B aşaması ve çalışmanın katkısına ilişkin son kontrol
- **F89** (major, segment 345): “Protokolün bildirimi” can be read as a public announcement. The timestamp applies specifically to the protocol's manifest.  
  Proposed fix: Protokolün manifest dosyasına çalıştırmadan sonra eklenen Bitcoin zaman damgası
- **F90** (major, segment 351): “Red-team kontrolü” leaves an unexplained English label in the review disclosure and departs from the fixed Turkish glossary.  
  Proposed fix: … harici bir yapay zekâ incelemesi (OpenAI) ve ayrı bir kırmızı takım (red team) kontrolü (çalışmaya dahil olmayan bir Claude ajanı)
- **F91** (critical, segment 354): “Maddi bir şeyi değiştirirse” can restrict the promise of a new version to financial or tangible changes. The English applies to anything material to the study.  
  Proposed fix: Henüz yapılmadı. Bu karşılaştırma önemli bir değişikliğe yol açarsa yeni bir sürüm yayımlanır.
- **F92** (major, segment 360): “Değer harcama hızı” does not clearly name a spending velocity calculated by amount of bitcoin.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">Mevcut stokun bitcoin miktarı bazında harcama hızı</a> <span class="muted">(sürüm 1)</span>
- **F93** (major, segment 361): “Adet harcama hızı” does not say what is counted, obscuring the contrast with the value-based measure.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">Mevcut stokun coin sayısı bazında harcama hızı</a> <span class="muted">(sürüm 1)</span>

## Could not verify

- The rendered charts were not provided, so the placement and readability of the translated labels and their correspondence to the plotted series could not be checked.
- The destinations of links outside the supplied page were not provided, so exact matches to their Turkish headings could not be verified.
- The chart cited in segment 234 as “Older coins explain part of the slowdown” is not shown under that exact title in the supplied segments. The intended target and its published Turkish title could not be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The most consequential issues are unclear denominators, ambiguity about which groups or periods are being compared, and wording that obscures how the study tested the small-coin result.

- **F94** (major, segment 2): In this standalone description, “eski coin'ler” can mean coins from an earlier date rather than pieces of bitcoin that had gone longer without being spent. “Yaşıtlarından” also risks suggesting coins created at the same time, rather than coins compared at the same age.  
  Proposed fix: Zaten var olan bitcoin'in daha küçük bir kısmının harcanmasını, daha uzun süre harcanmadan kalan bitcoin parçaları (coin'ler) mı açıklıyor? Bu henüz netleşmedi: düşük tutarlı coin'ler 2023–25'te, 2013–16'da aynı yaşta olan coin'lere göre daha sık harcandı.
- **F95** (major, segment 6): “Bitcoin'den yapılan harcama” reads as expenditure, while “eskiden aynı yaştaki coin'lerin harcandığından” obscures that the comparison is with the spending frequency previously observed at the same age.  
  Proposed fix: Bu yüzden verileri inceledik. Zaten var olan bitcoin'in harcanma hızı düştü, ancak bitcoin harcanmaya devam etti. Düşük tutarlı coin'ler de geçmişte aynı yaştaki coin'lere göre daha sık harcandı.
- **F96** (major, segment 9): The standalone finding leads with “küçük coin'ler,” which can mean small cryptocurrencies rather than separate pieces containing small amounts of bitcoin.  
  Proposed fix: <b>2023–25'te düşük tutarlı bitcoin parçaları (coin'ler), 2013–16'da aynı yaşta olan coin'lere göre daha sık harcandı. Buna karşılık zaten var olan bitcoin'in daha küçük bir kısmı harcandı; bu azalmanın nedeni netleşmedi.</b>
- **F97** (major, segment 12): The standalone finding leads with “küçük coin'ler,” which can mean small cryptocurrencies rather than separate pieces containing small amounts of bitcoin.  
  Proposed fix: 2023–25'te düşük tutarlı bitcoin parçaları (coin'ler), 2013–16'da aynı yaşta olan coin'lere göre daha sık harcandı. Buna karşılık zaten var olan bitcoin'in daha küçük bir kısmı harcandı; bu azalmanın nedeni netleşmedi.
- **F98** (critical, segment 13): “Her yıl var olan bitcoin'den … her 100 için” can attach “her yıl” to the existing stock and leaves the denominator implicit. The figures are annual amounts spent per 100 bitcoin already in existence, not counts of coins or spending events.  
  Proposed fix: 2016–17'de zaten var olan her 100 bitcoin'e karşılık yılda neredeyse 100 bitcoin harcandı; 2023–25'te ise bu miktar yaklaşık 63 bitcoin'di. Bu hesapta bitcoin'in bir kısmı birden fazla kez harcandı.
- **F99** (major, segment 15): “Zayıf bir temele dayanıyor” suggests a flaw in the basis of the study. The English says the evidence for this result is thin because it barely cleared the threshold and a different interval calculation leaves the result unresolved.  
  Proposed fix: Düşük tutarlı coin'lere ilişkin sonuç sınırlı destek görüyor: belirlediğimiz eşiği kıl payı geçti ve aralık başka bir yöntemle hesaplandığında sonuç netleşmiyor.
- **F100** (major, segment 23): “Bir zamanlar aynı yaşta olan coin'lerden” describes coins that used to be the same age, but does not clearly place their spending frequency in the past. The title also leaves “küçük” open to a reading other than low bitcoin amount.  
  Proposed fix: Düşük tutarlı bitcoin coin'lerinin harcanma sıklığı, aynı yaştaki coin'lerin geçmişteki harcanma sıklığından daha yüksekti
- **F101** (major, segment 24): “Bir coin boyutunu gösterir” can suggest that the line shows a size measurement. Each line represents a group defined by how much bitcoin its coins contain.  
  Proposed fix: Her çizgi, içerdiği bitcoin miktarına göre belirlenen bir coin grubunu gösterir
- **F102** (critical, segment 25): “Kaç kez daha fazla” can be read as a multiplier, and “coin'ler … sıfırın üzerindedir” does not identify what is above zero. The chart shows an additive difference in annual spending events per coin, compared with the same age in 2013–16.  
  Proposed fix: Çizgi grafik, 2014'ten 2026'ya kadar, bitcoin miktarına göre ayrılan coin gruplarında coin başına yıllık harcanma sayısının 2013–16'da aynı yaştaki coin'lerde ölçülen sayıdan ne kadar farklı olduğunu gösterir. 0,01 bitcoin'in altındaki coin'lerde bu fark 2018'den itibaren sıfırın üzerindedir; 2023–25'te coin başına yılda yaklaşık +0,18'dir. Daha büyük tutarlı coin'lerde fark 2017'de zirveye ulaşır ve 2022'den itibaren sıfıra yakın ya da sıfırın altındadır.
- **F103** (critical, segment 30): “Kaç kez daha fazla” can be read as a multiplier, and “coin'ler … sıfırın üzerindedir” does not identify what is above zero. The chart shows an additive difference in annual spending events per coin, compared with the same age in 2013–16.  
  Proposed fix: Çizgi grafik, 2014'ten 2026'ya kadar, bitcoin miktarına göre ayrılan coin gruplarında coin başına yıllık harcanma sayısının 2013–16'da aynı yaştaki coin'lerde ölçülen sayıdan ne kadar farklı olduğunu gösterir. 0,01 bitcoin'in altındaki coin'lerde bu fark 2018'den itibaren sıfırın üzerindedir; 2023–25'te coin başına yılda yaklaşık +0,18'dir. Daha büyük tutarlı coin'lerde fark 2017'de zirveye ulaşır ve 2022'den itibaren sıfıra yakın ya da sıfırın altındadır.
- **F104** (major, segment 46): “Aynı yaştaki 2013–16 coin'leri” can mean coins created in 2013–16. The period identifies when the comparison coins' spending was measured at the same age, not when those coins were created.  
  Proposed fix: Yine de düşük tutarlı coin'ler 2023–25'te, 2013–16'da aynı yaşta olan coin'lere göre daha seyrek değil, daha sık harcandı.
- **F105** (critical, segment 49): “Her 100 için” leaves the unit implicit, and “bir kısmını açıklayabilir” does not say which quantity older coins may partly explain. The denominator is existing bitcoin, and the hypothesis concerns the decline.  
  Proposed fix: Çizgi grafik, 2012'den 2026'ya zaten var olan bitcoin'den yılda harcanan miktarın düştüğünü gösterir. Var olan her 100 bitcoin'e karşılık 2016–17'de yılda yaklaşık 99, 2023–25'te ise yaklaşık 63 bitcoin harcandı; bitcoin'in bir kısmı birden fazla kez harcandı. Bitcoin parçalarının (coin'lerin) daha uzun süre harcanmadan kalması bu düşüşün bir bölümünü açıklayabilir.
- **F106** (critical, segment 54): “Her 100 için” leaves the unit implicit, and “bir kısmını açıklayabilir” does not say which quantity older coins may partly explain. The denominator is existing bitcoin, and the hypothesis concerns the decline.  
  Proposed fix: Çizgi grafik, 2012'den 2026'ya zaten var olan bitcoin'den yılda harcanan miktarın düştüğünü gösterir. Var olan her 100 bitcoin'e karşılık 2016–17'de yılda yaklaşık 99, 2023–25'te ise yaklaşık 63 bitcoin harcandı; bitcoin'in bir kısmı birden fazla kez harcandı. Bitcoin parçalarının (coin'lerin) daha uzun süre harcanmadan kalması bu düşüşün bir bölümünü açıklayabilir.
- **F107** (major, segment 124): “Aynı tohumlu döngü” can mean a separate loop with the same seed. “Pencereyi … çeker” also obscures that the code resamples data for that window rather than selecting the window itself.  
  Proposed fix: Ana kod, rastgele sayı üreticisi için bir başlangıç değeri belirlenmiş aynı döngüde 2020–22 dönemi için de yeniden örnekleme yapar (harici incelemenin 3 numaralı bulgusu); yalnızca belirtilen üç dönem için yeniden örnekleme yapan bir kontrol, v1 aralıklarını 0,01'den az değiştirdi.
- **F108** (major, segment 124): “Veriler her çıktıdır” does not convey that the underlying dataset includes every transaction output, even though the intervals show sensitivity to which quarters are drawn.  
  Proposed fix: Bu aralıklar, sonucun hangi çeyreklerin seçildiğine ne kadar bağlı olduğunu gösterir; veri kümesi ise bütün çıktıları kapsar.
- **F109** (critical, segment 132): “Çıktılar değerinin” does not clearly identify whose value is being divided. The percentages refer to the total value of the existing stock, not to the value of the older outputs themselves.  
  Proposed fix: En az dört yıllık çıktılar, var olan stokun toplam değerinin 2016'da %21'ini, 2025'te %39'unu barındırıyordu (2009'da harcanan coin'ler çıkarıldığında %19 ve %37).
- **F110** (major, segment 145): “Dağılım … harcamaları bir araya toplar” reads as pooling expenditures and does not make clear that the reference parameters are calculated by pooling stock and spending-event data across the base quarters.  
  Proposed fix: <b>Referans parametreleri:</b> temel dönemin hazard oranları ve dağılımı, o dönemin çeyreklerindeki stok ve harcanma verileri birleştirilerek hesaplanır.
- **F111** (major, segment 160): “Kutu başlangıcı vekili” is an opaque calque: a statistical bin is a grouping interval, and the proxy is an approximation based on its start.  
  Proposed fix: İlk çalıştırma (gruplama aralığının başlangıcına dayalı yaklaşık ölçüm)
- **F112** (major, segment 182): “Tam çeyrek başlangıcı veriler” can suggest a full quarter rather than exact quarter-start data, and “kutu başlangıcı vekili” does not identify the earlier approximation. This obscures what changed between versions.  
  Proposed fix: Use “kesin çeyrek başlangıcı verilerine dayanan sürüm 2” and “Sürüm 1, gruplama aralığının başlangıcına dayalı yaklaşık ölçümü kullanan ilk çalıştırma üzerine kurulan önizlemeydi”.
- **F113** (major, segment 182): “2.2'de eklenen kaynakçayla” says that a bibliography was added. The English refers to the addition of literature, not specifically a bibliography.  
  Proposed fix: 2.2'de eklenen literatürle
- **F114** (critical, segment 199): “60 harcama” and “47 harcama” can be read as numbers of purchases. These figures count on-chain spending events per 100 coins, regardless of size and without classifying the events as payments.  
  Proposed fix: 2016–17'de her 100 coin için yılda yaklaşık 60, 2023–25'te ise yaklaşık 47 harcanma olayı kaydedildi (sayıma dayalı oranlar 0,60 ve 0,47; outputs/yearly.csv dosyasındaki yıllık "count_all" serisinin ortalamaları).
- **F115** (major, segment 199): “Coin'lerin yaşlanması” uses the human ageing expression instead of describing elapsed time without being spent. “Aynı yaştaki 2013–16 coin'leri” can then be read as a cohort created in those years rather than coins observed at matching ages during that period.  
  Proposed fix: Ancak bunun bir kısmı coin'lerin daha uzun süre harcanmadan kalmasından kaynaklanıyor olabilir. Düşük tutarlı coin'ler 2023–25'te, 2013–16'da aynı yaşta olan coin'lere göre daha seyrek değil, daha sık harcandı.
- **F116** (critical, segment 201): “Diğer ikisinin büyük olanının” points to the larger coin-size group. The English “the larger of the other two” could instead mean the higher of the two comparison estimates. Which one is meant determines what +0.22 measures.  
  Proposed fix: If the higher estimate is meant, use “küçük coin'lerin yıllık farkı, diğer iki grubun farkından yüksek olanın +0,22 üzerindeydi; aralık +0,14 ila +0,33”. If the larger size group is meant, use “küçük coin'lerin yıllık farkı, diğer iki gruptan daha yüksek tutarlı olanın farkından +0,22 daha yüksekti; aralık +0,14 ila +0,33”.
- **F117** (critical, segment 201): “Dört çeyreklik çalıştırmalardan” suggests a change to the length of the analysis runs. The sensitivity check changes the length of the consecutive-quarter blocks used to calculate the interval.  
  Proposed fix: Aralığı iki ardışık çeyrekten oluşan bloklar yerine dört ardışık çeyrekten oluşan bloklarla hesaplasaydık, alt sınır 0,042 olurdu ve sonuç netleşmezdi.
- **F118** (critical, segment 203): “Bu coin'lerin toplamı kadar değerdeydi” suggests a value comparison without specifying its unit, and “beşte üçünden” leaves the denominator implicit. Both ratios compare the amount spent with the total bitcoin amount in the existing coins.  
  Proposed fix: Bitcoin miktarı esas alındığında, 2016–17'de önceden var olan coin'lerden yılda harcanan bitcoin miktarı, bu coin'lerde bulunan toplam bitcoin miktarına yakındı (0,99 kat). 2023–25'te yılda harcanan miktar ise var olan coin'lerdeki toplam bitcoin miktarının beşte üçünden biraz fazlaydı (0,63 kat).
- **F119** (major, segment 203): “Coin'ler yaşlandı” describes the individual coins as ageing. The reported change is in how the existing bitcoin amount was distributed by the time its coins had gone unspent.  
  Proposed fix: Aynı yıllarda, daha uzun süre harcanmadan kalan coin'lerdeki bitcoin'in payı arttı:
- **F120** (critical, segment 206): “Coin'lerin var olan tüm bitcoin içindeki payı” can be read as a share based on the number of coins. The chart measures the share of the total bitcoin amount contained in those coins.  
  Proposed fix: Var olan toplam bitcoin miktarının en az dört yıldır harcanmamış coin'lerde bulunan payı, 2016'da %21'den 2025'te %39'a yükseldi (2009'da harcanan coin'ler çıkarıldığında %19 ve %37).
- **F121** (critical, segment 214): “Coin'lerin var olan tüm bitcoin içindeki payı” can be read as a share based on the number of coins. The chart measures the share of the total bitcoin amount contained in those coins.  
  Proposed fix: Var olan toplam bitcoin miktarının en az dört yıldır harcanmamış coin'lerde bulunan payı, 2016'da %21'den 2025'te %39'a yükseldi (2009'da harcanan coin'ler çıkarıldığında %19 ve %37).
- **F122** (major, segment 234): “Bunun ne kadarının yalnızca yaşlı coin'ler olduğunu” reads as asking how many of the coins are old. The comparison asks how much of the decline the shift toward coins that had gone longer unspent could explain by itself.  
  Proposed fix: Bu düşüşün ne kadarını, coin'lerin daha uzun süre harcanmadan kalmasının tek başına açıklayabileceğini görmek için iki karşılaştırma yaptık.
- **F123** (major, segment 234): “Daha az harcanıp harcanmadığını” can refer to less bitcoin being spent. Here the comparison concerns how often coins of the same age were spent.  
  Proposed fix: Bu, aynı yaştaki coin'lerin eskisine göre daha seyrek harcanıp harcanmadığını gösterir.
- **F124** (major, segment 239): The standalone chart title uses “coin'lerin yaşlanması” without explaining that this is time spent unspent. “Harcanan bitcoin'deki düşüş” also leaves the reader to infer that the decline is in the amount spent, not in bitcoin's value.  
  Proposed fix: Bitcoin parçalarının (coin'lerin) daha uzun süre harcanmadan kalması, harcanan bitcoin miktarındaki düşüşün %37 ila %60'ını açıklayabilir
- **F125** (major, segment 240): “Eski coin'ler” can mean coins from an earlier date, and “üç yaş gruplamasında” does not clearly say that the analysis groups the coins by age in three different ways.  
  Proposed fix: Coin'leri yaşlarına göre gruplandırmanın üç farklı yolunda, daha uzun süre harcanmadan kalan coin'lerin harcanan bitcoin miktarındaki düşüşün ne kadarını açıklayabileceği
- **F126** (major, segment 241): “Coin'lerin daha uzun süre beklemesi” does not tell a standalone reader what the elapsed time measures, and “harcanan bitcoin'deki düşüş” does not explicitly identify the amount spent.  
  Proposed fix: Her nokta %37 ile %60 arasındadır ve bitcoin parçalarının (coin'lerin) daha uzun süre harcanmadan kalmasının, harcanan bitcoin miktarındaki düşüşün ne kadarını açıklayabileceğini gösterir.
- **F127** (major, segment 247): “Coin'lerin daha uzun süre beklemesi” does not tell a standalone reader what the elapsed time measures, and “harcanan bitcoin'deki düşüş” does not explicitly identify the amount spent.  
  Proposed fix: Her nokta %37 ile %60 arasındadır ve bitcoin parçalarının (coin'lerin) daha uzun süre harcanmadan kalmasının, harcanan bitcoin miktarındaki düşüşün ne kadarını açıklayabileceğini gösterir.
- **F128** (critical, segment 269): “Bir yılda harcanan bitcoin payı, coin'lerin … göre” can be read as a breakdown of all spent bitcoin by coin age. The denominator is the bitcoin amount in each age group; the chart shows what share of that amount was spent annually.  
  Proposed fix: Üç dönemde, coin'lerin harcanmadan kaldığı süreye göre, her yaş grubundaki bitcoin miktarının bir yılda harcanan payı
- **F129** (major, segment 299): “Bir zamanlar aynı yaşta olan” and “aynı yaştaki 2013–16 coin'leri” make the comparison sound like a fixed set of coins of a particular vintage. It compares spending frequency measured at the same age in different periods.  
  Proposed fix: <b>Düşük tutarlı bitcoin coin'lerinin harcanma sıklığı, aynı yaştaki coin'lerin geçmişteki harcanma sıklığından daha yüksekti.</b> Her çizgi, içerdiği bitcoin miktarına göre belirlenen bir coin grubunu gösterir. Sıfırın üzerinde, o gruptaki coin'ler 2013–16'da aynı yaşta olan coin'lere göre daha sık harcandı; sıfırın altında ise daha seyrek.
- **F130** (major, segment 300): “Yalnızca yaşlı coin'ler … açıklardı” and “yaşlı coin'lerin ortaya çıkaracağı değer” make the comparison sound like a result for a subset of old coins. The counterfactual changes only the age distribution and keeps spending frequency at each age fixed.  
  Proposed fix: Her yaştaki coin 2013–16'daki kadar sık harcansaydı, coin yaşlarının dağılımındaki değişim tek başına düşüşün yaklaşık yarısını açıklardı (aralık %39 ile %96). Turuncu çizgi gözlenen değerleri gösterir. Kesikli gri çizgi, yalnızca coin yaşlarının dağılımı değişseydi elde edilecek değerleri gösterir.

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Both translated citations omit the study period and turn a comparison of how much moved into a comparison of how often coins moved. The surrounding prose also needs to identify what moved and keep coin movement distinct from payments.

- **F131** (critical, segment 101): The bracketed title, “Büyük Bitcoin coin'leri daha sık harcandı, ancak son dönemde fark azaldı,” omits the 2014–25 period and translates “were spent more” as “were spent more often,” changing the measure to frequency.  
  Proposed fix: [2014–25 döneminde büyük Bitcoin coin'leri daha fazla harcandı, ancak son dönemde fark daraldı]
- **F132** (major, segment 101): “Her coin boyutunun ne kadar hareket ettiğini” makes the size itself what moves. “Her yaştaki harcamadan” can read as expenditure by people of each age rather than the movement of coins at each coin age.  
  Proposed fix: O çalışma, her boyut grubundaki coin'lerin ne ölçüde hareket ettiğini ölçer. Bu çalışma ise var olan coin'lerin yaşını ve coin'lerin her yaşta nasıl harcandığını ayrı ayrı inceler. Aynı yaştaki coin'ler karşılaştırıldığında küçük coin'lerin daha sık harcandığını bulur.
- **F133** (critical, segment 105): The bracketed title, “Büyük Bitcoin coin'leri daha sık harcandı, ancak son dönemde fark azaldı,” omits 2014–25 and substitutes frequency for how much moved. That blurs the distinction the question asks readers to consider.  
  Proposed fix: [2014–25 döneminde büyük Bitcoin coin'leri daha fazla harcandı, ancak son dönemde fark daraldı]
- **F134** (major, segment 105): “En küçük coin boyutlarının hareket etme miktarındaki artış” makes the sizes themselves appear to move, obscuring what increased after 2022.  
  Proposed fix: 2022'den sonra en küçük boyut gruplarındaki coin'lerin daha fazla hareket etmesi, küçük coin'lerin yaşlarına göre beklenenden daha sık harcanmasıyla aynı değişim mi?
