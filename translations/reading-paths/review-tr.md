# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `aac8874f4680d433320c8d704a910a2157d546ed2e0a05c9be09149aa99627fc`; 16727 tokens in, 6507 out; about $0.10.

## Verdict

Only after the fixes below. The translation drops the exact period from one study title and the dollar example from another, strengthens a frequency claim, and obscures several distinctions about what the studies measured.

## Findings

- **F1** (major, segment 2): The colon before “bitcoin harcanıyor mu” presents the question as the prescribed starting point, not an example. “Sınırlarını görün” does not explicitly say what the studies cannot show, and the standalone description leaves “harcanıyor” open to being read as payment.  
  Proposed fix: Bu sitede yeni misiniz? Parayla ilgili basit bir soruyla başlayın. Örneğin, bitcoin harcanıyor mu, yoksa biriktiriliyor mu? Burada harcanmak, bitcoin'in hareket etmesi demektir; bu hareketin ödeme olması gerekmez. Çalışmalarımızın ne bulduğunu ve neyi gösteremediğini görün.
- **F2** (major, segment 8): At the first visible use of “harcanıyor,” there is no gloss to distinguish movement from payment.  
  Proposed fix: <a href="#spent">Bitcoin harcanıyor mu, biriktiriliyor mu?</a> Burada “harcanmak”, bitcoin'in hareket etmesi demektir; bu hareketin ödeme olması gerekmez.
