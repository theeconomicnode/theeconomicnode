# Translation review: /tr/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `599e29fe2fbe9eb39377db6998464bb476889d43a128db67b334e36f6a6689a5`; 14282 tokens in, 7595 out; about $0.05.

## Verdict

Only after the fixes below. The translation leaves the 100-bitcoin threshold without a unit, blurs what the 2.7-per-100 figure is compared with, and weakens the statement that the one-hour pattern largely faded. Several standalone questions also need clearer Turkish to preserve what the English asks.

## Findings

- **F1** (major, segment 5): “Kendi yayımladığımız testler” says the authors published the tests themselves, but not that they conducted them. The English limits the answers to the authors’ own published tests.  
  Proposed fix: Yanıtlarımız yalnızca Bitcoin blokzincirini incelemek için yaptığımız ve yayımladığımız testlere dayanır.
- **F2** (major, segment 8): “BTC ile mi, dolarla mı fiyatlandırır?” leaves the role of the two currencies unclear. The question is about the unit in which prices are set, not what people use to pay.  
  Proposed fix: <a href="/questions/priced-in-bitcoin/">Bitcoin kullananlar fiyatları BTC cinsinden mi, dolar cinsinden mi belirliyor?</a>
- **F3** (major, segment 9): “Neyle fiyatlandırıldığını” does not explicitly identify the currency in which prices are set, and “büyük bitcoin adımları” does not explain that the comparison is with round bitcoin amounts spaced at wider intervals.  
  Proposed fix: Blokzincir, herhangi bir şeyin fiyatının hangi para birimi cinsinden belirlendiğini gösteremez. Yalnızca zayıf bir ipucu var: 2025'te 100 doların altındaki tutarlar arasında, dolar cinsinden yuvarlak tutarlar, bitcoin cinsinden geniş aralıklarla dizilen yuvarlak tutarlardan daha yaygındı. Bitcoin cinsinden dar aralıklarla dizilen yuvarlak tutarlarla karşılaştırıldığında ise dolar cinsinden yuvarlak tutarlar daha yaygın değildi.
- **F4** (major, segment 12): At its first use, “harcanıyor” can be read as paying for something. The gloss in the following text does not travel with this standalone question.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">Bitcoin eskisinden daha az mı harcanıyor (yani blokzincir üzerinde daha az mı taşınıyor)?</a>
- **F5** (critical, segment 17): “100 veya daha büyük coin'lerdeki bitcoin” leaves 100 without a unit. The threshold is at least 100 bitcoin in each coin, not a count of coins.  
  Proposed fix: “100 veya daha büyük coin'lerdeki bitcoin” yerine “her biri en az 100 bitcoin içeren coin'lerdeki bitcoin”.
- **F6** (major, segment 20): “Bloklar yavaş olduğunda” can sound as if individual blocks are slow to process. The question is about blocks being produced less frequently.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">Bitcoin blokları daha seyrek üretildiğinde ücretler yükselir mi?</a>
- **F7** (major, segment 21): “Birim alan başına” sounds like a unit of physical area and does not identify the denominator as space in a Bitcoin block.  
  Proposed fix: 2016'dan 2024'e kadar, Bitcoin'in daha az blok (işlem grubu) ürettiği zamanlarda, blokta kullanılan alanın birimi başına düşen tipik ücret daha yüksekti. Nedenini netleştiremedik.
- **F8** (major, segment 24): “Zorluk ayarlamasını oyuna getiriyor mu?” uses an idiom for tricking someone. The question asks whether miners manipulate the adjustment to their advantage.  
  Proposed fix: <a href="/questions/miners-difficulty-clock/">Bitcoin madencileri blok bulma zorluğunun ayarlanmasını kendi lehlerine yönlendiriyor mu?</a>
- **F9** (critical, segment 25): “Tek başına hareket eden bir madenciyi dışlayamaz” makes the miner the object of exclusion. The limitation is that the result cannot rule out the possibility that a miner acted alone.  
  Proposed fix: Bu sonuç, münferit yavaşlamalar yaşanmış olabileceğini veya bir madencinin tek başına hareket etmiş olabileceğini dışlamaz.
- **F10** (critical, segment 29): “Bu da çoğunlukla azaldı” can mean the pattern decreased in most cases. The English says the excess at about one hour largely faded.  
  Proposed fix: Blokzincir, birinin bekleyip beklemediğini gösteremez. 2015–2018'de, kayda geçtikten yaklaşık bir saat (altı ila yedi blok) sonra harcanan coin sayısı, bu zaman aralığının hemen öncesinde ya da sonrasında harcanan coin sayısından daha yüksekti. Bu fark sonradan büyük ölçüde kayboldu. Burada kişiler değil, coin'ler sayılıyor.
