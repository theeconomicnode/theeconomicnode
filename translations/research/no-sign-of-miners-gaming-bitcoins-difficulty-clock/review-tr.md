# Translation review: /tr/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4d4dc90c0ec9fa9f54df38876e4184962377854d9e27270982e1053f6a4219b8`; 28440 tokens in, 9765 out; about $0.08.

## Verdict

Only after the fixes below. The translation drops a limitation from the page description, misstates what miners might have done in the reader summary, and leaves several distinctions about the tests and their interpretation unclear.

## Findings

- **F1** (major, segment 1): “Zorluk ayarı cezbediyor” leaves out who is tempted, and “madenci tepkisi görülmedi” says no miner response was observed rather than no sign that miners acted on this particular incentive.  
  Proposed fix: Bitcoin&#x27;in zorluk ayarı madencileri cezbediyor. Bu teşvik doğrultusunda hareket ettiklerine dair işaret yok
- **F2** (critical, segment 2): “Küçük etkiler dışlanamaz” drops the separate limitation that isolated effects cannot be ruled out. The description also omits “Bitcoin” before “miners” and does not explicitly identify the next adjustment as a difficulty reset.  
  Proposed fix: 2009 ile 2026 arasında Bitcoin madencilerinin bir sonraki zorluk ayarında madenciliğin kolaylaşmasını sağlamak için yavaşladığına ya da saati ileri kaydırdığına dair kanıt yok; küçük veya münferit etkiler dışlanamaz.
- **F3** (major, segment 26): “Bu saldırıyı kapatır” and “yine izin verilir” leave the proposed rule’s effects in the indicative. The English explicitly describes both what would change and what would remain allowed if the proposal were adopted.  
  Proposed fix: Immediately after the linked proposal name, add “kabul edilirse”; replace “bu saldırıyı kapatır” with “bu saldırıyı önler” and “yine izin verilir” with “öneri kabul edilse de yine izin verilir”. Keep the link unchanged.
- **F4** (major, segment 31): In a chart with statistical intervals, “en küçük anlamlı etki” can be read as the smallest statistically significant effect. The 100% line marks the prespecified threshold for an effect worth considering.  
  Proposed fix: %100 = önemli sayılacak en küçük etki
- **F5** (major, segment 37): “En küçük anlamlı etki” can make the 100% line sound like a statistical significance threshold rather than the prespecified threshold for practical importance.  
  Proposed fix: %100 = önemli sayılacak en küçük etki
- **F6** (major, segment 63): “Aynı ölçüm çıkarıldıktan sonraki değerdir” recasts “compared with” as an explicit subtraction in a sentence reporting a percentage. That can imply subtraction on the percentage scale, whereas the technical definition subtracts on the log scale. “Keşfettiğimiz yarı” also reads as the half the researchers discovered, not the half they explored.  
  Proposed fix: Dönemin ortasında alınan aynı ölçümle karşılaştırıldığında, son gün bloklar önceki günlerin eğilimine göre ortalama %1,6 daha yavaş geldi (aralık −%0,7 ile +%3,9). Aralığın tamamı, önemli sayılacak %5’in altında kalır. Önce incelediğimiz keşif yarısında değer −%0,8 idi.
- **F7** (major, segment 86): “İlk önce keşfettiğimiz yarıda” describes a half that was discovered rather than the half examined first for exploration. The distinction matters because the two halves gave different recent-era estimates.  
  Proposed fix: Önce incelediğimiz keşif yarısında 2022-2026 değeri −12 saniyeydi.
- **F8** (major, segment 139): “Zaman damgalarının zamanlamasını farklı mı yapıyor” can be read as asking when pools write timestamps, rather than whether they assign different timestamp values. The English distinguishes the timing of blocks from the timestamps assigned to them.  
  Proposed fix: Tek tek madencilik havuzları, iki haftada bir yapılan zorluk ayarı civarında, bloklarının zamanlamasını veya bloklara yazdıkları zaman damgalarını ağ genelindeki ortalamanın gizlediği biçimlerde farklı mı belirliyor?
- **F9** (critical, segment 142): “Kuralı ... değiştirdiklerine” makes the finding about whether miners changed the rule itself. The English asks whether they used the existing rule to their advantage in an economically meaningful way.  
  Proposed fix: Bu çalışma, madencilerin kuralın işleyişini ekonomik açıdan anlamlı bir ölçüde kendi lehlerine yönlendirdiklerine dair ortalamada bir işaret bulmadı.
- **F10** (major, segment 153): “Olağandan daha yavaş” adds “than usual” as a specific baseline. The English asks about a slowdown near the end of a period without specifying that baseline.  
  Proposed fix: Madencilerin denetleyemediği nedenlerle bir dönemin sonuna doğru bloklar daha yavaş gelirse, ücretler diğer yavaşlamalardan sonra olduğu gibi yükselir mi?
