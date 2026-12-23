# Translation review: /tr/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `775d0db220bf9ee27eb212a0e39e3e8b8dc009b0b922877f498f6ea50a9812f8`; 40191 tokens in, 9456 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to make the main comparison readable on its own, state the timing of the timestamp unambiguously, and distinguish amounts that already meet a roundness criterion from amounts that have been rounded.

## Findings

- **F1** (critical, segment 8): “Ölçütlere uyanlardan daha sık” compares a frequency with a group of amounts. The standalone finding needs to compare the two shares explicitly.  
  Proposed fix: <b>Bitcoin ağında kaydedilen küçük tutarlar arasında, dolar cinsinden yuvarlak olanların payı artık bitcoin cinsinden yuvarlaklık için kullanılan başlıca ölçütlere uyanların payından daha yüksek; bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmesidir.</b>
- **F2** (major, segment 11): “Bir veya iki çıktı oluşturan işlemlerde” introduces unexplained technical vocabulary into a standalone summary where the English explains the transaction class through the number of amounts it pays out.  
  Proposed fix: Replace “basit işlemlerde (bir veya iki çıktı oluşturan işlemlerde)” with “basit işlemlerde (bir veya iki tutarın çıktığı işlemlerde)”.
- **F3** (major, segment 18): The standalone alt text says that outputs themselves fall or stay between percentages (“tam katı olanlar … düşüyor”; “yuvarlak olanlar … kalıyor”), without naming the shares or identifying which outputs are measured.  
  Proposed fix: Çizgi grafik, logaritmik ölçek. Basit işlemlerdeki küçük çıktılar arasında, tutarı 1.000 sats'ın tam katı olanların payı 2014'te %37'den 2026'da %2,5'e düştü. Tutarı 10.000 sats'ın tam katı olanların payı %31'den %0,9'a düştü. Dolar cinsinden yuvarlak olanların payı belirgin bir eğilim göstermeden %1,7 ile %5,1 arasında kaldı. Bu pay 2021–22'de 10.000 sats çizgisini geçti, 2023–24'te geride kaldı, 2025 ve 2026'da yeniden öne geçti.
- **F4** (major, segment 25): “Küçük tutarlı çıktılarda eğilim dolar yönünde” can read as a shift toward the dollar over time. The chart title is about which unit the recorded amounts were more often round in, not a trend or a choice of currency.  
  Proposed fix: Büyük çıktıların tutarları daha sık bitcoin cinsinden yuvarlaktı; küçük çıktılarda dolar cinsinden yuvarlaklık öne çıktı
- **F5** (major, segment 35): “Dolar tespiti” names detection of dollars rather than detection of amounts that are round in dollars.  
  Proposed fix: <b>Dolar cinsinden yuvarlak tutarların tespiti.</b>
- **F6** (major, segment 62): “Zincir üstü bitcoin yuvarlamasını azaltırdı” can mean that less rounding would be performed on-chain. The hypothesis is that fewer recorded amounts would meet the bitcoin roundness criterion.  
  Proposed fix: Sats cinsinden hesap yapan kişiler, ücretler yükseldikçe küçük ödemelerini oraya taşımış olabilir; bu da zincir üstünde bitcoin cinsinden yuvarlak tutarların payını düşürürdü.
- **F7** (major, segment 73): “Bitcoin yuvarlaması taşımadığı” obscures the sensitivity assumption: none of the outputs in excess of the 2022 count is treated as having a round bitcoin amount.  
  Proposed fix: Çıktı sayısında 2022 düzeyini aşan kısmın hiçbirinde tutarın bitcoin cinsinden yuvarlak olmadığı varsayılsa bile düşüş görülür: 2015–19'da %21,5'e karşılık 2022–26'da %8,7.
- **F8** (major, segment 80): “Bitcoin yuvarlama testi” can mean a test of an operation that rounds bitcoin amounts. The proposed test would instead classify existing amounts using a criterion that scales with the amount.  
  Proposed fix: Bitcoin cinsinden yuvarlaklığı tutarla birlikte ölçeklenen bir ölçütle sınamak aynı sonucu verir mi?
- **F9** (critical, segment 89): “1, 2, 2,5 ya da 5, çarpı 10ⁿ dolar” leaves the scope of the multiplier unclear. All four coefficients are multiplied by 10ⁿ.  
  Proposed fix: Replace “(1, 2, 2,5 ya da 5, çarpı 10ⁿ dolar)” with “((1, 2, 2,5 ya da 5) × 10ⁿ dolar)”.