- **F11** (major, segment 32): “Dolarla belirlenmiş” does not clearly distinguish amounts set in dollar terms from amounts associated with dollar payments.  
  Proposed fix: <a href="/questions/amounts-round-currency/">Bitcoin tutarları dolar cinsinden belirlenmiş gibi mi görünüyor?</a>
- **F12** (critical, segment 33): “Yakın tutarların vereceğinden her 100 tutarda yaklaşık 2,7 tane daha fazlası” obscures what the 2.7 measures: the excess number of round dollar amounts per 100 over the number expected from nearby values. “Çok daha azdı” then leaves it unclear whether the other currencies had a smaller excess or simply fewer observations.  
  Proposed fix: 2020'den Kasım 2026'ya kadar, 10.000 doların altındaki her 100 Bitcoin tutarında, yuvarlak dolar tutarlarının sayısı, yakın değerlerin sıklığına göre beklenen sayıdan yaklaşık 2,7 fazlaydı. Bu fark euro, yen, sterlin veya yuan için çok daha küçüktü. Bu, para birimlerinin kullanım sıralaması değildir.
- **F13** (major, segment 36): “Multisig'i daha sık mı kullanır?” leaves an unexplained loanword in a standalone question and makes the coins sound like users rather than objects secured by several keys.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">Daha büyük Bitcoin coin'leri birden fazla anahtara daha sık mı kilitleniyor?</a>
- **F14** (major, segment 37): “Ufacık coin'lerin dört katından fazla sıklıktaydı” makes the comparison sound as if it is with the tiny coins themselves, rather than with how often those coins were locked to several keys at once.  
  Proposed fix: 2017'den 2025'e kadar, orta boy coin'lerin aynı anda birden fazla anahtara kilitli olma sıklığı, çok küçük coin'lerdeki sıklığın dört katından fazlaydı.
- **F15** (major, segment 46): “Ücretlerini fazla öder” can be read as paying high fees. “Overpay” asks why people pay more than they need to.  
  Proposed fix: <span>İnsanlar neden Bitcoin işlemleri için gerekenden fazla ücret ödüyor?</span><span class="qst qst-in-progress">Test sürüyor</span>
- **F16** (major, segment 47): “Cüzdanı hareket ettiğinde” can be read as the wallet itself moving, and “birinin sattığı” leaves the object of the sale unstated. The question is whether movement of bitcoin from the old wallet indicates a sale.  
  Proposed fix: <span>Eski bir Bitcoin cüzdanından bitcoin taşındığında, bu birinin bitcoin sattığı anlamına mı gelir?</span><span class="qst qst-in-progress">Test sürüyor</span>
- **F17** (major, segment 48): “Halving” is left as an unexplained English term in a standalone question. “Güvenliğini karşılayabilir mi?” also obscures the financial question: whether fees can cover what it costs to secure Bitcoin.  
  Proposed fix: <span>Blok başına verilen yeni bitcoin miktarı yarıya indikten sonra, ücretler Bitcoin ağını güvende tutmanın maliyetini karşılayabilir mi?</span><span class="qst qst-planned">Planlandı</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The Turkish needs to clarify what the lock specifies, what the proposed upgrade is for, and what the fee model holds constant and compares.

- **F18** (major, segment 37): “Birden çok anahtarı adlandıran bir kilit” says the lock gives names to the keys. The English says the lock specifies several keys.  
  Proposed fix: 2017'den 2025'e kadar, birden çok anahtarın belirtildiği bir kilidin orta büyüklükteki coin'lerde görülme sıklığı, çok küçük coin'lerdekinin dört katından fazlaydı.
- **F19** (major, segment 44): “Kuantum yükseltmesi” can read as an upgrade that uses quantum technology rather than one intended to protect Bitcoin against quantum computers. “Çok pahalı” also says spending would be very expensive without conveying that the fee could exceed the coin's value.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">Kuantum bilgisayarlara karşı bir güncelleme yapılsa küçük Bitcoin coin'lerini harcamanın ücreti, içerdikleri bitcoin miktarını aşar mı?</a>
- **F20** (major, segment 45): “Harcayabileceğinizi kanıtlar” can mean that the signature proves you are able to spend the coin. The English says it proves you are authorized to spend it.  
  Proposed fix: İmza, bir coin'i harcama yetkiniz olduğunu kanıtlar.
- **F21** (critical, segment 45): “Sabit ücret fiyatı” can be read as a fixed total fee rather than a fixed price per unit of block space. “Ücrete mal olmasına” also leaves unclear that the model compares the fee to spend each coin with the amount of bitcoin that coin contains.  
  Proposed fix: Blokta kaplanan alan başına ücretin sabit tutulduğu bir modelde, taslak imzalardan en az yer kaplayanı kullanıldığında Bitcoin coin'lerinin neredeyse yarısında harcama için gereken ücret, ilgili coin'in içerdiği bitcoin miktarını aşar. Bu gruptaki coin'lerin hepsi çok küçüktür.
