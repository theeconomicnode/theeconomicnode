# Translation review: /tr/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bf07fb5a39e971751fb7ddfb1d6ae0de04faf972ab29c59ceebf48246d1e2838`; 8059 tokens in, 4401 out; about $0.03.

## Verdict

Only after the fixes below. The translation makes a daily price series sound like a one-day series, blurs the distinction between reproduction and independent replication, and obscures which code the protocol fixed before confirmation.

## Findings

- **F1** (major, segment 2): “Körü körüne güvenmeyin” tells readers not to trust the numbers blindly. The English instead says they do not have to rely on trust and introduces a guide, rather than issuing the commands “yeniden oluşturup karşılaştırın.”  
  Proposed fix: Rakamlarımızın doğruluğu konusunda yalnızca bizim sözümüze güvenmek zorunda değilsiniz: bu not, bir Bitcoin çalışmasının her tablosunu ve grafiğini yayımlanmış veri ve koddan nasıl yeniden oluşturup yayımlananlarla karşılaştırabileceğinizi gösterir.
- **F2** (major, segment 12): “Çoğaltma” suggests copying rather than independently rebuilding the data. “Bize nasıl göndereceğinizi” also leaves unclear that what readers can submit is an independent replication.  
  Proposed fix: <b>Bağımsız yineleme (replikasyon):</b> başka biri veriyi kendi koduyla blokzincirden yeniden oluşturur ve aynı sonuca ulaşır. Bu, en güçlü kontroldür ve yalnızca proje dışından bir araştırmacı tarafından yapılabilir. <a href="/challenge/">İtiraz sayfamız</a>, bağımsız yineleme çalışmanızı bize nasıl iletebileceğinizi açıklar.
- **F3** (major, segment 15): “3. katmanın altında” can direct readers below Layer 3 rather than to the Layer 3 section itself.  
  Proposed fix: Her çalışmanın materyalleri kendi sayfasındaki 3. katman bölümünde yayımlanır:
- **F4** (major, segment 23): In “kodun aynısı olan çalışmanın test betiğini,” the modifier can attach to “çalışmanın,” making the study itself sound identical to the code. The English says it is the test script that is the same code fixed by the protocol.  
  Proposed fix: Yeniden oluşturma betiği, çalışmanın test betiğini günlük tablo üzerinde çalıştırır. Bu test betiği, doğrulama amacıyla çalıştırılmadan önce protokolde sabitlenen kodun aynısıdır. Yeniden oluşturma betiği daha sonra sonuçlardan sayfadaki tabloları ve grafikleri oluşturur.
- **F5** (major, segment 23): “Testlerimize neden zaman damgası vuruyoruz” replaces the English reference to the project's own page. The glossary requires retaining the English reference and adding the translation in square brackets.  
  Proposed fix: (<a href="/methods/notes/why-we-timestamp-protocols/">why we timestamp our tests</a> [testlerimize neden zaman damgası vuruyoruz])
- **F6** (critical, segment 24): “Bir günlük en yüksek ve en düşük fiyat serisi” can mean a price series covering one day. The check requires a series containing each day's high and low prices.  
  Proposed fix: Sakin gün kontrolü, yeniden dağıtma hakkımızın bulunmadığı, günlük en yüksek ve en düşük fiyatları içeren bir seriye ihtiyaç duyar.
- **F7** (critical, segment 30): “Çoğaltma ve tartışma” obscures what is needed to address the stated limitation: independent replication, not copying, and a reasoned argument, not just discussion.  
  Proposed fix: Bunlar için bağımsız yineleme ve gerekçeli bir tartışma gerekir; ikisini de memnuniyetle karşılarız.
- **F8** (major, segment 41): “Her yayımla birlikte” reads as a timing statement about each act of publication. The English says the note is listed alongside all the other publications.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir
- **F9** (major, segment 43): The citation leaves out the bracketed Turkish title required for the project's own pages and leaves the publication type “Methods note” in English instead of using the fixed label “Yöntem notu.”  
  Proposed fix: The Economic Node (2026). Check our results yourself, on your own computer [Sonuçlarımızı kendi bilgisayarınızda kendiniz kontrol edin]. Yöntem notu. https://theeconomicnode.com/methods/notes/how-to-reproduce-a-study/

## Could not verify

- The script and sample output introduced in segments 17–18 were not included, so their preservation in the translation could not be checked.
