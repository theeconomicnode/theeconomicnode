# Translation review: /tr/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d5ef084a688a9997c6f7503834a2158d5f41979281ed9853e52eb108a69b5827`; 40380 tokens in, 13792 out; about $0.11.

## Verdict

Only after the fixes below. The main publication blockers are ambiguities in the dollar-roundness test, one sensitivity check that no longer clearly refers to growth in the number of outputs, and missing percentage-point units. Several passages also need to distinguish an observed property of recorded amounts from an act of rounding.

## Findings

- **F1** (major, segment 2): In “dolar mı, bitcoin mi cinsinden,” the placement of “cinsinden” makes the first alternative read differently from the second. The question is which currency the amounts look round in.  
  Proposed fix: Küçük bitcoin tutarları artık dolar cinsinden mi, bitcoin cinsinden mi yuvarlak görünüyor?
- **F2** (major, segment 13): “Yuvarlamadaki farkı” can be read as a difference in how someone rounded the amounts. The data show a difference in how often recorded amounts are round in the two currencies, not how that difference arose.  
  Proposed fix: Veriler, tutarların iki para biriminde ne sıklıkta yuvarlak göründüğü arasındaki farkı gösterir, nedenini değil: tasarrufları, ödemeleri ve hesaplar arası aktarımları birbirinden ayıramaz.
- **F3** (major, segment 39): The standalone heading “Dolar yuvarlaması en çok sakin günlerde görünür” can be read as referring to a dollar-rounding operation rather than to the observed roundness of output amounts.  
  Proposed fix: Dolar cinsinden yuvarlak tutarlar en çok sakin günlerde görülür
- **F4** (major, segment 61): “Her iki payı da değiştirebilir” reads as saying that change can shift both shares together. The English says it could shift either share.  
  Proposed fix: Para üstü çıktıları bitcoin sayımına girebilir, yuvarlak bir dolar tutarının yakınına ya da arka plan bandına düşebilir; dolayısıyla iki paydan herhangi birini değiştirebilir.
- **F5** (major, segment 63): “Hizmet gelenekleri” suggests traditions rather than service practices, and “borsa çekimleri ve ödemeleri” does not clearly distinguish payouts made by exchanges from payments in general.  
  Proposed fix: Hizmet sağlayıcıların uygulamaları, fiyatlamada hiçbir değişiklik olmadan iki paydan herhangi birini etkileyebilir: borsalardan yapılan çekimler ve borsaların yaptığı ödemeler, cüzdan varsayılanları, ücret kesintisi ve coin seçimi.
- **F6** (major, segment 73): “Bitcoin yuvarlaması taşımadığı” does not clearly state the assumption: none of the excess outputs has an amount that is round in bitcoin. It can instead be read as an assumption about whether a rounding operation occurred.  
  Proposed fix: Çıktı sayısının 2022 düzeyini aşan kısmındaki hiçbir tutarın bitcoin cinsinden yuvarlak olmadığı varsayılsa bile düşüş görülür: 2015–19'da %21,5'e karşılık 2022–26'da %8,7.
- **F7** (major, segment 76): “Bitcoin'in bir hesap birimi olmasına karşı yönde işaret ediyordu” loses the direction of change in “becoming a unit of account” and can sound like an objection to bitcoin serving as a unit of account.  
  Proposed fix: Bu bulgu, bitcoin'in bir hesap birimi hâline gelmekte olduğu görüşünün aleyhine bir işaretti.
- **F8** (critical, segment 88): “1, 2, 2,5 ya da 5 × 10ⁿ dolar” leaves the power of ten attached to 5 alone, although the dollar grid uses all four coefficients at each power. “Bir çıktı ... sayı çıkarıldıktan sonra ... sayılır” also makes the chance subtraction sound like a rule applied to an individual output rather than to the aggregate count.  
  Proposed fix: O günkü kapanış fiyatıyla (1; 2; 2,5 veya 5) × 10ⁿ dolar biçimindeki bir tutara en fazla %1 uzaklıkta olan çıktılar dolar cinsinden yuvarlak sayılır. Net sayı için bu bantlara rastlantıyla düşmesi beklenen çıktı sayısı toplamdan çıkarılır.
- **F9** (critical, segment 111): In the technical definition, “1, 2, 2,5 veya 5 × 10ⁿ USD” leaves it unclear that the power of ten applies to all four coefficients, not only to 5.  
  Proposed fix: Dolar cinsinden yuvarlak, günlük kapanış fiyatıyla (1; 2; 2,5 veya 5) × 10ⁿ USD biçimindeki bir tutarın ±%1'lik bandında olmak demektir; %3–5 uzaklıktaki bantlardan hesaplanan ve rastlantıyla beklenen pay çıkarılır.
