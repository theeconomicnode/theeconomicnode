# Translation review: /tr/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `03f5585cabb8be66ec54b91a6558400f903258327cdb154f6fdf26c609e971b6`; 9462 tokens in, 4197 out; about $0.03.

## Verdict

Only after the fixes below. The translation changes what the timestamp evidence establishes, makes the December 13 disclosure read as though it covers only protocols frozen that day, and turns a statistic about reporting significant results into a claim about obtaining them.

## Findings

- **F1** (critical, segment 10): “Tekrarların yalnızca %36'sı anlamlı sonuç verdi” says that 36% of the replications yielded significant results. In the English, “did” refers back to “had reported significant results”: both percentages describe what the studies reported.  
  Proposed fix: Önde gelen dergilerde yayımlanan 100 çalışma tekrarlandığında, özgün çalışmaların %97'si istatistiksel olarak anlamlı sonuçlar bildirmişti; tekrarlama çalışmalarının ise yalnızca %36'sı bu tür sonuçlar bildirdi [3, 4].
- **F2** (major, segment 15): “Aynı anda birden fazla test çalıştırmanın düzeltmesi” makes it sound as though running several tests is itself being corrected. The English refers to an adjustment applied because several tests are run.  
  Proposed fix: testler, eşikler ve birden fazla test birlikte yürütüldüğünde uygulanan düzeltme;
- **F3** (major, segment 23): “En geç o blok zamanında” can be read as a bound based on the clock time recorded in the block header. The English identifies the block itself as the bound and does not specify a clock time.  
  Proposed fix: <b>Doğrulama.</b> Protokole ve kanıtına sahip olan herkes, Bitcoin'in blok başlıklarını kullanarak dosyanın en geç o blok oluşturulduğunda var olduğunu kontrol edebilir. Ne bize ne de takvim sunucularına güvenmek gerekir.
- **F4** (critical, segment 27): “Belirli bir zamanda” means “at a certain time” and loses the upper bound in “by a certain time.” In the next sentence, the future form “var olamayacaksa” also obscures the retrospective condition: whether the results could already have existed before that time.  
  Proposed fix: Belgenin tam olarak bu hâliyle en geç belirli bir zamanda var olduğunu kanıtlar. Çalışmanın sonuçlarının o zamandan önce var olması mümkün değilse, testler sonuçlardan önce sabitlenmiş demektir.
- **F5** (major, segment 30): “Sıfır, daha dar ve sonuçsuz sonuçları” drops the fixed label “sıfır sonuç (null).” The bare “sıfır” can be read as a count of results rather than as a result type covered by the publication commitment.  
  Proposed fix: Buna karşı savunmamız, “sıfır sonuç (null)”, “daha dar” ve “sonuçsuz” olarak sınıflandırılan sonuçları <a href="/research/">araştırma kaydında</a> yayımlama ve her çalışmanın protokolünü çalışmayla birlikte yayımlama taahhüdümüzdür.
- **F6** (major, segment 35): “Kendi başına zaman damgası vuruldu” can suggest that the timestamping happened unaided. The English says that the separate amendment file received its own timestamp.  
  Proposed fix: Bir protokol şimdiden bir değişiklik gerektirdi; bu değişiklik ayrı bir dosya olarak yazıldı ve yine hiçbir doğrulama sonucu incelenmeden önce bu dosyaya ayrı bir zaman damgası vuruldu.
- **F7** (major, segment 38): “Bitcoin'e karşı kontrol edebilir” is a literal rendering of “check against Bitcoin” that can sound adversarial in Turkish. Bitcoin's records are the reference used for verification.  
  Proposed fix: böylece herkes bunları Bitcoin blokzincirindeki kayıtlarla karşılaştırarak doğrulayabilir.
- **F8** (critical, segment 39): “Protokolün yalnızca o sonraki tarihte var olduğunu” makes “only” qualify the date, suggesting that the protocol existed only on that date. In the English, “only” limits what the proof shows, and “by” sets an upper bound without ruling out earlier existence.  
  Proposed fix: Bu kanıtın gösterdiği tek şey, protokolün en geç zaman damgasının sonradan vurulduğu tarihte var olduğudur.
- **F9** (critical, segment 39): “13 Aralık'ta dondurduğumuz her protokolü” reads as “every protocol we froze on December 13.” In the English, December 13 is when all protocols frozen up to that point were added to the public ledger, not when they were frozen.  
  Proposed fix: Dondurduğumuz tüm protokolleri 13 Aralık'ta, gerçek tarihleriyle ve zaman damgasının çalıştırmadan önce mi sonra mı vurulduğu bilgisiyle birlikte herkese açık protokol defterimize ekledik; hiçbir tarih değiştirilmedi.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included, so their preservation in the translation could not be checked.
