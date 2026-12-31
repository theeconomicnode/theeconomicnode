# Translation review: /tr/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2e16907106e6bbd6f45be8091f06653907f8daafa5981858e8031a067ce0bfdf`; 39402 tokens in, 13650 out; about $0.22.

## Verdict

Only after the fixes below. The translation needs corrections to the period and comparison in a repeated study title, the way several measures are calculated, and the distinction between hypothetical results and observed findings. The glossary also needs to explain on first use that a coin is a separate piece of bitcoin and that spending does not necessarily mean making a payment.

## Findings

- **F1** (major, segment 28): “Coinlerin” is the first use of “coin” without the required gloss, and “harcamayı” can be read as expenditure. “Eski ve genç coinlerin payını aynı tutar” can also suggest that the two shares are made equal to each other rather than held constant across years.  
  Proposed fix: Yıllar arasında coin'lerin (bitcoin'in ayrı parçalarının) harcanmasını karşılaştırmanın adil bir yolu. Burada harcanmak, Bitcoin'in işlem kaydında taşınmak demektir; birine ödeme yapılması şart değildir. Daha eski ve daha yeni coin'lerin paylarını yıllar arasında sabit tutar. Böylece eski coin'lerin sayıca daha fazla olması, tek başına harcanma oranının daha düşük olduğu izlenimini vermez.
- **F2** (major, segment 40): “Bin başlangıcı vekili” reads as a reference to the number one thousand and to a proxy acting on someone's behalf. It does not identify the dating method based on the start of a block group.  
  Proposed fix: Blok grubu başlangıcına dayalı yaklaşık tarihleme<a class="perm" href="#bin-start-proxy" aria-label="Link to Bin-start proxy">#</a>
- **F3** (major, segment 41): “Bin başlangıcı vekili” repeats the misleading term in the accessible link label.  
  Proposed fix: Bağlantı: Blok grubu başlangıcına dayalı yaklaşık tarihleme
- **F4** (major, segment 45): “1.000 bloklu bin dilimi” and “çeyreğin başlangıcını kapsayan bin” leave the grouping unclear: “bin” reads as a number, not as the group of blocks containing the output. “Kapsayan” also leaves unclear that the group extended to both sides of the quarter boundary.  
  Proposed fix: İlk tarama &quot;her çıktının tarihi olarak, ait olduğu 1.000 blokluk grubun başlangıcını aldı (çeyrek başlangıcının hem öncesine hem sonrasına uzanan grup, çeyrek başladıktan hemen sonra oluşturulan çıktıları o çeyreğin başlangıç stokuna kattı)&quot;. Yayımlanan sürüm ise blok gruplarını her çeyreğin tam başlangıç noktasında böler.
- **F5** (critical, segment 69): “Bloklar arasındaki 2.015 aralığın … bölünmesi” can be read as dividing the time intervals themselves. The numerator is the count of gaps, 2,015.  
  Proposed fix: 2.016 bloktan oluşan tam bir zorluk dönemi için: bloklar arasındaki aralık sayısı olan 2.015'in, ilk ve son blokların zaman damgaları arasında geçen gün sayısına bölünmesi.
- **F6** (critical, segment 73): “Öncekinin damgasından” suggests a comparison only with the immediately preceding block. The limitation in English concerns timestamps being out of order relative to block order, not just adjacent blocks.  
  Proposed fix: Zaman damgalarını madenciler belirler. Daha sonra eklenen bir bloğun zaman damgası, daha önce eklenen bir bloğunkinden yaklaşık iki saate kadar erken olabilir. Bu fark iki haftaya kıyasla küçüktür. Ölçü, blokların eklenme hızını gösterir; ne kadar dolu olduklarını değil.
- **F7** (critical, segment 102): “Bu yıllar boyunca” omits 2014–25 from the Turkish title and depends on the English beside it. “Ama son dönemde daha az” can say that large coins were spent less in absolute terms, rather than that their higher spending rate became less pronounced.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 döneminde büyük bitcoin coin'lerinin harcanma oranı daha yüksekti, ancak son dönemde fark daraldı]
- **F8** (major, segment 108): “Cevabın daha önceki ile aynı yıla çıktığı” is unclear about whether the year was the result of the count or when the answer came out. C1 means the new count returned the same year as the earlier count.  
  Proposed fix: C1, yeniden yapılan sayımın önceki sayımla aynı yılı verdiği anlamına gelir.
- **F9** (critical, segment 110): “Sakin günlerde doğrulandığı şekliyle belirtilebilir” suggests reporting the year in the form in which it was confirmed. The quoted rule permits reporting the year with the explicit qualification that it was confirmed on calm days.  
  Proposed fix: &quot;Kesişme yılı, sakin günlerde doğrulandığı belirtilerek verilebilir&quot;
- **F10** (major, segment 115): “Coin (çıktı)” leaves Bitcoin unnamed in a heading containing the loanword “coin,” contrary to the glossary rule for headings.  
  Proposed fix: Bitcoin coin'i (çıktı)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F11** (major, segment 116): “Bağlantı: Coin (çıktı)” does not identify Bitcoin or match the corrected entry heading.  
  Proposed fix: Bağlantı: Bitcoin coin'i (çıktı)
- **F12** (major, segment 120): “1.000 sats” is the first use of “sats,” but the unit is not explained until later. That leaves the study's exclusion threshold unclear to a new reader.  
  Proposed fix: Tutarı 1.000 sats'ın altında olan coin'ler çalışmalarımızın dışında bırakılır. Bir sat, bir bitcoin'in yüz milyonda biridir.
- **F13** (major, segment 127): “Coin boyut sınıfı (dolar)” neither identifies Bitcoin nor clearly names what is classified: the dollar value of the coin.  
  Proposed fix: Bitcoin coin'inin değer sınıfı (dolar cinsinden)<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F14** (major, segment 128): “Coin boyut sınıfı (dolar)” repeats the unclear heading in the accessible link label.  
  Proposed fix: Bağlantı: Bitcoin coin'inin değer sınıfı (dolar cinsinden)
