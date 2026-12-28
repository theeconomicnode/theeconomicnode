# Translation review: /tr/licence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d5a5ed3e59fc2ffe0668ea2078777e89e2f0419d16ea687a77eac9c1d355212b`; 12189 tokens in, 2391 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows one reuse permission, misstates when the MIT notice must be kept, and changes the version identifier in the attribution example. The CC0 explanation and two other usage conditions also need clearer Turkish.

## Findings

- **F1** (major, segment 4): “Üzerine ekleme yapabilirsiniz” limits “build on it” to adding to the existing material. The English also permits using the research as the basis for new work.  
  Proposed fix: Araştırmamızı, para kazanmak amacıyla bile, ücretsiz olarak kopyalayabilir, paylaşabilir ve kendi çalışmalarınıza temel olarak kullanabilirsiniz.
- **F2** (critical, segment 13): “Kodun önemli kopyalarında” makes the notice requirement depend on whether the copies are important, rather than on how much of the code they contain.  
  Proposed fix: Kodun tamamını veya kayda değer bir bölümünü içeren kopyalarla birlikte telif hakkı ve lisans bildirimini de muhafaza edin.
- **F3** (major, segment 15): “Public domain dedication” is an explanatory gloss, not part of the fixed identifier. Leaving it in English removes the Turkish reader’s explanation of what CC0 does.  
  Proposed fix: <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 Universal (kamu malı olarak kullanıma sunma)</a>
- **F4** (critical, segment 19): “Sürüm 1,0” treats “1.0” as a decimal number. It is a version identifier and must retain its dot in the attribution example.  
  Proposed fix: sürüm 1.0
- **F5** (major, segment 20): “Çalışmamızı kullanımınızı” is grammatically malformed and obscures the second part of the caution: readers must not imply endorsement of their use of the work.  
  Proposed fix: Lütfen sizi ya da çalışmamızı kullanmanızı onayladığımızı ima etmeyin.
- **F6** (major, segment 22): “O materyal kendi şartlarını korur” does not clearly tell readers that third-party material remains subject to its own terms of use.  
  Proposed fix: ve bu materyal kendi kullanım koşullarına tabi olmaya devam eder.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [13, 19, 20] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Turkish needs to preserve where the license notice must be kept and the full scope of the non-endorsement instruction.

- **F7** (major, segment 13): “Kopyalarında … koruyun” reads as requiring the notice to be kept inside the copies. The English says to keep it with the copies, not necessarily inside them.  
  Proposed fix: Telif hakkı ve lisans bildirimini, kodun kayda değer bir bölümünü içeren kopyalarla birlikte bulundurun.
- **F8** (critical, segment 20): “Çalışmamızı nasıl kullandığınızı onayladığımızı” narrows the non-endorsement instruction to approval of how the work is used. The English also prohibits implying endorsement of the use itself.  
  Proposed fix: Lütfen sizi ya da çalışmamızı kullanmanızı desteklediğimiz izlenimini vermeyin.
