# Translation review: /tr/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `298532f9f80a0b6f78b4b2be72820df94efd8418a7f380f2437af54a7fb37798`; 11972 tokens in, 5409 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish the locks observed on coins from the behavior of people who hold bitcoin, and to state exactly what the hypothetical reversal assumes. The description also needs a complete English source before it can be published.

## Findings

- **F1** (major, segment 1): “Coin'leri multisig'i … kullanır” makes the coins sound like users of a tool and leaves “multisig” unexplained in a standalone title. The question is about how often the coins have this kind of lock.  
  Proposed fix: Daha büyük Bitcoin coin'lerinde çoklu imza kilidine daha mı sık rastlanır?
- **F2** (major, segment 2): “Ufacık coin'lerin dört katından fazla sıklıkla” does not clearly compare two rates. “Yeni bir tür” omits what kind of thing it is and loses the comparative “newer.” The translation also drops “This counts,” but the English ends mid-sentence there.  
  Proposed fix: 2017–2025'te orta büyüklükteki bitcoin coin'lerinin aynı anda birden çok anahtara kilitli olma oranı, çok küçük coin'lerinkinin dört katından fazlaydı. Daha yeni bir coin türü bunu gizleyebilir. Obtain the rest of the English sentence beginning “This counts” and translate it before publication.
- **F3** (major, segment 5): “Coin'leri multisig'i … kullanır” again makes coins sound like users of a tool rather than the objects whose locks are being compared.  
  Proposed fix: Daha büyük Bitcoin coin'lerinde çoklu imza kilidine daha mı sık rastlanır?
- **F4** (major, segment 6): “Tek bir bitcoin parçası” can be read as a fraction of one whole bitcoin rather than a separate piece of any size. The first use of “harcanmak” also lacks the required gloss, so readers can mistake a recorded move for a payment.  
  Proposed fix: Coin, harcanmayı bekleyen ayrı bir bitcoin parçasıdır. Burada “harcanmak”, coin'in bir Bitcoin işlemiyle taşınması demektir; bu, mutlaka bir ödeme yapıldığı anlamına gelmez.
- **F5** (major, segment 8): “Anahtarı adlandıran” sounds as if the lock gives keys names; the study counted locks that specify multiple keys. “Dikkatli sahipleri” refers to owners rather than people who hold bitcoin, blurring the distinction between the observed coins and the people the study did not assess.  
  Proposed fix: 2017–2025'te tek başına harcanan coin'ler arasında, birden çok anahtar belirten bir kilidin görülme oranı, 0,1 ila 1 bitcoin'lik coin'lerde 0,01 bitcoin'in altındaki coin'lerdekinin dört katından fazlaydı. Bu bulgu coin'lerle ilgilidir; bitcoin'i elinde tutan dikkatli kişilerle değil.
- **F6** (critical, segment 8): “Her tek anahtarlı harcamada bir tanesini” can mean that one key is hidden in each spend. The hypothetical instead assumes one hidden lock specifying multiple keys for every apparently one-key spend. “Yeni” also loses the comparative “newer.”  
  Proposed fix: Daha yeni bir coin türü, tek anahtarlı görünen her coin harcamasında birden çok anahtar belirten bir kilidi gizleseydi, 2023–2025 dönemindeki farkın yönü nokta tahmininde tersine dönerdi.
- **F7** (major, segment 10): “Kimsenin serveti değildir” can sound like a statement about who owns the coin rather than a warning against reading a person's wealth from coin size. “Anahtarı adlandırıp” again suggests assigning names to keys rather than specifying which keys the lock lists.  
  Proposed fix: Bir coin'in büyüklüğü bir kişinin servetini göstermez; coin'in kilidi de o coin'in ne kadar güvenli olduğunun bir ölçüsü değildir. Bir kilit birden çok anahtar belirtse de imza için bunlardan yalnızca birini gerektirebilir.
- **F8** (critical, segment 12): “Büyük sahipler” does not identify people who hold larger amounts of bitcoin. “Tarihli bir tablo” suggests a dated document rather than a picture limited to the period studied, and “harcandıklarında nasıl kilitlendiği” suggests that the coins were locked as part of being spent rather than that their locks were observed at spending.  
  Proposed fix: Bu bulguyu, elinde daha fazla bitcoin tutanların daha dikkatli olduğu şeklinde yorumlamayın. Bu bulgu, farklı büyüklükteki coin'lerin harcandıkları sırada nasıl kilitli olduklarını belirli bir dönem için gösterir.
- **F9** (critical, segment 12): “Bitcoin büyüklüğüne” does not clearly identify the grouping variable. The comparison is between grouping each coin by the amount of bitcoin it contains and grouping it by its dollar value.  
  Proposed fix: Örüntü, coin'lerin içerdikleri bitcoin miktarına göre mi yoksa dolar değerlerine göre mi gruplandığına bağlıdır.

## Could not verify

- Segment 2: The English description ends at “This counts.” The rest of that sentence, including what it says was counted, was not supplied.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description should make clear that the fourfold comparison is between rates, and the link should refer to analysis options rather than physical sizes.

- **F10** (critical, segment 2): “Dört kattan fazla görüldü” can be read as a comparison of raw counts. “Over four times as often” compares how frequently the lock appeared within each coin-size group.  
  Proposed fix: 2017'den 2025'e kadar, orta tutarlı bitcoin coin'lerinde (ayrı bitcoin parçalarında) birden çok anahtarın belirtildiği bir kilide rastlanma oranı, çok düşük tutarlı coin'lerdeki oranın dört katından fazlaydı.
- **F11** (major, segment 2): “Birden çok anahtarı adlandıran kilit” suggests that the lock gives names to the keys. The English says the lock specifies which keys they are, not that it assigns them names.  
  Proposed fix: birden çok anahtarın belirtildiği bir kilit
- **F12** (major, segment 15): “Boyutlara” reads as physical dimensions and does not tell the reader that the link leads to analysis options with different scopes.  
  Proposed fix: <a href="/work-with-us/">Analiz kapsamı seçeneklerini ve örnek soruları inceleyin</a>
