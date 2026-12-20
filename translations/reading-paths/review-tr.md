# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `2fe55e21dae305cb5159792d12f51871c0aa4f0d2b6318dde22a607d7c04a0ca`; 14180 tokens in, 5843 out; about $0.04.

## Verdict

Only after the fixes below. The translation drops part of the search description, changes how two research questions are framed, and obscures a comparison and its explanation in the summary of round amounts. Some labels also make it harder to tell what the page is referring to.

## Findings

- **F1** (major, segment 2): “Bitcoin harcanıyor mu, biriktiriliyor mu gibi basit bir soruyla” keeps the example but drops “about money,” which tells a reader seeing the description on its own what kinds of questions the page covers.  
  Proposed fix: Bu sitede yeni misiniz? Parayla ilgili sade bir soruyla başlayın: Örneğin, “Bitcoin harcanıyor mu, yoksa biriktiriliyor mu?” Ardından çalışmalarımızın neler bulduğunu ve bu çalışmalardan hangi sonuçların çıkarılamayacağını görün.
- **F2** (major, segment 5): “Kuralları esnetmek kazandırdığında” can read as asking about occasions when bending the rules actually paid off. The English asks whether miners follow the rules when they stand to gain by bending them, whether or not they do so.  
  Proposed fix: Kuralları esnetmek kazanç sağlayacaksa madenciler yine de kurallara uyar mı?
- **F3** (major, segment 20): “kayıtta ayrı ayrı izlenebilen” adds a claim about individual traceability. The English says the record shows coins rather than people and specifies what can be observed about the coins.  
  Proposed fix: İnsanları değil, yalnızca bitcoin parçalarını görebiliyoruz: ne sıklıkla hareket ettiklerini ve her birinin tutarını.
- **F4** (major, segment 24): “Coin'lerle” and “coin hareketi” can refer to distinct cryptocurrencies in Turkish. The limitation concerns pieces of bitcoin and makes sense on its own only if that distinction is clear.  
  Proposed fix: <b>Neyi göstermediği:</b> Çalışma insanları değil, bitcoin parçalarını inceler. Bu parçaların hareketi, aynı sahibin kendi cüzdanları arasındaki aktarımları da kapsar.
- **F5** (major, segment 27): “Bu sıklıktaki değişimin yalnızca … kaynaklanıp kaynaklanmadığını” recasts the question as whether coin age was the sole cause of a change in spending frequency. This line in English asks whether the coins simply got older.  
  Proposed fix: <b>Bu okuma rotasında yer almasının nedeni:</b> Mevcut bitcoinin genel olarak ne sıklıkla harcandığını inceler ve eldeki bitcoin parçalarının zamanla sadece daha yaşlı hâle gelip gelmediğini sorar.
- **F6** (major, segment 28): “Var olan coin'leri” can be read as referring to cryptocurrencies in existence at the start of each period. The sample is made up of pieces of bitcoin that already existed at the start of each period.  
  Proposed fix: <b>Neyi göstermediği:</b> Çalışmamız yalnızca her üç aylık dönemin başında var olan bitcoin parçalarını izler; o dönem içinde oluşanları dışarıda bırakır.
- **F7** (major, segment 30): “Dolar cinsinden, bitcoin tutarlarının yuvarlak olup olmadığını değerlendirmede kullanılan başlıca birimlere göre olduğundan” buries the comparison in the standalone summary. The two frequencies being compared are how often the same small amounts are round in dollars and how often they are round by the main bitcoin units used to assess roundness.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarların dolar cinsinden yuvarlak çıkması, artık bitcoin cinsinden yuvarlaklığı ölçmekte kullanılan başlıca birimlere göre yuvarlak çıkmasından daha sık görülüyor.
- **F8** (critical, segment 30): “Çok daha seyrek görülmesi” gives the current rarity as the explanation but drops the finding that round bitcoin amounts have become much rarer over time.  
  Proposed fix: Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmiş olması.
- **F9** (major, segment 62): “Eşleşen yol yok” can read as a navigation error rather than as a message that no suggested reading path matches the search. It drops the established label “okuma rotası” at the point where the reader needs it.  
  Proposed fix: Aramanıza uyan okuma rotası yok. Daha kısa bir sözcük deneyin ya da <a href="/contact/">sormak istediğinizi bize iletin</a>.
- **F10** (major, segment 68): “E-postayla, RSS ile ve diğer kanallarımızla” lists the delivery channels cumulatively. The English explicitly offers RSS and the other channels as alternatives to email.  
  Proposed fix: Yeni çalışmaları e-postayla ya da <a href="/feed.xml">RSS</a> ve <a href="/subscribe/">diğer kanallarımız</a> üzerinden takip edebilirsiniz.

## Could not verify

- Whether the rendered page uses the Turkish strings from segments 9–11 for the button tooltips; the title attributes embedded in segment 8 remain in English.
