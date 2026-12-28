# Translation review: /tr/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ea8c4779e8a595748b55b4b188136c56ebb94d54ddf498d4053d18aacdbf756f`; 19276 tokens in, 11189 out; about $0.08.

## Verdict

Only after the fixes below. The translation blurs the distinction between fictional client work and real published research, sometimes describes movements of Bitcoin coins as expenditures, and changes the scope of the early-publication rule. Several chart texts also need corrections so readers can tell what was counted.

## Findings

- **F1** (major, segment 1): “Standart örnek” makes the sample itself sound standard and omits the name of the service, “Standard investigation.” “Büyük” also drops the comparison in “bigger.”  
  Proposed fix: Standart inceleme örneği: daha büyük Bitcoin coin'leri ve çoklu anahtarlı kilitler
- **F2** (critical, segment 2): “Kanıt, yayımladığımız kendi çalışmamızdır” omits what the published study examined: the public blockchain. The standalone description loses the source of the evidence.  
  Proposed fix: Standart inceleme için örnek rapor: Bir müşteri, Bitcoin coin'lerinin (bitcoin'in ayrı parçalarının) boyutlarına göre nasıl kilitlendiğini soruyor. Rapor, herkese açık Bitcoin blokzinciri üzerine yayımladığımız kendi çalışmamıza dayanıyor.
- **F3** (major, segment 5): “Coin’lerinin ... kilit kullanma olasılığı” makes the coins sound like the users of the locks. The question is about how the coins are locked.  
  Proposed fix: Daha büyük Bitcoin coin'lerinin çoklu anahtarlı kilitlerle kilitlenme olasılığı daha mı yüksek?
- **F4** (major, segment 6): “Harcandığında” appears before the gloss in segment 8, so at first use it can be read as a purchase or payment rather than a movement on the blockchain.  
  Proposed fix: Bir coin'in (bitcoin'in ayrı bir parçasının) boyutuyla, harcandığında (zincir üzerinde taşındığında; bunun bir ödeme olması gerekmez) görülen kilit arasındaki ilişkiyi ve bu ilişkinin zaman içinde nasıl değiştiğini ele alan örnek müşteri raporu.
- **F5** (critical, segment 7): “Müşteri ve çalışma kurgusaldır” says the study is fictional. The English says the client and the engagement are fictional; the research and findings are real and come from the published study.  
  Proposed fix: Müşteri de bu müşteri için yürütüldüğü varsayılan iş de kurgusaldır.
- **F6** (critical, segment 8): “Toplam varlıkları” and “varlıklarını” can refer to a person's or institution's assets generally. The limitation is specifically about how much bitcoin owners hold and how they secure that bitcoin.  
  Proposed fix: Blokzincir, coin'lerin sahiplerini veya bu sahiplerin elindeki toplam bitcoin miktarını değil, tek tek coin'leri kaydeder. Bu nedenle rapor, coin'leri harcandıkları anda (yani zincir üzerinde taşındıklarında; bunun bir ödeme olması gerekmez) ölçer. Kişilerin veya kurumların ellerindeki bitcoin'i nasıl güvence altına aldığını ölçmez.
- **F7** (major, segment 10): “Örnek bir müşteri” can mean a real customer selected as an example, or an exemplary customer. This line describes a client used for illustration.  
  Proposed fix: The Economic Node tarafından temsili bir müşteri için hazırlandı · Rapor tarihi 24 Aralık 2026
- **F8** (critical, segment 14): “Pay ... en çok ... grubunda görüldü” can be read as saying the share or the locks were seen most often in that group, rather than that the share itself was highest. “Belirgin bir artış” also leaves out that the comparison above 1 bitcoin is about a further rise.  
  Proposed fix: Coin boyutu bitcoin cinsinden ölçüldüğünde, pay 1 bitcoin'in üzerinde belirgin biçimde daha fazla artmadı. Dolar değerine göre gruplandığında ise pay, hem 2020–22'de hem 2023–25'te $10.000–$100.000 grubunda en yüksekti (rakamlar 3. bölümde).
- **F9** (major, segment 15): “Tek coin’lik harcamalar” sounds like expenditures of one coin. The comparison counts coins moved on their own, whether or not the movement was a payment.  
  Proposed fix: Temel karşılaştırma: Tek başına harcanan coin'lerin ne kadarında çoklu anahtarlı kilit görüldü?
- **F10** (major, segment 20): “Birkaç anahtarı adlandıran” says the lock gives names to keys. The chart title should say the lock specifies several keys, without implying that all of them must be used.  
  Proposed fix: Bitcoin'de üç dönemin hepsinde, birden çok anahtarın belirtildiği kilitler orta boy coin'lerde küçük coin'lere göre daha sık görüldü