- **F10** (major, segment 122): “Kapsamını sınırladığında” limits status changes to evidence that narrows a finding's scope. “Qualifies” also covers evidence that warrants a condition or caveat without necessarily narrowing the population or scope.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bir bulguyu yeniden ürettiğinde, bulguya bir koşul veya çekince getirdiğinde ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F11** (critical, segment 124): “1.000 sats'a kadar inildiğinde” can mean lowering the minimum eligible output amount. The 5.6% comes from counting exact multiples of 1,000 sats in the same set of outputs.  
  Proposed fix: 1.000 sats'ın tam katları da sayıldığında, aynı çıktıların %5,6'sı bitcoin cinsinden yuvarlaktı; yani bitcoin cinsinden yuvarlak tutarların payı bu daha ince düzeyde hâlâ önde.
- **F12** (major, segment 131): “Büyük çıktıların bitcoin yuvarlaması” can be read as a process applied to large outputs. The interpretation concerns the fact that their amounts are round in bitcoin.  
  Proposed fix: Büyük çıktıların bitcoin cinsinden yuvarlak olması saklama, borsa ve hazine hareketleriyle tutarlıdır; fiyatlamaya kanıt oluşturmaz. Veriler bu hareketleri birbirinden ayıramaz.
- **F13** (critical, segment 142): “1, 2, 2,5 ya da 5 × 10ⁿ dolar düzeylerinin her birinin” suggests that the first three dollar levels are fixed and only 5 is scaled by powers of ten. That changes the set of amounts that qualify.  
  Proposed fix: 0,50 $ ve üzerindeki çıktılar için, (1; 2; 2,5 veya 5) × 10ⁿ dolar biçimindeki bir tutarın çevresindeki, logaritmik ölçekte simetrik ±%1'lik bant içinde olmak.
- **F14** (critical, segment 149): “Yuvarlak bir rakamın %1'i içinde” can mean within the first one percent of the amount itself. The criterion is a distance of at most 1% from a round dollar amount.  
  Proposed fix: Dolar testi görelidir: yuvarlak bir dolar tutarından en fazla %1 sapmaya izin verir ve her tutar büyüklüğünde aynı derecede katıdır.
- **F15** (major, segment 151): “Sats cinsinden cüzdanlar” attaches the denomination to the wallets themselves without making clear that sats are the unit the wallets use for amounts.  
  Proposed fix: Tutarları sats cinsinden ifade eden cüzdanlar çoğu zaman 5.000 ya da 21.000 sats gibi tutarlar kullanır; bunlar yalnızca 1.000 sats düzeyinde sayılır.
- **F16** (major, segment 152): “Tekdüze şans düzeltmesi” can be read as a uniform correction, although the deductions differ. It is the chance model that is uniform. The deductions are from the shares, not relative percentage reductions.  
  Proposed fix: Protokolde sats için kullanılan, tekdüze rastlantı varsayımına dayalı düzeltme (10.000 sats düzeyindeki paydan 0,01 yüzde puan, 1.000 sats düzeyindeki paydan 0,1 yüzde puan çıkarmak) hiçbir sonucu tersine çevirmez, ancak 2026'da 1.000 sats düzeyindeki bitcoin payının dolar payına üstünlüğünü 0,03 yüzde puana indirir.
- **F17** (critical, segment 155): “0,1 puan” drops the percentage-point unit. Also, “1,933 kat geniştir” can be read as an increase over the near-band width rather than as the ratio of the two widths.  
  Proposed fix: Ölçebildiğimiz bir örnek: logaritmik ölçekte şans bantlarının genişliği, yakın bandın genişliğinin tam 2 katı değil, 1,933 katıdır. Tam oranı kullanmak her yılın dolar payını yaklaşık 0,1 yüzde puan düşürür (2025: %3,94'ten %3,82'ye) ve hiçbir testi ya da sıralamayı değiştirmez.
- **F18** (major, segment 156): “Sakin gün aralıkları” can mean stretches of calm days. The English refers to statistical intervals calculated by resampling days, and it is those intervals that exclude the listed sources of error.  
  Proposed fix: Sakin gün analizindeki istatistiksel aralıklar, günler yeniden örneklenerek hesaplanır. Bu aralıklar fiyat kaynağı, zamanlama ya da belirtim hatasını kapsamaz.
- **F19** (major, segment 164): “Doğrulama protokolü ve değişikliği ... zaman damgası vuruldu” leaves the documents grammatically unattached to the timestamping action. Both documents received timestamps on Bitcoin before the second scan's outputs were opened.  
  Proposed fix: Doğrulama protokolüne ve protokol değişikliğine, ikinci taramanın çıktıları açılmadan önce, Bitcoin üzerinde sırasıyla 979.441 (9 Aralık 2026, 15:59 UTC) ve 979.463 (19:38 UTC) numaralı bloklarda zaman damgası vuruldu.
- **F20** (major, segment 178): “Toplu biçimli ve basit işlemlerin karşılaştırması” makes the transactions the units being compared. T4 compares small outputs in the two transaction shapes.  
  Proposed fix: Toplu biçimli işlemlerdeki ve basit işlemlerdeki küçük çıktıların karşılaştırması (sonuç bildirilir; geçti/kaldı değerlendirmesi yapılmaz)
