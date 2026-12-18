# Translation review: /tr/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d58220ef7f01b2394d8b3c775eab7d5acf68b90fc8c947be063d28e967b9c7b2`; 27927 tokens in, 10415 out; about $0.08.

## Verdict

Only after the fixes below. The translation changes some of the comparisons and methods described in the English, including what was measured across the two-week periods and what the mining-concentration test actually tested.

## Findings

- **F1** (critical, segment 2): “Bloklar seyrek geldiğinde … sık geldiğinde” turns the relative comparisons “more slowly” and “faster” into absolute descriptions. The description also omits “Bitcoin” and leaves “en çok düşük ücretli kesimde” without an explicit reference to the market.  
  Proposed fix: 2016 ile 2024 arasında Bitcoin blokları daha seyrek geldiğinde ücret oranları yükseldi, daha sık geldiğinde düştü. En büyük değişim, ücret piyasasının düşük ücretli kesiminde görüldü. Blok doluluğu ve havuz yoğunlaşmasına ilişkin sorular açık kaldı.
- **F2** (major, segment 19): In “madenciler çoğunlukla kullandıkları alanın birimi başına,” “kullandıkları” can be read as referring to the miners. The fee rate is calculated using the space each transaction occupies.  
  Proposed fix: Her blokta sınırlı miktarda yer vardır. Bir işlemin blokta kapladığı alanın birimi başına ödediği ücrete <b>ücret oranı</b> denir (blok alanı birimi başına sats cinsinden ölçülür; bir sat, bir bitcoinin yüz milyonda biridir). Madenciler çoğunlukla ücret oranı en yüksek işlemleri seçer.
- **F3** (major, segment 20): “Bloklar hızlanır … yavaşlar” can be read as a change in the speed at which individual blocks are processed, rather than a change in how often blocks arrive.  
  Proposed fix: Ancak zorluk ayarlamaları arasında blokların geliş sıklığı değişir: daha fazla hesaplama gücü devreye girdiğinde bloklar daha sık, madenciler makinelerini kapattığında ise daha seyrek gelir.
- **F4** (critical, segment 30): “Bu türden 241 çiftin hepsini kullandık” implies that the 241 pairs exhaust all such pairs in the date range. The English reports the number analyzed without making that additional claim; the source captions specify eligible pairs only.  
  Proposed fix: İki haftalık her dönemi bir öncekiyle karşılaştırdık. 2016 ile 2024 arasındaki bu türden 241 çift üzerinden, blokların geliş sıklığı değiştiğinde tipik ücret oranının nasıl değiştiğine baktık.
- **F5** (critical, segment 68): “Madencilik daha az sayıda havuzda toplandığında” replaces higher measured concentration with a smaller number of pools, both in the prediction and in the result. Concentration can rise even when the number of pools stays the same. “Geri tutuyorsa” also frames the opening as a present possibility rather than preserving the explicitly hypothetical construction.  
  Proposed fix: Madenciler ücretleri yükseltmek için blok alanının bir kısmını kullanıma açmamayı seçseydi, birkaç büyük madencilik havuzunun blokların çoğunu bulduğu koşullarda bunu yapmak daha kolay olurdu. Dolayısıyla madencilikte yoğunlaşma daha yüksek olduğunda etkinin daha güçlü olması beklenirdi. […] Her iki ölçümde de tahminler kısıtlama öngörüsünün tersi yöndeydi: madencilikte yoğunlaşma daha yüksek olduğunda tepki, bir fark varsa, daha zayıftı.
- **F6** (major, segment 95): “Blok alanının bir kısmını geri tutan madenciler ya da havuzlar da ücretleri yükseltebilir” makes the miners or pools the agents raising fees and hitting the cheapest transactions. In context, the English presents both as possible effects of withholding space.  
  Proposed fix: Madencilerin ya da havuzların blok alanının bir kısmını kullanıma açmaması da ücretleri yükseltebilir ve önce en ucuz işlemleri etkileyebilir.
- **F7** (critical, segment 100): “Olası yanıtlara işaret ediyordu” adds a hedge to “pointed to answers.” The English already marks the preliminary strength with “pointed to” and says separately that the final test did not establish either answer.  
  Proposed fix: İlk keşif incelemelerimiz doluluk ve yoğunlaşma konusundaki soruların yanıtlarına işaret ediyordu; son test bu yanıtların hiçbirini ortaya koymadı.
- **F8** (critical, segment 101): “İki haftalık dönemlerin her biri için … ölçer” says the relationship was estimated separately for each period. The English says it was estimated across those periods, separately at three points of the fee market.  
  Proposed fix: Bu çalışma, 2016 ile 2024 arasındaki tüm iki haftalık dönemleri kapsayacak biçimde, ücret piyasasının üç noktasında arz–ücret ilişkisini ölçer.
