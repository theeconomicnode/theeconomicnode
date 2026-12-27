# Translation review: /tr/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0b6d8d54554b23d86fb00b757c762dc322cb3496ac48919a7929959388fca496`; 16631 tokens in, 5918 out; about $0.09.

## Verdict

Only after the fixes below. The Turkish preserves the reported figures and their statistical qualifications, but it needs to clarify the spreadsheet instructions, restore the scope of the description, define the units at first use, and correct several references before publication.

## Findings

- **F1** (major, segment 2): “Bir bulguyu” drops “published.” The standalone description should say that readers can reproduce a finding the study has already published.  
  Proposed fix: Bir Bitcoin çalışmasına temel oluşturan sayıları kendiniz inceleyin: çalışmanın verilerini indirin, yayımlanmış bir bulguyu birkaç satırda yeniden oluşturun ve kendi sorularınızı araştırın.
- **F2** (major, segment 6): “Üç sütunu toplayın” can mean adding the columns together rather than totaling each one separately, as segment 12 specifies.  
  Proposed fix: Bir hesap tablosunda 2025 yılına ait küçük tutar satırlarını seçin, üç sütunun her biri için ayrı bir toplam hesaplayın ve kısa bir hesapla çalışmanın bildirdiği %3,9 sonucuna ulaşın.
- **F3** (major, segment 6): “Yoksa her şey dolar mı?” does not clearly carry over the question about the currency in which prices are quoted.  
  Proposed fix: Replace the bracketed title after the link with “[Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]”.
- **F4** (major, segment 9): “Kendi sorunuzu denemek” does not clearly mean investigating a question of your own. “Nasıl daha ileri götürüleceğini” also leaves it unclear whether readers are extending the published finding or doing further work with the data.  
  Proposed fix: Bir çalışmanın dayandığı sayıları kendiniz incelemek veya kendi sorunuzu araştırmak mı istiyorsunuz? … Bu not, verileri nasıl yükleyebileceğinizi, yayımlanmış bir bulguyu birkaç satırda nasıl yeniden oluşturabileceğinizi ve aynı verilerle başka soruları nasıl inceleyebileceğinizi örnek üzerinden gösterir.
- **F5** (major, segment 9): In the bracketed study title, “yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: Replace the bracketed title after the link with “[Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]”.
- **F6** (major, segment 13): “Coin'ler” is undefined at first use. A reader could take the denominator to be whole bitcoins rather than a count of separate pieces of bitcoin.  
  Proposed fix: %3,9 bulmanız gerekir. Burada coin, herhangi bir büyüklükteki ayrı bir bitcoin parçası demektir. Bu oran, söz konusu coin'ler arasında dolar cinsinden yuvarlak tutarlı olanların rastlantı etkisine göre düzeltilmiş payıdır. Çalışmada verilen oran da budur.
- **F7** (major, segment 16): In the bracketed study title, “yoksa her şey dolar mı?” does not clearly ask whether everything is priced in dollars.  
  Proposed fix: Replace the bracketed title after the link with “[Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]”.
- **F8** (major, segment 25): “Sats” first appears in the counting rules without a definition. Readers unfamiliar with Bitcoin cannot tell what unit the multiples refer to.  
  Proposed fix: Before the sentence beginning “10.000 sats'ın katı”, insert: “Bir sat, bir bitcoin'in yüz milyonda biridir.”
- **F9** (major, segment 41): “Toplu işlemler” can mean multiple transactions processed together. The English refers to individual transactions classified by their batched shape.  
  Proposed fix: Toplu ödeme biçimindeki işlemlerin nasıl farklılaştığını görmek için <code>shape</code> değerini <code>batch</code> yapın (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [bir işlem ödeme olmadığında] bunun neden önemli olduğunu açıklar).
- **F10** (major, segment 44): “Lightning (zincir dışı ödeme ağı)” explains one unfamiliar term with another. At this first use, the gloss should make clear which record the payments are absent from.  
  Proposed fix: Lightning (ödemeleri Bitcoin blokzincirine tek tek kaydetmeden çalışan ödeme ağı)
- **F11** (major, segment 44): “What it doesn't show” leaves Turkish readers looking for an English heading to find the limitations in the translated study.  
  Proposed fix: Replace “What it doesn't show” with the exact heading used for that section in the Turkish study. Keep the statement that every limitation applies to anything built from the data.
- **F12** (major, segment 45): “Oluşturduklarınıza atıf yapma” can be read as a command not to cite your own work. The section is about citing the source data in work built from it.  
  Proposed fix: Verilerden ürettiklerinizde veri kümesine atıf
- **F13** (major, segment 46): “Ayrı bir veri kümesi girdisi” can be read as a data input or record rather than a separate citation entry for the dataset.  
  Proposed fix: Her çalışma sayfasındaki atıf dosyalarında veri kümesi için ayrı bir atıf kaydı bulunur.
- **F14** (major, segment 47): “Bu sayfadaki her örnekte kullanılan veri dosyası budur” points to the linked study as if it were the data file. The English says the file belongs to that study. The bracketed title also obscures the question about dollar-denominated prices.  
  Proposed fix: <b>Sırada bunu okuyun:</b> <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?] Bu sayfadaki her örnekte bu çalışmanın veri dosyası kullanılmıştır.
- **F15** (major, segment 62): The recommended citation replaces the original publication title with its Turkish translation. The citation must retain the English title and give the Turkish title in brackets.  
  Proposed fix: The Economic Node (2026). Can you download the numbers behind a study? [Bir çalışmanın arkasındaki sayıları indirebilir misiniz?]. Rehber. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The exact Turkish heading corresponding to “What it doesn't show” in segment 44, and the published Turkish titles of the linked pages, were not supplied.
