# Translation review: /tr/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `46b5b56e30dc924c29c8d22b0dc654a6c36f0a07124b82923745b6d3fdc6704b`; 8072 tokens in, 3119 out; about $0.02.

## Verdict

Only after the fixes below. The translation should distinguish a decline in the occurrence of bitcoin-round amounts from a decline in their size, and clarify the instructions for preserving attribution, linking images and citing the research.

## Findings

- **F1** (major, segment 17): “Bandı kırpmayın” tells readers not to crop the band itself. The English tells them not to crop the band out of the image, which is how they could lose the required attribution.  
  Proposed fix: Lütfen görseli kırparken kaynak bandını kesip çıkarmayın.
- **F2** (major, segment 19): “Çalışmaya bağlanmış görsel” can mean an image attached to or associated with the study. The English says the image itself links to the study.  
  Proposed fix: HTML parçası standart bir <code>&lt;figure&gt;</code> öğesidir: tıklandığında çalışmaya yönlendiren bir görsel ve bulguyu, kaynak belirtimini ve lisansı içeren bir açıklama.
- **F3** (major, segment 22): “Görseli çalışmaya bağlayın” does not clearly tell readers to make the image a clickable link to the study; it can be read as an instruction to attach the image to the study.  
  Proposed fix: Markdown kullanan bir blog, wiki veya not aracı için görseli tıklandığında çalışmaya yönlendirecek şekilde ekleyin ve kaynak belirtimini görselin altına koyun.
- **F4** (critical, segment 32): “Bitcoin cinsinden yuvarlak tutarların azaldığını” can be read as saying the amounts themselves became smaller. The finding concerns how often bitcoin-round amounts occur, not their size.  
  Proposed fix: Çalışmanın ana grafiği, bitcoin cinsinden yuvarlak tutarlara daha az rastlandığını gösterir, ancak "buradaki hiçbir sonuç, mal veya hizmetlerin dolar ya da bitcoin cinsinden fiyatlandığını göstermez."
- **F5** (major, segment 34): In “Bir çalışmayı, veri setini veya tek bir bulguya yazılı olarak atıf yapmak,” only the last item has the case required by “atıf yapmak.” This obscures that the guidance covers citing all three items. The translation also drops the explicit link between the study and its dataset.  
  Proposed fix: Bir çalışmaya, o çalışmanın veri setine veya tek bir bulguya yazılı olarak atıf yapma ve verinin kendisiyle çalışma konuları ayrı notlarda ele alınır.

## Could not verify

- The supplied text does not specify whether the decline in segment 32 is measured as a count, share or rate.
- The credit-band sample, HTML and Markdown examples, and full conversion command referenced in the text were not supplied for review.
