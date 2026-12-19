# Translation review: /tr/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `69348e6a2e5331a4aeb22992ca860a80fff98bab613809e17cb6e60e4420d3a0`; 28964 tokens in, 11438 out; about $0.09.

## Verdict

Only after the fixes below. The translation drops Bitcoin from the titles and description and can mislead readers about which periods were compared, how fee responses were measured, and how the concentration test was decided.

## Findings

- **F1** (major, segment 1): “Bloklar” omits “bitcoin,” so the standalone title no longer identifies the network studied.  
  Proposed fix: Bitcoin blokları daha seyrek geldiğinde ücretler daha yüksekti
- **F2** (major, segment 2): “2016–2024'te bloklar” omits “Bitcoin,” leaving the network unidentified in the standalone description.  
  Proposed fix: 2016 ile 2024 arasında Bitcoin'de bloklar daha seyrek geldiğinde ücret oranları yükseldi, daha sık geldiğinde düştü; en büyük değişim piyasanın düşük ücretli kesiminde görüldü. Blok doluluğu ve havuz yoğunlaşması: iki soru da açık kaldı.
- **F3** (major, segment 4): “Bloklar” drops “bitcoin” from the article headline.  
  Proposed fix: Bitcoin blokları daha seyrek geldiğinde ücretler daha yüksekti
- **F4** (major, segment 19): In “madenciler çoğunlukla kullandıkları alanın birimi başına,” “kullandıkları” can refer to the miners. The denominator is the space used by each transaction.  
  Proposed fix: Her blokta sınırlı miktarda yer vardır. Madenciler çoğunlukla, kapladıkları alanın birimi başına en yüksek ücreti ödeyen işlemleri seçer. Bir işlemin kapladığı alanın birimi başına ödediği ücrete <b>ücret oranı</b> denir (blok alanı birimi başına sats cinsinden ölçülür; bir sat, bir bitcoinin yüz milyonda biridir).
- **F5** (major, segment 30): “241 çiftin hepsini kullandık” adds an explicit claim of exhaustiveness and can suggest no consecutive pairs were excluded. The English reports the number of pairs compared.  
  Proposed fix: İki haftalık her dönemi bir öncekiyle karşılaştırdık; 2016 ile 2024 arasında bu türden 241 çifti karşılaştırmaya aldık.
- **F6** (critical, segment 34): “ardışık 241 zorluk dönemi çifti” makes the 241 pairs sound consecutive. The two difficulty periods within each pair are consecutive.  
  Proposed fix: Bitcoin blok arzı ve ücret oranları: 2016–2024 arasında birbirini izleyen zorluk dönemlerinden oluşan 241 çiftin saçılım grafiği. Bloklar daha sık geldiğinde medyan ücret oranı düştü, daha seyrek geldiğinde yükseldi.
- **F7** (critical, segment 40): “ardışık 241 zorluk dönemi çifti” attaches consecutiveness to the pairs rather than to the two difficulty periods in each pair.  
  Proposed fix: Bitcoin blok arzı ve ücret oranları: 2016–2024 arasında birbirini izleyen zorluk dönemlerinden oluşan 241 çiftin saçılım grafiği. Bloklar daha sık geldiğinde medyan ücret oranı düştü, daha seyrek geldiğinde yükseldi.
- **F8** (critical, segment 68): “daha az sayıda havuzda toplandığında” replaces higher concentration with fewer pools. Concentration can rise without a reduction in the number of pools. “daha zayıf yöndeydi” also blurs the distinction between a weaker response and a reversal in the direction of the response.  
  Proposed fix: Madenciler ücretleri yükseltmek için blok alanının bir kısmını geri tutsaydı, birkaç büyük madencilik havuzu blokların çoğunu bulduğunda bunu yapmak daha kolay olurdu; dolayısıyla havuz yoğunlaşması daha yüksek olduğunda etkinin daha güçlü olması beklenir. […] Her iki ölçümde de tahminler kısıtlama öngörüsünün tersine işaret etti: havuz yoğunlaşması daha yüksek olduğunda tepki güçlenmekten çok zayıflama eğilimindeydi.
- **F9** (critical, segment 71): “olağan ücret tepkisinin payı olarak %95 aralıklı nokta grafiği” does not clearly attach the relative scale to the estimates and their intervals. The 95% describes the intervals; the usual fee response is the denominator for the plotted values.  
  Proposed fix: Bitcoin blok arzı ve ücret oranları: daha dolu bloklar ile yoğunlaşmanın alt ve üst sınırları için tahminleri ve %95 aralıklarını olağan ücret tepkisine oranla gösteren nokta grafiği. -%25 ile +%25 arası gölgelidir. Hiçbir aralık ilgili soruyu sonuca bağlamıyor.
