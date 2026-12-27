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
