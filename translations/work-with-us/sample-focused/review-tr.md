# Translation review: /tr/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6f1153a1bc0cc46537c836c27a62e290447910b8bfd945bc5ed20a00234632ed`; 16289 tokens in, 11021 out; about $0.07.

## Verdict

Only after the fixes below. The translation omits part of the client’s question, changes the condition for early publication, and obscures several distinctions between recorded block times, estimated shifts, and what the study can establish.

## Findings

- **F1** (major, segment 1): “Zorluk sıfırlaması” suggests that difficulty is reset to zero or to an initial value, rather than adjusted. The standalone title should make clear that this is about Bitcoin mining difficulty.  
  Proposed fix: Odaklı analiz örneği: Bitcoin madencileri ve madencilik zorluğunun yeniden ayarlanması
- **F2** (critical, segment 2): The description ends the client’s question at “yavaşlayıp yavaşlamadığını soruyor,” omitting “and by how much.” It also drops “published” from “our own published study” and repeats the misleading “zorluk sıfırlaması.”  
  Proposed fix: Örnek odaklı analiz raporu: Bir müşteri, Bitcoin madencilerinin madencilik zorluğu yeniden ayarlanmadan önce yavaşlayıp yavaşlamadığını ve yavaşlıyorlarsa bunun ne ölçüde olduğunu soruyor. Rapor, kendi yayımladığımız çalışmaya dayanıyor.
- **F3** (major, segment 4): “Bir araştırma sorusundan örnek” reads like an excerpt from a question, and “sipariş edilmiş” suggests that the question itself was ordered rather than its investigation.  
  Proposed fix: Odaklı analiz · Örnek rapor · Bir müşterinin araştırılmasını istediği soruya örnek
- **F4** (major, segment 5): “Bir araştırma sorusu sipariş ettiğinde” makes the question the product being ordered. “Müşteri ve çalışma kurgusaldır; temel alınan çalışma ... gerçektir” then uses “çalışma” for both the fictional commission and the real study, obscuring the disclosure. The link’s “Kapsamlara” also leaves the available service sizes unclear.  
  Proposed fix: The Economic Node’dan örnek bir odaklı analiz raporu. Bir araştırma sorusunun incelenmesi için çalışma sipariş eden müşteriye nelerin teslim edildiğini gösterir. Müşteri ve siparişe dayalı iş ilişkisi kurgusaldır; raporun dayandığı çalışma ve bu çalışmanın bulguları gerçektir. <a href="/work-with-us/">Çalışma kapsamı seçeneklerini ve sipariş üzerine bir araştırmanın nasıl yürütüldüğünü inceleyin</a>.
- **F5** (major, segment 6): “Müşterinin sipariş ettiği soru” implies that the client commissioned the question itself, not research to answer it.  
  Proposed fix: Müşterinin araştırılmasını istediği soru
- **F6** (major, segment 7): “Zorluk sıfırlaması” suggests a return to zero or a starting value. “Yavaşlamak için bir teşviki var” can also read as an externally provided incentive, rather than a possible advantage to miners collectively.  
  Proposed fix: Madencilik zorluğu yeniden ayarlanmadan önce yavaşlamak, madencilik sektörünün çıkarına gibi görünüyor. Madenciler yavaşlıyor mu? Yavaşlıyorlarsa ne kadar?
- **F7** (major, segment 8): In “bunları kimin veya neden madenlediğini,” “bunları” can refer to the preceding heights and times rather than the blocks. The limitation concerns who produced the blocks and why.  
  Proposed fix: Blokzincir, blok yüksekliklerini ve bloklara yazılan zamanları kaydeder; bu blokları kimin veya neden ürettiğini kaydetmez. Bu nedenle tek bir madenciyi veya grubu değil, ağı bir bütün olarak sınarız.
- **F8** (critical, segment 10): In “sonucu daha erken alıntılar veya herkese açık biçimde kullanırsa,” the public condition applies only to use. The English triggers immediate publication only if the client cites or uses the result publicly before the six months are up.  
  Proposed fix: Müşteri altı ay dolmadan sonucu kamuya açık biçimde alıntılar veya kullanırsa sonucu hemen yayımlarız.
- **F9** (major, segment 10): “Veri çıktıları” suggests generated outputs rather than extracts from the data delivered with the report.  
  Proposed fix: Müşteri raporu; kod, veri kesitleri ve kaynaklarla, ayrıca isteğe bağlı 30 dakikalık bir görüşmeyle birlikte teslim edilir.
- **F10** (critical, segment 14): “Daha geç kaydedilmiş zamanlar görmedik” can mean the records were created later, rather than the times written in the blocks being later. “Görmedik” also drops the explicit distinction between finding no sign of a meaningful effect and observing no such effect.  
  Proposed fix: Ağ genelinde, ortalama olarak, önemli sayılacak büyüklükte bir yavaşlamaya ya da bloklara yazılan zamanların önemli sayılacak ölçüde ileri kaydığına dair bir belirti bulmadık.
