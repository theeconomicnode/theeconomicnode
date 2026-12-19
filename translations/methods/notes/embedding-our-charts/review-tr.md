# Translation review: /tr/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cb76054aa093eaebcb59f7d257637a7973e830b71f87022523f3d9559078512d`; 8287 tokens in, 3029 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make clear where the attribution appears, distinguish linking to an image from copying the image itself, and avoid implying that the chart shows a decline in the size of bitcoin-round amounts.

## Findings

- **F1** (major, segment 27): “altında üç kaynak satırının tamamı bulunan … bir görsel” can put the three attribution lines below the image rather than inside it at the bottom.  
  Proposed fix: Bu, o çalışmanın ana grafiğini gösteren 1.200 × 1.376 piksellik bir görsel verir. Üç kaynak satırının tamamı görselin en alt kısmında yer alır; görsel altı inç genişliğinde basıldığında bu satırlar yaklaşık normal gövde metni boyutunda olur.
- **F2** (major, segment 30): “Görselin bağlantısını kullanmak veya kopyalamak” reads as using or copying the link. The English contrasts linking to the image with making a copy of the image itself.  
  Proposed fix: Görseli bağlantıyla kullanmak veya kopyasını almak
- **F3** (critical, segment 33): “bitcoin cinsinden yuvarlak tutarlarda düşüş” naturally reads as a decline in the size of the amounts. The finding concerns a decline in the occurrence of outputs with bitcoin-round amounts, not in the amounts themselves.  
  Proposed fix: Çalışmanın ana grafiği, bitcoin cinsinden yuvarlak tutarlı çıktılarda azalma olduğunu gösterir

## Could not verify

- Segment 33 does not specify whether the decline is measured as a count or a share of outputs, and the chart is not included in the supplied material. The proposed wording does not choose between them.
