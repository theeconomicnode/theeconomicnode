# Translation review: /tr/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `347c65f9bc95b71903b730ac4d91a677ef1f872c0c46c586ff7d61744160b6a1`; 9306 tokens in, 7999 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to preserve the limits on the findings, distinguish a finding’s current status from its published record, and make clear which version, dataset or finding a citation identifies.

## Findings

- **F1** (major, segment 1): “Makalenizde nasıl kaynak gösterirsiniz” turns the instruction into a how-to question and collapses “paper or article” into a single publication type.  
  Proposed fix: Araştırmamızı akademik makalenizde veya yazınızda kaynak gösterin
- **F2** (major, segment 2): “Tek bir bulguyu” omits that the finding is numbered, and “BibTeX, RIS” does not tell readers that these are files they can use.  
  Proposed fix: Bir Bitcoin çalışması hakkında mı yazıyorsunuz? Hazır atıflar, BibTeX ve RIS dosyaları ve bulgu bağlantılarıyla çalışmanın kendisine, verilerine veya numaralandırılmış tek bir bulgusuna atıf yapma kılavuzu.
- **F3** (major, segment 4): “Makalenizde nasıl kaynak gösterirsiniz” turns the instruction into a how-to question and does not distinguish “paper” from “article.”  
  Proposed fix: Araştırmamızı akademik makalenizde veya yazınızda kaynak gösterin
- **F4** (critical, segment 5): “Aynı kayıtları” means “the same records.” The English promises that readers will see the same qualifications on the claims, not the same records.  
  Proposed fix: Böylece okurlarınız sizin okuduğunuz metni tam olarak bulabilir: aynı sürümü, aynı sayıları ve bulguların kapsamını belirten aynı açıklamaları.
- **F5** (critical, segment 9): “Sürüm 1,0” changes the literal version identifier. The point in “1.0” is part of the version label, not a decimal separator to localize.  
  Proposed fix: Replace “sürüm 1,0” with “sürüm 1.0”.
- **F6** (major, segment 10): “Ön ad” can be read as the Turkish grammatical term for an adjective. The point is that BibTeX must not parse the organization’s name as a person’s given name and surname.  
  Proposed fix: BibTeX'te <code>{{The Economic Node}}</code> ifadesindeki çift küme parantezi, kurum adının kişi adı ve soyadı olarak ayrıştırılmasını önler.
- **F7** (major, segment 12): “Daralmış hâlde duran” suggests a section that has shrunk rather than one whose contents are collapsed and can be opened.  
  Proposed fix: Makalenin ardından gelen ve kapalı durumda olan <b>Cite this study</b> bölümünde atıf üç biçimde (düz biçim, APA ve Chicago) sunulur. Bölümde ayrıca atfı kopyalamak için bir düğme ve iki dosya bulunur:
- **F8** (critical, segment 16): “Sürüm 1,0” misidentifies the version represented by v10. “Eski bir kaynak” also shifts the guarantee from an existing citation to an old source.  
  Proposed fix: Atıf anahtarı çalışma numarasını ve sürümü içerir (sürüm 1.0 için 1 ve v10). Bu nedenle sonraki bir sürüm farklı bir anahtar alır ve eski bir atıf, okur fark etmeden yeni sayılara yönlendirmez.
- **F9** (major, segment 18): “Verileri ayrıca kaynak gösterin” can read as an instruction to cite the data in addition to citing the study. The heading introduces a separate citation for the data itself.  
  Proposed fix: Verilere ayrı bir atıf yapın
- **F10** (major, segment 20): “Yeni bir yol alır” does not clearly identify a new URL path. That is what allows a citation to version 1 to keep identifying the original dataset.  
  Proposed fix: Veri seti sürümleri çalışmanın sürümlerini izler: <code>/v1/</code> adresindeki veriler hiç değişmez ve gözden geçirilmiş veri seti farklı bir URL yolunda yayımlanır. Böylece sürüm 1'e yapılan atıf doğru kalır.
- **F11** (major, segment 22): “Bitcoin yuvarlamasındaki düşüş” can suggest a change in how bitcoin itself is rounded. The finding concerns rounding in bitcoin-denominated amounts.  
  Proposed fix: Bu çalışmada bitcoin cinsinden yuvarlamadaki azalma, <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a> adresindeki F2 bulgusudur.
- **F12** (major, segment 23): “Bir öngörüye ve karar kurallarına karşı sınanmıştır” makes the prediction and rules sound like things the finding was tested in opposition to. They were the basis of the test, and both were specified before it was run.  
  Proposed fix: <b>Doğrulayıcı</b> bir bulgu, bir öngörü ve karar kuralları esas alınarak sınanmıştır; hem öngörü hem de karar kuralları doğrulama testi yapılmadan önce belirlenmiştir.
- **F13** (critical, segment 24): “Nitelendi” and “nitelerse” suggest describing or classifying a finding, not qualifying it. “Bulguyu yinelerse” can mean merely restating it, not reproducing the result. These are conditions for changing a finding’s status.  
  Proposed fix: Bir bulgunun <b>durumu</b> (desteklendi, bulguya sınırlayıcı bir açıklama getirildi, bulguyla çelişen bir sonuç elde edildi vb.) çalışmanın sürümünden farklıdır. Sürüm yayımlanmış raporu sabitler: raporun sayıları ve bulguları ilk yayımlandıkları biçimiyle kalır ve asla değişmez. Durum ise güncel değerlendirmedir. Sonraki bir çalışma bulguyu yeniden elde ederse, bulguya sınırlayıcı bir açıklama getirirse veya bulguyla çelişen bir sonuç verirse durum değişir.