- **F11** (major, segment 17): “Sonuç dosyasını bayt bayt verdi” does not state the byte-for-byte match clearly, and “zincirin bağımsız bir okuması” leaves unclear that the blockchain data were not independently read for this report.  
  Proposed fix: Dondurulmuş kodu yayımlanmış blok zamanları üzerinde yeniden çalıştırınca, yayımlanmış sonuç dosyasıyla bayt bayt aynı bir dosya elde ettik. Bu incelemede blokzincir verilerini bağımsız olarak okumadık.
- **F12** (critical, segment 18): “Her dilimin son bloğu ... 74 saniye daha geç tarihlendi” reads as assigning the same shift to every period; segment 43 identifies 74 seconds as the average. “Son gün ... daha yavaş ilerledi” obscures that the measured pace is block production, and “sıfırlama” again describes the difficulty adjustment as a reset to an initial value.  
  Proposed fix: Kısaca: Soru, madencilerin iki haftada bir yapılan zorluk ayarlamasından hemen önce birlikte yavaşlayıp yavaşlamadığıdır. Yavaşlamak madencilerin çıkarınadır; çünkü blokların daha yavaş üretildiği bir dönem, her madenci için madenciliği kolaylaştırır. Sınadığımız 235 dilimde son gün blok üretimi, önceki beş güne göre ortalama %1,6 daha yavaştı (dilimin ortasında yapılan aynı karşılaştırmanın sonucu çıkarıldıktan sonra). Dilimlerin son bloklarına yazılan zamanlar, bu blokların hemen öncesindeki ve sonrasındaki aralıklardan beklenene göre ortalama 74 saniye ilerideydi (aynı ölçütün her dilimin diğer bloklarındaki ortalaması çıkarıldıktan sonra). Önemli sayılacak en küçük etkileri %5 ve 600 saniye olarak belirlemiştik.
- **F13** (major, segment 19): In the standalone alt text, “etki büyüklüklerine karşı” and the two uses of “karşısında” do not clearly identify %5 and 600 seconds as thresholds. “Son gün hızı” does not identify what was moving more slowly.  
  Proposed fix: Bitcoin’de iki haftalık dönemlere ait iki ağ geneli sonucu, önceden belirlenen eşiklerle karşılaştırılıyor. Son gün blok üretimi %1,6 daha yavaştı (aralık: −%0,7 ile +%3,9; eşik: %5). Son bloğa yazılan zaman 74 saniye ilerideydi (aralık: 18 ile 132 saniye; eşik: 600 saniye).
- **F14** (major, segment 20): “Son günün hızı” makes the day itself sound like the thing whose speed is measured. The label is for the pace of block production.  
  Proposed fix: Önceki beş güne göre son günün blok üretim hızı
- **F15** (major, segment 23): “Son bloğun kaydedilen zamanı, kayma” does not clearly say that the shift is in the time written into the last block.  
  Proposed fix: Son bloğa yazılan zamandaki kayma
- **F16** (critical, segment 31): “Kolaylaştırabilecek” changes the proposed effect from what would happen if the slowdown or time shift were present to what might happen. “Zorluk sıfırlamasını kolaylaştırmak” suggests making the adjustment procedure easier, rather than making mining easier at the next adjustment, as segment 18 explains. “Daha geç kaydedilmiş” can also refer to when the record was made.  
  Proposed fix: <strong>Soru.</strong> Her iki haftalık dilimin sonuna doğru blok üretiminde, bir sonraki zorluk ayarlamasında madenciliği kolaylaştıracak bir yavaşlama ya da bloklara yazılan zamanlarda böyle bir ileri kayma görülüyor mu? Varsa ne ölçüde? Bu soru tek bir madenci için değil, ağ genelindeki ortalama üzerinden sınandı.
- **F17** (major, segment 32): “Dondurulmuş protokolü, kodu ve verileriyle” is attached ambiguously: a reader can take the protocol, code and data to belong to the blockchain rather than to the published study.  
  Proposed fix: <strong>Kanıt.</strong> Rapor, yayımladığımız çalışmada okunan herkese açık blokzincire ve bu çalışmanın dondurulmuş protokolüne, koduna ve verilerine dayanır. Gerçek bir müşteri projesinde kapsamı müşteriyle kararlaştırır ve kamuya açık verilerden nelerin ortaya konabileceğini belirleriz.
- **F18** (critical, segment 33): “Kasım ayı sonuna kadar” reads as through the end of the month; the English says “late November,” not necessarily the last day. “Birer atlayarak seçilenleri” also obscures the every-other-period selection rule.  
  Proposed fix: <strong>Dönem.</strong> Aralık 2009’dan Kasım 2026’nın sonlarına kadar. İki haftalık dilimler birer atlanarak seçildi (uygun 470 dilimin 235’i).
