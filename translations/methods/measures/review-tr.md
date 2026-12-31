# Translation review: /tr/methods/measures/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c8e5c7b236c679154ba3963eb64f9b922856b596264afe6751aee77e8d8a3592`; 32575 tokens in, 20452 out; about $0.13.

## Verdict

Publish only after the fixes below. The Turkish changes several eligibility rules, obscures what some measures count or divide, and misstates some comparisons and limitations. Several translated study titles also omit scope or weaken a conditional.

## Findings

- **F1** (major, segment 1): “Bitcoin ölçüleri” can read as units of Bitcoin rather than measures used in research. The page title needs to make that distinction on its own.  
  Proposed fix: Bitcoin çalışmalarında kullanılan ölçütler
- **F2** (major, segment 2): “Ölçüler” and “sürümlü tanımlar” leave the standalone description unclear about what is catalogued and what is versioned.  
  Proposed fix: Bitcoin çalışmalarımızda kullandığımız ölçütler: her ölçütün değişmeyen adı, sürümlere göre tanımları ve kullanıldığı çalışmalar.
- **F3** (major, segment 3): “Bitcoin ölçüleri” labels the page as if it were about units of Bitcoin rather than research measures.  
  Proposed fix: Bitcoin çalışmalarında kullanılan ölçütler
- **F4** (major, segment 6): “Nasıl anılacağı” means how each is mentioned or referred to, not how to cite it.  
  Proposed fix: Her ölçütün sade dildeki açıklaması ve nasıl kaynak gösterileceği: <a href="/glossary/">Sözlük</a>.
- **F5** (major, segment 7): “Şansa göre düzeltilmiş” does not say that the amount expected by chance is subtracted.  
  Proposed fix: Dolar cinsinden yuvarlak tutarlar, rastlantı payı çıkarıldıktan sonra
- **F6** (critical, segment 9): “0,50 $'dan başlayarak” is detached from the round reference points, and “tanımlanmış çıktıların sayımı” says a count of defined outputs rather than a count of individually identified outputs.  
  Proposed fix: Günün kapanış fiyatı esas alınarak, sayılan çıktılar içinde 0,50 $’dan başlayan (1, 2, 2,5 veya 5) × 10ⁿ dolarlık yuvarlak tutarlara logaritmik ölçekte simetrik ±%1 uzaklıkta olanların payı alınır. Bu paydan, yuvarlak tutarlara %3–5 uzaklıktaki bantlara düşen çıktıların payının yarısı çıkarılır (bu bantlar yaklaşık iki kat geniştir). Sonuç, dolar cinsinden yuvarlak yazılmış tutarların rastlantıyla beklenenin üzerindeki payına ilişkin net bir tahmindir; tek tek belirlenmiş çıktıların sayısı değildir. Değeri 0,50 $’ın altındaki çıktılar hiçbir zaman işaretlenmez, ancak paydada kalır.
- **F7** (critical, segment 12): “Her blok ... ve günlük kapanış fiyatı olan günler” presents blocks and priced days as separate coverage rather than restricting the blocks to days with a closing price. This is also the first use of “sats” and “coinbase”, without the required glosses.  
  Proposed fix: <b>Kapsam:</b> Başlangıç bloğundan 979.414 numaralı bloğa kadar, günlük kapanış fiyatı bulunan UTC günlerindeki tüm bloklar (16 Ağustos 2010–9 Aralık 2026). OP_RETURN çıktılarına ve coinbase işlemlerinin (blok ödülünü ve işlem ücretlerini madenciye aktaran işlemlerin) çıktılarına yer verilmez. Kalan çıktılardan tutarı en az 1.000 sats olanlar kapsama girer. Bir sat, bir bitcoin’in yüz milyonda biridir.
- **F8** (critical, segment 13): “Tanımlanmış çıktıların sayımı değildir” obscures the limitation: the estimate does not identify and count individual outputs.  
  Proposed fix: Net bir tahmindir; tek tek belirlenmiş çıktıların sayısı değildir.
- **F9** (major, segment 15): “Sats yuvarlamasıyla ... kesişme” sounds like a rounding operation. It is the shares of outputs with round dollar and round sats amounts that cross.  
  Proposed fix: Yalnızca sakin günler (calm-day) hesaba katıldığında da dolar ve sats cinsinden yuvarlak tutarlı çıktıların payları 2025’te kesişir.
- **F10** (major, segment 18): “Beklenen-yakın taban çizgisi” does not identify what is expected near each round point. “Dolara yakın yuvarlak oranlı” also makes the currencies sound close to the dollar itself rather than having exchange rates close to round ratios.  
  Proposed fix: Her yuvarlak noktanın yakınında beklenen çıktı sayısını referans alan ve maskelemeyi hesaba katan sürüm (para birimlerine göre yuvarlak tutarları inceleyen çalışmada, dolarla kuru yuvarlak bir orana yakın olan para birimleri için kullanıldı).
- **F11** (major, segment 19): “Bitcoin'de bir şey fiyatlanıyor mu” can read as pricing on the Bitcoin network rather than pricing in bitcoin as a unit.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F12** (major, segment 20): “Bitcoin'de” does not clearly express the unit in which prices are set.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F13** (critical, segment 23): “Çıktılar geçemez” does not say what they cannot pass and can be read as a restriction on moving the outputs. The restriction is on qualifying under the measure.  
  Proposed fix: 10.000 sats’ın altındaki çıktılar bu ölçüte göre yuvarlak sayılmaz.
- **F14** (critical, segment 26): “Her blok ... ve günlük kapanış fiyatı olan günler” fails to make a daily closing price a condition for including a block.  
  Proposed fix: <b>Kapsam:</b> Başlangıç bloğundan 979.414 numaralı bloğa kadar, günlük kapanış fiyatı bulunan UTC günlerindeki tüm bloklar (16 Ağustos 2010–9 Aralık 2026). Tutarı en az 1.000 sats olan çıktılar kapsama girer; OP_RETURN çıktıları ve coinbase işlemlerinin çıktıları hariçtir.
- **F15** (critical, segment 27): “10.000 sats altındaki çıktılar geçemez” leaves out that these outputs cannot pass the roundness test, not that they cannot be moved.  
  Proposed fix: <b>Sınırlılıklar:</b> Adım büyüklüğü sats cinsinden sabittir; fiyat yükseldikçe küçük çıktılar için yuvarlaklık ölçütü daha katı hale gelir. 10.000 sats’ın altındaki çıktılar bu ölçüte göre yuvarlak sayılmaz.
- **F16** (critical, segment 29): “Karşılaştırmayı tersine çevirir” can mean reversing the order in which the comparison is made. The finding is that the result of the comparison reverses.  
  Proposed fix: 1.000 sats’lık sürümde (round-sats-1k), küçük çıktılar için sats ve dolar cinsinden yuvarlaklık ölçütlerinin 2025’teki sıralaması tersine döner.
- **F17** (major, segment 33): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F18** (major, segment 34): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F19** (critical, segment 40): “Her blok ... ve günlük kapanış fiyatı olan günler” changes a condition on which blocks qualify into a separate item.  
  Proposed fix: <b>Kapsam:</b> Başlangıç bloğundan 979.414 numaralı bloğa kadar, günlük kapanış fiyatı bulunan UTC günlerindeki tüm bloklar (16 Ağustos 2010–9 Aralık 2026). Tutarı en az 1.000 sats olan çıktılar kapsama girer; OP_RETURN çıktıları ve coinbase işlemlerinin çıktıları hariçtir.
