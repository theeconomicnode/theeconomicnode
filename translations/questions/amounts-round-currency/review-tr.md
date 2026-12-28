# Translation review: /tr/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7025f4571139a3b907bc86d7d843917f6e503892bfd3012315cd8d4c074e8d26`; 11866 tokens in, 3022 out; about $0.03.

## Verdict

Only after the fixes below. The Turkish needs to restore the comparison behind the main figure and clarify what was counted. The description’s currency comparison cannot be cleared for publication until the complete English source is available.

## Findings

- **F1** (critical, segment 2): “Her 100'de yaklaşık 2,7 daha fazlası yuvarlak dolardı” omits the comparison with nearby amounts. The 2.7 is the excess per 100 over the expected count, not the total number of round amounts per 100.  
  Proposed fix: 2020'den Kasım 2026'ya kadar, 10.000 doların altındaki tutarlar arasında, dolar cinsinden yuvarlak değerlere denk gelen tutarların sayısı, yakın değerlere bakılarak beklenenden her 100 tutarda yaklaşık 2,7 daha yüksekti.
- **F2** (critical, segment 2): “Euro, yen, sterlin, yuan'da çok daha az” gives a finding for four currencies, but the supplied English description cuts off at “Far less for eu”. The list in segment 8 does not establish what the description said.  
  Proposed fix: Restore the complete English sentence, then use “Bu fark … için çok daha küçüktü.” with only the currencies named in that sentence.
- **F3** (major, segment 6): “Harcanmayı bekleyen” leaves “harcanmak” unexplained at first use, so readers may take it to mean paying for something rather than moving the piece of bitcoin.  
  Proposed fix: Coin, harcanmayı bekleyen ayrı bir bitcoin parçasıdır. Burada harcanmak, bu parçanın aktarılması demektir; aktarımın bir ödeme olması gerekmez.
- **F4** (critical, segment 8): “Hemen üstündeki ve altındaki tutarların vereceğinden” does not say what those amounts are just above and below. Readers could take the reference to be the 10.000-dollar cutoff rather than each round dollar value used in the comparison.  
  Proposed fix: 2020'den Kasım 2026'ya kadar, 10.000 doların altındaki Bitcoin tutarları arasında, 50 dolar gibi yuvarlak dolar değerlerine denk gelen tutarların sayısı, bu yuvarlak değerlerin hemen üstündeki ve altındaki tutarlara bakılarak beklenenden her 100 tutarda yaklaşık 2,7 daha yüksekti. Euro, yen, sterlin ve yuan için bu fark çok daha küçüktü.
- **F5** (major, segment 12): “Yuvarlak dolar tutarlarındaki fazlalık” can be read as an excess in the size of the amounts rather than in how often they occurred. “Hangilerinin olduğunu” also leaves unclear which property the study cannot identify for individual amounts.  
  Proposed fix: Dolar cinsinden yuvarlak değerlere denk gelen tutarların beklenenden daha sık görülmesi, bazı tutarların bir kişi ya da yazılım tarafından dolar üzerinden belirlendiğini düşündürür. Çalışma hangi tutarların dolar üzerinden belirlendiğini söyleyemez; bu yüzden çoğu kişinin dolar kullandığını söylemez.
- **F6** (major, segment 13): The bracketed Turkish title, “Bitcoin tutarları yuvarlak dolar rakamlarına denk geliyor mu?”, omits the concrete example “like $50”.  
  Proposed fix: Keep the English link unchanged and replace the bracketed title with “[Bitcoin tutarları 50 dolar gibi yuvarlak dolar değerlerine denk geliyor mu?]”.

## Could not verify

- The full currency comparison in segment 2: the supplied English ends mid-word at “Far less for eu”.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description obscures the study’s main numerical comparison, and the link text should make clear that it points to analysis options of different scopes.

- **F7** (critical, segment 2): “Her 100 tutardan yaklaşık 2,7’si” reads as the total number of round dollar amounts per 100, not the excess over the number expected from nearby amounts. “Fazla yuvarlak” can also be read as describing how round the amounts were.  
  Proposed fix: 2020'den Kasım 2026'ya kadar, 10.000 doların altındaki her 100 tutarda, yakın değerlerdeki tutarlara bakılarak beklenenden yaklaşık 2,7 daha fazla yuvarlak dolar tutarı vardı.
- **F8** (major, segment 15): “Boyutlara” suggests physical dimensions and does not tell readers that the link lists commissioned analyses of different scopes.  
  Proposed fix: <a href="/work-with-us/">Farklı kapsamlardaki analiz seçeneklerini ve örnek soruları inceleyin</a>