- **F15** (major, segment 134): “100.000.000” and “10.000” change the literal contents of the inline formula, which must remain as in the English.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F16** (critical, segment 146): “10.000 sats ve üzerinde sayıldığında” can read as an eligibility cutoff on coin amounts rather than the rounding step. “Ana bulgunun yanında” replaces the headline with the main finding, and “Eğilim sürer” can claim the trend continued over time rather than that the finding about the trend still stands.  
  Proposed fix: &quot;Doların önde olduğu sonucu, ancak bitcoin cinsinden yuvarlaklık 10.000 sats veya daha büyük adımlarla ölçüldüğünde geçerlidir; 1.000 sats adımıyla elde edilen sonuç başlığın yanında belirtilir. Eğilime ilişkin bulgu geçerliliğini korur.&quot;
- **F17** (major, segment 153): “Coin sayısı bazında devir oranı” introduces “coin” in the entry heading without identifying Bitcoin.  
  Proposed fix: Tutar aralığına göre bitcoin coin'i sayısı üzerinden devir oranı<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F18** (major, segment 154): The accessible label repeats “coin” without identifying Bitcoin and needs to match the corrected heading.  
  Proposed fix: Bağlantı: Tutar aralığına göre bitcoin coin'i sayısı üzerinden devir oranı
- **F19** (major, segment 156): “Grubun elindeki coin sayısı” makes a size category sound like a holder. The comparison is with the number of coins in the category.  
  Proposed fix: Bir tutar grubunda bir yılda harcanan coin'lerin sayısı, o grupta bulunan coin'lerin sayısıyla karşılaştırılır.
- **F20** (critical, segment 158): “Sonuç yıllar üzerinden ortalaması alınır” explicitly averages the resulting ratios. The formula in segment 160 shows that the denominator is the across-year mean of the yearly average daily counts of unspent outputs. “Bandın … tuttuğu” also makes the category sound like a holder.  
  Proposed fix: Grupta yıl başına harcanan coin sayısı, o gruptaki harcanmamış coin'lerin günlük sayısının önce her yıl için, sonra yıllar üzerinden alınan ortalamasına bölünür.
- **F21** (critical, segment 164): “Bu yıllar boyunca” omits 2014–25, and “son dönemde daha az” can state an absolute drop instead of a narrowing difference.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 döneminde büyük bitcoin coin'lerinin harcanma oranı daha yüksekti, ancak son dönemde fark daraldı]
- **F22** (major, segment 198): “Tehlike oranı” suggests a danger measure or a ratio of hazards. Here a hazard is explicitly the spending rate for one age band; that is the quantity multiplied by the age mix in the protocol.  
  Proposed fix: Protokolden: &quot;sabit dağılım F (temel dağılım × bu çeyreğin yaş grubuna özgü harcanma oranları)&quot;, &quot;gözlenen A&quot; ve &quot;yalnızca yaşlanma M (bu çeyreğin yaş dağılımı × H)&quot; ile birlikte verilir; &quot;H, temel dönemin yaş grubuna özgü harcanma oranlarını gösterir ve temel yaş dağılımı da kullanılır&quot;. Yaş grubuna özgü harcanma oranı (hazard), tek bir yaş grubundaki coin'lerin harcanma oranıdır.
- **F23** (critical, segment 210): “Önemli olacak” turns a threshold for what would matter into a future statement. “O tarihte var olduğunu” also loses “by that date”: the timestamp establishes a latest date by which the plan existed, not the date the plan came into existence.  
  Proposed fix: Testler, tanımlar ve geçme-kalma kuralları, önem taşımak için gereken en küçük etki büyüklüğüyle birlikte, doğrulama testi yürütülmeden önce sabitlenir. Mümkün olduğunda, planın en geç o tarihte mevcut olduğunu gösteren bir kanıtı da Bitcoin'in herkese açık kaydına işleriz (zaman damgası).
- **F24** (critical, segment 235): “Beklediğimizden” replaces “we would expect” with an actual expectation. The comparison is with an expected benchmark, not with what the researchers in fact expected beforehand.  
  Proposed fix: İki haftalık dilimin son bloğuna yazılan zamanın, bekleyeceğimiz zamandan ne kadar daha geç olduğu.
- **F25** (major, segment 247): “Eşleştirilmiş oranlı sıfır modeller” sounds like generic ratios are being matched. Here the matched rates are currency exchange rates.  
  Proposed fix: Eşleştirilmiş kurlara dayalı sıfır modelleri (plasebo para birimleri)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F26** (major, segment 248): “Eşleştirilmiş oranlı sıfır modeller” repeats the generic-rate wording in the accessible link label.  
  Proposed fix: Bağlantı: Eşleştirilmiş kurlara dayalı sıfır modelleri (plasebo para birimleri)
- **F27** (major, segment 252): “16 eşleştirilmiş oranlı sıfır modeli” uses generic “oran” even though the parenthetical identifies the input as the currency's own exchange rate. The protocol wording should use the same term for these controls as the entry heading.  
  Proposed fix: &quot;Eşleştirilmiş kurlara dayalı 16 sıfır modeli (para biriminin kendi kuru × hiçbir yuvarlak sayının başka bir yuvarlak sayının yakınına düşmemesi için seçilen sabitler)&quot;
- **F28** (major, segment 256): The Turkish title “Bitcoin tutarları, yuvarlak dolar rakamlarıyla örtüşüyor mu?” omits the concrete example “like $50,” which remains only in the English link text.  
  Proposed fix: <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [Bitcoin tutarları, 50 dolar gibi yuvarlak dolar tutarlarıyla örtüşüyor mu?]
- **F29** (critical, segment 270): “Bu yıllar boyunca” omits 2014–25, and “son dönemde daha az” can state an absolute drop instead of a narrowing difference.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 döneminde büyük bitcoin coin'lerinin harcanma oranı daha yüksekti, ancak son dönemde fark daraldı]
- **F30** (major, segment 278): “Tüm madenciler toplanmış olarak” sounds as if the miners themselves are counted or summed. The measurements are pooled across miners.  
  Proposed fix: Blokları görürüz, arkalarındaki insanları değil. Madencilik çalışmalarımız, tüm madencilerin eklediği blokları bir arada ele alarak blokların eklenme hızını ve bloklara yazılan zamanları ölçer.
- **F31** (critical, segment 280): “Tek tek madencileri tanımlamaz” can mean that the studies do not describe or define individual miners. The limitation is that they do not identify them.  
  Proposed fix: Çalışmalarımız toplamları bildirir; tek tek madencilerin kimliğini belirlemez.
- **F32** (critical, segment 301): “Sats cinsinden tam binlik” can be read as exactly one thousand sats. The measure counts every exact whole-number multiple of one thousand sats.  
  Proposed fix: Tutarı bin sats'ın tam katı olan coin'lerin payı. Bir sat, bir bitcoin'in yüz milyonda biridir.