- **F11** (major, segment 21): “Birkaç anahtarı adlandıran” makes the chart sound as though it counts locks that assign names to keys, not locks that specify more than one key.  
  Proposed fix: Her 100 Bitcoin coin'inden kaçında birden çok anahtarın belirtildiği bir kilit vardı? Küçük ve orta boy coin'lerin karşılaştırması
- **F12** (major, segment 22): In standalone alt text, “tek başına harcanan” can suggest coins used individually to pay. Unlike readers of the report body, alt-text readers do not have the gloss that explains that spending means movement.  
  Proposed fix: Tek başına harcanan (zincir üzerinde tek başına taşınan) Bitcoin coin'leri içinde çoklu anahtarlı kilit görülenlerin payını gösteren çubuk grafik.
- **F13** (major, segment 26): “Anahtarı adlandıran” suggests the lock assigns names to keys. The standalone caption also leaves “tek başına harcanan” open to a payment reading.  
  Proposed fix: Küçük Bitcoin coin'lerinde birden çok anahtarın belirtildiği kilitler nadiren görüldü. Bu kilitler 2017'den 2025'e kadar orta boy coin'lerde daha sık görüldü. Daha yeni bir biçim 2023–25'te bazı kilitleri gizleyebilir. Grafik kişileri veya serveti değil, 17 Aralık 2025'e kadar tek başına harcanan (zincir üzerinde tek başına taşınan) coin'leri sayıyor.
- **F14** (major, segment 29): “Coin’lerinin ... anahtar düzenlemeleri kullanma olasılığı” makes the coins the users of key arrangements. The client is asking how the coins are locked.  
  Proposed fix: “Daha büyük Bitcoin coin'lerinin daha karmaşık anahtar düzenlemeleriyle kilitlenme olasılığı daha mı yüksek ve bu durum zaman içinde nasıl değişiyor?”
- **F15** (major, segment 31): “Tek coin’lik harcamaların payı” suggests a share of one-coin expenditures, rather than a share of coins moved on their own.  
  Proposed fix: Tek başına harcanan coin'ler içinde çoklu anahtarlı kilit görülenlerin payı, coin'in boyutuna göre nasıl farklılaştı ve bir dönemden diğerine nasıl değişti?
- **F16** (critical, segment 33): In “çalışmamızla okundu (22 Aralık 2026),” the date can attach to the reading of the blockchain. In the English it dates the published study.  
  Proposed fix: 22 Aralık 2026'da yayımladığımız çalışmada incelediğimiz herkese açık Bitcoin blokzinciri
- **F17** (major, segment 37): “Tek coin’lik harcama” defines the unit as an expenditure of one coin, rather than one coin moved on its own.  
  Proposed fix: Tek başına harcanan bir coin (zincir üzerinde tek başına taşınan bir coin)
- **F18** (major, segment 39): “Bu harcamalardan” makes the denominator sound like expenditures. It is the coins identified in the unit-of-analysis row.  
  Proposed fix: Tek başına harcanan coin'ler içinde çoklu anahtarlı (multisig) kilit görülenlerin payı
- **F19** (major, segment 42): “Birkaç anahtarı adlandıran” says the lock gives keys names. This sentence defines the measured feature: a lock that specifies several keys.  
  Proposed fix: “Karmaşık anahtar düzenlemeleri” ifadesiyle, birden çok anahtarın belirtildiği kilitleri kastediyoruz.
- **F20** (major, segment 46): “Tek coin’lik harcamaları” suggests that the scan classified one-coin expenditures, not individually moved coins.  
  Proposed fix: <strong>Herkese açık blokzinciri taradık ve tek başına harcanan coin'leri sınıflandırdık</strong>: coin boyutuna, döneme ve her birinde görülen kilide göre.
- **F21** (major, segment 47): “Daha yeni bir biçimle (Taproot)” can read as saying the researchers used Taproot to run the test. Taproot is a format whose effect on the measurement was considered.  
  Proposed fix: <strong>Sonuçları</strong> her dönemde ve başka makul ölçüm tercihleriyle sınadık: Coin boyutunu bitcoin yerine dolar cinsinden ölçtük ve çoklu anahtarlı bir kilidi gizleyebilen daha yeni bir biçimi (Taproot) hesaba kattık.
- **F22** (major, segment 50): “Orta boy coin’lerde” leaves the heading without a named currency. The glossary requires headings that use “coin” to identify Bitcoin.  
  Proposed fix: Orta boy Bitcoin coin'lerinde çoklu anahtarlı kilit görülme oranı daha yüksekti
- **F23** (major, segment 51): “İlk testi ... tuttu” can sound like the test itself worked. The finding is that the result met the criterion of the first test in all three periods.  
  Proposed fix: Çalışmanın ilk testinde aranan koşul üç dönemin her birinde sağlandı.