- **F11** (critical, segment 173): “Dondurmadan önceki keşif yarısının dağılımından hesaplanan” attaches “before the freeze” to the exploration half rather than clearly dating the calculation. It also uses “dağılım” for the spread of the data that drives the detection benchmark.  
  Proposed fix: Dondurulmuş protokol, keşif yarısındaki değerlerin yayılımından protokol dondurulmadan önce hesaplanan saptama ölçütünü H1 için %3,2 (logaritmik ölçekte 0,032; tam dönüştürülünce %3,3) ve H2 için 78 sn olarak belirtir. Dondurulmuş analiz, doğrulama yarısındaki değerlerin yayılımından hesaplanan aynı ölçütü de raporlar: %3,4 (logaritmik ölçekte 0,033) ve 80 sn. Her iki değer çifti de eşiklerin çok altındadır; aradaki fark yöntem değişikliğinden değil, iki yarıdaki değerlerin yayılımının farklı olmasından kaynaklanır.
- **F12** (major, segment 176): “H1 bir logaritmik orandır” does not make clear which operation is logged. H1 is the logarithm of a ratio, not a ratio formed from logarithms.  
  Proposed fix: H1, bir oranın logaritmasıdır (sayfa bunu süredeki yüzde değişime çevirir: 0,0386 üst sınırı %3,94’e karşılık gelir); H2 saniye cinsindendir.
- **F13** (major, segment 178): “Yeniden doğruladığında” substitutes renewed confirmation for replication, while “kapsamını sınırladığında” narrows “qualifies” to a reduction in scope. These are the stated conditions for changing a finding’s status.  
  Proposed fix: Durum yalnızca sonraki kanıtlar bir bulguyu yeniden ürettiğinde, kapsamını veya geçerlilik koşullarını daha ayrıntılı ortaya koyduğunda ya da bulguyla çeliştiğinde değişir; bu rapor asla yeniden yazılmaz.
- **F14** (major, segment 184): “İlk bloğa giren aralığı” and “son bloğa giren aralık ile ondan çıkan aralık” are literal renderings that obscure which pairs of blocks define the intervals. The definition needs to identify the interval across the reset and which of the two H2 intervals is scaled.  
  Proposed fix: Pencere 14 bir sonraki dönemin ilk bloğunda biter; dolayısıyla dönemin son bloğu ile yeni zorluk düzeyinde çıkarılan ilk blok arasındaki süreyi de içerir. For the timestamp definition: <b>Zaman damgası kayması:</b> son blok ile bir önceki blok arasındaki süreden, son blok ile bir sonraki blok arasındaki sürenin eski zorluk düzeyine göre ölçeklenmiş değeri çıkarılır ve fark ikiye bölünür. Böylece gerçek zamandan daha geç bir zaman damgası yazılması ölçümü yükseltir.
- **F15** (major, segment 185): “Sonuçlara bakmadan önce” specifies only that the rules preceded inspection of the results. In context, “before looking” refers to inspecting the confirmation data, not merely reading the output after running the tests.  
  Proposed fix: Doğrulama verilerine bakmadan önce belirlediğimiz testler
- **F16** (major, segment 191): “Önce doğrulamayı kontrol eden bir geçit” leaves the object of the check unclear. The gate checked the timestamp attestation, not the confirmation result.  
  Proposed fix: <b>15 Aralık, 00:24:28:</b> çift numaralı dönemlerde ilk çalıştırma denemesi, önce zaman damgasının Bitcoin’de belgelendiğini kontrol eden bir mekanizma üzerinden yapıldı. Çıktı klasörü bulunmadığından deneme herhangi bir çıktı yazılmadan durdu.
- **F17** (major, segment 238): “Keşfedilen yarıda” reads as “in the half that was discovered” rather than identifying the 0.8% figure as coming from the exploration half.  
  Proposed fix: Keşif için incelenen yarıda aynı çağın değeri %0,8 idi.
- **F18** (major, segment 239): “İlk bloğuna giren aralık” obscures which interval is included in the last-two-hours measure. It is the gap from the old period’s last block to the new period’s first block.  
  Proposed fix: Son pencere gibi bu ölçüm de dönemin son bloğu ile bir sonraki dönemin ilk bloğu arasındaki süreyi içerir.
- **F19** (major, segment 245): “Boşlukları yalnızca birkaç yarılanma daha sonra buluyor” can mean the researchers make the discovery later. The English says the model finds that mining gaps would occur only under conditions after several more halvings.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç and Akar</a>, ücretlere bağlı madencilik boşluklarının ne zaman ortaya çıkacağını modelliyor. Modele göre 2026 koşullarında bu tür boşluklar görülmüyor; ancak birkaç yarılanma daha gerçekleştikten sonra ortaya çıkıyor.

## Could not verify

- Whether the link wording in segment 157 is the official English title of the linked methods note or descriptive link text. The linked page was not supplied, so the glossary’s bilingual citation-title rule could not be verified there.