- **F33** (major, segment 305): “1.000 sats” changes the literal contents of the inline formula.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F34** (major, segment 319): “10.000 sats” changes the literal contents of the inline formula.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F35** (critical, segment 331): “1, 2, 2,5 veya 5 × 10ⁿ dolardan” can be parsed as multiplying only 5 by the power of ten. The target set uses powers of ten with each coefficient, as is also apparent from the $20 example in segment 329.  
  Proposed fix: Günün kapanış fiyatıyla hesaplanan değeri, 0,50 dolardan başlayan hedef tutarlardan birine en fazla yüzde 1 uzaklıktaysa coin yuvarlak sayılır. Hedef tutarlar, 1, 2, 2,5 ve 5 katsayılarının her birinin 10ⁿ ile çarpılmasıyla elde edilen dolar tutarlarıdır. Rastlantı payını yaklaşık olarak hesaplamak için, hedef tutarlardan yüzde 3–5 uzakta kalan coin'lerin payının yarısını çıkarırız. 0,50 doların altındaki coin'ler toplama dahildir, ancak hiçbir zaman yuvarlak sayılmaz.
- **F36** (critical, segment 372): “Bu yıllar boyunca” omits 2014–25, and “son dönemde daha az” can state an absolute drop instead of a narrowing difference.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 döneminde büyük bitcoin coin'lerinin harcanma oranı daha yüksekti, ancak son dönemde fark daraldı]
- **F37** (critical, segment 382): “Eşiği sonradan belirtir” leaves open what the threshold is stated after. The limitation is specifically that some older protocols state it after the test, rather than setting it in advance.  
  Proposed fix: Eşik, neyin önemli sayıldığına ilişkin bir yargıdır. Bazı eski protokoller eşiği ancak test yapıldıktan sonra belirtir ve bunu açıkça bildirir.
- **F38** (major, segment 387): “Mevcut coinler” leaves Bitcoin unnamed in the heading, and “sayıya göre” does not make clear which count the measure uses.  
  Proposed fix: Mevcut bitcoin coin'lerinin harcanma oranı (adet üzerinden)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F39** (major, segment 388): The accessible label repeats “mevcut coinler” without identifying Bitcoin and does not specify what is counted.  
  Proposed fix: Bağlantı: Mevcut bitcoin coin'lerinin harcanma oranı (adet üzerinden)
- **F40** (major, segment 401): “Değere göre” can be read as dollar value, which this glossary uses in other measures. This rate is weighted by the amount of bitcoin in the existing coins. The heading also uses “coin” without naming Bitcoin.  
  Proposed fix: Mevcut coin'lerin harcanma oranı (bitcoin miktarı üzerinden)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F41** (major, segment 402): The accessible label repeats the ambiguous “değere göre” and omits Bitcoin.  
  Proposed fix: Bağlantı: Mevcut coin'lerin harcanma oranı (bitcoin miktarı üzerinden)
- **F42** (critical, segment 406): “Harcanacağı” makes the annualized example sound like a future outcome. The English describes what would be spent if the measured pace continued for a year.  
  Proposed fix: 0,4 değeri şu anlama gelir: Harcanma hızı bir yıl boyunca aynı kalsaydı, bu coin'lerdeki bitcoin miktarının yüzde 40'ı harcanırdı.
- **F43** (major, segment 415): “Çözülemedi” suggests an unsuccessful attempt to solve something rather than a result left unsettled by the evidence. It also replaces the fixed label “netleşmedi.”  
  Proposed fix: Desteklendi, netleşmedi ve dışlandı<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F44** (major, segment 416): The accessible label repeats “çözülemedi” instead of the fixed result label.  
  Proposed fix: Bağlantı: Desteklendi, netleşmedi ve dışlandı
- **F45** (critical, segment 418): “Karar veremedik” can mean that the reviewers did not reach a decision. “Could not tell” says the evidence did not allow an answer.  
  Proposed fix: Bir test sonucu için sade etiketler: testimizi geçti, verilerden ne olduğunu söyleyemedik ya da önemli sayılamayacak kadar küçük kaldı.
- **F46** (major, segment 420): “Çözülemedi” uses the wrong label for the class in which the data cannot settle the question.  
  Proposed fix: Netleşmedi:
- **F47** (major, segment 422): “Çözülemedi” repeats the wrong class label in the limitation that distinguishes unsettled evidence from no effect.  
  Proposed fix: &quot;Netleşmedi&quot;, etki olmadığı anlamına gelmez. Verilerden etki hakkında bir sonuca varamadığımız anlamına gelir.
- **F48** (major, segment 445): “O yüzdelik dilimdeki ücret oranı” can mean a rate drawn from inside a percentile band. The procedure takes a specific percentile value from each block and then takes the median of those values.  
  Proposed fix: Bir zorluk dönemi ve seçilen yüzdelik değer (10., 50. veya 90.) için, dönemde en az iki işlem içeren her bloktaki ücret oranlarının o yüzdelik değeri alınır. Sonra bloklardan elde edilen bu değerlerin ortancası hesaplanır. Ücret oranları, blok alanının bir birimi olan sanal bayt başına sats cinsindendir.
- **F49** (major, segment 458): “Grubun elindeki” and “elindekinin on katını harcadığı” turn a size category into a holder and spender. The 10 compares two amounts of bitcoin, not the activity of an entity.  
  Proposed fix: Bir tutar grubundaki coin'lerden bir yılda harcanan bitcoin miktarı, o grupta bulunan bitcoin miktarına bölünür. Oranın 10 olması, yıl içinde harcanan bitcoin miktarının gruptaki bitcoin miktarının on katı olduğu anlamına gelir.
- **F50** (major, segment 460): “Bandın … tuttuğu” and “bandın … harcadığı” attribute holding and spending to a size category. The numerator measures sats spent from the category; the denominator measures the average daily stock in the category.  
  Proposed fix: Banttaki coin'lerden bir yılda harcanan sats miktarı, bantta bulunan günlük ortalama sats miktarına bölünür. Devir oranının 10 olması, bir yılda harcanan sats miktarının bu günlük ortalamanın on katı olduğu anlamına gelir. Bu, her coin'in on kez taşındığı anlamına gelmez.
