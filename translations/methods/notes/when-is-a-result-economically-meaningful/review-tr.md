# Translation review: /tr/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1823ea3120f7530ac363d512bce60e91ab77b39a06e84c1bf066418106a05318`; 8440 tokens in, 3450 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish the economic threshold from statistical significance, state the numerical range unambiguously, and make clear that the threshold itself is chosen in advance.

## Findings

- **F1** (major, segment 13): After a sentence whose subject is an effect below the threshold, “Veriden değil, sorudan seçilir” leaves it unclear what is chosen. The English says the threshold itself is chosen from the research question, not from the data.  
  Proposed fix: <b>Ekonomik olarak anlamlı en küçük etki.</b> Etki bu büyüklüğün altında kaldığında, sonuç istatistiksel açıdan ne kadar güçlü olursa olsun, okurun davranışı nasıl tanımlaması gerektiğini değiştirmez. Bu eşik, verilerden değil, araştırma sorusundan hareketle belirlenir.
- **F2** (critical, segment 14): “Anlamlı etkiyi” can be read as a statistically significant effect. The rule limits what can be inferred from a failure to detect an effect when the test cannot detect an effect of economically meaningful size.  
  Proposed fix: Bir test ekonomik olarak anlamlı büyüklükteki bir etkiyi saptayamıyorsa, bir etki bulunamaması, böyle bir etkinin olmadığına kanıt olarak yorumlanamaz.
- **F3** (major, segment 17): “Anlamlı etkiyi” can make the factor of 2 sound like a statistical significance criterion rather than the study’s threshold for economic importance.  
  Proposed fix: Dönem testi, ekonomik olarak anlamlı en küçük etkiyi hem farklı büyüklükteki coin'lerin devir hızları arasındaki fark hem de bu farkın dönemler arasındaki değişimi için <b>2 kat</b> olarak belirledi.
- **F4** (critical, segment 24): “Yaklaşık 8 ile 100'ün üzerinde değişmesi” does not clearly express a range from about 8 to above 100. “Beklenen etkiyi göstermemesi” also introduces a specific expected effect where the English refers to the test failing to find an effect that clears the threshold.  
  Proposed fix: Protokol, keşifte görülen etkilerin (coin büyüklüğü grupları arasındaki devir hızı oranlarının yaklaşık 8'den 100'ün üzerine kadar uzandığı göz önüne alındığında) 2 katlık eşiği çok aştığını, dolayısıyla test bu eşiği karşılayan bir etki saptamasaydı bunun bilgi verici olacağını belirtir.
- **F5** (critical, segment 29): “Önceden yapılan değerlendirmelerle belirlenir” explicitly places the evaluations in advance, but not the threshold decision itself. The English says the thresholds are judgment calls made in advance.  
  Proposed fix: Eşikler evrensel sabitler değildir; değerlendirmeye dayalı olarak önceden belirlenir ve bir okurun farklı bir eşiği tercih etmesi de makul olabilir.

## Could not verify

- In segment 24, the English shorthand “size ratios” does not name the quantity being compared. Segments 17–19 support the reading that these are turnover ratios across coin-size groups, but the underlying protocol was not provided.
