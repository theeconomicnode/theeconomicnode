# Translation review: /tr/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bcac39e651d081cf006a780a45263872ce89e31e5167a1ad6ba287c12b284d2e`; 9350 tokens in, 4283 out; about $0.03.

## Verdict

Only after the fixes below. The translation preserves the note’s main disclosures about previously explored data and late timestamps, but it makes one statistical caution more categorical and introduces avoidable ambiguity in several passages.

## Findings

- **F1** (major, segment 2): In “testlerini ... yazıp Bitcoin'de zaman damgası vurduğumuz,” the object of “yazıp” cannot also serve as the recipient of the timestamp: “zaman damgası vurmak” requires a dative complement. The sentence does not clearly say that the written tests are what gets timestamped.  
  Proposed fix: Her çalışmanın testlerini doğrulama analizi yürütülmeden önce neden yazıya geçirdiğimiz ve bunlara neden Bitcoin üzerinde zaman damgası vurduğumuz, bunun neyi kanıtladığı ve nerede eksik kaldığımız.
- **F2** (critical, segment 9): “Bir şey mutlaka şaşırtıcı görünecektir” adds an explicit guarantee through “mutlaka.” The English says something “will look surprising,” without that added emphasis on certainty.  
  Proposed fix: Bitcoin defterini yıla, çıktı büyüklüğüne, günün saatine ya da script türüne göre bölün; bir şey şaşırtıcı görünecektir.
- **F3** (major, segment 9): “Zaman aralığı” restricts “window” to a time interval, although the passage also describes splits by non-time variables such as output size.  
  Proposed fix: Testler sonuçlar görülebilir hâle geldikten sonra seçilirse, istemeden bile olsa, bir örüntüyü en güçlü gösteren aralığı, eşiği ya da karşılaştırma grubunu seçmek kolaydır.
- **F4** (major, segment 36): “<a href="/methods/">how our methods work</a> [yöntemlerimiz nasıl işliyor] bölümüne” presents the English link text as a section title. The source uses it as part of the sentence directing readers to the methods page.  
  Proposed fix: Her çalışmanın izlediği sürecin tamamı için <a href="/methods/">yöntemlerimizin nasıl işlediğine</a> bakın.
- **F5** (major, segment 37): “Küçük bitcoin coin'leri” leaves “küçük” open to a reading about the size of the coins themselves rather than the BTC amount.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins are spent more often</a> [Düşük tutarlı bitcoin coin'leri daha sık harcanıyor]

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied segments, so their preservation and order could not be checked.
