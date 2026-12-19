# Translation review: /tr/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `454fbe6630536d8e84bd60f6d2dd71f5f84b8aa781c2a26aaf202d5813ed1ccd`; 7995 tokens in, 3783 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify the scope of the data-sales disclosure, what the methods page explains how to verify, the distinction between null and inconclusive results, and the founder’s credit underwriting experience.

## Findings

- **F1** (major, segment 21): “Bireylere ait veri” can mean data belonging to individuals. The English says the project does not sell data about individuals, regardless of who owns it.  
  Proposed fix: Gösterge paneli, alım satım sinyali veya bireyler hakkında veri satmıyoruz.
- **F2** (major, segment 27): “Bu doğrulamanın nasıl yapılacağını” leaves the object of verification unstated and can be read as referring back to the study’s confirming run. In context, “verify one” most naturally refers to verifying a timestamp.  
  Proposed fix: <a href="/methods/">Yöntemlerimiz</a>, bir protokole ait zaman damgasının nasıl doğrulanacağını açıklar.
- **F3** (critical, segment 29): “Sonuçsuz kalanlar” can mean work that produced no result. The English refers to results classified as inconclusive, separately from null results.  
  Proposed fix: <a href="/research/">Araştırma kaydı</a>, “sıfır sonuç (null)”, “daha dar” ve “sonuçsuz” olarak sınıflandırılanlar da dahil olmak üzere her sonucu listeler.
- **F4** (major, segment 33): “Kredi değerlendirme (underwriting)” names credit assessment, which is only part of credit underwriting. The English describes experience in the broader credit approval function.  
  Proposed fix: büyük finans kuruluşlarında satış, operasyon ve kredi tahsisi alanlarında deneyim sahibi

## Could not verify

- Segment 27: The linked methods page was not supplied, so the intended referent of “verify one” could not be confirmed beyond the sentence context.
- Segment 33: “Bitcoin and technology companies” can mean Bitcoin itself and technology companies, or Bitcoin companies and technology companies. The supplied text does not settle which reading is intended.
