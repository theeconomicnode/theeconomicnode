# Translation review: /tr/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3c5cc387a0f2fa24cc86c7bb9738326a598da8ae70caa8bc33e59bb331de375e`; 10243 tokens in, 6983 out; about $0.05.

## Verdict

Only after the fixes below. The translation changes when the framework is used, blurs several distinctions between what the blockchain records and what can be inferred from it, and misstates or obscures some measurement details.

## Findings

- **F1** (major, segment 1): “Blokzincirle” presents the blockchain as a tool used to answer the question. The title asks whether the answer can be drawn from the blockchain record.  
  Proposed fix: Bitcoin’le ilgili bir sorunun blokzincir verilerine dayanarak yanıtlanıp yanıtlanamayacağını kontrol edin
- **F2** (critical, segment 2): “Çalışma tasarlarken” shifts use of the framework from before study design to during it. “Her iddiaya” drops the on-chain qualification, and “kullanımı … uygulanışı” loses the distinction between how the authors use the framework and how readers can apply it.  
  Proposed fix: Bitcoin’in herkese açık kaydının hangi soruları yanıtlayıp hangilerini yanıtlayamadığını dört kategoride gösteren bir çerçeve: Bu çerçeveyi bir çalışma tasarlamadan önce nasıl kullandığımız ve sizin de onu zincir üstü verilere dayandırılan herhangi bir iddiaya nasıl uygulayabileceğiniz.
- **F3** (major, segment 4): “Blokzincirle” presents the blockchain as a tool rather than as the source of the evidence, as in the main title.  
  Proposed fix: Bitcoin’le ilgili bir sorunun blokzincir verilerine dayanarak yanıtlanıp yanıtlanamayacağını kontrol edin
- **F4** (major, segment 5): “En az doğrulananlardan” can mean least often confirmed as true. The English says the phrase is among the least often checked, not that checks tend to fail to confirm it.  
  Proposed fix: ve doğruluğu en az sorgulanan ifadelerden biridir.
- **F5** (major, segment 5): “Sorusunu dört sınır türünden birine ayırırız” suggests dividing or setting aside the question rather than classifying it. “Buna” also leaves it unclear what is called the observability boundary.  
  Proposed fix: Bir çalışma tasarlamadan önce, çalışmanın sorusunu dört sınır türünden biri altında sınıflandırırız. Bu sınıflandırma çerçevesine gözlemlenebilirlik sınırı diyoruz.
- **F6** (major, segment 28): In “bir zincir ölçütü onları yanıtlıyor gibi görünür,” “onları” refers to the limits, making the measure appear to answer the limits rather than the questions subject to them.  
  Proposed fix: Bu sınırların bazıları kolayca gözden kaçar; çünkü zincirden elde edilen bir ölçüm, bu sınırların söz konusu olduğu soruları yanıtlıyor gibi görünür.
- **F7** (critical, segment 28): “Tamamen ayırt edilemez” states unqualified indistinguishability. The English describes how the coins appear in the count and limits the inability to distinguish them to the blockchain record.  
  Proposed fix: Aynı türden ikinci bir sınırı da belirtir: Kayıp coin’ler sayımda kalır ve hiç harcanmayan çok eski coin’lerle aynı görünür. Zincir verileri kayıp coin’leri ayırt etmeye olanak vermez.
- **F8** (critical, segment 29): “Özel şirketler” can mean all private-sector companies, including publicly listed companies. The exclusion applies to privately held companies, in contrast to the public company in the preceding example.  
  Proposed fix: Ancak bu tür kanıtları zincirdeki belirli faaliyetlerle ilişkilendirmek bağımsız destek gerektirir ve her zaman mümkün olmayabilir. Özel şahıslar veya halka açık olmayan şirketler söz konusu olduğunda böyle bir ilişkilendirme asla yapılmaz.
- **F9** (major, segment 30): “Etrafından dolaşan bir tahmin yapmayız” is a literal rendering that obscures the methodological rule: the authors never use an estimate to get around this limit.  
  Proposed fix: Ne yaparız: Sınırı çalışmanın “Neyi göstermiyor” bölümünde açıkça belirtiriz ve bu sınırı aşmak için hiçbir zaman tahmine başvurmayız.
- **F10** (major, segment 32): “Daha küçük bir ayıklamayla” describes an extraction process, not the smaller body of extracted data the authors start with.  
  Proposed fix: Bir tam düğümden veri çıkarmak zaman alır; bu yüzden çoğu zaman daha küçük bir veri kümesiyle başlarız: günlük toplamlar ya da işlemlerden alınan bir örneklem.
- **F11** (critical, segment 32): “Coin stokunu yaşa ve boyuta göre” leaves out the explicit requirement to reconstruct the full stock and uses “boyut,” which can suggest physical size rather than the amount of bitcoin.  
  Proposed fix: Ancak geçmiş bir tarihteki coin stokunun tamamını, coin’leri yaşlarına ve tutarlarına göre sıralayarak yeniden oluşturmak için yeterli değildir
- **F12** (critical, segment 33): “Her çeyreğin başında 1.000 sat veya daha büyük mevcut her coin’i ölçmek” can make the start of the quarter sound like when the measurement was carried out. It is the date at which the coins had to exist. The fixed unit “sats” has also been changed to “sat.”  
  Proposed fix: Söz konusu çalışma, keşif aşamasında %1’lik bir örneklem kullandı; ardından her çeyreğin başı itibarıyla mevcut olan ve tutarı en az 1.000 sats olan her coin’i ölçmek için zincirin tamamını yeniden oluşturdu.
