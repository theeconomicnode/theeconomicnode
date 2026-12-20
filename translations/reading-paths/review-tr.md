# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `7c048fed8c5a447524771f27b425086b23269718699d122db12d36b2e314cca2`; 14109 tokens in, 7959 out; about $0.05.

## Verdict

Only after the fixes below. The Turkish needs to distinguish rule compliance from rules remaining in force, state the dollar-roundness result as an excess over chance, and make several reading-path labels and study summaries clear to nonspecialist readers.

## Findings

- **F1** (major, segment 2): In the standalone description, “Yeni misiniz?” drops “here,” and “saklanıyor” can suggest storing or hiding bitcoin rather than saving it, the economic contrast intended here.  
  Proposed fix: Bu sitede yeni misiniz? Parayla ilgili basit bir soruyla başlayın: Örneğin, bitcoin harcanıyor mu, biriktiriliyor mu? Çalışmalarımızda ne bulduğumuzu ve bu çalışmaların neyi gösteremediğini görün.
- **F2** (major, segment 7): “Bir okuma yolu bulun” can mean finding a way to read, rather than finding a guided sequence of studies.  
  Proposed fix: Bir okuma rotası bulun
- **F3** (major, segment 11): “Kurallar geçerli kalıyor mu?” asks whether the rules remain in force. The English asks whether the rules are followed when breaking them pays.  
  Proposed fix: Kuralları çiğnemenin kazanç sağladığı durumlarda da kurallara uyuluyor mu?
- **F4** (major, segment 13): “Küçük kullanıcılar” can suggest young users rather than users who operate on a small scale. The English does not specify a particular measure of scale.  
  Proposed fix: <a href="#fees">Ücretler küçük ölçekli kullanıcılar için adil mi?</a>
- **F5** (major, segment 17): “Bir yol nasıl okunur” reads as an instruction to read a route, and “Her çalışma kendi başına durur” does not idiomatically convey that each study can be evaluated independently.  
  Proposed fix: <b>Okuma rotası nasıl izlenir?</b> Numaralar bir okuma sırası önerir; birbirini izleyen kanıtlanmış adımları göstermez. Her çalışma kendi başına değerlendirilebilir.
- **F6** (major, segment 20): At first use, “coin'leri” can mean different cryptocurrencies to a Turkish reader, rather than separately trackable pieces of bitcoin. That obscures what the study observes instead of people.  
  Proposed fix: Bitcoin esas olarak bir ödeme aracı mı, yoksa değer saklama aracı mı? İnsanları değil, yalnızca kayıtta ayrı ayrı izlenebilen bitcoin parçalarını (coin’leri) görebiliyoruz: ne sıklıkla hareket ettiklerini ve her birinin tutarını. Bu bize ipucu verir, ancak soruyu tam olarak yanıtlamaz.
- **F7** (major, segment 21): The standalone Turkish title uses “Büyük bitcoin coin’leri,” which does not make clear that the comparison concerns pieces of bitcoin with different amounts, not different cryptocurrencies.  
  Proposed fix: [Büyük bitcoin parçaları daha hızlı hareket ediyor, ancak aradaki fark daraldı]
- **F8** (major, segment 22): “Büyük coin'lerdeki bitcoin” and “küçük coin'lerdeki bitcoin” can be read as referring to different cryptocurrencies. The finding compares pieces of bitcoin by size and measures spending relative to the amount held.  
  Proposed fix: Elde tutulan tutar başına bakıldığında, büyük bitcoin parçalarındaki bitcoin küçük parçalardakinden çok daha sık harcanıyor; ancak aradaki fark 2014–19 döneminden bu yana keskin biçimde daraldı.
- **F9** (major, segment 25): The standalone title’s “Küçük bitcoin coin’leri” can suggest small cryptocurrencies rather than smaller pieces of bitcoin.  
  Proposed fix: [Küçük bitcoin parçaları daha sık hareket ediyor; bitcoin ise genel olarak daha seyrek hareket ediyor]
- **F10** (major, segment 26): In the finding summary, “Küçük bitcoin coin'leri” and “aynı yaştaki coin'ler” do not clearly identify the two groups as pieces of bitcoin.  
  Proposed fix: Küçük bitcoin parçaları, geçmişte aynı yaştaki bitcoin parçalarının harcandığından daha sık harcanıyor; bitcoin ise genel olarak daha seyrek harcanıyor. Bunun ne kadarının yalnızca bitcoin parçalarının daha yaşlı olmasından kaynaklandığı henüz belli değil.
