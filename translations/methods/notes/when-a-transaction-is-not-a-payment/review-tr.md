# Translation review: /tr/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bec28b91fc6b9d6b774c7bf6f98d0fbd153c9798586d4902e8bb0e719cc00014`; 8712 tokens in, 6813 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to restore several distinctions central to the note: outputs versus payments, withdrawals versus the transactions that batch them, and a consistent measurement method versus an unchanged measured value.

## Findings

- **F1** (major, segment 1): “İşlem ne zaman ödeme değildir” turns the title into a direct question, suggesting that the note tells readers how to determine whether a transaction is a payment. The English names the circumstances the note discusses.  
  Proposed fix: Bir işlemin ödeme olmadığı durumlar
- **F2** (major, segment 2): “Çıktılar neden ödeme değildir” drops “on-chain,” and “toplu işlem” names a transaction rather than the practice of batching payments.  
  Proposed fix: Zincir üzerindeki çıktılar neden ödeme değildir: para üstü, ödemelerin toplu işlenmesi, birleştirme ve kendine aktarımlar; bunların Bitcoin ölçümlerini nasıl çarpıttığı ve çalışmalarımızda bunları nasıl ele aldığımız.
- **F3** (major, segment 4): “İşlem ne zaman ödeme değildir” repeats the direct question in segment 1 instead of naming the circumstances discussed.  
  Proposed fix: Bir işlemin ödeme olmadığı durumlar
- **F4** (major, segment 5): “Bitcoin cinsinden fiyatlama yapan var mı?” replaces the cited study’s English title. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [Bitcoin cinsinden fiyatlama yapan var mı?]</a>
- **F5** (major, segment 11): “100.000 sat'lık” and “30.000 sat” alter the fixed unit label “sats.”  
  Proposed fix: 100.000 sats değerindeki bir coin'den 30.000 sats ödemek için
- **F6** (critical, segment 11): “bunlardan hangisinin, eğer biri ise” does not clearly preserve “which, if either”: the chain cannot establish whether either output represents a payment, let alone which one.  
  Proposed fix: Tek bir ödeme amaçlanmış olabilir, ancak zincir iki çıktı kaydeder ve bu çıktılardan herhangi birinin bir ödemeyi temsil edip etmediğini, ediyorsa hangisinin temsil ettiğini belirleyemez.
- **F7** (major, segment 12): “Toplu işlem” names the resulting transaction rather than the practice of batching, and “para çekme taleplerini işleyen” shifts the example from processing withdrawals to processing requests for withdrawals.  
  Proposed fix: <b>Ödemeleri toplu işleme.</b> Birçok müşteriye aynı anda ödeme yapan bir hizmet, örneğin para çekme işlemlerini işlerken, ücretlerden tasarruf etmek için tek bir işleme düzinelerce ya da yüzlerce çıktı koyabilir.
- **F8** (major, segment 14): “bir yabancıya ödeme yapmak” can be read as paying a foreign national. The comparison is with paying someone the sender does not know.  
  Proposed fix: kişinin tanımadığı birine ödeme yapmasıyla aynı görünür
- **F9** (major, segment 15): “onları fonlayan veya sonuçlandıran işlemler” renders settlement as generic completion rather than the financial settlement of the off-chain payments.  
  Proposed fix: yalnızca bu ödemeleri fonlayan veya bunlara ilişkin hesaplaşmayı sağlayan işlemler aracılığıyla görünür
- **F10** (major, segment 17): “1.000 sat veya daha fazla” alters the fixed unit label “sats” in the eligibility threshold.  
  Proposed fix: en az 1.000 sats
- **F11** (critical, segment 24): “daha fazla toplu para çekme işlemi” can mean more batch transactions. The English alternative explanation is more individual withdrawals of dollar amounts processed in batches, not necessarily more batches.  
  Proposed fix: “Yuvarlak dolar tutarlı çıktılar”ın artması, daha fazla kişinin dolar cinsinden tutarlar seçtiği anlamına gelebilir ya da yalnızca dolar cinsinden tutarlar için toplu işlenen para çekimlerinin sayısının arttığı anlamına gelebilir.
