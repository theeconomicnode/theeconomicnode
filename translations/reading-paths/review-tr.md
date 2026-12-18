# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `61955c5f9f2fd9cbb5bf4032e5311e065df3fe27069d791ec68ab4557ac2117e`; 9264 tokens in, 6932 out; about $0.04.

## Verdict

Only after the fixes below. The translation should make clear that the mining study observed very little shift in recorded times, not that it established that someone altered them. The fee questions and the comparisons involving coin age and round amounts also need clarification.

## Findings

- **F1** (major, segment 10): “Küçük kullanıcılar” can be read as referring to the users themselves rather than to the scale of their Bitcoin use.  
  Proposed fix: <a href="#fees">Ücretler küçük ölçekli kullanıcılar için adil mi?</a>
- **F2** (major, segment 19): “Coin'lerin yalnızca yaşlanıp yaşlanmadığını sorar” can read as asking only whether the coins aged. The question is whether aging alone accounts for the change in spending frequency.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Mevcut bitcoin'in genel olarak ne sıklıkla harcandığına bakar ve bu sıklıktaki değişimin yalnızca coin'lerin yaşlanmasıyla açıklanıp açıklanamayacağını sorgular.
- **F3** (major, segment 26): “Bitcoin'in ana yuvarlak birimleri cinsinden” reads as expressing amounts in a different unit and then checking whether they are round. The comparison is between amounts that match round dollar values and amounts that match the main round values in bitcoin.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarlarda artık dolar cinsinden yuvarlak değerlere, bitcoin cinsinden başlıca yuvarlak değerlere kıyasla daha sık rastlanıyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmesi.
- **F4** (major, segment 32): “Bitcoin'in ana yuvarlak birimleri cinsinden” obscures the comparison by making the round bitcoin values sound like units into which the amounts are converted.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarlarda artık dolar cinsinden yuvarlak değerlere, bitcoin cinsinden başlıca yuvarlak değerlere kıyasla daha sık rastlanıyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmesi.
- **F5** (major, segment 36): “Küçük kullanıcılar” can be read as referring to the users themselves rather than to the scale of their Bitcoin use.  
  Proposed fix: Ücretler küçük ölçekli kullanıcılar için adil mi?
- **F6** (major, segment 37): “Küçük gönderenlere” describes the senders as small without making clear that the question concerns people sending bitcoin on a small scale.  
  Proposed fix: Bu teklif, küçük ölçekli gönderim yapanlara olması gerekenden daha pahalıya mı mal oluyor?
- **F7** (critical, segment 50): “Kaydedilen zamanlar çok az kaydırıldı” reads as a finding that someone altered the recorded times. The English reports very little displacement without establishing that anyone deliberately changed the records.  
  Proposed fix: ve kaydedilen zamanlarda çok az kayma görüldü.
- **F8** (major, segment 59): “Bir çalışmayı soruya uydurmaya çalışmak” suggests changing the study to fit the question. The English is about not presenting a study as answering more than its evidence supports.  
  Proposed fix: Bir soru daha fazla kanıt gerektirdiğinde, bir çalışmayı kapsamını aşan bir soruya yanıt olarak sunmak yerine bunu söyleriz.

## Could not verify

- The English does not specify whether “small users” and “small senders” are defined by the amount sent, overall activity, or another measure of scale.
