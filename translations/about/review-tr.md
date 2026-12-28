# Translation review: /tr/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f3f68d91b960737fc9c9ff02baa924080392d41a728f5b5fc7bcc3b969e6608d`; 15509 tokens in, 6257 out; about $0.09.

## Verdict

Only after the fixes below. Several passages could mislead readers about who makes research decisions, what the project does not sell, what readers can verify, and how the project reports its results.

## Findings

- **F1** (major, segment 10): “Sözümüze güvenmeyin” tells readers not to trust the project. The English asks them not to rely on its word alone.  
  Proposed fix: Yalnızca sözümüze dayanmayın. Kendiniz görebileceğiniz üç şey
- **F2** (major, segment 16): “Kendisine sunulan tasarım kararlarını da o verir” makes it sound as though completed decisions are presented to the director. The English says the director makes the decisions on the design questions put to them.  
  Proposed fix: Yayımladıklarımızdan Kurucu ve Araştırma Direktörü sorumludur; karar vermesi için kendisine sunulan tasarım konularında da kararı o alır.
- **F3** (major, segment 18): “Kredi değerlendirme (underwriting)” conveys assessment alone. Credit underwriting also covers the lending decision and its terms; retaining the English word does not explain that distinction to a Turkish reader.  
  Proposed fix: büyük finans kuruluşlarında satış, operasyon ve kredi tahsisi alanlarında çalışma geçmişi
- **F4** (major, segment 20): “Borsa ürünleri” can be read as securities or other instruments traded on an exchange. Here “exchange products” refers to products for exchanging assets, parallel to products for custody or analytics.  
  Proposed fix: The Economic Node, finans, alım satım, saklama veya veri analizi alanlarında incelediği ürünleri satmaz.
- **F5** (major, segment 21): “Kamusal araştırma programı” can suggest a public-sector program. Here “public” distinguishes research open to everyone from work commissioned for an individual organization.  
  Proposed fix: Bunlar, bağımsız ve herkese açık araştırma programından ayrıdır.
- **F6** (major, segment 22): “Çalışmalarımızı nasıl kontrol edebilirsiniz” points to checking individual studies. The heading introduces ways to verify the project's claims about how it works, including how it handles corrections.  
  Proposed fix: Çalışma biçimimizi nasıl doğrulayabilirsiniz?
- **F7** (major, segment 26): “Hiçbir şey bulamayan sonuçlar” makes the results do the finding. “Sonuçsuz kalanlar” can then sound like studies that produced no result, rather than results that did not settle the research question.  
  Proposed fix: <b>Aranan olgu saptanmadığında da sonuçlar yayımlanır.</b> <a href="/research/">Araştırma kaydı</a>, aranan olgunun saptanmadığı, bulgunun daha dar kapsamlı olduğu ve araştırma sorusunun yanıtlanamadığı durumlar da dâhil olmak üzere her sonucu listeler.
- **F8** (major, segment 44): “Önce belirlenir” says the tests are chosen beforehand but does not convey that they are finalized before the run that confirms the result.  
  Proposed fix: <b>Kontrol edilebilir yöntemler</b><span>Testler, sonucu doğrulayan analiz yürütülmeden önce kesinleştirilir; ardından ayrı yapay zekâ inceleme sistemleri bu testleri sorgular.</span>
- **F9** (major, segment 47): “Kilitlenmiş test planları bugün çalışıyor” makes the plans sound like software executing today. The English describes their current operational status: the locked plans are in use.  
  Proposed fix: Tam düğüm şu anda çalışıyor, veri taramaları yürütülüyor ve kilitlenmiş test planları kullanımda.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should make clear which event the timestamp dates and whose public record is used to test claims about Bitcoin’s economy.

- **F10** (major, segment 24): “Bunun ne zaman yapıldığını” leaves it unclear whether the proof dates the plan’s preparation or its recording on Bitcoin’s ledger. “Zaman damgasının … geldiğini” does not resolve that distinction: the comparison is between when the proof was recorded and when the confirming analysis was run.  
  Proposed fix: Planın tarihli bir kanıtını (zaman damgası) Bitcoin'in herkese açık defterine de kaydettiğimiz çalışmalarda, bu kanıt kaydın ne zaman yapıldığını gösterir; <a href="/methods/timestamps/">zaman damgası kaydı</a>, yayımlanan her çalışmanın test planını listeler ve o planın zaman damgasının doğrulama analizinden önce mi sonra mı kaydedildiğini belirtir.
- **F11** (major, segment 37): In “herkese açık kaydıyla sınıyoruz,” the owner of the record is unclear. The English uses Bitcoin’s own public record as the evidence against which people’s statements are tested.  
  Proposed fix: İnsanların Bitcoin ekonomisi hakkında söylediklerini Bitcoin'in herkese açık kaydıyla karşılaştırarak sınıyoruz ve kullandığımız verilere ve önceki çalışmalara atıf yapıyoruz.
