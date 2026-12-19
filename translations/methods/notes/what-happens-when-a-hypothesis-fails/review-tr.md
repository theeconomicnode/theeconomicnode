# Translation review: /tr/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cee6dae498130a4b8e8d650c7603acb6e80dc684f8d5f2abb7cd6f92483f8750`; 8183 tokens in, 3781 out; about $0.03.

## Verdict

Only after the fixes below. The description should make clear what is published and why it matters, and the warning about weak tests should use the fixed label for a null result.

## Findings

- **F1** (major, segment 2): In “yayımlanan sıfır sonuçlar, daha dar iddialar ve önemi,” the comma makes “yayımlanan” read as applying only to null results, and “ve önemi” leaves unclear what matters and drops the explicit promise to explain why. The fixed label is “sıfır sonuç (null).”  
  Proposed fix: Bitcoin çalışmalarımız tutmayan ya da yalnızca daha dar bir kapsamda tutan tahminleri nasıl ele alır: sabit karar kuralları, sıfır sonuçların (null) ve daha dar iddiaların yayımlanması ve bunların neden önemli olduğu.
- **F2** (major, segment 26): “Zayıf bir testi sıfır sonuç saymak” drops “(null)” from the fixed result label used in segment 12. In a warning that distinguishes a null from an inconclusive result, “sıfır sonuç” alone can be read as getting no result rather than assigning a specific result type.  
  Proposed fix: <b>Zayıf bir testin sonucunu sıfır sonuç (null) olarak sınıflandırmak.</b>

## Could not verify

Nothing listed.
