# Translation review: /tr/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1fcb9638f5c8f0940102a615f65a8ca66b19eb32b7483dde9d8bd485e14cf5a7`; 7922 tokens in, 7373 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes the strength of a claim about what has been demonstrated and makes several descriptions of the evidence, review process, and disclosures less precise than the English.

## Findings

- **F1** (major, segment 4): “Ampirik Bitcoin ekonomisi yapar” treats a field of research as something the project does in the literal sense of “doing economics”; “ekonomi yapmak” can also mean economizing in Turkish.  
  Proposed fix: The Economic Node, ampirik Bitcoin ekonomisi alanında çalışır: Bitcoin'i gözlemlenebilir tarihi, yapısı ve davranışı üzerinden parasal ve ekonomik bir sistem olarak inceler.
- **F2** (major, segment 7): “Ekonomi için daha genel olarak” can mean implications for the economy, whereas the English refers to what the evidence might suggest for economics as a discipline.  
  Proposed fix: bunun daha geniş anlamda iktisat bilimi açısından neye işaret edebileceğini
- **F3** (major, segment 9): “Yabancılarla” can be read as “with foreigners.” The distinction in the English is that the people do not know one another, not that they have different nationalities.  
  Proposed fix: Para, birbirini tanımayan insanların eşgüdüm sağlamasının en eski yollarından biridir
- **F4** (major, segment 9): “Parayı kimse yönetmeden koordine etmesine” makes money itself the object being coordinated and obscures the point that no one is in charge of the coordination.  
  Proposed fix: Bitcoin, 2009'dan beri dünyanın dört bir yanındaki insanların, kimse başta olmadan, parasal faaliyetlerini koordine etmesine olanak veriyor
- **F5** (major, segment 10): “Örnekleme değil eksiksiz bir kayıt üzerinde” can be read as contrasting the record with the act of sampling rather than with a sample. “Beyana dayalı değil gözlemlenmiş olarak” also obscures that the comparison is with people's reports of their own behavior.  
  Proposed fix: Bu sayede Bitcoin, ekonomik davranışın bu hassasiyetle ölçülebildiği az sayıdaki ortamdan biridir: ölçüm, bir örneklem yerine eksiksiz bir kayda ve kişilerin kendi beyanları yerine gözleme dayanır.
- **F6** (major, segment 10): “Parayı nasıl ... düzenlediğini” can imply that people regulate money. The English refers to how they organize their own money.  
  Proposed fix: Hiçbir merkezî otorite kuralları belirlemediğinde insanların nasıl tasarruf ettiğini, nasıl harcama yaptığını ve paralarını nasıl yönettiğini, ayrıca bunun paranın kendisi hakkında ne söylediğini görmek için nadir bir fırsattır.
- **F7** (major, segment 12): “Tam bir Bitcoin düğümünü” can read as “a complete Bitcoin node” rather than the specific node type consistently called “tam düğüm” elsewhere on the page.  
  Proposed fix: bir Bitcoin tam düğümünü
- **F8** (critical, segment 18): “Kanıtlanmış olanı” means what has been proven, which is stronger than what has been demonstrated.  
  Proposed fix: Üç şeyi birbirinden ayrı tutuyoruz: tasarlananı, inşa edileni ve gösterilmiş olanı.
- **F9** (critical, segment 24): “İncelemeleri ise ikinci, ayrı bir geliştiricinin yapay zekâ sistemleri yürütür” implies that the second developer's systems conduct all the reviews. The English says there are reviews by those systems without assigning every review to them.  
  Proposed fix: Araştırma çalışmasının çoğunu (analiz, kod, taslak hazırlama, yeniden üretim ve incelemeler) yapay zekâ sistemleri yürütür. Ayrı bir ikinci geliştiricinin yapay zekâ sistemleri de inceleme yapar.
- **F10** (major, segment 24): “Kendisine sunulan tasarım kararlarını” can suggest that completed decisions are presented to the director. The English says the director makes the decisions on design matters put to them.  
  Proposed fix: Kurucu ve Araştırma Direktörü, kendisine iletilen tasarım konularında da karar verir.
- **F11** (major, segment 25): “Bizi nasıl kontrol edersiniz” can be read as asking how readers can control the project rather than how they can check its work.  
  Proposed fix: Çalışmalarımızı nasıl kontrol edebilirsiniz?