- **F20** (major, segment 44): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F21** (major, segment 45): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F22** (critical, segment 50): “Her blok ... ve günlük kapanış fiyatı olan günler” does not restrict the block range to days with a closing price.  
  Proposed fix: <b>Kapsam:</b> Başlangıç bloğundan 979.414 numaralı bloğa kadar, günlük kapanış fiyatı bulunan UTC günlerindeki tüm bloklar (16 Ağustos 2010–9 Aralık 2026). Tutarı en az 1.000 sats olan çıktılar kapsama girer; OP_RETURN çıktıları ve coinbase işlemlerinin çıktıları hariçtir.
- **F23** (critical, segment 51): “Sınır yakınındaki sınıflar ... kayar” suggests that the fixed class boundaries move. It is the classification of outputs close to those boundaries that is sensitive to intraday price moves.  
  Proposed fix: <b>Sınırlılıklar:</b> Günün kapanış fiyatı esas alınır; gün içindeki fiyat hareketleri, değeri bir sınıf sınırına yakın olan çıktıların hangi sınıfa girdiğini değiştirebilir.
- **F24** (major, segment 53): “Tüm işlemler” means all transactions, rather than each transaction taken as a whole.  
  Proposed fix: size-class-transaction-usd (her işlemin tamamı)
- **F25** (major, segment 54): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F26** (major, segment 55): “Tüm işlemlere değil” suggests that only some transactions are included. The contrast is between a transaction as a whole and its individual outputs.  
  Proposed fix: size-class-transaction-usd ile aynı dolar aralıkları, işlemin tamamına değil, tek tek çıktılara uygulanır.
- **F27** (major, segment 56): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F28** (critical, segment 61): “(OP_RETURN hariç) coinbase olmayan işlemler” does not clearly attach the OP_RETURN exclusion to the output that qualifies the transaction.  
  Proposed fix: <b>Kapsam:</b> 979.414 numaralı bloğa kadar tüm bloklar; yıllık sonuçlar 2012’den 2025’e. Kapanış fiyatı bulunan UTC günlerinde, OP_RETURN olmayan ve tutarı en az 1.000 sats olan en az bir çıktısı bulunan coinbase dışı işlemler.
- **F29** (major, segment 64): “Tek çıktılar” can suggest a single-output restriction rather than classification of each individual output.  
  Proposed fix: size-class-output-usd (tek tek çıktılar)
- **F30** (major, segment 65): “Tüm işlemlere” means all transactions, rather than the total value of each transaction instead of the values of its individual outputs.  
  Proposed fix: size-class-output-usd ile aynı dolar aralıkları, tek tek çıktılara değil, her işlemin tamamına uygulanır.
- **F31** (major, segment 72): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F32** (major, segment 73): “Bitcoin'de” can refer to the network rather than the unit of pricing.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F33** (major, segment 76): “Boyut sınıfı ve yıl başına” can be read as a per-year unit. A separate ratio is calculated for each combination of class and year.  
  Proposed fix: Her boyut sınıfı ve her yıl için toplam ücretler toplam kayıtlı değere bölünür (değer ağırlıklı). Hesaba, kapanış fiyatı bulunan günlerdeki, tutarı en az 1.000 sats olan en az bir çıktısı bulunan coinbase dışı işlemler katılır.
- **F34** (major, segment 77): “Yıl başına” makes the formula sound annualized rather than grouped by year and size class.  
  Proposed fix: <b>Formül:</b> Σ ücretler ÷ Σ kayıtlı değer, her boyut sınıfı ve yıl için ayrı ayrı
- **F35** (critical, segment 79): The placement of “(OP_RETURN hariç)” fails to make clear that an OP_RETURN output cannot qualify a transaction for inclusion.  
  Proposed fix: <b>Kapsam:</b> 979.414 numaralı bloğa kadar tüm bloklar; yıllık sonuçlar 2012’den 2025’e. Kapanış fiyatı bulunan UTC günlerinde, OP_RETURN olmayan ve tutarı en az 1.000 sats olan en az bir çıktısı bulunan coinbase dışı işlemler.
- **F36** (critical, segment 80): “Büyük işlemler onu belirler” says large transactions determine the measure. The English says they have the greatest influence, not that smaller transactions have none.  
  Proposed fix: Ölçüt değer ağırlıklıdır; bu nedenle her sınıfta büyük işlemlerin oran üzerindeki etkisi daha fazladır.
- **F37** (critical, segment 84): “Değerin payı olarak medyan ücret” reads as taking the median fee and then expressing it as a share of value. The alternative is to take the median of the ratios calculated for individual transactions.  
  Proposed fix: İşlem bazında hesaplanan ücret/değer oranlarının medyanı (hesaplanmadı).
- **F38** (major, segment 85): “Yüksek ücret payı” can mean a share of fees. The denominator is transactions, and the threshold is a percentage of each transaction’s recorded value.  
  Proposed fix: Yüksek ücretli işlemlerin payı (ücreti kayıtlı değerinin en az %1’i olan işlemler)
- **F39** (critical, segment 90): The placement of “(OP_RETURN hariç)” fails to make clear that an OP_RETURN output cannot qualify a transaction for inclusion.  
  Proposed fix: <b>Kapsam:</b> 979.414 numaralı bloğa kadar tüm bloklar; yıllık sonuçlar 2012’den 2025’e. Kapanış fiyatı bulunan UTC günlerinde, OP_RETURN olmayan ve tutarı en az 1.000 sats olan en az bir çıktısı bulunan coinbase dışı işlemler.
- **F40** (major, segment 94): “Değer harcama hızı” does not clearly distinguish measuring the stock’s spending rate by value from measuring it by output count.  
  Proposed fix: Mevcut stokun bitcoin tutarına göre harcanma hızı
- **F41** (major, segment 96): “Bir pencere değeri çeyreklerinin ortalamasıdır” leaves unclear what is averaged. This is also the first use of “harcanan”, without the required explanation that it need not mean a payment.  
  Proposed fix: Her takvim çeyreği için: 4 × (çeyrek başında mevcut olan çıktılardan o çeyrekte harcanan sats) ÷ (bu çıktılardaki sats). Burada harcanmak, zincir üzerinde (Bitcoin blokzincirinde) taşınmak demektir; mutlaka bir ödeme anlamına gelmez. Yalnızca tutarı en az 1.000 sats olan çıktılar hesaba katılır. Bir zaman aralığının değeri, o aralıktaki çeyrek değerlerinin ortalamasıdır.
- **F42** (major, segment 99): “Oluşturma kutuları” does not convey that outputs are grouped by when they were created and that the grouping intervals are split at quarter boundaries.  
  Proposed fix: <b>Kapsam:</b> 0. bloktan 979.718. bloğa kadar tutarı en az 1.000 sats olan her çıktı; 2012–2026 çeyrekleri. Çıktıların oluşturulma zamanına göre gruplandığı aralıklar, çeyrek başlangıçlarında bölünür.