- **F19** (critical, segment 34): “Bir gün 144 bloktur” reads like a statement about calendar days rather than the convention used for this metric. “Giriş aralığı” and “çıkış aralığı” do not clearly identify the two time gaps or their order in the subtraction.  
  Proposed fix: <strong>Ölçüt.</strong> İlk ölçüt, son günün blok üretim hızının önceki beş gündeki eğilime göre farkıdır; dilimin ortasında yapılan aynı karşılaştırmanın sonucu bu farktan çıkarılır. Bu hesapta bir gün 144 blok olarak alınır. İkinci ölçüt, son bloğa yazılan zamandaki kaymadır ve saniye cinsinden ölçülür: Bir önceki bloktan son bloğa kadar geçen süreden, son bloktan bir sonraki bloğa kadar geçen süre çıkarılır. Bu farkın yarısından, dilimin diğer blokları için aynı şekilde hesaplanan değerlerin ortalaması çıkarılır.
- **F20** (major, segment 36): “Test edilen veriler çalıştırılmadan önce” says that the data were run, obscuring that the protocol fixed the tests and thresholds before the tests were run on the data.  
  Proposed fix: <strong>Dondurulmuş protokolü okuduk</strong>; protokol, testler ilgili verilere uygulanmadan önce hem testleri hem de önemli sayılacak en küçük etkileri belirlemişti: son gün blok üretiminin %5 daha yavaş olması veya son bloğa yazılan zamanda 600 saniyelik kayma.
- **F21** (major, segment 37): “Başlık zamanları” does not identify the fields as times written in block headers; it can be read as times attached to document headings. “Tek iki sütunu” also makes the restriction to those two fields hard to parse.  
  Proposed fix: Paket, kendi düğümümüzden okuduğumuz blok yüksekliklerini ve blok başlıklarına yazılan zamanları içerir. Testlerde yalnızca bu iki sütun kullanılır.
- **F22** (major, segment 38): The detached phrase “test edilen yarıda, yani çift numaralı dilimlerde,” leaves the data scope of the rerun hanging between two clauses.  
  Proposed fix: Test edilen yarı, yani çift numaralı dilimler üzerinde <strong>dondurulmuş kodu yeniden çalıştırdık</strong> ve çıktı dosyasını yayımlanmış dosyayla karşılaştırdık.
- **F23** (major, segment 39): “Önce keşfedilen yarı” says that half the data was discovered first. The English says it was analyzed first in the exploratory phase.  
  Proposed fix: <strong>Ortalamaların neleri gizleyebileceğine baktık</strong>: yıl gruplarına göre değerlere ve daha önce keşif amaçlı incelenen veri yarısına.
- **F24** (major, segment 42): “Son gün ... %1,6 daha yavaş ilerledi” makes the day itself the thing that slowed, rather than identifying the measured slowdown in block production.  
  Proposed fix: Son gün blok üretimi, dilimin ortasında yapılan aynı karşılaştırmanın sonucu çıkarıldığında, önceki beş güne göre %1,6 daha yavaştı; aralık −%0,7 ile +%3,9 arasındadır.
- **F25** (critical, segment 43): “Kaydedilen zamanlarda ... itme” does not clearly describe a forward shift in the times written into blocks. “Diğer bloklarındaki aynı ölçü çıkarıldıktan sonra” does not identify the subtracted quantity as the average of that measure over the other blocks.  
  Proposed fix: <strong>Bloklara yazılan zamanlarda önemli sayılacak büyüklükte bir ileri kayma yok.</strong> Bir dilimin son bloğuna yazılan zaman, bloğun hemen öncesindeki ve sonrasındaki aralıklardan beklenen zamandan ortalama 74 saniye ilerideydi (dilimin diğer blokları için hesaplanan aynı ölçütün ortalaması çıkarıldıktan sonra). Aralık 18 ile 132 saniye arasındadır. Belirlediğimiz 600 saniye, aralığın üst sınırının çok üzerindedir.
- **F26** (major, segment 44): “Kaydedilen zaman kayması” can mean that the shift itself was recorded. The chart shows a shift in the times written into the last blocks.  
  Proposed fix: Bitcoin’de iki haftalık dilimlerin son bloklarına yazılan zamanlardaki kayma, yıl gruplarına göre (saniye)
- **F27** (major, segment 47): “Önce keşfedilen” labels the other half as having been discovered first, rather than analyzed first for exploration.  
  Proposed fix: Diğer yarı (önce keşif amaçlı incelenen)
- **F28** (critical, segment 49): “2013 ile 2017” can be read as two individual years rather than a continuous range.  
  Proposed fix: 2013’ten 2017’ye