- **F21** (critical, segment 194): “Bitcoin yaklaşık 28 puan önde” does not state that the lead is a difference in shares measured in percentage points.  
  Proposed fix: 2014'te bitcoin yaklaşık 28 yüzde puan önde olduğundan bu yıl kesişme yılını etkileyemez
- **F22** (critical, segment 199): “Puan” does not identify the unit of the interval endpoints. They are percentage points because the interval is for the difference between two shares.  
  Proposed fix: %95 aralık, dolar payı eksi bitcoin payı (yüzde puan)
- **F23** (major, segment 242): “Tam sakin ve çok sakin tabloları” makes “tam” appear to modify how calm the days are. The English says that the complete tables for both day categories are released.  
  Proposed fix: Sakin ve çok sakin günlere ilişkin tabloların tamamı, dört fiyat aralığı bandı da dahil olmak üzere, çalışmayla birlikte yayımlanır.
- **F24** (major, segment 243): “Sakin gün yılı bootstrap durumunu kullanır” does not identify the year being dated as the crossover year. “Kesişmenin düşebileceği” also obscures which years could qualify as that year.  
  Proposed fix: Tüm günler birlikte alındığında kesişme yılı nokta tahminlerine göre, yalnızca sakin günler alındığında ise bootstrap sonucundaki üstünlük durumuna göre belirlenir. Sakin günlerde nokta tahminlerine dayalı kural da 2025'i verir. […] Bu durum, 2014 ve sonrasında kesişme yılı olabilecek hiçbir yılı etkilemez.
- **F25** (major, segment 256): “Sayıca bu sınırı aşan her çıktı, bitcoin yuvarlaması taşımıyormuş gibi” obscures the construction of the sensitivity check: the cap applies to the aggregate number of outputs, and every excess output is treated as not round in bitcoin.  
  Proposed fix: 2022–26'da basit işlemlerdeki küçük çıktıların sayısı 2022 düzeyiyle sınırlandırılır (yılda 60,0 milyon; 2026 için 343 güne göre orantılanır). Sayı bu sınırı aştığında, sınırın üzerindeki çıktıların hiçbirinin tutarı bitcoin cinsinden yuvarlak sayılmaz.
- **F26** (critical, segment 259): “Küçük çıktılardaki tüm büyüme” can refer to growth in the size of the outputs. The assumption concerns every additional output above the 2022 count, not an increase in the amount of any output.  
  Proposed fix: Token satırı, küçük çıktı sayısında 2022 düzeyinin üzerindeki artışı oluşturan çıktıların hiçbirinin bitcoin cinsinden yuvarlak olmadığını varsayar.
- **F27** (major, segment 267): “2025 ve şimdiye kadar 2026'da” muddles the time qualifier. The result covers 2025 and only the portion of 2026 observed in the study.  
  Proposed fix: Basit işlemlerdeki küçük çıktılar arasında, dolar cinsinden yuvarlak tutarların net payı, 2025'te ve 2026'nın incelenen bölümünde, hem tüm günler birlikte alındığında hem de yalnızca sakin günler alındığında 10.000 sats payının üzerindedir, ancak 1.000 sats payının üzerinde değildir.
- **F28** (major, segment 276): “Doğrulama protokolü ve değişikliği ... zaman damgası vuruldu” is ungrammatical and does not clearly identify the two documents as what was timestamped.  
  Proposed fix: Doğrulama protokolüne ve protokol değişikliğine Bitcoin üzerinde zaman damgası vurulması
- **F29** (major, segment 338): “Yuvarlak-dolar stablecoin makalesi” can sound like a paper about a type of stablecoin, rather than about round-dollar amounts. “Eksiksiz bir derleme iddia etme” also obscures the disclosure rule against claiming complete coverage of the literature.  
  Proposed fix: Replace “yuvarlak-dolar stablecoin makalesi” with “stablecoin tutarlarının dolar cinsinden yuvarlaklığına ilişkin makale” and “asla eksiksiz bir derleme iddia etme” with “literatürün eksiksiz tarandığını asla ileri sürme”.
- **F30** (major, segment 346): “Taşıdığı nitelendirmeler” suggests descriptions or characterizations. The revision log says the qualifications limiting the original claim were retained in the summary and the article.  
  Proposed fix: Önceki cümlenin içerdiği koşullar ve sınırlamalar “30 saniyede” bölümünde ve makalede korunuyor.

## Could not verify

- The supplied text does not establish which navigation captions are formal titles of other pages, or whether “outputs” and “reviews” are literal directory names rather than descriptive labels.
- In segment 128, a literal reading of “first lead in 2025” conflicts with the stated 2020–22 calm-day lead. The surrounding dating rule supports the Turkish reading of 2025 as the start of the lasting lead.
- The exact role or task labels behind the compressed English “challenger and edit” in segment 290 are not given.
