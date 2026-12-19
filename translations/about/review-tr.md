# Translation review: /tr/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `28a8e847d36c5410eed220b6fec57dc215b86dfc6c7fe93f413ef96664dda3a3`; 7987 tokens in, 4366 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish observing transactions from obtaining them and state unambiguously who is accountable for publication and who performs the additional AI reviews.

## Findings

- **F1** (major, segment 10): “Gözlemle elde edildiği” says the transactions themselves are obtained through observation. The English says they are observed in the public record rather than reported by the people involved.  
  Proposed fix: Bu nedenle Bitcoin, onaylanmış işlemlerinin her biri bir örneklemde değil, eksiksiz ve herkese açık bir kayıtta yer alan az sayıdaki parasal sistemden biridir. Bu işlemlere ilişkin bilgiler kişilerin kendi beyanlarından değil, gözlemden gelir.
- **F2** (major, segment 24): “Kurucumuz ve Araştırma Direktörümüz” can read as two people sharing responsibility. The singular verbs in the English establish that one person holds both roles and is accountable for publication.  
  Proposed fix: Araştırma Direktörü olarak da görev yapan kurucumuz araştırma sorularını seçer, her yayını yayımlanmadan önce onaylar ve yayımladıklarımızdan sorumludur.
- **F3** (critical, segment 24): “İncelemelerde … görev alır” says the second developer's AI systems take part in reviews. The English explicitly says that those systems perform reviews.  
  Proposed fix: Araştırma çalışmasının çoğunu (analiz, kod yazımı, taslak hazırlama, yeniden üretim ve incelemeler) yapay zekâ sistemleri yapar; buna, ikinci ve ayrı bir geliştiricinin yapay zekâ sistemlerinin yaptığı incelemeler de dahildir.

## Could not verify

- The official titles of the linked pages are not supplied, so I could not verify whether any link text is a formal title subject to the bilingual-title rule.
- In segment 33, the English does not settle whether “Bitcoin and technology companies” means Bitcoin itself plus technology companies, or Bitcoin companies plus technology companies.