- **F14** (major, segment 24): “Bir durumdan alıntı yapıyorsanız” suggests quoting from a status, rather than quoting the status itself. The date is needed when the citation states what the finding’s status was when read.  
  Proposed fix: Dolayısıyla atıf sürümü ve bulguyu belirtir. Bulgunun durumunu alıntılıyorsanız, durumu okuduğunuz tarihi de belirtin; o tarihten bu yana değişmiş olabilir.
- **F15** (major, segment 25): “F2 bulgusunu çeker” says the code retrieves only the finding. “Pull them out for finding F2” refers back to the information just described for that finding.  
  Proposed fix: Aşağıdaki beş satırlık Python kodu, o çalışmanın F2 bulgusu için bu bilgileri dosyadan alır:
- **F16** (critical, segment 29): “Tam sürüm” suggests a complete edition, not the exact version cited. “En yeni sürüme çözümlenen” and “süren bir iş olarak kastettiğinizde” obscure where the other DOI leads and when to use it.  
  Proposed fix: Bir çalışma yüklendiğinde iki DOI alır: biri yüklenen belirli sürüme aittir, diğeri ise her zaman en son sürüme yönlendiren “tüm sürümler” DOI'sidir. Argümanınız belirli sayılara dayanıyorsa — ki neredeyse her zaman böyledir — ilgili sürümün DOI'sine atıf yapın. “Tüm sürümler” DOI'sini yalnızca belirli bir sürümü değil, bir bütün olarak devam eden çalışmayı kastediyorsanız kullanın.
- **F17** (major, segment 30): “Kararlı başvurudur” obscures the instruction that the version-specific URL serves as the stable reference. “Veri indirmesi” names the act of downloading rather than the downloadable data that is archived.  
  Proposed fix: O zamana kadar atıfta yer alan, sürümü belirten web adresi sabit referans olarak kullanılır. DOI'lerden bağımsız olarak, yayımlanan her çalışmanın sayfası, araştırma materyalleri sayfası, indirilebilir verileri ve kod dosyaları yayımdan sonra <a href="https://web.archive.org/">Internet Archive</a>'a kaydedilir ve herkese açık depo <a href="https://www.softwareheritage.org/">Software Heritage</a>'a gönderilir.
- **F18** (critical, segment 32): “Dolar cinsinden 10.000 sat'lık adımlara göre” can read as though the steps are dollar-denominated, rather than comparing the frequency of round dollar amounts with the frequency at two separate sats step sizes. “Output'ların” also departs from the fixed term “çıktı.”  
  Proposed fix: Çalışmaya göre, küçük çıktı tutarlarının dolar cinsinden yuvarlak bir değere denk gelme sıklığı, 10.000 sats aralıklarıyla tanımlanan yuvarlak değerlere denk gelme sıklığından daha yüksektir; ancak 1.000 sats aralıklarıyla tanımlanan yuvarlak değerlere denk gelme sıklığından daha yüksek değildir.
- **F19** (major, segment 33): “Protokollere karşı sınanır” obscures that the protocols govern the tests. “Karşıt incelemeler” can suggest reviews that disagree with the results rather than reviews designed to challenge them, and “Bunlar” leaves the peer-review disclosure without a clear referent.  
  Proposed fix: <b>“Hakemli” demek.</b> Çalışmalarımız önceden belirlenmiş protokollere göre sınanır, verileri ve kodlarıyla birlikte yayımlanır ve zayıf noktaları ortaya çıkarmaya yönelik incelemelerden geçirilir. Bu süreç, dergilerdeki hakem değerlendirmesi değildir; atıf da böyle bir değerlendirme yapıldığı izlenimini vermemelidir.
- **F20** (major, segment 34): “Ödeme olarak göstermek” drops the citation context from the heading. “Toplu transferler” can be read as bulk transfers without conveying that multiple transfers are grouped in one transaction and that the measure counts their outputs.  
  Proposed fix: <b>Atıfta çıktıları ödeme olarak adlandırmak.</b> Ölçümlerimiz işlem çıktılarını sayar; bunlara para üstü çıktıları ve tek bir işlemde bir araya getirilen transferlerin çıktıları da dahildir.
- **F21** (major, segment 36): “Düzeltmeler ... giderilir” says the corrections themselves are remedied. The English commits to handling errors or omissions in citation information like any other correction.  
  Proposed fix: Bir atıf dosyasında hata veya eksik varsa <a href="/contact/">bize bildirin</a>: atıf bilgilerindeki hataları ve eksikleri de diğer hatalar ve eksikler gibi düzeltiriz.
- **F22** (major, segment 47): “Her yayımla birlikte” can mean the note is listed again whenever a publication appears. The index entry says the note is listed alongside all the other publications.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir
- **F23** (major, segment 49): The ready-made citation omits the bracketed Turkish title required for a citation to the project’s own page and leaves the publication type as “Methods note” instead of the fixed label “Yöntem notu.”  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [Araştırmamızı akademik makalenizde veya yazınızda kaynak gösterin]. Yöntem notu. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The BibTeX example, dataset citation entry, and five-line Python example with its output were not supplied. I could not check those blocks or confirm exactly which fields the Python example displays.