- **F51** (critical, segment 466): “Bu yıllar boyunca” omits 2014–25, and “son dönemde daha az” can state an absolute drop instead of a narrowing difference.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 döneminde büyük bitcoin coin'lerinin harcanma oranı daha yüksekti, ancak son dönemde fark daraldı]

## Could not verify

- The linked Turkish studies and protocols were not supplied, so exact matches to their published headings and quoted labels could not be checked. This includes “Sayfa için kural” in segment 110, “Sonuç nasıl sınıflandırılır” in segment 146, and “Methods and full results” and “Araştırma sonucu” in segment 291.

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several entries change what is counted, what a ratio compares, or how certain a claim is. The formulas in inline code must also match the English exactly.

- **F52** (major, segment 193): “Bulunan pay” does not say that the denominator is the group's share of all bitcoin held. The heading also omits Bitcoin and uses “boyut” without making clear that size means monetary value.  
  Proposed fix: Bitcoin coin'lerinin tutarına göre: ücret payının elde tutulan toplam bitcoin içindeki paya oranı
- **F53** (major, segment 194): The accessible label repeats “bulunan pay,” leaving the denominator unclear, and does not identify Bitcoin.  
  Proposed fix: Bağlantı: Bitcoin coin'lerinin tutarına göre: ücret payının elde tutulan toplam bitcoin içindeki paya oranı
- **F54** (critical, segment 196): “Beklersiniz” strengthens “you might expect,” and “coin ... tutuyorsa” makes the coins act as holders. “Kaç kat fazlası” also risks implying an increment rather than the ratio itself.  
  Proposed fix: Bir coin grubunda her 100 bitcoin'in 1'i bulunuyorsa, toplam ücret tutarının da her 100 biriminden 1'inin bu gruba düşmesi beklenebilir. Bu oran, gruba düşen ücret payının beklenen payın kaç katı olduğunu gösterir: 100, beklenen payın 100 katı demektir.
- **F55** (critical, segment 198): “Bitcoin'in tamamı içinde bulunduğu pay” obscures the denominator, and “Bulunan değer ... sayılır” reads as counting a value that was found, not measuring the amount held at each block end.  
  Proposed fix: Her takvim yılı için: değeri 0,01 bitcoin'in altında olan coin'lere atanan işlem ücretlerinin o yılın toplam işlem ücretleri içindeki payı, bu coin'lerde bulunan bitcoin miktarının elde tutulan toplam bitcoin miktarı içindeki payına bölünür. Her işlemin ücreti, o işlemde harcanan coin'lere değerleriyle orantılı olarak paylaştırılır. Coin'lerde bulunan bitcoin miktarı her bloğun sonunda ölçülür ve yıl için ortalaması alınır.
- **F56** (major, segment 200): Both instances of “0.01” were changed to “0,01” inside inline code, which must be kept verbatim.  
  Proposed fix: <code class="f">R = (fees assigned to coins under 0.01 BTC ÷ all fees) ÷ (time-weighted value held in coins under 0.01 BTC ÷ all value held)</code>
- **F57** (critical, segment 202): “Bir coin sahip değildir” reads as “a coin does not have [something],” not “a coin is not an owner.” “Bulunma tarafı ... beklemeyi sayar” suggests counting waiting rather than measuring the value in coins while they are unspent.  
  Proposed fix: Bir coin, onu elinde tutan kişi ya da kuruluş değildir; ücret ise işleme aittir. Oranın ücret tarafı harcanan coin'lere atanan ücretleri, diğer tarafı ise harcanmadan duran coin'lerdeki bitcoin miktarını esas alır. Dolayısıyla bu oran kişi başına düşen bir ücret faturası değildir.
