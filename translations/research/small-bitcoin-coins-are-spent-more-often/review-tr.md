# Translation review: /tr/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8903787f1a079cebf43f23a40f5455c9305e21dd0e5054537a67de163891d3b4`; 40488 tokens in, 9993 out; about $0.09.

## Verdict

Only after the fixes below. The Turkish text sometimes obscures what is being measured, weakens a statistical qualification, or makes a disclosure less precise than the English.

## Findings

- **F1** (major, segment 1): “Küçük bitcoin'ler” can be read as small bitcoins rather than separate pieces of bitcoin, and “geneli” leaves unclear that the second clause refers to bitcoin overall, not to the coins in the first clause.  
  Proposed fix: Küçük bitcoin coin'leri daha çok hareket ediyor; bitcoin genelinde ise hareket azalıyor
- **F2** (critical, segment 2): “Küçük bitcoin'ler” does not identify separate coins, and “ne kadarı yaşlanmadan” can be read as ‘how much without aging.’ The unresolved quantity is the share of the overall decline attributable solely to the coins being older.  
  Proposed fix: Küçük bitcoin coin'leri (0,01 BTC'nin altındakiler), 2013–16'daki aynı yaştaki coin'lerden daha sık harcanıyor. Bitcoin genelinde ise daha az harcama yapılıyor; bu düşüşün ne kadarının yalnızca coin'lerin yaşlanmasından kaynaklandığı henüz belli değil.
- **F3** (major, segment 4): “Küçük bitcoin'ler” can be read as small bitcoins rather than separate pieces of bitcoin, and “geneli” does not clearly identify bitcoin overall as the subject of the second clause.  
  Proposed fix: Küçük bitcoin coin'leri daha çok hareket ediyor; bitcoin genelinde ise hareket azalıyor
- **F4** (major, segment 20): “Her coin'i alıyoruz. Sonra ... bitcoin'inin ne kadarının harcandığını sayıyor” makes the yearly rate sound as though it is calculated separately for each coin. The calculation uses the bitcoin spent from the entire group of coins present at the start of the quarter.  
  Proposed fix: Her üç aylık dönemin (her çeyreğin) başında var olan tüm coin'leri hesaba katıyoruz. Ardından bu coin'lerdeki toplam bitcoin'in ne kadarının o üç ay içinde harcandığını hesaplıyor ve bunu yıllık bir orana çeviriyoruz.
- **F5** (critical, segment 99): “Coin'lerin yaşlanmasından kaynaklandığını daha açık gösterdi” presents an apparent explanation produced by the counting error as something the data showed more clearly. The English says the error made the slowdown only look bigger and more clearly attributable to older coins.  
  Proposed fix: Bu hata, yavaşlamanın olduğundan daha büyük görünmesine ve daha büyük bir bölümünün coin'lerin yaşlanmasından kaynaklandığı izlenimine yol açtı: ilk hesapta bu pay yaklaşık dörtte üçtü.
- **F6** (major, segment 104): “Her yıl harcanan bitcoin payı” can be read as the breakdown of all annual spending across age groups. The chart instead shows what share of the bitcoin held in each age group is spent annually.  
  Proposed fix: Coin yaşına göre, tutulan bitcoin'in her yıl harcanan payı, üç dönem için (her ızgara çizgisi altındakinin on katıdır)
- **F7** (major, segment 128): “Çalıştırmanın diğer yolları” reads as other ways to execute the same run. What was new was running the test under alternative specifications and calculating the ranges.  
  Proposed fix: Son çalıştırmada yeni olan, testin farklı ayarlarla da yapılması ve sonuç aralıklarının hesaplanmasıydı.
- **F8** (critical, segment 173): In “yalnızca güncellemeleri göndermek üzere, bizim adımıza işler,” ‘yalnızca’ limits the purpose but does not clearly preserve the separate assurance that Buttondown acts solely on the publisher's behalf.  
  Proposed fix: Buttondown bu adresleri güncellemeleri göndermek için yalnızca bizim adımıza işler.
