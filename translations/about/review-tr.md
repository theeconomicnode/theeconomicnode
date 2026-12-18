# Translation review: /tr/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `369921322674460add4bd4a59a036a737c073da42adc00e69d0eb8becc918eff`; 7960 tokens in, 5525 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the economic claims and state more precisely who performs the AI reviews, what the timestamp record documents, and whose measures are used in custom data extracts.

## Findings

- **F1** (major, segment 7): “Çıkarımlar daha geniş olabilir” suggests that the authors can draw broader inferences. The English says the research may have broader implications, while the next sentence limits what can be inferred from Bitcoin evidence alone. “Bitcoin kanıtı” can also be read as proof of Bitcoin rather than evidence drawn from it.  
  Proposed fix: Bitcoin araştırmanın aracıdır; araştırmanın sonuçları daha geniş bir anlam taşıyabilir. Her çalışma üç şeyi birbirinden ayrı tutar: Bitcoin’den elde edilen kanıtların neyi ortaya koyduğunu, bu kanıtların daha genel olarak iktisat açısından neyi düşündürebileceğini ve hangi iddiaları dile getirebilmek için başka parasal sistemlerden kanıt gerekeceğini.
- **F2** (major, segment 10): “İnsanların parasını nasıl biriktirdiğini, harcadığını ve düzenlediğini” frames all three activities as managing one's own money. The English does not restrict the organization of money to personal finances.  
  Proposed fix: Hiçbir merkezî otorite kuralları belirlemediğinde insanların nasıl tasarruf ettiklerini, nasıl harcama yaptıklarını ve parasal işlerini nasıl düzenlediklerini, ayrıca bunun paranın kendisi hakkında ne söylediğini görmek için nadir bir fırsattır.
- **F3** (major, segment 14): “Taslakların ... çoğunu” describes a majority of the drafts rather than a majority of the drafting work. The disclosure is about who does the work, not how many documents each party produces.  
  Proposed fix: <b>Yapay zekâ öncülüğünde, insan onaylı</b><span>Analiz, kod yazımı, taslak hazırlama ve inceleme işlerinin çoğunu yapay zekâ sistemleri yapar; soruları bir insan editör seçer ve her yayını o onaylar.</span>
- **F4** (major, segment 17): “Kanıt standardının talepkâr kalması” reads as a literal calque and obscures the condition that the standard for evidence must remain high.  
  Proposed fix: Yapay zekânın, iddialı ampirik araştırmayı çok daha küçük bir ölçekte mümkün kılabileceğini düşünüyoruz; ancak bunun için kanıt standardının yüksek kalması şarttır:
- **F5** (critical, segment 24): “Ayrıca ... de inceleme yapar” presents the reviews by the second developer's AI systems as an additional layer of review. The English identifies who performs the reviews without asserting a separate first layer.  
  Proposed fix: Araştırma çalışmasının çoğunu (analiz, kod yazımı, taslak hazırlama, yeniden üretim ve incelemeler) yapay zekâ sistemleri yürütür; incelemeleri ikinci ve ayrı bir geliştiricinin yapay zekâ sistemleri yapar.
- **F6** (major, segment 24): “Gerçekte aldığı kontrolleri” does not clearly say that the study lists the checks actually applied to it, rather than checks merely planned or available.  
  Proposed fix: Her çalışma, kendisine fiilen uygulanan kontrolleri listeler.
- **F7** (critical, segment 27): “Zaman damgasının ... alındığını” can refer to when someone obtained the timestamp rather than when the protocol was timestamped on Bitcoin. The latter is what the record compares with the time of the run.  
  Proposed fix: <a href="/methods/timestamps/">Zaman damgası kaydı</a>, dondurduğumuz her protokolü listeler ve o protokole çalıştırmadan önce mi yoksa sonra mı zaman damgası vurulduğunu belirtir.
- **F8** (major, segment 27): “Birini nasıl doğrulayacağınızı” leaves the reader without a clear object of verification. The English “one” also has an unclear antecedent, so the Turkish should not pick one without clarification.  
  Proposed fix: <a href="/methods/">Yöntemlerimiz</a>, bu doğrulamanın nasıl yapılacağını açıklar.
- **F9** (major, segment 29): “Sıfır sonuç (null), daha dar ve sonuçsuz olanlar” can group narrower and inconclusive results into a single category of results that are both. The English lists three separate categories.  
  Proposed fix: <a href="/research/">Araştırma kaydı</a>, sıfır sonuçlar (null), daha dar sonuçlar ve sonuçsuz kalanlar da dahil olmak üzere tüm sonuçları listeler.
- **F10** (major, segment 31): “Bu site olmasa bile çalışma atıf yapılabilir kalır” is grammatically unclear and does not explicitly convey the point of the archive: the study can still be cited if the existing site ceases to be available.  
  Proposed fix: Böylece bu site yayında kalmasa bile çalışmaya atıf yapılabilir.
- **F11** (major, segment 36): In “bir kurumun kendi kullanımı için kendi ölçümlerinden,” the second “kendi” can make the measures sound like the client organization's own. The English refers to The Economic Node's measures.  
  Proposed fix: Ayrıca bir kuruluşun kendi kullanımına yönelik özel veri kesitleri de hazırlayabilir: The Economic Node’un ölçümlerinden tek seferlik bir veri kesiti ya da bakımı yapılan ve belgelenen bir veri akışı.

## Could not verify

- Segment 27: The English does not specify what “one” refers to in “how to verify one.”
- Segment 33: “An early-stage investor in Bitcoin and technology companies” can mean an investor in Bitcoin itself and in technology companies, or an investor in Bitcoin companies and technology companies. The intended scope cannot be determined from the segment.
