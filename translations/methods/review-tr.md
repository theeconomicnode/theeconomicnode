# Translation review: /tr/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `883b0fa0584c118134a96e2c6c2246eb177f790980efc260dfe36a7fb1a1a4f5`; 18622 tokens in, 10951 out; about $0.07.

## Verdict

Only after the fixes below. The translation changes several statements about what the evidence can establish and what the project discloses. The standalone description also omits the publication of criticisms.

## Findings

- **F1** (major, segment 2): “yapay zekâ onu çürütmeye çalışıyor” names AI in general rather than AI reviewers, and “onu” leaves the object of the review unclear in the standalone description.  
  Proposed fix: yapay zekâ incelemecileri her testin zayıf noktalarını ortaya çıkarmaya çalışıyor
- **F2** (major, segment 2): “veri, kod ve düzeltmeleri” omits criticisms from the list of what is published.  
  Proposed fix: verileri, kodu, eleştirileri ve düzeltmeleri yayımlıyoruz.
- **F3** (critical, segment 5): “yanıldığımızı göstereceğini” weakens “would prove us wrong.” This sentence specifies what result would count as disproof.  
  Proposed fix: Bir çalışmayı yürütmeden önce neyi ölçeceğimizi ve hangi sonuç çıkarsa yanıldığımızın kanıtlanmış olacağını yazıyoruz.
- **F4** (major, segment 5): The detached parenthesis “(bir ‘zaman damgası’)” does not make clear that the timestamp is the recording of proof of the plan, not the public record itself.  
  Proposed fix: Her çalışma, analiz yürütülmeden önce planın bir kanıtının ayrıca Bitcoin'in herkese açık kaydına işlenip işlenmediğini, yani plana “zaman damgası” vurulup vurulmadığını belirtir.
- **F5** (major, segment 6): “ayrı gözden geçirenler” is a calque that obscures who conducts the separate review. “Her çalışmayı çürütmeye çalışır” makes the task sound like disproving the entire study rather than trying to find where it fails.  
  Proposed fix: Çalışmayı hazırlayanlardan ayrı incelemeciler, yani insanlar değil yapay zekâ modelleri, her çalışmanın zayıf noktalarını ortaya çıkarmaya çalışır.
- **F6** (major, segment 11): “onu geçersiz kılmaya çalışıyoruz” says the team tries to invalidate the question. “Try to argue it away” means first making the case against pursuing it.  
  Proposed fix: <b>Araştırmaya değer bir soru seçiyoruz</b> ve önce bu soruyu araştırmamak için öne sürülebilecek gerekçeleri arıyoruz.
- **F7** (major, segment 13): “sonucu makul diğer seçimlerle karşılaştırıyoruz” reads as comparing a result with choices, not checking it against the results obtained under those choices.  
  Proposed fix: <b>Yazıldığı gibi çalıştırıyoruz,</b> sonra sonucu diğer makul seçimlerle elde edilen sonuçlarla karşılaştırıyoruz.
- **F8** (major, segment 14): “Sınanmasını” drops the challenge from the heading. “Yapay zekâ gözden geçirenler onu çürütmeye çalışır” obscures the reviewer role and makes finding weaknesses sound like disproving the whole study.  
  Proposed fix: <b>Çalışmayı itirazlara açıyor ve yeniden üretilmesini sağlıyoruz.</b> Yapay zekâ incelemecileri çalışmanın zayıf noktalarını ortaya çıkarmaya çalışır; eleştirilerini ve yanıtlarımızı yayımlarız. Her grafik, yayımlanan verilerden yeniden oluşturulur.
- **F9** (major, segment 15): “hataları açıkça düzeltiriz” can mean the corrections are made clearly. “In the open” specifies that the corrections are public.  
  Proposed fix: hataları kamuya açık biçimde düzeltiriz.
- **F10** (major, segment 19): “orada bir şey yok” reads as a statement about an unspecified place. Here “nothing there” is a possible outcome of investigating the question.  
  Proposed fix: bir evet, bir “evet, ama”, bir hayır ya da “bir şey saptanmadı”.
