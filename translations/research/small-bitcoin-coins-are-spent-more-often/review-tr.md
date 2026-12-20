# Translation review: /tr/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `e7fc847186daa3747bf89f5c915afc4cee0318c76c1323e1ecdf7360ab272399`; 39009 tokens in, 11926 out; about $0.10.

## Verdict

Only after the fixes below. The translation preserves the main comparison, but several standalone texts obscure what was measured, and some passages change the strength of the evidence or the scope of a validation check.

## Findings

- **F1** (major, segment 1): “Küçük bitcoin'ler” does not clearly name separate pieces of bitcoin, and “geneli” leaves the reader to infer what moved less. The title should distinguish how often small pieces moved from how much bitcoin moved overall.  
  Proposed fix: Küçük bitcoin parçaları daha sık hareket ediyor; toplamda ise daha az bitcoin hareket ediyor
- **F2** (major, segment 2): “2013-16'daki aynı yaştakilerden” leaves the comparison group implicit, and “ne kadarı yaşlanmadan, çözülmemiş” does not clearly say that the unresolved question is how much of the decline is due solely to the pieces being older.  
  Proposed fix: Tutarı 0,01 BTC'nin altında olan bitcoin parçaları, 2013–16 dönemindeki aynı yaştaki parçalardan daha sık harcanıyor. Bitcoin genelinde harcanan tutar daha düşük; bu düşüşün ne kadarının yalnızca parçaların yaşlanmasından kaynaklandığı belirsiz.
- **F3** (major, segment 4): “Küçük bitcoin'ler” does not clearly name separate pieces of bitcoin, and “geneli” does not clearly identify the overall amount of bitcoin that moved.  
  Proposed fix: Küçük bitcoin parçaları daha sık hareket ediyor; toplamda ise daha az bitcoin hareket ediyor
- **F4** (major, segment 8): “Bitcoin coin'leri” assumes the reader knows what a coin means in this study, and “bitcoin genel olarak ise daha az harcanıyor” does not clearly distinguish the overall amount spent from the frequency of spending small pieces.  
  Proposed fix: <b>Küçük bitcoin parçaları, geçmişte aynı yaştaki parçaların harcandığından daha sık harcanıyor; buna karşılık toplamda daha az bitcoin harcanıyor ve bu düşüşün ne kadarının yalnızca parçaların yaşlanmasından kaynaklandığı belirsiz.</b>
- **F5** (major, segment 11): The standalone bullet uses “coin'ler” throughout without identifying them as pieces of bitcoin. In Turkish, “coin” can be read as a cryptocurrency rather than a piece of one.  
  Proposed fix: <b>Küçük bitcoin parçaları daha sık harcanıyor:</b> 2023–25'te tutarı en az 1.000 sats olan ancak 0,01 BTC'nin altında kalan bitcoin parçaları, 2013–16 dönemindeki aynı yaştaki parçalardan daha sık harcandı. Bu, her beş ya da altı parça için yılda yaklaşık bir ek harcama demek. Daha büyük parçalarda belirgin bir değişiklik görülmedi. Sonuç, belirlediğimiz testi ancak küçük bir farkla geçti.
- **F6** (major, segment 12): “Mevcut coin'lerden” does not establish what a coin is in this standalone bullet, and “tüm değeri” can be read as market value. The denominator is the amount of bitcoin in the existing pieces.  
  Proposed fix: <b>Bitcoin genelinde harcanan tutar azaldı:</b> mevcut bitcoin parçalarından bir yılda harcanan tutar, 2016–17'de bu parçalardaki toplam bitcoin miktarının yaklaşık tamamına, 2023–25'te ise yaklaşık üçte ikisine karşılık geliyordu.
- **F7** (major, segment 24): “Küçük coin'ler” in the standalone chart title can mean smaller cryptocurrencies rather than small pieces of bitcoin.  
  Proposed fix: Küçük bitcoin parçaları, geçmişte aynı yaştaki parçalardan daha sık harcanıyor
