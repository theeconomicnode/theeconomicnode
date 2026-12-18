# Translation review: /tr/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `40c1a65c6e3650ddc5cddc5a6ed07ac86a188b9ca246334958334928977d5bc7`; 8321 tokens in, 6111 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish economic importance from statistical detectability, identify what the reported ratios measure, and state the limits of what a test can establish.

## Findings

- **F1** (critical, segment 2): “Veriden önce” does not say that the choices are made before the researchers see the data. “Testin saptayabileceğini” leaves out what the test can detect.  
  Proposed fix: İstatistiksel olarak gerçek bir sonuç neden tek başına yeterli değildir: Çalışmalarımız, verileri görmeden önce önemli olacak en küçük etkiyi ve testin neyi saptayabileceğini nasıl belirliyor?
- **F2** (major, segment 5): “Bitcoin'i herkesin anlama biçimini” changes how a reader should understand Bitcoin into how everyone actually understands it.  
  Proposed fix: Farkın, Bitcoin'i nasıl anlamamız gerektiğini değiştirecek kadar büyük olup olmadığını söylemez.
- **F3** (major, segment 10): “Anladığımız şeyi ... iyileştirmeli” says to improve the thing understood, not our understanding. “Belirgin biçimde” stresses how noticeable the contribution is, rather than whether it is substantive.  
  Proposed fix: Sonuç, anlayışımızı kayda değer ölçüde geliştirmeli ya da neyi anlamadığımızı ortaya koyarak kayda değer bir katkı sağlamalıdır (<a href="/methods/">yöntemlerimiz nasıl işliyor</a>).
- **F4** (critical, segment 13): “İstatistiksel gücü ne olursa olsun” can be read as referring to statistical power, a technical property of the test. The English says the threshold applies regardless of the strength of the statistical evidence for the result.  
  Proposed fix: Etki bu büyüklüğün altında kaldığında, sonucu destekleyen istatistiksel kanıt ne kadar güçlü olursa olsun, sonuç bir okurun davranışı nasıl betimlemesi gerektiğini değiştirmez.
- **F5** (critical, segment 14): “Var olmadığının kanıtı” can be read as proof of absence. The limitation is stronger: if the test cannot detect the economically meaningful effect, non-detection cannot even be taken as evidence in favor of absence.  
  Proposed fix: Bir test ekonomik olarak anlamlı etkiyi saptayamıyorsa, etkinin saptanamaması, o etkinin yokluğu lehine bir gösterge olarak yorumlanamaz.
- **F6** (major, segment 15): The citation gives “Does anyone price in bitcoin?” without the required bracketed Turkish title, leaving the subject of the cited protocol untranslated.  
  Proposed fix: Bu tarihten önce dondurulan protokoller, <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Fiyatları bitcoin cinsinden belirleyen var mı?] çalışmasının protokolü de dahil olmak üzere, bu iki sayıyı belirtmiyordu.
- **F7** (critical, segment 17): “Üç dönemde ... değişip değişmediğini” can suggest changes within each period rather than across periods. “Büyüklük farkı” and “coin büyüklüğü davranışı” obscure that the comparison is of turnover rates across coin-size groups, not of coin sizes themselves. The cited title also lacks its required bracketed translation.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Büyük bitcoin coin'leri daha hızlı hareket ediyor, ancak aradaki fark daraldı] adlı çalışmamız, farklı büyüklükteki coin'lerde tutulan bitcoin'in ne kadar hızlı harcandığını ve bu hızın 2014–19, 2020–22 ve 2023–25 dönemleri arasında değişip değişmediğini soruyor. Dönem testi, hem coin büyüklüğü grupları arasındaki devir hızı farkı hem de bu farkın dönemler arasındaki değişimi için ekonomik olarak anlamlı etki eşiğini <b>2 kat</b> olarak belirledi. Protokol gerekçeyi tek satırda veriyor: Daha küçük farklar, bir okurun coin'lerin büyüklüğe göre harcanma örüntüsünü nasıl betimlemesi gerektiğini değiştirmezdi.
- **F8** (critical, segment 19): “Coin büyüklükleri arasındaki ... oran” reads as a ratio of coin sizes rather than of turnover rates for the largest and smallest groups. “En yüksek ve en düşük dönem” does not say what is highest or lowest, and “Fark 8,3” can be read as subtraction rather than a factor.  
  Proposed fix: <b>Eşiğin açıkça üstünde.</b> Modelden elde edilen, en büyük ve en küçük coin'lerin devir hızları arasındaki oran 2014–19'da yaklaşık 54, 2020–22'de 38 ve 2023–25'te 6,5 idi. Testte, aralığın alt ucuna bakılarak en yüksek dönem oranının en düşük dönem oranının en az 2 katı olup olmadığı değerlendirildi. En yüksek oranın en düşük orana oranı 8,3'tü; aralık 5,9 ile 11,3 arasındaydı. Aralığın alt ucu bile 2'nin çok üzerinde; dolayısıyla "aradaki fark daraldı" yalnızca saptanabilir değil, ekonomik olarak anlamlı bir sonuçtur.
