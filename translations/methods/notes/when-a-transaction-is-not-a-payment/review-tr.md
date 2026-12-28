# Translation review: /tr/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8c859f9579616094898fe3b6b5b7d718b1bc1778dfe8653d5ce6468b906feb89`; 16066 tokens in, 7505 out; about $0.11.

## Verdict

Only after the fixes below. The Turkish needs to preserve the scope of the title question, make the standalone description clear about money returning to the sender, and distinguish the study’s output shares from shares of money held in either currency.

## Findings

- **F1** (major, segment 1): “Her Bitcoin işlemi neden bir ödeme değildir?” can be read as asking why no Bitcoin transaction is a payment. The English asks why a Bitcoin transaction is not always a payment.  
  Proposed fix: Bir Bitcoin işlemi neden her zaman ödeme değildir?
- **F2** (major, segment 2): “Bitcoin kaydındaki” drops “public,” and “göndericisine para yollayabilir” drops “back,” obscuring the example of money returning to the sender. “Coin'lerinizi taşıyabilir” also leaves the standalone reader without a gloss and can suggest physically carrying coins.  
  Proposed fix: Bitcoin'in herkese açık kaydındaki tutarlar neden ödeme değildir? Bir işlem birçok kişiye ödeme yapabilir, göndericisine geri para gönderebilir ya da yalnızca kendi coin'lerinizi (size ait ayrı bitcoin parçalarını) aktarabilir.
- **F3** (major, segment 4): “Her Bitcoin işlemi neden bir ödeme değildir?” has the same scope ambiguity as the page title: “not every” can be read as “none.”  
  Proposed fix: Bir Bitcoin işlemi neden her zaman ödeme değildir?
- **F4** (major, segment 9): In the translated study title, “yoksa her şey dolar mı?” can be read as asking whether everything is dollars, rather than whether all prices are stated in dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F5** (major, segment 10): “Zincir” is not glossed at its first use, so a reader unfamiliar with Bitcoin has to infer that it means Bitcoin’s public transaction record.  
  Proposed fix: Bitcoin zincirinde (herkese açık işlem kaydında) aslında ne yer alır?
- **F6** (major, segment 11): “Önceki çıktıları harcar (girdileri)” gives no first-use gloss for spending. In a note about why transactions are not necessarily payments, ordinary “harcamak” can sound like paying someone.  
  Proposed fix: Bir Bitcoin işleminde önceki çıktılar (işlemin girdileri) harcanır (yani içerdikleri bitcoin zincir üzerinde aktarılır; bu, mutlaka bir ödeme anlamına gelmez) ve yeni çıktılar oluşturulur.
- **F7** (major, segment 11): “Herhangi bir mal ya da hizmetin el değiştirip değiştirmediğini” can suggest that ownership of a service changed. The English limitation also covers whether a service was provided.  
  Proposed fix: veya herhangi bir malın el değiştirip değiştirmediğini ya da bir hizmetin verilip verilmediğini