- **F58** (major, segment 204): “Değerlerine kıyasla çok daha fazla ücret taşıyor” can be read as saying that the fees exceed the coins' value, rather than that their share of fees is much larger than their share of bitcoin.  
  Proposed fix: [Bitcoin'de düşük tutarlı coin'lere düşen ücret payı, bu coin'lerin toplam bitcoin içindeki payından çok daha yüksektir]
- **F59** (major, segment 312): “Görünen çoklu imza” suggests multisig that is generally visible, not a multisig lock that has been revealed. The heading also does not name Bitcoin or make clear that the groups are based on value.  
  Proposed fix: Bitcoin coin'lerinin tutarına göre: çoklu imza kilidi açığa çıkanların payı
- **F60** (major, segment 313): The accessible label repeats “görünen çoklu imza” rather than identifying revealed multisig locks, and does not name Bitcoin.  
  Proposed fix: Bağlantı: Bitcoin coin'lerinin tutarına göre: çoklu imza kilidi açığa çıkanların payı
- **F61** (major, segment 315): “Boyut grubu” does not identify the grouping as monetary, and “kilidi birden fazla anahtar belirten coin'ler” obscures that the keys are named in the lock.  
  Proposed fix: Bir tutar grubunda tek başına harcanan coin'lerden, kilidinde birden fazla anahtar belirtilenlerin payı. Kilit, bir coin'in harcanabilmesi için karşılanması gereken kuraldır.
- **F62** (critical, segment 317): “Görünen kilit” drops the requirement that the lock be revealed. “Tek coin'lik harcamalar” can also be read as spends worth one coin, rather than cases in which exactly one coin was spent.  
  Proposed fix: Her dönem ve tutar aralığı için: yalnızca bir coin'in harcandığı durumlar arasında, açığa çıkan kilidin çalışmanın dondurulmuş sınıflandırıcısı tarafından çoklu imza (2-of-2, 2-of-3 ya da başka bir m-of-n düzeni) olarak sınıflandırıldığı durumların payı. Aralıklar, coin'in bitcoin cinsinden değerine göre belirlenir: 0,01'in altı, 0,01 ile 0,1 arası, 0,1 ile 1 arası, 1 ile 10 arası, 10 ile 100 arası ve 100 ya da daha fazla. Her harcama bir kez sayılır.
- **F63** (critical, segment 321): “Bu en çok 2023–2025 arasında olmuştur” asserts that Taproot hid the most multisig spends in that period. The English leaves the period under the qualification “can hide.”  
  Proposed fix: Taproot, özellikle 2023–2025 döneminde, çoklu imzalı harcamaları gizleyebilir.
- **F64** (critical, segment 321): “Bir coin bir varlık değildir” says a coin is not an asset. The limitation is that one coin does not represent a holder's holdings.  
  Proposed fix: Bir coin, birinin elinde tuttuğu toplam bitcoin miktarıyla aynı şey değildir; ayrıca yalnızca harcanmış coin'ler görülür.
- **F65** (major, segment 326): “Bir para biriminde yuvarlak” does not name a monetary amount, and “rastlantı çıkarıldıktan sonra” does not say that the expected chance contribution is what gets subtracted.  
  Proposed fix: Bir para biriminde yuvarlak tutara yakınlık (rastlantıyla beklenen pay çıkarıldıktan sonra)
- **F66** (major, segment 327): The accessible label repeats “yuvarlak” without identifying a monetary amount and describes subtracting chance itself rather than the share expected by chance.  
  Proposed fix: Bağlantı: Bir para biriminde yuvarlak tutara yakınlık (rastlantıyla beklenen pay çıkarıldıktan sonra)
- **F67** (critical, segment 331): “%1 yakınında” does not clearly state the inclusive tolerance. “Uygun tüm coin'lerin payı olarak” makes the result sound like the share represented by eligible coins, rather than the net count divided by the number of eligible coins.  
  Proposed fix: Bir para birimi ve tutar grupları için: günün fiyatına göre değeri yuvarlak bir tutardan (1, 2, 2,5 ya da 5 × 10ⁿ birim) en fazla %1 sapan coin'ler sayılır. Bu sayıdan rastlantıyla beklenen coin sayısı çıkarılır ve fark, ölçüme uygun tüm coin'lerin sayısına bölünür. Dolar dışındaki para birimlerinde, değeri dolar cinsinden yuvarlak bir tutara ya da 0,001 bitcoin'in yuvarlak bir katına yakın olan coin'ler önce ayrı tutulur.
- **F68** (major, segment 335): “Dolara benzeyenler” sounds like things that resemble dollars, not coins whose dollar value is close to a round amount. “Rastlantı tahmini” also obscures that the estimate is the number expected by chance.  
  Proposed fix: Ödemeler değil, coin'ler söz konusudur. Ölçülen, rastlantıyla beklenen sayının üzerindeki net fazlalıktır; tek tek belirlediğimiz coin'lerin sayısı değildir. Dolar cinsinden yuvarlak bir tutara yakın coin'ler ayrı tutulunca her para birimi için incelenen aralığın bir bölümü dışarıda kalır. Rastlantıyla beklenen sayı hesaplanırken bu durum hesaba katılır.
- **F69** (major, segment 393): “Eklenmesi içerdiğinden daha pahalı” leaves unstated what the coin contains and what it costs more than. The heading does not identify the coins as Bitcoin coins.  
  Proposed fix: Bir işleme ekleme maliyeti, içerdiği bitcoin'in değerini aşan coin'lerin payı
- **F70** (major, segment 394): The accessible label repeats the incomplete cost comparison in “içerdiğinden daha pahalı” and does not identify Bitcoin.  
  Proposed fix: Bağlantı: Bir işleme ekleme maliyeti, içerdiği bitcoin'in değerini aşan coin'lerin payı
- **F71** (critical, segment 396): “Ücretini ... en fazla karşılayan” does not state that value must be less than or equal to the fee. “Bir bloktaki ... küme” can sound like outputs from that block alone, and “bu çizgiyi yeni aşan” can imply crossing above the fee rather than newly meeting the stated condition.  
  Proposed fix: Her imza türü ve ücret oranı için, değeri o türden bir girdiyi bir işleme eklemenin ücretine eşit veya bu ücretten düşük olan coin'lerin payı hesaplanır. Ekleme ücreti, ücret oranının girdinin sanal boyutuyla çarpılmasıyla bulunur. Hesaplama, belirli bir blok itibarıyla mevcut olan harcanmamış çıktı kümesine dayanır ve her coin için maliyet tek bir sabit ücret oranıyla hesaplanır. Ayrıca bu coin'lerde bulunan bitcoin miktarının toplam bitcoin miktarı içindeki payı ve tüm coin'ler için maliyet Taproot türüne göre ya da her coin'in kendi mevcut türüne göre hesaplandığındaki duruma kıyasla bu koşulu yeni karşılayan coin'lerin payı verilir.
- **F72** (critical, segment 398): The repeated definition has the same errors: “en fazla karşılayan” obscures the inclusive upper bound, “bir bloktaki” obscures the snapshot, and “bu çizgiyi yeni aşan” can reverse which side of the threshold is counted.  
  Proposed fix: Her imza türü ve ücret oranı için, değeri o türden bir girdiyi bir işleme eklemenin ücretine eşit veya bu ücretten düşük olan coin'lerin payı hesaplanır. Ekleme ücreti, ücret oranının girdinin sanal boyutuyla çarpılmasıyla bulunur. Hesaplama, belirli bir blok itibarıyla mevcut olan harcanmamış çıktı kümesine dayanır ve her coin için maliyet tek bir sabit ücret oranıyla hesaplanır. Ayrıca bu coin'lerde bulunan bitcoin miktarının toplam bitcoin miktarı içindeki payı ve tüm coin'ler için maliyet Taproot türüne göre ya da her coin'in kendi mevcut türüne göre hesaplandığındaki duruma kıyasla bu koşulu yeni karşılayan coin'lerin payı verilir.
- **F73** (major, segment 400): The formula and its parenthetical explanation were translated inside inline code, which must be preserved verbatim.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F74** (critical, segment 402): “Sabit ücret fiyatı” can be read as a fixed total fee rather than one fixed fee rate. “Coin bir sahip değildir” does not clearly distinguish a coin from its owner.  
  Proposed fix: Bir coin'i tek başına harcamanın maliyeti değil, bir girdi daha eklemenin marjinal maliyeti ölçülür. Tek bir sabit ücret oranı, taslak imza boyutları ve varsayılan bir harcama düzeni kullanılır. Bir coin, onu elinde tutan kişi ya da kuruluş değildir.
- **F75** (major, segment 410): “Ana sayılarımızda bunlar kullanılır” is unclear about what is used: it can point to the amounts rather than to transactions that create one or two amounts.  
  Proposed fix: Yuvarlak tutarlara ilişkin başlıca sonuçlarımızı hesaplarken bu işlemleri kullanırız.
- **F76** (major, segment 419): “Altı onay yığılması” can mean that confirmations themselves accumulate. The measure concerns a concentration of Bitcoin coin spends around six confirmations.  
  Proposed fix: Altı onay civarında Bitcoin coin'lerinin harcanmasındaki yoğunlaşma
- **F77** (major, segment 420): The accessible label repeats “altı onay yığılması,” which does not identify what is concentrated.  
  Proposed fix: Bağlantı: Altı onay civarında Bitcoin coin'lerinin harcanmasındaki yoğunlaşma
- **F78** (critical, segment 422): “Ne kadar fazla harcandığı” can mean how much bitcoin was spent, rather than how many more coins were spent. “İki yandaki yaşlar” also fails to identify the comparison as one based on neighboring ages measured in blocks.  
  Proposed fix: Oluşturulduktan altı ya da yedi blok sonra harcanan coin'lerin sayısının, komşu blok yaşlarına göre beklenen sayıyı ne kadar aştığı; fark yüzde puan olarak ifade edilir.
- **F79** (critical, segment 424): “Harcamaların ... sayılara göre fazlası” does not clearly say that the observed quantity is also a count. The calculation compares numbers of coins spent, not amounts of bitcoin or costs.  
  Proposed fix: Her yıl ya da ay için, oluşturulduktan altı veya yedi blok sonra harcanan coin'lerin sayısının, beş ve sekiz blok sonraki harcanma sayılarına göre beklenen değeri ne kadar aştığı hesaplanır. Bundan 4, 9, 10 ve 11 blokluk plasebo yaşlarında aynı şekilde ölçülen fazlalık çıkarılır. Plasebo yaş, harcanmaların yoğunlaşmasının beklenmediği blok yaşıdır.
- **F80** (major, segment 428): “Temel çizgi” can be mistaken for a line on a chart rather than the reference used to estimate expected spends. “3 ile 4 puan” does not carry through the measure's percentage-point unit, and “otomatik harcayıcı” obscures the possibility that a single system moving coins at scale can produce the pattern.  
  Proposed fix: Ölçülen, harcanma olaylarıdır; harcama kararları değil. Sonuç, beklenen harcanma sayısının nasıl hesaplandığına bağlıdır: ikinci bir referans hesabı 2022–2025 döneminde 3 ila 4 yüzde puan daha düşük bir değer verir. Tek bir büyük ölçekli otomatik harcama sistemi yoğunlaşma yaratabilir. Bir coin'in değeri, ödeme tutarı demek değildir.
- **F81** (major, segment 448): “Dört dolar büyüklüğü grubundan” can initially be read as referring to four dollars. The four groups are ranges defined by dollar value.  
  Proposed fix: Yuvarlak bir tutarın, günün kapanışındaki dolar değerine göre dolar cinsinden dört tutar aralığından hangisine girdiğini gösterir: $3.000'ın altı, $3.000 ile $10.000 arası, $10.000 ile $30.000 arası veya $30.000 ve üzeri. Örneğin $5.000 ikinci gruptadır.
- **F82** (major, segment 452): The thousands separators were localized inside inline code, which must match the English verbatim.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F83** (critical, segment 454): “%1'e kadar farklı olabilir” presents the difference as a possibility rather than directly stating that the difference between the two values is bounded by 1%.  
  Proposed fix: Sayılan yuvarlak tutar ile her çıktının kendi değeri arasındaki fark en fazla %1'dir; bu nedenle oranın iki tarafı birebir aynı değildir.
- **F84** (major, segment 527): “Ucuz uçta, ortada veya pahalı uçta” is a literal rendering that does not clearly identify the low, middle and high levels as levels of the price for block space.  
  Proposed fix: İki haftalık dönemde Bitcoin bloklarında yerin düşük, orta ya da yüksek fiyat düzeyinde tipik olarak kaça mal olduğu.
- **F85** (major, segment 533): “Blok alanı üzerindeki kesim noktaları” sounds like physical cut points in a block. “Daha fazla sayılır” does not explain that a transaction receives more weight because it occupies more space.  
  Proposed fix: Gösterilen, blok alanı için teklif edilen ücret oranlarıdır; herhangi bir kullanıcının ödediği toplam tutar değildir. Düşük ve yüksek ücret düzeylerini belirleyen eşikler, işlemlerin kapladığı blok alanına göre hesaplanır. Bu nedenle blokta daha fazla yer kaplayan bir işlem, daha az yer kaplayana göre hesaplamada daha fazla ağırlık taşır.

## Minimal-diff review, 2026-12-28

Segments [69, 102, 146, 164, 193, 194, 196, 198, 202, 204, 224, 249, 270, 284, 294, 314, 317, 321, 326, 327, 331, 335, 337, 343, 396, 398, 402, 421, 422, 424, 428, 442, 454, 456, 459, 466, 490, 499, 500, 504, 506, 550] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. Five translated study titles omit the study period, and several glossary entries obscure what was counted, where a threshold applies, or what the evidence can establish.

- **F86** (critical, segment 102): The Turkish title omits “In 2014–25,” leaving the finding without its study period when read on its own.  
  Proposed fix: Replace the bracketed title with [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak son dönemde sıklık farkı azaldı].
- **F87** (critical, segment 146): “Bitcoin yuvarlaması 10.000 sats ve üzerinde sayıldığında” can be read as a minimum coin value rather than the step used to count round bitcoin amounts. “Başlık sonucunun yanında” also shifts the disclosure from next to the headline to next to the headline finding.  
  Proposed fix: Replace the quoted consequence with &quot;Doların önde olduğu sonucu, yalnızca bitcoin cinsinden yuvarlak tutarlar 10.000 sats veya daha büyük bir adım esas alınarak sayıldığında geçerlidir; 1.000 sats sonucu başlığın yanında belirtilir. Eğilim geçerliliğini korur.&quot;
- **F88** (critical, segment 164): The Turkish title omits “In 2014–25,” leaving the finding without its study period when read on its own.  
  Proposed fix: Replace the bracketed title with [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak son dönemde sıklık farkı azaldı].
- **F89** (major, segment 193): “Ücret payının elde tutulan toplam bitcoin içindeki paya oranı” leaves it unclear in the standalone heading whose share of held bitcoin forms the denominator. Both shares are for the same coin-size group.  
  Proposed fix: Bitcoin coin'lerinin tutarına göre: her grubun toplam ücretlerdeki payının, elde tutulan toplam bitcoin içindeki payına oranı<a class="perm" href="#fee-share-to-held-share-ratio" aria-label="Link to Fee share to held share, by coin size">#</a>
- **F90** (major, segment 194): The link label repeats “ücret payının elde tutulan toplam bitcoin içindeki paya oranı” without making clear that both shares are for the same coin-size group.  
  Proposed fix: Bağlantı: Bitcoin coin'lerinin tutarına göre: her grubun toplam ücretlerdeki payının, elde tutulan toplam bitcoin içindeki payına oranı
- **F91** (critical, segment 224): “Önemli sayılabilecek” means “could be considered important.” The English refers to the agreed minimum effect that would matter, not one that might qualify as important.  
  Proposed fix: Testler, tanımlar ve geçti/kaldı kuralları, önemli olan en küçük etkiyle birlikte doğrulama çalıştırmasından önce sabitlenir.
- **F92** (major, segment 249): “Son bloğundaki zaman” does not clearly identify the time recorded on the block and can be mistaken for when the block actually arrived.  
  Proposed fix: İki haftalık dönemin son bloğuna yazılan zamanın beklenenden ne kadar geç olduğu.
- **F93** (critical, segment 284): The Turkish title omits “In 2014–25,” leaving the finding without its study period when read on its own.  
  Proposed fix: Replace the bracketed title with [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak son dönemde sıklık farkı azaldı].
- **F94** (major, segment 314): “Harcama · Kayıt” can read as an expenditure record. Here “Spending” labels on-chain coin spends, and “Registry” refers to the measurement registry.  
  Proposed fix: Coin'lerin harcanması · Ölçüm kaydı <a href="/methods/measures/#revealed-multisig-share-by-coin-size">sürüm 1</a>, 22 Aralık 2026
- **F95** (major, segment 317): “Her harcama bir kez sayılır” can be read as counting purchases or expenditures. The count is of on-chain coin spends.  
  Proposed fix: Her harcanma olayı bir kez sayılır.
- **F96** (critical, segment 321): “Özellikle 2023–2025 döneminde” means “especially in 2023–2025” and drops “most.” The English is ambiguous about whether most spends in that period could be hidden or whether most of the potentially hidden spends fall in that period. “Çoklu imzalı harcamalar” can also be read as expenditures rather than on-chain spends.  
  Proposed fix: If most spends in that period could be hidden: “Taproot, 2023–2025 döneminde çoklu imzayla harcanan coin'lerin çoğunu gizleyebilir.” If most of the potentially hidden spends fall in that period: “Taproot, çoklu imzayla harcanan coin'leri gizleyebilir; gizleyebildiği bu harcanma olaylarının çoğu 2023–2025 dönemindedir.”
- **F97** (major, segment 326): “Yuvarlak tutara yakınlık” reads as a measure of how close amounts are. The measure is a share of coins that qualify as near a round amount, after subtracting the share expected by chance.  
  Proposed fix: Bir para biriminde yuvarlak tutarlara yakın bitcoin coin'lerinin payı (rastlantıyla beklenen pay çıkarıldıktan sonra)<a class="perm" href="#round-in-currency-net" aria-label="Link to Round in a currency (net of chance)">#</a>
- **F98** (major, segment 327): “Yuvarlak tutara yakınlık” repeats the heading’s ambiguity: the measure is a share of coins, not a distance from a round amount.  
  Proposed fix: Bağlantı: Bir para biriminde yuvarlak tutarlara yakın bitcoin coin'lerinin payı (rastlantıyla beklenen pay çıkarıldıktan sonra)
- **F99** (critical, segment 343): “Tam sayıda bin sats” does not clearly express that the amount must be an exact multiple of one thousand sats.  
  Proposed fix: Tutarı bin sats'ın tam katı olan coin'lerin payı. Bir sat, bir bitcoin'in yüz milyonda biridir.
- **F100** (critical, segment 398): “Ücretini … en fazla karşılayan” obscures the at-or-below cutoff, while “bu çizgiyi yeni aşan” can imply moving above it. “İçerdiği toplam bitcoin payı” leaves the denominator unstated, and “fiyatlanır” can suggest repricing the coins rather than calculating their input costs.  
  Proposed fix: Her imza türü ve ücret oranı için, değeri o türden bir girdiyi bir işleme eklemenin ücretine eşit veya bu ücretten düşük olan coin'lerin payı hesaplanır. Ekleme ücreti, ücret oranının girdinin sanal boyutuyla çarpılmasıyla bulunur. Hesaplama, belirli bir blok itibarıyla mevcut olan harcanmamış çıktı kümesine dayanır ve her coin için maliyet tek bir sabit ücret oranıyla hesaplanır. Ayrıca bu coin'lerde bulunan bitcoin miktarının toplam bitcoin miktarı içindeki payı ve tüm coin'ler için maliyet Taproot türüne göre ya da her coin'in kendi mevcut türüne göre hesaplandığındaki duruma kıyasla bu koşulu yeni karşılayan coin'lerin payı verilir.
- **F101** (major, segment 402): “Varsayılan bir harcama düzeni” can mean an assumed spending pattern. The limitation concerns the assumed structure of the transaction used to spend the coin.  
  Proposed fix: Tek bir sabit ücret oranı, taslak imza boyutları ve coin'in harcandığı işlem için varsayılan bir yapı kullanılır.
- **F102** (major, segment 421): “Harcama · Kayıt” can read as an expenditure record rather than the on-chain coin-spending category and a link to the measurement registry.  
  Proposed fix: Coin'lerin harcanması · Ölçüm kaydı <a href="/methods/measures/#six-confirmation-bunching">sürüm 1</a>, 21 Aralık 2026
- **F103** (major, segment 422): “Komşu blok yaşları” suggests the ages of the blocks. The benchmark comes from counts of coins spent at neighboring coin ages, measured in blocks since creation.  
  Proposed fix: Oluşturulduktan altı ya da yedi blok sonra harcanan coin'lerin sayısının, bu yaşların hemen öncesindeki ve sonrasındaki harcanma sayılarından beklenen değeri ne kadar aştığı; fark yüzde puan olarak ifade edilir.
- **F104** (major, segment 424): “Plasebo yaş … blok yaşıdır” makes the age sound like an attribute of a block rather than a coin’s age measured in blocks. The next sentence repeats the definition with different terminology.  
  Proposed fix: Replace the last two sentences with: “Plasebo yaş, coin'lerin harcanmasında yoğunlaşma beklenmeyen bir yaştır.”
- **F105** (critical, segment 442): The Turkish title omits “In 2014–25,” leaving the finding without its study period when read on its own.  
  Proposed fix: Replace the bracketed title with [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak son dönemde sıklık farkı azaldı].
- **F106** (critical, segment 550): The Turkish title omits “In 2014–25,” leaving the finding without its study period when read on its own.  
  Proposed fix: Replace the bracketed title with [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak son dönemde sıklık farkı azaldı].

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 442] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The heading merges two separately calculated measures, the methods text obscures which outputs and pairs are counted, and the baseline note gives the numerical comparison a more specific meaning and unit than the English supplies.

