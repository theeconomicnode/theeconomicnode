# Translation review: /tr/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a2e64cf8bee2b133bbb2de5dc34344b88b9426032664c06f07b0c7851e1336a8`; 8111 tokens in, 5588 out; about $0.04.

## Verdict

Only after the fixes below. The Turkish needs to preserve the distinction between coin movement and a change of ownership, clarify the rounding comparisons, and state the reporting rules without ambiguity.

## Findings

- **F1** (major, segment 11): “Sorunun sorduğundan daha sınırlı bir biçimde” is a literal calque and does not clearly state that the prediction holds only in the more limited form.  
  Proposed fix: <b>Doğrulandı, daha dar:</b> tahmin tutar, ancak yalnızca sorunun kapsamına göre daha sınırlı bir biçimde.
- **F2** (critical, segment 16): In the translated study title, “daha hızlı el değiştiriyor” claims that coins change hands. “Move faster” describes movement without establishing a change of ownership.  
  Proposed fix: [Büyük bitcoin coin'leri daha hızlı hareket ediyor, ancak aradaki fark daraldı]
- **F3** (major, segment 16): “Küçük banknotlar,” “büyük olanlar” and “daha küçük boyuttaki coin'ler” can suggest physical size. The cash analogy concerns denomination, and the Bitcoin prediction concerns the BTC amount.  
  Proposed fix: Replace the text after the colon introducing the cash analogy with: “düşük kupürlü banknotlar sık el değiştirir, yüksek kupürlü olanlar ise çekmecelerde durur. İlk dondurulmuş testi bitcoin için de aynısını öngörüyordu: BTC tutarı daha düşük olan coin'ler, tutarı daha yüksek olanlardan daha sık harcanacaktı.”
- **F4** (major, segment 20): “10.000 sats'ın tam katlarına göre” and “1.000 sats katlarına göre” leave the role of the multiples unclear. They are two criteria for counting an amount as round in bitcoin, not filters for which small outputs are compared.  
  Proposed fix: Bitcoin cinsinden yuvarlaklık ölçütü olarak 10.000 sats'ın tam katları alındığında, 2025'te küçük çıktılar arasında dolar cinsinden yuvarlak tutarlar daha sık görülür. Daha küçük adımlı bir ölçüt olan 1.000 sats'ın katları kullanıldığında ise bitcoin cinsinden yuvarlak tutarlar hâlâ daha sık görülür.
- **F5** (major, segment 21): “Nitelendirme” can mean a characterization or label, whereas the qualification limits the scope of the finding. “Daha ince bir bitcoin ölçüsü” also obscures that the criterion uses smaller increments.  
  Proposed fix: ve kapsamı sınırlayan ifade tek cümlelik bulguda yer alır: "bitcoin cinsinden yuvarlaklık için daha küçük adımlı bir ölçüt kullanıldığında bitcoin hâlâ öndedir."
- **F6** (major, segment 23): “Test desteklenmedi olarak bildirilir, yukarı yuvarlanmaz” makes the test itself the grammatical subject of “yukarı yuvarlanmaz.” It is the percentage reduction that is not rounded up to meet the threshold.  
  Proposed fix: Testin sonucu “desteklenmedi” olarak bildirilir; azalma oranı yukarı yuvarlanmaz.
- **F7** (major, segment 24): “Yeniden çalıştırma olmayan ayrı bir düzeltme dosyası” is a literal rendering that obscures the distinction between a file explaining the error and output from a rerun.  
  Proposed fix: İlk çıktı değiştirilmeden yayımlanır. Yanındaki ayrı düzeltme dosyası hatayı açıklar; testin yeniden çalıştırılmasından elde edilmiş bir çıktı değildir.
- **F8** (major, segment 25): “Biri geçene kadar başka yıllarda, boyutlarda veya alt kümelerde arama yapılmaz” leaves it unclear what has to pass and can make “başka yıllarda” sound like when the search takes place rather than which years of data are searched.  
  Proposed fix: Başarısız bir testin ardından, karar kuralını karşılayan bir sonuç bulunana kadar başka yıllara, boyutlara veya alt kümelere ait veriler taranmaz.
- **F9** (major, segment 26): “Sonuç ‘söylenemez’dir” can be read as saying the result cannot be disclosed. The English says the test could not determine whether there was an effect.  
  Proposed fix: sonuç “etki olup olmadığı belirlenemedi”dir, “etki yok” değil
- **F10** (major, segment 42): “Her yayınla birlikte” can read as a timing statement: the note is listed each time something is published. The English says the note is listed alongside the other publications in the register.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir

## Could not verify

Nothing listed.
