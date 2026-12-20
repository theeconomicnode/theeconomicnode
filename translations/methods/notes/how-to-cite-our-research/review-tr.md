# Translation review: /tr/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `334bd99805b1b8febb82f2b82ed4554e11112bf992237faa31cae8246b4f0a65`; 13523 tokens in, 1967 out; about $0.02.

## Verdict

Only after the fixes below. The search description should say that BibTeX and RIS files are provided, and the body should preserve the distinction between observed round amounts and rounding activity, and between qualifying a finding and narrowing its scope.

## Findings

- **F1** (major, segment 2): “hazır atıflar, BibTeX, RIS ve bulgu bağlantılarıyla” omits “files,” leaving standalone readers to guess what BibTeX and RIS refer to and what the guide provides.  
  Proposed fix: Bitcoin üzerine bir çalışma hakkında mı yazıyorsunuz? Çalışmayı, verilerini veya numaralı bir bulguyu nasıl kaynak göstereceğinizi öğrenin. Rehberde hazır atıflar, BibTeX ve RIS dosyaları ile bulgulara bağlantılar yer alıyor.
- **F2** (critical, segment 23): “bitcoin tutarlarının yuvarlanmasındaki düşüş” can read as a decline in the act of rounding amounts. The finding concerns how often amounts were round when expressed in bitcoin, not whether anyone rounded them.  
  Proposed fix: Bu çalışmanın numaralı bulgularından biri, bitcoin cinsinden yuvarlak tutarlara daha seyrek rastlanmasıdır. Bu bulgunun <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">kendi bağlantısı</a> vardır.
- **F3** (critical, segment 25): “kapsamı sınırlandırıldı” and “bulgunun kapsamını sınırlandırırsa” restrict “qualified” and “qualifies” to a narrowing of scope. A later study can also qualify a finding by adding a caveat without narrowing its scope.  
  Proposed fix: Use “(desteklendi, çekince eklendi, çelişen sonuç bulundu vb.)” for the status examples and “Durum ise güncel değerlendirmedir ve sonraki bir çalışma bulguyu yeniden üretirse, bulguya bir çekince getirirse veya bulguyla çelişirse değişir.” for the sentence about status changes.

## Could not verify

- Whether the Turkish study pages display the interface label “Cite this study” as written in segments 8 and 13.
- The BibTeX and dataset entries, Python snippet and output referred to in segments 16, 20 and 26–27 were not supplied for comparison.
