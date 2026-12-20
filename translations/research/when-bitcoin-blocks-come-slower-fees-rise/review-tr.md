# Translation review: /tr/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `c7e99f8bdfab142f9a7214638966a7adc50f6e96b8996ff058207e6ee1b1ad22`; 31567 tokens in, 8929 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to preserve the comparisons in the search description, the scope of the study’s limitations, and the denominators of the reported effects.

## Findings

- **F1** (critical, segment 2): “Seyrek geldiğinde … sık geldiğinde” drops the comparisons in “more slowly” and “faster,” making the finding sound as though it applies to fixed categories of block frequency.  
  Proposed fix: 2016–2024 arasında Bitcoin blokları daha seyrek geldiğinde ücret oranları yükseldi, daha sık geldiğinde düştü; en büyük değişim, ücret oranı en düşük işlemlerde görüldü.
- **F2** (major, segment 2): In the standalone description, “düşük ücretlilerde” can refer to low-paid people rather than transactions. “Doluluk, havuz yoğunlaşması: belirsiz” also leaves readers to guess what was full, what kind of pools are meant, and whether their levels or their effects were unresolved.  
  Proposed fix: Use “ücret oranı en düşük işlemlerde” for the first phrase and “Blok doluluğunun ve madenciliğin az sayıda havuzda toplanmasının bu tepkiyi güçlendirip güçlendirmediği belirsiz kaldı.” for the final sentence.
- **F3** (critical, segment 14): “Geri tutmuş olma ihtimalini” narrows the limitation to whether pools withheld space in the past. The English does not restrict the possibility to completed past behavior.  
  Proposed fix: ve tek tek havuzların blok alanının bir kısmını geri tutuyor olabileceğini de dışlamaz.
- **F4** (major, segment 52): “Piyasanın düşük ücretli kesimi” drops the explicit reference to the fee market. As a standalone chart title, it can be read as referring to a low-wage segment of the labor market.  
  Proposed fix: İşlem ücreti piyasasında en çok en düşük ücret oranları yükseldi
- **F5** (major, segment 68): “Yoğunlaşma arttığında” describes an increase over time, whereas the prediction and estimates compare conditions with higher and lower concentration. “Bir fark varsa, daha zayıf yöndeydi” also obscures that it was the estimates that pointed toward a weaker response.  
  Proposed fix: Replace the prediction clause with “dolayısıyla yoğunlaşmanın daha yüksek olduğu durumlarda etkinin daha güçlü olması beklenir.” Replace the sentence reporting the estimates with “Her iki ölçümde de tahminler kısıtlama öngörüsünün tersine işaret etti: bir fark varsa, yoğunlaşmanın daha yüksek olduğu durumlarda tepkinin daha zayıf olabileceğine işaret ediyorlardı.”
- **F6** (critical, segment 70): “Olağan tepkinin payı olarak” can read as the usual response’s share, rather than identifying the usual response as the denominator for the change plotted.  
  Proposed fix: Ücret tepkisindeki değişimin olağan tepkiye oranı ve her tahminin aralığı
- **F7** (critical, segment 71): “Olağan ücret tepkisinin payı olarak %95 aralıklı nokta grafiği” does not clearly say that the plotted changes are divided by the usual fee response.  
  Proposed fix: Bitcoin blok arzı ve ücret oranları: ücret tepkisindeki değişimi olağan ücret tepkisine oranlayarak gösteren, %95’lik aralıkları olan nokta grafiği. -%25 ile +%25 arası gölgelidir. Noktalar daha dolu blokları ve yoğunlaşmanın alt ve üst sınırlarını gösterir; hiçbir aralık ilgili soruyu yanıtlamaya yetmez.
- **F8** (critical, segment 77): “Olağan ücret tepkisinin payı olarak %95 aralıklı nokta grafiği” does not clearly say that the plotted changes are divided by the usual fee response.  
  Proposed fix: Bitcoin blok arzı ve ücret oranları: ücret tepkisindeki değişimi olağan ücret tepkisine oranlayarak gösteren, %95’lik aralıkları olan nokta grafiği. -%25 ile +%25 arası gölgelidir. Noktalar daha dolu blokları ve yoğunlaşmanın alt ve üst sınırlarını gösterir; hiçbir aralık ilgili soruyu yanıtlamaya yetmez.
