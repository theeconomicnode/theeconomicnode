# Translation review: /tr/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `f61cc5eb414bfaf7ce6758e9d5a966d396de7ef7a6ab1b0f9ab0be7623cc0b47`; 40332 tokens in, 12783 out; about $0.10.

## Verdict

Only after the fixes below. The Turkish translation needs to distinguish coin size from the measured difference in turnover, make several standalone texts intelligible without the article, and correct wording that changes a limitation or obscures a test statistic.

## Findings

- **F1** (major, segment 1): In a standalone title, “bitcoin koinleri” does not tell a newcomer that these are separate amounts of bitcoin, not different kinds of cryptocurrency. The comma also leaves the contrast in “but” implicit.  
  Proposed fix: Daha büyük bitcoin parçaları daha sık hareket ediyor, ancak aradaki fark daraldı
- **F2** (major, segment 2): “Bitcoin koininin boyutu” is unexplained in the search description, and “daha sık harcandı” can read as more frequent payments rather than faster turnover of the bitcoin held.  
  Proposed fix: Bir bitcoin parçasının içerdiği tutar, ne sıklıkla hareket edeceğini öngörmeye yarar mı? 2014–2025 döneminde büyük parçalar, elde tutulan bitcoin tutarına göre çok daha sık hareket etti; yaklaşık 54 kat olan oran 2023–25’te 6,5 kata düştü.
- **F3** (major, segment 4): The page heading repeats the unexplained “bitcoin koinleri,” which can be read as referring to kinds of cryptocurrency rather than pieces of bitcoin.  
  Proposed fix: Daha büyük bitcoin parçaları daha sık hareket ediyor, ancak aradaki fark daraldı
- **F4** (major, segment 5): “Küçük koinlerin ise dolaştığını” loses the everyday small-change analogy, and “Zincirde durum geniş bir farkla bunun tersi oldu” leaves an unexplained “zincir” as the source of the observation.  
  Proposed fix: Çok büyük parçaların yerinde duracağını, küçük parçaların ise bozuk para gibi dolaşacağını düşünebilirsiniz. Bitcoin blokzincirindeki kayıtlar bunun tam tersini gösterdi; üstelik aradaki fark büyüktü.
- **F5** (major, segment 8): “Büyük koinlerdeki bitcoin” requires the article’s definition of “koin” to make sense on its own. The standalone finding should retain both the separate pieces and the normalization by the amount held.  
  Proposed fix: <b>Elde tutulan tutara göre, büyük parçalar hâlindeki bitcoin, küçük parçalar hâlindeki bitcoine kıyasla çok daha sık harcanıyor; ancak aradaki fark 2014–19 döneminden bu yana keskin biçimde daraldı.</b>
- **F6** (major, segment 11): “Büyük koinler daha sık harcanıyor” leaves “koin” unexplained in the reusable bullet and replaces the comparative “bigger” with a label for large coins.  
  Proposed fix: <b>Daha büyük bitcoin parçaları daha sık harcanıyor:</b> 2014–2025 döneminde, elde tutulan tutara göre, 100 BTC veya üzerindeki parçalarda bulunan bitcoin, 1.000–10.000 sats aralığındaki parçalarda bulunan bitcoinin yaklaşık 39 katı sıklıkta harcandı. (Bir sat, bir bitcoinin yüz milyonda biridir.)
- **F7** (major, segment 12): “Sekiz boyutun tamamından tek bir doğru geçirdiğimizde” can imply that the line passes through all eight observed values. The 54-fold figure comes from fitting a line using all eight groups, not from exact alignment of the observations.  
  Proposed fix: Sekiz tutar grubunun tümünü kullanarak tek bir eğilim çizgisi hesapladığımızda, en büyük parçalardaki bitcoinin 2014–19’da en küçük parçalardakinin yaklaşık 54 katı sıklıkta harcandığını görüyoruz.