- **F13** (critical, segment 38): “Gerçekten ilerlettiği yerde” does not clearly retain the requirement that outside data make a substantive contribution to answering the question.  
  Proposed fix: Dış veriyi yalnızca Bitcoin’le ilgili bir sorunun yanıtlanmasına kayda değer bir katkı sağladığında kullanırız
- **F14** (major, segment 38): “Yanında yer alır” leaves it unclear what appears alongside what. The English places the external-dataset label alongside the node-data and proxy labels.  
  Proposed fix: Bu verilere dayanan her iddiayı <b>harici veri seti</b> etiketiyle işaretleriz. Bu etiketi <b>düğüm verisi</b> ve <b>proxy</b> (davranış hakkında çıkarım yapmak için kullanılan dolaylı bir ölçüm) etiketleriyle aynı sınıflandırmada kullanırız.
- **F15** (critical, segment 40): “Tesadüf düşüldükten sonra” does not say what is subtracted. The percentages are adjusted by subtracting the share expected by chance.  
  Proposed fix: 2025’te en sakin günlerde küçük çıktıların %5,5’i dolar cinsinden yuvarlaktı (rastlantı sonucu beklenen pay çıkarıldıktan sonra); en oynak günlerde bu oran %1,2’ydi.
- **F16** (critical, segment 40): “Kaçırılan tespittir” obscures missed detections as one cause of the gap, and “bitcoin cinsinden yuvarlak payı” does not say whose share rose. The English distinguishes missed detections from differences in activity and identifies the rising share as that of outputs with round bitcoin amounts.  
  Proposed fix: Bu farkın bir kısmı dolar cinsinden yuvarlak tutarların tespit edilememesinden, bir kısmı da zincir üstü faaliyetin farklı olmasından kaynaklanır; çünkü oynak günlerde bitcoin cinsinden yuvarlak tutarlı çıktıların payı da artmıştır.
- **F17** (critical, segment 40): “Saatlik ya da blok başına fiyatlarla ayrılabilir” presents separation as achievable with those prices. The English says those prices could make it possible, not that they would suffice.  
  Proposed fix: Günlük fiyatlarla bu iki etken tam olarak birbirinden ayrılamaz; saatlik ya da blok başına fiyatlarla bunu yapmak mümkün olabilir.
- **F18** (major, segment 41): “Daha iyi bir ölçümün neyi çözeceğini” says the authors identify what a better measurement would resolve. The English says they identify which better measurement would resolve the question.  
  Proposed fix: soruyu kesin olarak yanıtlamak için nasıl bir ölçüm gerektiğini belirtiriz
- **F19** (major, segment 43): “Bir sınır savunulabilir” suggests defending the limit itself. The distinction is between making a reasoned case that a limit exists and demonstrating its existence.  
  Proposed fix: Bir sınırın varlığı gerekçelerle ileri sürülebilir ya da gösterilebilir.
- **F20** (major, segment 46): “Uzun vadeli sahipler” can describe owners with a long-term outlook rather than people who have already held bitcoin for a long time.  
  Proposed fix: <b>"Uzun süredir elinde bitcoin tutanlar satıyor."</b>
- **F21** (major, segment 46): “Onu ne kadar süre elinde tuttuğu” blurs the final sentence’s explicit reference to how long someone owned the coin.  
  Proposed fix: ve coin’in yaşı, herhangi bir kişinin o coin’e ne kadar süre sahip olduğu hakkında hiçbir şey söylemez.
- **F22** (major, segment 47): “İşlem hacimleri” can mean on-chain transaction volumes. The English gives trading volumes as an example of outside evidence.  
  Proposed fix: anketler ya da alım satım hacimleri gibi dış kaynaklar
- **F23** (major, segment 48): “Fazla ödedi” can mean that users paid a large amount. “Overpaid” says they paid more than necessary.  
  Proposed fix: <b>"Kullanıcılar paniğe kapılıp bir sonraki bloğa girmek için gereğinden fazla ödedi."</b>
- **F24** (major, segment 49): “Dış fiyatlarla” can be read as referring to foreign prices rather than to price data obtained from outside the blockchain.  
  Proposed fix: Tutarı dolar cinsinden yuvarlak olan çıktılar, dış kaynaklardan alınan fiyatlarla ölçülebilir (üçüncü tür)
- **F25** (major, segment 52): “Verileri üzerinde çalıştırdığımız sistemler” makes it sound as though the data are executed. The English excludes a description of the systems used to process the data.  
  Proposed fix: ve verileri işlemek için kullandığımız sistemleri açıklamaz.
- **F26** (major, segment 63): “Her yayınla birlikte” can be read as saying the note is listed again each time a publication appears. The English says the note is listed alongside all the other publications.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir
- **F27** (major, segment 65): The bracketed title repeats “blokzincirle,” which presents the blockchain as a tool rather than the source of the evidence. The bracketed title should also match the corrected page title.  
  Proposed fix: [Bitcoin’le ilgili bir sorunun blokzincir verilerine dayanarak yanıtlanıp yanıtlanamayacağını kontrol edin]

## Could not verify

Nothing listed.
