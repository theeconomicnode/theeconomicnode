# Translation review: /tr/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f1785d09d7efc051f5da2d01e26f13c254306c42341eb03842de380f529d87a6`; 9524 tokens in, 3752 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between looking at results and merely seeing them, and make clear that the data used for confirmation had already been examined.

## Findings

- **F1** (major, segment 1): “Testlere sonuçları görmeden” drops “our” and changes “before looking at the results” to “before seeing the results.” The English describes when the authors look at the results, not whether they have seen them at all. Segment 4 already translates the same title faithfully.  
  Proposed fix: Testlerimize sonuçlara bakmadan önce neden zaman damgası vuruyoruz
- **F2** (critical, segment 9): “Testler sonuçlar görüldükten sonra seçilirse” limits the warning to tests chosen after someone has actually seen the results. The English applies once the results are visible.  
  Proposed fix: Testler sonuçlar görülebilir hâle geldikten sonra seçilirse
- **F3** (critical, segment 17): “Daha önce keşfettiğimiz verileri” says the authors previously discovered the data, not that they had already examined it. Prior examination is why this counts as a pre-specified check rather than a held-out confirmation.  
  Proposed fix: Şimdiye kadarki çalışmalarımızda doğrulama için daha önce incelediğimiz verileri kullandık. Bu nedenle yapılan, ayrılmış verilerle doğrulama değil, önceden belirlenmiş bir kontroldür; her çalışma bunu belirtir.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their preservation could not be checked.
