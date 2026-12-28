# Translation review: /tr/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `849d0d34d9624e6f0574eb74c05756dce5c1555025ce51acdb2bac011e70e17e`; 11892 tokens in, 3715 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the same-age comparison and the denominator for the annual share, and the body leaves unclear what coin age might explain. The description’s complete English source is needed before publication.

## Findings

- **F1** (major, segment 1): The standalone title uses “harcanıyor” without the required first-use gloss. A reader could take it to mean use for purchases rather than movement recorded in Bitcoin transactions.  
  Proposed fix: Bitcoin eskisinden daha az mı harcanıyor (yani işlemlerle daha az mı taşınıyor)?
- **F2** (critical, segment 2): “2013–2016'dakinden” omits “small coins of the same age.” The comparison is with small coins of the same age in that period, not with small coins from that period generally.  
  Proposed fix: Az miktarda bitcoin içeren coin'ler (ayrı bitcoin parçaları), son dönemde 2013–2016 dönemindeki aynı yaşta ve düşük tutarlı coin'lerden biraz daha sık harcandı (yani işlemlerle taşındı; bu, mutlaka ödeme yapıldığı anlamına gelmez).
- **F3** (critical, segment 2): “Harcanan pay” omits the denominator, “all existing bitcoin,” leaving the standalone description unclear about what the annual share is a share of.  
  Proposed fix: Replace “Ama harcanan pay her yıl daha küçüktü” with “Ancak mevcut bitcoin'in tamamı içinde harcanan pay her yıl daha küçüktü.” Check the full sentence against the complete English source before publication.
- **F4** (major, segment 5): “Harcanıyor” is unglossed in the visible page heading, so readers can mistake the question about recorded movement for a question about purchases.  
  Proposed fix: Bitcoin eskisinden daha az mı harcanıyor (yani işlemlerle daha az mı taşınıyor)?
- **F5** (major, segment 8): “Bu dar bir sonuçtur” does not clearly tell Turkish readers that the same-age finding is limited in scope; it can be read as saying the difference was small.  
  Proposed fix: Bu bulgunun kapsamı sınırlıdır.
- **F6** (critical, segment 12): “Yaşın çoğunu açıklayıp açıklamadığı netleşmedi” leaves “çoğunu” without a clear referent. The unresolved question is whether coin age explains most of the decline.  
  Proposed fix: Coin'lerin yaşının düşüşün büyük bölümünü açıklayıp açıklamadığı netleşmedi.

## Could not verify

- Segment 2’s English ends at “was.” The omitted continuation, including any further comparison or qualification, cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to name bitcoin and clarify what was counted, and the offer link needs to identify the service options it leads to.

- **F7** (major, segment 2): “Küçük coin'ler” does not identify bitcoin in the standalone description, and “aynı yaştakilerden” leaves readers to infer that the earlier comparison group also consists of small bitcoin coins. Without a gloss, “harcandı” can be read as payment rather than movement on the blockchain.  
  Proposed fix: Küçük tutarlı bitcoin coin'leri (ayrı bitcoin parçaları) son dönemde, 2013–2016'da aynı yaşta olan küçük coin'lere göre biraz daha sık harcandı (yani blokzincirde taşındı).
- **F8** (major, segment 15): “Boyutlara” reads as physical dimensions rather than options for the scope of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Analiz kapsamı seçeneklerine ve örnek sorulara bakın</a>
