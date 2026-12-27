# Translation review: /tr/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `852413803d0a1ca5331c362fc016cfd2c64022ed024546fe5cf1e8605996a1e3`; 15656 tokens in, 6641 out; about $0.10.

## Verdict

Only after the fixes below. The Turkish needs to preserve the conditional wording of the thresholds, distinguish a test’s failure to detect an effect from evidence that the effect is absent, and clarify what the reported ratios and test outcomes refer to.

## Findings

- **F1** (major, segment 5): “Bir farkın sayılması” can mean counting the difference. Here, “to count” means to qualify as important, not to be included in a tally.  
  Proposed fix: Bu yüzden, testi uygulamadan önce, bir farkın önemli sayılması için ne kadar büyük olması gerektiğini belirleriz.
- **F2** (critical, segment 6): “En az iki kat değişmesi” can be read as a twofold increase rather than a factor-of-two comparison in either direction. “Ölçülen değişim yaklaşık sekiz kat oldu” leaves the same ambiguity in the reported result.  
  Proposed fix: <b>Örneğin:</b> bir çalışmada, farkın önemli sayılması için karşılaştırılan iki değerinden büyüğünün küçüğünün en az iki katı olması gerektiği önceden belirlendi. Ölçülen oran yaklaşık sekiz kattı, dolayısıyla ölçüt karşılandı.
- **F3** (major, segment 6): “Eşiğe bu kadar yakın kalan sonuç, karşılanmadı olarak bildirildi” makes the result, rather than the threshold, the thing that was not met.  
  Proposed fix: Sonuç eşiğe yakın olsa da raporda eşiğin karşılanmadığı belirtildi.
- **F4** (critical, segment 9): “Önemli olacak en küçük etki” makes “would matter” sound like a future claim. The English defines a threshold for judging a possible effect.  
  Proposed fix: önemli sayılmak için gereken en küçük etki ve testin saptayabileceği en küçük etki.
- **F5** (major, segment 11): “Zincirdeki her coin'i” introduces both terms without the required first-use explanations. In particular, the reader needs to know that the study counts separate pieces of bitcoin, not whole bitcoins or currencies.  
  Proposed fix: Bir çalışma, Bitcoin işlemlerinin kaydedildiği zincirdeki (blokzincirdeki) her coin'i (ayrı bir bitcoin parçasını) saydığında, bu coin'lerin örneklem olarak alındığı daha geniş bir evren yoktur: 2015 ile 2025 arasındaki fark, doğrudan farkın kendisidir.
- **F6** (critical, segment 15): “Değiştirmez” turns the hypothetical “would not change” into a categorical statement. The translation also makes the effect, rather than the result, what would not change the reader’s description.  
  Proposed fix: Etki bu büyüklüğün altında kalsaydı, istatistiksel kanıt ne kadar güçlü olursa olsun, sonuç okurun davranışı nasıl tanımlaması gerektiğini değiştirmezdi.
- **F7** (critical, segment 16): “Var olmadığının kanıtı olarak okunamaz” can be read as saying that non-detection does not prove absence. The English goes further: when the test cannot detect the meaningful effect, non-detection cannot even be taken as evidence of absence.  
  Proposed fix: Bir test anlamlı etkiyi saptayamıyorsa, bir şey bulunamaması o etkinin yokluğuna işaret eden bir bulgu olarak yorumlanamaz.
- **F8** (major, segment 17): “Yoksa her şey dolar mı?” can be read as asking whether everything is dollars, rather than whether everything is priced in dollars.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şey dolar cinsinden mi fiyatlanıyor?]
- **F9** (major, segment 18): “Coin büyüklüğü ve devir hızı” leaves the heading’s subject unclear on its own. A heading using “coin” must also name bitcoin.  
  Proposed fix: Sayısal bir örnek: bitcoin coin'lerinin büyüklüğü ve devir hızı
- **F10** (major, segment 19): “Coin'lerde tutulan bitcoin'in ne kadar hızlı harcandığını” can suggest that people deliberately hold the bitcoin and then use it to make purchases. The study measures how quickly bitcoin contained in the coins moves. The first use of “harcanmak” lacks the required explanation.  
  Proposed fix: farklı büyüklükteki coin'lerde bulunan bitcoin'in ne kadar hızlı harcandığını (burada harcanmak, zincir üzerinde taşınmak demektir; bu hareketin bir ödeme olması gerekmez)
- **F11** (major, segment 22): “En büyük coin'leri … çıkarmanın” does not say what the coins are removed from and can suggest taking them out of circulation. The test leaves them out of the calculation.  
  Proposed fix: İkinci bir test, en büyük coin'leri (oluşturulduklarında en az 10.000 BTC içerenleri) hesaplama dışında bırakmanın 2020–22'de 100+ BTC tutarındaki coin'lerin devir hızını en az yarı yarıya düşürüp düşürmeyeceğini sordu.
- **F12** (critical, segment 24): “Önemli olacak bir etki” sounds like a prediction that an effect will be important. The reporting rule is conditional on whether the test can detect an effect large enough to matter.  
  Proposed fix: Kuralımız şudur: Test, önem eşiğini karşılayan bir etkiyi saptayamıyorsa, sıfır sonuç (null) hiçbir zaman "etki yok" diye değil, "belirlenemedi" diye bildirilir.
- **F13** (critical, segment 26): “Yaklaşık 8 ile 100'ün üzerinde değişen büyüklük oranları” can be read as ratios of coin amounts, rather than turnover ratios between size groups. It also obscures that the range runs from roughly 8 to over 100. “2 katını” leaves the comparison point unclear: 2 is the threshold, not a multiplier of another figure.  
  Proposed fix: Protokol, keşif aşamasında görülen etkilerin (coin büyüklüğü grupları arasındaki devir hızı oranları yaklaşık 8'den 100'ün üzerine kadar uzanıyordu) 2 kat eşiğini çok aştığını belirtir.
- **F14** (major, segment 26): “Bir başarısızlık bilgi verici olurdu” could refer to a test malfunction or a failure of the study. In context, the informative outcome would have been not meeting the meaningful-effect threshold.  
  Proposed fix: Bu yüzden testte eşik karşılanmasaydı, bu sonuç da bilgi verirdi.

## Could not verify

Nothing listed.
