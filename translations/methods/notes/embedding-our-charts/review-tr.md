# Translation review: /tr/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fcbd0c3c4f675ed529639a4e3a9babad98d678d4d397236ecc8fcf895d4c1c56`; 8039 tokens in, 3328 out; about $0.02.

## Verdict

Only after the fixes below. The translation changes exact chart values into integers and leaves the six-inch print width attached to the wrong element. It also needs to clarify several instructions for reusing and citing the charts.

## Findings

- **F1** (major, segment 2): “Tüm grafikler CC BY 4.0 ile serbesttir” does not clearly say that every chart is free to use under the terms of the license.  
  Proposed fix: Her grafik CC BY 4.0 lisansı kapsamında serbestçe kullanılabilir.
- **F2** (major, segment 5): “Bitcoin ile fiyatlayan var mı?” presents bitcoin as a means of pricing rather than explicitly asking whether prices are denominated in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Bitcoin cinsinden fiyat belirleyen var mı?]
- **F3** (major, segment 9): “Kapalı bir denetim” can be read as a disabled control. The English describes a control that is initially collapsed and can be expanded.  
  Proposed fix: Bir çalışma sayfasındaki yeniden kullanılabilir her grafiğin altında, başlangıçta daraltılmış durumda olan <b>Embed this chart</b> adlı bir açılır bölüm bulunur. Bu bölüm açıldığında şunlar görünür:
- **F4** (major, segment 11): “Aynı görseli kendi sayfanızdan bağlamak” does not clearly explain that the two options let readers reuse the same image on their own page by linking to it.  
  Proposed fix: <b>Copy image URL</b> ve <b>Copy HTML embed code</b>: aynı görseli bağlantı yoluyla kendi sayfanıza eklemek için;
- **F5** (critical, segment 12): “Tam sayılar” means integers. “Exact numbers” refers to the exact underlying values, whether or not they are integers.  
  Proposed fix: <b>Data:</b> grafiğin dayandığı sayısal değerler, tam değerleriyle CSV biçiminde;
- **F6** (major, segment 14): “Gömülü SVG” suggests an SVG that is already embedded rather than an SVG provided for embedding. “Çalışmanın ‘göstermediği’ satırı” can be read as a line the study does not display rather than a line stating what the study does not show.  
  Proposed fix: Her çalışmanın yeniden kullanılabilir tüm grafikleri ayrıca tek bir dosyada, <a href="/data/charts.json">/data/charts.json</a> içinde listelenir. Her grafik için görsel, gömme amaçlı SVG, kod parçası, veri, grafik açıklaması, alternatif metin, kaynak belirtimi, lisans ve çalışmanın neyi göstermediğini belirten satır yer alır.
- **F7** (critical, segment 26): In “alttaki üç kaynak satırı eksiksizdir ve altı inç genişliğinde basıldığında,” the grammatical subject is the three credit lines. The six-inch width refers to the entire printed image; it is the credit lines that then appear about the size of body text.  
  Proposed fix: Bu işlem, o çalışmanın ana grafiğini gösteren ve alt kısmında üç kaynak satırının tamamı bulunan 1.200 × 1.376 piksellik bir görsel oluşturur. Görsel altı inç genişliğinde basıldığında bu satırlar yaklaşık olarak normal gövde metni boyutunda görünür.
- **F8** (major, segment 32): “Bu satırı bağlamak” does not clearly tell readers to provide a link to the statement that limits what the chart can support.  
  Proposed fix: Bir grafik bir savı desteklemek için kullanıldığında, bu ifadeye bağlantı vermek veya ifadeyi alıntılamak savın kanıtın ötesine geçmesini önler.
- **F9** (major, segment 34): “Yazıda anmak” means mentioning something in writing, not citing it. The English directs readers to separate notes about citation and working with the data.  
  Proposed fix: Bir çalışmaya, o çalışmanın veri setine veya tek bir bulguya yazılı bir metinde atıf yapma ve verinin kendisiyle çalışma konuları için ayrı notlar vardır.
- **F10** (major, segment 45): “Her yayınla birlikte” can be read as saying the note is listed again with each publication. The English says the note is listed in the same register as all other publications.  
  Proposed fix: Tüm diğer yayınlar gibi bu not da <a href="/research/#methods-notes">araştırma kaydında</a> listelenir.

## Could not verify

- The supplied segments do not include the example credit band, HTML and Markdown snippets, or the full conversion command, so their translation and preservation could not be checked.