- **F107** (critical, segment 180): “Dolar değerini ve bitcoin miktarını koruyan” describes one group that keeps both values, rather than separate dollar and bitcoin measures. “Tutarlardaki fazlalık” also makes the excess sound like extra bitcoin rather than a difference between rates.  
  Proposed fix: Fiyat dalgalanmalarında tekrarlanan tutarlar: dolar değeri ve bitcoin miktarı için ayrı ayrı hesaplanan yaklaşık sabit kalma oranlarının rastlantı düzeyinden farkı<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F108** (critical, segment 181): The accessible label repeats “dolar değerini ve bitcoin miktarını koruyan,” making the two measures sound like a single condition, and “tutarlardaki fazlalık” does not identify the excess as a difference between rates.  
  Proposed fix: Bağlantı: Fiyat dalgalanmalarında tekrarlanan tutarlar: dolar değeri ve bitcoin miktarı için ayrı ayrı hesaplanan yaklaşık sabit kalma oranlarının rastlantı düzeyinden farkı
- **F109** (major, segment 183): “Aynı alıcı betiğe yinelenen seriler” does not clearly say that the outputs in a series share the same receiving script, and it replaces the fixed term “script.” “Ardışık sayılan çıktı çiftleri” can be read as pairs deemed consecutive, rather than consecutive pairs formed from the outputs included in the count.  
  Proposed fix: Aynı alıcı script'in tekrarlandığı çıktı serilerinde (tutarı 1.000 sats'ın üzerinde olan ve kayan bir kurala göre aralarında en az yedi gün bulunan 4 ila 500 çıktı sayıma alınır; fiyat sakinken sats cinsinden tutarlar neredeyse hiç değişmez: fiyatın %5'ten az değiştiği en az iki çiftte tutarın mutlak logaritmik değişiminin medyanı en fazla 0,02'dir), sayıma alınan çıktılardan ardışık çiftler oluşturulur. Bu çiftlerden, iki çıktı arasında günlük BTC/USD kapanış fiyatının %20 veya daha fazla yükseldiği ya da %16,67 veya daha fazla düştüğü çiftler seçilir (|Δlog p| ≥ log 1,2).
