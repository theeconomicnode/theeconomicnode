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