- **F8** (major, segment 25): “2013–16'da aynı yaşta olan coin'ler” can be read as coins that were all the same age as one another. The comparison is with pieces of the corresponding age in the reference period.  
  Proposed fix: 2014–2026 döneminde, bitcoin parçalarının tutarına göre, 2013–16 dönemindeki aynı yaştaki parçalara kıyasla parça başına yıllık ek harcama sayısı
- **F9** (major, segment 26): “Coin sayısına dayalı harcama hızı artığı” leaves the standalone alt text without a usable explanation of what zero or +0,18 means. It is the annual spending-frequency difference against pieces of the same age in 2013–16.  
  Proposed fix: 2014–2026 çizgi grafiği: tutar grubuna göre, bitcoin parçalarının parça başına yıllık harcama sayısının 2013–16 dönemindeki aynı yaştaki parçalara göre farkı. 0,01 BTC'nin altındaki parçalarda fark 2018'den itibaren sıfırın üzerinde ve 2023–25'te yaklaşık +0,18; daha büyük parçalarda sıfıra yakın veya sıfırın altında.
- **F10** (major, segment 31): “Coin sayısına dayalı harcama hızı artığı” leaves the standalone alt text without a usable explanation of what zero or +0,18 means.  
  Proposed fix: 2014–2026 çizgi grafiği: tutar grubuna göre, bitcoin parçalarının parça başına yıllık harcama sayısının 2013–16 dönemindeki aynı yaştaki parçalara göre farkı. 0,01 BTC'nin altındaki parçalarda fark 2018'den itibaren sıfırın üzerinde ve 2023–25'te yaklaşık +0,18; daha büyük parçalarda sıfıra yakın veya sıfırın altında.
- **F11** (major, segment 38): “Diğer iki büyüklük sınıfının artıklarından yüksek olanın yılda +0,22 önünde” introduces unexplained technical jargon into the article and obscures that +0,22 compares the groups' estimated annual differences, not the groups' sizes. “Çeyreklik bloklar” can also be mistaken for Bitcoin blocks here.  
  Proposed fix: Use “küçük coin'ler için hesaplanan yıllık fark, diğer iki tutar grubu için hesaplanan farkların yüksek olanını coin başına +0,22 aştı; aralık +0,14 ile +0,33” and “Aralığı art arda iki çeyrekten oluşan dönemler yerine dörder çeyreklik dönemlerle hesaplasaydık”.
- **F12** (major, segment 41): “Coin'ler yaşlandı” does not tell a standalone reader that the chart is about the age distribution of existing pieces of bitcoin.  
  Proposed fix: Mevcut bitcoin parçalarının yaş dağılımı daha ileri yaşlara kaydı
- **F13** (major, segment 42): “Coin'lerin yaş gruplarına göre tutulan bitcoin payı” obscures what is being divided up: the bitcoin held in existing pieces, grouped by their age.  
  Proposed fix: 2012–2026 döneminde mevcut bitcoin parçalarındaki toplam bitcoin miktarının yaş gruplarına göre dağılımı
- **F14** (major, segment 43): “Coin harcamaları” and “değerinin yaşa göre payı” make it hard to tell whether the chart shows spending, coin counts, or shares of the bitcoin held. It shows the last of these.  
  Proposed fix: 2012–2026 döneminde, çeyrek başında mevcut olan ve tutarı en az 1.000 sats olan bitcoin parçalarındaki toplam bitcoin miktarının yaş gruplarına göre dağılımını gösteren yığılmış alan grafiği. En az dört yıllık parçalar, toplam tutarın 2016'da %21'ini, 2025'te %39'unu oluşturuyordu.
- **F15** (major, segment 51): “Coin harcamaları” and “değerinin yaşa göre payı” obscure that the plotted shares are of the bitcoin held, not of spending or of the number of pieces.  
  Proposed fix: 2012–2026 döneminde, çeyrek başında mevcut olan ve tutarı en az 1.000 sats olan bitcoin parçalarındaki toplam bitcoin miktarının yaş gruplarına göre dağılımını gösteren yığılmış alan grafiği. En az dört yıllık parçalar, toplam tutarın 2016'da %21'ini, 2025'te %39'unu oluşturuyordu.