- **F43** (critical, segment 100): “İnsanlar değil, çıktılar sayılır” says that the measure counts outputs. This version uses their value in sats; the English only distinguishes what is observed from who owns it.  
  Proposed fix: Ölçüm insanlara değil, çıktılara dayanır.
- **F44** (major, segment 102): “1000 bloklu kutularının başında tarihlemek” obscures which date is assigned in the sensitivity check.  
  Proposed fix: Çıktıları tam çeyrek başlangıçlarına göre değil, ait oldukları 1.000 blokluk grubun başlangıcına göre tarihlemek, ölçülen düzeyi kabaca iki katına çıkarır (bu ölçütü tanıtan çalışmanın 1. sürümü).
- **F45** (major, segment 107): “Sayı harcama hızı” does not say what is counted and can read as if the number itself were spent.  
  Proposed fix: Mevcut stokun çıktı sayısına göre harcanma hızı
- **F46** (major, segment 108): “Yılda çıktı başına kez” is not a clear unit label. The frequency is annual and is expressed per output.  
  Proposed fix: <code>count-velocity-existing-stock</code> · sürüm 1, 13 Aralık 2026 · çıktı başına yıllık sıklık (kez/yıl)
- **F47** (major, segment 109): “Değer harcama hızı” obscures the comparison with the amount-based measure; “harcanan çıktılar” in the numerator should make clear that it is their count, not their value, that is divided.  
  Proposed fix: Mevcut stokun bitcoin tutarına göre harcanma hızıyla aynı yöntem kullanılır, ancak sats yerine çıktılar sayılır: 4 × (çeyrek başındaki stoktan o çeyrekte harcanan çıktıların sayısı) ÷ (o stoktaki çıktı sayısı).
- **F48** (major, segment 118): “Yalnızca yaşlanma ve sabit karışım” does not identify the two calculations. They vary or hold fixed the stock’s distribution across age groups.  
  Proposed fix: Yaşa göre standartlaştırılmış harcanma hızı (yalnızca yaş dağılımı değişen hesap ve yaş dağılımı sabit tutulan hesap)
- **F49** (critical, segment 120): “Riskleri” leaves the event behind the hazard unspecified, and “temel çeyrek stokunu” reads as one quarter’s stock rather than pooled data from the reference quarters. “Yaşlanma” and “karışım” also obscure which age distribution enters each calculation.  
  Proposed fix: Her yaş grubu b için, referans döneminin (2013–16) harcanma oranı H_b ve stokun yaş dağılımı MIX_b kullanılır. Her çeyrek için: gözlenen A = Σ mix_b h_b; yalnızca yaş dağılımı değişen M = Σ mix_b H_b; yaş dağılımı sabit tutulan F = Σ MIX_b h_b; artık R = A − M. Referans parametreleri, o dönemdeki çeyreklerin stokları ve bu stoklardan harcananlar birleştirilerek hesaplanır. Referans stokundaki payı %0,5’in altında olan yaş grubu için, hemen bir alt yaş grubunun harcanma oranı kullanılır.
- **F50** (critical, segment 126): “Değer düşüşü” reads as a decline in bitcoin value rather than a decline in value-based spending velocity. “Yaşlanma payı” does not identify the contribution of the change in the stock’s age distribution.  
  Proposed fix: Yaş gruplarının nasıl tanımlandığı, 2016–17 ile 2023–25 arasında bitcoin tutarına göre harcanma hızında görülen düşüşte yaş dağılımındaki değişimin payını %53–60’tan %37–43’e değiştirir.
- **F51** (critical, segment 133): “Banttaki oluşturulan eksi harcanan toplam sats” leaves it unclear that both created and spent sats are cumulative. Those two cumulative totals define the stock in the denominator.  
  Proposed fix: Sats cinsinden belirlenen bir çıktı tutarı aralığında, dönem boyunca harcanan sats toplamı önce dönemdeki yıl sayısına bölünür. Sonuç, aynı aralığın sats cinsinden hesaplanan yıllık ortalama günlük stoklarının ortalamasına bölünür. Stok, o aralıkta oluşturulan birikimli sats toplamından harcanan birikimli sats toplamı çıkarılarak ilk bloktan itibaren yeniden hesaplanır.
- **F52** (major, segment 139): “Sayı devir hızı” leaves out what is counted. The comparison is with turnover based on the number of outputs.  
  Proposed fix: Çıktı sayısına göre devir hızı (count-turnover-by-band), tutar aralıklarını aynı sıraya koyar.
- **F53** (critical, segment 142): The translated title omits “In 2014–25”; it also leaves “coin'ler” unqualified and unglossed at first use.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin’leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı] (Burada coin, herhangi bir tutarda ayrı bir bitcoin parçasıdır.)
- **F54** (critical, segment 143): “Büyük coin'ler daha çok harcandı” omits the 2014–25 scope and fails to name Bitcoin in the translated title.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin’leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F55** (major, segment 144): “Sayı devir hızı” does not distinguish the number of outputs from the amount of bitcoin represented by them.  
  Proposed fix: Çıktı tutarı aralığına göre çıktı sayısı bazında devir hızı
- **F56** (critical, segment 146): “Yılda tüketilen çıktılar” can be read as outputs destroyed or used up economically, and the sentence does not explicitly divide their count.  
  Proposed fix: Çıktı tutarı aralığına göre değer devir hızıyla aynı yöntem kullanılır, ancak sats yerine çıktılar sayılır: yıllık harcanan çıktı sayısı, o aralıktaki yıllık ortalama günlük harcanmamış çıktı sayılarının ortalamasına bölünür.
- **F57** (critical, segment 147): “Yılda tüketilen çıktılar” does not clearly specify a count of outputs spent, rather than outputs destroyed or their value.  
  Proposed fix: <b>Formül:</b> (yıllık harcanan çıktı sayısı) ÷ (aralıktaki yıllık ortalama günlük harcanmamış çıktı sayılarının ortalaması)
- **F58** (critical, segment 153): The translated title omits the 2014–25 period and the Bitcoin identifier for “coin'ler”.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin’leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F59** (critical, segment 154): The translated title omits the 2014–25 period and the Bitcoin identifier for “coin'ler”.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin’leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F60** (critical, segment 157): “Her çıktı eşit ağırlıklı, günde 144 bloğa bölünür” suggests dividing each output rather than the mean block-height difference. “Tüketilen” also obscures that the outputs were spent, not destroyed.  
  Proposed fix: Dönem içinde harcanan her çıktı için, harcandığı bloğun yüksekliğinden oluşturulduğu bloğun yüksekliği çıkarılır. Her çıktıya eşit ağırlık verilerek hesaplanan bu farkların ortalaması, günde 144 blok esas alınarak gün cinsine çevrilir.
- **F61** (major, segment 158): “Harcama yüksekliği” and “oluşturma yüksekliği” fail to identify the quantities as block heights.  
  Proposed fix: <b>Formül:</b> mean(harcandığı bloğun yüksekliği − oluşturulduğu bloğun yüksekliği) ÷ 144
- **F62** (major, segment 159): “Tüketilen çıktılar” can be read as outputs consumed or destroyed, not outputs spent during the period.  
  Proposed fix: <b>Payda:</b> Dönem içinde harcanan çıktılar (her biri eşit ağırlıklı)
