# Translation review: /tr/questions/miners-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3b8a87efc973a5713a6956e491553bd87675b5ce1f5a8345d6bc184c90970fd6`; 11846 tokens in, 4267 out; about $0.03.

## Verdict

Only after the fixes below. The description cannot be cleared for publication until the complete English limitation is available.

## Findings

- **F1** (major, segment 1): “Zorluk ayarlamasını oyuna getiriyor” sounds as though the adjustment itself can be tricked. As a standalone title, it does not clearly ask whether miners steer the adjustment in their favor.  
  Proposed fix: Bitcoin madencileri blok bulma zorluğuna yapılan ayarlamaları kendi lehlerine yönlendiriyor mu?
- **F2** (critical, segment 2): “Bu, tekil yavaşlamaları dışlayamaz” specifies isolated slowdowns, but the English stops at “This cannot rule out is”. The object of the limitation cannot be verified.  
  Proposed fix: Restore the complete English sentence before publication, then replace “Bu, tekil yavaşlamaları dışlayamaz” with a translation that names exactly what the study cannot rule out.
- **F3** (major, segment 5): “Zorluk ayarlamasını oyuna getiriyor” does not clearly convey that the question is whether miners steer the adjustment in their favor.  
  Proposed fix: Bitcoin madencileri blok bulma zorluğuna yapılan ayarlamaları kendi lehlerine yönlendiriyor mu?
- **F4** (major, segment 6): “Harcanmayı bekleyen” leaves “spent” unglossed at first use, so readers may take it to mean that the coin will be used for a payment rather than moved in a Bitcoin transaction.  
  Proposed fix: Coin, henüz harcanmamış ayrı bir bitcoin parçasıdır. Burada harcanmak, bir Bitcoin işlemiyle taşınmak demektir; bu işlem mutlaka bir ödeme değildir.
- **F5** (critical, segment 8): “74 saniye geç damgalandı” can mean that the act of stamping occurred late, rather than that the recorded timestamp was later than expected. “Önemli saydığımız 600 saniye” also leaves out that the researchers set that threshold.  
  Proposed fix: Verilerin sınanan yarısında her dönemin son bloğundaki zaman damgası, beklenen zamandan yaklaşık 74 saniye sonrasını gösteriyordu. Bu fark, önemli sayılacak bir fark için belirlediğimiz 600 saniyelik eşiğin çok altındaydı. Bu fark, saat hatasının bir ölçüsü değildir.
- **F6** (critical, segment 10): “Tek başına hareket eden bir madenciyi ya da grubu … dışlayamaz” makes the miner or group the object of exclusion. The limitation is that the study cannot rule out the possibility that a miner or group acted alone.  
  Proposed fix: Çalışma, bir madencinin ya da bir grubun tek başına hareket etmiş olabileceğini veya önceden belirlediğimiz büyüklükten daha küçük etkiler olmuş olabileceğini dışlayamaz.
- **F7** (critical, segment 10): “2018–2021 arasındaki bir dönem” can mean an unspecified stretch within those years. The English identifies 2018 to 2021 as the stretch itself.  
  Proposed fix: 2018–2021 dönemi için sonuç, verilerin bir yarısında eşiğin üzerindeydi; bu dönem ayrı olarak sınanmadı.
- **F8** (critical, segment 13): “Yavaşlatabilirdi” can suggest an unrealized past possibility. The English states what miners could do together and leaves whether they did it open.  
  Proposed fix: [Bitcoin madencileri ağı birlikte yavaşlatabilir. Yavaşlattılar mı?]

## Could not verify

- Segment 2: The final sentence of the English description is truncated, so the intended limitation cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description should make clear what slowed down and how the 235 periods were combined, and the offer link should refer to analysis options rather than physical dimensions.

- **F9** (major, segment 2): “235 dönemde ortalamada önemli olacak bir yavaşlama” leaves it unclear whether the result is an average across all 235 periods and what slowed down. The English reports no slowdown in finding blocks large enough to matter when averaged across those periods.  
  Proposed fix: Bitcoin, blokların bulunma zorluğunu iki haftada bir ayarlar. 235 dönemin ortalamasına baktığımızda, blokların bulunmasında önem taşıyacak büyüklükte bir yavaşlama saptamadık.
- **F10** (major, segment 15): “Boyutlara” suggests physical dimensions and does not tell readers that the link lists options for the scope of a commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Analiz kapsamı seçeneklerine ve örnek sorulara bakın</a>

## Minimal-diff review, 2026-12-28

Segments [8, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 8 should distinguish the time recorded on the last block from the time when the stamp was applied, and make clear that the study set the 600-second threshold. Segment 15 has no critical or major issues.

- **F11** (critical, segment 8): “Beklenenden yaklaşık 74 saniye geç damgalandı” reads as a delay in applying the stamp. The 74 seconds refer to how much later the time recorded on the block was than expected. “Sınanan yarıda” also leaves it unclear that the half refers to the periods.  
  Proposed fix: Dönemlerin sınanan yarısında, her dönemin son bloğuna vurulan zaman damgası, beklenenden ortalama yaklaşık 74 saniye sonrasını gösterdi.
- **F12** (major, segment 8): “Önemli saydığımız 600 saniye” says the authors considered 600 seconds important but does not clearly say they set it as the threshold for a meaningful difference.  
  Proposed fix: Bu değer, önemli bir fark için belirlediğimiz 600 saniyelik eşiğin çok altındadır.