- **F16** (major, segment 62): “Yaşlı coin'ler yavaşlamanın bir kısmını açıklıyor” leaves a standalone reader to guess both what the coins are and what slowed down.  
  Proposed fix: Daha eski bitcoin parçaları, bitcoin harcamalarındaki yavaşlamanın bir kısmını açıklıyor
- **F17** (major, segment 64): “Değer bazında gözlenen harcama hızı” does not tell a standalone reader what 0,99 and 0,63 are ratios of, and “sabit yaş dağılımı çizgisi” does not say what was held fixed.  
  Proposed fix: 2012–2026 döneminde mevcut bitcoin parçalarından yılda harcanan bitcoin'in bu parçalardaki toplam bitcoin'e oranını gösteren üç çizgi: gözlenen oran 2016–17'de yaklaşık 0,99'dan 2023–25'te 0,63'e düştü; yalnızca parçaların yaşlanması hesaba katıldığında tahmin 0,79'dan 0,60'a düştü; parçaların yaş dağılımı sabit tutulduğunda oran daha az düştü.
- **F18** (major, segment 69): “Değer bazında gözlenen harcama hızı” does not tell a standalone reader what 0,99 and 0,63 are ratios of, and “sabit yaş dağılımı çizgisi” does not say what was held fixed.  
  Proposed fix: 2012–2026 döneminde mevcut bitcoin parçalarından yılda harcanan bitcoin'in bu parçalardaki toplam bitcoin'e oranını gösteren üç çizgi: gözlenen oran 2016–17'de yaklaşık 0,99'dan 2023–25'te 0,63'e düştü; yalnızca parçaların yaşlanması hesaba katıldığında tahmin 0,79'dan 0,60'a düştü; parçaların yaş dağılımı sabit tutulduğunda oran daha az düştü.
- **F19** (major, segment 96): “İlk altı ay birlikteyken” can refer to the first six calendar months of an analysis period. The condition is that pieces less than six months old form one age group.  
  Proposed fix: Altı aydan genç coin'ler tek bir grupta toplandığında bu pay %47 ile %51 arasındadır.
- **F20** (critical, segment 99): “Coin'lerin yaşlanmasından kaynaklandığını daha açık gösterdi” says the first run demonstrated the explanation more clearly. The English says the counting error made that explanation look clearer than it was.  
  Proposed fix: Bu sayım, yavaşlamayı olduğundan daha büyük gösterdi ve yavaşlamanın yaklaşık dörtte üçünün coin'lerin yaşlanmasından kaynaklandığı izlenimini güçlendirdi.
- **F21** (major, segment 103): “Yaşlı coin'ler eskisinden daha fazla harcanıyor” does not identify bitcoin in the standalone chart title and can be read as a claim about the number of coins spent. The chart shows the share of their bitcoin amount that was spent.  
  Proposed fix: Daha eski bitcoin parçalarındaki tutarın eskisine göre daha büyük bir bölümü harcandı
- **F22** (major, segment 104): “Coin'in yaşına göre her yıl harcanan bitcoin payı” leaves the denominator unclear, and “her ızgara çizgisi altındakinin on katıdır” can be read as a statement about the lines rather than the values they mark.  
  Proposed fix: Üç dönemde, bitcoin parçalarının yaşına göre, parçalardaki bitcoin miktarının yılda harcanan payı (her yatay çizginin gösterdiği oran, bir alt çizgideki oranın on katıdır)
- **F23** (major, segment 105): “Yıllık harcanan değerin tutulan değere bölünmesinin logaritmik ölçekli çizgileri” obscures what is plotted and what the two percentages refer to in the standalone alt text.  
  Proposed fix: 2013–16, 2017–21 ve 2022–25 dönemlerinde, bitcoin parçalarındaki tutarın yılda harcanan payını yaşa göre gösteren logaritmik ölçekli çizgi grafik. Dört ila sekiz yıllık parçalardaki bitcoin'in yıllık harcanan payı 2013–16'da yaklaşık %2, 2022–25'te %22 idi.
