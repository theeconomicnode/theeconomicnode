# Translation review: /tr/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5ccffff435b3ccfbc21cf2342323cff56ac0c508f0e035a0329c60e9da7c293c`; 5780 tokens in, 2627 out; about $0.02.

## Verdict

Only after the fixes below. The translation should identify the register as the definitive index and distinguish when a Bitcoin timestamp was created from when it was obtained.

## Findings

- **F1** (major, segment 4): “Esas dizini” can read as “main index.” The English identifies this as the definitive index, not merely the primary one.  
  Proposed fix: Sıfır sonuç (null) ve daha dar sonuçlar da dahil olmak üzere, yayımladığımız her şey için esas alınacak dizin.
- **F2** (critical, segment 20): “Çalıştırmadan önce alınmış” can mean that the timestamp was obtained before the run. The English makes the timestamp’s creation before the run the criterion, not when the authors obtained it.  
  Proposed fix: <b>Yöntem ve dondurulmuş protokolü.</b> Testler ve geçme/kalma kuralları, ne zaman belirlendiklerini gösteren kanıtla birlikte verilir: varsa testler çalıştırılmadan önce oluşturulmuş bir Bitcoin zaman damgası, yoksa kendi iç kaydımız. Çalışma, hangisinin kullanıldığını belirtir.
- **F3** (critical, segment 28): “Önce mi sonra mı alındığı” can make the ledger sound as though it reports when the timestamp was obtained. The English says it reports whether the timestamp itself predates or postdates the run.  
  Proposed fix: Herkese açık protokol defterimiz, dondurduğumuz her protokolün parmak izini ve gerçek tarihlerini listeler; ayrıca protokolün Bitcoin zaman damgasının testler çalıştırılmadan önce mi yoksa sonra mı oluşturulduğunu belirtir.

## Could not verify

Nothing listed.
