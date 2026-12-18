# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `504de7fafdf7035347cb1b3ab92f8f15a386622aaed060a128ed28a59f7a7b96`; 9240 tokens in, 5084 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what a study did not show and what it cannot show, between observing round amounts and observing how they were rounded, and between Bitcoin’s difficulty adjustment and a reset to zero.

## Findings

- **F1** (major, segment 2): “Çalışmalarımızı, ne bulduklarını ve neyi göstermediklerini kısaca listeler” can be read as describing the studies’ collective findings and limits. The English specifies what each study found and what each does not show, and describes the list itself as short.  
  Proposed fix: Bitcoin'i para olarak ele alan bir soruyla başlayın. Her okuma yolu, o soruyla ilgili çalışmalarımızın kısa bir listesini sunar ve her çalışmanın ne bulduğunu ve neyi göstermediğini belirtir.
- **F2** (critical, segment 5): “Neleri gösteremediklerini” reads as what the studies failed to show, whereas “what they cannot show” states a limit on what the studies can establish.  
  Proposed fix: Aşağıdan bir soru seçin; ilgili çalışmaları, bu çalışmaların bulgularını ve neleri gösteremeyeceğini inceleyin.
- **F3** (critical, segment 30): “Tutarların nasıl yuvarlandığını gösterir” reads as saying that the chain reveals the rounding procedure. The English wording is ambiguous in isolation, but the surrounding segments describe an observable pattern: the units in which recorded amounts are round.  
  Proposed fix: Zincir, tutarların hangi birimlerde yuvarlak değerlere denk geldiğini gösterir.
- **F4** (major, segment 37): “Doğrudan bir test henüz yapılmadı” says only that a direct test has not been conducted. It drops the forward-looking statement that a direct test is still to come.  
  Proposed fix: Bu sorunun doğrudan testi ise daha sonra gelecek.
- **F5** (major, segment 48): “Kurallara uymalarını bekler” narrows “to behave” to formal rule compliance, even though miners can game the rules without breaking them. “Kuralları esnetmek kazanç sağladığında” also drops the point that the rules themselves provide the reward.  
  Proposed fix: Bitcoin'in kuralları, anonim ve birbiriyle rekabet eden madencilerden düzgün davranmalarını bekler. Kurallar, onları esnetenlere kazanç sağladığında, madenciler kuralları esnetiyor mu?
- **F6** (major, segment 49): “Madencilik zorluğu sıfırlaması” suggests resetting difficulty to zero or to an initial value rather than readjusting it. “Bunu kullandıklarına” can then read as using the adjustment itself, rather than acting on the temptation to game it.  
  Proposed fix: [Bitcoin'de madencilik zorluğunun yeniden ayarlanması, madencileri bu ayarı kendi lehlerine çevirmeye özendiriyor. Bunu yaptıklarına dair bir işaret yok]
- **F7** (critical, segment 50): “Sıfırlamalardan önce” misidentifies the events before which the study found no meaningful slowdown: they are difficulty readjustments, not resets to zero.  
  Proposed fix: blokların geliş hızı, zorluk yeniden ayarlanmadan önce kayda değer ölçüde düşmedi
- **F8** (major, segment 51): “İki haftada bir yapılan zorluk sıfırlamasını kendi lehlerine çevirmek” suggests a reset on a fixed two-week schedule and can include merely benefiting from it. The study tests for coordinated manipulation of the difficulty readjustment in the two-week cycle.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Madencilerin iki haftalık döngüde yeniden yapılan zorluk ayarını manipüle etmek için birlikte hareket edip etmediğini test eder.

## Could not verify

Nothing listed.
