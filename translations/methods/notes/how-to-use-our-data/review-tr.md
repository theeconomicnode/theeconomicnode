# Translation review: /tr/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0a001c18d21b362d3d23ff49cd9e52cf1d925ccf1d9ddbc870826cc2d7b440f0`; 16630 tokens in, 5442 out; about $0.09.

## Verdict

Only after the fixes below. The Turkish version needs to restore the fact that the guide reproduces a published finding, clarify the worked example and the batching label, and correct several references that readers use to find the study, its data, and its limitations.

## Findings

- **F1** (major, segment 2): “Bir Bitcoin çalışmasının sayılarına” can mean the figures reported in the study rather than the data behind it, and “bir bulguyu” omits that the finding has already been published.  
  Proposed fix: Bir Bitcoin çalışmasının dayandığı sayısal verileri kendiniz inceleyin: verileri indirin, yayımlanmış bir bulguyu birkaç satırda yeniden elde edin ve kendi sorularınızı araştırın.
- **F2** (major, segment 6): “Yoksa her şey dolar mı?” asks whether everything is dollars rather than whether all prices are expressed in dollars. In the worked example, “üç sütunu toplayın” can also be read as combining the three columns rather than totaling each one separately.  
  Proposed fix: <b>Örneğin:</b> <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa bütün fiyatlar dolar cinsinden mi?] çalışmasının dayandığı veri dosyasında her gün için bir satır vardır. Bir hesap tablosunda 2025 yılına ait küçük tutar satırlarını seçin, üç sütunun her biri için ayrı bir toplam alın ve kısa bir hesap yapın. Çalışmada bildirilen %3,9 sonucuna ulaşırsınız.
- **F3** (major, segment 9): “Serbestçe kullanılabilir” conveys permission but does not explicitly say that use is free of charge. “Nasıl daha ileri götürüleceğini” leaves it unclear whether readers are extending their analysis or extending the published finding itself. The bracketed title's “her şey dolar mı?” also loses the reference to pricing.  
  Proposed fix: Bir çalışmanın dayandığı sayısal verileri kendiniz incelemek veya kendi sorunuzu araştırmak mı istiyorsunuz? Yayımladığımız her çalışmayla birlikte, dayandığı verileri de sunuyoruz. Bu verileri kayıt olmadan, her amaçla ve ücretsiz olarak kullanabilirsiniz. Bu notta, <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa bütün fiyatlar dolar cinsinden mi?] çalışmamızı örnek alarak verileri nasıl yükleyeceğinizi, yayımlanmış bir bulguyu birkaç satırda nasıl yeniden elde edeceğinizi ve verilerle analizinizi nasıl genişletebileceğinizi gösteriyoruz. Gösterilen araçların tümü ücretsiz ve açık kaynaklıdır (Python, DuckDB ve R); her örnek yayımlanmış dosya üzerinde çalıştırılmıştır.
- **F4** (major, segment 16): “Yoksa her şey dolar mı?” does not make clear that the second half of the study title is also about how things are priced.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa bütün fiyatlar dolar cinsinden mi?] çalışması için bu klasörde şunlar bulunur:
- **F5** (major, segment 25): The first use of “sats” leaves the unit unexplained, so a reader unfamiliar with Bitcoin cannot interpret either threshold.  
  Proposed fix: Before the first threshold, insert: “Burada sats, her biri bir bitcoin'in yüz milyonda biri olan satoshi birimlerini ifade eder.”
- **F6** (major, segment 41): “Toplu işlemler” can mean a group of separate transactions processed together, whereas the English refers to batching within individual transactions.  
  Proposed fix: Birden fazla gönderimi tek işlemde bir araya getiren işlemlerin nasıl farklılaştığını görmek için <code>shape</code> değerini <code>batch</code> yapın.
- **F7** (major, segment 44): “What it doesn't show” is left as an English heading, so a reader following the reference in the Turkish study may not find the section that lists the applicable limitations. The reference must match the heading on the destination page.  
  Proposed fix: Use the exact heading from the Turkish study where “What it doesn't show” appears: “Çalışmanın ‘[Türkçe çalışmadaki başlığın birebir karşılığı]’ bölümünde belirtilen her sınırlılık, bu verileri kullanarak üreteceğiniz her şey için de geçerlidir.” Replace the placeholder with the published heading, not a fresh translation.
- **F8** (major, segment 47): “Bu sayfadaki her örnekte kullanılan veri dosyası budur” points to the linked study as if the link itself were the data file. The English says that the examples use the study's data file. The bracketed title also loses the reference to pricing in “her şey dolar mı?”  
  Proposed fix: <b>Sırada bunu okuyun:</b> <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlandırılan bir şey var mı, yoksa bütün fiyatlar dolar cinsinden mi?] Bu sayfadaki her örnekte bu çalışmanın veri dosyası kullanılmıştır.
- **F9** (major, segment 62): The recommended citation replaces the guide's English title with “Bir çalışmanın arkasındaki sayıları indirebilir misiniz?” The citation must retain the exact English title and give the Turkish title in square brackets.  
  Proposed fix: The Economic Node (2026). Can you download the numbers behind a study? [Bir çalışmanın arkasındaki sayıları indirebilir misiniz?]. Rehber. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The exact Turkish heading corresponding to “What it doesn't show” in segment 44 was not supplied.
- The code blocks referred to in the guide were not supplied, so their preservation could not be checked.