- **F8** (major, segment 13): “Yıllık harcanma hızı 18 oldu” leaves the reader to infer what 18 measures. The heading “Eski yüksek düzeye dönüş yok” also omits the explicit “so far” qualification.  
  Proposed fix: <b>Şimdiye dek eski yüksek düzeye dönüş olmadı:</b> 2026’nın 8 Aralık’a kadarki verilerine göre, 100 BTC ve üzerindeki bitcoin parçalarından harcanan tutar, yıllık bazda elde tutulan tutarın 18 katıydı. Bu oran 2023–25’teki 17 kata yakın, 2020–22’deki 74 katın ise çok altındaydı.
- **F9** (major, segment 17): “Büyük koinler daha çok hareket eder” can mean that more bitcoin moves from large coins. The heading compares how frequently coins move as their size increases.  
  Proposed fix: Görünen kural: daha büyük bitcoin parçaları daha sık hareket ediyor
- **F10** (major, segment 20): “Sekiz bant boyut sırasına dizildi” reads as if the authors merely sorted the bands by size. The result is that the turnover ranking matched the size ranking.  
  Proposed fix: Dönemin tamamında sekiz bandın devir hızı boyutla birlikte arttı; en büyük banttaki bitcoin, en küçük banttakinin yaklaşık 39 katı sıklıkta harcandı.
- **F11** (major, segment 23): The standalone chart heading introduces “orta boyutlu koinler” without making clear that it concerns pieces of bitcoin grouped by the amount they contain.  
  Proposed fix: Bitcoin’de yıldan yıla: orta tutardaki parçalar daha seyrek harcandı, fark daraldı
- **F12** (critical, segment 24): “Yıl içinde harcanan bitcoin miktarının ... oranı” can describe an unadjusted year-to-date ratio for 2026. The English labels an annual rate even though the 2026 observations end on December 8.  
  Proposed fix: Her bitcoin tutarı grubunda, yıllık bazda harcanan tutarın elde tutulan tutara oranı: 2014–2025 ve 2026’nın 8 Aralık’a kadarki bölümü; daha koyu hücreler daha yüksek oranı gösterir.
- **F13** (major, segment 25): “Bitcoin koin harcaması ... yıllık devir hızının ısı haritası” does not explain what the color measures for a reader encountering the alt text alone.  
  Proposed fix: Isı haritası, sekiz bitcoin tutarı grubu için harcanan tutarın elde tutulan tutara yıllık oranını gösterir: 2014–2025 ve 2026’nın 8 Aralık’a kadarki verileri (2026 için yıllıklandırılmış). Koyu hücreler daha yüksek oranları gösterir. 100 BTC ve üzerindeki grup, 12 tam yılın 8’inde ilk sıradaydı ve hiç üçüncü sıranın altına düşmedi. 2020’den itibaren orta grupların (0,01 ile 1 BTC) hücreleri açılırken en küçük grupların hücreleri biraz koyulaştı. 100 BTC ve üzerindeki grubun oranı 2022’de 106,8 ile zirveye ulaştı ve 2023’ten itibaren 12,7 ile 19,1 arasında kaldı.
- **F14** (major, segment 37): The duplicate alt text again uses “bitcoin koin harcaması” and “yıllık devir hızı” without explaining what is plotted.  
  Proposed fix: Isı haritası, sekiz bitcoin tutarı grubu için harcanan tutarın elde tutulan tutara yıllık oranını gösterir: 2014–2025 ve 2026’nın 8 Aralık’a kadarki verileri (2026 için yıllıklandırılmış). Koyu hücreler daha yüksek oranları gösterir. 100 BTC ve üzerindeki grup, 12 tam yılın 8’inde ilk sıradaydı ve hiç üçüncü sıranın altına düşmedi. 2020’den itibaren orta grupların (0,01 ile 1 BTC) hücreleri açılırken en küçük grupların hücreleri biraz koyulaştı. 100 BTC ve üzerindeki grubun oranı 2022’de 106,8 ile zirveye ulaştı ve 2023’ten itibaren 12,7 ile 19,1 arasında kaldı.
- **F15** (major, segment 53): “Boyut farkı sonda keskin biçimde küçülür” says the difference in coin sizes shrank. The finding is that the turnover gap between sizes shrank.  
  Proposed fix: On iki yılı üç döneme ayırdığımızda, boyut grupları arasındaki devir hızı farkının son dönemde keskin biçimde daraldığını görüyoruz.