- **F11** (critical, segment 22): “hangi kontrollerden geçtiğini” can mean which checks the study passed. The English says which checks it received, regardless of whether it passed them.  
  Proposed fix: Her çalışma sayfası, çalışmaya hangi kontrollerin uygulandığını ve çalışmanın güncel süreci hangi noktalarda karşılamadığını açıklar.
- **F12** (major, segment 23): “soruyu geçersiz kılmaya çalışırız” describes invalidating a question rather than looking for arguments against pursuing it, including that it may already have been answered.  
  Proposed fix: Herhangi bir işe başlamadan önce bu soruyu araştırmamak için öne sürülebilecek gerekçeleri ararız.
- **F13** (major, segment 25): “önceki çalışmaları yeniden ararız” can mean trying to find the same papers again. The English describes searching the earlier research anew in light of the initial hints.  
  Proposed fix: Planı kilitlemeden önce, bu ipuçlarını göz önünde bulundurarak önceki araştırmaları yeniden tararız.
- **F14** (major, segment 26): “Doğrulayıcı çalıştırmadan önce” can be read as “before running a validator,” rather than before carrying out the analysis intended to confirm the result.  
  Proposed fix: Doğrulama analizini yürütmeden önce testleri, tanımları ve geçti/kaldı kurallarını yazarız.
- **F15** (critical, segment 26): “anlayamadık” can mean the researchers did not understand the result. “Could not tell” means the test could not determine whether there was an effect.  
  Proposed fix: Test, önem taşıyacak bir etkiyi saptayamıyorsa, sıfır sonuç (null) “etki olup olmadığını belirleyemedik” diye bildirilir; hiçbir zaman “etki yok” diye bildirilmez.
- **F16** (critical, segment 26): “o tarihte” gives a point in time. “By that date” is an upper bound: the plan existed by then and could have existed earlier.  
  Proposed fix: Böylece herkes planın en geç o tarihte, sonuçlar ortaya çıkmadan önce, zaten var olduğunu doğrulayabilir.
- **F17** (critical, segment 26): “sonucun gerçek olduğunu” frames the limitation as whether the result is real or genuine. The English says the timestamp does not establish whether the conclusion is true.  
  Proposed fix: Bu, planın iyi olduğunu, verilerin doğru olduğunu ya da varılan sonucun doğru olduğunu göstermez.
- **F18** (critical, segment 26): “taze veri” can mean newly collected data. The evidentiary distinction is whether the data had already been explored, not how recently they were collected.  
  Proposed fix: Bu durumda sonuç, daha önce incelenmemiş verilerle yapılan bir doğrulama değil, daha önce gördüğümüz veriler üzerinde yapılan önceden belirlenmiş bir kontroldür.
- **F19** (major, segment 27): “Testler ... çalışır” can say that the tests function as written. The English says the researchers execute them exactly as specified.  
  Proposed fix: Testler tam olarak yazıldığı biçimde yürütülür.
- **F20** (major, segment 28): “Her bulguyu ... yeniden çalıştırırız” does not make clear that the analysis is what is rerun. “Verileri toplama biçimi” can mean how the data were collected, rather than how they were added up.  
  Proposed fix: Her bulguyu, seçebileceğimiz diğer makul seçeneklerle analizi tekrarlayarak sınarız: farklı bir zaman aralığı, örneklem, ölçüm, verilerin toplamını hesaplama biçimi ya da eksik verileri ele alma biçimi.
- **F21** (critical, segment 30): “yinelemeli doğrulama” means iterative verification, not replication. It misnames precisely what the disclosure says AI reviews do not provide.  
  Proposed fix: Bunlar yeniden üretim değildir; yeniden üretim, başka birinin verileri kullanarak aynı sonucu yeniden elde etmesi demektir.
- **F22** (major, segment 31): “Her eleştiri ... düzeltilir” says the criticism itself is corrected. The English means the problem raised by a criticism is fixed if the criticism is accepted on that basis.  
  Proposed fix: Her eleştiriye yanıt veririz: işaret edilen sorunu düzeltir, eleştiriyi gerekçesiyle reddeder ya da ilgili noktayı bir sınırlılık olarak ekleriz.