- **F8** (major, segment 13): “100.000 sats” introduces the unit without the required first-use definition, leaving a general reader unable to place the amounts in the example.  
  Proposed fix: 100.000 sats (bir sat, bir bitcoin'in yüz milyonda biridir) içeren bir coin'den 30.000 sats ödemek için
- **F9** (major, segment 17): “Lightning üzerinden” leaves the first use of Lightning unexplained, although the distinction here depends on readers understanding that it can carry Bitcoin payments off the chain.  
  Proposed fix: Lightning (Bitcoin ödemelerinin zincir dışında yapılmasını sağlayan ağ) üzerinden
- **F10** (major, segment 19): “Madenciye yeni bitcoin yaratan ilk işlem” makes creation of new bitcoin sound like a necessary feature of every coinbase transaction. The exclusion is based on the transaction type, not on whether it creates new bitcoin.  
  Proposed fix: coinbase işleminde (bloğun ilk işleminde; madenci işlem ücretlerini ve varsa yeni bitcoin ödülünü bu işlemle alabilir) yer almayan
- **F11** (major, segment 27): “Ana sayılarını” does not clearly identify the figures highlighted by the study, and “toplu işlemleri ile diğer biçimleri” obscures the comparison: results for batch transactions and other shapes are reported separately.  
  Proposed fix: Çalışma bu nedenle öne çıkardığı sayısal sonuçları yalnızca basit işlemler için verir; toplu işlemlere ve diğer işlem biçimlerine ilişkin sonuçları ayrı ayrı bildirir.
- **F12** (critical, segment 31): “Dolar payını ya da bitcoin payını” can be read as the share of money held in each currency. The limitation concerns the measured shares of outputs with round amounts in each currency. The sentence must also remain clear that the data cannot distinguish change outputs.  
  Proposed fix: Bu nedenle çalışma, para üstü dahil her çıktıyı sayar ve para üstünün dolar cinsinden yuvarlak tutarlı çıktıların payını ya da bitcoin cinsinden yuvarlak tutarlı çıktıların payını değiştirebileceğini, ancak verilerden hangi çıktıların para üstü olduğunun ayırt edilemediğini açıkça belirtir.
- **F13** (major, segment 32): “Ölçülen bir pay ... çıktıları tanımlar” says the measured share defines the outputs. The English says the share describes what was observed in the outputs, not what people intended to pay.  
  Proposed fix: Ölçülen pay, insanların ödemeyi amaçladığı tutarlar hakkında değil, ödeme, para üstü ve aktarım çıktılarının bir arada bulunduğu grup hakkında bilgi verir.
- **F14** (major, segment 35): “Ana sayılar” is an unclear calque for “headline numbers.” The instruction is that the figures highlighted in the study must identify the population they cover.  
  Proposed fix: Öne çıkarılan sayısal sonuçlarda hangi grubun kapsandığı belirtilir; örneğin “basit işlemlerde değeri 100 doların altında olan çıktılar”.
- **F15** (major, segment 43): The translated title repeats “yoksa her şey dolar mı?”, which can be read as a question about what things are rather than the currency in which they are priced.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F16** (major, segment 56): “Her yayınla birlikte ... listelenir” can read as saying that the note is listed anew whenever anything is published. The intended relationship is that the register lists this note alongside the other publications.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir.
- **F17** (major, segment 58): The citation replaces the English title with the Turkish title. The glossary requires the exact English title followed by its Turkish translation in square brackets.  
  Proposed fix: The Economic Node (2026). Why isn&#x27;t every Bitcoin transaction a payment? [Bir Bitcoin işlemi neden her zaman ödeme değildir?]. Yöntem notu. https://theeconomicnode.com/methods/notes/when-a-transaction-is-not-a-payment/

## Could not verify

- Whether “Neyi göstermiyor” in segment 36 exactly matches the heading used in the Turkish studies; those headings were not supplied.
- Whether the script is actually below segment 39, as “Aşağıdaki betik” says; the script body and rendered layout were not supplied.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 4, 58] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The title and repeated question shift the scope, the description obscures two of the transaction examples and leaves a technical term unexplained, and the citation does not preserve the English title.

- **F18** (major, segment 1): “Her Bitcoin işlemi neden her zaman” adds “always” and shifts the question from why some Bitcoin transactions are not payments to why each transaction is not a payment every time.  
  Proposed fix: Neden her Bitcoin işlemi bir ödeme değildir?
- **F19** (major, segment 2): “göndericiye geri gönderebilir” leaves out what is sent back and does not explicitly identify the recipient as the transaction’s own sender.  
  Proposed fix: parayı işlemin kendi göndericisine geri gönderebilir
- **F20** (major, segment 2): The comma before “kendi coin'lerinizi taşıyabilir” drops “or just,” obscuring that a transaction can do nothing more than move the reader’s own bitcoin.  
  Proposed fix: Replace “, kendi” with “ ya da yalnızca kendi”.
- **F21** (major, segment 2): “coin'lerinizi” is unexplained in the standalone description, so readers may take it to mean whole bitcoins or types of cryptocurrency rather than separate pieces of bitcoin.  
  Proposed fix: Replace “coin'lerinizi taşıyabilir” with “coin'lerinizi (ayrı bitcoin parçalarını) aktarabilir”.
- **F22** (major, segment 4): “Her Bitcoin işlemi neden her zaman” introduces a frequency claim instead of asking why not every Bitcoin transaction qualifies as a payment.  
  Proposed fix: Neden her Bitcoin işlemi bir ödeme değildir?
- **F23** (major, segment 58): The citation replaces the official English title with “Her Bitcoin işlemi neden her zaman bir ödeme değildir?”, which also adds “always.” The English title must be retained and followed by the corrected Turkish title in square brackets.  
  Proposed fix: The Economic Node (2026). Why isn&#x27;t every Bitcoin transaction a payment? [Neden her Bitcoin işlemi bir ödeme değildir?]. Yöntem notu. https://theeconomicnode.com/methods/notes/when-a-transaction-is-not-a-payment/