- **F16** (major, segment 54): “Koin boyutlarına göre” leaves the subject of the standalone chart title unclear to a reader who has not seen the article’s definition of a coin.  
  Proposed fix: Bitcoin parçaları arasındaki harcanma sıklığı farkı 2022’den sonra daraldı
- **F17** (major, segment 56): “Bitcoin koin harcaması ... yıllık devir hızının nokta grafiği” does not say in plain Turkish what each dot measures. “Tüm boyutlara ait noktalar” also leaves the reader to infer what came closer together.  
  Proposed fix: Nokta grafiği, üç dönemde her bitcoin tutarı grubu için yılda harcanan tutarın elde tutulan tutara oranını gösterir. Tüm grupların noktaları 2023–25’te birbirine çok daha yakındır.
- **F18** (major, segment 65): The duplicate alt text likewise leaves “yıllık devir hızı” unexplained as the quantity shown by the dots.  
  Proposed fix: Nokta grafiği, üç dönemde her bitcoin tutarı grubu için yılda harcanan tutarın elde tutulan tutara oranını gösterir. Tüm grupların noktaları 2023–25’te birbirine çok daha yakındır.
- **F19** (major, segment 76): “Boyut farkı sistemin sabit bir özelliği değildir” makes the conclusion about a difference in coin sizes, rather than about how much more frequently larger coins were spent.  
  Proposed fix: Ancak ne kadar daha sık harcandıkları dönemden döneme çok değişti; dolayısıyla boyut grupları arasındaki devir hızı farkı sistemin sabit bir özelliği değildir.
- **F20** (major, segment 79): “En iri koinler” does not identify the subject of the standalone chart title in plain Turkish, and “harcanmada ani artış” obscures that the burst was in spending soon after creation.  
  Proposed fix: En büyük bitcoin parçaları: oluşturulduktan kısa süre sonra harcananlarda ani artış
- **F21** (major, segment 81): “100+ BTC koinlerinden yapılan tüm harcamanın ... gelen payı” can read as a share of spending events or payments. The chart compares bitcoin amounts, and the ages refer to the 10,000 BTC and above group.  
  Proposed fix: Sütunlar, 100 BTC ve üzerindeki bitcoin parçalarından harcanan toplam tutarın ne kadarının 10.000 BTC ve üzerindeki parçalardan geldiğini gösterir: 2014-19’da %5, 2020-22’de %54, 2023-25’te %14. Bu çok büyük parçaların harcandıkları andaki ortalama yaşı sırasıyla 31 gün, 0,7 gün ve 19 gündü.
- **F22** (major, segment 86): The duplicate alt text again leaves the reader to infer that the percentages are shares of bitcoin value, not shares of spending events, and that the ages are for the largest pieces.  
  Proposed fix: Sütunlar, 100 BTC ve üzerindeki bitcoin parçalarından harcanan toplam tutarın ne kadarının 10.000 BTC ve üzerindeki parçalardan geldiğini gösterir: 2014-19’da %5, 2020-22’de %54, 2023-25’te %14. Bu çok büyük parçaların harcandıkları andaki ortalama yaşı sırasıyla 31 gün, 0,7 gün ve 19 gündü.
- **F23** (major, segment 95): “Bu yalnızca üstte olmadı” can refer to the top of the preceding chart. “At the top” means among the largest size groups.  
  Proposed fix: 2022’den sonra farklı boyut gruplarının devir hızları birbirine yaklaştı; bu yakınlaşma yalnızca en büyük tutar gruplarıyla sınırlı değildi.
- **F24** (major, segment 96): “Büyük ve küçük koinler” leaves the subject of the standalone chart heading dependent on the article’s terminology.  
  Proposed fix: Büyük ve küçük bitcoin parçalarının harcanma sıklıkları birbirine yaklaştı