- **F29** (critical, segment 50): “2018 ile 2021” can be read as two individual years rather than a continuous range.  
  Proposed fix: 2018’den 2021’e
- **F30** (critical, segment 51): “2022 ile 2026” can be read as two individual years rather than a continuous range.  
  Proposed fix: 2022’den 2026’ya
- **F31** (major, segment 52): “Diğer yarı ... çalıştırıldı” makes the data subset sound like something executable. The disclosure concerns when the analysis was run on that subset.  
  Proposed fix: Verilerin diğer yarısı, kurallar dondurulmadan önce analiz edildi. Bu yarının sonuçları karşılaştırma için gösterilmiştir ve kanıt değildir.
- **F32** (major, segment 53): “Bir yıl grubu son günde daha yavaş görünüyordu” attributes the slowdown to a group of years rather than to last-day block production within that group. “Aynı net ölçü” is also unclear about using the same adjusted measure for both halves.  
  Proposed fix: <strong>Bir yıl grubunda son gün blok üretimi daha yavaş görünüyordu.</strong> Aynı düzeltilmiş ölçüte göre, 2018’den 2021’e kadar son gün blok üretimi test edilen yarıda (49 dilim) %5,1, diğer yarıda ise %0,8 daha yavaştı.
- **F33** (major, segment 54): “Test edilen yarı 74 saniye daha geç, diğer yarı daha erken eğilimlidir” makes the halves themselves sound earlier or later. The directions refer to the shifts in the times written into the last blocks.  
  Proposed fix: Son bloklara yazılan zamanlar, test edilen yarıda ortalama 74 saniye ileriye, diğer yarıda ise daha erken saatlere doğru kaydı.
- **F34** (major, segment 56): “Çift numaralı dilimler için yayımlanmış ... tablo” suggests that the published table was specifically for the even-numbered periods. The restriction is on which periods were used in the rerun.  
  Proposed fix: Dondurulmuş betiği, yayımlanmış blok zamanı tablosundaki çift numaralı dilimler için yeniden çalıştırdık.
- **F35** (critical, segment 58): “Zincirden bağımsız bir yeniden kurulum” can mean a rebuild independent of the blockchain. The disclosed limitation is that the data were not independently rebuilt from the blockchain. “Veri çıktıları” also misidentifies the extracts delivered to the client as generated outputs.  
  Proposed fix: Yayımlanmış paketi yeniden çalıştırdık; verileri doğrudan blokzincirden okuyup veri setini bağımsız olarak yeniden oluşturmadık. Bir müşteri projesinde kodu ve veri kesitlerini raporla birlikte teslim eder, blokzincir verilerinin hangi soruları yanıtlayamadığını belirtiriz.
- **F36** (major, segment 61): “Yalıtılmış ... etkiler” can suggest effects that were isolated experimentally. The limitation concerns effects that may occur in individual cases, as well as smaller effects.  
  Proposed fix: Münferit veya daha küçük etkilerin olup olmadığını.
- **F37** (critical, segment 62): “Yaklaşık iki saat ileriye ayarlanabilir” drops “up to,” making two hours sound like a possible setting rather than the approximate upper limit.  
  Proposed fix: Bir bloğa yazılan zaman, ağın saatine göre yaklaşık iki saate kadar ileri alınabilir ve günün başındaki ve sonundaki hatalar birbirini dengelemeyebilir.
- **F38** (critical, segment 63): “Sınayacak olan” presents the follow-up as something that will test the question. “Would” introduces a hypothetical test, not a commitment.  
  Proposed fix: 7. Bu soru başka nasıl sınanabilir?
- **F39** (critical, segment 64): “Önceden belirlenmiş bir test” can imply that the proposed follow-up has already been specified. “Bir örüntü ... gerektirir” loses the conditional qualification about how a pattern would be interpreted if one were observed.  
  Proposed fix: Aynı dilimler boyunca madencilik havuzlarını tek tek izleyen ve tasarımı uygulamadan önce belirlenecek bir test. Bunun için her bloğu hangi havuzun ürettiğine ilişkin veri gerekir; bu raporda o veri kullanılmadı. Bir havuz tek bir madenci değildir; dolayısıyla havuzlar düzeyinde bir örüntü gözlense bile bunun dikkatle yorumlanması gerekirdi.
- **F40** (major, segment 68): “Blokların tarihini yanlış yazdığı” can be read as writing the wrong calendar date or making an accidental error. The excluded attack concerns deliberately putting incorrect times in blocks.  
  Proposed fix: Rapor, hesaplama gücünün çoğunu elinde bulunduran madencilerin bloklara kasıtlı olarak yanlış zamanlar yazdığı önerilen saldırıyı ya da önerilen bir kural değişikliğinin bu saldırıyı durdurup durdurmayacağını sınamaz.

## Could not verify

Nothing listed.
