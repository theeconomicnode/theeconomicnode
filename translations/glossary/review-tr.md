# Translation review: /tr/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `95f3d599dfbcd1b859499e18f09250fc7b4f879833df1439f0f16c355301ce6a`; 23691 tokens in, 6013 out; about $0.05.

## Verdict

Only after the fixes below. The count-turnover definition describes a different calculation from the English formula, two methodological limitations are misstated, and three inline formulas need to be restored verbatim.

## Findings

- **F1** (major, segment 18): “Geçmişin ardışık dilimleri” suggests that the sampled stretches follow one another. The English says that stretches of history are resampled; it does not require those stretches to be adjacent to one another.  
  Proposed fix: Çalışmalarımızda bu, geçmiş verilerden alınan kesintisiz zaman dilimlerinin yeniden örneklenmesiyle elde edilen, verilerle tutarlı değerler aralığıdır. Gerçek değerin bu aralıkta olma olasılığının yüzde 95 olduğu anlamına gelmez.
- **F2** (critical, segment 50): “Öncekinin damgasından” points to the immediately preceding block. The English limitation concerns timestamps being out of block order and does not restrict the comparison to adjacent blocks.  
  Proposed fix: Zaman damgalarını madenciler belirler. Blok sıralamasında daha sonra gelen bir bloğun zaman damgası, daha önce gelen bir bloğunkinden yaklaşık iki saate kadar daha erken olabilir. Bu fark iki haftaya kıyasla küçüktür. Bu ölçü blokların geliş hızını gösterir; ne kadar dolu olduklarını değil.
- **F3** (major, segment 89): “100.000.000” and “10.000” localize separators inside protected inline code. The formula must match the English verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F4** (critical, segment 101): “Sonuç yıllar üzerinden ortalaması alınır” tells readers to average the resulting ratios across years. The English formula in segment 103 instead puts the mean of the yearly daily averages in the denominator.  
  Proposed fix: Her yıl için banttaki harcanmamış coinlerin günlük sayısının ortalaması alınır. Yıl başına tüketilen coin sayısı, bu yıllık ortalamaların ortalamasına bölünür.
- **F5** (major, segment 142): “Şansa karşı bir kontrol” reads like a safeguard against chance. The English describes checking whether chance could account for the result.  
  Proposed fix: “(şansa karşı bir kontrol)” yerine “(rastlantının sonucu açıklayıp açıklayamayacağını değerlendirmek için)” yazın.
- **F6** (major, segment 188): “1.000 sats” changes the separator inside protected inline code. The formula must match the English verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F7** (major, segment 200): In “10.000 sats altındaki coinler geçemez,” the bare “geçemez” can read as ‘cannot go above 10,000 sats.’ The English says that coins below that amount cannot qualify as round.  
  Proposed fix: Tutarı 10.000 sats'ın altında olan coinler yuvarlak sayılmaz.
- **F8** (major, segment 202): “10.000 sats” changes the separator inside protected inline code. The formula must match the English verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>

## Could not verify

- The rendered page was not provided, so I could not verify that the separately translated accessibility labels are applied or that the letter navigation and copy-citation controls work.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.11.

Only after the fixes below. The Turkish versions of one linked title omit the study period and can be read as reporting a decline rather than a narrowing gap. Several glossary entries also need to distinguish what was counted, what it was compared with, and what the evidence could establish.

- **F9** (major, segment 4): “Her ölçüyü tam olarak nasıl saydığımız” says the measures themselves are counted, rather than explaining exactly how each measure is calculated.  
  Proposed fix: Bitcoin çalışmalarımızdaki terimlerin sade açıklamaları ve her ölçütü tam olarak nasıl hesapladığımız. Her maddeye bağlantı verebilirsiniz.
- **F10** (major, segment 28): “Daha az harcama” can read as lower expenditure rather than less on-chain coin spending. “Payını aynı tutar” also leaves unclear that the age shares are held constant across years, not made equal to each other.  
  Proposed fix: Coin'lerin harcanmasını yıllar arasında karşılaştırmanın adil bir yolu. Uzun ve kısa süredir var olan coin'lerin paylarını yıldan yıla sabit tutar; böylece eski coin'lerin sayıca fazla olması, coin'lerin daha az harcandığı izlenimini vermez.