- **F25** (major, segment 98): “Bitcoin koin harcaması ... devir hızının eğim grafiği” does not explain what the lines measure, and “uyum doğrusu” leaves the fitted 54-, 38- and 6.5-fold ratios hard to distinguish from ratios of the displayed values.  
  Proposed fix: Çizgiler, üç dönemde her bitcoin tutarı grubu için yılda harcanan tutarın elde tutulan tutara oranını logaritmik ölçekte gösterir. 100 BTC ve üzerindeki grupta oran sırasıyla 43,7, 74,4 ve 16,8; en küçük grupta 0,66, 0,65 ve 1,95’ti. Çizgiler 2023-25’te birbirine yaklaştı. Tüm tutar grupları için hesaplanan eğilim çizgisine göre en büyük grubun oranı, en küçük grubunkinin sırasıyla 54, 38 ve 6,5 katıydı.
- **F26** (major, segment 108): The duplicate alt text likewise does not explain the plotted rate or distinguish the ratios calculated from the fitted line from ratios of the displayed observations.  
  Proposed fix: Çizgiler, üç dönemde her bitcoin tutarı grubu için yılda harcanan tutarın elde tutulan tutara oranını logaritmik ölçekte gösterir. 100 BTC ve üzerindeki grupta oran sırasıyla 43,7, 74,4 ve 16,8; en küçük grupta 0,66, 0,65 ve 1,95’ti. Çizgiler 2023-25’te birbirine yaklaştı. Tüm tutar grupları için hesaplanan eğilim çizgisine göre en büyük grubun oranı, en küçük grubunkinin sırasıyla 54, 38 ve 6,5 katıydı.
- **F27** (major, segment 125): “Yıllık devir hızının lolipop grafiği” leaves the reader with a literal chart name and four values but no plain explanation of what the values measure.  
  Proposed fix: Çizgilerin ucundaki noktalar, 100 BTC ve üzerindeki bitcoin parçalarından yıllık bazda harcanan tutarın elde tutulan tutara oranını gösterir: 2014-19’da 43,7, 2020-22’de 74,4, 2023-25’te 16,8 ve 2026’nın 8 Aralık’a kadarki bölümünde 18,0. Bu son dönemin verileri teste kadar ayrı tutuldu.
- **F28** (major, segment 128): The duplicate alt text also uses “lolipop grafiği” without explaining the plotted measure in plain Turkish.  
  Proposed fix: Çizgilerin ucundaki noktalar, 100 BTC ve üzerindeki bitcoin parçalarından yıllık bazda harcanan tutarın elde tutulan tutara oranını gösterir: 2014-19’da 43,7, 2020-22’de 74,4, 2023-25’te 16,8 ve 2026’nın 8 Aralık’a kadarki bölümünde 18,0. Bu son dönemin verileri teste kadar ayrı tutuldu.
- **F29** (major, segment 146): “Boyut farkını” makes the original estimate sound like a comparison of coin sizes themselves. The broken construction “en hareketli dönem, ... artış da vardı” also obscures that the burst occurred within the busiest period.  
  Proposed fix: Boyut grupları arasındaki devir hızı farkını önce 2014–2025 için tek bir rakamla bildirdik. Dönemleri ayrı ayrı incelemek, farkın değiştiğini gösterdi. Fark 2023’ten önce çok büyüktü; o tarihten bu yana çok daha küçük. En büyük koinler için en hareketli dönemde, çok büyük koinlerin oluşturulduktan kısa süre sonra harcanmasında da ani bir artış oldu.
- **F30** (major, segment 147): “Boyut farkının ... daraldığını” attributes the narrowing to coin sizes rather than to the difference in turnover across sizes.  
  Proposed fix: Boyut grupları arasındaki devir hızı farkının 2023–25’te keskin biçimde daraldığını gösteriyor.
- **F31** (critical, segment 160): “Mutlaka öyle değil” can mean “definitely not.” “Not necessarily” leaves open whether large holders were spending and says that the study does not establish it.  
  Proposed fix: Bundan mutlaka o sonuç çıkmaz.
- **F32** (critical, segment 164): “Hiçbir adres, işlem veya sahip tespit edilmez” can assert that no addresses or transactions are detected at all. In context, the disclosure concerns identifying particular addresses, transactions or holders alongside the published aggregates.  
  Proposed fix: Hayır. Yalnızca boyut bandına göre günlük toplamlar yayımlanır. Yayımlanan verilerde tek tek adresler, işlemler veya koin sahipleri belirtilmez.