- **F3** (major, segment 20): “Yoksa her şey dolar mı?” does not clearly ask whether all the prices are set in dollars. The second half of the standalone title needs to retain the pricing question.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şeyin fiyatı dolar cinsinden mi?]
- **F4** (critical, segment 21): “Çoğu zaman” implies that whole-dollar amounts occurred most of the time. “Often” does not assert a majority.  
  Proposed fix: 2025'te küçük coin'lerin (100 $'ın altındakiler) tutarları sıklıkla dolar cinsinden tam sayıydı, ama bitcoin cinsinden de aynı sıklıkta yuvarlaktı.
- **F5** (critical, segment 24): “On iki yıl boyunca” omits the exact 2014–25 period. “Son zamanlarda daha az” can mean that large coins themselves were spent less often, rather than that the gap narrowed. The translated title also leaves “coin'ler” unqualified by “bitcoin.”  
  Proposed fix: [2014–25 döneminde büyük bitcoin coin'leri küçüklerden daha sık harcandı, ancak son dönemde aradaki fark daraldı]
- **F6** (major, segment 25): “Eşit bitcoin tutarları için” can be read as comparing individual coins of equal value. The comparison is between coin-size groups for equal total quantities of bitcoin.  
  Proposed fix: Son zamanlarda fark küçüldü, ancak on iki yıllık dönemin genelinde, eşit toplam bitcoin miktarları karşılaştırıldığında büyük coin'ler küçük coin'lerden daha sık harcandı.
- **F7** (critical, segment 30): “Mevcut bitcoin'in tamamının ne sıklıkla harcandığını” can mean how often all existing bitcoin was spent together. The English describes an aggregate spending measure, not an event in which the entire supply moved.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Mevcut bitcoin'in tamamı üzerinden harcanma sıklığını inceler ve değişimin coin'lerin yaşının artmasından ibaret olup olmadığını sorar.
- **F8** (major, segment 34): “Yoksa her şey dolar mı?” does not clearly ask whether all the prices are set in dollars. The second half of the standalone title needs to retain the pricing question.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şeyin fiyatı dolar cinsinden mi?]
- **F9** (critical, segment 37): The Turkish title omits “like $50,” the concrete example of a round dollar amount.  
  Proposed fix: [Bitcoin tutarları 50 $ gibi yuvarlak dolar tutarlarına denk geliyor mu?]
- **F10** (major, segment 38): “Yanlarındaki tutarlara” does not clearly identify the comparison as amounts numerically close to each round dollar amount.  
  Proposed fix: 2020'den bu yana 10.000 $'ın altındaki bitcoin tutarları, yuvarlak dolar tutarlarına bunların hemen altındaki ve üstündeki değerlere kıyasla daha sık denk geliyor. Euro, yen, sterlin ve yuan cinsinden yuvarlak tutarlara ise çok daha seyrek rastlanıyor.
- **F11** (major, segment 45): “Daha yavaş bloklar” can be read as blocks that are slow to process. The finding concerns blocks arriving at longer intervals.  
  Proposed fix: 2016'dan 2024'e kadar, bloklar daha uzun aralıklarla geldiğinde ücretler daha yüksekti; en çok artanlar en düşük ücretlerdi.
- **F12** (major, segment 47): “Blok alanını ... geri tutmak” is a literal calque that does not clearly convey the behavior the study cannot rule out: miners deliberately leaving block space unused.  
  Proposed fix: <b>Neyi göstermediği:</b> Bu çalışma, madenci gruplarının blok alanının bir bölümünü hiçbir zaman bilerek boş bırakmadığını gösteremez; tek bir grubun böyle davranması bu toplamlara yansımayabilir.
- **F13** (major, segment 54): “Bitcoin'in madenciler onu” has a broken possessive construction and an unclear pronoun in a title that must stand alone.  
  Proposed fix: [Madenciler birlikte hareket ederek Bitcoin'i yavaşlatabilirdi. Bunu yaptılar mı?]
- **F14** (major, segment 55): “Blok süreleri” can be read as the duration of individual blocks rather than the intervals between them. The finding distinguishes those intervals from the times recorded on the blocks.  
  Proposed fix: Bitcoin'in iki haftalık 235 döneminde ağ genelindeki ortalama, ne bloklar arasındaki sürelerde ne de bloklara yazılan zaman bilgilerinde önemli sayılacak büyüklükte bir örüntü gösterdi.
- **F15** (major, segment 56): “Madenciliğin ne kadar zor olduğunu ... sıfırlayan” suggests that mining difficulty is set to zero. The rule sets the difficulty anew.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Madencilik zorluğunu iki haftada bir yeniden ayarlayan kuralı esnetmek için madencilerin birlikte hareket edip etmediğini sınar.

## Could not verify

- Whether the published page substitutes the Turkish attribute values from segments 13–15 for the English tooltips embedded in segment 12.
- Whether cited titles and any cross-page heading references match the exact titles and headings on their destination pages.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to preserve the model’s conditional result, distinguish fee shares from fee amounts, and state the study comparisons and limitations clearly.

- **F16** (major, segment 15): “Belirliyor mu?” asks whether rewards and rules determine what happens. “Shape” asks whether they influence it.  
  Proposed fix: Ödüller ve kurallar Bitcoin'de olup bitenleri şekillendiriyor mu?
- **F17** (major, segment 21): “Bir adım büyüklüğünde” and “daha ince bir adımda” do not tell a standalone reader that the step is the spacing between amounts counted as round.  
  Proposed fix: 2025'te, ardışık yuvarlak değerler arasında kullanılan aralıklardan birinde dolar cinsinden yuvarlak tutarlar bitcoin cinsinden yuvarlak tutarlardan daha sık görüldü; daha dar aralık kullanıldığında ise daha seyrek görüldü.
- **F18** (critical, segment 33): “Küçük coin'lere göre” flattens the comparison group from “tiny” to “small.” The sentence also compares the lock itself with coins, rather than comparing how often the same kind of lock appeared in the two groups.  
  Proposed fix: Bitcoin'de 2017–25 arasında, tek başına harcanan orta tutarlı coin'lerde birden fazla anahtar belirten kilitler, yine tek başına harcanan çok küçük tutarlı coin'lerdekine göre dört katı aşkın sıklıkta görüldü; bazıları gizli kalmış olabilir.
- **F19** (major, segment 34): In “daha sık birden fazla anahtar belirten bir kilit,” “daha sık” can modify how often the lock names keys. The question is how often bigger coins have that kind of lock.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Şu soruyu sınar: Birden fazla anahtar belirten kilitler, daha büyük Bitcoin coin'lerinde daha mı sık görülür?
- **F20** (major, segment 35): “Boyutu” can be read as data size rather than the bitcoin amount. “Kilidi, ne kadar güvenli olduğunun” also leaves it unclear whether the passage is about the safety of the coin or of the lock.  
  Proposed fix: <b>Neyi göstermediği:</b> Bir coin'in içerdiği bitcoin miktarı kimsenin servetini göstermez; coin'in kilidi de o coin'in ne kadar güvende olduğunun ölçüsü değildir.
- **F21** (major, segment 42): “Yanlarındaki tutarlar” does not clearly identify nearby values on either side of the round amounts. “Fazlalık” then leaves that same comparison implicit for the other currencies.  
  Proposed fix: 2020 ile Kasım 2026 arasında, 10.000 ABD dolarının altındaki bitcoin tutarları, yuvarlak dolar değerlerine, bu değerlerin hemen altındaki ve üstündeki tutarlara kıyasla daha sık denk geldi; yuvarlak avro, yen, sterlin ve yuan değerlerinde ise yakındaki tutarlara göre görülen fazlalık çok daha azdı.
- **F22** (major, segment 50): “Ucuz uçta” is a literal rendering that does not clearly identify the lowest fee rates as the group with the largest percentage rise.  
  Proposed fix: en büyük yüzdesel artışın en düşük ücret oranlarında görüldüğünü
- **F23** (critical, segment 51): “Alanı geri tutmak” obscures the limitation: the study cannot show that no miner withheld block space, and the totals might not reveal withholding by one group.  
  Proposed fix: <b>Neyi göstermediği:</b> Hiçbir madencinin blok alanının bir kısmını kullanıma sunmaktan kaçınmadığını gösteremeyiz. Bir grup böyle davranmış olsaydı, bu durum bu toplamlara yansımayabilirdi.
- **F24** (critical, segment 56): “Bu yükseliş” suggests an increase over time. “That bump” is the excess over the expected number of coins spent at about the one-hour mark.  
  Proposed fix: 2015'te başlayan dört yıllık dönemde, Bitcoin'de kayda geçmelerinden yaklaşık bir saat sonra harcanan coin'lerin sayısı beklenenden fazlaydı; 2025'e gelindiğinde bu fazlalığın yalnızca küçük bir kısmı kalmıştı.
- **F25** (critical, segment 58): “Kimsenin ... beklediğini” leaves the scope of the negation unclear: the study cannot show that anyone ever waited an hour. “Daha az beklediğini” can also mean waiting less often, rather than waiting for less time.  
  Proposed fix: <b>Neyi göstermediği:</b> Bitcoin'in kaydı insanları değil coin'leri gösterir; bu nedenle bu bulgu, herhangi birinin geçmişte bir saat beklemiş olduğunu ya da şimdi daha kısa süre beklediğini gösteremez.
- **F26** (critical, segment 59): “Değerlerine kıyasla çok daha fazla ücret taşıyor” can be read as saying that fees exceed the coins' value. The finding compares the share of fees assigned to small coins with their share of the total bitcoin amount.  
  Proposed fix: [Bitcoin'de küçük coin'lere düşen ücret payı, bu coin'lerin toplam bitcoin miktarındaki payından çok daha büyük]
- **F27** (critical, segment 60): “Bu coin'lerin bitcoin içinde bulunduğu pay” does not identify the denominator of the 60-to-140 comparison: the share of the total amount of bitcoin held, not a share of the number of coins.  
  Proposed fix: Bitcoin'de, 2018–25 aralığında incelenen beş yılda, her biri 0,01 bitcoin'den az içeren coin'lere atanan ücretlerin toplam ücretler içindeki payı, bu coin'lerin elde tutulan toplam bitcoin miktarındaki payının yaklaşık 60 ila 140 katıydı.
- **F28** (major, segment 61): “Paylarından fazla ücret” leaves the benchmark unclear. The question is whether the coins' share of fees exceeds their share of the bitcoin amount, not whether their fees exceed their value.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Şu soruyu sınar: Bitcoin'de, tutarı 0,01 bitcoin'in altında olan coin'lere düşen ücret payı, bu coin'lerin toplam bitcoin miktarındaki payından daha mı yüksek?
- **F29** (major, segment 63): The link replaces the required English study title instead of keeping it and appending the Turkish title in brackets. “Mal olur mu?” also leaves the hypothetical use of the new signatures unstated.  
  Proposed fix: <span class="badge b-study">Çalışma</span> <span class="muted">26 Aralık 2026</span>
<a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Yeni Bitcoin imzaları kullanılsaydı, bunların maliyeti çok küçük coin'lerin içerdiği bitcoin miktarını aşar mıydı?]
- **F30** (critical, segment 64): “Yol açar” turns the model's conditional “would make” into a statement of what happens. “Sabit ücret fiyatı” also obscures the model's fixed unit price for fees.  
  Proposed fix: Ücretler için tek bir sabit birim fiyat varsayan modelde, en az yer kaplayan yeni imza kullanılsaydı, Bitcoin'deki coin'lerin neredeyse yarısı için ücret, ilgili coin'in içerdiği bitcoin miktarını aşardı; söz konusu coin'lerin hepsi çok küçük tutarlı.
- **F31** (critical, segment 65): “Daha pahalı hale getirir mi?” frames the research question as a general effect rather than asking what would happen if the new signatures were used.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Şu soruyu sınar: Yeni Bitcoin imzaları kullanılsaydı, küçük bir coin'i bir işleme eklemenin maliyeti, coin'in içerdiği bitcoin miktarını aşar mıydı?
- **F32** (major, segment 67): “Belirliyor mu?” asks whether rewards and rules determine what happens. “Shape” asks whether they influence it.  
  Proposed fix: Ödüller ve kurallar Bitcoin'de olup bitenleri şekillendiriyor mu?
- **F33** (critical, segment 73): “Tek başına hareket eden ... etkisini dışlayamaz” says the study cannot rule out an effect from a lone miner or group, taking the action itself for granted. The English says it cannot rule out that a miner or group acted alone at all.  
  Proposed fix: <b>Neyi göstermediği:</b> Bir madencinin ya da bir madenci grubunun tek başına hareket etmiş olma olasılığını dışlayamaz. Önceden önemli sayacağımıza karar verdiğimiz büyüklükten daha küçük etkileri de dışlayamaz.

## Minimal-diff review, 2026-12-28

Segments [33, 34, 51, 56, 57, 58, 59, 60, 61, 64, 65, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation makes an open possibility about miners sound counterfactual, leaves the starting point of the one-hour comparison unclear, and risks misidentifying the bitcoin used as the denominator in the fee comparison.

- **F34** (critical, segment 51): “Bir grup böyle davranmış olsaydı” reads as a past counterfactual. The English leaves open whether a group actually held back block space and says the totals might not reveal it if one did.  
  Proposed fix: Bir grup böyle davrandıysa, bu durum bu toplamlara yansımamış olabilir.
- **F35** (major, segment 57): “Bitcoin, geldikten bir saat sonra” leaves it unclear what arrived and where. It can read as the arrival of Bitcoin itself rather than the point at which individual coins appeared in Bitcoin’s record.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Şu soruyu sınar: Bitcoin'de coin'lerin kayda geçtikten bir saat sonra harcanması alışılmadık ölçüde sık mıydı ve bu durum sürdü mü?
- **F36** (major, segment 60): “Elde tutulan toplam bitcoin miktarı” can suggest that the denominator is bitcoin people chose to keep. The comparison is between the share of fees assigned to these coins and the share of the total bitcoin amount contained in them.  
  Proposed fix: Bitcoin'de 2018–25 aralığında incelenen beş yılda, her biri 0,01 bitcoin'den az içeren coin'lere atanan ücretlerin toplam ücretler içindeki payı, bu coin'lerde bulunan bitcoin miktarının toplam bitcoin miktarı içindeki payının yaklaşık 60 ila 140 katıydı.

## Minimal-diff review, 2026-12-28

Segments [21, 24, 29, 30, 33, 34, 41, 42, 49, 50, 51, 56, 57, 58, 59, 60, 61, 63, 64, 65, 66, 70, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to restore the exact period in one study title, preserve the hypothetical nature of two claims, and make several comparisons and limitations clear in Turkish.

- **F37** (major, segment 21): “Bir adım büyüklüğünde” and “daha ince bir adımda” do not make clear that the step is the interval between successive round amounts. The distinction matters because the comparison reverses at the smaller interval.  
  Proposed fix: 2025'te, yuvarlak tutarlar arasındaki aralık için bir ölçü kullanıldığında dolar cinsinden yuvarlak tutarlar bitcoin cinsinden yuvarlak tutarlardan daha sık görüldü; daha küçük bir aralık kullanıldığında ise daha seyrek görüldü.
- **F38** (critical, segment 24): “On iki yıl boyunca” gives the duration but omits the exact period, 2014–25. “Daha çok harcandı” can also be read as a greater amount spent rather than more frequent spending, and “büyük coin'ler” does not identify Bitcoin in the translated title.  
  Proposed fix: Replace the bracketed title with [2014–25'te büyük Bitcoin coin'leri daha sık harcandı, ancak son dönemde fark azaldı].
- **F39** (major, segment 30): “Daha eski hâle gelip gelmediğini” can suggest that the coins became outdated or were from an earlier period. The question is whether the coins simply became older.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Mevcut bitcoin'in genel olarak ne sıklıkla harcandığını inceler ve coin'lerin yaşının artması dışında bir değişiklik olup olmadığını sorar.
- **F40** (major, segment 41): The translated title spells out “elli dolar,” although the glossary requires the source's digit-written example to remain in digits in the translation itself, not just in the English link text.  
  Proposed fix: Replace the bracketed title with [Bitcoin tutarları, 50 dolar gibi yuvarlak dolar tutarlarına denk geliyor mu?].
- **F41** (major, segment 42): “Yanlarındaki tutarlar” does not clearly identify numerically nearby amounts, and “fazlalık çok daha azdı” leaves unclear that the excess is in how often round figures occurred, not in their monetary value.  
  Proposed fix: 2020'den Kasım 2026'ya kadar, 10.000 doların altındaki Bitcoin tutarları, yuvarlak dolar tutarlarına bunların hemen altındaki veya üstündeki tutarlara kıyasla daha sık denk geldi; euro, yen, sterlin ve yuanda ise yuvarlak tutarlar lehine olan bu sıklık farkı çok daha küçüktü.
- **F42** (major, segment 50): “Ucuz uçta” does not tell a Turkish reader which part of the fee-rate range saw the largest percentage rise. “Ücret oranı” on its own can also be read as a percentage of the transaction amount rather than a fee per unit of block space.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> 2016'dan 2024'e kadar, blokların bir önceki döneme göre daha seyrek geldiği iki haftalık dönemlerde blok alanı birimi başına ücretlerin daha yüksek olma eğiliminde olduğunu ve yüzde olarak en büyük artışın düşük ücret oranlarında görüldüğünü gösterir.
- **F43** (critical, segment 51): “Böyle davranmış olsaydı” can imply that no group actually did this, whereas the English leaves that possibility open. “Blok alanının bir kısmını kullanıma sunmaktan kaçınmak” also narrows the wording to withholding part of the space rather than leaving block space unused.  
  Proposed fix: <b>Neyi göstermediği:</b> Blok alanını bilerek tam kullanmayan madenci olmadığını gösteremeyiz. Bir grup bunu yaptıysa, bu durum toplam rakamlara yansımamış olabilir.
- **F44** (major, segment 57): “Bitcoin, geldikten bir saat sonra” leaves the starting event unclear in Turkish. Segment 56 identifies it as the bitcoin being recorded. “Alışılmadık sıklıkta” is also less explicit than the English that spending was unusually frequent.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Şu soruyu sınar: Bitcoin, kayda geçmesinden bir saat sonra normalden daha sık mı harcanıyordu ve bu durum sürdü mü?
- **F45** (critical, segment 63): “Mal olur mu?” reads as a general or forward-looking cost question rather than explicitly preserving the hypothetical “Would.” The link also replaces the English title instead of retaining it and adding the Turkish title in brackets, as required for citations to the project's own pages.  
  Proposed fix: <span class="badge b-study">Çalışma</span> <span class="muted">26 Aralık 2026</span>
<a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Yeni Bitcoin imzaları kullanılsaydı, maliyetleri çok küçük coin'lerin içerdiği bitcoin miktarını aşar mıydı?]
- **F46** (critical, segment 66): “Kimin ne yapacağını” suggests that the study cannot identify who would take which action. The English limitation is that the model cannot show what anyone would do under the hypothetical at all.  
  Proposed fix: <b>Neyi göstermediği:</b> Yeni imzalar kullanılsaydı herhangi birinin ne yapacağını, coin'lerin kime ait olduğunu ya da ücretlerin bu durumda nasıl değişeceğini.

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 38 narrows the study question to sharp price swings, a condition the English does not state.

- **F47** (major, segment 38): “Sert dalgalandığında” adds “sharply,” implying that the study tests only sharp price swings. The English does not specify how large the swings must be.  
  Proposed fix: Replace “Bitcoin fiyatı sert dalgalandığında” with “Bitcoin fiyatı dalgalandığında”.