- **F24** (major, segment 52): “Tek coin’lik harcamaların payı” makes the table appear to report expenditure shares rather than the share of individually moved coins showing this kind of lock.  
  Proposed fix: Coin boyutuna ve döneme göre: Tek başına harcanan Bitcoin coin'leri içinde çoklu anahtarlı kilit görülenlerin payı
- **F25** (major, segment 58): “Harcama sayısı azdır” can be read as a small number of purchases, and “rakamları az ağırlık taşır” obscures why the small sample limits the weight of the result.  
  Proposed fix: 100 bitcoin veya üzeri grupta tek başına harcanan coin sayısı azdır; bu nedenle bu gruba ait rakamlara fazla ağırlık verilmemelidir.
- **F26** (major, segment 60): “Çoklu anahtarlı bir harcamayı tek anahtarlı bir harcama gibi” describes apparent types of expenditure. What Taproot can conceal is the lock pattern observed when a coin moves.  
  Proposed fix: Daha yeni bir coin biçimi olan Taproot, harcanan bir coin'deki çoklu anahtarlı kilidin tek anahtarlı görünmesine yol açabilir; bu nedenle 2023–25 payları alt sınırlardır.
- **F27** (major, segment 63): “Tek coin’lik harcamaların payı” can misidentify the denominator as expenditures rather than coins moved on their own.  
  Proposed fix: Coin'in o günkü dolar değerine göre: Tek başına harcanan Bitcoin coin'leri içinde çoklu anahtarlı kilit görülenlerin payı
- **F28** (critical, segment 72): “4,2 kat daha sık” can be read as an increase over the tiny-coin rate. The three figures are ratios to that rate, not increases added to it.  
  Proposed fix: Orta boy coin'lerde çoklu anahtarlı kilit görülme oranı, küçük coin'lerdeki oranın 2017–19'da 4,2 katı (%95 aralığı 3,4 ila 5,0), 2020–22'de 5,8 katı (5,2 ila 6,3) ve 2023–25'te 23,7 katıydı (20,0 ila 28,4).
- **F29** (major, segment 74): “Çalışmanın sonucuna saymadığı” and “testi karşılamak” obscure two distinct points: the study excluded this period from its result, and the observed gap was too small to meet the test criterion.  
  Proposed fix: <strong>En erken dönem.</strong> Çalışmanın sonucuna dahil etmediği 2013–16 döneminde pay, orta boy coin'lerde %12,6, küçük coin'lerde %7,9'du. Aradaki fark, testin koşulunu karşılamak için çok küçüktü.
- **F30** (critical, segment 76): “Her Taproot tek anahtarlı harcama” sounds like an expenditure, and “küçük coin’ler %18,4’e ... ulaşırdı” leaves it unclear what the percentages measure. They are hypothetical shares of coins showing a multi-key lock under the stated assumption.  
  Proposed fix: 2023–25'te tek başına harcanan ve Taproot biçiminde tek anahtarlı görünen her coin aslında çoklu anahtarlı bir kilit gizlemiş olsaydı, çoklu anahtarlı olarak sayılacak coin'lerin payı küçük coin'lerde %18,4'e, orta boy coin'lerde %15,9'a ulaşırdı.
- **F31** (critical, segment 77): “Ortaya koyamadığı” frames the section as what the evidence failed to establish on this occasion. The English states what this evidence cannot establish.  
  Proposed fix: 4. Bu kanıtlarla ortaya konamayacak noktalar
- **F32** (critical, segment 78): “Bir coin bir varlık değildir” says a coin is not an asset. The limitation is that a single coin is not the same as an owner's overall holdings.  
  Proposed fix: <strong>Sahiplik ve elde tutulan toplam bitcoin miktarı.</strong> Tek bir coin, bir sahibin elindeki toplam bitcoin miktarını göstermez.
- **F33** (critical, segment 81): “Tüm bitcoin’in payları” drops “held.” The comparison is specifically with the total amount of bitcoin held, not an unspecified total supply.  
  Proposed fix: Yalnızca harcanmış coin'ler sayıldığı için bu paylar, elde tutulan toplam bitcoin miktarı üzerinden hesaplanmış paylar değildir.
- **F34** (major, segment 82): “Birçoğundan biri” does not clearly say that one key out of several is sufficient. “Taproot betiğini” also translates the protocol term “script,” which the glossary leaves unchanged.  
  Proposed fix: Sınıflandırıcı, birden çok anahtardan birinin yeterli olduğu kilit düzenlerini çoklu anahtarlı sayar ve bir tür Taproot script'ini tespit edemez.