- **F10** (critical, segment 77): “olağan ücret tepkisinin payı olarak %95 aralıklı nokta grafiği” does not clearly distinguish the plotted scale from the 95% interval level.  
  Proposed fix: Bitcoin blok arzı ve ücret oranları: daha dolu bloklar ile yoğunlaşmanın alt ve üst sınırları için tahminleri ve %95 aralıklarını olağan ücret tepkisine oranla gösteren nokta grafiği. -%25 ile +%25 arası gölgelidir. Hiçbir aralık ilgili soruyu sonuca bağlamıyor.
- **F11** (critical, segment 100): “olası yanıtlara işaret ediyordu” adds a hedge: the English says the exploration pointed to answers, not merely to possible answers. “İşaret ediyordu” already preserves the preliminary strength of the evidence.  
  Proposed fix: İlk keşif incelemelerimiz doluluk ve yoğunlaşma konusunda yanıtlara işaret ediyordu; son test ise iki konuda da bir yanıt ortaya koymadı.
- **F12** (major, segment 101): “iki haftalık dönemlerin her biri için … ölçer” implies a separate relationship estimate for each period. The English describes estimating the relationship across all the periods.  
  Proposed fix: Bu çalışma, 2016'dan 2024'e kadarki iki haftalık dönemlerin tamamını kullanarak ücret piyasasının üç noktasında arz–ücret ilişkisini ölçer
- **F13** (critical, segment 114): “Madencilik az sayıda havuzda toplandığında” changes the tested condition from higher concentration to a small number of pools. The two are not equivalent.  
  Proposed fix: Havuz yoğunlaşması daha yüksek olduğunda kısıtlamanın ücretleri daha duyarlı hâle getireceği öngörüsünü sınadık; test bu soruyu sonuca bağlamadı ve burada hiçbir ölçüm kimsenin niyetini ölçmez.
- **F14** (major, segment 149): “kapsamını sınırladığında” renders “qualifies” only as narrowing the scope. Later evidence can also qualify a finding by adding a condition or caveat to how it is interpreted.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bulguyu yeniden ortaya koyduğunda, bulgunun kapsamına veya yorumuna bir koşul ya da çekince getirdiğinde veya bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F15** (critical, segment 150): “günlük blok sayısının her logaritmik puanı başına” does not clearly identify a change between periods as the denominator, and “fiyat getirisi kontrol edildi” can mean the price return was checked rather than accounted for in the estimate.  
  Proposed fix: 2016–2024 arasında, fiyat getirisi hesaba katıldığında, ardışık zorluk dönemleri arasında günlük blok sayısındaki her bir logaritmik puanlık artış başına medyan blok ücret oranı -2,89 logaritmik puan değişti (-3,62 ile -1,82).
- **F16** (critical, segment 167): In “her iki sınır da ters yönde ya da önemli bir etkileşim içermiyorsa,” the negated predicate “içermiyorsa” can be read as governing both alternatives. The first alternative is an effect in the opposite direction, not the absence of such an effect.  
  Proposed fix: Her sınır için birbirini dışlayan beş sınıf vardır. Genel sonuç yalnızca iki sınır da kısıtlama yönünde kayda değer bir etkileşim gösteriyorsa "tutarlı"dır. "Desteklenmez" kararı ancak her iki sınır için de sonuç ters yön veya kayda değer etkileşim yok ise verilir. Aksi hâlde soru açık kalır.
- **F17** (critical, segment 172): “eğim paydasını sabit sayar” can mean the denominator of the slope is held fixed. The slope itself is the denominator in the concentration ratios.  
  Proposed fix: Yoğunlaşma aralıkları hesaplanırken payda olarak kullanılan eğim sabit kabul edilir.
- **F18** (major, segment 186): “iki haftalık dönemlerin her biri için … ölçer” again implies a separate estimate for each period rather than an estimate based on all the periods.  
  Proposed fix: Bu çalışma, 2016'dan 2024'e kadarki iki haftalık dönemlerin tamamını kullanarak ücret piyasasının üç noktasında arz–ücret ilişkisini ölçer
- **F19** (major, segment 243): “hangi dönem ve örnek için” can be read as referring to an example rather than the statistical sample covered by each chart.  
  Proposed fix: hangi dönemi ve hangi örneklemi kapsadığını

## Could not verify

- The chart images were not supplied. In particular, I could not verify whether the axes described in segment 44 are labelled as levels in the image; segment 38 explicitly describes changes.
- The English wording in segment 167 does not unambiguously say whether one opposite-direction result and one no-material-interaction result together qualify as “not supported.” The proposed wording does not resolve that case.