- **F12** (major, segment 27): “Zaman damgası aldığı yerlerde” reads as a reference to places and obscures the condition: the proof establishes when the protocol was timestamped in cases where it was also timestamped on Bitcoin.  
  Proposed fix: Protokole ayrıca Bitcoin üzerinde zaman damgası vurulmuşsa, kanıt bunun ne zaman yapıldığını gösterir;
- **F13** (major, segment 28): “Düzeltmeler açıkta” can mean that corrections are left exposed or unattended, not that they are made public.  
  Proposed fix: <b>Düzeltmeler herkese açık.</b>
- **F14** (critical, segment 29): “Sıfır sonuçlar” and “sıfır” can be read as numerically zero results. The English refers to the statistical result category “null,” for which the glossary specifies “sıfır sonuç (null).”  
  Proposed fix: <b>Sıfır sonuçlar (null) yayımlanır.</b> <a href="/research/">Araştırma kaydı</a>, sıfır sonuç (null), daha dar ve sonuçsuz kategorilerindekiler de dahil olmak üzere her sonucu listeler.
- **F15** (major, segment 31): In “Bir çalışmanın DOI'si, depolandıktan sonra,” the DOI appears to be what is deposited. The study's deposit is what triggers display of the DOI.  
  Proposed fix: Çalışma Zenodo'da arşivlendikten sonra DOI'si kendi sayfasında görünür.
- **F16** (critical, segment 34): “Bitcoin ve Bitcoin ile ilgili şirketlerde yatırımlar tutmaktadır” blurs two separate disclosures: the founder holds bitcoin itself and also has investments in Bitcoin-related companies.  
  Proposed fix: Kurucu bitcoin sahibidir; ayrıca Bitcoin ile ilgili şirketlerde yatırımları vardır.
- **F17** (major, segment 34): “Bir iş birliğinden önce” can limit client disclosure to collaborations. The English applies it before a client engagement, whether or not the work is collaborative.  
  Proposed fix: Bir çalışmayla ilgili çıkar, o çalışmanın sayfasında okurlara, bir iş üstlenilmeden önce de müşterilere açıklanır.
- **F18** (critical, segment 35): “Yöntemleri, bulguları veya yayını asla onlar belirlemez” says funders and clients do not make those determinations. The English also rules out their exercising control without formally making the decision.  
  Proposed fix: Finansörler ve müşteriler soru önerebilir veya bir incelemeyi finanse edebilir; ancak yöntemler, bulgular veya yayım üzerinde hiçbir zaman kontrol sahibi olmazlar.
- **F19** (major, segment 35): “Bağımsızlık ilkemize” describes the linked document as an independence principle rather than the project's independence policy.  
  Proposed fix: <a href="/independence/">Bağımsızlık politikamıza</a> bakın.
- **F20** (major, segment 36): “Bazı profesyonel işler” omits that engagements are selected, “ısmarlama araştırma” can suggest research tailored to a desired result, and “bilgilendirme toplantıları” limits briefings to meetings.  
  Proposed fix: The Economic Node ayrıca seçtiği profesyonel işleri de üstlenir. Bunlar arasında talep üzerine yürütülen araştırmalar, bilgilendirmeler, bağımsız değerlendirmeler, stratejik ve ekonomik danışmanlık, danışmanlık hizmetleri ve araştırma danışmanlığı yer alır.
- **F21** (major, segment 36): “Ölçümlerinin tek seferlik bir çıktısı” could be any one-time output, not a data extract. The sentence also does not clearly say that the maintained feed, like the extract, consists of the project's own measures.  
  Proposed fix: Ayrıca bir kurumun kendi kullanımı için kendi ölçüm verilerinden tek seferlik bir veri kesiti ya da bakımı sürdürülen ve belgelenen bir veri akışı hazırlayabilir.

## Could not verify

- Segment 27: The English does not unambiguously identify what “one” refers to in “Our methods explain how to verify one.” The linked methods page was not provided.
- Segment 33: “An early-stage investor in Bitcoin and technology companies” can mean an investor in Bitcoin itself and in technology companies, or an investor in both Bitcoin companies and technology companies. The Turkish favors the latter reading; the supplied text does not settle which is intended.
