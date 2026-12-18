# Translation review: /tr/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `66e4de7f5603d22fa518107f790af796a9fc7b75ae73316d43f53074af7d8b2b`; 27789 tokens in, 11536 out; about $0.09.

## Verdict

Only after the fixes below. The translation omits mining pools from the description of an unresolved result and changes how several passages convey uncertainty. It also makes the two-week measurement period ambiguous in several places.

## Findings

- **F1** (critical, segment 2): “Doluluk, yoğunlaşma” drops “pool,” leaving readers unable to tell what concentration was measured. “En çok ucuz uçta” also leaves the market segment unclear in this standalone description.  
  Proposed fix: 2016 ile 2024 arasında bloklar daha seyrek geldiğinde Bitcoin ücret oranları yükseldi, daha sık geldiğinde düştü. En büyük değişim piyasanın düşük ücretli kesiminde görüldü. Blok doluluğu ve madencilik havuzu yoğunlaşmasıyla ilgili sorular yanıtsız kaldı.
- **F2** (major, segment 5): “Madenciler ... çekildikçe” suggests that miners withdraw from mining. “Switch off” includes shutting down equipment without leaving mining.  
  Proposed fix: Ağ günde 144 blok hedefler, ancak madenciler ağa katıldığında ya da makinelerini kapattığında blokların geliş hızı hedeften sapar; bu yüzden her gün gelen blok alanı (işlemler için kullanılabilecek yer) artar ve azalır.
- **F3** (major, segment 19): “Kullandıkları alan için en yüksek ücreti” can be read as the highest total fee and leaves it unclear whose space use is measured. The selection criterion is the fee per unit of space used by the transaction.  
  Proposed fix: Her blokta sınırlı miktarda yer vardır ve madenciler çoğunlukla kullandığı blok alanının birimi başına en yüksek ücreti ödeyen işlemleri seçer. Birim başına ödenen bu ücrete <b>ücret oranı</b> denir (blok alanı birimi başına sats cinsinden ölçülür; bir sat, bir bitcoinin yüz milyonda biridir).
- **F4** (critical, segment 22): “Her iki haftalık zorluk döneminde” can be read as “in both weekly difficulty periods.” The chart reports a daily rate for each two-week period.  
  Proposed fix: İki haftalık her zorluk dönemindeki günlük blok sayısı, 2016–2024
- **F5** (critical, segment 23): “Her iki haftalık zorluk döneminde” can mean “in both weekly difficulty periods,” making both the number and the duration of the periods ambiguous.  
  Proposed fix: 2016 ile 2024 arasında iki haftalık her zorluk dönemindeki günlük blok sayısını 144 blokluk günlük hedefle karşılaştıran çizgi grafiği; günlük blok sayısı dönemlere göre yaklaşık 104 ile 175 arasında değişir.
- **F6** (critical, segment 25): “Her iki haftalık zorluk döneminde” can mean “in both weekly difficulty periods,” making both the number and the duration of the periods ambiguous.  
  Proposed fix: 2016 ile 2024 arasında iki haftalık her zorluk dönemindeki günlük blok sayısını 144 blokluk günlük hedefle karşılaştıran çizgi grafiği; günlük blok sayısı dönemlere göre yaklaşık 104 ile 175 arasında değişir.
- **F7** (critical, segment 30): “Her iki haftalık dönemi” can mean “both weekly periods,” and “bu türden 241 çift var” gives a count of pairs that exist rather than explicitly identifying the 241 pairs used in the comparison.  
  Proposed fix: İki haftalık her dönemi bir önceki dönemle karşılaştırdık. 2016 ile 2024 arasındaki bu türden 241 çiftte, blokların geliş hızı değiştiğinde tipik ücret oranının nasıl değiştiğine baktık.
- **F8** (major, segment 33): “Bir iki haftalık dönemden” can be read as referring to one or two weekly periods. The comparison is between successive two-week periods.  
  Proposed fix: Ardışık iki haftalık dönemler arasındaki değişim, 241 çift, 2016–2024
- **F9** (critical, segment 46): “Noktalar sol üstten sağ alta doğru dizilir” says that the dots line up, whereas “lean” describes an overall tendency in the scatter.  
  Proposed fix: Noktalar genel olarak sol üstten sağ alta doğru bir eğilim gösterir: blokların daha seyrek gelmesi daha yüksek ücretlerle birlikte görüldü.
- **F10** (critical, segment 67): “Daha güçlü olması gerekir” reads as a necessary consequence, rather than the prediction the study tested and did not establish.  
  Proposed fix: Ücretler yalnızca alan kıtlaştığı için yükseliyorsa, bloklar zaten doluyken etkinin daha güçlü olması beklenir.
