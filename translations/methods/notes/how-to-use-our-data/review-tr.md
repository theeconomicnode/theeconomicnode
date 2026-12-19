# Translation review: /tr/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8e3595f7e65d9732addeafb1e38de316f626f699b23192d17b5a35d624c33acb`; 9385 tokens in, 4183 out; about $0.03.

## Verdict

Only after the fixes below. The translation preserves the reported figures and the distinction between exploratory observations and confirmed findings, but several passages obscure what readers should do or how the data and the chance correction should be understood.

## Findings

- **F1** (major, segment 2): “kendi sorularınızı deneyin” sounds like testing the questions themselves rather than using the data to investigate questions of your own.  
  Proposed fix: ve kendi sorularınızı bu verilerle araştırın.
- **F2** (major, segment 5): “kendi sorunuzu denemek” does not clearly convey investigating a question of your own, and “her çalışmanın arkasındaki veri de birlikte gelir” is a broken construction that obscures what is published alongside each study.  
  Proposed fix: Bir çalışmanın dayandığı sayılara kendiniz bakmak veya verilerden yararlanarak kendi sorunuzu araştırmak ister misiniz? Yayımladığımız her çalışmaya, çalışmanın dayandığı veriler de eşlik eder. Bu verileri kayıt olmadan, her amaçla ücretsiz kullanabilirsiniz.
- **F3** (major, segment 12): “bunu sizin için bir yapay zekâdan yapmasını mı istiyorsunuz?” is grammatically broken and obscures the option of asking an AI to do the coding for you.  
  Proposed fix: Biraz kod kullanmakta rahat mısınız ya da bu işi sizin yerinize bir yapay zekâya mı yaptırmak istersiniz?
- **F4** (major, segment 19): “düz dosyalardır” can be read as a claim about file format, such as flat files. The English means the data is available directly as files, without an API key or registration.  
  Proposed fix: Veriler <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a> altında yayımlanır. Dosyalara doğrudan erişebilirsiniz; API anahtarı veya kayıt gerekmez.
- **F5** (major, segment 20): “yeni veriler yeni bir yol alır” uses “yol almak,” which means to make progress or travel, rather than stating that the new version is published at a different URL path.  
  Proposed fix: Bir çalışma düzeltilir veya genişletilirse yeni veriler için yeni bir URL yolu (<code>/v2/</code>) kullanılır;
- **F6** (major, segment 22): “UTC günü, işlem biçimi [...] ve dolar büyüklük sınıfı [...] başına” does not clearly say that the counts are grouped by all three fields or that the size class is based on the output amount in dollars.  
  Proposed fix: Tablo, işlem çıktılarını UTC gününe, işlem biçimine (<code>simple</code>, <code>batch</code>, <code>consolidation</code>, <code>other</code>) ve çıktı tutarının dolar cinsinden sınıfına (<code>small</code>: 100 $ altı, <code>mid</code>, <code>large</code>: 10.000 $ üzeri) göre gruplandırarak sayar.
- **F7** (major, segment 24): “Dolar yuvarlaklığı [...] düzeltilir” makes it sound as if dollar rounding itself is adjusted. The formula adjusts the measured share of round amounts to account for chance.  
  Proposed fix: Dolar cinsinden yuvarlak tutarların payı rastlantı etkisine göre düzeltilir: net pay <code>(usd_near − usd_bg / 2) / n</code> değeridir, çünkü bazı tutarlar tesadüfen dolar cinsinden yuvarlak bir değere yakın olabilir.
- **F8** (major, segment 27): “tesadüf düşüldükten sonra” does not clearly say that the reported dollar share is adjusted for the contribution of chance.  
  Proposed fix: (rastlantı etkisine göre düzeltildikten sonra)

## Could not verify

- The Python, DuckDB and R code blocks are not included in the supplied segments, so their contents and reported outputs could not be checked.