- **F9** (major, segment 178): “Planlanan ihracı” does not clearly designate the cumulative BTC issued by each stock date. “Eşlik çalıştırması” also obscures that the corrected figures come from a separate run using a corrected loader, while the original test output is retained.  
  Proposed fix: Sürüm 2.1: dondurulmuş yükleyici 2009'da yapılan harcamaları hiç düşmedi; bu yüzden 2010'dan itibaren yayımlanan her stok, zaten harcanmış 352.633 BTC içeriyor ve ihraç takvimine göre o tarihe kadar çıkarılmış olması gereken toplam BTC miktarını aşıyor. Bu harcamaları düşen düzeltilmiş yükleyiciyle yapılan ek çalıştırma şu sonuçları veriyor: H1 0,542 (0,389–0,955), H2 0,815 (0,673–0,986), H3(a) +0,128 (0,052–0,213). Hiçbir hüküm değişmedi; dondurulmuş test çıktısı yayımlandığı haliyle saklanıyor.
- **F10** (critical, segment 180): “Aralık %25 eşiğini kapsıyor” says only that the interval includes the threshold, which could mean that the threshold is an endpoint. “Spanning” states that the interval extends to both sides, which is why the result is unresolved.  
  Proposed fix: aralık %25 eşiğinin hem altına hem üstüne uzanıyor
- **F11** (major, segment 181): “Üç aylık 2012–2026” does not clearly say that observations are quarterly throughout 2012–2026.  
  Proposed fix: 2012–2026 için çeyreklik veriler
- **F12** (major, segment 182): “0,042'dir ve bu çözülmemiş okunurdu” does not clearly distinguish the numerical lower bound from the counterfactual verdict. It is the H3 verdict that would be unresolved under the four-quarter rule.  
  Proposed fix: H3 blok uzunluğuna bağlıdır: (a) koşulunun alt sınırı bir çeyreklik bloklarla 0,063, dondurulmuş kuralda kullanılan iki çeyreklik bloklarla 0,052 ve dört çeyreklik bloklarla 0,042'dir. Dört çeyreklik bloklar esas alınsaydı H3 hakkında sonuca varılamazdı; (b) koşulunun alt sınırı 0,135 ile 0,140 arasında kalır.
- **F13** (major, segment 183): “Stok toplamları ... ihraçla karşılaştırılmadı” leaves unclear what the omitted validation would compare. The comparison is with cumulative bitcoin issuance as of each quarter start.  
  Proposed fix: Stok toplamları, her çeyreğin başına kadar ihraç edilen toplam bitcoin miktarıyla karşılaştırılmadı; yayımdan sonra yapılan bu karşılaştırma, yükleyicinin 2009 harcamalarına ilişkin hatasını ortaya çıkardı.
- **F14** (critical, segment 188): “Geçerliliğini sınırlayan bir koşul gösterdiğinde” narrows ‘qualifies a finding’ to evidence identifying a condition that limits validity. Later evidence can also qualify the scope or interpretation of a finding. In addition, “anılabilir” means ‘can be mentioned’ rather than ‘can be cited.’  
  Proposed fix: Her ana sonucun kalıcı bir kimliği vardır; böylece sonuca atıf yapılabilir ve sonuç izlenebilir. […] Bir bulgunun durumu yalnızca sonraki kanıtlar bulguyu yeniden ortaya koyduğunda, kapsamına veya yorumuna bir sınırlama getirdiğinde ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F15** (major, segment 204): “&lt; 0,01 BTC çıktıların artığı” does not clearly attach the BTC cutoff to the outputs' value, and “0,01–1 BTC ve 1+ BTC artıkları” blurs the distinction between the size classes and the residuals being compared.  
  Proposed fix: (b) değeri &lt; 0,01 BTC olan çıktıların artığı, 0,01–1 BTC ve 1+ BTC büyüklük sınıflarının artıklarından yüksek olanını en az 0,05 farkla aşıyor.
- **F16** (major, segment 222): “Onu son 1.000 blokluk kutunun zamanına ... göre ölçekler” leaves unclear what is scaled and how the two dates enter the calculation. The frozen test counts spending through December 11 but ends the exposure period used to calculate the rate on December 6.  
  Proposed fix: <b>Son çeyrek:</b> dondurulmuş test, harcamaları 11 Aralık'a kadar sayar ancak oran hesabında kullanılan süreyi son 1.000 blokluk grubun zamanında (6 Aralık 2026) bitirir; yukarıdaki grafikler ve 2026 satırı 11 Aralık'ı esas alır (sürüm 2.1). 2026 verileri yalnızca betimleyicidir.