- **F11** (critical, segment 68): “Madencilik daha yoğun olduğunda” can mean more intensive mining rather than greater concentration among pools. “Olsa olsa, daha zayıftı” can be read as ruling out a stronger response, while “if anything” only describes the direction suggested by the estimates.  
  Proposed fix: Madenciler ücretleri yükseltmek için blok alanının bir kısmını kullanıma açmıyorsa, birkaç büyük madencilik havuzu blokların çoğunu bulduğunda bunu yapmak daha kolay olur; dolayısıyla madencilik az sayıda havuzda daha fazla toplandığında etkinin daha güçlü olması beklenir. […] Her iki ölçümde de tahminler, kısıtlama öngörüsünün tersine, madencilik az sayıda havuzda daha fazla toplandığında tepkinin daha zayıf olabileceğine işaret etti.
- **F12** (major, segment 83): “Üst sınır ölçümü ... sıfırın sağında” and “alt sınır ölçümü sıfırı keser” do not distinguish the plotted intervals from the estimates. “Soru açıktır” can also mean that the question is clear, rather than that it remains unanswered.  
  Proposed fix: Doluluk tahmininin aralığı sıfırı keser; bu nedenle soru yanıtsız kalır. Yoğunlaşma için kuralımız iki ölçümün de aynı sonuca varmasını gerektiriyordu: üst sınır senaryosundaki tahminin aralığı bütünüyle sıfırın sağındadır (daha zayıf tepki; kısıtlama öngörüsünün tersi), ancak alt sınır senaryosundaki tahminin aralığı sıfırı keser. Dolayısıyla bu soru da yanıtsız kalır.
- **F13** (critical, segment 85): “Mutlaka yansımazdı” can mean that the behavior definitely would not appear in the totals. The English says only that it might not appear.  
  Proposed fix: Tek bir havuz bunu yapsaydı, bu durum söz konusu toplamlara yansımayabilirdi.
- **F14** (major, segment 89): In “bir işlemin blok içinde ölçülen, birim alan başına teklif ettiği tutar,” the placement of “ölçülen” obscures what is measured and omits that measurement is done within each block.  
  Proposed fix: Ücret oranı, bir işlemin birim alan başına teklif ettiği tutardır ve her bloğun kendi içinde ölçülür; herhangi bir kişinin toplamda ne ödediğini ya da neden ödediğini göstermez.
- **F15** (major, segment 100): “İlk keşfimiz” suggests an initial discovery. The English refers to preliminary exploration that pointed toward possible answers.  
  Proposed fix: İlk keşif incelemelerimiz doluluk ve yoğunlaşma konusunda olası yanıtlara işaret ediyordu; nihai test bunların hiçbirini ortaya koymadı.
- **F16** (critical, segment 101): “Her iki haftalık dönem için” can mean “for both weekly periods.” “Yoğunlaşması yüksek olduğunda” also drops the comparative in “concentration is higher,” turning the prediction into one about an unspecified high-concentration category.  
  Proposed fix: Bu çalışma, 2016 ile 2024 arasındaki iki haftalık dönemlerin her biri için arz–ücret ilişkisini ücret piyasasının üç noktasında ölçer. Ayrıca kapasite kısıtlamasının sınanabilir bir öngörüsünü iki atama senaryosu altında test eder: madencilik havuzu yoğunlaşması daha yüksek olduğunda tepkinin daha güçlü olması. Test bu soruyu yanıtsız bıraktı.
- **F17** (major, segment 112): “Şans eseri bulunur” suggests that blocks are found incidentally or by good luck, rather than that block discovery is a random process whose rate depends on computing power.  
  Proposed fix: Blokların bulunması rastlantısaldır; bulunma hızı, madencilikte kullanılan hesaplama gücüne bağlıdır.
- **F18** (critical, segment 114): “Madencilik daha yoğun olduğunda” can mean when mining activity is more intensive. The prediction concerns mining being concentrated among pools, not the intensity of mining.  
  Proposed fix: Madencilik az sayıda havuzda toplandığında kısıtlamanın ücretleri blok arzındaki değişimlere daha duyarlı hâle getireceği öngörüsünü sınadık. Test bu soruyu yanıtsız bıraktı ve burada kimsenin niyeti ölçülmedi.
- **F19** (critical, segment 118): “Her iki haftalık dönem için” can mean “for both weekly periods.” “Hiçbir adresin, işlemin ya da kişinin kimliği belirlenmez” can also be read as saying that addresses and transactions are not linked to identities, rather than that no individual address or transaction is identified in the publication.  
  Proposed fix: Hayır. İki haftalık dönemlerin her biri için toplamları yayımlıyoruz. Hiçbir adresi, işlemi veya kişiyi tek tek belirtmiyor, madencilik havuzlarının da adlarını vermiyoruz.