- **F10** (major, segment 93): “Tutarları ve tarihleri sayıyor” reads as counting amounts and calendar dates as separate things. The disclosure is about aggregating eligible outputs by their amounts and dates.  
  Proposed fix: Hayır. Uygun çıktıları tutar ve tarihlerine göre sayıyor, yalnızca toplu sayımları yayımlıyoruz. Hiçbir adres, kişi ya da şirket belirlenmez.
- **F11** (major, segment 95): “10.000 sats ızgarasının altına düşebilir” does not plainly convey the mechanical exclusion: some small outputs are worth less than the smallest eligible multiple.  
  Proposed fix: Replace “Küçük çıktılar 10.000 sats ızgarasının altına düşebilir, büyükler asla düşmez” with “Küçük çıktıların tutarı 10.000 sats'ın altında kalabilir; büyük çıktıların tutarı ise hiçbir zaman bu eşiğin altında kalmaz”.
- **F12** (critical, segment 113): In “çıktıları açılmadan önce donduruldu, bu tahminlere zaman damgası vuruldu,” the timing condition is explicit only for freezing. The English explicitly places both freezing and timestamping before the second scan's outputs were opened.  
  Proposed fix: İkinci taramanın çıktıları açılmadan önce tahminler donduruldu ve tahminlere zaman damgası vuruldu. Tahminler tek bir çalıştırmada sınandı.
- **F13** (major, segment 119): “Net yuvarlak-dolar payı” obscures what is netted. It is the share of outputs with round dollar amounts after subtracting the share expected by chance, not a share of net dollar amounts.  
  Proposed fix: Replace “net yuvarlak-dolar payı” with “dolar cinsinden yuvarlak tutarlı çıktıların rastlantı etkisi çıkarılmış payı”.
- **F14** (major, segment 131): “10.000 sats yuvarlamasına karşı … 1.000 sats yuvarlamasına karşı” can be read as comparing amounts after rounding them to those increments. The classification compares the dollar share with shares of exact multiples.  
  Proposed fix: Dolar cinsinden yuvarlak olanların payı, tutarı 10.000 sats'ın tam katı olanların payını aşar; 1.000 sats'ın tam katı olanların payını ise aşmaz.
- **F15** (major, segment 133): “Büyük çıktıların bitcoin yuvarlaması” can imply that someone rounded these outputs. The interpretation concerns the roundness of the recorded amounts, not an identified action.  
  Proposed fix: Büyük çıktıların tutarlarının bitcoin cinsinden yuvarlak olması saklama, borsa ve hazine hareketleriyle tutarlıdır; fiyatlamanın kanıtı değildir. Veriler bu hareketleri birbirinden ayıramaz.
- **F16** (major, segment 154): “Tekdüze şans düzeltmesi” does not clearly say what is assumed to be uniform. It is the chance model, not the correction, which differs between the two increments.  
  Proposed fix: Replace “Protokolün sats için tekdüze şans düzeltmesi” with “Protokolün sats için eş olasılık varsayımına dayanan rastlantı düzeltmesi”.
- **F17** (major, segment 258): “Bitcoin yuvarlaması taşımıyormuş gibi” obscures the rule used in the exploratory calculation. The excess outputs are treated as having amounts that do not qualify as round, not as outputs on which rounding was not performed.  
  Proposed fix: Replace “sayıca bu sınırı aşan her çıktı, bitcoin yuvarlaması taşımıyormuş gibi ele alınır” with “bu sayı sınırını aşan çıktıların hiçbirinin tutarı bitcoin cinsinden yuvarlak kabul edilmez”.
- **F18** (major, segment 261): “Küçük çıktılardaki tüm büyüme” can be read as growth in the size of individual outputs. The assumption concerns the increase in the number of outputs and whether those additional outputs have round amounts.  
  Proposed fix: Token satırı, 2022'den bu yana küçük çıktı sayısındaki artışın tamamının, tutarı bitcoin cinsinden yuvarlak olmayan çıktılardan kaynaklandığını varsayar.
- **F19** (major, segment 263): “Sabit değerli CoinJoin çıktıları” can suggest outputs whose value stays constant. “Fixed-denomination” refers to preset output amounts, not value stability.  
  Proposed fix: Replace “Sabit değerli CoinJoin çıktıları” with “Tutarları sabit kupürlere göre belirlenen CoinJoin çıktıları”.

## Could not verify

- The segments do not establish whether “reviews” in segment 275 and “outputs” in segment 300 are literal directory names or generic labels. If they are literal names, they should remain in English.