- **F17** (major, segment 225): “Tam çeyrek başı verileri” can mean complete data, or data from a full quarter. ‘Exact quarter-start data’ distinguishes data that determine which outputs were present at each quarter start from the earlier proxy.  
  Proposed fix: her çeyreğin başında hangi çıktıların stokta olduğunu doğrudan belirleyen verilere dayanan 2. sürüm
- **F18** (critical, segment 228): “Harici bir yapay zekâ yöntem incelemesi” can be read as a review of AI methods rather than an AI review of the study's methods. The compound subject also leaves implicit that each review found the error separately. “Planlanan ihracı” does not identify the cumulative BTC issuance benchmark.  
  Proposed fix: 13 Aralık 2026, sürüm 2.1: düzeltilmiş veriler, tarama kodu ve yeniden çalıştırma, yöntemlere yönelik bir harici yapay zekâ incelemesinden ve ayrı bir kırmızı takım (red team) kontrolünden geçti. Her iki inceleme de dondurulmuş yükleyicinin 2009'da yapılan harcamaları hiç düşmediğini saptadı. Bu nedenle 2010'dan itibaren yayımlanan her stok, zaten harcanmış 352.633 BTC (2.887 çıktı) içeriyor ve ihraç takvimine göre o tarihe kadar çıkarılmış olması gereken toplam BTC miktarını aşıyor.
- **F19** (major, segment 246): “Tam çeyrek başı yeniden taraması” can be misread as a full rescan performed at a quarter boundary. The rescan was done to determine exactly which outputs belonged to the starting stock of each quarter.  
  Proposed fix: Her çeyreğin başında hangi çıktıların stokta olduğunu tam olarak belirlemek için yeniden tarama
- **F20** (major, segment 254): “Çıktısıyla birlikte yükleyicisi düzeltilmiş bir eşlik çalıştırması” does not clearly identify the downloadable companion data as distinct from the results produced with those data.  
  Proposed fix: yükleyici hatası giderilerek hazırlanan ek veri seti ve bu veri setiyle yapılan çalıştırmanın çıktısı (2009'da yapılan harcamalar düşüldü; sürüm 2.1)
- **F21** (critical, segment 289): “Bir yöntem incelemesi ve bir kırmızı takım (red team) kontrolü ... buldu” does not explicitly preserve that both checks found the same error. “Planlanan ihracı” also leaves the cumulative issuance comparison unclear.  
  Proposed fix: Sürüm 2.1. Düzeltilmiş verileri, tarama kodunu ve yeniden çalıştırmayı ele alan yöntem incelemesi ile kırmızı takım (red team) kontrolünün her ikisi de dondurulmuş yükleyicinin 2009'da yapılan harcamaları hiç düşmediğini saptadı. Bu nedenle 2010'dan itibaren yayımlanan her stok, zaten harcanmış 352.633 BTC içeriyordu ve ihraç takvimine göre o tarihe kadar çıkarılmış olması gereken toplam BTC miktarını aşıyordu.
- **F22** (major, segment 321): “Hangi dönem ve örnek için olduğunu” can be read as referring to an illustrative example rather than the data covered by the chart.  
  Proposed fix: hangi dönemi ve hangi veri grubunu kapsadığını

## Could not verify

- Segment 100: The English leaves the referent of “more than all the bitcoin ever created” ambiguous. The Turkish takes it to mean the inflated stock totals, not the 352,633 BTC increment. Segments 178, 228 and 289 support that reading.
- Segments 181 and 215: The English gives both December 9 and December 11 as the date associated with block 979,718. The Turkish follows each segment; the correct date cannot be established from the supplied text alone.
- Segment 193: The English wording appears to attribute the move from 0.74 to 0.54 to using the bin-start proxy. Segments 152 and 274 attribute that move to replacing the proxy with exact quarter-start data. The Turkish follows the direction stated in segment 193.
- The rendered charts and linked materials were not supplied, so their contents and their agreement with the supplied labels and descriptions could not be checked.