- **F20** (critical, segment 137): “Önceden belirlenmiş ucuz uç sonucu” can imply that the result itself was fixed in advance. “Onu nitelendirir” also fails to explain how the supported H1b finding qualifies the conclusion.  
  Proposed fix: Önceden belirlenen yorum kuralına göre H3 yanıtsız kalırsa sonuç, blok arzı ile ücret oranları arasındaki ilişki ve dolulukla sınırlandırılır; H2 ve H1b ise bu sonucun nasıl ifade edileceğini belirler. H2 desteklenmediği için doluluk cümlesi çıkarılır. Sonuç, blok arzı ile ücret oranları arasındaki ilişkidir; önceden belirlenen H1b sınamasında desteklenen bulgu ise tepkinin piyasanın düşük ücretli kesiminde daha güçlü olduğudur. Doluluk bir bulgu olarak bildirilmez.
- **F21** (major, segment 140): “Ayrılmış veri değil” describes data rather than explaining that the test did not use held-out data. “İncelenmiş veriler” also omits “previously” from the glossary's fixed description of this kind of check.  
  Proposed fix: Use <b>Kör test değil, veriler ayrı tutulmadı:</b> for the heading and “Bunlar, daha önce incelenmiş veriler üzerinde yapılan önceden belirlenmiş kontrollerdir; ayrılmış verilerle doğrulama değildir.” for the classification sentence.
- **F22** (major, segment 141): “Önemlilik eşikleri” can be read as statistical significance thresholds. “İktisadi okumayı neyin değiştireceğinden çıkar” does not clearly distinguish thresholds for economic relevance from statistical decision criteria.  
  Proposed fix: <b>Keşiften sonra belirlenen eşikler:</b> iktisadi açıdan kayda değer sayılma eşikleri (H1 için −0,5; H2 ve H3 için eğimin %25'i), 1–3. oturumların sonuçları görüldükten sonra belirlendi. Eşikler, iktisadi yorumu değiştirecek büyüklükler esas alınarak seçildi; ancak keşif sonuçlarına bakılmadan belirlenmiş değildi.
- **F23** (critical, segment 145): “Doluluğun kendisi talebe bağlı olarak değişir” makes demand a cause of changes in fullness. “Fullness itself tracks demand” states that the two move together without establishing causation.  
  Proposed fix: Blok doluluğu da taleple birlikte değişir.
- **F24** (critical, segment 161): “Çürütülür” presents the hypothesis as refuted. The English decision label says the result contradicts the hypothesis.  
  Proposed fix: H1b: p10'daki eğim eksi p90'daki eğim. Üst sınır &lt; 0 ise sonuç hipotezi destekler; alt sınır &gt; 0 ise sonuç hipotezle çelişir.
- **F25** (critical, segment 172): “Mutlak” can be read as absolute value, which is incompatible with the negative endpoint. Here “absolute” means that the difference is reported in slope units rather than as a share of the slope.  
  Proposed fix: doluluk farkı -2,82 ile 0,01 (eğim biriminde, oran olarak değil)
- **F26** (major, segment 185): “Tıkanıklık, fiyat ve SegWit benimsenmesine karşı tahmin eder” obscures the role of those variables and can read as opposition to SegWit adoption. The cited study estimates daily fee rates in relation to those variables.  
  Proposed fix: <a href="https://www.bankofcanada.ca/2022/01/staff-working-paper-2022-2/">Brown, Chiu ve Koeppl (Bank of Canada, 2022)</a>, 2016–2021 döneminde günlük ücret oranlarının tıkanıklık, fiyat ve SegWit'in benimsenme düzeyiyle ilişkisini tahmin eder ve etkin blok boyutundaki her %1'lik artış için ücretlerin yaklaşık %7,7 daha düşük olduğunu bulur.
- **F27** (critical, segment 186): “Her iki haftalık dönem için” can mean “for both weekly periods.” “Yoğunlaşması yüksek olduğunda” drops the comparative in “concentration is higher.”  
  Proposed fix: Bu çalışma, 2016 ile 2024 arasındaki iki haftalık dönemlerin her biri için arz–ücret ilişkisini ücret piyasasının üç noktasında ölçer. Ayrıca kapasite kısıtlamasının sınanabilir bir öngörüsünü iki atama senaryosu altında test eder: madencilik havuzu yoğunlaşması daha yüksek olduğunda tepkinin daha güçlü olması. Test bu soruyu yanıtsız bıraktı.

## Could not verify

- The rendered charts and linked materials were not supplied, so the chart labels could be checked against the English text but not against the plotted axes or data.
- In segment 167, the English does not make clear whether a combination of one opposite-direction result and one no-material-interaction result qualifies as “not supported.” The underlying protocol was not supplied.
