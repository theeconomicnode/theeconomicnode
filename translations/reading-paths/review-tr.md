# Translation review: /tr/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d93324f384fef57579b5691cce73b981b36614e21fa2d283df00ca559bdf2965`; 16459 tokens in, 8226 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to make clear which bitcoin amounts form the basis of the spending comparisons, what rose at the low end of the fee market, and what the study cannot rule out about miners withholding block space. Several reader-facing labels also need clarification.

## Findings

- **F1** (major, segment 2): The standalone description uses “harcanıyor” without explaining that it means a transfer, not necessarily a payment. The colon also makes the example sound like the prescribed starting question, and “sınırlarını” is less explicit than “what they can’t show.”  
  Proposed fix: Bu sitede yeni misiniz? Para hakkında basit bir soruyla başlayın. Örneğin: Bitcoin harcanıyor mu, yoksa biriktiriliyor mu? Burada harcanmak, Bitcoin işlemlerinin kaydedildiği zincir üzerinde aktarılmak demektir; ödeme olması şart değildir. Çalışmalarımızın ne bulduğunu ve neyi gösteremediğini görün.
- **F2** (major, segment 8): At the first use in the visible page text, “harcanıyor” can be read as paying for something. The explanation at segment 25 comes after readers have already encountered the question.  
  Proposed fix: <a href="#spent">Bitcoin harcanıyor mu, biriktiriliyor mu?</a> Burada harcanmak, Bitcoin işlemlerinin kaydedildiği zincir üzerinde aktarılmak demektir; ödeme olması şart değildir.
- **F3** (major, segment 20): “Yoksa her şey dolar mı?” does not clearly carry over the reference to prices. The question is whether everything is priced in dollars, not whether everything is dollars.  
  Proposed fix: Replace the bracketed translation with [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa tüm fiyatlar dolar cinsinden mi?]
- **F4** (major, segment 21): “Bitcoin'in başlıca yuvarlak birimlerinde yuvarlak olmalarından daha sık dolar cinsinden yuvarlak oluyor” obscures the comparison between how often small amounts are round under each denomination.  
  Proposed fix: Bitcoin ağında kaydedilen küçük tutarlar arasında, dolar cinsinden yuvarlak olanlar artık bitcoin'in başlıca yuvarlak birimlerine göre yuvarlak olanlardan daha sık görülüyor. Bunun başlıca nedeni, bitcoin cinsinden yuvarlak tutarların çok daha seyrek hâle gelmesi.
- **F5** (critical, segment 25): “Bulunan bitcoin miktarına oranla” leaves the denominator unidentified. The comparison is relative to the amount of bitcoin in each coin-size group, not to a single overall amount or an amount that was found.  
  Proposed fix: Her gruptaki bitcoin miktarına oranla, büyük coin'lerdeki bitcoin küçük coin'lerdekinden çok daha sık harcanıyor; ancak aradaki fark 2014–19 döneminden bu yana keskin biçimde daraldı.
- **F6** (critical, segment 30): “Mevcut bitcoin'in tamamının ne sıklıkla harcandığını” can mean how often the entire existing stock is spent. The English refers to spending frequency across existing bitcoin as a whole.  
  Proposed fix: <b>Bu yolda yer almasının nedeni:</b> Mevcut bitcoin'in tamamına bakarak genel harcanma sıklığını inceler ve coin'lerin yalnızca daha eski hâle gelip gelmediğini sorar.
- **F7** (major, segment 34): “Yoksa her şey dolar mı?” leaves out the pricing relation in the second half of the title.  
  Proposed fix: Replace the bracketed translation with [Bitcoin cinsinden fiyatlanan bir şey var mı, yoksa tüm fiyatlar dolar cinsinden mi?]
- **F8** (major, segment 44): “Yavaşladı. Yavaşladığında” frames the question around the network slowing down, rather than around periods when it was running slowly.  
  Proposed fix: Replace the bracketed translation with [Bitcoin bazen yavaş işledi. Bu dönemlerde ücretler arttı mı?]
- **F9** (major, segment 45): “Ücret piyasasının ucuz ucu en çok yükseldi” is a calque that leaves unclear what rose. The largest increase was at the low end of the fee-rate distribution.  
  Proposed fix: 2016'dan 2024'e kadar, Bitcoin'in günde daha az blok ürettiği dönemlerde ücret oranları daha yüksekti. En büyük artış, ücret oranlarının en düşük olduğu kesimde görüldü.
- **F10** (critical, segment 47): “Blok alanını ... geri tutmadığını” does not clearly convey the behavior the study cannot rule out: miners deliberately leaving usable space in blocks unfilled.  
  Proposed fix: <b>Neyi göstermediği:</b> Bu çalışma, madenci gruplarının bloklarda kullanılabilir alanı hiçbir zaman bilerek boş bırakmadığını gösteremez; tek bir grup bunu yapmış olsa bile bu durum toplamlara yansımayabilir.
- **F11** (major, segment 58): “Yavaşladı. Yavaşladığında” again shifts the question from fees during slow periods to fees when the network slowed down.  
  Proposed fix: Replace the bracketed translation with [Bitcoin bazen yavaş işledi. Bu dönemlerde ücretler arttı mı?]
- **F12** (major, segment 61): “Eşleşen yol yok” does not clearly identify what the search failed to find. The page calls the searchable items “okuma rotası” in the search control.  
  Proposed fix: Aramanıza uyan bir okuma rotası bulunamadı. Daha kısa bir sözcük deneyin ya da <a href="/contact/">sormak istediğinizi bize iletin</a>.
- **F13** (major, segment 64): “Eksik bir soru mu var?” can ask whether a listed question is incomplete. The English asks whether a question the reader wants to ask is missing from the list.  
  Proposed fix: Sormak istediğiniz soru listede yok mu? <a href="/contact/">Sormak istediğinizi bize iletin.</a>

## Could not verify

- Whether the Turkish attribute translations in segments 13–15 replace the English title attributes shown in segment 12 on the rendered page.