- **F110** (major, segment 185): The repeated opening “Aynı alıcı betiğe yinelenen seriler” obscures what shares the receiving script and replaces the fixed term “script.” “Ardışık sayılan çıktı çiftleri” obscures that consecutiveness is assessed among outputs already included in the count.  
  Proposed fix: Replace the opening through the first formula with: Aynı alıcı script'in tekrarlandığı çıktı serilerinde (tutarı 1.000 sats'ın üzerinde olan ve kayan bir kurala göre aralarında en az yedi gün bulunan 4 ila 500 çıktı sayıma alınır; fiyat sakinken sats cinsinden tutarlar neredeyse hiç değişmez: fiyatın %5'ten az değiştiği en az iki çiftte tutarın mutlak logaritmik değişiminin medyanı en fazla 0,02'dir), sayıma alınan çıktılardan ardışık çiftler oluşturulur. Bu çiftlerden, iki çıktı arasında günlük BTC/USD kapanış fiyatının %20 veya daha fazla yükseldiği ya da %16,67 veya daha fazla düştüğü çiftler seçilir (|Δlog p| ≥ log 1,2).
- **F111** (major, segment 185): “Sats tutarı %0,5 içinde” and “USD değeri %2 içinde” do not clearly attach the percentages to the change between the two outputs in each pair.  
  Proposed fix: Bitcoin tarafı: bu çiftler arasında sats cinsinden tutarı en fazla %0,5 değişenlerin payı. Dolar tarafı: geri kalan çiftler arasında USD cinsinden değeri en fazla %2 değişenlerin payı.