- **F23** (major, segment 33): “önceki çalışmayla” suggests a single earlier study, and “tam olarak karşılaştırır” does not clearly say that the full results are compared with the earlier research.  
  Proposed fix: Sonuçların tümünü önceki araştırmalarla karşılaştırır ve çalışmanın katkısına ilişkin ifademizi sonuçların ve kaynakların desteklediği noktalarla sınırlarız.
- **F24** (major, segment 35): “çözülmedi” is not the fixed Turkish result label for “unresolved,” so readers may not recognize the label being defined.  
  Proposed fix: “netleşmedi”
- **F25** (major, segment 35): “ya da araştırma sonucu” makes the research outcome itself sound like an item in the list of labels. The sentence is about labels, including the one indicating the research outcome.  
  Proposed fix: Her çalışma, kilitlenen planından gelen “desteklendi”, “netleşmedi” veya “dışlandı” gibi etiketleri ya da araştırma sonucunu belirten etiketi taşır.
- **F26** (major, segment 36): “bağımsız yinelemesi” can mean independently repeating the procedure, rather than independently reproducing the result. It also uses a different term from the same disclosure in segment 30.  
  Proposed fix: Yapay zekâ incelemesi hakem değerlendirmesi değildir; başka bir araştırmacının verileri kullanarak sonucu bağımsız biçimde yeniden üretmesi de değildir.
- **F27** (critical, segment 39): “Bir tutar mutlaka bir ödeme değildir” can be read as saying an amount is necessarily not a payment. The English says that a recorded amount need not be a payment.  
  Proposed fix: <b>Bir tutar her zaman bir ödeme anlamına gelmez.</b>
- **F28** (major, segment 39): “yoksa her şey dolar mı?” asks whether everything is dollars, not whether everything is priced in dollars.  
  Proposed fix: [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa her şeyin fiyatı dolar cinsinden mi?]
- **F29** (critical, segment 40): “Hareket eden bir coin mutlaka hareket eden bir kişi değildir” reads as a comparison between a coin and a person. “Kişilerin el değiştirmesi” then says people themselves change hands. The example concerns whether moving bitcoin implies a change of owner.  
  Proposed fix: <b>Bir bitcoin coin'inin (ayrı bir bitcoin parçasının) hareket etmesi, mutlaka başka bir kişinin devreye girdiği anlamına gelmez.</b> In the last sentence, replace “kişilerin el değiştirmesini değil, coin hareketini bildirir” with “sahipliğin başka bir kişiye geçip geçmediğini değil, coin'lerin hareketini bildirir.”
- **F30** (major, segment 40): “harcandığını (ayrı bir bitcoin parçasının hareket ettirildiğini)” combines the definition of a coin with the definition of spending. It does not clearly tell a newcomer that a recorded spend is a move and need not be a payment.  
  Proposed fix: coin'lerin ne sıklıkla harcandığını (yani Bitcoin ağında hareket ettirildiğini; bunun bir ödeme olması gerekmez) sayar.
- **F31** (major, segment 41): “Bitcoin blokları yavaşladığında” suggests the blocks themselves slowed down, rather than that blocks arrived less frequently. This also obscures one of the two variables referred to in the sentence.  
  Proposed fix: [Bitcoin blokları daha seyrek geldiğinde ücretler yükselir]
- **F32** (major, segment 43): “belirli bir andaki tutarlar” makes the time qualify the amounts. The English says the amounts were recorded at a particular time.  
  Proposed fix: Bitcoin'in herkese açık defteri <b>çıktıları</b> kaydeder: Bitcoin ağına belirli bir anda kaydedilen ve her biri bir koşulla (bir script ile) kilitlenen tutarlar.
- **F33** (critical, segment 43): “neyin olmasına yol açtığı” can say what the observed event causes to happen. The English defines a causal finding as identifying what causes the observed event.  
  Proposed fix: nedensel mi (olayın gerçekleşmesine neyin yol açtığı)