- **F63** (critical, segment 164): The translated title omits the 2014–25 period and the Bitcoin identifier for “coin'ler”.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin’leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F64** (critical, segment 165): The translated title omits the 2014–25 period and the Bitcoin identifier for “coin'ler”.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı Bitcoin coin’leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F65** (critical, segment 172): “Sıra dışı” means unusual. The limitation is that timestamps can be out of block order, by up to about two hours.  
  Proposed fix: <b>Sınırlılıklar:</b> Blok zaman damgalarını madenciler belirler. Zaman damgaları blok sırasına uymayabilir; aradaki fark yaklaşık iki saate kadar çıkabilir. Bu fark iki haftalık bir süreye göre küçüktür. Ölçüt, fiilen kullanılan kapasiteyi değil, blokların oluşma hızını ölçer.
- **F66** (major, segment 177): “Blokları üzerinde ... q. yüzdelik ücret oranının medyanı” obscures the two levels of calculation: a percentile within each block, then the median of those block values.  
  Proposed fix: Bir zorluk dönemi ve q ∈ {10, 50, 90} için, en az iki işlemi olan her blokta tüm işlemlerin ücret oranlarının q. yüzdelik dilimindeki değer alınır (getblockstats). Ölçüt, bu blok değerlerinin medyanıdır.
- **F67** (major, segment 184): “Zorluk sıfırlaması” suggests that difficulty resets to zero, rather than that it is adjusted.  
  Proposed fix: Zorluk yeniden ayarlanmadan önceki son günde yavaşlama
- **F68** (major, segment 185): “Log oranı” can be read as the ratio of logarithms. The unit is the logarithm of a ratio.  
  Proposed fix: <code>difficulty-reset-last-day-excess</code> · sürüm 1, 17 Aralık 2026 · oranın logaritması (dönem başına)
- **F69** (critical, segment 186): “Eksi ... düz çizgi” makes the line itself the object of subtraction. The method subtracts the line’s value at the final window and then subtracts the analogous difference for window 7.  
  Proposed fix: Bir zorluk dönemi için, son 144 blok aralığının toplam süresinin doğal logaritması alınır. Bundan, önceki beş bir günlük pencerenin logaritmik sürelerine dayanan doğrunun son pencereye karşılık gelen değeri çıkarılır. Ardından, 2–6. pencereler esas alınarak 7. pencere için aynı biçimde hesaplanan fark çıkarılır (plasebo).
- **F70** (critical, segment 188): “Çift dönemler” and “tek dönemler” can mean paired and individual periods. The split is by even and odd period numbers.  
  Proposed fix: Çift numaralı dönemler doğrulama, tek numaralı dönemler keşif için kullanılır.
- **F71** (major, segment 192): “Zorluk sıfırlaması” implies resetting difficulty to zero rather than adjusting it.  
  Proposed fix: Zorluk yeniden ayarlanmadan önceki son zaman damgasının ileri kayması
- **F72** (critical, segment 196): “Çift dönemler” and “tek dönemler” do not unambiguously identify even- and odd-numbered periods.  
  Proposed fix: Çift numaralı dönemler doğrulama, tek numaralı dönemler keşif için kullanılır.
- **F73** (major, segment 200): “Altı onay yığılması” makes confirmations themselves sound like the events that cluster. The measure concerns spends around that confirmation threshold.  
  Proposed fix: Altı onay civarında Bitcoin coin’lerinin harcanmasındaki yığılma (W)
- **F74** (critical, segment 202): “Sayıları aşan fazlası” suggests an absolute excess count. The formula expresses a relative excess, and the placebo term is an average of excesses calculated separately for the listed ages.  
  Proposed fix: Her yıl (veya ay) için, altı ve yedi blok yaşındaki coin’lerin toplam harcanma sayısının, beş ve sekiz blok yaşındaki coin’lerin harcanma sayılarından tahmin edilen toplama göre oransal fazlası hesaplanır: E67 = (n6 + n7) / (e6 + e7) - 1; burada e6 = n5^(2/3) n8^(1/3) ve e7 = n5^(1/3) n8^(2/3). Bundan, plasebo olarak kullanılan 4, 9, 10 ve 11 blok yaşlarının her biri için aynı şekilde hesaplanan oransal fazlaların ortalaması çıkarılır. Sonuç W, yüzde puan cinsinden ifade edilir.
- **F75** (critical, segment 204): “5 ve 8 yaşları” reads like ages in years. The interpolation uses spend counts for outputs aged 5 and 8 blocks.  
  Proposed fix: <b>Payda:</b> Komşu çıktı yaşları için gözlenen harcanma sayılarından tahmin edilen sayılar (5 ve 8 blokluk yaşlardaki harcanma sayıları arasında geometrik ara değerleme)
- **F76** (critical, segment 205): “Bir çıktının her harcaması” can suggest repeated spending of a single output, and “keşif örneği” reads as an example rather than a sample excluded from coverage.  
  Proposed fix: <b>Kapsam:</b> Ocak 2015’ten Kasım 2026’ya kadar aylık ve yıllık. 1/100’lük keşif örneklemi dışında, daha önce oluşturulmuş ve harcandığında 0 ile 24 blok yaşında olan çıktıların tüm harcanma olayları.
- **F77** (critical, segment 206): “İkinci bir taban çizgisi ... 3 ila 4 puan daha düşüktür” omits the percentage-point unit and leaves unclear that it is the estimate under the alternative baseline that is lower.  
  Proposed fix: <b>Sınırlılıklar:</b> Ölçüt, kararları değil, coin’lerin harcanma olaylarını esas alır. Sonuç referans hesabına bağlıdır (ikinci bir referans hesabı 2022-25 döneminde 3 ila 4 yüzde puan daha düşük sonuç verir). Yüksek hacimli tek bir otomatik harcama sistemi yığılma yaratabilir. Coin değeri, ödeme değeri değildir.
- **F78** (major, segment 209): “Şansa göre düzeltilmiş” and “maske farkındalıklı” do not convey that the measure subtracts the amount expected by chance and accounts for masking.  
  Proposed fix: Para birimine göre yuvarlak tutarlar, rastlantı payı çıkarılmış ve maskeleme hesaba katılmış
- **F79** (critical, segment 210): “Uygun çıktıların yüzde puanı” attaches percentage points to the outputs themselves. The unit applies to a difference in shares of eligible outputs.  
  Proposed fix: <code>round-currency-net-masked</code> · sürüm 1, 19 Aralık 2026 · uygun çıktı payındaki fark (yüzde puan)
- **F80** (critical, segment 211): “%5 içindeki ve 0,001 BTC'nin katı olan çıktılar” sets aside only outputs that meet both conditions. The English lists two groups to set aside. The numerator should also explicitly count outputs, not subtract a count from the outputs themselves.  
  Proposed fix: Her para birimi ve çıktı tutarı grubu için, UTC günleri ve (1, 2, 2,5 veya 5) × 10ⁿ birimlik yuvarlak tutarlar üzerinden toplam alınır. Günün bitcoin kapanış fiyatı ve AMB referans kuru kullanılarak, her yuvarlak tutarın logaritmik ölçekte simetrik ±%1 yakınındaki çıktı sayısından beklenen sayı çıkarılır. Beklenen sayı, her iki yandaki %3–5 bantlarında bulunan çıktı sayısının, yakın bandın kullanılabilir genişliğinin arka plan bantlarının genişliğine oranıyla çarpılmasıyla bulunur. Toplam, aynı tutar gruplarındaki tüm uygun çıktıların sayısına bölünür (en az 1.000 sats olan, OP_RETURN olmayan çıktılar). ABD doları dışındaki para birimlerinde, yuvarlak bir dolar tutarına en fazla %5 uzaklıktaki çıktılar ile tutarı 0,001 BTC’nin katı olan çıktılar önce ayrılır; bantlar buna göre maskelenir.