- **F33** (major, segment 169): “Daha çok hareket eder” can mean a larger volume moves, and “hareket azalır” describes a decline rather than stating the comparative “moves less.”  
  Proposed fix: <b>Bağlam sağlar:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less</a> [Küçük bitcoin parçaları daha sık hareket eder; bitcoinin geneli ise daha seyrek hareket eder].
- **F34** (critical, segment 182): In H2, “7 katının üstel değeri” does not specify the natural exponential function denoted by “exp,” which is part of the definition of the test statistic.  
  Proposed fix: H2’deki parantezi şöyle düzeltin: (b1–b8 boyunca ln(devir hızı) eğiminin 7 katına doğal üstel fonksiyon exp uygulanarak)
- **F35** (major, segment 182): In H3, “10.000 BTC veya daha büyük oluşturulmuş koinler” does not attach the threshold clearly to the amount of each coin at creation.  
  Proposed fix: oluşturuldukları andaki tutarı 10.000 BTC veya üzerinde olan koinleri çıkarmak
- **F36** (critical, segment 199): “En büyük–en küçük devir hızı oranı” can refer to the highest and lowest observed turnover rates. The fitted ratio compares the largest and smallest coin-size groups; “maks ÷ min” is a separate comparison across periods.  
  Proposed fix: Eğilim çizgisinden hesaplanan en büyük tutar grubunun devir hızının en küçük tutar grubununkine oranı 53,9 (2014–19), 38,5 (2020–22) ve 6,5 (2023–25) idi; bu üç oranın en yükseğinin en düşüğüne bölümü 8,3’tü (5,9–11,3).
- **F37** (major, segment 200): “10.000 BTC veya daha büyük oluşturulmuş koinler” obscures the definition of the group whose spending accounts for 54%: the threshold is applied to each coin’s amount at creation.  
  Proposed fix: Oluşturuldukları andaki tutarı 10.000 BTC veya üzerinde olan koinler
- **F38** (critical, segment 230): “7 katının üstel değeri” leaves the exponential function unspecified, and the main clause makes the twofold criterion sound like it applies to the point estimate. The test applies the threshold to the lower 95% bound of the ratio of the highest and lowest period estimates.  
  Proposed fix: H2 döneme bağımlılık: Her dönem için, b1–b8 boyunca ln(devir hızı) eğiminin 7 katına doğal üstel fonksiyon exp uygulanarak en büyük tutar grubunun en küçük tutar grubuna devir hızı oranı hesaplanır. Dönemler arasındaki en yüksek oranın en düşük orana bölümüne ait %95 aralığının alt sınırı ≥ 2 olmalıdır.
- **F39** (major, segment 233): “10.000 BTC veya daha büyük oluşturulmuş koinler” obscures the threshold that defines which coins are removed in H3.  
  Proposed fix: oluşturuldukları andaki tutarı 10.000 BTC veya üzerinde olan koinleri çıkarmak
- **F40** (critical, segment 241): “Gün sonu varlıklarını sayar” can make the denominator sound like a count of coins. The denominator uses the amount of bitcoin held at the end of each day.  
  Proposed fix: Özgün sınırlar günün kesirlerini de hesaba katar; 100+ BTC bandının paydasında ise gün sonunda elde tutulan bitcoin tutarları kullanılır.
- **F41** (major, segment 243): “Yalnızca en büyük koinlerin stokuna sınır koymak için” adds a restriction to stock bounds. The English says the cohort records are used only for bounds concerning the largest coins, without limiting that statement to stock.  
  Proposed fix: Çalışma, devir hızı için günlük tabloyu, kohort kayıtlarını ise yalnızca en büyük koinlere ilişkin sınırları belirlemek için kullanır.
- **F42** (major, segment 297): “Boyut farkının ... daraldığını” again makes the study’s contribution sound like a change in coin sizes rather than a change in the turnover gap.  
  Proposed fix: Boyut grupları arasındaki devir hızı farkının 2023–25’te keskin biçimde daraldığını gösteriyor.

## Could not verify

- The rendered charts were not supplied, so the correspondence between the translated text and the displayed colors, markers and placement could not be checked.
- In segment 241, “outside review” could refer to an external review or mean that the check was outside the review. The supplied English does not establish which sense is intended; “harici inceleme” selects the former.