- **F9** (major, segment 115): “Madencilikte yoğunlaşma arttığında” recasts the tested condition as an increase over time. The English refers to conditions in which mining is concentrated.  
  Proposed fix: Madenciliğin yoğunlaştığı koşullarda blok alanını kısıtlamanın ücretleri daha duyarlı hâle getireceği öngörüsünü sınadık, ancak test bu soruyu yanıtlamaya yetmedi.
- **F10** (critical, segment 121): “Kendi çalıştırıcısı ve bu dönemler görülmeden önce belirlenmiş kurallarıyla” applies the advance-setting requirement only to the rules. The runner is also to be set in advance, as segment 139 makes explicit.  
  Proposed fix: 2027 dönemlerine yönelik test, bu dönemler incelenmeden önce belirlenen kendi çalıştırma betiği ve kurallarıyla birlikte yeni ve tarihli bir sürüm olarak yayımlanacak; bu sürüm de korunacak.
- **F11** (critical, segment 134): In both the H2 and H3 summaries, “|eğim|in payı olarak” obscures that the absolute slope is the denominator of the reported percentage.  
  Proposed fix: In both places, replace “|eğim|in payı olarak” with “|eğim|e oranla” (that is, “eğimin mutlak değerine oranla”).
- **F12** (critical, segment 143): “H2 ve H3, medyan eğimin paylarıdır” describes the estimates as shares belonging to the median slope instead of stating that the median slope is the reference used to express them.  
  Proposed fix: H2 ve H3 tahminleri medyan eğime oranlanarak ifade edilir.
- **F13** (major, segment 149): “Fiyat getirisi kontrol edildi” can mean that the price return was verified. The English says that the estimate adjusted for the price return.  
  Proposed fix: 2016–2024 arasında, fiyat getirisi hesaba katıldığında, ardışık zorluk dönemleri arasında günlük blok sayısındaki her logaritmik puanlık değişime karşılık medyan blok ücret oranı -2,89 logaritmik puan değişti (-3,62 ile -1,82).
- **F14** (critical, segment 151): “Medyan eğimin payı olarak” does not clearly identify the median slope as the denominator of the reported slope difference.  
  Proposed fix: Daha dolu dönemlerin eğimi ile daha az dolu dönemlerin eğimi arasındaki farkın medyan eğime oranı: -%49 (-%144 ile +%14).
- **F15** (critical, segment 152): “Eğimin payı olarak” leaves the denominator of the reported percentages unclear. The change in slope is expressed relative to the slope.  
  Proposed fix: Yoğunlaşmanın çeyrekler arası aralığı boyunca eğimdeki değişim, eğime oranla:
- **F16** (critical, segment 163): “|medyan eğim|in payı olarak” obscures the denominator used to apply the H2 decision rule: the absolute value of the median slope.  
  Proposed fix: H2: eğim(daha dolu) − eğim(daha az dolu) farkının medyan eğimin mutlak değerine oranı;
- **F17** (critical, segment 166): “|eğim|in payı olarak” does not clearly identify the absolute slope as the denominator for the H3 estimates.  
  Proposed fix: HHI'da çeyrekler arası aralık kadar bir artışa karşılık gelen eğim değişiminin, her yoğunlaşma sınırı için, eğimin mutlak değerine oranı
- **F18** (critical, segment 184): “Arz–ücret tepkisinin yoğunlaşmayla güçlendiğini sınıyoruz” presents the strengthening as a factive clause rather than an open prediction. “Testin sonucu çözülmedi” also obscures that the completed test did not settle the question.  
  Proposed fix: Mekanizmalarının bir öngörüsünü, yani yoğunlaşma daha yüksek olduğunda arz–ücret tepkisinin daha güçlü olup olmadığını sınıyoruz. Test bu soruyu yanıtlamaya yetmedi.

## Could not verify

Nothing listed.