- **F34** (major, segment 48): “dış bir sonuç” does not clearly refer to a result based on external data, the category introduced immediately before this sentence.  
  Proposed fix: Etiketler her çalışmanın yöntem bölümünde yer alır ve makale hiçbir zaman bir vekil göstergeyi ya da dış verilerden elde edilen bir sonucu doğrudan gözlemlenmiş gibi sunmaz.
- **F35** (critical, segment 49): “bir soruyu açıkça ilerlettiğinde” obscures the condition that outside data must clearly help address the research question. “Lisansı izin verdiği yerde” can be read as a restriction on where the data are used, rather than whether the license permits the use.  
  Proposed fix: Dış verileri ancak Bitcoin ekonomisine ilişkin bir soruyu yanıtlamaya açıkça katkı sağladığında ve lisansı bu kullanıma izin verdiğinde kullanırız. Dış veriler hiçbir zaman Bitcoin'in yerini araştırma konusu olarak almaz.
- **F36** (major, segment 49): “Her çalışma kaynağını ve lisansını” can refer to the study's own source and license. The disclosure is about the source and license of the outside data.  
  Proposed fix: Her çalışma, dış verilerin kaynağını ve lisansını, bu verilere ne yapıldığını ve hangi iddiaların bu verilere dayandığını belirtir.
- **F37** (critical, segment 49): “özel kişileri ya da özel şirketleri ... belirtmeyiz” does not clearly promise not to identify them. “Özel şirketler” can also include publicly traded companies in the private sector, obscuring the contrast with the preceding sentence.  
  Proposed fix: Özel şahısların ya da halka açık olmayan şirketlerin kimliğini hiçbir zaman açıklamayız ve kimseyi kendisinin yayımlamadığı bir adresle ilişkilendirmeyiz.
- **F38** (major, segment 51): “neye katkı yaptığını” asks what the study contributes to. The English and the ensuing list specify what the study contributes.  
  Proposed fix: ne katkı sunduğunu belirtir
- **F39** (major, segment 53): “çalışma kâğıdı” is readily understood as a worksheet, not a research working paper. “Tam olarak okuruz” also does not clearly express that the closest sources are read in full.  
  Proposed fix: Akademik yayınları, çalışma makalelerini (working papers) ve sektör araştırmalarını tarar; konuyla en yakından ilgili kaynakları baştan sona okuruz.
- **F40** (major, segment 57): “ilgilendiği çalışmalar” can include work that merely interested the authors. The English limits the list to work the study actually engaged with.  
  Proposed fix: Bir çalışmanın kaynak listesi, çalışmada ele alınan kaynakları gösterir; alanın eksiksiz bir taraması değildir.
- **F41** (major, segment 59): “yeni bir literatür yorumu etkilediğinde” can be read as referring to a new interpretation of the literature. The English requires a new version when new research bears on the study's interpretation, even if a change in interpretation has not yet been stated.  
  Proposed fix: Bir bulgu, yayımlanmış bir sayı, bir grafik ya da yorum değiştiğinde veya yeni araştırmalar çalışmanın yorumu açısından önem taşıdığında çalışma <b>yeni bir sürüm</b> alır.
- **F42** (major, segment 59): “Son düzeltme” suggests the last error correction, but “Last revised” also covers recorded changes to wording, presentation or links that do not change the version number.  
  Proposed fix: Bunlar tarihleriyle kaydedilir ve çalışma sayfasında en son değişiklik “Son değişiklik” etiketiyle gösterilir.
- **F43** (major, segment 60): “düzeltme günlüğü” suggests a log of error corrections only. The study's revision log records every change, and the separate corrections page is named in the same sentence.  
  Proposed fix: çalışmanın değişiklik günlüğünde

## Could not verify

- Segment 40: “people changing hands” is ambiguous in isolation. The example of a transfer between one owner's wallets supports the reading that the study does not measure changes of ownership.
- The destination pages were not supplied, so I could not verify the exact Turkish heading quoted in segment 51, the live label corresponding to “Last revised,” or whether the descriptive link text in segments 8 and 66 is also the official title of the linked page.
