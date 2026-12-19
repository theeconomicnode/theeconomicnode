# Translation review: /tr/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `151d01ad5a1cc62b3041fd66edf4f0130d8619564e67a439bba6706a23f72382`; 9631 tokens in, 4612 out; about $0.03.

## Verdict

Only after the fixes below. The translation should identify the downloadable citation files explicitly, preserve the distinction between a guide and an empirical finding, and clarify the wording on finding status, DOI timing, and the comparison between rounding increments.

## Findings

- **F1** (major, segment 2): “BibTeX, RIS ve bulgu bağlantılarıyla” names BibTeX and RIS but leaves out that they are supplied as files.  
  Proposed fix: Bitcoin üzerine bir çalışma hakkında mı yazıyorsunuz? Çalışmanın kendisini, verilerini veya numaralı bulgularından birini kaynak gösterme: hazır atıflar, BibTeX ve RIS dosyaları, bulgu bağlantıları.
- **F2** (major, segment 5): “Aynı çekinceleri” limits “the same qualifications” to reservations. The English also covers conditions and limits that define the scope of a finding without necessarily expressing doubt.  
  Proposed fix: aynı sürümü, aynı sayıları ve bulguların kapsamını belirleyen aynı koşul ve çekinceleri.
- **F3** (major, segment 7): In “araştırmamızın nasıl kullanılacağı, ampirik bir bulgu değildir,” the subject of “is not an empirical finding” is how to use the research. The English applies that classification to the guide itself.  
  Proposed fix: <b>Bu bir rehberdir: Araştırmamızı nasıl kullanacağınızı açıklar; ampirik bir bulgu değildir.</b>
- **F4** (major, segment 25): “Koşul veya çekince eklendi” and “bulguya koşul veya çekince eklerse” can read as edits to the original finding. The English says that later research can qualify the finding, changing its current assessment while leaving the original wording intact.  
  Proposed fix: Bir bulgunun <b>durumu</b> (desteklendi, kapsamı daraltıldı veya geçerliliği koşula bağlandı, aksi yönde sonuç elde edildi vb.) çalışmanın sürümünden farklıdır. Sürüm, yayımlanan rapordaki sayıları ve bulguları ilk yayımlandıkları hâliyle sabitler; bunlar asla değişmez. Durum ise güncel değerlendirmedir. Sonraki bir çalışma aynı bulguyu yeniden elde ederse, bulgunun hangi durumlarda geçerli olduğunu sınırlandırırsa veya bulguyla çelişen bir sonuç verirse bu değerlendirme değişir.
- **F5** (critical, segment 31): “Yükleme yapılır yapılmaz” promises that the DOIs appear immediately upon deposit. “Once its deposit is made” makes deposit a prerequisite without promising immediate display.  
  Proposed fix: Yeni bir çalışmanın DOI'leri, çalışma Zenodo'ya yüklendikten sonra, genellikle yayımdan sonraki bir gün içinde görünür;
- **F6** (major, segment 33): “10.000 sat'lık adımlarda yuvarlak olma” and “1.000 sat'lık adımlardaki sıklık” obscure what is counted: outputs whose amounts fall on multiples of each increment, not outputs subjected to a rounding operation.  
  Proposed fix: Çalışma, küçük çıktıların dolar cinsinden yuvarlak bir tutara denk gelme sıklığının 10.000 sat'ın katlarına denk gelme sıklığından daha yüksek olduğunu, ancak 1.000 sat'ın katlarına denk gelme sıklığından daha yüksek olmadığını bulur.
- **F7** (major, segment 37): “Kaynak bilgisiyle birlikte” can mean supplying source information separately. The English specifies that the attribution stays attached to the chart when it is embedded.  
  Proposed fix: grafikleri, kaynak atıflarını da koruyarak sayfaya gömmenin
- **F8** (major, segment 48): “Tüm yayımlarla birlikte” uses “yayım” for acts of publication rather than “yayın” for the published works listed in the register.  
  Proposed fix: Diğer tüm yayınlarla birlikte <a href="/research/#methods-notes">araştırma kaydında</a> listelenir

## Could not verify

- The sample BibTeX entries and the Python snippet and its output are referenced but not included in the supplied segments.
