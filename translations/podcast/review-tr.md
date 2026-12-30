# Translation review: /tr/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `39902c24a4352382015fec5343d15b1bf17ec9122a8aa01c3bfb6270a69a89b5`; 16447 tokens in, 5823 out; about $0.05.

## Verdict

Only after the fixes below. The Turkish episode titles must preserve the fee-share comparison, the dollar example, and the study period, and make clear that on-chain movement does not necessarily mean a payment.

## Findings

- **F1** (major, segment 2): “Belirtilmiş bir yapay zekâ sesiyle” suggests that a particular AI voice is specified, rather than that the use of an AI-generated voice is disclosed.  
  Proposed fix: The Economic Node’un yayımlanmış çalışmalarının özgün metinlerini sesli olarak dinleyin. Kayıtların metin dökümleri sunulur ve kullanılan sesin yapay zekâ ile üretildiği açıkça belirtilir.
- **F2** (major, segment 6): “Metinden konuşmaya modeli” is a literal calque that obscures what Phonon does in the narrator disclosure.  
  Proposed fix: Replace “açık kaynaklı bir metinden konuşmaya modeli olan” with “yazılı metni seslendiren açık kaynaklı bir model olan”.
- **F3** (critical, segment 12): “Değerlerinden çok daha fazla ücret taşır” reads as saying that the fees exceed the coins’ own value. The finding compares their share of total fees with their share of total value. This is also the first use of “coin'ler” on the page, without the required gloss.  
  Proposed fix: [Bitcoin'de düşük tutarlı coin'lerin (ayrı bitcoin parçalarının) toplam ücretlerdeki payı, toplam değerdeki payından çok daha yüksek]
- **F4** (major, segment 13): “Daha büyük Bitcoin coin'lerinin” does not make clear that size means the amount of bitcoin in a separate piece. “Kilitlerinde daha fazla anahtar var mı” also sounds as if the keys are inside the locks, rather than associated with them.  
  Proposed fix: [Daha yüksek tutarlı Bitcoin coin'lerinin (ayrı bitcoin parçalarının) kilitlerine daha fazla anahtar mı bağlı?]
- **F5** (major, segment 14): “Harcandı” is the first use of “spent” on the page. Without the required gloss, the standalone title can be read as asking about payments rather than movements recorded on the blockchain.  
  Proposed fix: [Bir saat sonra bitcoin olağandan daha sık mı harcandı (yani blokzincir üzerinde aktarıldı)?]
- **F6** (critical, segment 15): “Yuvarlak dolar rakamlarına denk geliyor mu?” omits the $50 example from the Turkish title. Keeping it in the English citation does not restore it to the translation.  
  Proposed fix: [Bitcoin tutarlarının ABD doları karşılığı 50 dolar gibi yuvarlak rakamlara denk geliyor mu?]
- **F7** (major, segment 17): “Bitcoin bazen yavaşladı” describes Bitcoin becoming slower. The English asks whether fees rose on occasions when Bitcoin was running slowly, not specifically when it slowed down.  
  Proposed fix: [Bitcoin zaman zaman yavaş işledi. Böyle zamanlarda Bitcoin'deki ücretler arttı mı?]
- **F8** (critical, segment 18): “Büyük bitcoin coin'leri daha çok harcandı, fark daraldı” omits both the 2014–25 study period and the qualification that the gap was smaller lately. Without a gloss for “harcandı”, the title can also be read as a claim about payments.  
  Proposed fix: [2014–25 döneminde yüksek tutarlı bitcoin coin'leri daha çok harcandı (yani blokzincir üzerinde aktarıldı), ancak son dönemde bu fark daraldı]
- **F9** (major, segment 19): Read on its own, “Bitcoin eskisine göre daha çok mu, daha az mı harcanıyor?” can be understood as a question about purchases. The title needs to make clear that “harcanıyor” means on-chain movement here.  
  Proposed fix: [Bitcoin eskisine göre daha çok mu, daha az mı harcanıyor (yani blokzincir üzerinde aktarılıyor)?]

## Could not verify

- The English titles in segments 18 and 19 do not specify the exact measure behind “more” or “less”. The proposed fixes keep that comparison general.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 12 needs to preserve the hypothetical question and the required English-title citation format. Segment 16 needs to retain the numeral in the Turkish title itself.

- **F10** (critical, segment 12): “Daha pahalıya mal olur mu?” can read as a general question about cost rather than the hypothetical comparison in “Would … cost more than …?” The phrase “küçücük coin'lerin içerdiğinden” also leaves the quantity being compared implicit.  
  Proposed fix: Bitcoin'de yeni imzalar kullanılsaydı, bunların maliyeti çok düşük tutarlı coin'lerde (ayrı bitcoin parçalarında) bulunan bitcoin miktarını aşar mıydı?
- **F11** (major, segment 12): The study link gives only the Turkish title. References to the project's own pages must keep the exact English title followed by the Turkish translation in square brackets, as the other episode links do.  
  Proposed fix: Set the link text to: Would new Bitcoin signatures cost more than tiny coins hold? [Bitcoin'de yeni imzalar kullanılsaydı, bunların maliyeti çok düşük tutarlı coin'lerde (ayrı bitcoin parçalarında) bulunan bitcoin miktarını aşar mıydı?]
- **F12** (major, segment 16): “Elli dolar” spells out the example written as “$50” in the source. The numeral appears in the retained English title but must also appear in the standalone Turkish title.  
  Proposed fix: Replace the bracketed translation with [Bitcoin tutarları, 50 ABD doları gibi yuvarlak dolar tutarlarına denk geliyor mu?]

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Turkish title needs to be part of the linked title and make clear which two values are being compared.

- **F13** (major, segment 12): The closing </a> comes before the bracketed Turkish title, leaving only the English title clickable. A reader using the Turkish title cannot follow the research link from that text.  
  Proposed fix: Move the existing </a> to immediately after the closing square bracket of the Turkish title, keeping the English title and href unchanged.
- **F14** (major, segment 12): In the standalone title, “Bir adres” does not clearly identify a Bitcoin address, and “dolar değerleri” can be read as referring to exchange rates rather than the dollar equivalents of the two amounts received.  
  Proposed fix: [Bir Bitcoin adresine iki kez bitcoin geliyor: Gelen iki tutarın dolar karşılığı aynı mı?]
