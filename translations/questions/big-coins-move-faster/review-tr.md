# Translation review: /tr/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `94e9eee92d565a32a29d5a478d221084d6e003fb0390b7fef21142808f1fa9c2`; 11807 tokens in, 3701 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the comparison behind the 39-fold figure, and its final sentence cannot be verified until the complete English description is supplied.

## Findings

- **F1** (critical, segment 2): “100 veya daha büyük coin'lerdeki bitcoin yaklaşık 39 kat daha sık harcandı” omits the comparison with bitcoin in the smallest coins and does not say that 100 refers to the amount of bitcoin per coin.  
  Proposed fix: On iki yıl boyunca, en az 100 bitcoin içeren coin'lerdeki (ayrı bitcoin parçalarındaki) bitcoin, en küçük coin'lerdeki bitcoine göre yaklaşık 39 kat daha sık harcandı (zincir üzerinde taşındı).
- **F2** (critical, segment 2): “Fark daraldı” omits “lately,” so readers cannot tell that the gap shrank in the later part of the period.  
  Proposed fix: Fark son dönemde daraldı.
- **F3** (critical, segment 2): “Büyük coin'ler yine de daha hızlı hareket etti” states a complete finding, but the supplied English description ends at “Big coins still.” Segment 8 contains the same finding, but it does not establish how the description ends.  
  Proposed fix: İngilizce açıklamanın devamı doğrulanana kadar “Büyük coin'ler yine de daha hızlı hareket etti.” cümlesini yayımlamayın.
- **F4** (major, segment 6): “Harcanmayı bekleyen” is the first use of the spending term in the body and lacks the required gloss. Readers may take it to mean that the bitcoin was used for a payment rather than moved on the blockchain.  
  Proposed fix: Coin, harcanmayı bekleyen ayrı bir bitcoin parçasıdır. Burada harcanmak, zincir üzerinde taşınmak demektir; bu, mutlaka ödeme yapıldığı anlamına gelmez.
- **F5** (major, segment 12): “Büyük sahipler” does not clearly identify people who hold a large amount of bitcoin. That distinction matters because the sentence contrasts coin movements with spending by those people.  
  Proposed fix: Büyük coin'lerin hareket etmesi, elinde çok miktarda bitcoin tutan kişilerin harcama yapmasıyla aynı şey değildir.
- **F6** (critical, segment 13): The bracketed title “büyük bitcoin coin'leri daha çok harcandı, fark daraldı” omits both “In 2014–25” and “lately.” In context, “daha sık” also makes clear that the finding is about frequency, not the amount spent.  
  Proposed fix: [2014–25 döneminde büyük bitcoin coin'leri daha sık harcandı, ancak fark son dönemde daraldı]

## Could not verify

- The end of the English description in segment 2 after “Big coins still.”

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Publish as a labelled translation only after the fixes below.

- **F7** (major, segment 2): In the standalone description, “coin'lerdeki bitcoin … harcandı” leaves “coin” unexplained and can make “harcandı” sound like a payment. The comparison is between how often bitcoin in the two size groups moved, whether or not a payment occurred.  
  Proposed fix: On iki yıl boyunca, en az 100 bitcoin içeren coin'lerdeki (ayrı bitcoin parçalarındaki) bitcoin, en küçük coin'lerdeki bitcoine göre yaklaşık 39 kat daha sık harcandı (yani ödeme olsun olmasın blokzincirde taşındı).
- **F8** (major, segment 15): “Boyutlara” reads as physical dimensions rather than the available scopes of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Analiz kapsamı seçeneklerine ve örnek sorulara bakın</a>
- **F9** (major, segment 16): “Çalışmadan yazıldı” can be read as “written without studying,” rather than saying that the answer is based on the cited study.  
  Proposed fix: Bu yanıt şu çalışmaya dayanıyor:
- **F10** (critical, segment 16): “On iki yıl boyunca” gives only a duration and drops the specific years “2014–25” from the translated study title.  
  Proposed fix: Replace “On iki yıl boyunca” with “2014–25 döneminde” in the bracketed title.
- **F11** (major, segment 16): “Daha çok harcandı” can be read as saying that a greater amount of bitcoin was spent, whereas the study title refers to more frequent spending.  
  Proposed fix: Replace “daha çok harcandı” with “daha sık harcandı” in the bracketed title.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yalnızca aşağıdaki düzeltmelerden sonra çeviri olarak yayımlanabilir. Açıklamada 39 katlık karşılaştırmanın hangi coin'leri kapsadığı ve eşitliğin neye dayandığı açık olmalı; metin, harcanmanın mutlaka bir ödeme olmadığını belirtmeli ve atıftaki tarih aralığını korumalıdır.

- **F12** (critical, segment 2): “100 bitcoin veya daha büyük coin'ler” ifadesi, eşiğin her bir coin'in içerdiği bitcoin miktarına uygulandığını açık söylemiyor. “Eşit miktarlar için” ifadesi de eşit olanın iki gruptaki toplam bitcoin miktarı olduğunu belirtmiyor.  
  Proposed fix: On iki yıl boyunca, aynı toplam bitcoin miktarı esas alındığında, 100 bitcoin veya daha fazlasını içeren coin'ler, incelenen en küçük coin'lere göre yaklaşık 39 kat daha sık harcandı.
- **F13** (major, segment 2): Tek başına gösterilen açıklamada “coin'ler” ayrı bitcoin parçaları olarak tanımlanmıyor ve “harcandı” gerçek bir ödeme yapıldığı izlenimini verebiliyor.  
  Proposed fix: İlk “coin'ler” kullanımını “coin'ler (ayrı bitcoin parçaları)”, “harcandı” ifadesini ise “harcandı (yani zincir üzerinde taşındı; bunun bir ödeme olması gerekmez)” olarak yazın.
- **F14** (major, segment 8): “Harcanmayı bekleyen” tanımı, burada “harcandı” denirken bir ödeme değil, zincir üzerindeki bir hareketin sayıldığını açıklamıyor. Bu yüzden 39 katlık fark ödeme sıklığına ilişkin bir bulgu olarak okunabilir.  
  Proposed fix: Burada coin, harcanmayı bekleyen ayrı bir bitcoin parçasıdır. Harcanmak, zincir üzerinde taşınmak anlamına gelir; bunun bir ödeme olması gerekmez.
- **F15** (critical, segment 16): “[Büyük bitcoin coin'leri daha sık harcandı, ama son dönemde fark azaldı]” ifadesi, İngilizce çalışma başlığındaki “In 2014–25” dönemini atlıyor. Sondaki 14 Aralık 2026, çalışma dönemi değil yayın tarihidir.  
  Proposed fix: Bu yanıt şu çalışmaya dayanıyor: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25'te büyük bitcoin coin'leri daha sık harcandı, ama son dönemde fark azaldı], 14 Aralık 2026.
