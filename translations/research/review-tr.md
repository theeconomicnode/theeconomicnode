# Translation review: /tr/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `775bc5642930ae76d0f2cf533c2ab1f2a8484d52e52263c9a462e7e5dd6ee72c`; 9733 tokens in, 3088 out; about $0.03.

## Verdict

Only after the fixes below. The translation must make clear what the register lists, that it is the definitive index of the project's publications, and how the timing of protocols and Bitcoin timestamps relates to the tests.

## Findings

- **F1** (major, segment 4): “Her biri bulgusunu tek cümleyle vererek” makes each study, rather than the register, the source of the one-sentence summary. “Hiçbir şey bulamayan ya da beklediğimizden azını bulan sonuçlar” makes the results themselves do the finding and obscures which results are included.  
  Proposed fix: Yayımladığımız tüm çalışmalar burada en yeniden en eskiye doğru sıralanır ve her çalışmanın bulgusu tek cümleyle özetlenir. Bir şey saptanmadığında ya da sonuç beklediğimizden daha sınırlı kaldığında da sonuç listelenir.
- **F2** (major, segment 6): “Yetkili dizin” reads as an authorized index, not the definitive index readers should rely on.  
  Proposed fix: Yayımladığımız her şey için esas alınacak dizin bu kayıttır.
- **F3** (major, segment 8): “Çalıştırmadan önce” leaves unclear what was run. The English says the protocol was fixed before the tests were run.  
  Proposed fix: Testler yürütülmeden önce belirlenmiş bir protokole göre sınanan özgün ampirik bulgular.
- **F4** (critical, segment 21): “Çalıştırmadan önce alınmış” leaves the run unnamed and can refer to when the timestamp was obtained. The English specifies that the timestamp itself was made before the tests were run.  
  Proposed fix: <b>Yöntem ve dondurulmuş protokolü.</b> Testler ve geçme/kalma kuralları, bunların ne zaman belirlendiğini gösteren kanıtla birlikte sunulur. Bu kanıt, varsa testler yürütülmeden önce Bitcoin üzerinde oluşturulmuş bir zaman damgası, yoksa kendi iç kaydımızdır. Çalışma, hangisinin kullanıldığını belirtir.
- **F5** (critical, segment 29): “Bitcoin zaman damgasının çalıştırmadan önce mi sonra mı alındığı” can be read as when the timestamp was obtained rather than when it was created, and leaves unclear what was run. The ledger distinguishes timestamps created before the tests from those created after them.  
  Proposed fix: Herkese açık protokol defterimiz, dondurduğumuz her protokolün parmak izini ve gerçek tarihlerini listeler; Bitcoin zaman damgasının testler yürütülmeden önce mi sonra mı oluşturulduğunu da belirtir.

## Could not verify

Nothing listed.
