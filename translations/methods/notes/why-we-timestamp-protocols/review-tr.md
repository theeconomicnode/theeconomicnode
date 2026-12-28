# Translation review: /tr/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `789ce592427f63f372a850d6016e2e32b32499c34ab098d865a279cc3296c9cf`; 16533 tokens in, 6016 out; about $0.09.

## Verdict

Only after the fixes below. The standalone description needs to identify the confirming run in plain Turkish, and the methods note needs clearer wording for the result classifications and for changes made after results were seen.

## Findings

- **F1** (major, segment 2): “Doğrulama çalıştırmasından” reads like an unexplained software operation in a standalone description. The English refers to the occasion on which the study's tests are run to assess the result.  
  Proposed fix: Her çalışmanın testlerini, sonuçları sınamak üzere uygulamadan önce neden yazıya geçirdiğimiz, bu yazılı plana Bitcoin blokzincirinde neden zaman damgası vurduğumuz, zaman damgasının neyi kanıtladığı ve nerede eksik kaldığımız.
- **F2** (major, segment 6): “Üzerindeki tarihin ... damgalandığını” suggests stamping a date already on the envelope, and “iki tarafın da denetlemediği” describes lack of oversight rather than lack of control. The analogy is about a person outside either side's control putting the date on the sealed envelope.  
  Proposed fix: <b>Örneğin:</b> maç oynanmadan önce tahmininizi bir zarfa koyup zarfı mühürlediğinizi ve taraflardan hiçbirinin kontrolü altında olmayan birinin zarfa tarih damgası vurduğunu düşünün. İlk çalışmalarımızın planları, nihai testleri çalıştırılmadan önce, Aralık 2026'da bu şekilde kaydedildi.
- **F3** (critical, segment 11): “Mutlaka” adds an explicit guarantee to “something will look surprising.” The English uses an unmodified future.  
  Proposed fix: Onu yıla, çıktı büyüklüğüne, günün saatine ya da script türüne göre bölün; bir şey şaşırtıcı görünecektir.
- **F4** (major, segment 18): In “hangi sonucun doğrulandı, daha dar, sıfır sonuç (null) ya da sonuçsuz sayılacağı,” the unmarked finite verb “doğrulandı” reads as a statement that a result was confirmed, rather than as one of four prospective classification labels.  
  Proposed fix: hangi sonucun “doğrulandı”, “daha dar”, “sıfır sonuç (null)” ya da “sonuçsuz” olarak sınıflandırılacağı.
- **F5** (critical, segment 35): “Keşif amaçlı olarak yeniden etiketlenir” can mean that the analysis is relabelled for exploratory purposes. The English says the analysis itself is reclassified as exploratory after a change made once results are known.  
  Proposed fix: Sonuçlar görüldükten sonra yapılan her değişiklik kayda geçirilir ve etkilenen analiz yeniden sınıflandırılarak “keşif amaçlı analiz” olarak etiketlenir.
- **F6** (major, segment 38): In the translated study title, “hepsi dolar mı?” can ask whether the things themselves are dollars. The comparison is between pricing in bitcoin and pricing everything in dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa tüm fiyatlar dolar cinsinden mi?]
- **F7** (major, segment 39): “Harcanıyor” is the first use of “spent” on this page and lacks the required gloss. In ordinary Turkish it can be read as spending on purchases, whereas the study title refers to bitcoin moving on the blockchain, not necessarily as payment.  
  Proposed fix: Immediately after “bu standardı karşılamadı.” add: “Burada ‘harcanmak’, bitcoin'in blokzincir üzerinde aktarılması anlamına gelir; bu aktarımın bir ödeme olması gerekmez.”
- **F8** (major, segment 39): The repeated standalone noun “çalıştırma” does not identify what was run. In this disclosure that reference matters: the timestamps are compared with when the study tests were run, not with a software operation or the timestamping process itself.  
  Proposed fix: Replace “çalıştırmadan on saniye önce” with “testler yürütülmeden on saniye önce”; “çalıştırmadan sonra” with “testler yürütüldükten sonra”; “çalıştırmalarından sonra” with “ilgili testler yürütüldükten sonra”; “çalıştırmadan önce mi sonra mı” with “testler yürütülmeden önce mi, yürütüldükten sonra mı”; and “çalıştırma başlayamıyor” with “testler başlatılamıyor”.
- **F9** (major, segment 45): “Hepsi dolar mı?” again leaves it unclear whether the comparison concerns the things being priced or the currency in which their prices are set.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa tüm fiyatlar dolar cinsinden mi?]
- **F10** (major, segment 60): The suggested citation substitutes “Sonuçları görmeden önce testlerimizi neden sabitliyoruz?” for the original publication title. The citation must retain the exact English title and give the Turkish title in square brackets.  
  Proposed fix: The Economic Node (2026). Why do we fix our tests before we see the results? [Sonuçları görmeden önce testlerimizi neden sabitliyoruz?]. Yöntem notu. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- The two OpenTimestamps commands referenced in segments 26–27 were not supplied, so their preservation in the translation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [11, 19, 39, 42] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should make clear that the first studies reused data already examined during exploration, anchor the public ledger cutoff to December 13, and identify the trials in the reference as clinical trials.

- **F11** (critical, segment 19): “Daha önce keşif amacıyla kullandığımız” says the data had been used for an exploratory purpose, rather than explicitly saying they had already been examined. That prior examination is why the confirming run counts as a pre-specified check, not a held-out confirmation. “Bu da onu” also leaves unclear what is being classified.  
  Proposed fix: İlk çalışmalarımızda doğrulama çalıştırmasında, keşif aşamasında daha önce incelediğimiz veriler kullanıldı. Bu nedenle bu çalıştırma, ayrılmış verilerle doğrulama değil, daha önce incelenmiş veriler üzerinde önceden belirlenmiş bir kontroldü.
- **F12** (critical, segment 39): In “O güne kadar dondurduğumuz tüm protokolleri 13 Aralık'ta,” the phrase “O güne kadar” can point back to December 10, the date in the preceding sentence. The English says the ledger included every protocol frozen by December 13.  
  Proposed fix: 13 Aralık'ta, o tarihe kadar dondurduğumuz tüm protokolleri, gerçek tarihleriyle ve her birine zaman damgasının çalıştırmadan önce mi sonra mı vurulduğu bilgisiyle birlikte herkese açık protokol defterimize ekledik; hiçbir tarih değiştirilmedi.
- **F13** (major, segment 42): “Deneyler” can mean experiments generally. Here “trials” refers specifically to the clinical trials discussed in the citation and called “klinik deneyler” earlier on the page.  
  Proposed fix: Bu şart, 1 Temmuz 2005'te veya sonrasında katılımcı kaydına başlayan klinik deneyler için geçerlidir.
