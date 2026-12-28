# Translation review: /tr/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e1b0c1a486ce6cf2d927189052884a97e0f2e441160b8621e2bac7f4f3951f78`; 8431 tokens in, 3263 out; about $0.02.

## Verdict

Only after the fixes below. The description should identify the node as a Bitcoin full node and distinguish exact recording from complete recording. The limitation disclosure should say that each study identifies the limits that matter for its result, not that it gives them names.

## Findings

- **F1** (major, segment 2): “Tam düğümün” omits “Bitcoin,” and “neyi tam kaydettiği” can mean what the node records in full rather than what it records exactly.  
  Proposed fix: Bir Bitcoin tam düğümünün neyi tam olarak kaydettiği, neler hakkında ancak çıkarım yapılabileceği, neyi hiçbir zaman gözlemleyemeyeceği ve çalışmalarımızın her kanıt türünü nasıl etiketlediği.
- **F2** (major, segment 31): “Önemli olanları adlandırır” says the section gives those limits names. The English says it identifies which limits matter for the study’s result.  
  Proposed fix: Her çalışmanın “Neyi göstermiyor” bölümü, çalışmanın sonucu açısından hangi sınırlılıkların önemli olduğunu belirtir.

## Could not verify

- Segment 26: The linked page’s title is not supplied, so it is unclear whether “how our methods work” is a descriptive link label or a title that must be retained in English with a bracketed translation.
- Segment 35: The English does not specify whether the machine runs the full node or the data extraction process. The Turkish leaves the same referent implicit.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs a clear definition of a coin, unambiguous wording for the cited study titles and the daily table’s row structure, and the English title restored in the citation.

- **F3** (major, segment 5): The first-use gloss “bitcoin'in ayrı birer parçaları” is malformed and does not clearly define each coin as one separate piece of bitcoin.  
  Proposed fix: Bu yüzden kişiler hakkında değil, coin'ler (her biri ayrı bir bitcoin parçası) ve işlemler hakkında yazarız.
- **F4** (major, segment 16): “Büyük coinler” can suggest major cryptocurrencies rather than separate pieces of bitcoin with larger amounts. The plural also lacks the glossary’s required apostrophe.  
  Proposed fix: [Bitcoin'de yüksek tutarlı coin'ler daha hızlı hareket eder, ama aradaki fark daraldı]
- **F5** (major, segment 27): “Yoksa her şey dolar mı?” can read as asking whether everything is itself dollars, rather than whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F6** (major, segment 27): “Bir harici veri seti niteliğindedir” describes the price as having the character of an external dataset. The source directly identifies the price data as an external dataset and attributes the stated limitation to those data.  
  Proposed fix: Bu fiyat verisi bir <b>harici veri setidir</b>. Çalışma bunu ve veri setinin getirdiği sınırlılığı belirtir: fiyatın çok değiştiği günlerde günlük kapanış fiyatı, dolar cinsinden yuvarlak olan bazı tutarları belirlemeye yetmez.
- **F7** (major, segment 35): “Yoksa her şey dolar mı?” can read as asking whether everything is itself dollars, rather than whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F8** (critical, segment 35): “Her UTC günü, işlem yapısı ve dolar büyüklük sınıfı için bir satır” can be read as one row for each dimension separately. The table has one row per combination of UTC day, transaction shape and amount class in dollars.  
  Proposed fix: Çalışmanın günlük tablosunda UTC günü, işlem yapısı ve dolar cinsinden tutar sınıfının her birleşimi için bir satır vardır.
- **F9** (major, segment 38): “Büyük coinler” can suggest major cryptocurrencies rather than separate pieces of bitcoin with larger amounts. The plural also lacks the glossary’s required apostrophe.  
  Proposed fix: [Bitcoin'de yüksek tutarlı coin'ler daha hızlı hareket eder, ama aradaki fark daraldı]
- **F10** (major, segment 53): The citation gives only “Verilerimiz nereden geliyor ve neyi gösteremez?” and omits the exact English title required to identify the cited page.  
  Proposed fix: The Economic Node (2026). Where does our data come from, and what can&#x27;t it show? [Verilerimiz nereden geliyor ve neyi gösteremez?]. Yöntem notu. https://theeconomicnode.com/methods/notes/what-a-full-node-can-and-cannot-tell-us/