- **F81** (major, segment 213): “Boyut kutusu” does not identify the denominator’s group as an interval of output amounts.  
  Proposed fix: <b>Payda:</b> İlgili tutar aralığındaki tüm uygun çıktılar (tutarı en az 1.000 sats olan, OP_RETURN olmayan çıktılar)
- **F82** (critical, segment 214): “1/100 keşif örneği” can read as an example rather than the discovery sample that is excluded from coverage.  
  Proposed fix: 1/100’lük keşif örnekleminin dışında
- **F83** (critical, segment 215): “Dolara benzer maskeleme” says the masking resembles the dollar. The masking excludes outputs that resemble round dollar amounts, and the expected count adjusts for the resulting loss of window width.  
  Proposed fix: <b>Sınırlılıklar:</b> Ödemeler değil, çıktılar ölçülür. Sonuç bir sayım değil, rastlantıyla beklenenin üzerindeki net fazlalıktır. Dolar cinsinden yuvarlak tutarlara benzeyen çıktılar maskelendiğinde her para biriminin ölçüm penceresinin bir bölümü dışarıda kalır; beklenen sayı bu kaybı hesaba katar.
- **F84** (critical, segment 218): “Para birimlerini ... şişirir” sounds like an effect on currencies or their exchange rates. The effect is on the estimates for currencies whose exchange-rate ratios to the dollar are nearly round.  
  Proposed fix: Maskeleme yapmayan tahmin yöntemleri, dolarla kuru yuvarlak bir orana yakın olan para birimleri (euro, İsviçre frangı, sterlin) için yuvarlak tutar payını olduğundan yüksek tahmin eder.
- **F85** (major, segment 220): The citation replaces the required English title with “Bitcoin'de bir şey fiyatlanıyor mu”, which itself does not clearly express pricing in bitcoin.  
  Proposed fix: round-usd-net (yalnızca dolar, maskesiz; Is anything priced in bitcoin, or is it all dollars? [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?])
- **F86** (critical, segment 221): The Turkish bracketed title drops the “like $50” example. Its presence in the English link text does not preserve it for a reader of the translation.  
  Proposed fix: [Bitcoin tutarları 50 dolar gibi yuvarlak dolar tutarlarına denk geliyor mu?]
- **F87** (critical, segment 222): The Turkish bracketed title omits the $50 example.  
  Proposed fix: [Bitcoin tutarları 50 dolar gibi yuvarlak dolar tutarlarına denk geliyor mu?]
- **F88** (major, segment 223): “Boyut kutusu” does not convey that the round amount is assigned to a dollar-value interval.  
  Proposed fix: Yuvarlak tutarın girdiği değer aralığı (dolar)
- **F89** (major, segment 224): “Kutu” does not identify the result type as a value interval.  
  Proposed fix: <code>round-amount-size-bin-usd</code> · sürüm 1, 19 Aralık 2026 · değer aralığı
- **F90** (critical, segment 228): “İkisi %1’e kadar farklı olabilir” can refer to the numerator and denominator themselves. The bound is on the difference between the two dollar values used to assign an amount to a bin.  
  Proposed fix: <b>Sınırlılıklar:</b> Paylar için yuvarlak tutarın dolar değeri, paydalar için her çıktının kendi dolar değeri esas alınır. Bu iki dolar değeri en fazla %1 farklı olabilir.
- **F91** (critical, segment 231): The Turkish bracketed title omits the $50 example.  
  Proposed fix: [Bitcoin tutarları 50 dolar gibi yuvarlak dolar tutarlarına denk geliyor mu?]
- **F92** (critical, segment 232): The Turkish bracketed title omits the $50 example.  
  Proposed fix: [Bitcoin tutarları 50 dolar gibi yuvarlak dolar tutarlarına denk geliyor mu?]
- **F93** (major, segment 233): “Ortaya çıkan çoklu imza” can mean multisig newly created, rather than a multisig condition revealed when spending. The heading also does not identify the coins as Bitcoin coins.  
  Proposed fix: Bitcoin coin’lerinin tutarına göre, harcanırken çoklu imza koşulu görülenlerin payı
- **F94** (major, segment 234): “Harcamaların payı” can read as a share of expenditure. The denominator is spend events.  
  Proposed fix: <code>revealed-multisig-share-by-coin-size</code> · sürüm 1, 29 Aralık 2026 · harcanma olayları içindeki pay
- **F95** (major, segment 235): “Ortaya çıkan harcama betiği” can mean code generated by spending rather than an existing script revealed by spending. It also replaces the fixed term “script”.  
  Proposed fix: Her dönem ve coin tutarı aralığı için: tek girdili (tek coin’li) işlemlerin girdileri arasında, harcanırken açığa çıkan script’i sabitlenmiş sınıflandırıcı tarafından çoklu imza (2-of-2, 2-of-3 veya diğer m-of-n desenleri) olarak sınıflandırılanların payı. Aralıklar girdinin bitcoin cinsinden değerine göre belirlenir: 0,01 altı, 0,01–0,1, 0,1–1, 1–10, 10–100, 100+. Her girdi eşit ağırlıktadır.
