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

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The changed segments need to preserve the limits of what the record shows, make the measurement timing and statistical adjustment clear, and retain the English title in the citation.

- **F7** (critical, segment 5): “Hangi ülkeden olduğunu” can mean where the person is from. The English says the record does not show the country from which the bitcoin was moved.  
  Proposed fix: Kayıt, bitcoin'i kimin, neden ya da hangi ülkeden taşıdığını göstermez; çünkü bu bilgiler hiçbir zaman kayda geçirilmedi.
- **F8** (major, segment 30): “Bir zincir ölçüsü onlara yanıt veriyormuş” is unclear: “zincir ölçüsü” can sound like a measurement of the chain itself, and “onlara” makes it sound as though the measurement answers limitations rather than questions.  
  Proposed fix: Bu sınırların bazılarını gözden kaçırmak kolaydır; çünkü zincir üzerindeki bir ölçüm, kayda dayanarak yanıtlanamayan bu tür sorulara yanıt veriyormuş gibi görünür.
- **F9** (major, segment 30): “Daha çok mu, daha az mı harcanıyor?” can be read as asking about the amount of bitcoin moved. The following clause makes clear that the study measures how often coins are spent.  
  Proposed fix: [Bitcoin eskisine göre daha sık mı, daha seyrek mi harcanıyor?]
- **F10** (critical, segment 35): “Her çeyreğin başında … tüm zinciri yeniden kurdu” can be read as saying that the chain was rebuilt at the start of each quarter. The quarter start is the point at which coins were counted as existing, not the date of the rebuild.  
  Proposed fix: ardından, her çeyreğin başlangıcında mevcut olan ve en az 1.000 sats içeren her coin'i ölçmek için tüm zinciri yeniden kurdu.
- **F11** (major, segment 35): “Çalışmanın çıkarılan veri kümesi” can suggest a dataset that was removed. The limitation is that the data extracted for the study did not contain what the size-scaled test needed.  
  Proposed fix: Yuvarlak bitcoin tutarlarına ilişkin ve tutarın büyüklüğüne göre ölçeklenen bir test için gereken veriler, çalışma için alınan veri kesitinde yer almıyor; bu yüzden sorunun o kısmı daha sonraki bir taramaya kadar sınanmamış kalıyor.
- **F12** (critical, segment 42): “Tesadüf düşüldükten sonra” does not say what was subtracted. The reported percentages are net of the share expected to be round by chance.  
  Proposed fix: Küçük çıktılar içinde dolar cinsinden yuvarlak olanların payı, tesadüfen yuvarlak olması beklenen pay çıkarıldığında, 2025'in en sakin günlerinde %5,5, en oynak günlerindeyse %1,2'ydi.
- **F13** (critical, segment 42): “Gözden kaçan tespit” suggests that a detection went unnoticed, rather than that some round amounts were not detected. “Bitcoin cinsinden yuvarlak payı” can be read as a rounded share denominated in bitcoin, rather than the share of outputs with round bitcoin amounts.  
  Proposed fix: Bu farkın bir kısmı dolar cinsinden yuvarlak tutarların tespit edilememesinden, bir kısmı ise faaliyetlerin farklı olmasından kaynaklanır; çünkü oynak günlerde bitcoin cinsinden yuvarlak tutarlı çıktıların payı da arttı.
- **F14** (major, segment 42): “Her saat ya da her blok için fiyatlar ayırabilir” leaves it unclear what would be separated and can be read as allocating prices. The English says finer-grained price data could separate the two effects.  
  Proposed fix: Günlük fiyatlarla bu iki etki tam olarak ayrılamaz; saatlik ya da blok başına fiyat verileri, bu iki etkiyi birbirinden ayırmaya olanak verebilir.
- **F15** (major, segment 55): “Daha çok mu, daha az mı harcanıyor?” can be read as asking how much bitcoin is spent. The very next sentence identifies frequency as the subject of the study.  
  Proposed fix: [Bitcoin eskisine göre daha sık mı, daha seyrek mi harcanıyor?]
- **F16** (major, segment 70): The citation replaces “Which Bitcoin questions can the public record answer?” with the Turkish title. Citations to The Economic Node pages must retain the exact English title and put the translation in square brackets.  
  Proposed fix: The Economic Node (2026). Which Bitcoin questions can the public record answer? [Bitcoin'in herkese açık kaydı hangi soruları yanıtlayabilir?]. Yöntem notu. https://theeconomicnode.com/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/
