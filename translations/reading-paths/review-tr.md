# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fc04c0772bbb42da902473fcf7704179ad49a38d6c2f8dc46685ce89f52b92e4`; 16402 tokens in, 7577 out; about $0.05.

## Verdict

Only after the fixes below. The translation loses a time trend in one finding, blurs the distinction between on-chain movement and purchases, and makes some standalone titles harder to interpret than the English.

## Findings

- **F1** (major, segment 2): “Basit bir soruyla” omits “about money,” losing the economic framing of the standalone description.  
  Proposed fix: Bu sitede yeni misiniz? Parayla ilgili basit bir soruyla başlayın: Örneğin, bitcoin harcanıyor mu, yoksa biriktiriliyor mu? Çalışmalarımızın ne bulduğunu ve neyi gösteremediğini görün.
- **F2** (major, segment 15): “Kurallara uyuluyor mu?” asks whether people obey the rules. “Do the rules hold?” asks more broadly whether the rules still work when breaking them is profitable.  
  Proposed fix: Kuralları çiğnemek kazanç sağladığında da kurallar işliyor mu?
- **F3** (critical, segment 21): “Çok daha seyrek görülmesi” says round bitcoin amounts are much rarer but drops the finding that they have become much rarer. The preceding wording also obscures the comparison between roundness in dollars and roundness in Bitcoin’s main round units.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarlar artık bitcoinin başlıca yuvarlak birimlerinde olduğundan daha sık dolar cinsinden yuvarlak çıkıyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmiş olması.
- **F4** (major, segment 24): In the standalone title, “büyük coinler” can read as large cryptocurrencies rather than separate pieces of bitcoin containing larger amounts. “Hareket eder” also makes the finding sound like a standing rule.  
  Proposed fix: [Bitcoin'de yüksek tutarlı coin'ler (ayrı bitcoin parçaları) daha hızlı hareket ediyor, ancak aradaki fark daraldı]
- **F5** (major, segment 25): At the first use of “harcanıyor” to report a measured result, the translation does not explain that the measurement counts movement, not necessarily payment. The sentence also switches from the glossary term “coin” to the bare “parçalar.”  
  Proposed fix: Elde tutulan bitcoin miktarına oranla, yüksek tutarlı coin'lerdeki bitcoin düşük tutarlı coin'lerdekinden çok daha sık harcanıyor. Burada harcanma, Bitcoin ağında aktarılma anlamına gelir; aktarımın bir ödeme olması gerekmez. Ancak aradaki fark 2014–19 döneminden bu yana keskin biçimde daraldı.
- **F6** (major, segment 28): “Küçük coinler” does not identify the pieces being compared for a standalone reader, and “toplam stok” introduces a stock or supply label where the English says “bitcoin overall.”  
  Proposed fix: [Bitcoin: Düşük tutarlı coin'ler (ayrı bitcoin parçaları) daha sık hareket ediyor, bitcoin'in tamamı ise daha az hareket ediyor]
- **F7** (critical, segment 29): “Toplamda ise bitcoin daha az harcanıyor” can be read as a smaller total quantity spent rather than a lower spending frequency across bitcoin overall. “Coinlerin daha yaşlı olması” also describes the pieces as if they aged like people, rather than referring to time since creation.  
  Proposed fix: Bitcoin'de küçük coin'ler artık, geçmişte oluşturulmalarının üzerinden aynı süre geçmiş coin'lere göre daha sık harcanıyor. Bitcoin'in tamamına bakıldığında ise harcanma sıklığı daha düşük. Bu azalmanın ne kadarının yalnızca coin'lerin daha eski olmasından kaynaklandığı netleşmedi.
- **F8** (major, segment 30): “Bu sıklıktaki değişimin yalnızca ... kaynaklanıp kaynaklanmadığını” makes the study’s question explicitly whether older coins caused the entire change. The English asks whether the coins simply got older, without stating that stronger explanation here.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Mevcut bitcoin'in tamamına bakarak ne sıklıkla harcandığını inceler ve coin'lerin oluşturulmasından bu yana geçen sürenin genel olarak uzayıp uzamadığını sorar.
- **F9** (major, segment 38): “Tesadüfen beklenenden” does not clearly identify the baseline as the number expected from chance alone. A reader could take coincidence to describe the excess rather than the baseline it is measured against.  
  Proposed fix: $10.000'ın altındaki her 100 Bitcoin tutarında, ABD doları cinsinden yuvarlak çıkan tutarların sayısı, yalnızca rastlantı varsayıldığında beklenen sayıdan yaklaşık 2,7 daha fazladır. Bu fark çoğunlukla $3.000'ın altındaki tutarlarda görülür. Euro, yuan, yen ve sterlin ya çok az iz bırakıyor ya da hiç bırakmıyor.
- **F10** (major, segment 48): As in segment 28, “küçük coinler” is not explained in the standalone title, and “toplam stok” substitutes a stock or supply label for “bitcoin overall.”  
  Proposed fix: [Bitcoin: Düşük tutarlı coin'ler (ayrı bitcoin parçaları) daha sık hareket ediyor, bitcoin'in tamamı ise daha az hareket ediyor]
- **F11** (major, segment 49): “Her harcama ücret öder” makes an expenditure the payer and suggests that the measured spends are purchases. The English attaches a fee to each movement, whether or not it is a payment.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Küçük coin'lerin ne sıklıkla harcandığını gösterir. Coin'lerin bu şekilde her aktarımı için ücret ödenir, ancak bu çalışma ücretleri ölçmez.
- **F12** (major, segment 51): As in segment 15, “kurallara uyuluyor mu?” narrows the question from whether the rules still work to whether people comply with them.  
  Proposed fix: Kuralları çiğnemek kazanç sağladığında da kurallar işliyor mu?
- **F13** (critical, segment 55): “235 iki haftalık dönem boyunca” reads as a continuous span of 235 periods. The English gives the number of two-week periods examined since 2009, not the length of a continuous observation window.  
  Proposed fix: 2009'dan bu yana incelediğimiz, her biri iki hafta süren 235 dönemde, madencilerin birlikte bir sonraki dönemde madenciliği kolaylaştırdığına dair bir işaret bulmadık: bloklar kayda değer ölçüde yavaşlamadı ve kaydedilen zamanlarda çok az kayma görüldü.
- **F14** (major, segment 63): “Bir çalışmayı soruya uydurmaya çalışmak” can suggest altering a study to fit the question. Here, “stretching a study to fit” means making a published study answer more than its evidence supports.  
  Proposed fix: Bir okuma rotası yalnızca yayımladıklarımızı listeler. Bir soruyu yanıtlamak için daha fazla kanıt gerekiyorsa, bir çalışmanın desteklediğinden daha ileri bir sonuç çıkarmak yerine bunu açıkça söyleriz. Yeni bir çalışma yayımlandığında okuma rotası genişler.
- **F15** (major, segment 67): “E-postayla, RSS ile ve diğer kanallarımızla” flattens the English choice between email and the other ways to follow new studies into a single list joined by “and.”  
  Proposed fix: Yeni çalışmalarımızı e-postayla ya da <a href="/feed.xml">RSS</a> ve <a href="/subscribe/">diğer kanallarımız</a> üzerinden takip edebilirsiniz.

## Could not verify

- Whether the rendered page substitutes the separate Turkish attribute translations in segments 13–15 for the English tooltip values shown in segment 12.
- Whether the bracketed Turkish study titles match the titles used on the linked Turkish study pages.