- **F112** (critical, segment 185): “Dalgalanma grubundaki tabakanın çiftleri” makes the stratum sound as if it sits inside the price-move group, instead of being defined jointly by all four criteria. “Dalgalanma çiftlerinin yüzde puanı” can be read as referring to pairs of price movements rather than the qualifying output pairs.  
  Proposed fix: Fiyat değişimleri; takvim yılı, seri yaşı, iki çıktı arasındaki süre ve fiyat değişiminin büyüklük grubu aynı olan çıktı çiftleri arasında karıştırılır. Bu büyüklükteki tüm fiyat değişimleri tek bir grupta yer alır. Her paydan, 100 permütasyonda aynı pay için elde edilen ortalama (rastlantı düzeyi) çıkarılır. Sonuçlar, bu büyüklükte fiyat değişimi görülen çıktı çiftleri üzerinden yüzde puan olarak verilir.
- **F113** (major, segment 187): The inline code was changed: “share,” “mean_perm,” “price,” the percentage notation, and the parenthetical check order were rewritten inside the code element. The brief requires its contents to remain unchanged.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F114** (major, segment 189): “Alıcı betikler … bir betik” replaces the fixed term “script,” breaking the terminology link to the definition of the series.  
  Proposed fix: Alıcı script'ler kişi değildir: bir script bir borsaya, bir hizmete ya da otomatik bir sisteme ait olabilir.
- **F115** (major, segment 189): “Hiçbir şeyin değiştirmediği tutarlar” frames the limitation in terms of what caused a change. The point is that the bitcoin side includes amounts that did not change at all.  
  Proposed fix: Bitcoin tarafı, hiç değişmeyen tutarları da içerir.
- **F116** (critical, segment 442): “Beklenen harcanma sayısının nasıl hesaplandığına” adds a specific definition of the baseline that the excerpt does not give. “3 ila 4 yüzde puan daha düşük bir değer verir” also specifies percentage points where the English says only “points” and can make the difference sound like a change in the expected spend count.  
  Proposed fix: Sonuç, kullanılan referansa bağlıdır: 2022–2025 döneminde ikinci referans 3 ila 4 puan daha düşüktür.