- **F35** (major, segment 82): “Harcama sayısı azdır” can be read as a small number of purchases rather than a small count of individually spent coins.  
  Proposed fix: 100 bitcoin üzerindeki grupta tek başına harcanan coin sayısı azdır; bu nedenle bu gruba ait tek tek rakamlara fazla ağırlık verilmemelidir.
- **F36** (major, segment 83): “Sonraki araştırma” suggests a specific next study. The section introduces a possible direction for further research, not a scheduled follow-up.  
  Proposed fix: 5. İleride yapılabilecek araştırmalar
- **F37** (critical, segment 84): “Birçok kişi adına coin harcayan” changes the proposed research population from services that hold coins for people to services that spend coins for them. “Bir sonraki inceleme” also suggests a particular follow-up where the English proposes only a possible inquiry.  
  Proposed fix: Başka bir inceleme, gözlemlenen boyut örüntüsünün ne ölçüde borsalarla ve birçok kişi adına coin'leri elinde tutan diğer hizmetlerle ilişkili olduğunu araştırabilir.
- **F38** (critical, segment 87): “Orta boy pay,” “küçük pay” and “aralıklar fark olmamasının üzerinde” obscure the benchmark. The test compares group shares, the intervals must lie above the no-difference value, and the 50% threshold applies to the increase in share, not to coin size.  
  Proposed fix: Orta boy coin'lerin payı küçük coin'lerin payının en az iki katı olmalı, aralıkların tamamı iki pay arasında fark olmamasına karşılık gelen değerin üzerinde kalmalı ve 1 bitcoin üzerindeki hiçbir boyut grubunun payı orta boy coin'lerin payını %50 veya daha fazla aşmamalıdır.
- **F39** (major, segment 88): “Harcamalar ... blokzincirden sayıldı” suggests that the scan counted expenditures. The scan counted on-chain spends, not purchases.  
  Proposed fix: <strong>Dondurulmuş tarama.</strong> 1 Ocak 2013 ile 17 Aralık 2025 arasında tek başına harcanan coin'ler, herkese açık blokzincir üzerinde dondurulmuş bir taramayla sayıldı ve altı coin boyutuna ve dört döneme göre gruplandı.
- **F40** (major, segment 90): “Sağlama toplamı listesi geçti, 36 satırın 36’sı” does not clearly say that every entry passed verification. “Geçti” has no stated check to refer to.  
  Proposed fix: Sağlama toplamı listesindeki 36 satırın 36'sı da kontrolden geçti; sonuç dosyasının SHA-256 değeri, çalışmanın üst verisinde kayıtlı değerle eşleşiyor.
- **F41** (major, segment 93): “Bildirilen sonuçlar ... yeniden çalıştırılmasıdır” equates the reported results with the act of rerunning the analysis. The English identifies which run produced the reported results.  
  Proposed fix: Bildirilen sonuçlar, çalışmanın protokoldeki rastgele başlangıç değeriyle yeniden çalıştırılması sonucunda elde edildi.
- **F42** (critical, segment 94): “Yayımlanmaz” can imply a general policy of not publishing daily counts. The source states that these counts were not published, and “aralıklar ... yeniden çalıştırılamaz” obscures the consequence: the intervals cannot be recalculated from the package alone.  
  Proposed fix: Taramanın ürettiği gün bazındaki sayımlar yayımlanmadığı için, yalnızca paketteki bilgilerle aralıklar yeniden hesaplanamaz. Kod ve bir tam düğüm kullanılarak taramanın tamamı blokzincirden yeniden yapılabilir.
- **F43** (major, segment 96): “Veri çıktıları” can mean processed results, whereas “data extracts” are portions taken from the data. “Blokzincirin nerede yanıt veremediğini” also obscures that the report identifies the questions the blockchain cannot answer.  
  Proposed fix: Müşteri raporu kod, verilerden alınan kesitler ve kaynaklarla birlikte teslim edilir. Teslimata isteğe bağlı 30 dakikalık bir görüşme de dahildir. Rapor, blokzincirin hangi sorulara yanıt veremediğini belirtir.
- **F44** (critical, segment 97): In “alıntılar veya herkese açık biçimde kullanırsa,” the public-use condition applies only to use, so even a private citation appears to trigger immediate publication. The English requires either the citation or the use to be public.  
  Proposed fix: Müşteri daha erken bir tarihte sonuçtan kamuya açık biçimde alıntı yapar veya sonucu başka bir şekilde kamuya açık olarak kullanırsa, sonucu hemen yayımlarız.
- **F45** (major, segment 98): “Bir çalışmanın nasıl işlediği” can send readers looking for the research method. The link promises information on available investigation sizes and how a client engagement works.  
  Proposed fix: <a href="/work-with-us/">İnceleme kapsamlarına ve müşteriyle çalışma sürecinin nasıl işlediğine bakın</a>.

## Could not verify

Nothing listed.
