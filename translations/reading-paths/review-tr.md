# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d2e0e11bab760c4c7160cb043a420f964e0e0409d6ecd5ada34b22170ff406e8`; 9178 tokens in, 6049 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the aggregate scope of several findings, make the fee and mining results clear, and state the limits of the studies without implying that an untested event occurred or that a direct test has already been done.

## Findings

- **F1** (critical, segment 5): “Nelerin gösterilemediğini” leaves out whose evidence is limited. The English says what the relevant studies cannot show, not what cannot be shown in general.  
  Proposed fix: Aşağıdan bir soru seçin; ilgili çalışmaları, bu çalışmaların neler bulduğunu ve neleri gösteremediğini inceleyin.
- **F2** (critical, segment 17): “Bitcoin'in tamamı” can be read as a claim about all bitcoin, rather than about movement in the aggregate.  
  Proposed fix: [Küçük bitcoin coin&#x27;leri daha çok hareket ediyor; bitcoin ise genel olarak daha az hareket ediyor]
- **F3** (critical, segment 18): “Bitcoin'in tamamı” obscures the aggregate scope. “Coin'lerin yaşlanmasından” also shifts the unresolved explanation from the coins being older to the process of aging.  
  Proposed fix: Küçük bitcoin coin'leri, aynı yaştaki coin'lerin eskiden harcandığından daha sık harcanıyor; bitcoin ise genel olarak daha az harcanıyor. Bunun ne kadarının yalnızca coin'lerin daha yaşlı olmasından kaynaklandığı henüz belli değil.
- **F4** (major, segment 22): “Elde tutulan miktara göre” can be read as saying that spending frequency varies with the amount held. The English compares spending relative to the amount held, and the glossary term is “tutar”.  
  Proposed fix: Elde tutulan tutar başına, büyük coin'lerdeki bitcoin küçük coin'lerdeki bitcoin'e kıyasla çok daha sık harcanıyor; ancak aradaki fark 2014–19 döneminden bu yana keskin biçimde daraldı.
- **F5** (critical, segment 26): “Bitcoin'in ana yuvarlak birimlerinden çok dolar cinsinden daha sık yuvarlak” does not clearly compare the frequency of round amounts under the two denominations.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarların dolar cinsinden yuvarlak bir değere denk gelmesi, artık bitcoin'in başlıca yuvarlak birimleri cinsinden yuvarlak bir değere denk gelmesinden daha sık görülüyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek görülmeye başlaması.
- **F6** (critical, segment 32): “Bitcoin'in ana yuvarlak birimlerinden çok dolar cinsinden daha sık yuvarlak” does not clearly compare the frequency of round amounts under the two denominations.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarların dolar cinsinden yuvarlak bir değere denk gelmesi, artık bitcoin'in başlıca yuvarlak birimleri cinsinden yuvarlak bir değere denk gelmesinden daha sık görülüyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek görülmeye başlaması.
- **F7** (critical, segment 37): “Doğrudan bir test daha yapılacak” suggests that another direct test will be done, implying that one has already been done. The English says a direct test is still pending.  
  Proposed fix: Doğrudan bir test henüz yapılmadı.
- **F8** (critical, segment 38): “Yavaş geldiğinde” drops the comparison in “come slower” and makes the finding sound as though it applies to an absolute category of slow blocks.  
  Proposed fix: [Bitcoin blokları daha yavaş geldiğinde ücretler yükselir]
- **F9** (critical, segment 39): “En çok en ucuz işlemler değişti” says the transactions themselves changed. The result concerns how much their fee rates changed.  
  Proposed fix: 2016'dan 2024'e kadar, bloklar %10 daha yavaş geldiğinde tipik ücret oranı yaklaşık %36 daha yüksekti ve en büyük değişim en ucuz işlemlerin ücret oranlarında görüldü.
- **F10** (critical, segment 41): “Yer ayırıp tutmadığını” can mean reserving space, rather than deliberately leaving block space unused. That changes the behavior the study cannot rule out.  
  Proposed fix: <b>Neyi göstermediği:</b> Çalışma, madencilik havuzlarının blok alanının bir kısmını hiçbir zaman bilerek boş bırakmadığını gösteremez; tek bir havuzun bunu yapması bu toplamlara yansımayabilir.
- **F11** (critical, segment 42): “Bitcoin'in tamamı” can be read as a claim about all bitcoin, rather than about movement in the aggregate.  
  Proposed fix: [Küçük bitcoin coin&#x27;leri daha çok hareket ediyor; bitcoin ise genel olarak daha az hareket ediyor]
- **F12** (critical, segment 43): “Bitcoin'in tamamı” obscures the aggregate scope. “Coin'lerin yaşlanmasından” also shifts the unresolved explanation from the coins being older to the process of aging.  
  Proposed fix: Küçük bitcoin coin'leri, aynı yaştaki coin'lerin eskiden harcandığından daha sık harcanıyor; bitcoin ise genel olarak daha az harcanıyor. Bunun ne kadarının yalnızca coin'lerin daha yaşlı olmasından kaynaklandığı henüz belli değil.
- **F13** (major, segment 48): “Kurallar bükülmeyi ödüllendirdiğinde madenciler onları büküyor mu?” is a literal rendering that obscures the question: whether miners take advantage of an incentive to bend the rules.  
  Proposed fix: Kuralları esnetmek kazanç sağladığında, madenciler bunu yapıyor mu?
- **F14** (major, segment 49): “Madencilik sıfırlaması” suggests that mining itself is reset, rather than its difficulty being adjusted. “Buna göre hareket ettiklerine” does not clearly refer to miners acting on the incentive.  
  Proposed fix: [Bitcoin'de madencilik zorluğunun yeniden ayarlanması, madencileri bu ayarı kendi lehlerine kullanmaya teşvik ediyor. Bunu yaptıklarına dair bir işaret yok]
- **F15** (critical, segment 50): “Bloklar sıfırlamalardan önce anlamlı biçimde yavaşlamadı” can sound like a claim about statistical significance rather than a slowdown of meaningful size. “Kaydedilen zamanlar neredeyse hiç itilmedi” does not intelligibly report that the recorded times were shifted very little.  
  Proposed fix: 2009'dan bu yana 235 iki haftalık dönem boyunca, madencilerin bunu birlikte yaptığına dair bir işaret bulmadık: zorluk ayarlamalarından önce blokların geliş hızı kayda değer ölçüde düşmedi ve kaydedilen zamanlar çok az kaydırıldı.
- **F16** (critical, segment 51): “İki haftalık zorluk sıfırlamasını bükmek” obscures what miners might have tried to influence and can make two weeks sound like the duration of the adjustment rather than its frequency.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Madencilerin, iki haftada bir yapılan zorluk ayarlamasını kendi lehlerine yönlendirmek için birlikte hareket edip etmediğini test eder.
- **F17** (critical, segment 52): “Tek bir madenci ya da havuzun yaptığı münferit manipülasyonu” can read as referring to manipulation that actually occurred. The English says only that this possibility cannot be ruled out.  
  Proposed fix: <b>Neyi göstermediği:</b> Tek bir madencinin ya da havuzun münferit bir manipülasyon yapmış olma ihtimalini veya önceden belirlediğimiz eşiklerin altında etkiler bulunma ihtimalini dışlayamaz.
- **F18** (critical, segment 53): “Yavaş geldiğinde” drops the comparison in “come slower” and makes the finding sound as though it applies to an absolute category of slow blocks.  
  Proposed fix: [Bitcoin blokları daha yavaş geldiğinde ücretler yükselir]
- **F19** (critical, segment 54): “En çok en ucuz işlemler değişti” says the transactions themselves changed. The result concerns how much their fee rates changed.  
  Proposed fix: 2016'dan 2024'e kadar, bloklar %10 daha yavaş geldiğinde tipik ücret oranı yaklaşık %36 daha yüksekti ve en büyük değişim en ucuz işlemlerin ücret oranlarında görüldü.
- **F20** (major, segment 55): “Blok hızı” can mean block processing or propagation speed. “Block pace” here refers to how frequently blocks arrive.  
  Proposed fix: Blokların geliş sıklığının ücretlerle nasıl ilişkili olduğuna bakar.
- **F21** (critical, segment 56): “Yer ayırıp tutmadığını” can mean reserving space, rather than deliberately leaving block space unused. That changes the behavior the study cannot rule out.  
  Proposed fix: <b>Neyi göstermediği:</b> Çalışma, madencilik havuzlarının blok alanının bir kısmını hiçbir zaman bilerek boş bırakmadığını gösteremez; tek bir havuzun bunu yapması bu toplamlara yansımayabilir.

## Could not verify

Nothing listed.
