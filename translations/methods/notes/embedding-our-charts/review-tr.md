# Translation review: /tr/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e0a8f2972e56aeefdbe545ea2f722dfd78036195b0fbb18b50cd6997908f23f9`; 8274 tokens in, 3486 out; about $0.03.

## Verdict

Only after the fixes below. The Turkish text should distinguish clipping a chart from a web page from cropping the chart itself, make clear how a linked image is loaded, describe the observed decline without adding a claim about its progression, and retain the English title in the citation.

## Findings

- **F1** (major, segment 17): “Bir web sayfasından kırpılsa” can be read as saying that the credit survives cropping the image itself. The English refers to clipping the chart out of a web page, not trimming the chart or its credit band.  
  Proposed fix: Kaynak belirtimi, görselin yanındaki ayrı bir açıklama değil, görselin parçasıdır. Bu nedenle görsel kopyalandığında, bir web sayfasından kırpılarak alındığında, bir belgeye yapıştırıldığında veya ekran görüntüsü alındığında kaynak belirtimi korunur.
- **F2** (major, segment 30): “Bağlamak” does not clearly mean using a web link. The heading contrasts linking to the hosted image with copying the image.  
  Proposed fix: Görselin bağlantısını kullanmak veya görseli kopyalamak
- **F3** (major, segment 31): “Adresiyle bağlanan bir görsel” obscures the distinction between displaying an image from its URL and merely providing a clickable link to it. The point is that the displayed image is loaded from the publisher’s site.  
  Proposed fix: Görseli kendi sayfanıza adresini kullanarak eklerseniz, görsel bizim sitemizden yüklenir ve yayımladığımız hâliyle görünür.
- **F4** (critical, segment 33): “Giderek daha az rastlandığını” adds the idea of a progressive decline. “Falling” states the direction of change without specifying how the decline unfolded.  
  Proposed fix: Çalışmanın ana grafiği, bitcoin cinsinden yuvarlak tutarların daha az görüldüğünü gösterir, ancak "buradaki hiçbir sonuç, mal veya hizmetlerin dolar ya da bitcoin cinsinden fiyatlandığını göstermez."
- **F5** (major, segment 48): The citation replaces “Put our charts on your website or in your slides” with a Turkish title. For citations to the publisher’s own pages, the glossary requires the English title followed by the Turkish translation in square brackets.  
  Proposed fix: The Economic Node (2026). Put our charts on your website or in your slides [Grafiklerimizi web sitenizde veya sunumlarınızda kullanın]. Rehber. https://theeconomicnode.com/methods/notes/embedding-our-charts/

## Could not verify

- The chart and its data were not supplied, so the exact measure behind “bitcoin-round amounts falling” could not be verified.