- **F9** (critical, segment 114): “Madencilik az sayıda havuzda toplandığında” makes the prediction about the number of pools rather than mining concentration.  
  Proposed fix: Madencilikte yoğunlaşma yüksek olduğunda kısıtlamanın ücretleri daha duyarlı hâle getireceği öngörüsünü sınadık, ancak test bu soruyu açık bıraktı. Buradaki hiçbir ölçüm kimsenin niyetini göstermez.
- **F10** (major, segment 137): “H2 ve H1b bu sonucu nitelendirir” and “onu nitelendirir” obscure how the decision rule limits the conclusion. The English says the fullness statement is dropped and the supported cheap-end result qualifies the retained relationship, not that H1b assigns the relationship a label.  
  Proposed fix: Önceden belirlenen yorumlama kuralına göre H3 belirsiz kaldığında sonuç ilişki ve dolulukla sınırlandırılır; H2 ve H1b bu sonucun kapsamını belirler. H2 desteklenmediği için doluluğa ilişkin cümle çıkarılır. Sonuç, blok arzı ile ücret oranları arasındaki ilişkidir; önceden belirlenmiş ve desteklenen H1b bulgusu, tepkinin piyasanın düşük ücretli kesiminde daha güçlü olduğunu belirtir. Doluluk bir bulgu olarak bildirilmez.
- **F11** (major, segment 142): “Tüm bulgular birlikte için” is ungrammatical and obscures the distinction between a separate 95% interval for each hypothesis and simultaneous coverage across the findings.  
  Proposed fix: <b>Çoklu karşılaştırma düzeltmesi yok:</b> her hipotez kendi %95 aralığıyla değerlendirilir; bu aralıklar, tüm bulgular için birlikte %95 kapsama garantisi vermez.
- **F12** (major, segment 145): “Bir bloğun ne kadar işlem alabildiğini” can be read specifically as the maximum number of transactions a block can hold. “How much a block holds” is not limited to a transaction count or a maximum capacity.  
  Proposed fix: “Bir bloğun ne kadar işlem alabildiğini” yerine “bir bloğun içerdiği işlem verisi miktarını” yazın.
- **F13** (major, segment 149): “Kapsamını sınırladığında” restricts “qualifies” to narrowing a finding's scope. Later evidence can also qualify how a finding should be interpreted without narrowing its scope.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bulguyu yinelediğinde, bulgunun hangi koşullarda veya hangi çekincelerle geçerli olduğunu ortaya koyduğunda ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F14** (major, segment 185): “Bu … kapasitedeki uzun vadeli bir kaymadır ve farklı bir ücret ölçüsüdür” makes the capacity shift itself read as a fee measure. The English makes two separate distinctions: the type of capacity change and the unit used to measure fees.  
  Proposed fix: Bu sonuç, bizim incelediğimiz kısa süreli blok geliş hızı dalgalanmalarına değil, kapasitedeki uzun vadeli bir değişime dayanır. Ayrıca ücretler farklı bir ölçüyle, KB başına ABD doları cinsinden ifade edilir.
- **F15** (major, segment 185): “Arz–ücret tepkisinin yoğunlaşmayla güçlendiğini sınıyoruz” presents the strengthening as a proposition stated in the indicative, making it easier to read as an established effect. It is the prediction under test, and the test did not settle it.  
  Proposed fix: Mekanizmalarının bir öngörüsünü sınadık: yoğunlaşma arttığında ücretlerin blok arzına verdiği tepki güçleniyor mu? Test bu soruyu açık bıraktı.
- **F16** (critical, segment 186): As in segment 101, “iki haftalık dönemlerin her biri için … ölçer” implies a separate estimate for each period rather than an estimate across the periods.  
  Proposed fix: Bu çalışma, 2016 ile 2024 arasındaki tüm iki haftalık dönemleri kapsayacak biçimde, ücret piyasasının üç noktasında arz–ücret ilişkisini ölçer.
- **F17** (major, segment 193): “Önceki araştırma kontrolleri” reads as earlier checks in this project, rather than checks of prior research carried out at two stages of this study.  
  Proposed fix: Önceki çalışmaların incelenmesi: başlangıçta A aşaması, protokol dondurulmadan önce kapasite kısıtlamasına ilişkin B aşaması

## Could not verify

- Segment 87 does not explicitly state the unit of the uncertainty endpoints “roughly −1 to +1.”
- Segment 90 does not explicitly identify the two variables referred to by “both.”
- Segment 167 does not make explicit whether one opposite-direction result and one result with no material interaction together qualify as “not supported.” The protocol text was not supplied.
- The rendered charts were not supplied, so the labels and descriptions could be checked against the English segments but not against the plots themselves.