- **F12** (major, segment 25): “tüm dolar büyüklükleri” does not clearly tell readers that the percentages pool all output values measured in dollars, and “10.000 sat'ın” alters the fixed unit label “sats.”  
  Proposed fix: 2025 için aynı tabloda, dolar cinsinden tüm tutar aralıkları birlikte değerlendirildiğinde, basit işlemlerdeki çıktıların %4,5'i 10.000 sats tutarının tam katıydı; toplu işlemlerde bu oran %3,8, birleştirmelerde %2,7 idi.
- **F13** (major, segment 26): “Biçim karışımı daraltır” reads as if transaction shape changes the underlying mix. The point is that grouping by shape narrows the mix being measured without identifying purpose.  
  Proposed fix: İşlem biçimine göre gruplama, bir arada değerlendirilen işlemlerin çeşitliliğini azaltır. Ancak işlemlerin amacını ortaya koymaz.
- **F14** (major, segment 28): “tuhaf tutar” means a strange amount. In this heuristic, “odd” contrasts with “round” and means a non-round amount.  
  Proposed fix: yuvarlak tutarın ödeme, yuvarlak olmayan tutarın ise para üstü olduğunu varsayar
- **F15** (critical, segment 29): “bu da başlı başına bir eğilim ekler” states the effect as an unqualified consequence. “Would introduce” describes what would happen if the study used these heuristics.  
  Proposed fix: Bu kuralları kullansaydık, değişen hata oranları ölçüme ayrı bir eğilim katardı.
- **F16** (critical, segment 29): “verilerin bunu ayıramadığını” leaves it unclear whether the data cannot distinguish the dollar and bitcoin shares or cannot isolate change. The limitation concerns change.  
  Proposed fix: Bu nedenle çalışma, para üstü dahil her çıktıyı sayar ve para üstünün dolar payını ya da bitcoin payını değiştirebileceğini, ancak verilerden para üstünü ayrı olarak saptamanın mümkün olmadığını açıkça belirtir.
- **F17** (critical, segment 30): “ölçüm 2013'te ve 2025'te aynıdır” can be read as saying the measured value was the same in both years. The English says the measure was defined the same way in both years.  
  Proposed fix: Buna karşılık, ölçüm 2013 ve 2025 için aynı şekilde tanımlanır ve ölçümün içinde kimsenin örtük varsayımı yer almaz.
- **F18** (major, segment 33): “Ana sayılar kendi popülasyonunu belirtir” does not clearly convey that each headline figure identifies the set of observations it covers. “Popülasyon” can also suggest people rather than outputs or transactions.  
  Proposed fix: Öne çıkarılan sayısal sonuçların hangi gözlem kümesini kapsadığı belirtilir; örneğin “basit işlemlerde değeri 100 doların altında olan çıktılar”.
- **F19** (major, segment 37): “UTC günü, işlem biçimi ve dolar büyüklüğü sınıfı başına” leaves the joint grouping unclear and does not plainly identify the last dimension as a range of values in dollars. “10.000 sat'ın” also alters the fixed unit label “sats.”  
  Proposed fix: Dosya, UTC günü, işlem biçimi ve dolar cinsinden tutar aralığının her bir birleşimi için çıktı sayısını verir. Bu betik yalnızca Python'un standart kütüphanesini kullanır ve her işlem biçimindeki çıktıların tüm çıktılar içindeki payını ve o biçimdeki çıktıların ne kadarının 10.000 sats tutarının tam katı olduğunu yazdırır:
- **F20** (critical, segment 40): “tablosunun toplamlarıdır” describes the reported shares as sums rather than shares calculated from aggregated table data.  
  Proposed fix: Yukarıdaki paylar, çalışmanın yayımlanmış tablosundaki veriler toplulaştırılarak hesaplanmıştır; konuyu örneklemek için verilmiştir ve yeni bulgular değildir.
- **F21** (major, segment 53): “[İşlem ne zaman ödeme değildir]” repeats the question framing from segments 1 and 4 in the translated title used for citation.  
  Proposed fix: When a transaction is not a payment [Bir işlemin ödeme olmadığı durumlar].

## Could not verify

- The table body and the script body are not included in the supplied segments, so their rendering could not be checked.
- The linked dataset, README, and other linked pages were not supplied, so their contents and the wording of any cross-referenced headings could not be checked.
