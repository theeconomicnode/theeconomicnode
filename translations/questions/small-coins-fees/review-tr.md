# Translation review: /tr/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `be7dcb073776b386b476c89e07414d825d64837ac741ade232ec51417b45f6ba`; 11984 tokens in, 4781 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve how the study allocated fees, what the annual percentage measures, and what the study cannot say about who bore the fees. The complete English description is also needed before that segment can be signed off.

## Findings

- **F1** (major, segment 1): “En küçük coin'lere atfedilir” replaces the plain question “come from the smallest coins” with technical attribution language and leaves “coin” unexplained in a standalone title.  
  Proposed fix: Bitcoin ağındaki ücretlerin ne kadarı en küçük coin'lerden (ayrı bitcoin parçalarından) geliyor?
- **F2** (major, segment 2): “0,01 bitcoin'in altındaki coin'lere ... atfedildi” leaves “coin” unexplained and does not make clear to a standalone reader that the fees were assigned in a calculation, not necessarily paid by the owners of those coins.  
  Proposed fix: 2025'te Bitcoin ağındaki ücretlerin yaklaşık %57'si, yapılan hesaplamada her biri 0,01 bitcoin'den az bitcoin içeren coin'lere (ayrı bitcoin parçalarına) düştü. Oysa o yıl bitcoin'in tamamının yüzde birin yarısından azı bu coin'lerde bulunuyordu.
- **F3** (major, segment 5): “En küçük coin'lere atfedilir” changes the plain wording of the English question and leaves “coin” unexplained in the heading.  
  Proposed fix: Bitcoin ağındaki ücretlerin ne kadarı en küçük coin'lerden (ayrı bitcoin parçalarından) geliyor?
- **F4** (major, segment 6): “Harcanmayı bekleyen” leaves “spent” open to the everyday reading of money used to make a payment. Here it means the coin was moved, whether or not there was a payment.  
  Proposed fix: Coin, henüz harcanmamış ayrı bir bitcoin parçasıdır. Burada “harcanmak” aktarılmak anlamına gelir; aktarımın bir ödeme olması gerekmez.
- **F5** (critical, segment 8): “Önceden belirlenen beş yıl” says the five years were selected in advance and drops the explicit reference to testing in “five years tested in advance.”  
  Proposed fix: Verileri önceden test edilen beş yılın her biri için her işlem ücreti, o işlemde harcanan coin'lere, her coin'in değeriyle orantılı olarak paylaştırıldı.
- **F6** (critical, segment 8): “Her yıl üzerinden ortalaması alınan tüm bitcoin'in” makes the annual averaging apply to total bitcoin. The English applies it to the share of all bitcoin contained in these coins, separately for each year.  
  Proposed fix: Her yıl için ayrı ayrı hesaplanan ortalamaya göre, bitcoin'in tamamının yüzde birin yarısından azı bu coin'lerde bulunuyordu.
- **F7** (major, segment 10): “Büyük sahipler” does not identify what these people own or what makes them large. “Large holders” means people or entities holding large amounts of bitcoin.  
  Proposed fix: Borsalar, ödeme hizmetleri ve elinde büyük miktarda bitcoin tutanlar da 0,01 bitcoin'in altındaki coin'leri harcar; bu yüzden çalışma herhangi bir ücretin kimin parasıyla ödendiğini söyleyemez.
- **F8** (critical, segment 10): “Kimin yüklendiğini değil” does not clearly convey “not who bore them”: the calculation cannot identify who ultimately bore the cost of the fees.  
  Proposed fix: Bir ücret bir işleme aittir; dolayısıyla ücreti coin'lerin değerine göre paylaştırmak, ücretin hangi coin'lere atfedildiğini gösterir, yükünün kimin üzerinde kaldığını değil.
- **F9** (major, segment 12): “Ücretlerin ... nereye düştüğü” is an opaque calque, and “küçük sahipler” does not say that these are holders of small amounts of bitcoin. This blurs the distinction between coin size and the size of someone's holdings.  
  Proposed fix: Bu bulgu, ücretlerin coin'lerin içerdiği bitcoin miktarına göre nasıl dağıldığını gösterir. Elinde az miktarda bitcoin tutanların daha fazla ücret ödediği anlamına gelmez.
- **F10** (major, segment 12): “Bitcoin ise coin'ler dururken sayılır” leaves it unclear whether the measure is the number of coins or the amount of bitcoin in unspent coins. The English contrasts fees counted at spending with bitcoin amounts counted while the coins remain unspent.  
  Proposed fix: Farkın bir kısmı hesaplama biçiminden kaynaklanıyor olabilir: ücretler coin'ler harcandığında, bitcoin miktarı ise coin'ler henüz harcanmamışken hesaba katılır.
- **F11** (major, segment 12): “Tahmin değil” can be read as saying that the result is not an estimate. The English says it is not a forecast.  
  Proposed fix: Bu, geçmişe ilişkin bir tablodur; geleceğe yönelik bir tahmin değildir.
- **F12** (critical, segment 13): “Değerlerinden çok daha fazla ücret taşır” can mean that the fee amounts exceed the coins' own value. The cited title compares the coins' share of fees with their share of all bitcoin.  
  Proposed fix: [Bitcoin'de az bitcoin içeren coin'lerin ücretlerdeki payı, toplam bitcoin miktarındaki paylarından çok daha yüksek]

## Could not verify

- Segment 2: The English description ends mid-sentence at “That shows where”. The missing continuation cannot be checked or translated from the supplied text.
- Segment 8: “Tested in advance” does not say what the testing preceded or whether the authors meant that the years or checks were specified in advance. The proposed wording preserves the explicit reference to testing without adding a claim about prior selection.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to explain what the counted coins are, and the offer link needs to name the options it leads to.

- **F13** (major, segment 2): The standalone description leaves “coin'lere” unexplained. A Turkish reader could take “coin” to mean a type of cryptocurrency rather than a separate piece of bitcoin. The 0,01 bitcoin threshold applies to each piece.  
  Proposed fix: 2025'te Bitcoin ücretlerinin yaklaşık %57'si, her biri 0,01 bitcoin'den küçük olan coin'lere (ayrı bitcoin parçalarına) atfedildi. Oysa o yıl toplam bitcoin miktarının yüzde birinin yarısından azı bu coin'lerde bulunuyordu.
- **F14** (major, segment 15): “Boyutlara” suggests physical dimensions rather than the available levels of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Kapsam seçeneklerine ve örnek sorulara bakın</a>