- **F11** (major, segment 27): “Coin'lerin yalnızca yaşlanıp yaşlanmadığını sorar” sounds as though the study asks whether the coins aged at all. It asks whether the change in spending frequency can be explained simply by the coins being older.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Mevcut bitcoin'in genel olarak ne sıklıkla harcandığını inceler ve bu sıklıktaki değişimin yalnızca eldeki bitcoin parçalarının daha yaşlı olmasından kaynaklanıp kaynaklanmadığını sorar.
- **F12** (major, segment 30): “Bitcoin'in ana yuvarlak birimleri” reads as if the units themselves were rounded. The comparison is between amounts that are round in dollars and amounts that are round under the main Bitcoin units used to judge roundness.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarlar artık dolar cinsinden, bitcoin tutarlarının yuvarlak olup olmadığını değerlendirmede kullanılan başlıca birimlere göre olduğundan daha sık yuvarlak çıkıyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek görülmesi.
- **F13** (major, segment 34): “Saydıkları para biriminde” suggests physically counting money rather than using a currency to reckon amounts.  
  Proposed fix: İnsanlar, hesaplarını yaptıkları para biriminde yuvarlak tutarlar seçme eğilimindedir.
- **F14** (major, segment 38): “Hangi para birimlerine yuvarlanıyor?” suggests that someone or something rounds the amounts to a currency. The title asks in which currencies the recorded amounts come out round.  
  Proposed fix: [Bitcoin tutarları hangi para birimleri cinsinden yuvarlak çıkıyor?]
- **F15** (critical, segment 39): “Her 100 Bitcoin tutarının yaklaşık 2,7'si … yuvarlaktır” can be read as the total share of round amounts. The 2.7 per 100 is the excess above the number expected by chance, and that excess is concentrated below $3,000.  
  Proposed fix: 10.000 ABD dolarının altındaki Bitcoin tutarları arasında, her 100 tutarda ABD doları cinsinden yuvarlak olanların sayısı tesadüfen beklenenden yaklaşık 2,7 daha fazladır. Bu fazlalık çoğunlukla 3.000 ABD dolarının altındaki tutarlarda görülür. Euro, yuan, yen ve sterlin ya çok az iz bırakıyor ya da hiç bırakmıyor.
- **F16** (major, segment 43): “Küçük kullanıcılar” can be read as referring to young users rather than users who operate on a small scale.  
  Proposed fix: Ücretler küçük ölçekli kullanıcılar için adil mi?
- **F17** (major, segment 44): “Küçük kullanıcılar” can suggest young users, and “payından” does not clearly attach the share to those users.  
  Proposed fix: Küçük ölçekli kullanıcılar sonuçta paylarına düşenden fazlasını mı ödüyor?
- **F18** (major, segment 49): The repeated standalone title uses “Küçük bitcoin coin’leri,” which can suggest small cryptocurrencies rather than smaller pieces of bitcoin.  
  Proposed fix: [Küçük bitcoin parçaları daha sık hareket ediyor; bitcoin ise genel olarak daha seyrek hareket ediyor]
- **F19** (major, segment 52): “Kurallar geçerli kalıyor mu?” changes the section question from whether miners follow the rules to whether the rules remain in force.  
  Proposed fix: Kuralları çiğnemenin kazanç sağladığı durumlarda da kurallara uyuluyor mu?
- **F20** (major, segment 60): “Kullanıcı tarafından bakar” is an unnatural use of “tarafından,” which normally marks who performs an action. The study looks at block timing from the user's perspective; it is not performed by the user.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Blokların geliş zamanlarını kullanıcı açısından inceler: bloklar daha yavaş geldiğinde ücret oranları daha yüksekti.
- **F21** (major, segment 61): The linked question repeats “küçük kullanıcılar,” which can suggest young users instead of users who operate on a small scale.  
  Proposed fix: Bulgusu ve sınırlılıkları <a href="#fees">Ücretler küçük ölçekli kullanıcılar için adil mi?</a> bölümünde özetlenmiştir.

## Could not verify

- Whether the separately translated tooltip strings in segments 9–11 replace the English title attributes shown in segment 8 on the rendered Turkish page.