- **F11** (major, segment 78): “Yoksa her şey dolar mı?” leaves the second half of the standalone title unclear: the comparison is about the currency in which prices are stated, not about dollars generally.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F12** (critical, segment 90): “Bu yıllar boyunca” omits 2014–25 from the Turkish title and depends on outside context. “Ama son dönemde daha az” can mean that spending of big coins fell, rather than that the gap between big and small coins narrowed. The standalone title also does not identify the coins as bitcoin.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 arasında büyük bitcoin coin'leri küçüklerden daha çok harcandı, ancak son dönemde aradaki fark azaldı]
- **F13** (major, segment 116): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F14** (major, segment 122): “Grubun elindeki coin sayısı” makes the group sound like a holder. The denominator is the count of all coins in the same size group, not a group's holdings.  
  Proposed fix: Belirli bir tutar aralığında bir yılda harcanan coin'lerin sayısı, o aralıktaki toplam coin sayısıyla karşılaştırılır.
- **F15** (critical, segment 130): “Bu yıllar boyunca” omits 2014–25, and “ama son dönemde daha az” can report a decline in spending instead of a narrower gap. The standalone title also does not identify the coins as bitcoin.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 arasında büyük bitcoin coin'leri küçüklerden daha çok harcandı, ancak son dönemde aradaki fark azaldı]
- **F16** (major, segment 189): “Son bloğundaki zaman” does not clearly distinguish the time recorded on the last block from the time the block actually arrived. The measure uses the recorded time.  
  Proposed fix: İki haftalık bir dönemin son bloğunda kayıtlı zamanın, beklenenden ne kadar daha geç olduğu.
- **F17** (critical, segment 212): “Bu yıllar boyunca” omits 2014–25, and “ama son dönemde daha az” can report a decline in spending instead of a narrower gap. The standalone title also does not identify the coins as bitcoin.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 arasında büyük bitcoin coin'leri küçüklerden daha çok harcandı, ancak son dönemde aradaki fark azaldı]
- **F18** (critical, segment 231): “Sats cinsinden tam binlik” can be read as exactly one thousand sats. The measure counts every exact multiple of a thousand sats.  
  Proposed fix: Tutarı bin sats'ın tam katı olan coin'lerin payı. Bir sat, bir bitcoin'in yüz milyonda biridir.
- **F19** (major, segment 239): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F20** (major, segment 253): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F21** (major, segment 259): “Tek başına şansın vereceğini aşan kısmı” obscures the comparison: the baseline is the share expected by chance alone, not a share that chance will produce.  
  Proposed fix: Dolar değeri $20 gibi yuvarlak bir tutara yakın olan coin'lerin payının, salt rastlantıyla beklenen payı aşan kısmı.
- **F22** (major, segment 267): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F23** (major, segment 278): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F24** (major, segment 284): “İşlem; yani ... bir veya iki tutar” makes the amounts sound like a definition of the transaction rather than of its outputs. “Bunlar” then leaves unclear whether the main figures use those amounts or those transactions.  
  Proposed fix: Bir veya iki çıktısı olan işlem; her çıktı Bitcoin ağında kaydedilen bir tutarı temsil eder. Yuvarlak tutarlara ilişkin başlıca sayısal sonuçlarımız bu işlemlere dayanır.
- **F25** (major, segment 290): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F26** (critical, segment 302): “Bu yıllar boyunca” omits 2014–25, and “ama son dönemde daha az” can report a decline in spending instead of a narrower gap. The standalone title also does not identify the coins as bitcoin.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 arasında büyük bitcoin coin'leri küçüklerden daha çok harcandı, ancak son dönemde aradaki fark azaldı]
- **F27** (critical, segment 348): “Karar veremedik” makes an inconclusive test sound like the authors could not make a decision. “Önemsenmeyecek” suggests a result people can disregard, rather than an effect too small to matter.  
  Proposed fix: Bir test sonucu için sade etiketler: testimizi geçti, sonucu belirleyemedik ya da önem taşıyacak kadar büyük değildi.
- **F28** (major, segment 376): “Grubun elindeki bitcoin” and “elindekinin on katını harcadığı” make the group sound like a holder that spends bitcoin. The ratio compares the amount spent from a coin size group with the amount of bitcoin in that group.  
  Proposed fix: Bir tutar grubunda bir yılda harcanan bitcoin miktarı, o gruptaki toplam bitcoin miktarına bölünür. Sonucun 10 olması, bir yılda harcanan miktarın gruptaki bitcoin miktarının on katı olduğu anlamına gelir.
- **F29** (critical, segment 384): “Bu yıllar boyunca” omits 2014–25, and “ama son dönemde daha az” can report a decline in spending instead of a narrower gap. The standalone title also does not identify the coins as bitcoin.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 arasında büyük bitcoin coin'leri küçüklerden daha çok harcandı, ancak son dönemde aradaki fark azaldı]
- **F30** (major, segment 397): “Yoksa her şey dolar mı?” does not clearly carry the pricing comparison into the second half of the standalone title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