- **F96** (critical, segment 236): The translation drops both count markers (“#”) and divides “harcamalar” by “harcamalar”, leaving open whether the ratio uses counts or expenditure amounts.  
  Proposed fix: <b>Formül:</b> share(b, era) = b aralığında çoklu imza koşulunun açığa çıktığı tek girdili harcanma olaylarının sayısı / b aralığındaki tüm tek girdili harcanma olaylarının sayısı
- **F97** (critical, segment 238): “1/100 keşif örneği” can read as a discovery example. The coverage is defined by excluding a sample of transactions, not an example.  
  Proposed fix: <b>Kapsam:</b> 1 Ocak 2013’ten 17 Aralık 2025’e kadar, 1/100’lük keşif örnekleminin dışında kalan işlemlerdeki harcanma olayları (her 100 işlemin yaklaşık 99’u); dört dönem.
- **F98** (critical, segment 239): “Bir coin bir varlık değildir” says a coin is not an asset. The limitation is that the observed coin is not an owner’s holding or balance.  
  Proposed fix: Tek bir coin, sahibinin bitcoin bakiyesiyle aynı şey değildir; yalnızca harcanmış coin’ler gözlemlenir.
- **F99** (major, segment 245): “Birkaç coin'in harcamaları” makes coins sound like spenders and does not make clear that the variant concerns spending several coins together.  
  Proposed fix: Birden fazla coin’in birlikte harcanması
- **F100** (major, segment 249): “Tutulan pay” does not identify the denominator as a share of the total bitcoin value held in unspent coins. The heading also omits Bitcoin when naming coins.  
  Proposed fix: Bitcoin coin’lerinin tutarına göre ücret payının toplam bitcoin içindeki değer payına oranı
- **F101** (critical, segment 251): “Zamanla ağırlıklı” does not express weighting by time, and “tutulan değer ... sayılır” obscures that bitcoin value is measured at each block end and then averaged.  
  Proposed fix: Her takvim yılı için, yılın işlem ücretlerinden 0,01 bitcoin’in altındaki coin’lere atanan pay, bu coin’lerin harcanmamış toplam bitcoin içindeki zamana göre ağırlıklandırılmış değer payına bölünür. Her işlemin ücreti, işlemde harcanan coin’lere değerleriyle orantılı olarak dağıtılır. Harcanmamış coin’lerdeki değer her bloğun sonunda hesaplanır ve yılın blokları üzerinden ortalaması alınır.
- **F102** (critical, segment 252): “Zamanla ağırlıklı tutulan değer” can read as value held over time rather than a time-weighted value.  
  Proposed fix: <b>Formül:</b> R = (0,01 BTC’nin altındaki coin’lere atanan ücretler ÷ tüm ücretler) ÷ (0,01 BTC’nin altındaki coin’lerde bulunan, zamana göre ağırlıklandırılmış değer ÷ harcanmamış coin’lerde bulunan toplam değer)
- **F103** (critical, segment 253): The trailing “ortalaması alınmış” can apply to both denominators. Only the bitcoin held in unspent coins is averaged over blocks; the fees are a yearly total.  
  Proposed fix: <b>Payda:</b> Birinci payda, yıl içindeki coinbase dışı işlemlerin toplam ücretidir. İkinci payda, harcanmamış coin’lerde bulunan toplam bitcoin miktarının yılın blokları üzerinden alınan ortalamasıdır.
- **F104** (critical, segment 255): “Tutma tarafı beklemeyi sayar” says the measure counts waiting. It measures bitcoin in unspent coins, not a wait time or a person’s behavior.  
  Proposed fix: <b>Sınırlılıklar:</b> Bir coin sahibini temsil etmez; ücret ise bir işleme aittir. Ücret payı, harcanan coin’lere atanan ücretlere; değer payı, harcanmamış coin’lerde bulunan bitcoin’e dayanır. Dolayısıyla oran, kişi başına düşen bir ücret tutarı değildir.
- **F105** (major, segment 258): “Yeni madenle çıkarılan ... tutulandan çıkarılması” obscures both that the coins were newly mined and that they are excluded from the holdings calculation.  
  Proposed fix: Madencilikle yeni üretilen coin’lerin harcanmamış bitcoin miktarı hesabına katılmaması
- **F106** (major, segment 259): “Boyut çizgisi” does not convey that 0.001 or 0.1 bitcoin is an alternative cutoff for grouping coins by amount.  
  Proposed fix: Coin tutarı eşiğinin 0,001 veya 0,1 bitcoin olarak alınması
- **F107** (critical, segment 261): “İlk %1” can mean the earliest 1%, not the highest-ranked 1%. “Ücret ödeyen bloklar” also makes blocks the payers of fees.  
  Proposed fix: İşlem ücreti içeren blokların, toplam işlem ücretine göre en üst %1’inin hariç tutulması
- **F108** (critical, segment 262): “Değerlerinden çok daha fazla ücret” says the fees exceed the coins’ value in absolute terms. The study compares their share of fees with their share of bitcoin value.  
  Proposed fix: [Bitcoin’de küçük tutarlı coin’lere atanan ücretlerin toplam ücretler içindeki payı, bu coin’lerin toplam harcanmamış bitcoin içindeki değer payından çok daha yüksek]
- **F109** (critical, segment 263): “Değerlerinden çok daha fazla ücret” turns a comparison of two shares into an absolute fee-versus-value comparison.  
  Proposed fix: [Bitcoin’de küçük tutarlı coin’lere atanan ücretlerin toplam ücretler içindeki payı, bu coin’lerin toplam harcanmamış bitcoin içindeki değer payından çok daha yüksek]
- **F110** (major, segment 264): “Eklenmesi tuttuklarından” makes coins the agents of holding and leaves unclear what they are added to. The heading also does not identify them as Bitcoin coins.  
  Proposed fix: Bir işleme ekleme maliyeti değerini aşan Bitcoin coin’lerinin payı
- **F111** (critical, segment 266): “Bu coin'lerin tuttuğu tüm bitcoin'in payı” gives no clear denominator for the value share and makes the coins act as holders. “Yeni bu çizgiyi aşan” also fails to say which coins newly qualify relative to the comparison calculation.  
  Proposed fix: Her imza türü ve ücret oranı için, değeri o türden bir girdiyi işleme ekleme ücretini aşmayan coin’lerin payı hesaplanır (ücret oranı × girdinin sanal boyutu). Hesap, belirli bir bloktaki harcanmamış çıktı kümesine dayanır ve her coin’e tek bir sabit ücret oranı uygulanır. Ayrıca, bu coin’lerde bulunan bitcoin’in tüm harcanmamış bitcoin içindeki payı ve her coin’in Taproot türünde veya kendi mevcut türünde fiyatlandığı referans hesaba kıyasla eşiğin kapsadığı gruba yeni giren coin’lerin payı hesaplanır.
- **F112** (critical, segment 267): The translation omits both “#” count markers. The formula divides the number of qualifying coins by the number of coins at the snapshot, not one amount of bitcoin by another.  
  Proposed fix: <b>Formül:</b> share(scheme, fee rate) = değeri &lt;= fee rate x input virtual size olan coin’lerin sayısı / anlık kayıttaki coin’lerin sayısı (bir değer aralığındaki coin’ler logaritmik ölçekte eşit aralıklarla yerleştirilir)
- **F113** (critical, segment 270): “Tek sabit ücret fiyatı” can be read as one fixed total fee. The assumption is one fixed fee rate; the resulting cost still depends on input size.  
  Proposed fix: Tek bir sabit ücret oranı kullanılır.
- **F114** (major, segment 272): “Harfi harfine sayıldı” suggests counting written characters rather than directly counting input sizes.  
  Proposed fix: Girdi boyutlarının doğrudan sayımla belirlenmesi (Değişiklik 1)
- **F115** (critical, segment 278): “Fazlaya mı mal olur?” can read as a general question about actual cost, not the English hypothetical. “Küçük” also loses the distinction between small and tiny.  
  Proposed fix: [Yeni Bitcoin imzaları kullanılsaydı, maliyet çok küçük tutarlı coin’lerin değerini aşar mıydı?]
- **F116** (critical, segment 279): “Fazlaya mı mal olur?” loses the explicit hypothetical, and “küçük” understates “tiny”.  
  Proposed fix: [Yeni Bitcoin imzaları kullanılsaydı, maliyet çok küçük tutarlı coin’lerin değerini aşar mıydı?]

## Could not verify

- The cited studies’ Turkish pages were not provided, so the proposed bracketed titles could not be checked against the titles used on those pages.
- In segment 239, “most in 2023–25” could mean that Taproot hid most multisig spends in that period, or that its masking effect was most pronounced then. The supplied text does not resolve which claim is intended.

## Minimal-diff review, 2026-12-28

Segments [6, 19, 20, 23, 33, 34, 44, 45, 53, 54, 55, 56, 64, 65, 70, 72, 73, 80, 142, 143, 147, 153, 154, 157, 158, 159, 164, 165, 181, 184, 185, 188, 192, 196, 201, 217, 221, 222, 230, 231, 232, 233, 234, 239, 261, 272, 278, 279] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The Turkish text drops the study period from several cited titles, obscures some measurement units and denominators, and changes the scope or strength of several claims.

- **F117** (major, segment 19): “Yoksa her şey dolar mı?” leaves the pricing comparison implicit in a way that reads as “is everything dollars?” in Turkish. The question is whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F118** (major, segment 20): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F119** (major, segment 33): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F120** (major, segment 34): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F121** (major, segment 44): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F122** (major, segment 45): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F123** (major, segment 53): “İşlemlerin tamamı” reads as “all transactions.” “Whole transactions” identifies the unit being classified: each transaction as a whole.  
  Proposed fix: size-class-transaction-usd (her işlem bir bütün olarak)
- **F124** (major, segment 54): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F125** (major, segment 55): “İşlemlerin tamamına değil” can mean that the bands are not applied to all transactions. The contrast is between classifying an individual output and classifying a transaction as a whole.  
  Proposed fix: size-class-transaction-usd ile aynı dolar cinsinden tutar aralıkları kullanılır; ancak her işlem bir bütün olarak değil, her çıktı ayrı ayrı sınıflandırılır.
- **F126** (major, segment 56): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F127** (major, segment 65): “İşlemlerin tamamına uygulanır” suggests that the bands are applied to all transactions. The English says that each transaction is classified as a whole rather than output by output.  
  Proposed fix: size-class-output-usd ile aynı dolar cinsinden tutar aralıkları kullanılır; ancak çıktılar ayrı ayrı değil, her işlem bir bütün olarak sınıflandırılır.
- **F128** (major, segment 70): “Kraken XBTUSD günlük çubuğu” does not clearly identify the daily price record that determines whether a UTC day is covered.  
  Proposed fix: <b>Kapsam:</b> Kraken XBTUSD için günlük fiyat özeti bulunan UTC günleri (6 Ekim 2013'ten 8 Aralık 2026'ya); diğer günler sınıflandırılmaz.
- **F129** (major, segment 72): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F130** (major, segment 73): “Yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlandırılıyor?]
- **F131** (major, segment 80): “Tam dolara kırpma” does not make clear that the fractional part is discarded, rather than rounded to the nearest dollar.  
  Proposed fix: dolar tutarlarının kesirli kısmını atmak oranı biraz yükseltir.
