# Translation review: /tr/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6c74e184ea714cb9c60bbc259108062191b0e6bf4fc9abdc260f3a8c18b69321`; 5670 tokens in, 3080 out; about $0.02.

## Verdict

Only after the fixes below. The translation can be published as a labelled translation once it distinguishes null results from numerical zero, preserves the different claims about address stability and DOI permanence, and clarifies how studies and methods notes are checked.

## Findings

- **F1** (major, segment 2): The semicolon in “ampirik çalışmalara; bulgulara, verilere ve koda” presents the findings, data and code as separate browsing categories. The English presents them as materials accompanying the studies.  
  Proposed fix: Bitcoin&#x27;in parasal yapısı, ekonomik davranışı, işlem maliyetleri ve değişen kullanımı üzerine ampirik çalışmalara, bu çalışmaların bulguları, verileri ve koduyla birlikte göz atın.
- **F2** (critical, segment 4): “sıfır ve daha dar sonuçlar” makes “null” sound like a numerical result of zero and drops the glossary’s explicit result label.  
  Proposed fix: sıfır sonuçlar (null) ve daha dar sonuçlar dahil
- **F3** (major, segment 4): “yetkili dizini” suggests an authorized index rather than the definitive index to consult for everything the project publishes.  
  Proposed fix: Yayımladığımız her şey için esas alınacak dizin; sıfır sonuçlar (null) ve daha dar sonuçlar da bu dizinde yer alır.
- **F4** (major, segment 6): “bir protokole karşı sınanan” makes the protocol sound like something the findings are tested in opposition to, rather than the standard used to test them.  
  Proposed fix: Analiz yürütülmeden önce sabitlenen bir protokole göre sınanmış özgün ampirik bulgular.
- **F5** (critical, segment 17): “kalıcı adres” upgrades “stable address” to a permanent address. The English explicitly calls the DOI permanent, but describes the version address as stable.  
  Proposed fix: <b>Sürüm ve sabit adres.</b>
- **F6** (major, segment 23): “herkese açık kaynaklara karşı kontrol edilir” obscures the role of public sources: they are the references used to check the methods notes, not something the notes are checked in opposition to.  
  Proposed fix: herkese açık kaynaklarla karşılaştırılarak kontrol edilir
- **F7** (major, segment 26): “Bitcoin zaman damgasının … geldiği” suggests when the timestamp arrived or was received. The disclosure concerns when the protocol was timestamped relative to the run.  
  Proposed fix: Herkese açık protokol defterimiz, dondurduğumuz her protokolün parmak izini ve gerçek tarihlerini, Bitcoin zaman damgasının analizden önce mi yoksa sonra mı vurulduğu bilgisiyle birlikte listeler.

## Could not verify

Nothing listed.