- **F9** (critical, segment 20): “10.000 BTC veya daha fazlasıyla oluşturulanları” can mean the coins were created using that amount. The cutoff refers to the amount held in each coin at creation.  
  Proposed fix: İkinci bir test, en büyük coin'leri (oluşturuldukları andaki tutarı 10.000 BTC veya daha fazla olanları) çıkarmanın 2020–22'de 100+ BTC'lik coin'lerin devir hızını en az yarı yarıya düşürüp düşürmeyeceğini sordu.
- **F10** (major, segment 21): “Ayırt edilemedi” suggests a failure to distinguish between things. The heading is about not being able to determine whether the effect exists.  
  Proposed fix: Saptama: "hiçbir şey bulunamadı" ne zaman "belirlenemedi" demektir
- **F11** (critical, segment 22): “Onu yok saymak” means disregarding something, not concluding that it is absent. “Ayırt edilemedi” similarly obscures the reporting rule: the result leaves the existence of the effect undetermined.  
  Proposed fix: İkinci sayı başka bir hataya karşı korur: Test bir etkiyi saptayamayacak kadar zayıf olduğu için o etkinin var olmadığı sonucuna varmak. Kuralımız şudur: Test önemli olacak bir etkiyi saptayamıyorsa, sıfır sonuç (null) hiçbir zaman "etki yok" diye değil, "belirlenemedi" diye bildirilir.
- **F12** (critical, segment 24): “Büyüklük oranları” can be read as ratios of coin sizes, and “2 katını” fails to identify the factor-of-2 threshold. “Bir başarısızlık” can also suggest a procedural failure; the point is that a test that did not yield the expected result would still be informative.  
  Proposed fix: Protokol, keşif sırasında görülen etkilerin (coin büyüklüğüne göre karşılaştırılan devir hızı oranları yaklaşık 8'den 100'ün üzerine kadar uzanıyordu) 2 kat eşiğini çok aştığını, dolayısıyla test beklenen sonucu vermeseydi bunun bilgi sağlayacağını belirtir.
- **F13** (critical, segment 25): “Stoku kesin değil, sınırlıdır” can mean the supply is limited. The methodological limitation is that the stock is known only within numerical bounds, not as an exact figure.  
  Proposed fix: Bu çalışmada en büyük coin'lerin stokunun kesin miktarı değil, yalnızca alt ve üst sınırları bilinir. Bu nedenle testin sonucu bu sınırlar esas alınarak belirlendi ve protokole önceden olası bir sonuç olarak "sınırlara dayanarak karar verilemedi" yazıldı. Sınırlar arasında kalan bir sonuç hakkında zorla hüküm verilmez; sonuç, "karar verilemedi" olarak bildirilir.
- **F14** (major, segment 29): “Yargı kararları” normally means court rulings in Turkish. The English says that the thresholds are chosen in advance using judgment and that a different choice can be reasonable.  
  Proposed fix: Eşikler evrensel sabitler değildir; önceden yapılan bir değerlendirmeyle belirlenir ve bir okurun farklı bir eşiği tercih etmesi de makul olabilir.
- **F15** (major, segment 40): “Her yayımla birlikte ... listelenir” can be read as saying the note is listed again each time something is published. The English places this note in the register alongside the other publications.  
  Proposed fix: Bu not da diğer tüm yayınlar gibi <a href="/research/#methods-notes">araştırma kaydında</a> listelenir.

## Could not verify

- The excerpt does not formally define the modeled quantity behind “fitted ratio” in segment 19 or “size ratios” in segment 24. The proposed wording identifies them as turnover-rate ratios based on the surrounding example.