- **F24** (major, segment 113): “Yıllık harcanan değerin tutulan değere bölünmesinin logaritmik ölçekli çizgileri” obscures what is plotted and what the two percentages refer to in the standalone alt text.  
  Proposed fix: 2013–16, 2017–21 ve 2022–25 dönemlerinde, bitcoin parçalarındaki tutarın yılda harcanan payını yaşa göre gösteren logaritmik ölçekli çizgi grafik. Dört ila sekiz yıllık parçalardaki bitcoin'in yıllık harcanan payı 2013–16'da yaklaşık %2, 2022–25'te %22 idi.
- **F25** (major, segment 144): “Daha az mı harcandığını” can refer to how much bitcoin was spent. The English explicitly asks whether pieces of a given age were spent less often.  
  Proposed fix: Bu da belirli bir yaştaki coin'lerin daha seyrek harcanıp harcanmadığını ve coin'lerin yaşlanıp yaşlanmadığını ayrı ayrı sorabilmemizi sağlar.
- **F26** (major, segment 148): The standalone question leaves “velocity” untranslated and unexplained, so a Turkish reader cannot readily identify the measure being compared.  
  Proposed fix: Burada ölçülen harcama hızı, başka yerlerde gördüğüm bitcoin dolaşım hızı rakamlarıyla aynı mı?
- **F27** (major, segment 177): “Harici bir inceleme (bulgu 11)” can be read as a reference to the study's own numbered findings. It refers to finding 11 of the outside review.  
  Proposed fix: Harici incelemenin 11. bulgusu, bu yaklaşımın çeyrek başladıktan sonra oluşturulan çıktıları başlangıç stokuna dahil ettiğini gösterdi.
- **F28** (critical, segment 179): “Daha büyük çıktılar için bu geçerli değil” can read as an established absence of an increase, rather than an increase not being established. “Aralık %25 eşiğini kapsıyor” states only that the interval contains the threshold, not that it extends to both sides.  
  Proposed fix: Replace “daha büyük çıktılar için bu geçerli değil” with “daha büyük çıktılarda böyle bir artış saptanmadı” and “aralık %25 eşiğini kapsıyor” with “aralık %25 eşiğinin hem altına hem üstüne uzanıyor”.
- **F29** (critical, segment 182): “Stok toplamları her çeyrek başında ihraçla karşılaştırılmadı” can mean that the check was not performed at the start of each quarter. The limitation is that the scan's quarter-start stock totals had not been checked against the amount issued by those dates.  
  Proposed fix: Çeyrek başındaki stok toplamları, ilgili tarihe kadar ihraç edilmiş bitcoin miktarıyla karşılaştırılmamıştı; yayımdan sonra yapılan bu karşılaştırma, yükleyicinin 2009'a ilişkin hatasını ortaya çıkardı.
- **F30** (major, segment 245): “Tam çeyrek başı yeniden taraması” can be read as a rescan done at the start of a quarter, rather than a rescan to determine exactly which outputs existed at each quarter start.  
  Proposed fix: Her çeyreğin başında hangi çıktıların mevcut olduğunu kesin olarak belirlemek için yeniden tarama yapıldı; aynı dondurulmuş kod düzeltilmiş veriler üzerinde yeniden çalıştırıldı (bu, girdi verilerinde bir düzeltmeydi; protokolde, hipotezlerde, eşiklerde veya test dönemlerinde bir değişiklik değildi).

## Could not verify

- Segment 192 follows the literal English direction of the change, but segments 195–199 assign 0.74 to the first run and 0.54 to the exact quarter-start run. The intended direction in segment 192 needs author confirmation before changing the Turkish.
- The supplied segments do not show rendered charts or tables, so label placement, clipping and what appears together in an embed could not be checked.
