# Translation review: /tr/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c40c0a8cb23377df791a3979a7ec5b65aac3797a5728677e69d3b34af530ccee`; 10316 tokens in, 6274 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve when the framework is used, identify which studies performed the analyses, and state the measurement and evidence limits as precisely as the English does.

## Findings

- **F1** (major, segment 2): “Neyi yanıtlayıp yanıtlayamadığının” reads like a question of whether the record can answer something, rather than a map of which questions it can and cannot answer. “Çalışma öncesi” also loses the specific timing: before the study is designed.  
  Proposed fix: Bitcoin'in herkese açık kaydının hangi soruları yanıtlayabildiğini ve hangilerini yanıtlayamadığını dört kategoride gösteren bir çerçeve. Bu çerçeveyi bir çalışmayı tasarlamadan önce nasıl kullandığımızı ve sizin de herhangi bir zincir üstü iddiaya nasıl uygulayabileceğinizi açıklıyoruz.
- **F2** (major, segment 33): “Bu çalışma %1'lik bir örneklemle keşif yaptı” can attribute the sampling and chain reconstruction to the current methods note. “That study” refers back to the study on how often small coins are spent.  
  Proposed fix: Daha önce anılan çalışma %1'lik bir örneklem üzerinde keşif yaptı
- **F3** (major, segment 36): “Bu çalışma” at the start of this section can make the methods note sound like the study that valued the outputs and ran the calm-day check. “That study” refers to the pricing study cited in the preceding section.  
  Proposed fix: Bir önceki bölümde son anılan çalışma, tutarların dolar cinsinden yuvarlak olup olmadığını sorar
- **F4** (critical, segment 40): “Ayrılabilir hale gelebilir” does not carry forward “tam olarak.” The English says finer-grained prices could fully separate missed detection from differences in activity, not merely make some separation possible.  
  Proposed fix: Günlük fiyatlarla bu iki etki tam olarak birbirinden ayrılamaz; saatlik ya da her blok için ayrı fiyatlar, bu etkileri tam olarak ayırmayı sağlayabilir.
- **F5** (critical, segment 43): In “Diğerlerinden yalnızca verinin nasıl üretildiğine bakılarak şüphelenilir,” “yalnızca” limits the basis for the suspicion rather than the status of the limit. “Diğerlerinden ... şüphelenilir” can also mean that the limits are doubted, whereas the English says their existence is suspected but not demonstrated.  
  Proposed fix: Diğer sınırların varlığı gösterilmiş değildir; verinin nasıl üretildiği, yalnızca böyle sınırlar olabileceğini düşündürür. Bir sınırın olası görülmesi, soruyu bir kenara bırakmak için değil, ölçüte güvenmeden önce sınama yapmak için bir nedendir. Karşılaştığımız her sınırı, türü ve kanıt durumu (varlığı gösterilmiş veya yalnızca olası görülmüş) ile birlikte sürekli güncellediğimiz bir iç kayda işleriz. Her yeni çalışmayı tasarlamadan önce bu kaydı okuruz.
- **F6** (critical, segment 49): “Fiyatın o anda ne kadar iyi bilindiğine” places “o anda” with the act of knowing. This can make the limitation sound like a question of what was known at the time, rather than how precisely the price for that moment can be established.  
  Proposed fix: tespit, o andaki fiyatın ne kadar kesin bilindiğine bağlıdır (dördüncü tür).

## Could not verify

- Whether “Neyi göstermiyor” in segment 30 matches the heading used on the Turkish study pages; those pages were not supplied.