- **F132** (critical, segment 142): The Turkish title in brackets omits “In 2014–25,” leaving the finding and its recent narrowing without the study period.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F133** (critical, segment 143): The Turkish title in brackets omits “In 2014–25,” leaving the finding and its recent narrowing without the study period.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F134** (major, segment 147): “Yılda harcanan çıktılar” names the outputs but not the count used as the numerator. The string of modifiers in “yıllık ortalama günlük ... sayısının ortalaması” also obscures which average is calculated first.  
  Proposed fix: <b>Formül:</b> (yılda harcanan çıktı sayısı) ÷ ilgili tutar aralığındaki harcanmamış çıktılar için her yıl ayrı ayrı hesaplanan günlük ortalama çıktı sayılarının ortalaması
- **F135** (critical, segment 153): The Turkish title in brackets omits “In 2014–25,” leaving the finding and its recent narrowing without the study period.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F136** (critical, segment 154): The Turkish title in brackets omits “In 2014–25,” leaving the finding and its recent narrowing without the study period.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F137** (critical, segment 157): In “her çıktı eşit ağırlıklı, günde 144 bloğa bölünür,” the nearest subject of “bölünür” is each output. The calculation divides the equally weighted mean block-height difference by a rate of 144 blocks per day.  
  Proposed fix: Bir dönemde harcanan her çıktı için, çıktının harcandığı bloğun yüksekliğinden oluşturulduğu bloğun yüksekliği çıkarılır. Her çıktıya eşit ağırlık verilerek hesaplanan bu farkların ortalaması, 144 blok/gün değerine bölünür.
- **F138** (critical, segment 164): The Turkish title in brackets omits “In 2014–25,” leaving the finding and its recent narrowing without the study period.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F139** (critical, segment 165): The Turkish title in brackets omits “In 2014–25,” leaving the finding and its recent narrowing without the study period.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha sık harcandı, ancak dönemin sonlarına doğru fark azaldı]
- **F140** (major, segment 181): “Daha fazla sayılır” can read as counting a large transaction multiple times. The English says that it carries more weight in the percentile calculation.  
  Proposed fix: yüzdelik dilimler blok ağırlığı üzerinden hesaplanır, bu yüzden büyük bir işlem küçük bir işleme göre hesaplamada daha fazla ağırlık taşır.
- **F141** (critical, segment 217): “Dolar fazlalığı” sounds like a surplus of dollars rather than an excess share of amounts that are round in dollars. “Puan” leaves the unit unclear, and “günlerle ve ... günleriyle” obscures that 2.54 and 2.53 refer to two separate restrictions, in that order.  
  Proposed fix: 10.000 $ altındaki tutarların dolar cinsinden yuvarlak olma payının beklenenin ne kadar üzerinde olduğu, yalnızca hafta içi günler veya yalnızca yayımlanmış kur verisi bulunan günler alındığında daha düşüktür: tüm günlerde 2,72 yüzde puan olan fark, bu iki durumda sırasıyla 2,54 ve 2,53 yüzde puandır. Her iki durumda da üç testin de geçme ölçütü karşılanır.
- **F142** (major, segment 233): “Ortaya çıkan çoklu imza payı” can sound like an emerging share of signatures. The measure is the share of spent coins whose multisignature condition is revealed. The heading also says “coin” without naming bitcoin.  
  Proposed fix: Bitcoin coin'lerinin tutarına göre, harcanan coin'ler içinde çoklu imza koşulu açığa çıkanların payı
- **F143** (critical, segment 234): “Harcamaların payı” can be read as a share of expenditure or of money spent. The unit is a share by count of spends, not by value.  
  Proposed fix: <code>revealed-multisig-share-by-coin-size</code> · sürüm 1, 22 Aralık 2026 · harcanan coin'lerin sayısı üzerinden pay
- **F144** (critical, segment 239): “En çok 2023–25'te” makes “most” a comparison between periods: “most often in 2023–25.” The likely reading is that the limitation can affect a majority of multisig spends within 2023–25. “Çoklu imza harcamaları” also risks suggesting purchases rather than coins moved under a multisignature condition.  
  Proposed fix: Taproot, harcanan coin'lerin çoklu imza koşuluna bağlı olduğunu gizleyebilir (2023–25'te çoklu imza koşuluyla harcanan coin'lerin çoğunda);
- **F145** (major, segment 272): “Girdi boyutları doğrudan sayıldı” can mean that the sizes themselves were counted. The English says that the input sizes were used as they were.  
  Proposed fix: girdi boyutları hesaplamada olduğu gibi kullanıldı (Değişiklik 1)
