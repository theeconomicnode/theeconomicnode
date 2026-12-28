# Translation review: /tr/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9b15c0b610b1e21d00e1f039c8228bfe6a351e87d768625f1350e22e1dbae52b`; 11862 tokens in, 3851 out; about $0.03.

## Verdict

Only after the fixes below. The description and main finding must distinguish the number of coins spent from how often coins were spent, and the description must retain the comparison that defines the finding.

## Findings

- **F1** (critical, segment 2): “Daha sık harcandı” reports spending frequency rather than a greater number of coins spent and drops the comparison with immediately adjacent times. The standalone description also leaves “bitcoin coin'leri” and “harcandı” unexplained, so readers could mistake the counted pieces for whole bitcoins and the movements for payments. The proposed comparison follows the complete wording in segment 8.  
  Proposed fix: Blokzincir, herhangi birinin bekleyip beklemediğini gösteremez. 2015–2018'de, geldikten yaklaşık bir saat (altı ila yedi blok) sonra harcanan, yani blokzincirde aktarılan, bitcoin parçalarının (coin'lerin) sayısı, bu zamanın hemen öncesinde ya da hemen sonrasında harcananların sayısından fazlaydı.
- **F2** (major, segment 6): “Harcanmayı bekleyen” leaves the technical sense of “spent” unexplained at its first use in the body. A reader could take it to mean making a payment rather than moving bitcoin on the blockchain.  
  Proposed fix: Coin, henüz harcanmamış ayrı bir bitcoin parçasıdır. Burada harcanmak, zincir üzerinde aktarılmak demektir; bu, mutlaka bir ödeme yapıldığı anlamına gelmez.
- **F3** (critical, segment 8): “Daha çok coin geldikten … daha sık harcandı” can be read as saying that more coins arrived and that spending was more frequent. The English compares counts of coins spent at different times after arrival.  
  Proposed fix: 2015'ten 2018'e kadar, geldikten yaklaşık bir saat (altı ila yedi blok) sonra harcanan coin'lerin sayısı, bu zamanın hemen öncesinde ya da hemen sonrasında harcananların sayısından fazlaydı.
- **F4** (major, segment 8): “Bu artış büyük ölçüde azalmıştı” can suggest that growth in spending slowed. “That bump” refers to the excess in the count around the one-hour mark relative to the immediately adjacent times.  
  Proposed fix: 2022–2025'e gelindiğinde, bir saat civarında görülen bu fazlalık büyük ölçüde ortadan kalkmıştı.
- **F5** (major, segment 13): “Çalışmadan yazıldı” can mean “was written without doing any work,” rather than making clear that the answer is based on the linked study.  
  Proposed fix: Bu yanıt, <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual?</a> [Bir saat sonra bitcoin olağandan daha sık mı harcandı?] başlıklı çalışmaya dayanır (21 Aralık 2026).

## Could not verify

- The English description in segment 2 ends at “than just before o”. Its exact continuation and whether any further text follows cannot be verified from the supplied description; segment 8 supplies the complete comparison used in the proposed fix.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description needs to make clear that the finding concerns a count of coins, that the comparison is with the times immediately before and after, and that the difference—not the coins—mostly disappeared.

- **F6** (critical, segment 2): “Daha çok harcandı” can mean that a greater amount of bitcoin was spent, rather than that more individual coins were spent. “Öncesine veya sonrasına göre” also drops “just” from both sides of the comparison.  
  Proposed fix: 2015–2018 döneminde, geldikten yaklaşık bir saat (altı ila yedi blok) sonra harcanan bitcoin coin'leri, hemen önce ya da hemen sonra harcananlardan sayıca fazlaydı
- **F7** (critical, segment 2): “Çoğu silindi” reads as “most of them were erased,” with the coins as the apparent referent. The English says that the difference in coin counts largely faded.  
  Proposed fix: ; bu fark büyük ölçüde azaldı.
- **F8** (major, segment 2): In the standalone description, “bitcoin coin'leri” does not explain that these are separate pieces of bitcoin, “geldikten” leaves their point of arrival unstated, and “harcandı” can be read as a purchase rather than movement on the blockchain.  
  Proposed fix: In the corrected first clause, replace “geldikten” with “blokzincirde kayda geçtikten” and “harcanan bitcoin coin'leri” with “harcanan (yani blokzincirde aktarılan) bitcoin coin'leri (ayrı bitcoin parçaları)”.
- **F9** (major, segment 15): “Boyutlara” is a literal rendering of “sizes” that does not clearly refer to analysis offerings with different scopes.  
  Proposed fix: <a href="/work-with-us/">Farklı kapsamlardaki analizleri ve örnek soruları inceleyin</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Çeviri, ancak aşağıdaki düzeltmelerden sonra çeviri olarak etiketlenip yayımlanabilir. Açıklama ve gövde metni, ölçülen şeyin harcanan coin sayısı olduğunu açıkça belirtmeli; açıklama ayrıca karşılaştırılan zaman aralıklarını ve yıllar sonra azalan şeyin ne olduğunu doğru aktarmalıdır.

- **F10** (critical, segment 2): “Daha çok harcandı” ifadesi, harcanan coin sayısı yerine harcanan bitcoin miktarının veya harcama sıklığının arttığı izlenimini veriyor. “Öncesine veya sonrasına” da karşılaştırmanın hemen önceki ve hemen sonraki zaman aralıklarıyla yapıldığını belirtmiyor.  
  Proposed fix: 2015–2018 döneminde, blokzincirde kayda geçtikten yaklaşık bir saat (altı ila yedi blok) sonra harcanan bitcoin coin'lerinin sayısı, bu zaman aralığının hemen öncesinde veya hemen sonrasında harcananların sayısından fazlaydı.
- **F11** (critical, segment 2): “Yıllar sonra çoğu yoktu” ifadesi, coin'lerin çoğunun ortadan kaybolduğu şeklinde okunabilir. İngilizce, karşılaştırmada görülen sayı farkının büyük bölümünün ortadan kalktığını söylüyor.  
  Proposed fix: Yıllar sonra bu sayı farkının büyük bölümü ortadan kalkmıştı.
- **F12** (major, segment 2): Tek başına gösterilen açıklamada “bitcoin coin'leri” ayrı bitcoin parçalarını ifade edecek şekilde açıklanmıyor; “harcandı” ise ödeme yapıldığı izlenimini verebilir.  
  Proposed fix: Düzeltilen ilk cümlede “harcanan (yani blokzincirde taşınan)” ve “bitcoin coin'lerinin (ayrı bitcoin parçalarının)” ifadelerini kullanın.
- **F13** (critical, segment 8): “Daha çok coin geldikten” ifadesi, daha fazla coin'in geldiği şeklinde okunuyor; “daha sık harcandı” ise ölçülen sonucu bir sıklık olarak veriyor. İngilizce, belirtilen zaman aralıklarında harcanan coin sayılarını karşılaştırıyor.  
  Proposed fix: 2015'ten 2018'e kadar, blokzincirde kayda geçtikten yaklaşık bir saat (altı ila yedi blok) sonra harcanan coin'lerin sayısı, bu zaman aralığının hemen öncesinde ya da hemen sonrasında harcananların sayısından fazlaydı.
