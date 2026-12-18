# Translation review: /tr/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `145b5836436734f46e5e9ac7499a052766661a9888f10b7ce66d840127fb1aef`; 23661 tokens in, 9156 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to clarify several measurement rules and limitations, distinguish a pre-set threshold from a predicted result, and restore the original inline formulas.

## Findings

- **F1** (critical, segment 18): “Gerçek değerin içinde olma olasılığı” can be read as the probability of being inside the true value. The limitation is about the probability that the true value lies inside the interval.  
  Proposed fix: Bu, gerçek değerin bu aralıkta olma olasılığının yüzde 95 olduğu anlamına gelmez.
- **F2** (critical, segment 50): “Fark yaklaşık iki saate kadar çıkabilir” leaves the reference for the two-hour limit unclear. Here it bounds the reversal of timestamp order, not the difference between a timestamp and true time.  
  Proposed fix: Zaman damgalarını madenciler belirler; blok sırasına göre daha sonra gelen bir bloğun zaman damgası, önce gelen bir bloğunkinden yaklaşık iki saate kadar daha erken olabilir. Bu fark iki haftaya kıyasla küçüktür. Ölçü, blokların ne kadar dolu olduğunu değil, geliş hızını gösterir.
- **F3** (major, segment 89): “100.000.000” and “10.000” change the notation inside an inline formula that must be kept verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F4** (critical, segment 101): “Bir yılda tüketilen coin sayısı” can be read as a count from one particular year, whereas the numerator is a count per year. “Bu ortalama yıllar üzerinden alınır” also leaves the denominator's two levels of averaging unclear.  
  Proposed fix: Her yıl için, banttaki harcanmamış coinlerin günlük ortalama sayısını hesaplarız. Yıl başına tüketilen coin sayısını bu yıllık ortalamaların ortalamasına böleriz.
- **F5** (major, segment 120): “Bu fırsat için harekete geçtiklerine” can mean the miners acted to obtain the opportunity. The title says there is no sign they acted on the opportunity the reset already presents.  
  Proposed fix: Replace the second sentence in brackets with “Madencilerin bu fırsatı değerlendirdiğine dair bir işaret yok”.
- **F6** (major, segment 133): “Bu fırsat için harekete geçtiklerine” shifts the claim from acting on an existing opportunity to acting to obtain it.  
  Proposed fix: Replace the second sentence in brackets with “Madencilerin bu fırsatı değerlendirdiğine dair bir işaret yok”.
- **F7** (major, segment 148): “Bu fırsat için harekete geçtiklerine” shifts the claim from acting on an existing opportunity to acting to obtain it.  
  Proposed fix: Replace the second sentence in brackets with “Madencilerin bu fırsatı değerlendirdiğine dair bir işaret yok”.
- **F8** (major, segment 156): “Farktan hareketle, dönemdeki diğer blokların aynı değeriyle karşılaştırılır” makes the resulting measure sound like the thing being compared. The comparison is between the last block's time-gap figure and the corresponding figure for the other blocks.  
  Proposed fix: Dönem başına saniye cinsinden ölçülür: Son blok ile komşu blokları arasındaki zaman farkı, dönemdeki diğer bloklar için aynı şekilde hesaplanan değerle karşılaştırılır.
- **F9** (major, segment 162): “Bu fırsat için harekete geçtiklerine” shifts the claim from acting on an existing opportunity to acting to obtain it.  
  Proposed fix: Replace the second sentence in brackets with “Madencilerin bu fırsatı değerlendirdiğine dair bir işaret yok”.
- **F10** (major, segment 188): “1.000” changes the notation inside an inline formula that must be kept verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F11** (major, segment 202): “10.000” changes the notation inside an inline formula that must be kept verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F12** (critical, segment 214): “Coin sayılır” can mean “is considered a coin” or “is included in the count,” instead of specifying that the coin is counted as round. “Şansın yerine geçen, … payın yarısını” also leaves it unclear whether the full comparison-band share or half of it is the chance estimate.  
  Proposed fix: Günün kapanış fiyatı üzerinden değeri, 0,50 dolardan başlayan (1, 2, 2,5 veya 5) × 10ⁿ dolar biçimindeki hedef tutarlardan birine en fazla yüzde 1 uzaklıktaysa, coin yuvarlak sayılır. Değeri bu hedeflerden yüzde 3–5 uzakta olan coinlerin payının yarısını rastlantı payının tahmini olarak çıkarırız. Değeri 0,50 doların altındaki coinler toplam coin sayısına dahildir ancak hiçbir zaman yuvarlak sayılmaz.
- **F13** (critical, segment 261): “Büyük olacağına karar verdiğimiz sonucun büyüklüğü” reads as deciding before the test that the result will be large enough. The English says that what is decided beforehand is the size that would count as large enough.  
  Proposed fix: Bir sonucun dikkate alınmaya değer olması için yeterli sayılacak, testten önce belirlediğimiz büyüklük.
- **F14** (major, segment 267): “Bu fırsat için harekete geçtiklerine” shifts the claim from acting on an existing opportunity to acting to obtain it.  
  Proposed fix: Replace the second sentence in brackets with “Madencilerin bu fırsatı değerlendirdiğine dair bir işaret yok”.
- **F15** (major, segment 303): “Kuralı geçti” does not clearly say that the result met the prewritten criterion, and “veriler sonuca bağlayamadı” leaves unclear what the data could not settle. These phrases define two result labels.  
  Proposed fix: Desteklendi: Sonuç, testi uygulamadan önce yazdığımız ölçütü karşıladı. Çözülemedi: Aralık çok genişti ya da eşiğin hem altına hem üstüne uzanıyordu; bu nedenle veriler bu konuda bir sonuca varmaya yetmedi. Dışlandı: Aralığın tamamı, önemli olan en küçük etkinin altında kaldı.
- **F16** (major, segment 331): “Bandın bir yılda harcadığı sats” makes the size band the spender. The numerator is the amount spent from coins in that band; the band is a classification, not an actor.  
  Proposed fix: Banttaki coinlerden bir yılda harcanan sats miktarı, banttaki günlük ortalama sats miktarına bölünür. Devir oranının 10 olması, banttan günlük ortalama mevcudun on katı kadar sats harcandığı anlamına gelir. Bu, her coinin on kez hareket ettiği anlamına gelmez.
- **F17** (major, segment 341): “Hash değerlerini ve sürüm geçmişini içeren ölçülerin tam kaydı” reads as the full registry of those measures that contain hashes and version history. The English says the full registry itself includes that information.  
  Proposed fix: Ölçülerin tam kaydı, hash değerleri ve sürüm geçmişiyle birlikte <a href="/methods/measures/">ölçüler sayfamızda</a> yer alır.

## Could not verify

- Whether the separate Turkish accessibility labels are inserted into the rendered HTML, and whether the live links, filters, and citation buttons work.
- Whether the implementation in segment 214 applies × 10ⁿ to all four multipliers. The English does not show the grouping explicitly; the stated $0.50 starting point supports the grouping in the proposed fix.