- **F146** (critical, segment 278): “Fazlaya mı mal olur?” leaves the hypothetical condition unstated, making this read as a general question about costs. “Değerinden” also leaves open whether the comparison is to a fiat valuation rather than to the bitcoin contained in the coins.  
  Proposed fix: [Yeni Bitcoin imzaları kullanılsaydı, maliyetleri çok küçük tutarlı coin'lerde bulunan bitcoin miktarını aşar mıydı?]
- **F147** (critical, segment 279): “Fazlaya mı mal olur?” leaves the hypothetical condition unstated. “Değerinden” does not identify the bitcoin contained in the coins as the amount being compared with the cost.  
  Proposed fix: [Yeni Bitcoin imzaları kullanılsaydı, maliyetleri çok küçük tutarlı coin'lerde bulunan bitcoin miktarını aşar mıydı?]

## Minimal-diff review, 2026-12-29

Segments [280, 281, 282, 283, 284, 285, 286, 287, 288] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Yalnızca aşağıdaki düzeltmelerden sonra yayımlanabilir. Başlık iki ayrı ölçüyü tek ölçü gibi gösteriyor; yöntem metninde ise fiyat hareketinin hangi iki çıktı arasında ölçüldüğü, yüzde sınırlarının neye uygulandığı ve yüzde puanın hangi çiftlere dayandığı netleştirilmeli.

- **F148** (critical, segment 280): «Dolar değerini ve bitcoin miktarını koruyan … fazlalık» ifadesi, iki koşulu birden karşılayan tutarlar için tek bir fazlalık hesaplandığını düşündürüyor. İngilizce, dolar değeri ve bitcoin miktarı için ayrı sonuçları adlandırıyor.  
  Proposed fix: Fiyat dalgalanmalarında tekrarlanan tutarlar: Dolar değeri korunan çiftlerin payı ile bitcoin miktarı korunan çiftlerin payı için beklenene göre ayrı ayrı hesaplanan fark
- **F149** (critical, segment 281): «Dalgalanma çiftlerinin yüzde puanı» ifadesi, iki fiyat dalgalanmasının eşleştirildiğini düşündürüyor. Eşleştirilenler çıktılardır; yüzde puan, aralarında ölçüte uyan bir fiyat hareketi bulunan çıktı çiftlerinin payındaki farkı ifade eder.  
  Proposed fix: <code>recurring-amount-dollar-excess</code> · sürüm 1, 28 Aralık 2026 · fiyat hareketi ölçütünü karşılayan çıktı çiftlerinin payındaki fark, yüzde puan cinsinden (her 100 fiyat hareketi başına)
- **F150** (major, segment 282): «Aynı alıcı betiğe yinelenen seriler» neyin tekrarlandığını belirsiz bırakıyor ve sözlükte değiştirilmeden bırakılması gereken «script» terimini «betik» olarak veriyor. «Neredeyse hiç değişmeyenler» de fiyatın sakin olduğu döneme ilişkin koşulu seriler yerine tek tek çıktılara bağlıyor gibi okunabiliyor.  
  Proposed fix: Aynı alıcı script'e ait yinelenen çıktı serileri (her birinin tutarı 1.000 sats'ın üzerinde olan, sayıma alınmış 4 ila 500 çıktı; kaydırmalı bir kurala göre ardışık çıktılar arasında en az yedi gün; fiyatın sakin olduğu zamanlarda sats cinsinden tutarlar neredeyse hiç değişmez: fiyat değişiminin %5'in altında kaldığı en az iki çıktı çiftinde tutardaki mutlak logaritmik değişimin medyanı en fazla 0,02) için
- **F151** (critical, segment 282): «Sats tutarı %0,5 içinde» ve «USD değeri %2 içinde» ifadeleri, yüzdelerin tutar ve değerdeki değişime uygulanan üst sınırlar olduğunu açıkça söylemiyor.  
  Proposed fix: Bitcoin tarafı: Bu çiftler arasında, sats cinsinden tutarın en fazla %0,5 değiştiği çiftlerin payı. Dolar tarafı: Geri kalan çiftler arasında, ABD doları cinsinden değerin en fazla %2 değiştiği çiftlerin payı.
- **F152** (major, segment 282): «Aynı takvim yılı, seri yaşı, aralık ve dalgalanma grubundaki tabakanın çiftleri» ifadesi, fiyat değişimlerinin yalnızca dört ölçüte göre aynı tabakaya giren çiftler arasında karıştırıldığını belirsiz bırakıyor.  
  Proposed fix: Fiyat değişimleri, takvim yılı, seri yaşı, iki çıktı arasındaki süre ve fiyat hareketi grubu bakımından aynı tabakaya giren çiftler arasında rastgele yeniden dağıtılır. Bu büyüklükteki tüm fiyat hareketleri aynı gruptadır. Her paydan, 100 permütasyonda hesaplanan karşılık gelen payın ortalaması çıkarılır; bu ortalama rastlantı düzeyidir.
- **F153** (critical, segment 282): «Dalgalanma çiftlerinin yüzde puanı» sonuç birimini iki dalgalanmanın eşleştirilmesine bağlıyor gibi okunuyor. Yüzde puan farkı, fiyat hareketi ölçütünü karşılayan çıktı çiftlerinin payı üzerinden ifade ediliyor.  
  Proposed fix: Sonuç, fiyat hareketi ölçütünü karşılayan çıktı çiftlerinin payındaki fark olarak, yüzde puan cinsinden verilir.
- **F154** (critical, segment 284): «Yinelenen serilerde, günlük kapanış fiyatının … yükseldiği ya da … düştüğü» ifadesi, fiyat değişiminin serinin genelinde değil, her bir çiftteki iki çıktı arasında ölçüldüğünü açıkça belirtmiyor. «Dalgalanma çiftleri» de eşleştirilenlerin çıktılar olduğunu belirsizleştiriyor.  
  Proposed fix: <b>Payda:</b> Yinelenen serilerde sayıma alınan ardışık çıktı çiftlerinden, günlük kapanış fiyatının iki çıktı arasında %20 veya daha fazla yükseldiği ya da %16,67 veya daha fazla düştüğü çiftler
- **F155** (major, segment 285): «Alıcı betiklerin … (betiğin …)» ifadesi, örneklemi tanımlayan ve sözlükte değiştirilmeden bırakılması gereken «script» terimini değiştiriyor.  
  Proposed fix: Alıcı script'lerin ayrı tutulan yarısı (script'in SHA-256 hash'inin ilk baytı tek sayı olanlar)
- **F156** (major, segment 286): «Alıcı betikler … bir betik» ifadesi, sözlükte değiştirilmeden bırakılması gereken «script» terimini değiştiriyor.  
  Proposed fix: Alıcı script'ler kişi değildir: Bir script bir borsaya, bir hizmete ya da otomatik bir sisteme ait olabilir.
- **F157** (critical, segment 286): «Hiçbir şeyin değiştirmediği tutarlar» ifadesi, değişikliğe yol açan bir etken bulunmadığına ilişkin nedensel bir iddia gibi okunuyor. Sınırlılık, tutarın hiç değişmediği çiftlerin de bitcoin tarafına dahil edilmesidir.  
  Proposed fix: Dolar değerinin korunması, dolar cinsinden düşünüldüğünü göstermez; bitcoin tarafına, tutarın hiç değişmediği çiftler de dahildir.
